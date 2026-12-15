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
"""Public protocol APIs for GXDLMSStatusMapping; obsolete spellings remain compatible."""

from .._api_migration import (
    _api_value,
    _canonical_api,
    _deprecated_method,
    _migrated_attribute,
)

from .GXDLMSObject import GXDLMSObject
from .IGXDLMSBase import IGXDLMSBase
from .GXMappingTable import GXMappingTable
from ..enums import DataType, ErrorCode, ObjectType
from ..GXByteBuffer import GXByteBuffer
from ..GXStructure import GXStructure
from ..internal._GXCommon import _GXCommon
from ..internal._GXLocalizer import _GXLocalizer


class GXDLMSStatusMapping(GXDLMSObject, IGXDLMSBase):
    """COSEM status word and reference status mapping table."""

    def __init__(self, ln="0.0.96.5.0.255", sn=0):
        GXDLMSObject.__init__(self, ObjectType.STATUS_MAPPING, ln, sn)
        self.status_word = None
        self.mapping_table = GXMappingTable()

    @_canonical_api("getValues", "get_values", "instance", {}, "method")
    def get_values(self):
        """Return native COSEM attribute values in protocol index order."""
        return [self.logical_name, self.status_word, self.mapping_table]

    getValues = _deprecated_method(get_values, "getValues", "get_values")

    def invoke(self, settings, e):
        e.error = ErrorCode.READ_WRITE_DENIED
        return None

    @_canonical_api(
        "getAttributeIndexToRead",
        "get_attribute_index_to_read",
        "instance",
        {},
        "method",
    )
    def get_attribute_index_to_read(self, all_):
        """Select readable attributes using the access flags and prior read state."""
        attributes = []
        if all_ or not self.logical_name:
            attributes.append(1)
        if all_ or self.can_read(2):
            attributes.append(2)
        if all_ or self.can_read(3):
            attributes.append(3)
        return attributes

    getAttributeIndexToRead = _deprecated_method(
        get_attribute_index_to_read,
        "getAttributeIndexToRead",
        "get_attribute_index_to_read",
    )

    @_canonical_api("getNames", "get_names", "instance", {}, "method")
    def get_names(self):
        """Return display labels in COSEM attribute-index order."""
        return (
            _GXLocalizer.gettext("Logical name"),
            _GXLocalizer.gettext("Status word"),
            _GXLocalizer.gettext("Mapping table"),
        )

    getNames = _deprecated_method(get_names, "getNames", "get_names")

    @_canonical_api("getMethodNames", "get_method_names", "instance", {}, "method")
    def get_method_names(self):
        """Return display labels in COSEM method-index order."""
        return []

    getMethodNames = _deprecated_method(
        get_method_names, "getMethodNames", "get_method_names"
    )

    @_canonical_api(
        "getMaxSupportedVersion", "get_max_supported_version", "instance", {}, "method"
    )
    def get_max_supported_version(self):
        """Return the current max supported version value."""
        return 0

    getMaxSupportedVersion = _deprecated_method(
        get_max_supported_version, "getMaxSupportedVersion", "get_max_supported_version"
    )

    @_canonical_api(
        "getAttributeCount", "get_attribute_count", "instance", {}, "method"
    )
    def get_attribute_count(self):
        """Return the number of attributes supported by this object version."""
        return 3

    getAttributeCount = _deprecated_method(
        get_attribute_count, "getAttributeCount", "get_attribute_count"
    )

    @_canonical_api("getMethodCount", "get_method_count", "instance", {}, "method")
    def get_method_count(self):
        """Return the number of methods supported by this object version."""
        return 0

    getMethodCount = _deprecated_method(
        get_method_count, "getMethodCount", "get_method_count"
    )

    @_canonical_api("getDataType", "get_data_type", "instance", {}, "method")
    def get_data_type(self, index):
        """Return the DLMS wire type of the requested attribute or value."""
        if index == 1:
            return DataType.OCTET_STRING
        if index == 2:
            dt = super(GXDLMSStatusMapping, self).get_data_type(index)
            if dt == DataType.NONE and self.status_word is not None:
                dt = _GXCommon.get_dlms_data_type(self.status_word)
                if dt == DataType.STRING:
                    dt = DataType.NONE
            return dt
        if index == 3:
            return DataType.STRUCTURE
        raise ValueError("getDataType failed. Invalid attribute index.")

    getDataType = _deprecated_method(get_data_type, "getDataType", "get_data_type")

    @_canonical_api("getUIDataType", "get_ui_data_type", "instance", {}, "method")
    def get_ui_data_type(self, index):
        """Return the display conversion type configured for an attribute."""
        return DataType.NONE if index == 1 else self.get_data_type(index)

    getUIDataType = _deprecated_method(
        get_ui_data_type, "getUIDataType", "get_ui_data_type"
    )

    @_canonical_api("getValue", "get_value", "instance", {}, "method")
    def get_value(self, settings, e):
        """Read the requested COSEM attribute and report invalid access in the event."""
        if e.index == 1:
            return _GXCommon.logical_name_to_bytes(self.logical_name)
        if e.index == 2:
            return self.status_word
        if e.index == 3:
            data = GXByteBuffer()
            _api_value(data, "set_uint8", "setUInt8")(DataType.STRUCTURE)
            _api_value(data, "set_uint8", "setUInt8")(2)
            _GXCommon.set_data(
                settings, data, DataType.UINT8, self.mapping_table.refefence_table_id
            )
            value = self.mapping_table.refefence_table_mapping
            _GXCommon.set_data(
                settings, data, _GXCommon.get_dlms_data_type(value), value
            )
            return data.array()
        e.error = ErrorCode.READ_WRITE_DENIED
        return None

    getValue = _deprecated_method(get_value, "getValue", "get_value")

    @_canonical_api("setValue", "set_value", "instance", {}, "method")
    def set_value(self, settings, e):
        """Assign a decoded COSEM attribute and report invalid access in the event."""
        if e.index == 1:
            self.logical_name = _GXCommon.to_logical_name(e.value)
        elif e.index == 2:
            self.status_word = e.value
        elif e.index == 3:
            if isinstance(e.value, GXStructure) and len(e.value) == 2:
                self.mapping_table.refefence_table_id = e.value[0]
                self.mapping_table.refefence_table_mapping = e.value[1]
            else:
                e.error = ErrorCode.READ_WRITE_DENIED
        else:
            e.error = ErrorCode.READ_WRITE_DENIED

    setValue = _deprecated_method(set_value, "setValue", "set_value")

    def load(self, reader):
        """Restore COSEM attributes from the supplied Gurux XML reader."""
        self.status_word = _api_value(
            reader, "read_element_content_as_object", "readElementContentAsObject"
        )("StatusWord", None, self, 2)
        self.mapping_table.refefence_table_id = (
            _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )("TableId")
            & 0xFF
        )
        self.mapping_table.refefence_table_mapping = _api_value(
            reader, "read_element_content_as_object", "readElementContentAsObject"
        )("RefefenceTableMapping", None, self, 3)

    def save(self, writer):
        """Write the current COSEM attributes to the supplied Gurux XML writer."""
        _api_value(writer, "write_element_object", "writeElementObject")(
            "StatusWord",
            self.status_word,
            self.get_data_type(2),
            self.get_ui_data_type(2),
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "TableId", self.mapping_table.refefence_table_id
        )
        value = self.mapping_table.refefence_table_mapping
        dt = _GXCommon.get_dlms_data_type(value) if value is not None else DataType.NONE
        _api_value(writer, "write_element_object", "writeElementObject")(
            "RefefenceTableMapping", value, dt, DataType.NONE
        )

    @_canonical_api("postLoad", "post_load", "instance", {}, "method")
    def post_load(self, reader):
        """Resolve object references after loading a COSEM collection from XML."""
        pass

    postLoad = _deprecated_method(post_load, "postLoad", "post_load")

    logical_name, logicalName = _migrated_attribute("logicalName", "logical_name")
