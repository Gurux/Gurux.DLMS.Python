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
"""Command line settings for the DeviceAccess sample."""

import re
from dataclasses import dataclass
from enum import IntEnum
from types import SimpleNamespace

from gurux_common.enums import TraceLevel
from gurux_common.io import Parity, StopBits
from gurux_dlms import GXDLMSGateway
from gurux_dlms.enums import (
    Authentication,
    Compression,
    Conformance,
    InterfaceType,
    Security,
    ServiceClass,
    Standard,
)
from gurux_dlms.objects.enums import SecuritySuite
from gurux_dlms.plc.enums import PlcHdlcSourceAddress, PlcSourceAddress
from gurux_dlms.secure import GXDLMSSecureClient
from gurux_net import GXNet
from gurux_net.enums import NetworkType
from gurux_serial import GXSerial


class Signing(IntEnum):
    NONE = 0
    EPHEMERAL_UNIFIED_MODEL = 1
    ONE_PASS_DIFFIE_HELLMAN = 2
    STATIC_UNIFIED_MODEL = 3
    GENERAL_SIGNING = 4


def number(tag, value, low, high):
    if not re.fullmatch(r"[0-9]+", str(value)) or not low <= int(value) <= high:
        raise ValueError(f"-{tag} expects {low} to {high}")
    return int(value)


def enum_value(tag, value, enum):
    for name, item in enum.__members__.items():
        if value.strip().lower().replace("_", "") in (
            name.lower().replace("_", ""),
            str(item.value),
        ):
            return item
    raise ValueError(f"-{tag} expects one of {', '.join(enum.__members__)}")


def logical_name(tag, value):
    fields = value.strip().split(".")
    if len(fields) != 6:
        raise ValueError(f"-{tag} expects six dot-separated bytes")
    return ".".join(str(number(tag, part, 0, 255)) for part in fields)


def hex_bytes(tag, value, length=None):
    value = "".join(value.split()).lower().removeprefix("0x")
    if not value or len(value) % 2 or not re.fullmatch("[a-f0-9]+", value):
        raise ValueError(f"-{tag} expects hexadecimal bytes")
    if length and len(value) != 2 * length:
        raise ValueError(f"-{tag} expects {length} bytes")
    return bytearray.fromhex(value)


def ascii_or_hex(tag, value):
    if value.lower().startswith("0x"):
        return hex_bytes(tag, value)
    return bytearray(value, "ascii")


def serial_media(value, optical):
    parts = value.split(":")
    if len(parts) == 1:
        return GXSerial(value, 300, 7, Parity.EVEN) if optical else GXSerial(value)
    if len(parts) != 3 or not parts[0] or len(parts[2]) < 3:
        raise ValueError("-S expects PORT[:BAUD:FRAMING]")
    port, baud, frame = parts
    return GXSerial(
        port,
        number("S", baud, 1, 2147483647),
        number("S", frame[0], 5, 8),
        enum_value("S", frame[1:-1], Parity),
        StopBits.ONE if number("S", frame[-1], 1, 2) == 1 else StopBits.TWO,
    )


def conformance(value):
    if value.isdecimal():
        return Conformance(number("O", value, 0, 0xFFFFFF))
    flags = Conformance.NONE
    for name in value.split(","):
        flags |= enum_value("O", name, Conformance)
    return flags


def parse_arguments(args):
    """Collect options in command-line order, including repeated -g entries."""
    read_objects = []
    options = {}
    arguments = iter(args)
    for option in arguments:
        if (
            len(option) != 2
            or option[0] != "-"
            or option[1] not in ("hpcsriItaPgSCnvoTABDdlFmEVGMKNWwfLbRuxOzZ")
        ):
            raise ValueError(f"Unknown option {option}")
        tag = option[1]
        value = True if tag in "Iu" else next(arguments, "")
        if value is not True and (
            not value.strip() or re.fullmatch("-[a-zA-Z]", value)
        ):
            raise ValueError(f"Missing value for {option}")
        if tag == "g":
            for entry in re.split("[;,]", value):
                name, _, index = entry.partition(":")
                read_objects.append(
                    (logical_name(tag, name), number(tag, index, 1, 127))
                )
        options[tag] = value
    return options, read_objects


