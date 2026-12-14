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
"""Public protocol APIs for GXDLMSPppSetup; obsolete spellings remain compatible."""

from .._api_migration import (
    _api_value,
    _canonical_api,
    _deprecated_method,
    _migrated_attribute,
)

from .GXDLMSObject import GXDLMSObject
from .IGXDLMSBase import IGXDLMSBase
from .enums import PppSetupLcpOptionType
from ..internal._GXCommon import _GXCommon
from ..GXByteBuffer import GXByteBuffer
from ..enums import ErrorCode, ObjectType, DataType
from .GXDLMSPppSetupLcpOption import GXDLMSPppSetupLcpOption
from .GXDLMSPppSetupIPCPOption import GXDLMSPppSetupIPCPOption
from .enums import PppSetupIPCPOptionType
from ..internal._GXLocalizer import _GXLocalizer


# pylint: disable=too-many-instance-attributes
class GXDLMSPppSetup(GXDLMSObject, IGXDLMSBase):
    """
    Online help:
    http://www.gurux.fi/Gurux.DLMS.Objects.GXDLMSPppSetup
    """

    #
    # Constructor.
    #
    # @param ln
    # Logical Name of the object.
    # @param sn
    # Short Name of the object.
    #
    def __init__(self, ln=None, sn=0):
        # pylint: disable=super-with-arguments
        """Initialize independent protocol state using the supplied configuration."""
        super(GXDLMSPppSetup, self).__init__(ObjectType.PPP_SETUP, ln, sn)
        self.ipcp_options = []
        self.phy_reference = None
        self.lcp_options = []
        # PPP authentication procedure user name.
        self.user_name = None
        # PPP authentication procedure password.
        self.password = None
        self.authentication = None

    @_canonical_api("getValues", "get_values", "instance", {}, "method")
    def get_values(self):
        """Return native COSEM attribute values in protocol index order."""
        return [
            self.logical_name,
            self.phy_reference,
            self.lcp_options,
            self.ipcp_options,
            [self.user_name, self.password],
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
        #  PHYReference
        if all_ or not self.is_read(2):
            attributes.append(2)
        #  LCPOptions
        if all_ or not self.is_read(3):
            attributes.append(3)
        #  IPCPOptions
        if all_ or not self.is_read(4):
            attributes.append(4)
        #  PPPAuthentication
        if all_ or not self.is_read(5):
            attributes.append(5)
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
        return 5

    getAttributeCount = _deprecated_method(
        get_attribute_count, "getAttributeCount", "get_attribute_count"
    )

    #
    # Returns amount of methods.
    #
    @_canonical_api("getMethodCount", "get_method_count", "instance", {}, "method")
    def get_method_count(self):
        """Return the number of methods supported by this object version."""
        return 0

    getMethodCount = _deprecated_method(
        get_method_count, "getMethodCount", "get_method_count"
    )

    @_canonical_api("getNames", "get_names", "instance", {}, "method")
    def get_names(self):
        """Return display labels in COSEM attribute-index order."""
        return (
            _GXLocalizer.gettext("Logical name"),
            _GXLocalizer.gettext("PHY reference"),
            _GXLocalizer.gettext("LCP options"),
            _GXLocalizer.gettext("IPCP options"),
            _GXLocalizer.gettext("PPP authentication"),
        )

    getNames = _deprecated_method(get_names, "getNames", "get_names")

    @_canonical_api("getDataType", "get_data_type", "instance", {}, "method")
    def get_data_type(self, index):
        """Return the DLMS wire type of the requested attribute or value."""
        if index == 1:
            return DataType.OCTET_STRING
        if index == 2:
            return DataType.OCTET_STRING
        if index == 3:
            return DataType.ARRAY
        if index == 4:
            return DataType.ARRAY
        if index == 5:
            if not self.user_name:
                return DataType.NONE
            return DataType.STRUCTURE
        raise ValueError("getDataType failed. Invalid attribute index.")

    getDataType = _deprecated_method(get_data_type, "getDataType", "get_data_type")

    #
    # Returns value of given attribute.
    #
    @_canonical_api("getValue", "get_value", "instance", {}, "method")
    def get_value(self, settings, e):
        """Read the requested COSEM attribute and report invalid access in the event."""
        if e.index == 1:
            ret = _GXCommon.logical_name_to_bytes(self.logical_name)
        elif e.index == 2:
            ret = _GXCommon.logical_name_to_bytes(self.phy_reference)
        elif e.index == 3:
            data = GXByteBuffer()
            _api_value(data, "set_uint8", "setUInt8")(DataType.ARRAY)
            if not self.lcp_options:
                _api_value(data, "set_uint8", "setUInt8")(0)
            else:
                _api_value(data, "set_uint8", "setUInt8")(len(self.lcp_options))
                for it in self.lcp_options:
                    _api_value(data, "set_uint8", "setUInt8")(DataType.STRUCTURE)
                    _api_value(data, "set_uint8", "setUInt8")(3)
                    _GXCommon.set_data(settings, data, DataType.UINT8, it.type_.value)
                    _GXCommon.set_data(settings, data, DataType.UINT8, it.length)
                    _GXCommon.set_data(
                        settings, data, _GXCommon.get_dlms_data_type(it.data), it.data
                    )
            ret = data.array()
        elif e.index == 4:
            data = GXByteBuffer()
            _api_value(data, "set_uint8", "setUInt8")(DataType.ARRAY)
            if not self.ipcp_options:
                _api_value(data, "set_uint8", "setUInt8")(0)
            else:
                _api_value(data, "set_uint8", "setUInt8")(len(self.ipcp_options))
                for it in self.ipcp_options:
                    _api_value(data, "set_uint8", "setUInt8")(DataType.STRUCTURE)
                    _api_value(data, "set_uint8", "setUInt8")(3)
                    _GXCommon.set_data(settings, data, DataType.UINT8, it.type_.value)
                    _GXCommon.set_data(settings, data, DataType.UINT8, it.length)
                    _GXCommon.set_data(
                        settings, data, _GXCommon.get_dlms_data_type(it.data), it.data
                    )
            ret = data.array()
        elif e.index == 5:
            if self.user_name:
                data = GXByteBuffer()
                _api_value(data, "set_uint8", "setUInt8")(DataType.STRUCTURE)
                _api_value(data, "set_uint8", "setUInt8")(2)
                _GXCommon.set_data(
                    settings, data, DataType.OCTET_STRING, self.user_name
                )
                _GXCommon.set_data(settings, data, DataType.OCTET_STRING, self.password)
                ret = data.array()
            else:
                ret = None
        else:
            ret = None
            e.error = ErrorCode.READ_WRITE_DENIED
        return ret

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
            self.phy_reference = _GXCommon.to_logical_name(e.value)
        elif e.index == 3:
            self.lcp_options = []
            if e.value:
                for item in e.value:
                    it1 = GXDLMSPppSetupLcpOption()
                    it1.type_ = PppSetupLcpOptionType(item[0])
                    it1.length = item[1]
                    it1.data = item[2]
                    self.lcp_options.append(it1)
        elif e.index == 4:
            self.ipcp_options = []
            if e.value:
                for item in e.value:
                    it2 = GXDLMSPppSetupIPCPOption()
                    it2.type_ = item[0]
                    it2.length = item[1]
                    it2.data = item[2]
                    self.ipcp_options.append(it2)
        elif e.index == 5:
            if e.value:
                self.user_name = e.value[0]
                self.password = e.value[1]
            else:
                self.user_name = None
                self.password = None
        else:
            e.error = ErrorCode.READ_WRITE_DENIED

    setValue = _deprecated_method(set_value, "setValue", "set_value")

    def load(self, reader):
        """Restore COSEM attributes from the supplied Gurux XML reader."""
        self.phy_reference = _api_value(
            reader, "read_element_content_as_string", "readElementContentAsString"
        )("PHYReference")
        self.lcp_options = []
        if _api_value(reader, "is_start_element", "isStartElement")("LCPOptions", True):
            while _api_value(reader, "is_start_element", "isStartElement")(
                "Item", True
            ):
                it1 = GXDLMSPppSetupLcpOption()
                it1.type_ = PppSetupLcpOptionType(
                    _api_value(
                        reader, "read_element_content_as_int", "readElementContentAsInt"
                    )("Type")
                )
                it1.length = _api_value(
                    reader, "read_element_content_as_int", "readElementContentAsInt"
                )("Length")
                it1.data = _api_value(
                    reader,
                    "read_element_content_as_object",
                    "readElementContentAsObject",
                )("Data", None)
                self.lcp_options.append(it1)
            _api_value(reader, "read_end_element", "readEndElement")("LCPOptions")

        self.ipcp_options = []
        if _api_value(reader, "is_start_element", "isStartElement")(
            "IPCPOptions", True
        ):
            while _api_value(reader, "is_start_element", "isStartElement")(
                "Item", True
            ):
                it2 = GXDLMSPppSetupIPCPOption()
                it2.type_ = PppSetupIPCPOptionType(
                    _api_value(
                        reader, "read_element_content_as_int", "readElementContentAsInt"
                    )("Type")
                )
                it2.length = _api_value(
                    reader, "read_element_content_as_int", "readElementContentAsInt"
                )("Length")
                it2.data = _api_value(
                    reader,
                    "read_element_content_as_object",
                    "readElementContentAsObject",
                )("Data", None)
                self.ipcp_options.append(it2)
            _api_value(reader, "read_end_element", "readEndElement")("IPCPOptions")
        self.user_name = GXByteBuffer.hex_to_bytes(
            _api_value(
                reader, "read_element_content_as_string", "readElementContentAsString"
            )("UserName")
        )
        self.password = GXByteBuffer.hex_to_bytes(
            _api_value(
                reader, "read_element_content_as_string", "readElementContentAsString"
            )("Password")
        )

    def save(self, writer):
        """Write the current COSEM attributes to the supplied Gurux XML writer."""
        _api_value(writer, "write_element_string", "writeElementString")(
            "PHYReference", self.phy_reference
        )
        _api_value(writer, "write_start_element", "writeStartElement")("LCPOptions")
        if self.lcp_options:
            for it in self.lcp_options:
                _api_value(writer, "write_start_element", "writeStartElement")("Item")
                _api_value(writer, "write_element_string", "writeElementString")(
                    "Type", it.type_
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "Length", it.length
                )
                _api_value(writer, "write_element_object", "writeElementObject")(
                    "Data", it.data
                )
                _api_value(writer, "write_end_element", "writeEndElement")()
        _api_value(writer, "write_end_element", "writeEndElement")()
        _api_value(writer, "write_start_element", "writeStartElement")("IPCPOptions")
        if self.ipcp_options:
            for it in self.ipcp_options:
                _api_value(writer, "write_start_element", "writeStartElement")("Item")
                _api_value(writer, "write_element_string", "writeElementString")(
                    "Type", it.type_
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "Length", it.length
                )
                _api_value(writer, "write_element_object", "writeElementObject")(
                    "Data", it.data
                )
                _api_value(writer, "write_end_element", "writeEndElement")()
        _api_value(writer, "write_end_element", "writeEndElement")()
        _api_value(writer, "write_element_string", "writeElementString")(
            "UserName", GXByteBuffer.hex(self.user_name)
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "Password", GXByteBuffer.hex(self.password)
        )

    ipcp_options, ipcpOptions = _migrated_attribute("ipcpOptions", "ipcp_options")
    lcp_options, lcpOptions = _migrated_attribute("lcpOptions", "lcp_options")
    logical_name, logicalName = _migrated_attribute("logicalName", "logical_name")
    phy_reference, phyReference = _migrated_attribute("phyReference", "phy_reference")
    user_name, userName = _migrated_attribute("userName", "user_name")
