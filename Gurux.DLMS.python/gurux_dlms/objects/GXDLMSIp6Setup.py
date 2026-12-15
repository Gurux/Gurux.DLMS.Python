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
"""Public protocol APIs for GXDLMSIp6Setup; obsolete spellings remain compatible."""

import socket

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
from .enums import AddressConfigMode
from .GXNeighborDiscoverySetup import GXNeighborDiscoverySetup
from ..internal._GXLocalizer import _GXLocalizer


# pylint: disable=too-many-instance-attributes
class GXDLMSIp6Setup(GXDLMSObject, IGXDLMSBase):
    """
    Online help:
    http://www.gurux.fi/Gurux.DLMS.Objects.GXDLMSIp6Setup
    """

    def __init__(self, ln="0.0.25.7.0.255", sn=0):
        """
        Constructor.

        ln : Logical Name of the object.
        sn : Short Name of the object.
        """
        # pylint: disable=super-with-arguments
        super(GXDLMSIp6Setup, self).__init__(ObjectType.IP6_SETUP, ln, sn)
        self.address_config_mode = AddressConfigMode.AUTO
        self.data_link_layer_reference = None
        self.unicast_ip_address = []
        self.multicast_ip_address = []
        self.gateway_ip_address = []
        self.primary_dns_address = ""
        self.secondary_dns_address = ""
        self.traffic_class = 0
        self.neighbor_discovery_setup = []

    @_canonical_api("getValues", "get_values", "instance", {}, "method")
    def get_values(self):
        """Return native COSEM attribute values in protocol index order."""
        return [
            self.logical_name,
            self.data_link_layer_reference,
            self.address_config_mode,
            self.unicast_ip_address,
            self.multicast_ip_address,
            self.gateway_ip_address,
            self.primary_dns_address,
            self.secondary_dns_address,
            self.traffic_class,
            self.neighbor_discovery_setup,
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
        #  AddressConfigMode
        if all_ or self.can_read(3):
            attributes.append(3)
        #  UnicastIPAddress
        if all_ or self.can_read(4):
            attributes.append(4)
        #  MulticastIPAddress
        if all_ or self.can_read(5):
            attributes.append(5)
        #  GatewayIPAddress
        if all_ or self.can_read(6):
            attributes.append(6)
        #  PrimaryDNSAddress
        if all_ or self.can_read(7):
            attributes.append(7)
        #  SecondaryDNSAddress
        if all_ or not self.is_read(8):
            attributes.append(8)
        #  TrafficClass
        if all_ or self.can_read(9):
            attributes.append(9)
        #  NeighborDiscoverySetup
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
        return 2

    getMethodCount = _deprecated_method(
        get_method_count, "getMethodCount", "get_method_count"
    )

    @_canonical_api("getNames", "get_names", "instance", {}, "method")
    def get_names(self):
        """Return display labels in COSEM attribute-index order."""
        return (
            _GXLocalizer.gettext("Logical name"),
            _GXLocalizer.gettext("Data link layer reference"),
            _GXLocalizer.gettext("Address config mode"),
            _GXLocalizer.gettext("Unicast ip address"),
            _GXLocalizer.gettext("Multicast ip address"),
            _GXLocalizer.gettext("Gateway ip address"),
            _GXLocalizer.gettext("Primary dns address"),
            _GXLocalizer.gettext("Secondary dns address"),
            _GXLocalizer.gettext("Traffic class"),
            _GXLocalizer.gettext("Neighbor discovery setup"),
        )

    getNames = _deprecated_method(get_names, "getNames", "get_names")

    @_canonical_api("getMethodNames", "get_method_names", "instance", {}, "method")
    def get_method_names(self):
        """Return display labels in COSEM method-index order."""
        return (
            _GXLocalizer.gettext("Add ip v6 address"),
            _GXLocalizer.gettext("Remove ip v6 address"),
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
            ret = DataType.ENUM
        elif index == 4:
            ret = DataType.ARRAY
        elif index == 5:
            ret = DataType.ARRAY
        elif index == 6:
            ret = DataType.ARRAY
        elif index == 7:
            ret = DataType.OCTET_STRING
        elif index == 8:
            ret = DataType.OCTET_STRING
        elif index == 9:
            ret = DataType.UINT8
        elif index == 10:
            ret = DataType.ARRAY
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
            ret = self.address_config_mode
        elif e.index == 4:
            data = GXByteBuffer()
            _api_value(data, "set_uint8", "setUInt8")(DataType.ARRAY)
            if not self.unicast_ip_address:
                _GXCommon.set_object_count(0, data)
            else:
                _GXCommon.set_object_count(len(self.unicast_ip_address), data)
                for it in self.unicast_ip_address:
                    _GXCommon.set_data(
                        settings,
                        data,
                        DataType.OCTET_STRING,
                        socket.inet_pton(socket.AF_INET6, it),
                    )
            ret = data
        elif e.index == 5:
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
                        DataType.OCTET_STRING,
                        socket.inet_pton(socket.AF_INET6, it),
                    )
            ret = data
        elif e.index == 6:
            data = GXByteBuffer()
            _api_value(data, "set_uint8", "setUInt8")(DataType.ARRAY)
            if not self.gateway_ip_address:
                _GXCommon.set_object_count(0, data)
            else:
                _GXCommon.set_object_count(len(self.gateway_ip_address), data)
                for it in self.gateway_ip_address:
                    _GXCommon.set_data(
                        settings,
                        data,
                        DataType.OCTET_STRING,
                        socket.inet_pton(socket.AF_INET6, it),
                    )
            ret = data
        elif e.index == 7:
            if not self.primary_dns_address:
                ret = None
            else:
                ret = socket.inet_pton(socket.AF_INET6, self.primary_dns_address)
        elif e.index == 8:
            if not self.secondary_dns_address:
                ret = None
            else:
                ret = socket.inet_pton(socket.AF_INET6, self.secondary_dns_address)
        elif e.index == 9:
            ret = self.traffic_class
        elif e.index == 10:
            data = GXByteBuffer()
            _api_value(data, "set_uint8", "setUInt8")(DataType.ARRAY)
            if self.neighbor_discovery_setup is None:
                #  Object count is zero.
                _api_value(data, "set_uint8", "setUInt8")(0)
            else:
                _GXCommon.set_object_count(len(self.neighbor_discovery_setup), data)
                for it in self.neighbor_discovery_setup:
                    _api_value(data, "set_uint8", "setUInt8")(DataType.STRUCTURE)
                    _api_value(data, "set_uint8", "setUInt8")(3)
                    _GXCommon.set_data(
                        settings,
                        data,
                        DataType.UINT8,
                        _api_value(it, "max_retry", "maxRetry"),
                    )
                    _GXCommon.set_data(
                        settings,
                        data,
                        DataType.UINT16,
                        _api_value(it, "retry_wait_time", "retryWaitTime"),
                    )
                    _GXCommon.set_data(
                        settings,
                        data,
                        DataType.UINT32,
                        _api_value(it, "send_period", "sendPeriod"),
                    )
            ret = data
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
                self.data_link_layer_reference = str(e.value)
            else:
                self.data_link_layer_reference = _GXCommon.to_logical_name(e.value)
        elif e.index == 3:
            self.address_config_mode = AddressConfigMode(e.value)
        elif e.index == 4:
            self.unicast_ip_address = []
            if e.value:
                # This fails in Python 2.7.4. Update to 2.7.6
                # https://bugs.python.org/issue10212
                for it in e.value:
                    self.unicast_ip_address.append(
                        socket.inet_ntop(socket.AF_INET6, it)
                    )
        elif e.index == 5:
            self.multicast_ip_address = []
            if e.value:
                # This fails in Python 2.7.4. Update to 2.7.6
                # https://bugs.python.org/issue10212
                for it in e.value:
                    self.multicast_ip_address.append(
                        socket.inet_ntop(socket.AF_INET6, it)
                    )
        elif e.index == 6:
            self.gateway_ip_address = []
            if e.value:
                # This fails in Python 2.7.4. Update to 2.7.6
                # https://bugs.python.org/issue10212
                for it in e.value:
                    self.gateway_ip_address.append(
                        socket.inet_ntop(socket.AF_INET6, it)
                    )
        elif e.index == 7:
            if not e.value:
                self.primary_dns_address = None
            else:
                self.primary_dns_address = socket.inet_ntop(socket.AF_INET6, e.value)
        elif e.index == 8:
            if not e.value:
                self.secondary_dns_address = None
            else:
                # This fails in Python 2.7.4. Update to 2.7.6
                # https://bugs.python.org/issue10212
                self.secondary_dns_address = socket.inet_ntop(socket.AF_INET6, e.value)
        elif e.index == 9:
            self.traffic_class = e.value
        elif e.index == 10:
            self.neighbor_discovery_setup = []
            if e.value:
                for it in e.value:
                    v = GXNeighborDiscoverySetup()
                    _api_slot(v, "max_retry", "maxRetry").value = it[0]
                    _api_slot(v, "retry_wait_time", "retryWaitTime").value = it[1]
                    _api_slot(v, "send_period", "sendPeriod").value = it[2]
                    self.neighbor_discovery_setup.append(v)
        else:
            e.error = ErrorCode.READ_WRITE_DENIED

    setValue = _deprecated_method(set_value, "setValue", "set_value")

    @classmethod
    @_canonical_api("loadIPAddress", "load_ip_address", "class", {}, "method")
    def load_ip_address(cls, reader, name):
        """Execute the load ipaddress operation using the supplied protocol state."""
        list_ = []
        if _api_value(reader, "is_start_element", "isStartElement")(name, True):
            while _api_value(reader, "is_start_element", "isStartElement")(
                "Value", False
            ):
                list_.append(
                    _api_value(
                        reader,
                        "read_element_content_as_string",
                        "readElementContentAsString",
                    )("Value")
                )
            _api_value(reader, "read_end_element", "readEndElement")(name)
        return list_

    loadIPAddress = _deprecated_method(
        load_ip_address, "loadIPAddress", "load_ip_address"
    )

    @classmethod
    @_canonical_api(
        "loadNeighborDiscoverySetup",
        "load_neighbor_discovery_setup",
        "class",
        {},
        "method",
    )
    def load_neighbor_discovery_setup(cls, reader, name):
        """Execute the load neighbor discovery setup operation using the supplied protocol state."""
        list_ = []
        if _api_value(reader, "is_start_element", "isStartElement")(name, True):
            while _api_value(reader, "is_start_element", "isStartElement")(
                "Item", True
            ):
                it = GXNeighborDiscoverySetup()
                list_.append(it)
                _api_slot(it, "max_retry", "maxRetry").value = _api_value(
                    reader, "read_element_content_as_int", "readElementContentAsInt"
                )("MaxRetry")
                _api_slot(it, "retry_wait_time", "retryWaitTime").value = _api_value(
                    reader, "read_element_content_as_int", "readElementContentAsInt"
                )("RetryWaitTime")
                _api_slot(it, "send_period", "sendPeriod").value = _api_value(
                    reader, "read_element_content_as_int", "readElementContentAsInt"
                )("SendPeriod")
            _api_value(reader, "read_end_element", "readEndElement")(name)
        return list_

    loadNeighborDiscoverySetup = _deprecated_method(
        load_neighbor_discovery_setup,
        "loadNeighborDiscoverySetup",
        "load_neighbor_discovery_setup",
    )

    def load(self, reader):
        """Restore COSEM attributes from the supplied Gurux XML reader."""
        self.data_link_layer_reference = _api_value(
            reader, "read_element_content_as_string", "readElementContentAsString"
        )("DataLinkLayerReference")
        self.address_config_mode = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("AddressConfigMode")
        self.unicast_ip_address = self.load_ip_address(reader, "UnicastIPAddress")
        self.multicast_ip_address = self.load_ip_address(reader, "MulticastIPAddress")
        self.gateway_ip_address = self.load_ip_address(reader, "GatewayIPAddress")
        self.primary_dns_address = _api_value(
            reader, "read_element_content_as_string", "readElementContentAsString"
        )("PrimaryDNSAddress")
        self.secondary_dns_address = _api_value(
            reader, "read_element_content_as_string", "readElementContentAsString"
        )("SecondaryDNSAddress")
        self.traffic_class = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("TrafficClass")
        self.neighbor_discovery_setup = self.load_neighbor_discovery_setup(
            reader, "NeighborDiscoverySetup"
        )

    @classmethod
    @_canonical_api("saveIPAddress", "save_ip_address", "class", {}, "method")
    def save_ip_address(cls, writer, list_, name):
        """Execute the save ipaddress operation using the supplied protocol state."""
        _api_value(writer, "write_start_element", "writeStartElement")(name)
        if list_:
            for it in list_:
                _api_value(writer, "write_element_string", "writeElementString")(
                    "Value", it
                )
        _api_value(writer, "write_end_element", "writeEndElement")()

    saveIPAddress = _deprecated_method(
        save_ip_address, "saveIPAddress", "save_ip_address"
    )

    @classmethod
    @_canonical_api(
        "saveNeighborDiscoverySetup",
        "save_neighbor_discovery_setup",
        "class",
        {},
        "method",
    )
    def save_neighbor_discovery_setup(cls, writer, list_, name):
        """Execute the save neighbor discovery setup operation using the supplied protocol state."""
        _api_value(writer, "write_start_element", "writeStartElement")(name)
        if list_:
            for it in list_:
                _api_value(writer, "write_start_element", "writeStartElement")("Item")
                _api_value(writer, "write_element_string", "writeElementString")(
                    "MaxRetry", _api_value(it, "max_retry", "maxRetry")
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "RetryWaitTime", _api_value(it, "retry_wait_time", "retryWaitTime")
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "SendPeriod", _api_value(it, "send_period", "sendPeriod")
                )
                _api_value(writer, "write_end_element", "writeEndElement")()
        _api_value(writer, "write_end_element", "writeEndElement")()

    saveNeighborDiscoverySetup = _deprecated_method(
        save_neighbor_discovery_setup,
        "saveNeighborDiscoverySetup",
        "save_neighbor_discovery_setup",
    )

    def save(self, writer):
        """Write the current COSEM attributes to the supplied Gurux XML writer."""
        _api_value(writer, "write_element_string", "writeElementString")(
            "DataLinkLayerReference", self.data_link_layer_reference
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "AddressConfigMode", int(self.address_config_mode)
        )
        self.save_ip_address(writer, self.unicast_ip_address, "UnicastIPAddress")
        self.save_ip_address(writer, self.multicast_ip_address, "MulticastIPAddress")
        self.save_ip_address(writer, self.gateway_ip_address, "GatewayIPAddress")
        _api_value(writer, "write_element_string", "writeElementString")(
            "PrimaryDNSAddress", self.primary_dns_address
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "SecondaryDNSAddress", self.secondary_dns_address
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "TrafficClass", self.traffic_class
        )
        self.save_neighbor_discovery_setup(
            writer, self.neighbor_discovery_setup, "NeighborDiscoverySetup"
        )

    address_config_mode, addressConfigMode = _migrated_attribute(
        "addressConfigMode", "address_config_mode"
    )
    data_link_layer_reference, dataLinkLayerReference = _migrated_attribute(
        "dataLinkLayerReference", "data_link_layer_reference"
    )
    gateway_ip_address, gatewayIPAddress = _migrated_attribute(
        "gatewayIPAddress", "gateway_ip_address"
    )
    logical_name, logicalName = _migrated_attribute("logicalName", "logical_name")
    multicast_ip_address, multicastIPAddress = _migrated_attribute(
        "multicastIPAddress", "multicast_ip_address"
    )
    neighbor_discovery_setup, neighborDiscoverySetup = _migrated_attribute(
        "neighborDiscoverySetup", "neighbor_discovery_setup"
    )
    primary_dns_address, primaryDNSAddress = _migrated_attribute(
        "primaryDNSAddress", "primary_dns_address"
    )
    secondary_dns_address, secondaryDNSAddress = _migrated_attribute(
        "secondaryDNSAddress", "secondary_dns_address"
    )
    traffic_class, trafficClass = _migrated_attribute("trafficClass", "traffic_class")
    unicast_ip_address, unicastIPAddress = _migrated_attribute(
        "unicastIPAddress", "unicast_ip_address"
    )
