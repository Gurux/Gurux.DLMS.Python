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
"""Public protocol APIs for GXDLMSHdlcSetup; obsolete spellings remain compatible."""

from .._api_migration import (
    _api_value,
    _canonical_api,
    _deprecated_method,
    _migrated_attribute,
)

from .GXDLMSObject import GXDLMSObject
from .IGXDLMSBase import IGXDLMSBase
from ..enums import ErrorCode, ObjectType, DataType
from ..internal._GXCommon import _GXCommon
from .enums import BaudRate
from ..internal._GXLocalizer import _GXLocalizer


# pylint: disable=too-many-instance-attributes
class GXDLMSHdlcSetup(GXDLMSObject, IGXDLMSBase):
    """
    Online help:
    http://www.gurux.fi/Gurux.DLMS.Objects.GXDLMSHdlcSetup
    """

    def __init__(self, ln="0.0.22.0.0.255", sn=0):
        """
        Constructor.

        ln : Logical Name of the object.
        sn : Short Name of the object.
        """
        GXDLMSObject.__init__(self, ObjectType.IEC_HDLC_SETUP, ln, sn)
        self.communication_speed = BaudRate.BAUDRATE_9600
        self.window_size_transmit = 1
        self.window_size_receive = 1
        self.maximum_info_length_receive = 128
        self.maximum_info_length_transmit = 128
        self.inactivity_timeout = 120
        self.version = 1
        self.inter_charachter_timeout = 0
        self.device_address = 0

    @_canonical_api("getValues", "get_values", "instance", {}, "method")
    def get_values(self):
        """Return native COSEM attribute values in protocol index order."""
        return [
            self.logical_name,
            self.communication_speed,
            self.window_size_transmit,
            self.window_size_receive,
            self.maximum_info_length_transmit,
            self.maximum_info_length_receive,
            self.inter_charachter_timeout,
            self.inactivity_timeout,
            self.device_address,
        ]

    getValues = _deprecated_method(get_values, "getValues", "get_values")

    #
    # Returns collection of attributes to read.  If attribute is static and
    # already read or device is returned HW error it is not returned.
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
        #  Communication speed
        if all_ or not self.is_read(2):
            attributes.append(2)
        #  Window size transmit
        if all_ or not self.is_read(3):
            attributes.append(3)
        #  Window size receive
        if all_ or not self.is_read(4):
            attributes.append(4)
        #  maximum info length transmit
        if all_ or not self.is_read(5):
            attributes.append(5)
        #  MaximumInfoLengthReceive
        if all_ or not self.is_read(6):
            attributes.append(6)
        #  InterCharachterTimeout
        if all_ or not self.is_read(7):
            attributes.append(7)
        #  Inactivity timeout
        if all_ or not self.is_read(8):
            attributes.append(8)
        #  Device address
        if all_ or not self.is_read(9):
            attributes.append(9)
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
        return 9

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
            _GXLocalizer.gettext("Communication speed"),
            _GXLocalizer.gettext("Window size transmit"),
            _GXLocalizer.gettext("Window size receive"),
            _GXLocalizer.gettext("Maximum info length transmit"),
            _GXLocalizer.gettext("Maximum info length receive"),
            _GXLocalizer.gettext("Inter charachter timeout"),
            _GXLocalizer.gettext("Inactivity timeout"),
            _GXLocalizer.gettext("Device address"),
        )

    getNames = _deprecated_method(get_names, "getNames", "get_names")

    @_canonical_api("getDataType", "get_data_type", "instance", {}, "method")
    def get_data_type(self, index):
        """Return the DLMS wire type of the requested attribute or value."""
        if index == 1:
            ret = DataType.OCTET_STRING
        elif index == 2:
            ret = DataType.ENUM
        elif index == 3:
            ret = DataType.UINT8
        elif index == 4:
            ret = DataType.UINT8
        elif index == 5:
            if self.version == 0:
                ret = DataType.UINT8
            else:
                ret = DataType.UINT16
        elif index == 6:
            if self.version == 0:
                ret = DataType.UINT8
            else:
                ret = DataType.UINT16
        elif index == 7:
            ret = DataType.UINT16
        elif index == 8:
            ret = DataType.UINT16
        elif index == 9:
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
        # pylint: disable=bad-option-value,redefined-variable-type
        """Read the requested COSEM attribute and report invalid access in the event."""
        if e.index == 1:
            ret = _GXCommon.logical_name_to_bytes(self.logical_name)
        elif e.index == 2:
            ret = self.communication_speed
        elif e.index == 3:
            ret = self.window_size_transmit
        elif e.index == 4:
            ret = self.window_size_receive
        elif e.index == 5:
            ret = self.maximum_info_length_transmit
        elif e.index == 6:
            ret = self.maximum_info_length_receive
        elif e.index == 7:
            ret = self.inter_charachter_timeout
        elif e.index == 8:
            ret = self.inactivity_timeout
        elif e.index == 9:
            ret = self.device_address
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
            self.communication_speed = e.value
        elif e.index == 3:
            self.window_size_transmit = e.value
        elif e.index == 4:
            self.window_size_receive = e.value
        elif e.index == 5:
            self.maximum_info_length_transmit = e.value
        elif e.index == 6:
            self.maximum_info_length_receive = e.value
        elif e.index == 7:
            self.inter_charachter_timeout = e.value
        elif e.index == 8:
            self.inactivity_timeout = e.value
        elif e.index == 9:
            self.device_address = e.value
        else:
            e.error = ErrorCode.READ_WRITE_DENIED

    setValue = _deprecated_method(set_value, "setValue", "set_value")

    def load(self, reader):
        """Restore COSEM attributes from the supplied Gurux XML reader."""
        self.communication_speed = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("Speed")
        self.window_size_transmit = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("WindowSizeTx")
        self.window_size_receive = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("WindowSizeRx")
        self.maximum_info_length_transmit = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("MaximumInfoLengthTx")
        self.maximum_info_length_receive = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("MaximumInfoLengthRx")
        self.inter_charachter_timeout = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("InterCharachterTimeout")
        self.inactivity_timeout = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("InactivityTimeout")
        self.device_address = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("DeviceAddress")

    def save(self, writer):
        """Write the current COSEM attributes to the supplied Gurux XML writer."""
        _api_value(writer, "write_element_string", "writeElementString")(
            "Speed", int(self.communication_speed)
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "WindowSizeTx", self.window_size_transmit
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "WindowSizeRx", self.window_size_receive
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "MaximumInfoLengthTx", self.maximum_info_length_transmit
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "MaximumInfoLengthRx", self.maximum_info_length_receive
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "InterCharachterTimeout", self.inter_charachter_timeout
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "InactivityTimeout", self.inactivity_timeout
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "DeviceAddress", self.device_address
        )

    communication_speed, communicationSpeed = _migrated_attribute(
        "communicationSpeed", "communication_speed"
    )
    device_address, deviceAddress = _migrated_attribute(
        "deviceAddress", "device_address"
    )
    inactivity_timeout, inactivityTimeout = _migrated_attribute(
        "inactivityTimeout", "inactivity_timeout"
    )
    inter_charachter_timeout, interCharachterTimeout = _migrated_attribute(
        "interCharachterTimeout", "inter_charachter_timeout"
    )
    logical_name, logicalName = _migrated_attribute("logicalName", "logical_name")
    maximum_info_length_receive, maximumInfoLengthReceive = _migrated_attribute(
        "maximumInfoLengthReceive", "maximum_info_length_receive"
    )
    maximum_info_length_transmit, maximumInfoLengthTransmit = _migrated_attribute(
        "maximumInfoLengthTransmit", "maximum_info_length_transmit"
    )
    window_size_receive, windowSizeReceive = _migrated_attribute(
        "windowSizeReceive", "window_size_receive"
    )
    window_size_transmit, windowSizeTransmit = _migrated_attribute(
        "windowSizeTransmit", "window_size_transmit"
    )
