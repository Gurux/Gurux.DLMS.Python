# --------------------------------------------------------------------------
# Gurux Ltd
#
# Copyright (c) Gurux Ltd.
#
# This file is part of Gurux Device Framework.
#
# Commit: $Format:%H$
# Date:   $Format:%cI$
#
# This software is available under either of the following licenses:
#
# 1. GNU General Public License, version 2 only (GPL-2.0-only).
#    See the LICENSE file included with this distribution.
#
# 2. A commercial license granted by Gurux Ltd under a separate written
#    agreement. Use under this option requires a valid commercial license
#    and is governed by the terms of that agreement.
#
# If you have not obtained a commercial license from Gurux Ltd,
# use of this software is governed by GPL-2.0-only.
#
# Commercial licensing: https://www.gurux.fi/
#
# SPDX-License-Identifier: GPL-2.0-only OR LicenseRef-Gurux-Commercial
# --------------------------------------------------------------------------
"""Native transport parsing for offline translator frames and datagrams.

Extraction is side-effect free. Returned frame ends are absolute buffer indices;
SMS and CoAP require the caller to supply one complete datagram. Incomplete
length-delimited frames raise EOFError; malformed headers or checksums raise
ValueError. No live session or external runtime is required.
"""

from html import escape
from typing import Any, Dict, Optional, Tuple

from .GXByteBuffer import GXByteBuffer
from .enums import Command, InterfaceType, TranslatorOutputType


def _view(buffer: Any) -> Tuple[bytes, int]:
    """Return owned used bytes and the caller's current cursor without mutation."""
    if isinstance(buffer, GXByteBuffer):
        return bytes(buffer.array()), buffer.position
    return bytes(buffer), 0


def identify(buffer: Any) -> InterfaceType:
    """Identify a transport header at the current cursor.

    SMS has no distinctive marker and must be requested explicitly. Wrapper
    headers cannot distinguish the PRIME data concentrator profile.
    """
    raw, position = _view(buffer)
    data = raw[position:]
    if not data:
        raise EOFError("Missing transport header")
    if data[0] == 0x7E:
        return InterfaceType.HDLC
    if data[:2] == b"\x00\x01":
        return InterfaceType.WRAPPER
    if data[0] == 2:
        return InterfaceType.PLC
    if len(data) >= 2 and int.from_bytes(data[:2], "big") in _SUBFRAMES:
        return InterfaceType.PLC_HDLC
    if data[0] == 0x68:
        return InterfaceType.WIRED_MBUS
    if len(data) >= 4 and data[0] >> 6 == 1 and data[0] & 15 <= 8:
        return InterfaceType.COAP
    if len(data) >= 2 and data[1] & 15 in (3, 4):
        return InterfaceType.WIRELESS_MBUS
    raise ValueError("Unknown DLMS transport header")


# IEC 61334 MAC subframe sequences, each representing 36 physical bytes.
_SUBFRAMES = {
    0x6C6C: 36,
    0x3A3A: 72,
    0x5656: 108,
    0x7171: 144,
    0x1D1D: 180,
    0x4B4B: 216,
    0x2727: 252,
}


def _require(data: bytes, length: int) -> None:
    """Distinguish a fragmented frame from malformed protocol values."""
    if len(data) < length:
        raise EOFError("Incomplete transport frame")


def _crc16(data: bytes) -> bytes:
    """Return the reflected HDLC CRC as the two transmitted octets."""
    value = 0xFFFF
    for octet in data:
        value ^= octet
        for _ in range(8):
            value = (value >> 1) ^ (0x8408 if value & 1 else 0)
    return ((~value) & 0xFFFF).to_bytes(2, "little")


def _crc24(data: bytes) -> bytes:
    """Return the IEC 61334 S-FSK checksum in transmitted byte order."""
    value = 0
    for octet in data:
        for _ in range(8):
            value >>= 1
            if octet & 0x80:
                value |= 0x80000000
            if value & 0x80:
                value ^= 0xD3B6BA00
            octet <<= 1
    return (value >> 8).to_bytes(3, "big")


