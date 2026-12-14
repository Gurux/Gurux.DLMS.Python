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
"""Public protocol APIs for GXDLMSRegisterActivation; obsolete spellings remain compatible."""

from .._api_migration import (
    _api_slot,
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
from .GXDLMSObjectDefinition import GXDLMSObjectDefinition
from ..internal._GXLocalizer import _GXLocalizer


# pylint: disable=too-many-instance-attributes
class GXDLMSRegisterActivation(GXDLMSObject, IGXDLMSBase):
    """
    Online help:
    http://www.gurux.fi/Gurux.DLMS.Objects.GXDLMSRegisterActivation
    """

    #
    # Constructor.
    #
    # @param ln
    #            Logical Name of the object.
    # @param sn
    #            Short Name of the object.
    #
    def __init__(self, ln=None, sn=0):
        # pylint: disable=super-with-arguments
        """Initialize independent protocol state using the supplied configuration."""
        super(GXDLMSRegisterActivation, self).__init__(
            ObjectType.REGISTER_ACTIVATION, ln, sn
        )
        self.register_assignment = []
        self.mask_list = []
        self.active_mask = bytearray()

    @_canonical_api("addRegister", "add_register", "instance", {}, "method")
    def add_register(self, client, target):
        """Add new register."""
        bb = GXByteBuffer()
        _api_value(bb, "set_uint8", "setUInt8")(DataType.STRUCTURE)
        _api_value(bb, "set_uint8", "setUInt8")(2)
        _GXCommon.set_data(
            None, bb, DataType.UINT16, _api_value(target, "object_type", "objectType")
        )
        _GXCommon.set_data(
            None,
            bb,
            DataType.OCTET_STRING,
            _GXCommon.logical_name_to_bytes(
                _api_value(target, "logical_name", "logicalName")
            ),
        )
        return client.method(self, 1, bb.array(), DataType.ARRAY)

    addRegister = _deprecated_method(add_register, "addRegister", "add_register")

    @_canonical_api("addMask", "add_mask", "instance", {}, "method")
    def add_mask(self, client, name, indexes):
        """Add new register activation mask."""
        bb = GXByteBuffer()
        _api_value(bb, "set_uint8", "setUInt8")(DataType.STRUCTURE)
        _api_value(bb, "set_uint8", "setUInt8")(2)
        _GXCommon.set_data(None, bb, DataType.OCTET_STRING, name)
        _api_value(bb, "set_uint8", "setUInt8")(DataType.ARRAY)
        _api_value(bb, "set_uint8", "setUInt8")(len(indexes))
        for it in indexes:
            _GXCommon.set_data(None, bb, DataType.UINT8, it)
        return client.method(self, 2, bb.array(), DataType.ARRAY)

    addMask = _deprecated_method(add_mask, "addMask", "add_mask")

    @_canonical_api("removeMask", "remove_mask", "instance", {}, "method")
    def remove_mask(self, client, name):
        """Remove register activation mask."""
        return client.method(self, 3, name, DataType.OCTET_STRING)

    removeMask = _deprecated_method(remove_mask, "removeMask", "remove_mask")

    @_canonical_api("getValues", "get_values", "instance", {}, "method")
    def get_values(self):
        """Return native COSEM attribute values in protocol index order."""
        return [
            self.logical_name,
            self.register_assignment,
            self.mask_list,
            self.active_mask,
        ]

    getValues = _deprecated_method(get_values, "getValues", "get_values")

    #
    # Returns collection of attributes to read.  If attribute is static
    #      and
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
        if all_ or not self.is_read(2):
            attributes.append(2)
        #  MaskList
        if all_ or not self.is_read(3):
            attributes.append(3)
        #  ActiveMask
        if all_ or not self.is_read(4):
            attributes.append(4)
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
        return 4

    getAttributeCount = _deprecated_method(
        get_attribute_count, "getAttributeCount", "get_attribute_count"
    )

    #
    # Returns amount of methods.
    #
    @_canonical_api("getMethodCount", "get_method_count", "instance", {}, "method")
    def get_method_count(self):
        """Return the number of methods supported by this object version."""
        return 3

    getMethodCount = _deprecated_method(
        get_method_count, "getMethodCount", "get_method_count"
    )

    @_canonical_api("getNames", "get_names", "instance", {}, "method")
    def get_names(self):
        """Return display labels in COSEM attribute-index order."""
        return (
            _GXLocalizer.gettext("Logical name"),
            _GXLocalizer.gettext("Register assignment"),
            _GXLocalizer.gettext("Mask list"),
            _GXLocalizer.gettext("Active mask"),
        )

    getNames = _deprecated_method(get_names, "getNames", "get_names")

    @_canonical_api("getMethodNames", "get_method_names", "instance", {}, "method")
    def get_method_names(self):
        """Return display labels in COSEM method-index order."""
        return (
            _GXLocalizer.gettext("Add register"),
            _GXLocalizer.gettext("Add mask"),
            _GXLocalizer.gettext("Delete mask"),
        )

    getMethodNames = _deprecated_method(
        get_method_names, "getMethodNames", "get_method_names"
    )

    @_canonical_api("getDataType", "get_data_type", "instance", {}, "method")
    def get_data_type(self, index):
        """Return the DLMS wire type of the requested attribute or value."""
        if index == 1:
            ret = DataType.OCTET_STRING
        elif index == 2:
            ret = DataType.ARRAY
        elif index == 3:
            ret = DataType.ARRAY
        elif index == 4:
            ret = DataType.OCTET_STRING
        else:
            raise ValueError("getDataType failed. Invalid attribute index.")
        return ret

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
            data = GXByteBuffer()
            _api_value(data, "set_uint8", "setUInt8")(DataType.ARRAY)
            if not self.register_assignment:
                _api_value(data, "set_uint8", "setUInt8")(0)
            else:
                _api_value(data, "set_uint8", "setUInt8")(len(self.register_assignment))
                for it in self.register_assignment:
                    _api_value(data, "set_uint8", "setUInt8")(DataType.STRUCTURE)
                    _api_value(data, "set_uint8", "setUInt8")(2)
                    _GXCommon.set_data(
                        settings,
                        data,
                        DataType.UINT16,
                        _api_value(it, "object_type", "objectType"),
                    )
                    _GXCommon.set_data(
                        settings,
                        data,
                        DataType.OCTET_STRING,
                        _GXCommon.logical_name_to_bytes(
                            _api_value(it, "logical_name", "logicalName")
                        ),
                    )
            return data
        if e.index == 3:
            data = GXByteBuffer()
            _api_value(data, "set_uint8", "setUInt8")(DataType.ARRAY)
            _api_value(data, "set_uint8", "setUInt8")(len(self.mask_list))
            for k, v in self.mask_list:
                _api_value(data, "set_uint8", "setUInt8")(DataType.STRUCTURE)
                _api_value(data, "set_uint8", "setUInt8")(2)
                _GXCommon.set_data(settings, data, DataType.OCTET_STRING, k)
                _api_value(data, "set_uint8", "setUInt8")(DataType.ARRAY)
                _api_value(data, "set_uint8", "setUInt8")(len(v))
                for b in v:
                    _GXCommon.set_data(settings, data, DataType.UINT8, b)
            return data
        if e.index == 4:
            return self.active_mask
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
            self.register_assignment = []
            if e.value:
                for it in e.value:
                    item = GXDLMSObjectDefinition()
                    _api_slot(item, "object_type", "objectType").value = ObjectType(
                        it[0]
                    )
                    _api_slot(item, "logical_name", "logicalName").value = (
                        _GXCommon.to_logical_name(it[1])
                    )
                    self.register_assignment.append(item)
        elif e.index == 3:
            self.mask_list = []
            if e.value:
                for it in e.value:
                    self.mask_list.append((it[0], it[1]))
        elif e.index == 4:
            if not e.value:
                self.active_mask = None
            else:
                self.active_mask = e.value
        else:
            e.error = ErrorCode.READ_WRITE_DENIED

    setValue = _deprecated_method(set_value, "setValue", "set_value")

    def load(self, reader):
        """Restore COSEM attributes from the supplied Gurux XML reader."""
        self.register_assignment = []
        if _api_value(reader, "is_start_element", "isStartElement")(
            "RegisterAssignment", True
        ):
            while _api_value(reader, "is_start_element", "isStartElement")(
                "Item", True
            ):
                it = GXDLMSObjectDefinition()
                _api_slot(it, "object_type", "objectType").value = ObjectType(
                    _api_value(
                        reader, "read_element_content_as_int", "readElementContentAsInt"
                    )("ObjectType")
                )
                _api_slot(it, "logical_name", "logicalName").value = _api_value(
                    reader,
                    "read_element_content_as_string",
                    "readElementContentAsString",
                )("LN")
                self.register_assignment.append(it)
        self.mask_list = []
        if _api_value(reader, "is_start_element", "isStartElement")("MaskList", True):
            while _api_value(reader, "is_start_element", "isStartElement")(
                "Item", True
            ):
                mask = GXByteBuffer.hex_to_bytes(
                    _api_value(
                        reader,
                        "read_element_content_as_string",
                        "readElementContentAsString",
                    )("Mask")
                )
                str_ = _api_value(
                    reader,
                    "read_element_content_as_string",
                    "readElementContentAsString",
                )("Index")
                i = GXByteBuffer.hex_to_bytes(str_.replace(";", " "))
                self.mask_list.append((mask, i))
            _api_value(reader, "read_end_element", "readEndElement")("MaskList")
        self.active_mask = GXByteBuffer.hex_to_bytes(
            _api_value(
                reader, "read_element_content_as_string", "readElementContentAsString"
            )("ActiveMask")
        )

    def save(self, writer):
        """Write the current COSEM attributes to the supplied Gurux XML writer."""
        if self.register_assignment:
            _api_value(writer, "write_start_element", "writeStartElement")(
                "RegisterAssignment"
            )
            for it in self.register_assignment:
                _api_value(writer, "write_start_element", "writeStartElement")("Item")
                _api_value(writer, "write_element_string", "writeElementString")(
                    "ObjectType", int(_api_value(it, "object_type", "objectType"))
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "LN", _api_value(it, "logical_name", "logicalName")
                )
                _api_value(writer, "write_end_element", "writeEndElement")()
            _api_value(writer, "write_end_element", "writeEndElement")()

        if self.mask_list:
            _api_value(writer, "write_start_element", "writeStartElement")("MaskList")
            for k, v in self.mask_list:
                _api_value(writer, "write_start_element", "writeStartElement")("Item")
                _api_value(writer, "write_element_string", "writeElementString")(
                    "Mask", GXByteBuffer.hex(k)
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "Index", GXByteBuffer.hex(v).replace(" ", ";")
                )
                _api_value(writer, "write_end_element", "writeEndElement")()
            _api_value(writer, "write_end_element", "writeEndElement")()
        if self.active_mask:
            _api_value(writer, "write_element_string", "writeElementString")(
                "ActiveMask", GXByteBuffer.hex(self.active_mask)
            )

    active_mask, activeMask = _migrated_attribute("activeMask", "active_mask")
    logical_name, logicalName = _migrated_attribute("logicalName", "logical_name")
    mask_list, maskList = _migrated_attribute("maskList", "mask_list")
    register_assignment, registerAssignment = _migrated_attribute(
        "registerAssignment", "register_assignment"
    )