@dataclass(eq=False, repr=False)
class _ReadOptions:
    """Options for the reader, association cache and certificate operations."""

    trace: TraceLevel
    wait_time: int
    startup_delay: int
    output_file: str | None
    invocation_counter: str | None
    export: str | None
    generate: str | None


class GXSettings(_ReadOptions):
    """Parse the same case-sensitive short options as the .NET example."""

    def __init__(self, args):
        options, self.read_objects = parse_arguments(args)
        super().__init__(
            trace=enum_value("t", options.get("t", "Info"), TraceLevel),
            wait_time=number("x", options.get("x", 5000), 1, 2147483647),
            startup_delay=number("z", options.get("z", 1000), 0, 2147483647),
            output_file=options.get("o"),
            invocation_counter=logical_name("v", options["v"]) if "v" in options else None,
            export=logical_name("E", options["E"]) if "E" in options else None,
            generate=logical_name("N", options["N"]) if "N" in options else None,
        )
        if self.export and self.generate:
            raise ValueError("-E and -N are mutually exclusive")

        reference = options.get("r", "ln").lower()
        if reference not in ("sn", "ln"):
            raise ValueError("-r expects sn or ln")
        client = self.client = GXDLMSSecureClient(reference == "ln")
        interface = client.interface_type = enum_value(
            "i", options.get("i", "HDLC"), InterfaceType
        )
        coap = interface == InterfaceType.COAP
        if "S" in options:
            if options.keys() & {"h", "p", "u"}:
                raise ValueError("Cannot combine serial and network options")
            self.media = serial_media(
                options["S"], interface == InterfaceType.HDLC_WITH_MODE_E
            )
        else:
            if not {"h", "p"} <= options.keys():
                raise ValueError("Specify -h HOST -p PORT or -S PORT")
            protocol = NetworkType.UDP if coap or "u" in options else NetworkType.TCP
            self.media = GXNet(
                protocol, options["h"], number("p", options["p"], 1, 65535)
            )

        self._configure_client(options)
        self._security(options)

    @property
    def signing(self):
        """Return the signing mode configured on the secure client."""
        return self.client.ciphering.signing

    @property
    def unconfirmed(self):
        """Whether to send broadcast requests without waiting for replies."""
        return (
            self.client.settings.broadcast
            and self.client.service_class == ServiceClass.UN_CONFIRMED
        )

    def _configure_client(self, options):
        client = self.client
        interface = client.interface_type
        wrapper = interface == InterfaceType.WRAPPER
        coap = interface == InterfaceType.COAP
        client.client_address = number(
            "c", options.get("c", 16), 1, 65535 if wrapper else 255 if coap else 127
        )
        server = 1
        for tag, value in options.items():
            if tag == "s":
                server = number(tag, value, 0, 0xFFFFFFF)
            elif tag == "n":
                server = client.get_server_address_from_serial_number(
                    number(tag, value, 0, 2147483647)
                )
        if "l" in options:
            server = client.get_server_address(
                number("l", options["l"], 0, 16383), number("s", server, 0, 16383)
            )
        client.server_address = number(
            "s", server, 0, 65535 if wrapper else 255 if coap else 0xFFFFFFF
        )
        client.auto_increase_invoke_id = "I" in options
        client.standard = enum_value("d", options.get("d", "DLMS"), Standard)
        client.use_utc2_normal_time = client.standard in (
            Standard.ITALY,
            Standard.INDIA,
            Standard.SAUDI_ARABIA,
        )
        client.manufacturer_id = options.get("L")
        if "G" in options:
            network, _, address = options["G"].partition(":")
            if not address.strip():
                raise ValueError("-G expects ID:ADDRESS")
            gateway = GXDLMSGateway()
            gateway.network_id = number("G", network, 0, 255)
            gateway.physical_device_address = ascii_or_hex("G", address)
            client.gateway = gateway
        if "m" in options or interface in (InterfaceType.PLC, InterfaceType.PLC_HDLC):
            destination = number("m", options.get("m", 0xFFF), 0, 65535)
            if not hasattr(client.settings, "plc"):
                # The two PLC frame encoders use different attribute casing.
                source = (
                    PlcSourceAddress.INITIATOR
                    if interface == InterfaceType.PLC
                    else PlcHdlcSourceAddress.INITIATOR
                )
                client.settings.plc = SimpleNamespace(
                    macSourceAddress=source, MacSourceAddress=source
                )
            client.settings.plc.MacDestinationAddress = destination
            client.settings.plc.macDestinationAddress = destination
        if "R" in options:
            client.service_class = enum_value("R", options["R"], ServiceClass)
        client.settings.broadcast = "R" in options
        if "O" in options:
            client.proposed_conformance = conformance(options["O"])
        if "Z" in options:
            if options["Z"].lower() != "v44":
                raise ValueError("-Z expects v44")
            client.compression_options.algorithm = Compression.V44
        if "W" in options:
            client.set_gbt_window_size(number("W", options["W"], 1, 63))
        hdlc = client.hdlc_settings
        if "w" in options:
            hdlc.window_size_rx = hdlc.window_size_tx = number("w", options["w"], 1, 7)
        if "f" in options:
            hdlc.max_info_rx = hdlc.max_info_tx = number("f", options["f"], 32, 2030)

    def _security(self, options):
        client = self.client
        client.authentication = enum_value(
            "a", options.get("a", "None"), Authentication
        )
        if "P" in options:
            client.password = ascii_or_hex("P", options["P"])
        cipher = client.ciphering
        cipher.security = enum_value("C", options.get("C", "None"), Security)
        client.use_protected_release = bool(cipher.security)
        cipher.security_suite = enum_value(
            "V", options.get("V", "Suite0"), SecuritySuite
        )
        cipher.signing = enum_value("K", options.get("K", "None"), Signing)
        if self.signing not in (Signing.NONE, Signing.GENERAL_SIGNING):
            raise ValueError("-K expects None or GeneralSigning")
        if self.signing and cipher.security_suite == SecuritySuite.SUITE_0:
            raise ValueError("GeneralSigning requires -V Suite1 or Suite2")
        if (self.signing or client.settings.broadcast) and not hasattr(
            cipher, "broadcast_block_cipher_key"
        ):
            raise ValueError("Signing and broadcast require gurux-dlms 1.0.207 or later")
        if client.settings.broadcast and cipher.security:
            if "b" not in options:
                raise ValueError("Protected broadcast requires -b")
            if "D" in options:
                raise ValueError("Protected broadcast cannot use -D")
        if "K" in options:
            client.proposed_conformance |= Conformance.GENERAL_PROTECTION
        if "T" in options:
            cipher.system_title = hex_bytes("T", options["T"], 8)
        if "M" in options:
            client.server_system_title = hex_bytes("M", options["M"], 8)
        if "F" in options:
            cipher.invocation_counter = number("F", options["F"], 0, 0xFFFFFFFF)
        length = 32 if cipher.security_suite == SecuritySuite.SUITE_2 else 16
        for tag, attribute in (
            ("A", "authentication_key"),
            ("B", "block_cipher_key"),
            ("b", "broadcast_block_cipher_key"),
            ("D", "dedicated_key"),
        ):
            if tag in options:
                setattr(cipher, attribute, hex_bytes(tag, options[tag], length))
            if (
                tag in "AB"
                and (cipher.security or client.authentication == Authentication.HIGH_GMAC)
                and len(getattr(cipher, attribute) or b"") != length
            ):
                raise ValueError(f"-{tag} requires {length} bytes")
