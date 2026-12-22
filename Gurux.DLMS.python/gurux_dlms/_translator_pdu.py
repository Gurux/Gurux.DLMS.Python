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
"""Passive native application-PDU codecs for the offline XML translator.

GET, SET, ACTION, ACCESS, short-name read/write and notification grammars share
the existing A-XDR value codec. No server operation, transport I/O or external
runtime is invoked. Unsupported command families return ``None`` so the owning
translator can handle association and cryptographic envelopes. Supported but
malformed messages raise ``ValueError`` without advancing the caller's cursor.
"""

from typing import Any, Optional
from xml.etree import ElementTree as ET
from xml.sax.saxutils import escape, quoteattr

from .GXByteBuffer import GXByteBuffer
from .TranslatorTags import TranslatorTags as T
from .TranslatorSimpleTags import TranslatorSimpleTags
from .TranslatorStandardTags import TranslatorStandardTags
from .enums.TranslatorOutputType import TranslatorOutputType
from .internal._GXCommon import _GXCommon
from .internal._GXDataInfo import _GXDataInfo

# Command octets are kept explicit to preserve compatibility with older enum modules.
_ROOTS = {
    0x05: ("ReadRequest", "readRequest"),
    0x06: ("WriteRequest", "writeRequest"),
    0x0C: ("ReadResponse", "readResponse"),
    0x0D: ("WriteResponse", "writeResponse"),
    0x0F: ("DataNotification", "data-notification"),
    0x10: ("DataNotificationConfirm", "data-notification-confirm"),
    0x18: ("InformationReportRequest", "InformationReport"),
    0xC0: ("GetRequest", "get-request"),
    0xC1: ("SetRequest", "set-request"),
    0xC2: ("EventNotificationRequest", "event-notification-request"),
    0xC3: ("ActionRequest", "action-request"),
    0xC4: ("GetResponse", "get-response"),
    0xC5: ("SetResponse", "set-response"),
    0xC7: ("ActionResponse", "action-response"),
    0xD9: ("AccessRequest", "access-request"),
    0xDA: ("AccessResponse", "access-response"),
}

# These names intentionally retain the case of the standardized XML vocabulary.
_FIELDS = {
    T.ATTRIBUTE_DESCRIPTOR: ("AttributeDescriptor", "cosem-attribute-descriptor"),
    T.CLASS_ID: ("ClassId", "class-id"),
    T.INSTANCE_ID: ("InstanceId", "instance-id"),
    T.ATTRIBUTE_ID: ("AttributeId", "attribute-id"),
    T.METHOD_DESCRIPTOR: ("MethodDescriptor", "cosem-method-descriptor"),
    T.METHOD_ID: ("MethodId", "method-id"),
    T.METHOD_INVOCATION_PARAMETERS: (
        "MethodInvocationParameters",
        "method-invocation-parameters",
    ),
    T.INVOKE_ID: ("InvokeIdAndPriority", "invoke-id-and-priority"),
    T.LONG_INVOKE_ID: ("LongInvokeIdAndPriority", "long-invoke-id-and-priority"),
    T.DATE_TIME: ("DateTime", "date-time"),
    T.TIME: ("DateTime", "time"),
    T.DATA: ("Data", "data"),
    T.VALUE: ("Value", "value"),
    T.VALUE_LIST: ("ValueList", "value-list"),
    T.ATTRIBUTE_VALUE: ("AttributeValue", "attribute-value"),
    T.RESULT: ("Result", "result"),
    T.RETURN_PARAMETERS: ("ReturnParameters", "return-parameters"),
    T.SINGLE_RESPONSE: ("SingleResponse", "single-response"),
    T.DATA_ACCESS_ERROR: ("DataAccessError", "data-access-result"),
    T.DATA_ACCESS_RESULT: ("DataAccessResult", "data-access-result"),
    T.ATTRIBUTE_DESCRIPTOR_LIST: (
        "AttributeDescriptorList",
        "attribute-descriptor-list",
    ),
    T.ATTRIBUTE_DESCRIPTOR_WITH_SELECTION: (
        "AttributeDescriptorWithSelection",
        "Cosem-Attribute-Descriptor-With-Selection",
    ),
    T.ACCESS_SELECTION: ("AccessSelection", "access-selection"),
    T.ACCESS_SELECTOR: ("AccessSelector", "access-selector"),
    T.ACCESS_PARAMETERS: ("AccessParameters", "access-parameters"),
    T.DATA_BLOCK: ("DataBlock", "DataBlock"),
    T.P_BLOCK: ("PBlock", "pblock"),
    T.LAST_BLOCK: ("LastBlock", "last-block"),
    T.BLOCK_NUMBER: ("BlockNumber", "block-number"),
    T.RAW_DATA: ("RawData", "raw-data"),
    T.LIST_OF_VARIABLE_ACCESS_SPECIFICATION: (
        "ListOfVariableAccessSpecification",
        "variable-access-specification",
    ),
    T.VARIABLE_ACCESS_SPECIFICATION: (
        "VariableAccessSpecification",
        "Variable-Access-Specification",
    ),
    T.LIST_OF_DATA: ("ListOfData", "list-of-data"),
    T.NOTIFICATION_BODY: ("NotificationBody", "notification-body"),
    T.DATA_VALUE: ("DataValue", "data-value"),
    T.ACCESS_REQUEST_BODY: ("AccessRequestBody", "access-request-body"),
    T.LIST_OF_ACCESS_REQUEST_SPECIFICATION: (
        "AccessRequestSpecification",
        "access-request-specification",
    ),
    T.ACCESS_REQUEST_SPECIFICATION: (
        "_AccessRequestSpecification",
        "Access-Request-Specification",
    ),
    T.ACCESS_REQUEST_LIST_OF_DATA: (
        "AccessRequestListOfData",
        "access-request-list-of-data",
    ),
    T.ACCESS_RESPONSE_BODY: ("AccessResponseBody", "access-response-body"),
    T.LIST_OF_ACCESS_RESPONSE_SPECIFICATION: (
        "AccessResponseSpecification",
        "access-response-specification",
    ),
    T.ACCESS_RESPONSE_SPECIFICATION: (
        "_AccessResponseSpecification",
        "Access-Response-Specification",
    ),
    T.ACCESS_RESPONSE_LIST_OF_DATA: (
        "AccessResponseListOfData",
        "access-response-list-of-data",
    ),
}

