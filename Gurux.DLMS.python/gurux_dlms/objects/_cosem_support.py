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
"""Shared AXDR and compatibility support for the additional COSEM classes.

Descriptors retain the wire types of nested fields; Python integers alone
cannot distinguish an unsigned byte from an unsigned 32-bit counter.
"""

import importlib
import datetime
import warnings

from .._api_migration import (
    _api_slot,
    _api_value,
    _canonical_api,
    _deprecated_property,
    _migrated_attribute,
)

from .GXDLMSObject import GXDLMSObject
from .IGXDLMSBase import IGXDLMSBase
from ..GXByteBuffer import GXByteBuffer
from ..GXDateTime import GXDateTime
from ..GXBitString import GXBitString
from ..GXArray import GXArray
from ..GXStructure import GXStructure
from ..enums import DataType, ErrorCode, ObjectType
from ..internal._GXCommon import _GXCommon
from ..internal._GXLocalizer import _GXLocalizer
from ..ValueEventArgs import ValueEventArgs
from ..internal._GXDataInfo import _GXDataInfo
from ..GXDLMSException import GXDLMSException
from .GXDLMSCaptureObject import GXDLMSCaptureObject
from ..GXDate import GXDate
from ..GXTime import GXTime


def _alias(name, old_name):
    """Return an obsolete property delegating all access to its canonical field."""
    return _deprecated_property(None, old_name, name)


def _legacy(name):
    """Return an obsolete method forwarding arguments to its canonical replacement."""
    parts = name.split("_")
    old_name = parts[0] + "".join(part[:1].upper() + part[1:] for part in parts[1:])
    message = old_name + " is obsolete; use " + name + " instead."

    def call(self, *args, **kwargs):
        """Warn at the caller's location and delegate to the snake_case API."""
        warnings.warn(message, DeprecationWarning, stacklevel=2)
        return getattr(self, name)(*args, **kwargs)

    call.__name__ = old_name
    call.__doc__ = f"Deprecated: use :meth:`{name}`; this camelCase API is obsolete."
    call.__deprecated__ = message
    return call


def _data_type(descriptor):
    """Return the outer DLMS type represented by a nested descriptor."""
    if isinstance(descriptor, type) and issubclass(descriptor, _CosemStructure):
        return DataType.STRUCTURE
    if isinstance(descriptor, tuple):
        return DataType.ARRAY if descriptor[0] == "array" else DataType.STRUCTURE
    if descriptor in ("logical_name", "reference", "text", "datetime_octets"):
        return DataType.OCTET_STRING
    if descriptor in ("capture_objects", "protected_objects"):
        return DataType.ARRAY
    return descriptor


def _integer(value, data_type):
    """Convert an integral value, rejecting fractions and wire-width overflow."""
    number = int(value)
    if isinstance(value, float) and number != value:
        raise ValueError(_GXLocalizer.gettext("An integer value is required."))
    widths = {
        DataType.UINT8: (0, 255),
        DataType.ENUM: (0, 255),
        DataType.UINT16: (0, 65535),
        DataType.UINT32: (0, 0xFFFFFFFF),
        DataType.UINT64: (0, 0xFFFFFFFFFFFFFFFF),
        DataType.INT8: (-128, 127),
        DataType.INT16: (-32768, 32767),
        DataType.INT32: (-0x80000000, 0x7FFFFFFF),
        DataType.INT64: (-0x8000000000000000, 0x7FFFFFFFFFFFFFFF),
    }
    lower, upper = widths[data_type]
    if not lower <= number <= upper:
        raise ValueError(
            _GXLocalizer.gettext("The value exceeds its DLMS integer range.")
        )
    return number


