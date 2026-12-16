#
#  --------------------------------------------------------------------------
#   Gurux Ltd
#
#
#
#  Filename: $HeadURL$
#
#  Version: $Revision$,
#                   $Date$
#                   $Author$
#
#  Copyright (c) Gurux Ltd
#
# ---------------------------------------------------------------------------
#
#   DESCRIPTION
#
#  This file is a part of Gurux Device Framework.
#
#  Gurux Device Framework is Open Source software; you can redistribute it
#  and/or modify it under the terms of the GNU General Public License
#  as published by the Free Software Foundation; version 2 of the License.
#  Gurux Device Framework is distributed in the hope that it will be useful,
#  but WITHOUT ANY WARRANTY; without even the implied warranty of
#  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.
#  See the GNU General Public License for more details.
#
#  More information of Gurux products: http://www.gurux.org
#
#  This code is licensed under the GNU General Public License v2.
#  Full text may be retrieved at http://www.gnu.org/licenses/gpl-2.0.txt
# ---------------------------------------------------------------------------
"""Read a DLMS/COSEM meter using Gurux DeviceAccess."""

import asyncio
import sys
from pathlib import Path
from xml.etree.ElementTree import ParseError
from xml.parsers.expat import ExpatError

from gurux_common.async_media import AsyncMedia
from gurux_common.enums import TraceLevel
from gurux_common.io import Parity, StopBits
from gurux_common.receive_parameters import ReceiveParameters
from gurux_dlms import (
    GXDLMSConfirmedServiceError,
    GXDLMSException,
    GXDLMSExceptionResponse,
    GXDLMSInsufficientDataException,
)
from gurux_dlms.asn import GXPkcs8, GXx509Certificate
from gurux_dlms.ecdsa import GXPrivateKey
from gurux_dlms.ecdsa.enums import Ecc
from gurux_dlms.enums import Authentication, InterfaceType, ObjectType
from gurux_dlms.objects import (
    GXDLMSObjectCollection,
    GXDLMSSecuritySetup,
    GXXmlWriterSettings,
)
from gurux_dlms_device_access import (
    GXDLMSConnectOptions,
    GXDLMSReader,
    GXDLMSReaderOptions,
)
from gurux_dlms_device_access.enums import ModeEOperation
from gurux_serial import GXSerial

if __package__:
    from .GXSettings import GXSettings
else:
    from GXSettings import GXSettings


METER_ERRORS = (
    GXDLMSConfirmedServiceError,
    GXDLMSException,
    GXDLMSExceptionResponse,
    GXDLMSInsufficientDataException,
    OSError,
    RuntimeError,
    ValueError,
)


class ReaderMedia(AsyncMedia):
    """Bridge DeviceAccess legacy ReceiveParameters to Gurux Common 2."""

    async def receive(self, args):
        if not hasattr(args, "all_data"):
            args.all_data = args.allData
        return await super().receive(args)


def warn(message):
    print(f"Warning: {message}", file=sys.stderr)


async def mode_e(media, operation, baud_rate, wait_time):
    serial = media.media
    if not isinstance(serial, GXSerial):
        raise TypeError("HdlcWithModeE requires a serial port")
    if operation == ModeEOperation.INIT_MODE_E:
        serial.baud_rate, serial.data_bits = 300, 7
        serial.parity, serial.stop_bits = Parity.EVEN, StopBits.ONE
    elif operation == ModeEOperation.SWITCH_MODE_E:
        await media.close()
        serial.baud_rate, serial.data_bits = baud_rate, 8
        serial.parity, serial.stop_bits = Parity.NONE, StopBits.ONE
        await asyncio.wait_for(media.open(), wait_time / 1000)
    elif operation == ModeEOperation.RECOVER_MODE_E:
        serial.dtr_enable = serial.rts_enable = False
        serial.baud_rate = 9600
        serial.dtr_enable = serial.rts_enable = True
    elif operation == ModeEOperation.DISCONNECT_MODE_E:
        # DeviceAccess already owns the synchronous receive lock here.
        reply = ReceiveParameters()
        reply.eop, reply.count, reply.wait_time = b"\n", 1, wait_time
        reply.all_data = True
        await media.send(b"\x01B0\x03\r\n", None)
        await media.receive(reply)


def load_cache(settings):
    path = settings.output_file
    if not path or not Path(path).is_file():
        return False
    try:
        objects = GXDLMSObjectCollection.load(path)
        if not objects:
            raise ValueError("Empty association view")
        settings.client.objects.extend(objects)
        return True
    except (OSError, ParseError, ValueError, TypeError, LookupError) as error:
        warn(f"Cannot load {path}: {error}")
        return False


async def send_unconfirmed(settings, media):
    """Send selected requests once on a pre-established association."""
    client = settings.client
    for name, index in settings.read_objects:
        target = client.objects.find_by_ln(ObjectType.NONE, name)
        if target is None or not target.can_read(index):
            raise ValueError(f"Unknown or unreadable attribute {name}:{index}")
        for frame in client.read(target, index):
            if settings.trace == TraceLevel.VERBOSE:
                print("TX:", bytes(frame).hex(" "))
            await asyncio.wait_for(media.send(frame, None), settings.wait_time / 1000)


