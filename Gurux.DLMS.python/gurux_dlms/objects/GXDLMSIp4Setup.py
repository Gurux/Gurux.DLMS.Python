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
"""Public protocol APIs for GXDLMSIp4Setup; obsolete spellings remain compatible."""

import socket
import struct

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
from .GXDLMSIp4SetupIpOption import GXDLMSIp4SetupIpOption
from ..internal._GXLocalizer import _GXLocalizer


# pylint: disable=too-many-instance-attributes
class GXDLMSIp4Setup(GXDLMSObject, IGXDLMSBase):
    """
    Online help:
    http://www.gurux.fi/Gurux.DLMS.Objects.GXDLMSIp4Setup
    """

    def __init__(self, ln="0.0.25.1.0.255", sn=0):
        """
        Constructor.

        ln : Logical Name of the object.
        sn : Short Name of the object.
        """
        # pylint: disable=super-with-arguments
        super(GXDLMSIp4Setup, self).__init__(ObjectType.IP4_SETUP, ln, sn)
        self.data_link_layer_reference = None
        self.ip_address = None
        self.multicast_ip_address = []
        self.ip_options = []
        self.subnet_mask = ""
        self.gateway_ip_address = ""
        self.use_dhcp = False
        self.primary_dns_address = ""
        self.secondary_dns_address = ""

    @_canonical_api("getValues", "get_values", "instance", {}, "method")
    def get_values(self):
        """Return native COSEM attribute values in protocol index order."""
        return [
            self.logical_name,
            self.data_link_layer_reference,
            self.ip_address,
            self.multicast_ip_address,
            self.ip_options,
            self.subnet_mask,
            self.gateway_ip_address,
            self.use_dhcp,
            self.primary_dns_address,
            self.secondary_dns_address,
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
        #  DataLinkLayerReference
        if all_ or not self.is_read(2):
            attributes.append(2)
        #  IPAddress
        if all_ or self.can_read(3):
            attributes.append(3)
        #  MulticastIPAddress
        if all_ or self.can_read(4):
            attributes.append(4)
        #  IPOptions
        if all_ or self.can_read(5):
            attributes.append(5)
        #  SubnetMask
        if all_ or self.can_read(6):
            attributes.append(6)
        #  GatewayIPAddress
        if all_ or self.can_read(7):
            attributes.append(7)
        #  UseDHCP
        if all_ or not self.is_read(8):
            attributes.append(8)
        #  PrimaryDNSAddress
        if all_ or self.can_read(9):
            attributes.append(9)
        #  SecondaryDNSAddress
        if all_ or self.can_read(10):
            attributes.append(10)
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
        return 10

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
            _GXLocalizer.gettext("Data link layer reference"),
            _GXLocalizer.gettext("IP address"),
            _GXLocalizer.gettext("Multicast ip address"),
            _GXLocalizer.gettext("IP options"),
            _GXLocalizer.gettext("Subnet mask"),
            _GXLocalizer.gettext("Gateway ip address"),
            _GXLocalizer.gettext("Use dhcp"),
            _GXLocalizer.gettext("Primary dns address"),
            _GXLocalizer.gettext("Secondary dns address"),
        )

    getNames = _deprecated_method(get_names, "getNames", "get_names")

    @_canonical_api("getMethodNames", "get_method_names", "instance", {}, "method")
    def get_method_names(self):
        """Return display labels in COSEM method-index order."""
        return (
            _GXLocalizer.gettext("Add mc ip address"),
            _GXLocalizer.gettext("Delete mc ip address"),
            _GXLocalizer.gettext("Get nbof mc ip addresses"),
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
            ret = DataType.OCTET_STRING
        elif index == 3:
            ret = DataType.UINT32
        elif index == 4:
            ret = DataType.ARRAY
        elif index == 5:
            ret = DataType.ARRAY
        elif index == 6:
            ret = DataType.UINT32
        elif index == 7:
            ret = DataType.UINT32
        elif index == 8:
            ret = DataType.BOOLEAN
        elif index == 9:
            ret = DataType.UINT32
        elif index == 10:
            ret = DataType.UINT32
        else:
            raise ValueError("getDataType failed. Invalid attribute index.")
        return ret

    getDataType = _deprecated_method(get_data_type, "getDataType", "get_data_type")

    #
    # Returns value of given attribute.
    #
    @_canonical_api("getValue", "get_value", "instance", {}, "method")
    def get_value(self, settings, e):
        # pylint: disable=bad-option-value,redefined-variable-type
        """Read the requested COSEM attribute and report invalid access in the event."""
        if e.index == 1:
            ret = _GXCommon.logical_name_to_bytes(self.logical_name)
        elif e.index == 2:
            ret = _GXCommon.logical_name_to_bytes(self.data_link_layer_reference)
        elif e.index == 3:
            ret = struct.unpack("!I", socket.inet_aton(self.ip_address or "0.0.0.0"))[0]
        elif e.index == 4:
            data = GXByteBuffer()
            _api_value(data, "set_uint8", "setUInt8")(DataType.ARRAY)
            if not self.multicast_ip_address:
                _GXCommon.set_object_count(0, data)
            else:
                _GXCommon.set_object_count(len(self.multicast_ip_address), data)
                for it in self.multicast_ip_address:
                    _GXCommon.set_data(
                        settings,
                        data,
                        DataType.UINT16,
                        struct.unpack("!I", socket.inet_aton(it))[0],
                    )
            ret = data
        elif e.index == 5:
            data = GXByteBuffer()
            _api_value(data, "set_uint8", "setUInt8")(DataType.ARRAY)
            if not self.ip_options:
                _api_value(data, "set_uint8", "setUInt8")(0)
            else:
                _GXCommon.set_object_count(len(self.ip_options), data)
                for it in self.ip_options:
                    _api_value(data, "set_uint8", "setUInt8")(DataType.STRUCTURE)
                    _api_value(data, "set_uint8", "setUInt8")(3)
                    _GXCommon.set_data(settings, data, DataType.UINT8, it.type_)
                    _GXCommon.set_data(settings, data, DataType.UINT8, it.length)
                    _GXCommon.set_data(settings, data, DataType.OCTET_STRING, it.data)
            ret = data.array()
        elif e.index == 6:
            ret = struct.unpack("!I", socket.inet_aton(self.subnet_mask or "0.0.0.0"))[0]
        elif e.index == 7:
            ret = struct.unpack("!I", socket.inet_aton(self.gateway_ip_address or "0.0.0.0"))[0]
        elif e.index == 8:
            ret = self.use_dhcp
        elif e.index == 9:
            ret = struct.unpack("!I", socket.inet_aton(self.primary_dns_address or "0.0.0.0"))[0]
        elif e.index == 10:
            ret = struct.unpack("!I", socket.inet_aton(self.secondary_dns_address or "0.0.0.0"))[0]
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
            if isinstance(e.value, str):
                self.data_link_layer_reference = e.value
            else:
                self.data_link_layer_reference = _GXCommon.to_logical_name(e.value)
        elif e.index == 3:
            self.ip_address = socket.inet_ntoa(struct.pack("!I", e.value))
        elif e.index == 4:
            self.multicast_ip_address = []
            if e.value:
                for it in e.value:
                    self.multicast_ip_address.append(
                        socket.inet_ntoa(struct.pack("!I", it))
                    )
        elif e.index == 5:
            self.ip_options = []
            if e.value:
                for it in e.value:
                    item = GXDLMSIp4SetupIpOption()
                    item.type_ = it[0]
                    item.length = it[1]
                    item.data = it[2]
                    self.ip_options.append(item)
        elif e.index == 6:
            self.subnet_mask = socket.inet_ntoa(struct.pack("!I", e.value))
        elif e.index == 7:
            self.gateway_ip_address = socket.inet_ntoa(struct.pack("!I", e.value))
        elif e.index == 8:
            self.use_dhcp = e.value
        elif e.index == 9:
            self.primary_dns_address = socket.inet_ntoa(struct.pack("!I", e.value))
        elif e.index == 10:
            self.secondary_dns_address = socket.inet_ntoa(struct.pack("!I", e.value))
        else:
            e.error = ErrorCode.READ_WRITE_DENIED

    setValue = _deprecated_method(set_value, "setValue", "set_value")

    def load(self, reader):
        """Restore COSEM attributes from the supplied Gurux XML reader."""
        self.data_link_layer_reference = _api_value(
            reader, "read_element_content_as_string", "readElementContentAsString"
        )("DataLinkLayerReference")
        self.ip_address = _api_value(
            reader, "read_element_content_as_string", "readElementContentAsString"
        )("IPAddress")
        self.multicast_ip_address = []
        if _api_value(reader, "is_start_element", "isStartElement")(
            "MulticastIPAddress", True
        ):
            while _api_value(reader, "is_start_element", "isStartElement")(
                "Value", False
            ):
                self.multicast_ip_address.append(
                    _api_value(
                        reader,
                        "read_element_content_as_string",
                        "readElementContentAsString",
                    )("Value")
                )
            _api_value(reader, "read_end_element", "readEndElement")(
                "MulticastIPAddress"
            )
        self.ip_options = []
        if _api_value(reader, "is_start_element", "isStartElement")("IPOptions", True):
            while _api_value(reader, "is_start_element", "isStartElement")(
                "IPOption", True
            ):
                it = GXDLMSIp4SetupIpOption()
                it.type_ = _api_value(
                    reader, "read_element_content_as_int", "readElementContentAsInt"
                )("Type")
                it.length = _api_value(
                    reader, "read_element_content_as_int", "readElementContentAsInt"
                )("Length")
                it.data = GXByteBuffer.hex_to_bytes(
                    _api_value(
                        reader,
                        "read_element_content_as_string",
                        "readElementContentAsString",
                    )("Data")
                )
                self.ip_options.append(it)
            # Old. This can be removed in some point.
            while _api_value(reader, "is_start_element", "isStartElement")(
                "IPOptions", True
            ):
                it = GXDLMSIp4SetupIpOption()
                it.type_ = _api_value(
                    reader, "read_element_content_as_int", "readElementContentAsInt"
                )("Type")
                it.length = _api_value(
                    reader, "read_element_content_as_int", "readElementContentAsInt"
                )("Length")
                it.data = GXByteBuffer.hex_to_bytes(
                    _api_value(
                        reader,
                        "read_element_content_as_string",
                        "readElementContentAsString",
                    )("Data")
                )
                self.ip_options.append(it)
            _api_value(reader, "read_end_element", "readEndElement")("IPOptions")
        self.subnet_mask = _api_value(
            reader, "read_element_content_as_string", "readElementContentAsString"
        )("SubnetMask")
        self.gateway_ip_address = _api_value(
            reader, "read_element_content_as_string", "readElementContentAsString"
        )("GatewayIPAddress")
        self.use_dhcp = (
            _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )("UseDHCP")
            != 0
        )
        self.primary_dns_address = _api_value(
            reader, "read_element_content_as_string", "readElementContentAsString"
        )("PrimaryDNSAddress")
        self.secondary_dns_address = _api_value(
            reader, "read_element_content_as_string", "readElementContentAsString"
        )("SecondaryDNSAddress")

    def save(self, writer):
        """Write the current COSEM attributes to the supplied Gurux XML writer."""
        _api_value(writer, "write_element_string", "writeElementString")(
            "DataLinkLayerReference", self.data_link_layer_reference
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "IPAddress", self.ip_address
        )
        _api_value(writer, "write_start_element", "writeStartElement")(
            "MulticastIPAddress"
        )
        if self.multicast_ip_address:
            for it in self.multicast_ip_address:
                _api_value(writer, "write_element_string", "writeElementString")(
                    "Value", it
                )
        _api_value(writer, "write_end_element", "writeEndElement")()
        _api_value(writer, "write_start_element", "writeStartElement")("IPOptions")
        if self.ip_options:
            for it in self.ip_options:
                _api_value(writer, "write_start_element", "writeStartElement")(
                    "IPOption"
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "Type", it.type_
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "Length", it.length
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "Data", GXByteBuffer.hex(it.data)
                )
                _api_value(writer, "write_end_element", "writeEndElement")()
        _api_value(writer, "write_end_element", "writeEndElement")()
        _api_value(writer, "write_element_string", "writeElementString")(
            "SubnetMask", self.subnet_mask
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "GatewayIPAddress", self.gateway_ip_address
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "UseDHCP", self.use_dhcp
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "PrimaryDNSAddress", self.primary_dns_address
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "SecondaryDNSAddress", self.secondary_dns_address
        )

    data_link_layer_reference, dataLinkLayerReference = _migrated_attribute(
        "dataLinkLayerReference", "data_link_layer_reference"
    )
    gateway_ip_address, gatewayIPAddress = _migrated_attribute(
        "gatewayIPAddress", "gateway_ip_address"
    )
    ip_address, ipAddress = _migrated_attribute("ipAddress", "ip_address")
    ip_options, ipOptions = _migrated_attribute("ipOptions", "ip_options")
    logical_name, logicalName = _migrated_attribute("logicalName", "logical_name")
    multicast_ip_address, multicastIPAddress = _migrated_attribute(
        "multicastIPAddress", "multicast_ip_address"
    )
    primary_dns_address, primaryDNSAddress = _migrated_attribute(
        "primaryDNSAddress", "primary_dns_address"
    )
    secondary_dns_address, secondaryDNSAddress = _migrated_attribute(
        "secondaryDNSAddress", "secondary_dns_address"
    )
    subnet_mask, subnetMask = _migrated_attribute("subnetMask", "subnet_mask")
    use_dhcp, useDHCP = _migrated_attribute("useDHCP", "use_dhcp")