def _convert_capture_objects(descriptor, value, settings):
    """Resolve capture sources and validate any protection restrictions."""
    from .._GXObjectFactory import _GXObjectFactory

    result = []
    for item in value or []:
        if not isinstance(item, (list, tuple)) or len(item) != (
            5 if descriptor == "protected_objects" else 4
        ):
            raise ValueError(
                _GXLocalizer.gettext("Invalid capture object definition.")
            )
        class_id = _integer(item[0], DataType.UINT16)
        logical_name = _convert("logical_name", item[1], settings)
        attribute_index = _integer(item[2], DataType.INT8)
        data_index = _integer(item[3], DataType.UINT16)
        target = (
            settings.objects.find_by_ln(class_id, logical_name)
            if settings
            else None
        )
        if target is None:
            target = _GXObjectFactory.create_object(class_id)
            _api_slot(target, "logical_name", "logicalName").value = logical_name
        capture = GXDLMSCaptureObject(attribute_index, data_index)
        if descriptor == "protected_objects":
            restriction_type, restriction = _convert(
                ("structure", (DataType.ENUM, DataType.NONE)), item[4], settings
            )
            if restriction_type not in (0, 1, 2):
                raise ValueError(
                    _GXLocalizer.gettext("Invalid capture restriction type.")
                )
            capture.restriction.type = restriction_type
            if restriction_type:
                bound_type = (
                    DataType.OCTET_STRING
                    if restriction_type == 1
                    else DataType.UINT32
                )
                capture.restriction.from_, capture.restriction.to = _convert(
                    ("structure", (bound_type, bound_type)), restriction, settings
                )
            elif restriction is not None:
                raise ValueError(
                    _GXLocalizer.gettext("A null restriction value is required.")
                )
        result.append((target, capture))
    return result


def _convert(descriptor, value, settings=None):
    """Validate a decoded protocol value and build its native Python model.

    Raises TypeError or ValueError for malformed structures, invalid types or
    integer overflow. No caller-owned object is mutated during validation.
    """
    if descriptor in ("capture_objects", "protected_objects"):
        return _convert_capture_objects(descriptor, value, settings)
    if isinstance(descriptor, type) and issubclass(descriptor, _CosemStructure):
        if isinstance(value, descriptor):
            return value
        return descriptor.from_value(value, settings)
    if isinstance(descriptor, tuple):
        kind, fields = descriptor
        if value is None and kind == "array":
            return []
        if not isinstance(value, (list, tuple)):
            raise TypeError(
                _GXLocalizer.gettext("A DLMS array or structure is required.")
            )
        if kind == "array":
            return [_convert(fields, item, settings) for item in value]
        if len(value) != len(fields):
            raise ValueError(
                _GXLocalizer.gettext("Invalid DLMS structure field count.")
            )
        return [_convert(field, item, settings) for field, item in zip(fields, value)]
    if descriptor == "logical_name":
        if isinstance(value, str):
            _GXCommon.logical_name_to_bytes(value)
            return value
        if not isinstance(value, (bytes, bytearray)) or len(value) != 6:
            raise ValueError(
                _GXLocalizer.gettext("A logical name must contain six octets.")
            )
        return _GXCommon.to_logical_name(value)
    if descriptor == "text":
        return (
            value.decode("ascii")
            if isinstance(value, (bytes, bytearray))
            else str(value or "")
        )
    if descriptor == "datetime_octets":
        return _convert(DataType.DATETIME, value, settings)
    if descriptor == "reference":
        from .GXDLMSTcpUdpSetup import GXDLMSTcpUdpSetup

        if value is None:
            return None
        if isinstance(value, GXDLMSTcpUdpSetup):
            return value
        name = _convert("logical_name", value, settings)
        target = (
            settings.objects.find_by_ln(ObjectType.TCP_UDP_SETUP, name)
            if settings
            else None
        )
        return target if target is not None else GXDLMSTcpUdpSetup(name)
    if descriptor in (DataType.ARRAY, DataType.COMPACT_ARRAY):
        if value is None:
            return []
        if not isinstance(value, (list, tuple)):
            raise TypeError(_GXLocalizer.gettext("A DLMS array is required."))
        return list(value)
    if descriptor == DataType.NONE:
        return value
    if descriptor == DataType.OCTET_STRING:
        if value is None:
            return bytearray()
        if isinstance(value, str):
            return bytearray(value.encode("utf-8"))
        if not isinstance(value, (bytes, bytearray)):
            raise TypeError(_GXLocalizer.gettext("An octet string is required."))
        return bytearray(value)
    if descriptor == DataType.BITSTRING:
        bits = str(value) if value is not None else ""
        if any(bit not in "01" for bit in bits):
            raise ValueError(
                _GXLocalizer.gettext("A bit string may contain only zero and one.")
            )
        return bits
    if descriptor == DataType.BOOLEAN:
        if value not in (0, 1, False, True):
            raise ValueError(_GXLocalizer.gettext("A boolean value is required."))
        return bool(value)
    if descriptor in (DataType.STRING, DataType.STRING_UTF8):
        return (
            value.decode("utf-8")
            if isinstance(value, (bytes, bytearray))
            else str(value or "")
        )
    if descriptor in (DataType.DATETIME, DataType.DATE, DataType.TIME):
        if value is None or isinstance(value, GXDateTime):
            return value
        if isinstance(value, (bytes, bytearray)):
            return _GXCommon.change_type(
                _settings(settings), bytearray(value), descriptor
            )
        return GXDateTime(value)
    if descriptor in (DataType.FLOAT32, DataType.FLOAT64):
        return float(value)
    return _integer(value, descriptor)