def _hdlc(data: bytes) -> Tuple[int, bytes, Dict[str, Any]]:
    """Extract an HDLC information field, validating its addresses and FCS."""
    _require(data, 3)
    if data[0] != 0x7E or data[1] & 0xF0 != 0xA0:
        raise ValueError("Invalid HDLC header")
    length = ((data[1] & 7) << 8) | data[2]
    end = length + 2
    _require(data, end)
    if length < 7 or data[end - 1] != 0x7E:
        raise ValueError("Invalid HDLC frame length")
    if _crc16(data[1 : end - 3]) != data[end - 3 : end - 1]:
        raise ValueError("Invalid HDLC frame checksum")
    cursor = 3
    addresses = []
    for _ in range(2):
        address = 0
        for width in range(4):
            if cursor >= end - 3:
                raise ValueError("Truncated HDLC address")
            octet = data[cursor]
            cursor += 1
            address = (address << 7) | (octet >> 1)
            if octet & 1:
                break
            if width == 3:
                raise ValueError("Unterminated HDLC address")
        addresses.append(address)
    if cursor >= end - 2:
        raise ValueError("Missing HDLC control")
    control = data[cursor]
    cursor += 1
    payload_end = end - 3
    if payload_end > cursor:
        _require(data, cursor + 2)
        if _crc16(data[1:cursor]) != data[cursor : cursor + 2]:
            raise ValueError("Invalid HDLC header checksum")
        cursor += 2
    payload = data[cursor:payload_end]
    has_llc = payload[:3] in (b"\xe6\xe6\x00", b"\xe6\xe7\x00")
    if has_llc:
        payload = payload[3:]
    return (
        end,
        payload,
        {
            "source_address": addresses[1],
            "target_address": addresses[0],
            "frame_id": control,
            "has_llc": has_llc,
            "more_data": bool(data[1] & 8),
            "frame_length": end if payload_end == cursor else end - 3,
        },
    )


def _coap(data: bytes) -> Tuple[int, bytes, Dict[str, Any]]:
    """Decode RFC 7252 variable-length tokens, option extensions and blocks."""
    _require(data, 4)
    token_length = data[0] & 15
    if data[0] >> 6 != 1 or token_length > 8:
        raise ValueError("Invalid CoAP header")
    _require(data, 4 + token_length)
    cursor = 4 + token_length
    metadata = {
        "message_id": int.from_bytes(data[2:4], "big"),
        "code": data[1],
        "type": (data[0] >> 4) & 3,
        "token": int.from_bytes(data[4:cursor], "big"),
        "source_address": 0,
        "target_address": 0,
        "more_data": False,
        "options": {},
    }

    def extension(nibble: int) -> int:
        """Read an option delta or length extension at the owned cursor."""
        nonlocal cursor
        if nibble == 15:
            raise ValueError("Reserved CoAP option nibble")
        if nibble < 13:
            return nibble
        width = 1 if nibble == 13 else 2
        _require(data, cursor + width)
        result = int.from_bytes(data[cursor : cursor + width], "big")
        cursor += width
        return result + (13 if width == 1 else 269)

    number = 0
    while cursor < len(data):
        octet = data[cursor]
        cursor += 1
        if octet == 255:
            if cursor == len(data):
                raise ValueError("Empty CoAP payload marker")
            break
        number += extension(octet >> 4)
        length = extension(octet & 15)
        _require(data, cursor + length)
        value = data[cursor : cursor + length]
        cursor += length
        if number > 65535:
            raise ValueError("CoAP option number overflow")
        metadata["options"].setdefault(number, []).append(value)
        if number in (23, 27):
            block = int.from_bytes(value, "big")
            metadata.update(
                block_number=block >> 4,
                block_size=1 << ((block & 7) + 4),
                more_data=bool(block & 8),
            )
    return len(data), data[cursor:], metadata