async def read_meter(settings, reader, cached):
    if settings.export:
        await reader.export_meter_certificates_async(
            GXDLMSSecuritySetup(settings.export), Path.cwd()
        )
        return
    if settings.generate:
        await reader.generate_certificates_async(
            GXDLMSSecuritySetup(settings.generate), Path.cwd()
        )
        return

    if not cached:
        await reader.get_association_view_async()
    objects = settings.client.objects
    if settings.read_objects:
        for name, index in settings.read_objects:
            target = objects.find_by_ln(ObjectType.NONE, name)
            if target is None:
                raise ValueError(f"Object {name} not found")
            value = await reader.read_async(target, index)
            reader.show_value(value, index)
    else:
        if not cached:
            await reader.get_scalers_and_units_async()
            await reader.get_profile_generic_columns_async()
        for target in objects:
            if target.object_type == ObjectType.PROFILE_GENERIC:
                continue
            for index in target.get_attribute_index_to_read(True):
                if target.object_type == ObjectType.ASSOCIATION_LOGICAL_NAME and index == 7:
                    continue
                if not target.can_read(index):
                    continue
                try:
                    value = await reader.read_async(target, index)
                    reader.show_value(value, index)
                except METER_ERRORS as error:
                    if settings.signing and isinstance(error, ValueError):
                        raise
                    warn(f"{target.logical_name}:{index}: {error}")

    if settings.output_file:
        writer = GXXmlWriterSettings()
        writer.values = bool(settings.read_objects)
        try:
            objects.save(settings.output_file, writer)
        except (OSError, ExpatError, ValueError, TypeError) as error:
            warn(f"Cannot save {settings.output_file}: {error}")


def pem_path(label):
    try:
        path = input(f"{label} PEM file: ").strip()
    except EOFError:
        path = ""
    if not path:
        raise asyncio.CancelledError
    return path


def signing_keys(suite):
    """Load a trusted meter certificate and a matching-curve client key."""
    if suite not in (1, 2):
        raise ValueError("GeneralSigning requires Suite1 or Suite2")
    scheme = Ecc.P256 if suite == 1 else Ecc.P384
    pem = Path(pem_path("Client private key")).read_text(encoding="utf-8")
    if "-----BEGIN EC PRIVATE KEY-----" in pem:
        private = GXPrivateKey.from_pem(pem)
    elif "-----BEGIN PRIVATE KEY-----" in pem:
        private = GXPkcs8.from_pem(pem).private_key
    else:
        raise ValueError("Expected an unencrypted EC or PKCS #8 private key")
    public = GXx509Certificate.load_public_key(pem_path("Meter certificate"))
    if private.scheme != scheme or public.scheme != scheme:
        raise ValueError(f"GeneralSigning requires {scheme.name} keys")
    return public, private


async def run(settings):
    client = settings.client
    if client.interface_type == InterfaceType.COAP and not hasattr(client, "coap"):
        raise ValueError("This gurux-dlms version has no CoAP client")
    if settings.signing:
        client.ciphering.signing_key_pair = signing_keys(
            client.ciphering.security_suite
        )
    elif client.authentication == Authentication.HIGH_ECDSA:
        private = GXPkcs8.load(pem_path("Client private key")).private_key
        public = GXx509Certificate.load(pem_path("Meter certificate")).public_key
        client.ciphering.signing_key_pair = (public, private)

    media = ReaderMedia(settings.media)
    optical = settings.client.interface_type == InterfaceType.HDLC_WITH_MODE_E
    cached = not (settings.export or settings.generate) and load_cache(settings)

    unconfirmed = settings.unconfirmed
    if unconfirmed:
        if not cached or not settings.read_objects:
            raise ValueError(
                "-R UnConfirmed requires -g and an existing -o association cache"
            )
        if settings.invocation_counter or client.authentication != Authentication.NONE:
            raise ValueError(
                "Unconfirmed broadcast uses a pre-established association; use -F instead of -v and omit -a"
            )
        client.preEstablishedConnection = True

    async def initialize(_transport):
        await asyncio.sleep(settings.startup_delay / 1000)
        if optical:
            await reader.initialize_optical_head_async()

    options = GXDLMSReaderOptions(
        wait_time=settings.wait_time,
        trace_level=settings.trace if settings.trace >= TraceLevel.INFO else 0,
        association_view_loaded=cached,
        initialize_media_async=initialize,
    )
    async with GXDLMSReader(settings.client, media, options) as reader:
        reader.on_notification = print

        def trace(line):
            if settings.trace == TraceLevel.VERBOSE or not line.startswith(
                ("TX:", "RX:")
            ):
                print(line)

        reader.on_trace = trace
        reader.on_mode_e = lambda transport, operation, rate: mode_e(
            transport, operation, rate, settings.wait_time
        )
        if optical:
            await mode_e(media, ModeEOperation.INIT_MODE_E, 300, settings.wait_time)
        await reader.connect_async(
            GXDLMSConnectOptions(
                wait_time=settings.wait_time,
                invocation_counter=settings.invocation_counter,
                read_association_view=False,
                ignore_snrm_with_pre_established=unconfirmed,
            )
        )
        if unconfirmed:
            await send_unconfirmed(settings, media)
        else:
            await read_meter(settings, reader, cached)


def main(args):
    if not args or any(arg in ("--help", "-?", "/?") for arg in args):
        print(Path(__file__).with_name("cli_help.txt").read_text(encoding="utf-8"))
        return 0 if args else 1
    try:
        asyncio.run(run(GXSettings(args)))
        return 0
    except (KeyboardInterrupt, asyncio.CancelledError):
        return 130
    except (*METER_ERRORS, TypeError) as error:
        print(f"Error: {str(error) or type(error).__name__}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