def _native(descriptor, value, version=1):
    """Return a typed value suitable for recursive AXDR and XML encoding."""
    if descriptor in ("capture_objects", "protected_objects"):
        result = GXArray()
        for target, capture in value or []:
            fields = [
                _native(
                    DataType.UINT16, _api_value(target, "object_type", "objectType")
                ),
                _GXCommon.logical_name_to_bytes(
                    _api_value(target, "logical_name", "logicalName")
                ),
                _native(
                    DataType.INT8,
                    _api_value(capture, "attribute_index", "attributeIndex"),
                ),
                _native(
                    DataType.UINT16, _api_value(capture, "data_index", "dataIndex")
                ),
            ]
            if descriptor == "protected_objects":
                restriction = capture.restriction
                option = None
                if restriction.type in (1, 2):
                    bound_type = (
                        DataType.OCTET_STRING
                        if restriction.type == 1
                        else DataType.UINT32
                    )
                    option = _structure(
                        [
                            _native(bound_type, restriction.from_),
                            _native(bound_type, restriction.to),
                        ]
                    )
                elif restriction.type != 0:
                    raise ValueError(
                        _GXLocalizer.gettext("Invalid capture restriction type.")
                    )
                fields.append(
                    _structure([_native(DataType.ENUM, restriction.type), option])
                )
            result.append(_structure(fields))
        return result
    if isinstance(descriptor, type) and issubclass(descriptor, _CosemStructure):
        return _as_record(descriptor, value).to_value(version)
    if isinstance(descriptor, tuple):
        kind, fields = descriptor
        if kind == "array":
            return GXArray([_native(fields, item, version) for item in value or []])
        return _structure(
            [_native(field, item, version) for field, item in zip(fields, value)]
        )
    if descriptor == "logical_name":
        return _GXCommon.logical_name_to_bytes(value or "0.0.0.0.0.0")
    if descriptor == "text":
        return bytearray((value or "").encode("ascii"))
    if descriptor == "datetime_octets":
        return _native(DataType.OCTET_STRING, _native(DataType.DATETIME, value))
    if descriptor == "reference":
        return (
            _GXCommon.logical_name_to_bytes(
                _api_value(value, "logical_name", "logicalName")
            )
            if value
            else bytearray(6)
        )
    if descriptor == DataType.NONE:
        return value
    if descriptor in (DataType.DATETIME, DataType.DATE, DataType.TIME):
        if value is None or value.value is None:
            return GXDateTime(datetime.datetime.min)
        return value
    if descriptor == DataType.ARRAY:
        return GXArray(value or [])
    if descriptor == DataType.BITSTRING:
        return GXBitString(str(value or ""))
    if descriptor == DataType.OCTET_STRING:
        if isinstance(value, GXDateTime):
            if value.value is None:
                value = GXDateTime(datetime.datetime.min)
            encoded = GXByteBuffer()
            _GXCommon.set_data(None, encoded, DataType.OCTET_STRING, value)
            return _decode(None, encoded.array())
        return (
            bytearray(value.encode("utf-8"))
            if isinstance(value, str)
            else bytearray(value or [])
        )
    # Preserve the exact nested integer width for _GXCommon.setData.
    wrappers = {
        DataType.ENUM: "GXEnum",
        DataType.UINT8: "GXUInt8",
        DataType.UINT16: "GXUInt16",
        DataType.UINT32: "GXUInt32",
        DataType.UINT64: "GXUInt64",
        DataType.INT8: "GXInt8",
        DataType.INT16: "GXInt16",
        DataType.INT32: "GXInt32",
        DataType.INT64: "GXInt64",
        DataType.FLOAT32: "GXFloat32",
        DataType.FLOAT64: "GXFloat64",
    }
    name = wrappers.get(descriptor)
    if name:
        wrapper = getattr(importlib.import_module("gurux_dlms." + name), name)
        return wrapper(_convert(descriptor, value))
    return value