def extract_frame(
    buffer: Any, interface: Optional[InterfaceType] = None
) -> Tuple[int, bytes, Dict[str, Any]]:
    """Return absolute frame end, native PDU bytes and transport metadata.

    The buffer cursor is preserved on success and failure. Length-delimited
    frames can be concatenated. For SMS/CoAP, buffer end is the datagram end.
    Raise EOFError for incomplete frames and ValueError for invalid framing.
    """
    raw, position = _view(buffer)
    data = raw[position:]
    interface = identify(buffer) if interface is None else InterfaceType(interface)
    metadata = {"source_address": 0, "target_address": 0, "more_data": False}
    if interface in (InterfaceType.HDLC, InterfaceType.HDLC_WITH_MODE_E):
        end, payload, metadata = _hdlc(data)
    elif interface in (InterfaceType.WRAPPER, InterfaceType.PRIME_DC_WRAPPER):
        _require(data, 8)
        if data[:2] != b"\x00\x01":
            raise ValueError("Invalid wrapper version")
        end = 8 + int.from_bytes(data[6:8], "big")
        _require(data, end)
        payload = data[8:end]
        metadata.update(
            source_address=int.from_bytes(data[2:4], "big"),
            target_address=int.from_bytes(data[4:6], "big"),
        )
    elif interface == InterfaceType.SMS:
        _require(data, 2)
        end, payload = len(data), data[2:]
        metadata.update(source_address=data[1], target_address=data[0])
    elif interface == InterfaceType.COAP:
        end, payload, metadata = _coap(data)
    elif interface == InterfaceType.PLC:
        _require(data, 11)
        if data[0] != 2 or data[8] != 0x90 or data[1] < 11:
            raise ValueError("Invalid PLC LLC header")
        length, padding = data[1], data[7]
        end = length + padding + 2
        _require(data, end)
        if _crc16(data[: end - 2]) != data[end - 2 : end]:
            raise ValueError("Invalid PLC checksum")
        mac = int.from_bytes(data[4:7], "big")
        payload = data[11:length]
        metadata.update(
            source_address=mac >> 12, target_address=mac & 0xFFF, frame_length=length
        )
    elif interface == InterfaceType.PLC_HDLC:
        _require(data, 7)
        end = _SUBFRAMES.get(int.from_bytes(data[:2], "big"))
        if end is None:
            raise ValueError("Invalid PLC S-FSK subframe sequence")
        _require(data, end)
        if _crc24(data[2 : end - 3]) != data[end - 3 : end]:
            raise ValueError("Invalid PLC S-FSK checksum")
        inner_end, payload, inner = _hdlc(data[7 : end - 3])
        if 7 + inner_end + data[6] != end - 3:
            raise ValueError("Invalid PLC S-FSK padding length")
        mac = int.from_bytes(data[3:6], "big")
        metadata.update(inner)
        metadata.update(
            source_address=mac >> 12, target_address=mac & 0xFFF, frame_length=end - 3
        )
    elif interface == InterfaceType.WIRED_MBUS:
        _require(data, 7)
        length = data[1]
        end = length + 6
        _require(data, end)
        if (
            data[0] != 0x68
            or data[2] != length
            or data[3] != 0x68
            or data[end - 1] != 0x16
        ):
            raise ValueError("Invalid wired M-Bus frame")
        if sum(data[4 : end - 2]) & 255 != data[end - 2]:
            raise ValueError("Invalid wired M-Bus checksum")
        _require(data, 9)
        source, target = (data[8], data[7]) if data[4] & 0x40 else (data[7], data[8])
        payload = data[9 : end - 2]
        metadata.update(
            source_address=source,
            target_address=target,
            frame_length=end,
            more_data=data[6] == 0,
        )
    elif interface == InterfaceType.WIRELESS_MBUS:
        _require(data, 17)
        end = data[0] + 1
        if end > len(data) and data[0] == len(data):
            end -= 1
        _require(data, end)
        payload = data[17:end]
        metadata.update(
            source_address=data[15],
            target_address=data[16],
            frame_length=end,
            encryption=data[14] & 7,
        )
    elif interface == InterfaceType.PDU:
        end, payload = len(data), data
    else:
        raise ValueError("Unsupported translator transport interface")
    metadata.update(
        interface_type=interface, payload_length=len(payload), frame_end=position + end
    )
    return position + end, payload, metadata


def _line(name: str, value: Any) -> str:
    """Encode a transport metadata field without permitting XML injection."""
    return f'<{name} Value="{escape(str(value), quote=True)}" />\r\n'


def _control_xml(translator: Any, control: int, payload: bytes) -> str:
    """Render SNRM, UA, disconnect and supervisory frames without a PDU parser."""
    names = {
        0x93: "Snrm",
        0x73: "Ua",
        0x53: "DisconnectRequest",
        0x1F: "DisconnectMode",
        0x97: "UnacceptableFrame",
    }
    name = translator.tags.get(control, names.get(control))
    if name is None:
        return _line("Command", "NextFrame")
    prefix = (
        "x:"
        if translator.output_type == TranslatorOutputType.STANDARD_XML
        and not translator.omit_xml_name_space
        else ""
    )
    fields = ""
    if payload:
        if (
            payload[:2] != b"\x81\x80"
            or len(payload) < 3
            or payload[2] != len(payload) - 3
        ):
            raise ValueError("Invalid HDLC negotiation information")
        cursor = 3
        parameters = {
            5: "MaxInfoTX",
            6: "MaxInfoRX",
            7: "WindowSizeTX",
            8: "WindowSizeRX",
        }
        while cursor < len(payload):
            _require(payload, cursor + 2)
            parameter, width = payload[cursor : cursor + 2]
            cursor += 2
            if parameter not in parameters or width not in (1, 2, 4):
                raise ValueError("Invalid HDLC negotiation parameter")
            _require(payload, cursor + width)
            value = int.from_bytes(payload[cursor : cursor + width], "big")
            cursor += width
            fields += _line(parameters[parameter], value)
    return f"<{prefix}{name}>\r\n{fields}</{prefix}{name}>\r\n"


