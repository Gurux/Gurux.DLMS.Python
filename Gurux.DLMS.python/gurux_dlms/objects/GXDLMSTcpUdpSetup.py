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
"""Public protocol APIs for GXDLMSTcpUdpSetup; obsolete spellings remain compatible."""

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
from ..enums import ObjectType, DataType
from ..internal._GXLocalizer import _GXLocalizer


# pylint: disable=too-many-instance-attributes
class GXDLMSTcpUdpSetup(GXDLMSObject, IGXDLMSBase):
    """
    Online help:
    http://www.gurux.fi/Gurux.DLMS.Objects.GXDLMSTcpUdpSetup
    """

    def __init__(self, ln="0.0.25.0.0.255", sn=0):
        """
        Constructor.

        ln : Logical Name of the object.
        sn : Short Name of the object.
        """
        super(GXDLMSTcpUdpSetup, self).__init__(ObjectType.TCP_UDP_SETUP, ln, sn)
        self.port = 4059
        self.inactivity_timeout = 180
        self.maximum_segment_size = 576
        self.ip_reference = None
        self.maximum_simultaneous_connections = 0

    @_canonical_api("getValues", "get_values", "instance", {}, "method")
    def get_values(self):
        """Return native COSEM attribute values in protocol index order."""
        return [
            self.logical_name,
            self.port,
            self.ip_reference,
            self.maximum_segment_size,
            self.maximum_simultaneous_connections,
            self.inactivity_timeout,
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
        #  Port
        if all_ or not self.is_read(2):
            attributes.append(2)
        #  IPReference
        if all_ or not self.is_read(3):
            attributes.append(3)
        #  MaximumSegmentSize
        if all_ or not self.is_read(4):
            attributes.append(4)
        #  MaximumSimultaneousConnections
        if all_ or not self.is_read(5):
            attributes.append(5)
        #  InactivityTimeout
        if all_ or not self.is_read(6):
            attributes.append(6)
        return attributes

    getAttributeIndexToRead = _deprecated_method(
        get_attribute_index_to_read,
        "getAttributeIndexToRead",
        "get_attribute_index_to_read",
    )

    @_canonical_api(
        "getAttributeCount", "get_attribute_count", "instance", {}, "method"
    )
    def get_attribute_count(self):
        """Return the number of attributes supported by this object version."""
        return 6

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
            _GXLocalizer.gettext("Port"),
            _GXLocalizer.gettext("IP reference"),
            _GXLocalizer.gettext("Maximum segment size"),
            _GXLocalizer.gettext("Maximum simultaneous connections"),
            _GXLocalizer.gettext("Inactivity timeout"),
        )

    getNames = _deprecated_method(get_names, "getNames", "get_names")

    @_canonical_api("getDataType", "get_data_type", "instance", {}, "method")
    def get_data_type(self, index):
        """Return the DLMS wire type of the requested attribute or value."""
        if index == 1:
            ret = DataType.OCTET_STRING
        elif index == 2:
            ret = DataType.UINT16
        elif index == 3:
            ret = DataType.OCTET_STRING
        elif index == 4:
            ret = DataType.UINT16
        elif index == 5:
            ret = DataType.UINT8
        elif index == 6:
            ret = DataType.UINT16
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
            ret = _GXCommon.logical_name_to_bytes(self.logical_name)
        elif e.index == 2:
            ret = self.port
        elif e.index == 3:
            ret = _GXCommon.logical_name_to_bytes(self.ip_reference)
        elif e.index == 4:
            ret = self.maximum_segment_size
        elif e.index == 5:
            ret = self.maximum_simultaneous_connections
        elif e.index == 6:
            ret = self.inactivity_timeout
        else:
            e.error = ErrorCode.READ_WRITE_DENIED
            ret = None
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
            if e.value is None:
                self.port = 4059
            else:
                self.port = e.value
        elif e.index == 3:
            if e.value is None:
                self.ip_reference = None
            else:
                if isinstance(e.value, bytearray):
                    self.ip_reference = _GXCommon.to_logical_name(e.value)
                else:
                    self.ip_reference(e.value)
        elif e.index == 4:
            if e.value is None:
                self.maximum_segment_size = 576
            else:
                self.maximum_segment_size = e.value
        elif e.index == 5:
            if e.value is None:
                self.maximum_simultaneous_connections = 1
            else:
                self.maximum_simultaneous_connections = e.value
        elif e.index == 6:
            if e.value is None:
                self.inactivity_timeout = 180
            else:
                self.inactivity_timeout = e.value
        else:
            e.error = ErrorCode.READ_WRITE_DENIED

    setValue = _deprecated_method(set_value, "setValue", "set_value")

    def load(self, reader):
        """Restore COSEM attributes from the supplied Gurux XML reader."""
        self.port = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("Port")
        self.ip_reference = _api_value(
            reader, "read_element_content_as_string", "readElementContentAsString"
        )("IPReference")
        self.maximum_segment_size = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("MaximumSegmentSize")
        self.maximum_simultaneous_connections = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("MaximumSimultaneousConnections")
        self.inactivity_timeout = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("InactivityTimeout")

    def save(self, writer):
        """Write the current COSEM attributes to the supplied Gurux XML writer."""
        _api_value(writer, "write_element_string", "writeElementString")(
            "Port", self.port
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "IPReference", self.ip_reference
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "MaximumSegmentSize", self.maximum_segment_size
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "MaximumSimultaneousConnections", self.maximum_simultaneous_connections
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "InactivityTimeout", self.inactivity_timeout
        )

    inactivity_timeout, inactivityTimeout = _migrated_attribute(
        "inactivityTimeout", "inactivity_timeout"
    )
    ip_reference, ipReference = _migrated_attribute("ipReference", "ip_reference")
    logical_name, logicalName = _migrated_attribute("logicalName", "logical_name")
    maximum_segment_size, maximumSegmentSize = _migrated_attribute(
        "maximumSegmentSize", "maximum_segment_size"
    )
    maximum_simultaneous_connections, maximumSimultaneousConnections = (
        _migrated_attribute(
            "maximumSimultaneousConnections", "maximum_simultaneous_connections"
        )
    )