def _as_record(descriptor, value):
    """Adapt legacy helper records recursively without changing their identities.

    A fresh record is used for encoding, so reading a new COSEM object never
    replaces or modifies a caller-owned legacy helper instance.
    """
    result = descriptor()
    if value is None:
        return result
    for name, tag, child_type in descriptor.field_definitions():
        legacy = tag[0].lower() + tag[1:]
        child = getattr(value, name) if hasattr(value, name) else getattr(value, legacy)
        if isinstance(child_type, type) and issubclass(child_type, _CosemStructure):
            child = _as_record(child_type, child)
        setattr(result, name, child)
    return result


def _structure(fields):
    """Construct the project's GXStructure, whose initializer takes no values."""
    result = GXStructure()
    result.extend(fields)
    return result


def _encode(settings, descriptor, value, version=1):
    """Encode a typed attribute, including the AXDR container tag and count."""
    native = _native(descriptor, value, version)
    buffer = GXByteBuffer()
    data_type = _data_type(descriptor)
    if isinstance(descriptor, type) and getattr(descriptor, "_CHOICE", False):
        data_type = _GXCommon.get_dlms_data_type(native)
    _write_value(settings, buffer, data_type, native)
    return buffer.array()


def _write_value(settings, buffer, data_type, value):
    """Encode nested values while preserving non-byte-aligned bit strings."""
    if hasattr(value, "dlms_type"):
        data_type, value = value.dlms_type, value.value
        if data_type == DataType.COMPACT_ARRAY:
            if (
                not isinstance(value, (bytes, bytearray))
                or not value
                or value[0] != DataType.COMPACT_ARRAY
            ):
                raise ValueError(_GXLocalizer.gettext("Invalid compact array value."))
            _decode(settings, value)
            buffer.set(value)
            return
    if data_type in (DataType.ARRAY, DataType.STRUCTURE):
        _api_value(buffer, "set_uint8", "setUInt8")(data_type)
        _GXCommon.set_object_count(len(value), buffer)
        for item in value:
            _write_value(
                settings,
                buffer,
                (
                    _GXCommon.get_dlms_data_type(item)
                    if not hasattr(item, "dlms_type")
                    else item.dlms_type
                ),
                item,
            )
    else:
        _GXCommon.set_data(
            settings,
            buffer,
            data_type,
            str(value) if isinstance(value, GXBitString) else value,
        )


def _event(settings, target, index, parameters=None):
    """Construct ValueEventArgs even when a local operation has no session."""
    return ValueEventArgs(_settings(settings), target, index, 0, parameters)


def _settings(settings):
    """Supply the existing codec with a session when a local operation has none."""
    from ..GXDLMSSettings import GXDLMSSettings

    return settings if settings is not None else GXDLMSSettings(False, None)


def _decode(settings, encoded):
    """Decode one complete AXDR value and reject truncation or trailing bytes."""
    data = GXByteBuffer(encoded)
    info = _GXDataInfo()
    value = _GXCommon.get_data(_settings(settings), data, info)
    if not info.complete or data.position != data.size:
        raise ValueError(_GXLocalizer.gettext("Incomplete or trailing AXDR data."))
    return value