def _association_title(payload: bytes) -> Optional[bytes]:
    """Read an ACSE calling/responding AP title from bounded BER fields."""
    if not payload or payload[0] not in (0x60, 0x61):
        return None

    def length(cursor, limit):
        if cursor >= limit:
            raise ValueError("Truncated association BER length")
        first = payload[cursor]
        cursor += 1
        if first < 128:
            return first, cursor
        width = first & 127
        if width == 0 or width > 4 or cursor + width > limit:
            raise ValueError("Invalid association BER length")
        return int.from_bytes(payload[cursor : cursor + width], "big"), cursor + width

    size, cursor = length(1, len(payload))
    end = cursor + size
    if end > len(payload):
        raise ValueError("Truncated association BER body")
    wanted = 0xA6 if payload[0] == 0x60 else 0xA4
    while cursor < end:
        tag = payload[cursor]
        size, cursor = length(cursor + 1, end)
        finish = cursor + size
        if finish > end:
            raise ValueError("Truncated association BER field")
        if tag == wanted:
            if cursor >= finish or payload[cursor] != 4:
                raise ValueError("Invalid association AP title")
            size, start = length(cursor + 1, finish)
            if size != 8 or start + size != finish:
                raise ValueError("Invalid association system title")
            return bytes(payload[start:finish])
        cursor = finish
    return None


def _coap_fields(metadata):
    """Render the CoAP method or response and known and unknown options."""
    code = metadata["code"]
    classes = {
        0: "Method",
        2: "Success",
        4: "ClientError",
        5: "ServerError",
        7: "Signaling",
    }
    methods = {
        1: "Get",
        2: "Post",
        3: "Put",
        4: "Delete",
        5: "Fetch",
        6: "Patch",
        7: "IPatch",
    }
    codes = {
        0: methods,
        2: {
            1: "Created",
            2: "Deleted",
            3: "Valid",
            4: "Changed",
            5: "Content",
            31: "Continue",
        },
        4: {
            0: "BadRequest",
            1: "Unauthorized",
            2: "BadOption",
            3: "Forbidden",
            4: "NotFound",
            5: "MethodNotAllowed",
            6: "NotAcceptable",
            8: "RequestEntityIncomplete",
            12: "PreconditionFailed",
            13: "RequestEntityTooLarge",
            15: "UnsupportedContentFormat",
        },
        5: {
            0: "InternalServerError",
            1: "NotImplemented",
            2: "BadGateway",
            3: "ServiceUnavailable",
            4: "GatewayTimeout",
            5: "ProxyingNotSupported",
        },
        7: {1: "CSM", 2: "Ping", 3: "Pong", 4: "Release", 5: "Abort"},
    }
    fields = _line(
        "Code",
        classes.get(code >> 5, str(code >> 5))
        + "."
        + codes.get(code >> 5, {}).get(code & 31, str(code & 31)),
    )
    fields += _line("MessageId", metadata["message_id"])
    fields += _line("Token", format(metadata["token"], "X"))
    options = metadata["options"]
    for option, field in (
        (3, "Host"),
        (7, "Port"),
        (11, "Path"),
        (12, "ContentType"),
        (14, "MaxAge"),
    ):
        if option not in options:
            continue
        values = options[option]
        value = (
            "/".join(item.decode("utf-8") for item in values)
            if option in (3, 11)
            else int.from_bytes(values[0], "big")
        )
        if option == 12:
            value = {10001: "ApplicationOscore"}.get(value, value)
        fields += _line(field, value)
    if metadata["more_data"]:
        block_number = metadata.get("block_number", 0) + 1
        fields += f'<MoreData BlockNumber="{block_number}" />\r\n'
    for option, values in sorted(options.items()):
        if option not in (3, 5, 7, 11, 12, 14, 23, 27):
            for value in values:
                fields += (
                    f'<Unknown Option="{option}" Value="0x{value.hex().upper()}" />\r\n'
                )
    return fields