_SUBTYPES = {
    0xC0: {
        1: ("GetRequestNormal", "get-request-normal"),
        2: ("GetRequestForNextDataBlock", "get-request-next"),
        3: ("GetRequestWithList", "get-request-with-list"),
    },
    0xC1: {
        1: ("SetRequestNormal", "set-request-normal"),
        2: ("SetRequestFirstDataBlock", "set-request-first-data-block"),
        3: ("SetRequestWithDataBlock", "set-request-with-data-block"),
        4: ("SetRequestWithList", "set-request-with-list"),
    },
    0xC3: {
        1: ("ActionRequestNormal", "action-request-normal"),
        2: ("ActionRequestForNextPBlock", "action-request-next-pblock"),
        4: ("ActionRequestWithFirstBlock", "action-request-with-first-block"),
        6: ("ActionRequestWithBlock", "action-request-with-list-and-block"),
    },
    0xC4: {
        1: ("GetResponseNormal", "get-response-normal"),
        2: ("GetResponsewithDataBlock", "get-response-with-data-block"),
        3: ("GetResponseWithList", "get-response-with-list"),
    },
    0xC5: {
        1: ("SetResponseNormal", "set-response-normal"),
        2: ("SetResponseDataBlock", "set-response-datablock"),
        3: ("SetResponseWithLastDataBlock", "set-response-with-last-data-block"),
        4: (
            "SetResponseWithLastDataBlockWithList",
            "set-response-with-last-data-block-with-list",
        ),
        5: ("SetResponseWithList", "set-response-with-list"),
    },
    0xC7: {
        1: ("ActionResponseNormal", "action-response-normal"),
        2: ("ActionResponseWithPBlock", "action-response-with-pblock"),
        4: ("ActionResponseNextBlock", "action-response-next-pblock"),
    },
}

_NAMESPACE = "http://www.dlms.com/COSEMpdu"


def _local(node: Any) -> str:
    """Return an ElementTree element's local name without changing its case."""
    return node.tag.rsplit("}", 1)[-1].split(":")[-1]