def _decode_choices(settings, encoded):
    """Decode AXDR while retaining explicit UTF-8, BCD and compact-array choices."""
    from .gx_schc_target_value import GXSchcTargetValue

    data = GXByteBuffer(encoded)

    def read_value():
        """Read one recursively nested value from the shared bounded buffer."""
        start = data.position
        data_type = DataType(_api_value(data, "get_uint8", "getUInt8")())
        if data_type in (DataType.ARRAY, DataType.STRUCTURE):
            count = _GXCommon.get_object_count(data)
            values = [read_value() for _ in range(count)]
            return (
                GXArray(values) if data_type == DataType.ARRAY else _structure(values)
            )
        data.position = start
        info = _GXDataInfo()
        value = _GXCommon.get_data(_settings(settings), data, info)
        if not info.complete:
            raise ValueError(_GXLocalizer.gettext("Incomplete AXDR data."))
        if data_type == DataType.COMPACT_ARRAY:
            return GXSchcTargetValue(
                data_type, bytearray(encoded[start : data.position])
            )
        if data_type in (DataType.STRING_UTF8, DataType.BCD):
            return GXSchcTargetValue(data_type, value)
        return value

    value = read_value()
    if data.position != data.size:
        raise ValueError(_GXLocalizer.gettext("Unexpected bytes after the AXDR value."))
    return value


def _read_attribute(settings, server, target, index):
    """Read a capture source with server hooks and retain its nested wire types."""
    event = _event(settings, target, index)
    if server is not None:
        _api_value(server, "on_pre_read", "onPreRead")([event])
    if not event.handled:
        event.value = _api_value(target, "get_value", "getValue")(settings, event)
    if server is not None:
        _api_value(server, "on_post_read", "onPostRead")([event])
    if event.error:
        raise GXDLMSException(event.error)
    data_type = _api_value(target, "get_data_type", "getDataType")(index)
    if isinstance(event.value, (bytes, bytearray)) and (
        _api_value(event, "byte_array", "byteArray")
        or data_type in (DataType.ARRAY, DataType.STRUCTURE)
    ):
        return _decode(settings, event.value)
    return _native(data_type, event.value)


def _read_xml_value(element):
    """Read a typed Gurux XML subtree without consuming the shared reader cursor."""
    data_type = DataType(int(element.get("Type", "0")))
    if data_type in (DataType.ARRAY, DataType.STRUCTURE):
        values = [_read_xml_value(item) for item in element]
        return GXArray(values) if data_type == DataType.ARRAY else _structure(values)
    text = element.text
    if data_type in (DataType.STRING_UTF8, DataType.BCD, DataType.COMPACT_ARRAY):
        from .gx_schc_target_value import GXSchcTargetValue

        value = (
            GXByteBuffer.hex_to_bytes(text or "")
            if data_type == DataType.COMPACT_ARRAY
            else int(text or "0") if data_type == DataType.BCD else text or ""
        )
        return GXSchcTargetValue(data_type, value)
    if data_type == DataType.NONE:
        return None if text is None else text
    if data_type == DataType.BOOLEAN:
        if text not in ("0", "1", "True", "False", "true", "false"):
            raise ValueError(_GXLocalizer.gettext("A boolean value is required."))
        return text in ("1", "True", "true")
    if data_type in (DataType.STRING, DataType.STRING_UTF8, DataType.BITSTRING):
        return _native(data_type, text or "")
    if data_type == DataType.OCTET_STRING:
        return GXByteBuffer.hex_to_bytes(text or "")
    if data_type in (DataType.DATETIME, DataType.DATE, DataType.TIME):
        if element.get("Raw") is not None:
            raw = GXByteBuffer.hex_to_bytes(element.get("Raw"))
            value = _GXCommon.change_type(_settings(None), raw, data_type)
            if data_type != DataType.TIME:
                year = (raw[0] << 8) | raw[1]
                if 1 <= year < 1900:
                    value.value = value.value.replace(year=year)
            if element.get("Skip") is not None:
                value.skip = int(element.get("Skip"))
            return value

        constructor, pattern = {
            DataType.DATETIME: (GXDateTime, "%m/%d/%Y %H:%M:%S"),
            DataType.DATE: (GXDate, "%m/%d/%Y"),
            DataType.TIME: (GXTime, "%H:%M:%S"),
        }[data_type]
        return constructor(text, pattern)
    return _native(data_type, _convert(data_type, text or "0"))