def hdlc_sequence_comment(control: int) -> str:
    """Return the sequence fields carried by an HDLC I- or S-frame."""
    if control & 3 == 3:
        return ""
    if control & 1:
        label = ("RR", "RNR", "REJ", "SREJ")[(control >> 2) & 3]
    else:
        label = f"N(S): {(control >> 1) & 7}"
    return f"{label} N(R): {control >> 5}"


def _hdlc_comments(translator, metadata):
    """Track retransmissions independently for each end of the HDLC link."""
    control = metadata["frame_id"]
    source = metadata["source_address"]
    # pylint: disable-next=protected-access
    last = translator._hdlc_last_information
    if control in (0x93, 0x73):
        last.clear()
    if control & 3 == 3:
        label = {
            0x93: "SNRM frame.",
            0x73: "UA frame.",
            0x53: "Disconnect Request frame.",
            0x1F: "Disconnect mode.",
            0x13: "Notification frame.",
        }.get(control, "U frame.")
        return f"<!-- {label} -->\r\n"
    text = ""
    if not control & 1:
        if last.get(source) == control:
            text = "<!-- Repeated I frame. -->\r\n"
        elif source not in last and control in (0x10, 0x30):
            label = "AARQ" if control == 0x10 else "AARE"
            text = f"<!-- {label} frame. -->\r\n"
        # A translator follows a single two-party link.
        if len(last) == 2 and source not in last:
            last.clear()
        last[source] = control
    return text + f"<!-- {hdlc_sequence_comment(control)} -->\r\n"


def _frame_xml(translator, interface, metadata, payload, output):
    """Wrap the translated payload in the selected transport's XML envelope."""
    names = {
        InterfaceType.HDLC: "HDLC",
        InterfaceType.HDLC_WITH_MODE_E: "HDLC",
        InterfaceType.WRAPPER: "WRAPPER",
        InterfaceType.COAP: "CoAP",
        InterfaceType.SMS: "SMS",
        InterfaceType.PRIME_DC_WRAPPER: "WRAPPER",
        InterfaceType.PLC: "Plc",
        InterfaceType.PLC_HDLC: "PlcSFsk",
        InterfaceType.WIRED_MBUS: "WiredMBus",
        InterfaceType.WIRELESS_MBUS: "WirelessMBus",
    }
    name = names[interface]
    size = metadata.get("frame_length", metadata["payload_length"])
    length = (
        format(size, "X")
        if interface in (InterfaceType.HDLC, InterfaceType.HDLC_WITH_MODE_E)
        or getattr(translator, "hex", True)
        else str(size)
    )
    if interface == InterfaceType.COAP:
        fields = _coap_fields(metadata)
    elif interface == InterfaceType.SMS:
        fields = _line("DestinationAP", format(metadata["target_address"], "X"))
        fields += _line("SourceAP", format(metadata["source_address"], "X"))
    elif interface in (InterfaceType.HDLC, InterfaceType.HDLC_WITH_MODE_E):
        fields = _line("TargetAddress", format(metadata["target_address"], "X"))
        fields += _line("SourceAddress", format(metadata["source_address"], "X"))
        if getattr(translator, "comments", False):
            fields += _hdlc_comments(translator, metadata)
        fields += _line("FrameType", format(metadata["frame_id"], "X"))
    else:
        fields = _line("SourceAddress", format(metadata["source_address"], "X"))
        fields += _line(
            (
                "DestinationAddress"
                if interface in (InterfaceType.PLC, InterfaceType.PLC_HDLC)
                else "TargetAddress"
            ),
            format(metadata["target_address"], "X"),
        )
    namespace = (
        ' xmlns:x="http://www.dlms.com/COSEMpdu"'
        if translator.output_type == TranslatorOutputType.STANDARD_XML
        and not translator.omit_xml_name_space
        else ""
    )
    body = (
        output
        if interface in (InterfaceType.HDLC, InterfaceType.HDLC_WITH_MODE_E)
        and (not payload or metadata["more_data"] or metadata.get("raw_fragment"))
        else "<PDU>\r\n" + output + "</PDU>\r\n"
    )
    return f'<{name} len="{length}"{namespace} >\r\n{fields}{body}</{name}>\r\n'

