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
"""COSEM interface class 62: CompactData."""

import warnings

from .._api_migration import _api_value, _canonical_api

from ..internal._GXLocalizer import _GXLocalizer

from ._cosem_support import _CosemObject, _alias
from ..enums import DataType, ObjectType
from ..enums import ErrorCode
from ..GXByteBuffer import GXByteBuffer
from ..GXArray import GXArray
from ..internal._GXCommon import _GXCommon
from ..internal._GXDataInfo import _GXDataInfo
from ._cosem_support import _read_attribute, _write_value, _structure, _event, _legacy


class GXDLMSCompactData(_CosemObject):
    """Implement CompactData attributes and protocol serialization.

    Fields use snake_case; camelCase properties delegate with a
    DeprecationWarning. See the migration guide for interface aliases.
    """

    @property
    def _ATTRIBUTES(self):
        """Version 1 uses the five-field capture definition with restriction."""
        if self.version == 0:
            return self._BASE_ATTRIBUTES
        return (self._BASE_ATTRIBUTES[0],
                ("capture_objects", "CaptureObjects", "protected_objects"),
                *self._BASE_ATTRIBUTES[2:])


    _BASE_ATTRIBUTES = (
        ("buffer", "Buffer", DataType.OCTET_STRING),
        ("capture_objects", "CaptureObjects", "capture_objects"),
        ("template_id", "TemplateId", DataType.UINT8),
        ("template_description", "TemplateDescription", DataType.OCTET_STRING),
        ("capture_method", "CaptureMethod", DataType.ENUM),
    )
    """Attribute field names, XML tags and nested AXDR types."""
    _METHODS = ("Reset", "Capture")
    """Action labels in protocol index order."""
    _MAX_VERSION = 1
    """Highest supported interface version."""

    _XML_FIELDS = (
        ("Buffer", "buffer", "named", None),
        ("CaptureObjects", "capture_objects", "named", None),
        ("TemplateId", "template_id", "named", None),
        ("TemplateDescription", "template_description", "named", None),
        ("CaptureMethod", "capture_method", "named", None),
    )
    """Reference XML tags, canonical field paths and serialization modes."""

    def __init__(self, ln: str = "0.0.66.0.1.255", sn: int = 0) -> None:
        """Initialize protocol defaults.

        Args:
            ln: Six-component OBIS logical name, or None for an unassigned name.
            sn: Base address for short-name referencing; zero for logical names.
        """
        super().__init__(ObjectType.COMPACT_DATA, ln, sn)
        self.version = 1
        self.buffer = bytearray()
        self.capture_objects = []
        self.template_id = 0
        self.template_description = bytearray()
        self.capture_method = 0

    captureObjects = _alias("capture_objects", "captureObjects")
    templateId = _alias("template_id", "templateId")
    templateDescription = _alias("template_description", "templateDescription")
    captureMethod = _alias("capture_method", "captureMethod")

    def reset(self, client=None):
        """Clear the captured buffer, or encode the reset request for a client."""
        if client is not None:
            return client.method(self, 1, 0, DataType.INT8)
        self.buffer = bytearray()
        return None

    @staticmethod
    def _describe(value, description, contents):
        """Append a compact-array type description and its untagged value."""
        data_type = _GXCommon.get_dlms_data_type(value)
        _api_value(description, "set_uint8", "setUInt8")(data_type)
        if data_type in (DataType.ARRAY, DataType.STRUCTURE):
            if data_type == DataType.ARRAY:
                _api_value(description, "set_uint16", "setUInt16")(len(value))
            else:
                _GXCommon.set_object_count(len(value), description)
            first = None
            for field in value:
                child = GXByteBuffer()
                GXDLMSCompactData._describe(field, child, contents)
                encoded_type = child.array()
                if data_type == DataType.STRUCTURE or first is None:
                    description.set(encoded_type)
                    first = encoded_type
                elif encoded_type != first:
                    raise ValueError(
                        _GXLocalizer.gettext(
                            "Compact arrays require a homogeneous element type."
                        )
                    )
            if data_type == DataType.ARRAY and not value:
                _api_value(description, "set_uint8", "setUInt8")(DataType.NONE)
        else:
            encoded = GXByteBuffer()
            _write_value(None, encoded, data_type, value)
            contents.set(encoded.array()[1:])

    def _capture_values(self, settings, server):
        """Read and select all capture sources before changing the local buffer."""
        fields = []
        for target, capture in self.capture_objects:
            value = _read_attribute(
                settings,
                server,
                target,
                _api_value(capture, "attribute_index", "attributeIndex"),
            )
            if _api_value(capture, "data_index", "dataIndex"):
                if not isinstance(value, (list, tuple)) or not 1 <= _api_value(
                    capture, "data_index", "dataIndex"
                ) <= len(value):
                    raise ValueError(
                        _GXLocalizer.gettext(
                            "Capture data index is outside the source structure."
                        )
                    )
                value = value[_api_value(capture, "data_index", "dataIndex") - 1]
            fields.append(value)
        return _structure(fields)

    def capture(self, client=None, server=None):
        """Capture source attributes locally or encode action 2 for a client.

        Local capture replaces the buffer with untagged compact-array contents.
        Source errors leave the old buffer intact. Server pre/post action and
        read hooks run synchronously; callers must serialize shared access.
        """
        if client is not None:
            return client.method(self, 2, 0, DataType.INT8)
        settings = server.settings if server is not None else None
        event = _event(settings, self, 2)
        if server is not None:
            _api_value(server, "on_pre_action", "onPreAction")([event])
            _api_value(server, "on_pre_read", "onPreRead")([event])
        if not event.handled:
            description, contents = GXByteBuffer(), GXByteBuffer()
            self._describe(
                self._capture_values(settings, server), description, contents
            )
            self.buffer = contents.array()
        if server is not None:
            _api_value(server, "on_post_read", "onPostRead")([event])
            _api_value(server, "on_post_action", "onPostAction")([event])
        return None

    @_canonical_api(
        "updateTemplateDescription",
        "update_template_description",
        "instance",
        {},
        "method",
    )
    def update_template_description(self) -> None:
        """Read current source shapes, replace the template and clear captured data."""
        description, contents = GXByteBuffer(), GXByteBuffer()
        self._describe(self._capture_values(None, None), description, contents)
        self.template_description = description.array()
        self.buffer = bytearray()

    @staticmethod
    def _parse_description(data):
        """Parse one compact-array type description, including nested containers."""
        data_type = DataType(_api_value(data, "get_uint8", "getUInt8")())
        if data_type == DataType.STRUCTURE:
            return (
                "structure",
                [
                    GXDLMSCompactData._parse_description(data)
                    for _ in range(_GXCommon.get_object_count(data))
                ],
            )
        if data_type == DataType.ARRAY:
            count = _api_value(data, "get_uint16", "getUInt16")()
            return ("array", count, GXDLMSCompactData._parse_description(data))
        return data_type

    @staticmethod
    @_canonical_api("getDataTypes", "get_data_types", "static", {}, "method")
    def get_data_types(value) -> list:
        """Decode a template into nested type descriptors; reject trailing bytes."""
        if not value:
            return []
        data = GXByteBuffer(value)
        result = GXDLMSCompactData._parse_description(data)
        if data.position != data.size:
            raise ValueError(
                _GXLocalizer.gettext(
                    "Unexpected bytes after the compact-array template."
                )
            )
        return (
            result[1]
            if isinstance(result, tuple) and result[0] == "structure"
            else [result]
        )

    @staticmethod
    def _read_compact(description, data):
        """Decode an untagged value using an already validated template tree."""
        if isinstance(description, tuple):
            if description[0] == "structure":
                return _structure(
                    [
                        GXDLMSCompactData._read_compact(field, data)
                        for field in description[1]
                    ]
                )
            return GXArray(
                [
                    GXDLMSCompactData._read_compact(description[2], data)
                    for _ in range(description[1])
                ]
            )
        if description == DataType.NONE:
            return None
        info = _GXDataInfo()
        info.type_ = description
        result = _GXCommon.get_data(None, data, info)
        if not info.complete:
            raise ValueError(_GXLocalizer.gettext("Truncated compact-array contents."))
        return result

    @staticmethod
    @_canonical_api("getData", "get_data", "static", {}, "method")
    def get_data(columns, value) -> list:
        """Decode all compact-array rows using a supplied template and buffer."""
        if not columns or not value:
            return []
        template = GXByteBuffer(columns)
        description = GXDLMSCompactData._parse_description(template)
        if template.position != template.size:
            raise ValueError(
                _GXLocalizer.gettext(
                    "Unexpected bytes after the compact-array template."
                )
            )
        data, rows = GXByteBuffer(value), []
        while data.position < data.size:
            position = data.position
            rows.append(GXDLMSCompactData._read_compact(description, data))
            if position == data.position:
                raise ValueError(
                    _GXLocalizer.gettext("The compact-array template consumes no data.")
                )
        return rows

    def invoke(self, settings, e):
        """Execute reset or capture; reject unknown actions and failed reads."""
        if e.index == 1:
            self.reset()
        elif e.index == 2:
            try:
                self.capture(server=e.server)
            except (ValueError, TypeError, IndexError, OverflowError):
                e.error = ErrorCode.UNMATCHED_TYPE
        else:
            e.error = ErrorCode.READ_WRITE_DENIED

    updateTemplateDescription = _legacy("update_template_description")

    @staticmethod
    def getDataTypes(value):
        """Deprecated: use get_data_types with the same template bytes."""
        warnings.warn("Use get_data_types instead.", DeprecationWarning, stacklevel=2)
        return GXDLMSCompactData.get_data_types(value)

    getDataTypes.__func__.__deprecated__ = (
        "getDataTypes is obsolete; use get_data_types instead."
    )

    @staticmethod
    def getData(columns, value):
        """Deprecated: use get_data with the same template and buffer bytes."""
        warnings.warn("Use get_data instead.", DeprecationWarning, stacklevel=2)
        return GXDLMSCompactData.get_data(columns, value)

    getData.__func__.__deprecated__ = "getData is obsolete; use get_data instead."