def _write_xml_value(writer, tag, value):
    """Write typed Gurux XML recursively, preserving nested container types."""
    if hasattr(value, "dlms_type"):
        data_type, value = value.dlms_type, value.value
    else:
        data_type = _GXCommon.get_dlms_data_type(value)
    node = _api_value(writer, "write_start_element", "writeStartElement")(
        tag, "Type", str(int(data_type))
    )
    if data_type in (DataType.ARRAY, DataType.STRUCTURE):
        for item in value:
            _write_xml_value(writer, "Item", item)
    elif data_type in (DataType.OCTET_STRING, DataType.COMPACT_ARRAY):
        node.text = GXByteBuffer.hex(value)
    elif data_type in (DataType.DATETIME, DataType.DATE, DataType.TIME):
        pattern = (
            "%H:%M:%S"
            if data_type == DataType.TIME
            else "%m/%d/%Y" if data_type == DataType.DATE else "%m/%d/%Y %H:%M:%S"
        )
        node.text = _api_value(value, "to_format_meter_string", "toFormatMeterString")(
            pattern
        )
        encoded = GXByteBuffer()
        _write_value(None, encoded, data_type, value)
        node.set("Raw", GXByteBuffer.hex(encoded.array()[1:]))
        node.set("Skip", str(int(value.skip)))
    elif data_type == DataType.BOOLEAN:
        node.text = "1" if value else "0"
    elif value is not None:
        node.text = str(value)
    _api_value(writer, "write_end_element", "writeEndElement")()


class _CosemStructure:
    """Base for small mutable COSEM structure records.

    Subclasses declare ordered (name, XML tag, descriptor) fields. Instances
    are not synchronized; callers sharing them between threads must lock.
    """

    _FIELDS = ()
    """Ordered protocol field descriptors supplied by a concrete record."""

    @classmethod
    def field_definitions(cls, version=1):
        """Return the record fields available in this COSEM version."""
        if version == 0 and cls.__name__ in (
            "GXDLMSHybridRfPosEntry", "GXDLMSHybridRoutingTable"
        ):
            return cls._FIELDS[:7]
        return cls._FIELDS

    def to_value(self, version=1) -> GXStructure:
        """Return typed fields in wire order for the requested class version."""
        fields = self.field_definitions(version)
        return _structure(
            [_native(dt, getattr(self, name), version) for name, _, dt in fields]
        )

    @classmethod
    def from_value(cls, value, settings=None):
        """Build a record from decoded fields; reject partial or extra fields."""
        if not isinstance(value, (list, tuple)) or len(value) != len(cls._FIELDS):
            # Version zero RF records omit the hopping extension.
            if not (
                cls.__name__ in ("GXDLMSHybridRfPosEntry", "GXDLMSHybridRoutingTable")
                and isinstance(value, (list, tuple))
                and len(value) == 7
            ):
                raise ValueError(
                    _GXLocalizer.gettext("Invalid DLMS structure field count.")
                )
        converted = [
            _convert(dt, item, settings) for (_, _, dt), item in zip(cls._FIELDS, value)
        ]
        record = cls()
        for (name, _, _), item in zip(cls._FIELDS, converted):
            setattr(record, name, item)
        return record