# pylint: disable=too-many-locals
def translate_transport(translator: Any, msg: Any) -> Optional[str]:
    """Translate native framed traffic, or return None for unframed PDU handling.

    On success, consume exactly the selected frame, update message addresses,
    command, fragmentation metadata and XML, and return XML. Caller buffer state
    is unchanged if parsing fails. ``pdu_only`` and XML namespace settings are
    honored by the native PDU translator. A segmented payload is emitted as raw
    bytes until the final frame if ``complete_pdu`` is enabled.
    """
    interface = msg.interface_type
    if interface is None:
        try:
            interface = identify(msg.message)
        except (ValueError, EOFError):
            return None
    if interface == InterfaceType.PDU:
        return None
    end, payload, metadata = extract_frame(msg.message, interface)
    msg.source_address = metadata["source_address"]
    msg.target_address = metadata["target_address"]
    msg.more_data = 2 if metadata["more_data"] else 0
    msg.command = 0
    msg.system_title = None
    key = (
        int(interface),
        metadata["source_address"],
        metadata["target_address"],
        metadata.get("token", 0),
    )
    pending = getattr(translator, "_transport_frames", None)
    if pending is None:
        pending = {}
        # pylint: disable-next=protected-access
        translator._transport_frames = pending
    complete = getattr(translator, "complete_pdu", False)
    if complete and interface == InterfaceType.COAP and "block_number" in metadata:
        offset = metadata["block_number"] * metadata["block_size"]
        if offset != len(pending.get(key, b"")):
            raise ValueError("Out-of-order CoAP block")
    hdlc = interface in (InterfaceType.HDLC, InterfaceType.HDLC_WITH_MODE_E)
    control = metadata.get("frame_id", 0)
    if hdlc and not payload and control & 3 == 1:
        # pylint: disable-next=protected-access
        translator._hdlc_next_frame = not complete
        output = "" if complete else _line("Command", "NextFrame")
    # pylint: disable-next=protected-access
    elif hdlc and payload and translator._hdlc_next_frame and not complete:
        metadata["raw_fragment"] = True
        output = _line("NextFrame", payload.hex().upper())
    elif complete and metadata["more_data"]:
        pending.setdefault(key, bytearray()).extend(payload)
        output = ""
    elif metadata["more_data"] or (
        interface == InterfaceType.COAP and "block_number" in metadata and not complete
    ):
        output = _line(
            "Block" if interface == InterfaceType.COAP else "NextFrame",
            payload.hex().upper(),
        )
    else:
        assembled = complete and key in pending
        if assembled:
            payload = bytes(pending.pop(key)) + payload
        declaration = getattr(translator, "omit_xml_declaration", False)
        try:
            translator.omit_xml_declaration = True
            if hdlc and control & 1:
                output = _control_xml(translator, control, payload)
                msg.command = control
            elif payload:
                try:
                    output = translator.pdu_to_xml(payload)
                except (ValueError, EOFError):
                    # An isolated final I-frame can start mid-APDU. Preserve its
                    # bytes without relaxing validation of a known APDU start.
                    if not hdlc or assembled or metadata["has_llc"]:
                        raise
                    if payload[0] == Command.WRITE_REQUEST:
                        # pylint: disable-next=protected-access
                        output = translator._hdlc_write_request_xml(payload)
                    else:
                        metadata["raw_fragment"] = True
                        output = _line("NextFrame", payload.hex().upper())
            else:
                output = ""
        finally:
            translator.omit_xml_declaration = declaration
        if payload and not (hdlc and control & 1) and not metadata.get("raw_fragment"):
            msg.command = payload[0]
            if payload[0] in (0x60, 0x61):
                msg.system_title = _association_title(payload)
    if getattr(translator, "pdu_only", False):
        result = output
    else:
        result = _frame_xml(translator, interface, metadata, payload, output)
    if hdlc and payload:
        # The last segment is identified by the preceding frame's segmentation bit.
        # pylint: disable-next=protected-access
        translator._hdlc_next_frame = metadata["more_data"] and not complete
    msg.message.position = end
    msg.interface_type = interface
    msg.xml = result
    return result


def clear_transport(translator: Any) -> None:
    """Discard buffered segmented transport payloads when the translator resets."""
    getattr(translator, "_transport_frames", {}).clear()
    # pylint: disable-next=protected-access
    translator._hdlc_last_information.clear()
    # pylint: disable-next=protected-access
    translator._hdlc_next_frame = False