def _count(value: int) -> bytes:
    """Encode a bounded canonical A-XDR length or element count."""
    if not 0 <= value <= 0xFFFFFFFF:
        raise ValueError("Invalid A-XDR count")
    if value < 128:
        return bytes((value,))
    width = max(1, (value.bit_length() + 7) // 8)
    return bytes((0x80 | width,)) + value.to_bytes(width, "big")


# pylint: disable=too-many-public-methods
class _PduCodec:
    """Own one synchronous codec operation and its bounded input cursor."""

    def __init__(self, translator: Any, raw: bytes = b"") -> None:
        """Borrow formatting settings and own the operation's input bytes."""
        self.translator = translator
        self.raw = bytes(raw)
        self.position = 0
        self.simple = translator.output_type == TranslatorOutputType.SIMPLE_XML
        self.error_tags = (
            TranslatorSimpleTags if self.simple else TranslatorStandardTags
        )

    def name(self, identifier: int, names: Any = None) -> str:
        """Resolve a canonical protocol name in the selected XML dialect."""
        if names is None:
            names = _FIELDS.get(identifier) or _ROOTS.get(identifier)
        if names is not None:
            return names[0 if self.simple else 1]
        result = self.translator.tags.get(identifier)
        if not result:
            raise ValueError("Unknown translator tag")
        return result

    def matches(self, node: Any, identifier: int, names: Any = None) -> bool:
        """Match canonical and existing library aliases without ignoring standard XML case."""
        expected = [self.name(identifier, names)]
        old = self.translator.tags.get(identifier)
        if old:
            expected.append(old)
        if identifier == T.DATE_TIME:
            expected.append("DateTime" if self.simple else "time")
        if identifier == T.DATA_ACCESS_RESULT and self.simple:
            expected.append("DataAccessError")
        actual = _local(node)
        if self.simple:
            return actual.lower() in [item.lower() for item in expected]
        return actual in expected

    def children(self, node: Any, identifier: int) -> list:
        """Select direct semantic fields, excluding comments and unrelated siblings."""
        return [
            item
            for item in node
            if isinstance(item.tag, str) and self.matches(item, identifier)
        ]

    def child(self, node: Any, identifier: int, required: bool = True) -> Any:
        """Read the first direct field, rejecting missing required protocol information."""
        result = self.children(node, identifier)
        if not result:
            if required:
                raise ValueError("Missing protocol field: " + self.name(identifier))
            return None
        return result[0]

    def element(self, identifier: int, names: Any = None) -> Any:
        """Create an unqualified protocol element; serialization owns namespace policy."""
        return ET.Element(self.name(identifier, names))

    def value(self, node: Any) -> str:
        """Read Simple XML attributes or Standard XML character content."""
        return node.get("Value", node.get("value", node.text or "")).strip()

    def scalar(self, identifier: int, value: str, names: Any = None) -> Any:
        """Create a scalar protocol field with dialect-specific value representation."""
        node = self.element(identifier, names)
        if self.simple:
            node.set("Value", str(value))
        else:
            node.text = str(value)
        return node

    def integer(self, identifier: int, value: int, width: int) -> Any:
        """Serialize an unsigned integer without losing long-invoke flag bits."""
        text = (
            f"{value:0{width * 2}X}"
            if self.simple and self.translator.hex
            else str(value)
        )
        return self.scalar(identifier, text)

    def parse_integer(self, node: Any, width: int) -> bytes:
        """Encode a dialect-specific integer with explicit signedness and bounds."""
        value = int(self.value(node), 16 if self.simple and self.translator.hex else 10)
        if not 0 <= value < 1 << (width * 8):
            raise ValueError("Protocol integer is outside its wire range")
        return value.to_bytes(width, "big")

    def number(self, node: Any, identifier: int, width: int) -> bytes:
        """Encode one required numeric child field."""
        return self.parse_integer(self.child(node, identifier), width)

    def octets(self, node: Any) -> bytes:
        """Decode hexadecimal protocol octets, accepting layout spaces only."""
        return bytes.fromhex(self.value(node))

    def take(self, length: int) -> bytes:
        """Consume exactly the requested bytes or reject a truncated PDU."""
        if length < 0 or self.position + length > len(self.raw):
            raise ValueError("Incomplete DLMS PDU")
        result = self.raw[self.position : self.position + length]
        self.position += length
        return result

    def read_number(self, width: int) -> int:
        """Read one unsigned big-endian wire integer."""
        return int.from_bytes(self.take(width), "big")

    def read_bool(self) -> int:
        """Read an A-XDR boolean or optional-presence octet strictly."""
        value = self.read_number(1)
        if value > 1:
            raise ValueError("Invalid optional/boolean field")
        return value

    def read_count(self, bounded: bool = False) -> int:
        """Read a bounded A-XDR count, rejecting indefinite and oversized lengths."""
        value = self.read_number(1)
        if value & 0x80:
            width = value & 0x7F
            if not 1 <= width <= 4:
                raise ValueError("Invalid A-XDR count length")
            value = self.read_number(width)
        if bounded and value > len(self.raw) - self.position:
            raise ValueError("A-XDR count exceeds the remaining PDU")
        return value

    def read_field(self, identifier: int, width: int) -> Any:
        """Decode and format one fixed-width protocol integer."""
        return self.integer(identifier, self.read_number(width), width)

    def date(self, event: bool = False) -> Any:
        """Decode an optional 12-byte datetime while preserving wildcard bytes."""
        length = self.read_count(True)
        if length not in (0, 12):
            raise ValueError("Invalid notification datetime length")
        return self.scalar(
            T.TIME if event else T.DATE_TIME, self.take(length).hex().upper()
        )

    def encode_date(self, node: Any) -> bytes:
        """Encode an optional datetime, including an explicit empty presence field."""
        field = self.child(node, T.DATE_TIME, False)
        value = self.octets(field) if field is not None else b""
        if len(value) not in (0, 12):
            raise ValueError("Invalid notification datetime length")
        return _count(len(value)) + value

    def data(self) -> Any:
        """Decode one typed value using the shared native A-XDR codec."""
        start = self.position
        buffer = GXByteBuffer(self.raw)
        buffer.position = start
        info = _GXDataInfo()
        _GXCommon.get_data(None, buffer, info)
        if not info.complete or buffer.position <= start:
            raise ValueError("Incomplete A-XDR value")
        self.position = buffer.position
        xml = self.translator.data_to_xml(GXByteBuffer(self.raw[start : self.position]))
        # pylint: disable-next=protected-access
        return self.translator._parse_xml_fragment(xml)

    def encode_data(self, node: Any) -> bytes:
        """Encode one typed value, unwrapping standardized Data/Value containers."""
        local = _local(node)
        wrappers = (
            "Data",
            "data",
            "Value",
            "value",
            "DataValue",
            "data-value",
            "AttributeValue",
            "attribute-value",
        )
        if local in wrappers:
            elements = [item for item in node if isinstance(item.tag, str)]
            if len(elements) != 1:
                raise ValueError("Expected one typed data value")
            node = elements[0]
        encoded = self.translator.xml_to_data(ET.tostring(node, encoding="unicode"))
        return bytes(encoded.array())

    def descriptor(self, method: bool = False) -> Any:
        """Decode a COSEM descriptor without executing an object operation."""
        node = self.element(T.METHOD_DESCRIPTOR if method else T.ATTRIBUTE_DESCRIPTOR)
        node.append(self.read_field(T.CLASS_ID, 2))
        node.append(self.scalar(T.INSTANCE_ID, self.take(6).hex().upper()))
        node.append(self.read_field(T.METHOD_ID if method else T.ATTRIBUTE_ID, 1))
        return node

    def encode_descriptor(self, owner: Any, method: bool = False) -> bytes:
        """Encode a COSEM class, logical name and attribute/method index."""
        node = self.child(
            owner, T.METHOD_DESCRIPTOR if method else T.ATTRIBUTE_DESCRIPTOR
        )
        name = self.octets(self.child(node, T.INSTANCE_ID))
        if len(name) != 6:
            raise ValueError("A COSEM logical name must contain six octets")
        return (
            self.number(node, T.CLASS_ID, 2)
            + name
            + self.number(node, T.METHOD_ID if method else T.ATTRIBUTE_ID, 1)
        )

    def selection(self, owner: Any) -> None:
        """Decode the optional selective-access fields following a descriptor."""
        if self.read_bool():
            node = self.element(T.ACCESS_SELECTION)
            node.append(self.read_field(T.ACCESS_SELECTOR, 1))
            parameters = self.element(T.ACCESS_PARAMETERS)
            parameters.append(self.data())
            node.append(parameters)
            owner.append(node)

    def encode_selection(self, owner: Any) -> bytes:
        """Encode the explicit presence byte for optional selective access."""
        node = self.child(owner, T.ACCESS_SELECTION, False)
        if node is None:
            return b"\x00"
        parameters = self.child(node, T.ACCESS_PARAMETERS)
        if len(parameters) != 1:
            raise ValueError("Expected one selective-access parameter")
        return (
            b"\x01"
            + self.number(node, T.ACCESS_SELECTOR, 1)
            + self.encode_data(parameters[0])
        )

    def list_node(self, identifier: int, count: int) -> Any:
        """Create an XML sequence with Simple XML count metadata."""
        node = self.element(identifier)
        if self.simple:
            node.set("Qty", format(count, "02X") if self.translator.hex else str(count))
        return node

    def values(self, identifier: int) -> Any:
        """Decode a counted data list and retain null placeholders and sibling order."""
        count = self.read_count(True)
        node = self.list_node(identifier, count)
        for _ in range(count):
            value = self.data()
            if self.simple:
                node.append(value)
            else:
                wrapper = ET.Element("Data")
                wrapper.append(value)
                node.append(wrapper)
        return node

    def encode_values(self, owner: Any, identifier: int) -> bytes:
        """Encode a counted sequence of data wrappers or direct typed elements."""
        node = self.child(owner, identifier)
        return _count(len(node)) + b"".join(self.encode_data(item) for item in node)

    def status(self, identifier: int = T.RESULT) -> Any:
        """Decode a protocol result octet using the established dialect vocabulary."""
        return self.scalar(
            identifier, self.error_tags.error_code_to_string(self.read_number(1))
        )

    def encode_status(self, node: Any) -> bytes:
        """Encode a named status or reject an unknown access/action result."""
        value = self.error_tags.value_of_error_code(self.value(node))
        if value is None or not 0 <= int(value) <= 255:
            raise ValueError("Unknown protocol result")
        return bytes((int(value),))

    def result_choice(self, owner: Any) -> None:
        """Decode a get-data-result choice without discarding error siblings."""
        choice = self.read_number(1)
        if choice == 0:
            node = self.element(T.DATA)
            node.append(self.data())
            owner.append(node)
        elif choice == 1:
            owner.append(self.status(T.DATA_ACCESS_ERROR))
        else:
            raise ValueError("Invalid data-result choice")

    def encode_choice(self, node: Any) -> bytes:
        """Encode one get-data-result choice, preserving status-only errors."""
        if self.matches(node, T.DATA) or _local(node) == "Data":
            return b"\x00" + self.encode_data(node)
        if self.matches(node, T.DATA_ACCESS_ERROR) or self.matches(
            node, T.DATA_ACCESS_RESULT
        ):
            return b"\x01" + self.encode_status(node)
        raise ValueError("Invalid data-result element")

    def block(self, identifier: int) -> Any:
        """Decode an ACTION/SET block with its exact opaque payload bytes."""
        node = self.element(identifier)
        node.append(self.integer(T.LAST_BLOCK, self.read_bool(), 1))
        node.append(self.read_field(T.BLOCK_NUMBER, 4))
        node.append(
            self.scalar(T.RAW_DATA, self.take(self.read_count(True)).hex().upper())
        )
        return node

    def encode_block(self, node: Any) -> bytes:
        """Encode one parameter block with a canonical payload length."""
        last = self.number(node, T.LAST_BLOCK, 1)
        if last not in (b"\x00", b"\x01"):
            raise ValueError("Invalid last-block flag")
        payload = self.octets(self.child(node, T.RAW_DATA))
        return (
            last + self.number(node, T.BLOCK_NUMBER, 4) + _count(len(payload)) + payload
        )

    def access_descriptors(self) -> Any:
        """Decode counted GET/SET/ACTION descriptors without selection bytes."""
        count = self.read_count(True)
        node = self.list_node(T.LIST_OF_ACCESS_REQUEST_SPECIFICATION, count)
        for _ in range(count):
            service = self.read_number(1)
            if service not in (1, 2, 3):
                raise ValueError("Invalid access request service")
            wrapper = self.element(T.ACCESS_REQUEST_SPECIFICATION)
            item = self.element((0xD9 << 8) | service)
            item.append(self.descriptor(service == 3))
            wrapper.append(item)
            node.append(wrapper)
        return node

    def encode_access_descriptors(self, node: Any) -> bytes:
        """Encode descriptors for ACCESS requests or optional response echoes."""
        output = bytearray(_count(len(node)))
        for wrapper in node:
            if len(wrapper) != 1:
                raise ValueError("Expected one access-request specification")
            item = wrapper[0]
            service = self.access_service(item, False)
            output.append(service)
            output.extend(self.encode_descriptor(item, service == 3))
        return bytes(output)

    def access_service(self, node: Any, response: bool) -> int:
        """Resolve an ACCESS GET/SET/ACTION tag without masking service bits."""
        command = 0xDA if response else 0xD9
        for value in (1, 2, 3):
            if self.matches(node, (command << 8) | value):
                return value
        raise ValueError("Unknown access service element")

    def variable(self) -> Any:
        """Decode a short-name variable-name or parameterized-access specification."""
        choice = self.read_number(1)
        names = {
            2: ("VariableName", "variable-name"),
            4: ("ParameterisedAccess", "parameterized-access"),
            5: ("BlockNumberAccess", "BlockNumberAccess"),
        }
        if choice not in names:
            raise ValueError("Unsupported short-name access specification")
        if choice in (2, 5):
            return self.scalar(
                (0x05 << 8) | choice,
                self._number_text(self.read_number(2), 2),
                names[choice],
            )
        node = self.element((0x05 << 8) | choice, names[choice])
        node.append(
            self.scalar(
                (0x05 << 8) | 2, self._number_text(self.read_number(2), 2), names[2]
            )
        )
        node.append(self.read_field(T.SELECTOR, 1))
        parameter = self.element(T.PARAMETER)
        parameter.append(self.data())
        node.append(parameter)
        return node

    def _number_text(self, value: int, width: int) -> str:
        """Format an internal short-name number in the selected numeric base."""
        return (
            f"{value:0{width * 2}X}"
            if self.simple and self.translator.hex
            else str(value)
        )

    def encode_variable(self, node: Any) -> bytes:
        """Encode a short-name variable reference, including signed standard aliases."""
        local = _local(node)
        normalized = local.lower() if self.simple else local
        variable = "variablename" if self.simple else "variable-name"
        block = "blocknumberaccess" if self.simple else "BlockNumberAccess"
        if normalized in (variable, block):
            number = int(
                self.value(node), 16 if self.simple and self.translator.hex else 10
            )
            if not -32768 <= number <= 65535:
                raise ValueError("Short-name variable is outside its wire range")
            return bytes((2 if normalized == variable else 5,)) + (
                number & 65535
            ).to_bytes(2, "big")
        parameterized = "parameterisedaccess" if self.simple else "parameterized-access"
        if normalized == parameterized:
            variable_node = next(
                (
                    item
                    for item in node
                    if _local(item).lower().replace("-", "") == "variablename"
                ),
                None,
            )
            if variable_node is None:
                raise ValueError("Missing parameterized short-name variable")
            parameter = self.child(node, T.PARAMETER)
            if len(parameter) != 1:
                raise ValueError("Expected one short-name access parameter")
            return (
                b"\x04"
                + self.encode_variable(variable_node)[1:]
                + self.number(node, T.SELECTOR, 1)
                + self.encode_data(parameter[0])
            )
        raise ValueError("Unknown short-name access specification")

    def decode(self, command: int) -> Any:
        """Decode one complete supported application grammar into a passive XML tree."""
        root = self.element(command)
        if command in _SUBTYPES:
            subtype = self.read_number(1)
            names = _SUBTYPES[command].get(subtype)
            if names is None:
                raise ValueError("Unsupported application service subtype")
            body = self.element((command << 8) | subtype, names)
            body.append(self.read_field(T.INVOKE_ID, 1))
            root.append(body)
            self.decode_ln(command, subtype, body)
        elif command in (0xD9, 0xDA):
            root.append(self.read_field(T.LONG_INVOKE_ID, 4))
            root.append(self.date())
            response = command == 0xDA
            body = self.element(
                T.ACCESS_RESPONSE_BODY if response else T.ACCESS_REQUEST_BODY
            )
            if not response or self.read_bool():
                body.append(self.access_descriptors())
            body.append(
                self.values(
                    T.ACCESS_RESPONSE_LIST_OF_DATA
                    if response
                    else T.ACCESS_REQUEST_LIST_OF_DATA
                )
            )
            if response:
                count = self.read_count(True)
                results = self.list_node(T.LIST_OF_ACCESS_RESPONSE_SPECIFICATION, count)
                for _ in range(count):
                    service = self.read_number(1)
                    if service not in (1, 2, 3):
                        raise ValueError("Invalid access-response service")
                    wrapper = self.element(T.ACCESS_RESPONSE_SPECIFICATION)
                    item = self.element((0xDA << 8) | service)
                    item.append(self.status())
                    wrapper.append(item)
                    results.append(wrapper)
                body.append(results)
            root.append(body)
        elif command in (0x0F, 0x10):
            root.append(self.read_field(T.LONG_INVOKE_ID, 4))
            root.append(self.date())
            if command == 0x0F:
                body = self.element(T.NOTIFICATION_BODY)
                value = self.element(T.DATA_VALUE)
                value.append(self.data())
                body.append(value)
                root.append(body)
        elif command == 0xC2:
            root.append(self.read_field(T.INVOKE_ID, 1))
            root.append(self.date(True))
            root.append(self.descriptor())
            value = self.element(T.ATTRIBUTE_VALUE)
            value.append(self.data())
            root.append(value)
        else:
            self.decode_sn(command, root)
        if self.position != len(self.raw):
            raise ValueError("Trailing bytes after application PDU")
        return root

    def decode_ln(self, command: int, subtype: int, body: Any) -> None:
        """Decode logical-name requests, responses, lists and parameter blocks."""
        if command == 0xC0:
            if subtype == 1:
                body.append(self.descriptor())
                self.selection(body)
            elif subtype == 2:
                body.append(self.read_field(T.BLOCK_NUMBER, 4))
            else:
                count = self.read_count(True)
                values = self.list_node(T.ATTRIBUTE_DESCRIPTOR_LIST, count)
                for _ in range(count):
                    item = self.element(T.ATTRIBUTE_DESCRIPTOR_WITH_SELECTION)
                    item.append(self.descriptor())
                    self.selection(item)
                    values.append(item)
                body.append(values)
        elif command == 0xC1:
            if subtype in (1, 2):
                body.append(self.descriptor())
                self.selection(body)
            if subtype == 1:
                value = self.element(T.VALUE)
                value.append(self.data())
                body.append(value)
            elif subtype in (2, 3):
                body.append(self.block(T.DATA_BLOCK))
            else:
                count = self.read_count(True)
                descriptors = self.list_node(T.ATTRIBUTE_DESCRIPTOR_LIST, count)
                for _ in range(count):
                    item = self.element(T.ATTRIBUTE_DESCRIPTOR_WITH_SELECTION)
                    item.append(self.descriptor())
                    self.selection(item)
                    descriptors.append(item)
                body.append(descriptors)
                values = self.values(T.VALUE_LIST)
                if len(values) != count:
                    raise ValueError("SET descriptor/value counts do not match")
                body.append(values)
        elif command == 0xC3:
            if subtype in (1, 4):
                body.append(self.descriptor(True))
            if subtype == 1 and self.read_bool():
                parameters = self.element(T.METHOD_INVOCATION_PARAMETERS)
                parameters.append(self.data())
                body.append(parameters)
            elif subtype == 2:
                body.append(self.read_field(T.BLOCK_NUMBER, 4))
            elif subtype in (4, 6):
                body.append(self.block(T.DATA_BLOCK))
        elif command == 0xC4:
            result = self.element(T.RESULT)
            if subtype == 1:
                self.result_choice(result)
            elif subtype == 2:
                result.append(self.integer(T.LAST_BLOCK, self.read_bool(), 1))
                result.append(self.read_field(T.BLOCK_NUMBER, 4))
                value = self.element(T.RESULT)
                choice = self.read_number(1)
                if choice == 0:
                    value.append(
                        self.scalar(
                            T.RAW_DATA, self.take(self.read_count(True)).hex().upper()
                        )
                    )
                elif choice == 1:
                    value.append(self.status(T.DATA_ACCESS_ERROR))
                else:
                    raise ValueError("Invalid GET block result choice")
                result.append(value)
            else:
                count = self.read_count(True)
                result = self.list_node(T.RESULT, count)
                for _ in range(count):
                    self.result_choice(result)
            body.append(result)
        elif command == 0xC5:
            if subtype in (1, 3):
                body.append(self.status())
            elif subtype in (4, 5):
                count = self.read_count(True)
                results = self.list_node(T.RESULT, count)
                for _ in range(count):
                    results.append(self.status(T.DATA_ACCESS_RESULT))
                body.append(results)
            if subtype in (2, 3, 4):
                body.append(self.read_field(T.BLOCK_NUMBER, 4))
        elif command == 0xC7:
            if subtype == 1:
                owner = body
                if not self.simple:
                    owner = self.element(T.SINGLE_RESPONSE)
                    body.append(owner)
                owner.append(self.status())
                if self.read_bool():
                    result = self.element(T.RETURN_PARAMETERS)
                    self.result_choice(result)
                    owner.append(result)
            elif subtype == 2:
                body.append(self.block(T.P_BLOCK))
            else:
                body.append(self.read_field(T.BLOCK_NUMBER, 4))

    def decode_sn(self, command: int, root: Any) -> None:
        """Decode short-name read/write and information-report sequences."""
        if command == 0x18:
            root.append(self.date())
        if command in (0x05, 0x06, 0x18):
            count = self.read_count(True)
            owner = (
                root
                if command == 0x05
                else self.list_node(T.LIST_OF_VARIABLE_ACCESS_SPECIFICATION, count)
            )
            if command == 0x05 and self.simple:
                root.set("Qty", self._number_text(count, 1))
            for _ in range(count):
                variable = self.variable()
                if not self.simple and command != 0x18:
                    wrapper = self.element(T.VARIABLE_ACCESS_SPECIFICATION)
                    wrapper.append(variable)
                    owner.append(wrapper)
                else:
                    owner.append(variable)
            if owner is not root:
                root.append(owner)
            if command != 0x05:
                root.append(self.values(T.LIST_OF_DATA))
        else:
            count = self.read_count(True)
            if self.simple:
                root.set("Qty", self._number_text(count, 1))
            for _ in range(count):
                if command == 0x0C:
                    owner = root
                    if not self.simple:
                        owner = self.element(T.CHOICE)
                        root.append(owner)
                    self.result_choice(owner)
                else:
                    choice = self.read_number(1)
                    if choice == 0:
                        root.append(ET.Element("Ok"))
                    elif choice == 1:
                        root.append(self.status(T.DATA_ACCESS_ERROR))
                    else:
                        raise ValueError("Invalid short-name write-result choice")

    def subtype(self, command: int, node: Any) -> int:
        """Resolve service subtype names, including retained library aliases."""
        for subtype, names in _SUBTYPES[command].items():
            if self.matches(node, (command << 8) | subtype, names):
                return subtype
        raise ValueError("Unknown application service subtype")

    def encode(self, command: int, root: Any) -> bytes:
        """Encode one complete XML application PDU without applying cryptography."""
        output = bytearray((command,))
        if command in _SUBTYPES:
            if len(root) != 1:
                raise ValueError("Expected exactly one application service subtype")
            body = root[0]
            subtype = self.subtype(command, body)
            output.append(subtype)
            output.extend(self.number(body, T.INVOKE_ID, 1))
            output.extend(self.encode_ln(command, subtype, body))
        elif command in (0xD9, 0xDA):
            output.extend(self.number(root, T.LONG_INVOKE_ID, 4))
            output.extend(self.encode_date(root))
            response = command == 0xDA
            body = self.child(
                root, T.ACCESS_RESPONSE_BODY if response else T.ACCESS_REQUEST_BODY
            )
            descriptors = self.child(
                body, T.LIST_OF_ACCESS_REQUEST_SPECIFICATION, not response
            )
            if response:
                output.append(int(descriptors is not None))
            if descriptors is not None:
                output.extend(self.encode_access_descriptors(descriptors))
            output.extend(
                self.encode_values(
                    body,
                    (
                        T.ACCESS_RESPONSE_LIST_OF_DATA
                        if response
                        else T.ACCESS_REQUEST_LIST_OF_DATA
                    ),
                )
            )
            if response:
                results = self.child(body, T.LIST_OF_ACCESS_RESPONSE_SPECIFICATION)
                output.extend(_count(len(results)))
                for wrapper in results:
                    if len(wrapper) != 1:
                        raise ValueError("Expected one access-response specification")
                    output.append(self.access_service(wrapper[0], True))
                    output.extend(self.encode_status(self.child(wrapper[0], T.RESULT)))
        elif command in (0x0F, 0x10):
            output.extend(self.number(root, T.LONG_INVOKE_ID, 4))
            output.extend(self.encode_date(root))
            if command == 0x0F:
                body = self.child(root, T.NOTIFICATION_BODY)
                output.extend(self.encode_data(self.child(body, T.DATA_VALUE)))
        elif command == 0xC2:
            invoke = self.child(root, T.INVOKE_ID, False)
            output.extend(
                self.parse_integer(invoke, 1) if invoke is not None else b"\xc1"
            )
            output.extend(self.encode_date(root))
            output.extend(self.encode_descriptor(root))
            output.extend(self.encode_data(self.child(root, T.ATTRIBUTE_VALUE)))
        else:
            output.extend(self.encode_sn(command, root))
        return bytes(output)

    def encode_ln(self, command: int, subtype: int, body: Any) -> bytes:
        """Encode logical-name service fields in their defined wire order."""
        output = bytearray()
        if command == 0xC0:
            if subtype == 1:
                output.extend(
                    self.encode_descriptor(body) + self.encode_selection(body)
                )
            elif subtype == 2:
                output.extend(self.number(body, T.BLOCK_NUMBER, 4))
            else:
                descriptors = self.child(body, T.ATTRIBUTE_DESCRIPTOR_LIST)
                output.extend(_count(len(descriptors)))
                for item in descriptors:
                    output.extend(
                        self.encode_descriptor(item) + self.encode_selection(item)
                    )
        elif command == 0xC1:
            if subtype in (1, 2):
                output.extend(
                    self.encode_descriptor(body) + self.encode_selection(body)
                )
            if subtype == 1:
                output.extend(self.encode_data(self.child(body, T.VALUE)))
            elif subtype in (2, 3):
                output.extend(self.encode_block(self.child(body, T.DATA_BLOCK)))
            else:
                descriptors = self.child(body, T.ATTRIBUTE_DESCRIPTOR_LIST)
                values = self.child(body, T.VALUE_LIST)
                if len(descriptors) != len(values):
                    raise ValueError("SET descriptor/value counts do not match")
                output.extend(_count(len(descriptors)))
                for item in descriptors:
                    output.extend(
                        self.encode_descriptor(item) + self.encode_selection(item)
                    )
                output.extend(self.encode_values(body, T.VALUE_LIST))
        elif command == 0xC3:
            if subtype in (1, 4):
                output.extend(self.encode_descriptor(body, True))
            if subtype == 1:
                parameters = self.child(body, T.METHOD_INVOCATION_PARAMETERS, False)
                output.append(int(parameters is not None))
                if parameters is not None:
                    if len(parameters) != 1:
                        raise ValueError("Expected one ACTION argument")
                    output.extend(self.encode_data(parameters[0]))
            elif subtype == 2:
                output.extend(self.number(body, T.BLOCK_NUMBER, 4))
            else:
                output.extend(self.encode_block(self.child(body, T.DATA_BLOCK)))
        elif command == 0xC4:
            result = self.child(body, T.RESULT)
            if subtype == 1:
                if len(result) != 1:
                    raise ValueError("Expected one GET result")
                output.extend(self.encode_choice(result[0]))
            elif subtype == 2:
                last = self.number(result, T.LAST_BLOCK, 1)
                if last not in (b"\x00", b"\x01"):
                    raise ValueError("Invalid last-block flag")
                output.extend(last + self.number(result, T.BLOCK_NUMBER, 4))
                nested = self.child(result, T.RESULT)
                if len(nested) != 1:
                    raise ValueError("Expected one GET block result")
                if self.matches(nested[0], T.RAW_DATA):
                    payload = self.octets(nested[0])
                    output.extend(b"\x00" + _count(len(payload)) + payload)
                else:
                    output.extend(self.encode_choice(nested[0]))
            else:
                output.extend(_count(len(result)))
                for item in result:
                    output.extend(self.encode_choice(item))
        elif command == 0xC5:
            if subtype in (1, 3):
                output.extend(self.encode_status(self.child(body, T.RESULT)))
            elif subtype in (4, 5):
                result = self.child(body, T.RESULT)
                output.extend(_count(len(result)))
                for item in result:
                    output.extend(self.encode_status(item))
            if subtype in (2, 3, 4):
                output.extend(self.number(body, T.BLOCK_NUMBER, 4))
            elif self.child(body, T.BLOCK_NUMBER, False) is not None:
                raise ValueError("Unexpected block number in SET response")
        elif command == 0xC7:
            if subtype == 1:
                owner = self.child(body, T.SINGLE_RESPONSE, False)
                if owner is None:
                    owner = body
                output.extend(self.encode_status(self.child(owner, T.RESULT)))
                parameters = self.child(owner, T.RETURN_PARAMETERS, False)
                output.append(int(parameters is not None))
                if parameters is not None:
                    if len(parameters) != 1:
                        raise ValueError("Expected one ACTION return result")
                    output.extend(self.encode_choice(parameters[0]))
            elif subtype == 2:
                output.extend(self.encode_block(self.child(body, T.P_BLOCK)))
            else:
                output.extend(self.number(body, T.BLOCK_NUMBER, 4))
        return bytes(output)

    def encode_sn(self, command: int, root: Any) -> bytes:
        """Encode short-name read/write lists and information reports."""
        output = bytearray()
        if command == 0x18:
            output.extend(self.encode_date(root))
        if command in (0x05, 0x06, 0x18):
            variables = (
                root
                if command == 0x05
                else self.child(root, T.LIST_OF_VARIABLE_ACCESS_SPECIFICATION)
            )
            output.extend(_count(len(variables)))
            for item in variables:
                if self.matches(item, T.VARIABLE_ACCESS_SPECIFICATION):
                    if len(item) != 1:
                        raise ValueError("Expected one short-name access specification")
                    item = item[0]
                output.extend(self.encode_variable(item))
            if command != 0x05:
                output.extend(self.encode_values(root, T.LIST_OF_DATA))
        else:
            output.extend(_count(len(root)))
            for item in root:
                if command == 0x0C:
                    if self.matches(item, T.CHOICE):
                        if len(item) != 1:
                            raise ValueError("Expected one short-name read result")
                        item = item[0]
                    output.extend(self.encode_choice(item))
                elif _local(item).lower() in ("ok", "success"):
                    output.append(0)
                else:
                    output.extend(b"\x01" + self.encode_status(item))
        return bytes(output)

    def serialize(self, node: Any, fragment: bool = False) -> str:
        """Render XML, optionally omitting document wrappers for recursive translation."""
        prefix = "" if self.simple or self.translator.omit_xml_name_space else "x:"

        def render(element: Any, depth: int) -> str:
            """Render a bounded native XML subtree without mutating namespace registries."""
            if depth > 64:
                raise ValueError("XML data nesting is too deep")
            tag = prefix + _local(element)
            attributes = "".join(
                " " + key + "=" + quoteattr(str(value))
                for key, value in element.attrib.items()
            )
            children = list(element)
            text = element.text or ""
            indent = "  " * depth
            if not children:
                if not text:
                    return indent + "<" + tag + attributes + " />\r\n"
                return (
                    indent
                    + "<"
                    + tag
                    + attributes
                    + ">"
                    + escape(text)
                    + "</"
                    + tag
                    + ">\r\n"
                )
            if text.strip():
                raise ValueError("Unexpected mixed XML protocol content")
            return (
                indent
                + "<"
                + tag
                + attributes
                + ">\r\n"
                + "".join(render(item, depth + 1) for item in children)
                + indent
                + "</"
                + tag
                + ">\r\n"
            )

        result = render(node, 0)
        if not self.simple and not fragment:
            if not self.translator.omit_xml_name_space:
                result = (
                    '<x:xDLMS-APDU xmlns:x="'
                    + _NAMESPACE
                    + '">\r\n'
                    + result
                    + "</x:xDLMS-APDU>\r\n"
                )
            if not self.translator.omit_xml_declaration:
                result = '<?xml version="1.0" encoding="utf-8"?>\r\n' + result
        return result


def pdu_to_xml(
    translator: Any, buffer: GXByteBuffer, fragment: bool = False
) -> Optional[str]:
    """Decode a complete supported application PDU without executing server code.

    ``None`` means the command belongs to another translator subsystem. A
    successful conversion advances ``buffer.position`` to the end of the PDU;
    unsupported or malformed input leaves that position unchanged. ValueError
    reports invalid grammar, inconsistent counts or trailing bytes. This helper
    performs no I/O and retains no shared mutable state. ``fragment=True``
    omits the XML declaration and xDLMS-APDU wrapper for nested/decrypted PDUs;
    field prefixes still follow ``translator.omit_xml_name_space``.
    """
    raw = bytes(buffer.array())[buffer.position :]
    if not raw or raw[0] not in _ROOTS:
        return None
    codec = _PduCodec(translator, raw)
    command = codec.read_number(1)
    node = codec.decode(command)
    result = codec.serialize(node, fragment)
    buffer.position += codec.position
    return result


def xml_to_pdu(translator: Any, node: Any) -> Optional[GXByteBuffer]:
    """Encode one supported XML application PDU into an independent byte buffer.

    Association and protected envelopes return ``None`` for the owning
    translator to process. Input elements are never mutated. Invalid counts,
    missing mandatory fields and integer overflow raise ValueError. Returned
    bytes are plaintext; the owning translator applies configured cryptography.
    """
    while _local(node) in ("xDLMS-APDU", "aCSE-APDU"):
        if len(node) != 1:
            raise ValueError("Expected one application PDU")
        node = node[0]
    codec = _PduCodec(translator)
    for command, names in _ROOTS.items():
        if codec.matches(node, command, names):
            return GXByteBuffer(codec.encode(command, node))
    return None