class _CosemObject(GXDLMSObject, IGXDLMSBase):
    """Common implementation of the COSEM object interface for typed records.

    Each concrete object provides its own field descriptions and defaults.
    Read/write operations are synchronous, have no transport side effects and
    require external locking when an instance is shared between threads.
    """

    _XML_FIELDS = ()
    """Ordered XML tags, field paths, modes and descriptor overrides."""
    _ATTRIBUTES = ()
    """Ordered (field names, XML tag, descriptor) attribute definitions."""
    _METHODS = ()
    """Action labels in protocol method-index order."""
    _VERSION_COUNTS = ()
    """Optional version-zero attribute and method counts."""
    _MAX_VERSION = 0
    """Highest supported COSEM class version."""

    def field_definitions(self):
        """Return the active COSEM attribute definitions after the logical name."""
        return self._ATTRIBUTES[: self.get_attribute_count() - 1]

    @_canonical_api("getValues", "get_values", "instance", {}, "method")
    def get_values(self) -> list:
        """Return the logical name and native fields in attribute-index order."""
        return [self.logical_name] + [
            self._read_field(fields)
            for fields, _, _ in self.field_definitions()
        ]

    def _read_field(self, fields):
        """Return a single stored field or the fields of a compound attribute."""
        if isinstance(fields, tuple):
            return [getattr(self, name) for name in fields]
        return getattr(self, fields)

    @_canonical_api(
        "getAttributeCount", "get_attribute_count", "instance", {}, "method"
    )
    def get_attribute_count(self) -> int:
        """Return the number of attributes supported by the selected version."""
        if self.version == 0 and self._VERSION_COUNTS:
            return self._VERSION_COUNTS[0]
        return len(self._ATTRIBUTES) + 1

    @_canonical_api("getMethodCount", "get_method_count", "instance", {}, "method")
    def get_method_count(self) -> int:
        """Return the number of actions supported by the selected version."""
        if self.version == 0 and self._VERSION_COUNTS:
            return self._VERSION_COUNTS[1]
        return len(self._METHODS)

    @_canonical_api(
        "getMaxSupportedVersion", "get_max_supported_version", "instance", {}, "method"
    )
    def get_max_supported_version(self) -> int:
        """Return the highest implemented version of this interface class."""
        return self._MAX_VERSION

    @_canonical_api(
        "getAttributeIndexToRead",
        "get_attribute_index_to_read",
        "instance",
        {},
        "method",
    )
    def get_attribute_index_to_read(self, all_: bool) -> list:
        """Return readable indexes; read the static logical name only if needed.

        Args:
            all_: Include every supported attribute regardless of read flags."""
        result = [1] if all_ or not self.logical_name else []
        result.extend(
            index
            for index in range(2, self.get_attribute_count() + 1)
            if all_ or self.can_read(index)
        )
        return result

    @_canonical_api("getNames", "get_names", "instance", {}, "method")
    def get_names(self) -> tuple:
        """Return localized attribute labels in attribute-index order."""
        return (_GXLocalizer.gettext("Logical name"),) + tuple(
            _GXLocalizer.gettext(tag)
            for _, tag, _ in self.field_definitions()
        )

    @_canonical_api("getMethodNames", "get_method_names", "instance", {}, "method")
    def get_method_names(self) -> tuple:
        """Return localized labels for the actions of the selected version."""
        return tuple(
            _GXLocalizer.gettext(name)
            for name in self._METHODS[: self.get_method_count()]
        )

    @_canonical_api("getDataType", "get_data_type", "instance", {}, "method")
    def get_data_type(self, index: int) -> DataType:
        """Return an attribute's wire type; raise ValueError for invalid indexes."""
        if index == 1:
            return DataType.OCTET_STRING
        if not 2 <= index <= self.get_attribute_count():
            raise ValueError(_GXLocalizer.gettext("Invalid attribute index."))
        descriptor = self._ATTRIBUTES[index - 2][2]
        if isinstance(descriptor, type) and getattr(descriptor, "_CHOICE", False):
            return _GXCommon.get_dlms_data_type(
                _native(descriptor, self._read_field(self._ATTRIBUTES[index - 2][0]))
            )
        if descriptor == DataType.NONE:
            declared = GXDLMSObject.get_data_type(self, index)
            return declared or _GXCommon.get_dlms_data_type(
                self._read_field(self._ATTRIBUTES[index - 2][0])
            )
        if (
            type(self).__name__ == "GXDLMSG3PlcHybridRfMacSetup"
            and index == 7
            and self.version == 0
        ):
            return DataType.BITSTRING
        return _data_type(descriptor)

    @_canonical_api("getValue", "get_value", "instance", {}, "method")
    def get_value(self, settings, e):
        """Read an attribute; mark pre-encoded arrays and structures in ``e``.

        Args:
            settings: Session settings supplying date/time conversion options.
            e: ValueEventArgs containing the one-based attribute index.

        Returns:
            A primitive value or complete AXDR container bytes. Invalid indexes
            set READ_WRITE_DENIED and malformed stored values set UNMATCHED_TYPE."""
        if e.index == 1:
            return _GXCommon.logical_name_to_bytes(self.logical_name)
        if not 2 <= e.index <= self.get_attribute_count():
            e.error = ErrorCode.READ_WRITE_DENIED
            return None
        fields, _, descriptor = self._ATTRIBUTES[e.index - 2]
        try:
            value = self._read_field(fields)
            if self.get_data_type(e.index) in (DataType.ARRAY, DataType.STRUCTURE):
                result = _encode(settings, descriptor, value, self.version)
                _api_slot(e, "byte_array", "byteArray").value = True
                return result
            return _native(descriptor, value, self.version)
        except (ValueError, TypeError, OverflowError, AttributeError):
            e.error = ErrorCode.UNMATCHED_TYPE
            return None

    @_canonical_api("setValue", "set_value", "instance", {}, "method")
    def set_value(self, settings, e) -> None:
        """Validate and assign a decoded attribute without partial mutation.

        Invalid indexes set READ_WRITE_DENIED. Invalid values set
        UNMATCHED_TYPE and leave the previous attribute unchanged."""
        if not 1 <= e.index <= self.get_attribute_count():
            e.error = ErrorCode.READ_WRITE_DENIED
            return
        try:
            if e.index == 1:
                self.logical_name = _convert("logical_name", e.value, settings)
                return
            fields, _, descriptor = self._ATTRIBUTES[e.index - 2]
            if (
                isinstance(descriptor, tuple)
                and descriptor[0] == "array"
                and isinstance(descriptor[1], type)
            ):
                record_name = descriptor[1].__name__
                if record_name in (
                    "GXDLMSHybridRfPosEntry",
                    "GXDLMSHybridRoutingTable",
                ):
                    count = len(descriptor[1].field_definitions(self.version))
                    if any(
                        not isinstance(item, (list, tuple)) or len(item) != count
                        for item in e.value or []
                    ):
                        raise ValueError(
                            _GXLocalizer.gettext("Invalid DLMS structure field count.")
                        )
            value = _convert(descriptor, e.value, settings)
            self._validate_attribute(e.index, value)
            if isinstance(fields, tuple):
                for name, item in zip(fields, value):
                    setattr(self, name, item)
            else:
                setattr(self, fields, value)
        except (ValueError, TypeError, OverflowError, AttributeError):
            e.error = ErrorCode.UNMATCHED_TYPE

    def _validate_attribute(self, index, value):
        """Validate object-specific constraints before an attribute is committed."""

    def invoke(self, settings, e):
        """Reject server actions unless a concrete object implements them."""
        e.error = ErrorCode.READ_WRITE_DENIED

    def load(self, reader) -> None:
        """Read typed attribute elements using the existing Gurux XML reader.

        Missing elements retain constructor defaults. Invalid persisted values
        raise ValueError instead of silently assigning a partial structure.
        """
        from ._cosem_xml import load_object

        load_object(self, reader, self._XML_FIELDS)

    def save(self, writer) -> None:
        """Write typed attribute elements using the existing Gurux XML writer."""
        from ._cosem_xml import save_object

        save_object(self, writer, self._XML_FIELDS)

    @_canonical_api("postLoad", "post_load", "instance", {}, "method")
    def post_load(self, reader) -> None:
        """Resolve references to canonical instances after collection loading."""
        for fields, _, descriptor in self._ATTRIBUTES:
            if descriptor == "reference":
                target = getattr(self, fields)
                if target is not None:
                    resolved = reader.objects.find_by_ln(
                        _api_value(target, "object_type", "objectType"),
                        _api_value(target, "logical_name", "logicalName"),
                    )
                    if resolved is not None:
                        setattr(self, fields, resolved)
            elif descriptor in ("capture_objects", "protected_objects"):
                captures = getattr(self, fields)
                for position, (target, capture) in enumerate(captures):
                    resolved = reader.objects.find_by_ln(
                        _api_value(target, "object_type", "objectType"),
                        _api_value(target, "logical_name", "logicalName"),
                    )
                    if resolved is not None:
                        captures[position] = (resolved, capture)

    getValues = _legacy("get_values")
    getAttributeCount = _legacy("get_attribute_count")
    getMethodCount = _legacy("get_method_count")
    getMaxSupportedVersion = _legacy("get_max_supported_version")
    getAttributeIndexToRead = _legacy("get_attribute_index_to_read")
    getNames = _legacy("get_names")
    getMethodNames = _legacy("get_method_names")
    getDataType = _legacy("get_data_type")
    getValue = _legacy("get_value")
    setValue = _legacy("set_value")
    postLoad = _legacy("post_load")

    logical_name, logicalName = _migrated_attribute("logicalName", "logical_name")
