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
"""Public protocol APIs for GXDLMSSapAssignment; obsolete spellings remain compatible."""

from .._api_migration import (
    _api_value,
    _canonical_api,
    _deprecated_method,
    _migrated_attribute,
)

from .GXDLMSObject import GXDLMSObject
from .IGXDLMSBase import IGXDLMSBase
from ..enums import ErrorCode
from ..internal._GXCommon import _GXCommon
from ..GXByteBuffer import GXByteBuffer
from ..enums import ObjectType, DataType
from ..internal._GXLocalizer import _GXLocalizer


# pylint: disable=too-many-instance-attributes
class GXDLMSSapAssignment(GXDLMSObject, IGXDLMSBase):
    """
    Online help:
    http://www.gurux.fi/Gurux.DLMS.Objects.GXDLMSSapAssignment
    """

    def __init__(self, ln=None, sn=0):
        """
        Constructor.

        ln : Logical Name of the object.
        sn : Short Name of the object.
        """
        super(GXDLMSSapAssignment, self).__init__(ObjectType.SAP_ASSIGNMENT, ln, sn)
        self.sap_assignment_list = []

    @_canonical_api("getValues", "get_values", "instance", {}, "method")
    def get_values(self):
        """Return native COSEM attribute values in protocol index order."""
        return [self.logical_name, self.sap_assignment_list]

    getValues = _deprecated_method(get_values, "getValues", "get_values")

    @_canonical_api("addSap", "add_sap", "instance", {}, "method")
    def add_sap(self, client, id_, name):
        """Add new SAP item."""
        data = GXByteBuffer()
        _api_value(data, "set_uint8", "setUInt8")(DataType.STRUCTURE)
        # Add structure size.
        _api_value(data, "set_uint8", "setUInt8")(2)
        _GXCommon.set_data(client.settings, data, DataType.UINT16, id_)
        _GXCommon.set_data(client.settings, data, DataType.OCTET_STRING, name.encode())
        return client.method(self, 1, data.array(), DataType.STRUCTURE)

    addSap = _deprecated_method(add_sap, "addSap", "add_sap")

    @_canonical_api("removeSap", "remove_sap", "instance", {}, "method")
    def remove_sap(self, client, name):
        """Remove SAP item."""
        data = GXByteBuffer()
        _api_value(data, "set_uint8", "setUInt8")(DataType.STRUCTURE)
        # Add structure size.
        _api_value(data, "set_uint8", "setUInt8")(2)
        _GXCommon.set_data(client.settings, data, DataType.UINT16, 0)
        _GXCommon.set_data(client.settings, data, DataType.OCTET_STRING, name.encode())
        return client.method(self, 1, data.array(), DataType.STRUCTURE)

    removeSap = _deprecated_method(remove_sap, "removeSap", "remove_sap")

    #
    # Returns collection of attributes to read.  If attribute is static and
    # already read or device is returned HW error it is not returned.
    #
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
        #  LN is static and read only once.
        if all_ or not self.logical_name:
            attributes.append(1)
        #  SapAssignmentList
        if all_ or not self.is_read(2):
            attributes.append(2)
        return attributes

    getAttributeIndexToRead = _deprecated_method(
        get_attribute_index_to_read,
        "getAttributeIndexToRead",
        "get_attribute_index_to_read",
    )

    #
    # Returns amount of attributes.
    #
    @_canonical_api(
        "getAttributeCount", "get_attribute_count", "instance", {}, "method"
    )
    def get_attribute_count(self):
        """Return the number of attributes supported by this object version."""
        return 2

    getAttributeCount = _deprecated_method(
        get_attribute_count, "getAttributeCount", "get_attribute_count"
    )

    #
    # Returns amount of methods.
    #
    @_canonical_api("getMethodCount", "get_method_count", "instance", {}, "method")
    def get_method_count(self):
        """Return the number of methods supported by this object version."""
        return 1

    getMethodCount = _deprecated_method(
        get_method_count, "getMethodCount", "get_method_count"
    )

    @_canonical_api("getNames", "get_names", "instance", {}, "method")
    def get_names(self):
        """Return display labels in COSEM attribute-index order."""
        return (
            _GXLocalizer.gettext("Logical name"),
            _GXLocalizer.gettext("Sap assignment list"),
        )

    getNames = _deprecated_method(get_names, "getNames", "get_names")

    @_canonical_api("getMethodNames", "get_method_names", "instance", {}, "method")
    def get_method_names(self):
        """Return display labels in COSEM method-index order."""
        return (_GXLocalizer.gettext("Connect logical device"),)

    getMethodNames = _deprecated_method(
        get_method_names, "getMethodNames", "get_method_names"
    )

    @_canonical_api("getDataType", "get_data_type", "instance", {}, "method")
    def get_data_type(self, index):
        """Return the DLMS wire type of the requested attribute or value."""
        if index == 1:
            return DataType.OCTET_STRING
        if index == 2:
            return DataType.ARRAY
        raise ValueError("getDataType failed. Invalid attribute index.")

    getDataType = _deprecated_method(get_data_type, "getDataType", "get_data_type")

    #
    # Returns value of given attribute.
    #
    @_canonical_api("getValue", "get_value", "instance", {}, "method")
    def get_value(self, settings, e):
        """Read the requested COSEM attribute and report invalid access in the event."""
        if e.index == 1:
            return _GXCommon.logical_name_to_bytes(self.logical_name)
        if e.index == 2:
            cnt = len(self.sap_assignment_list)
            data = GXByteBuffer()
            _api_value(data, "set_uint8", "setUInt8")(DataType.ARRAY)
            #  Add count
            _GXCommon.set_object_count(cnt, data)
            if cnt != 0:
                for k, v in self.sap_assignment_list:
                    _api_value(data, "set_uint8", "setUInt8")(DataType.STRUCTURE)
                    _api_value(data, "set_uint8", "setUInt8")(2)
                    #  Count
                    _GXCommon.set_data(settings, data, DataType.UINT16, k)
                    _GXCommon.set_data(
                        settings, data, DataType.OCTET_STRING, _GXCommon.get_bytes(v)
                    )
            return data
        e.error = ErrorCode.READ_WRITE_DENIED
        return None

    getValue = _deprecated_method(get_value, "getValue", "get_value")

    #
    # Set value of given attribute.
    #
    @_canonical_api("setValue", "set_value", "instance", {}, "method")
    def set_value(self, settings, e):
        """Assign a decoded COSEM attribute and report invalid access in the event."""
        if e.index == 1:
            self.logical_name = _GXCommon.to_logical_name(e.value)
        elif e.index == 2:
            self.sap_assignment_list = []
            if e.value:
                for item in e.value:
                    str_ = None
                    if isinstance(item[1], bytearray):
                        str_ = _GXCommon.change_type(settings, item[1], DataType.STRING)
                    else:
                        str_ = str(item[1])
                    self.sap_assignment_list.append((item[0], str_))
        else:
            e.error = ErrorCode.READ_WRITE_DENIED

    setValue = _deprecated_method(set_value, "setValue", "set_value")

    def load(self, reader):
        """Restore COSEM attributes from the supplied Gurux XML reader."""
        self.sap_assignment_list = []
        if _api_value(reader, "is_start_element", "isStartElement")(
            "SapAssignmentList", True
        ):
            while _api_value(reader, "is_start_element", "isStartElement")(
                "Item", True
            ):
                sap = _api_value(
                    reader, "read_element_content_as_int", "readElementContentAsInt"
                )("SAP")
                ldn = _api_value(
                    reader,
                    "read_element_content_as_string",
                    "readElementContentAsString",
                )("LDN")
                self.sap_assignment_list.append((sap, ldn))
            _api_value(reader, "read_end_element", "readEndElement")(
                "SapAssignmentList"
            )

    def save(self, writer):
        """Write the current COSEM attributes to the supplied Gurux XML writer."""
        if self.sap_assignment_list:
            _api_value(writer, "write_start_element", "writeStartElement")(
                "SapAssignmentList"
            )
            for k, v in self.sap_assignment_list:
                _api_value(writer, "write_start_element", "writeStartElement")("Item")
                _api_value(writer, "write_element_string", "writeElementString")(
                    "SAP", k
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "LDN", v
                )
                _api_value(writer, "write_end_element", "writeEndElement")()
            _api_value(writer, "write_end_element", "writeEndElement")()

    logical_name, logicalName = _migrated_attribute("logicalName", "logical_name")
    sap_assignment_list, sapAssignmentList = _migrated_attribute(
        "sapAssignmentList", "sap_assignment_list"
    )
