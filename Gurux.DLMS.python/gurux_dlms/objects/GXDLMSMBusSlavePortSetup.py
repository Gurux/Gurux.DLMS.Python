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
"""Public protocol APIs for GXDLMSMBusSlavePortSetup; obsolete spellings remain compatible."""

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
from .enums import BaudRate, AddressState
from ..internal._GXLocalizer import _GXLocalizer


# pylint: disable=too-many-instance-attributes
class GXDLMSMBusSlavePortSetup(GXDLMSObject, IGXDLMSBase):
    """
    Online help:
    http://www.gurux.fi/Gurux.DLMS.Objects.GXDLMSMBusSlavePortSetup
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
        super(GXDLMSMBusSlavePortSetup, self).__init__(
            ObjectType.MBUS_SLAVE_PORT_SETUP, ln, sn
        )
        # Defines the baud rate for the opening sequence.
        self.default_baud = BaudRate.BAUDRATE_300
        # Defines the baud rate for the opening sequence.
        self.available_baud = BaudRate.BAUDRATE_300
        # Defines whether or not the device has been assigned an
        # address since last power up of the device.
        self.address_state = AddressState.NONE
        # Defines the baud rate for the opening sequence.
        self.bus_address = 0

    @_canonical_api("getValues", "get_values", "instance", {}, "method")
    def get_values(self):
        """Return native COSEM attribute values in protocol index order."""
        return [
            self.logical_name,
            self.default_baud,
            self.available_baud,
            self.address_state,
            self.bus_address,
        ]

    getValues = _deprecated_method(get_values, "getValues", "get_values")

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
        #  DefaultBaud
        if all_ or not self.is_read(2):
            attributes.append(2)
        #  AvailableBaud
        if all_ or not self.is_read(3):
            attributes.append(3)
        #  AddressState
        if all_ or not self.is_read(4):
            attributes.append(4)
        #  BusAddress
        if all_ or not self.is_read(5):
            attributes.append(5)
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
            _GXLocalizer.gettext("Default baud rate"),
            _GXLocalizer.gettext("Available baud rate"),
            _GXLocalizer.gettext("Address state"),
            _GXLocalizer.gettext("Bus address"),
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
            ret = DataType.ENUM
        elif index == 4:
            ret = DataType.ENUM
        elif index == 5:
            ret = DataType.UINT8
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
            return self.default_baud
        if e.index == 3:
            return self.available_baud
        if e.index == 4:
            return self.address_state
        if e.index == 5:
            return self.bus_address
        e.error = ErrorCode.READ_WRITE_DENIED
        return None

    getValue = _deprecated_method(get_value, "getValue", "get_value")

    #
    # Set value of given attribute.
    #
    @_canonical_api("setValue", "set_value", "instance", {}, "method")
    def set_value(self, settings, e):
        # pylint: disable=bad-option-value,redefined-variable-type
        """Assign a decoded COSEM attribute and report invalid access in the event."""
        if e.index == 1:
            self.logical_name = _GXCommon.to_logical_name(e.value)
        elif e.index == 2:
            if e.value is None:
                self.default_baud = BaudRate.BAUDRATE_300
            else:
                self.default_baud = BaudRate(e.value)
        elif e.index == 3:
            if e.value is None:
                self.available_baud = BaudRate.BAUDRATE_300
            else:
                self.available_baud = BaudRate(e.value)
        elif e.index == 4:
            if e.value is None:
                self.address_state = AddressState.NONE
            else:
                self.address_state = AddressState(e.value)
        elif e.index == 5:
            if e.value is None:
                self.bus_address = 0
            else:
                self.bus_address = e.value
        else:
            e.error = ErrorCode.READ_WRITE_DENIED

    setValue = _deprecated_method(set_value, "setValue", "set_value")

    def load(self, reader):
        """Restore COSEM attributes from the supplied Gurux XML reader."""
        self.default_baud = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("DefaultBaud")
        self.available_baud = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("AvailableBaud")
        self.address_state = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("AddressState")
        self.bus_address = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("BusAddress")

    def save(self, writer):
        """Write the current COSEM attributes to the supplied Gurux XML writer."""
        _api_value(writer, "write_element_string", "writeElementString")(
            "DefaultBaud", int(self.default_baud)
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "AvailableBaud", int(self.available_baud)
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "AddressState", int(self.address_state)
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "BusAddress", self.bus_address
        )

    address_state, addressState = _migrated_attribute("addressState", "address_state")
    available_baud, availableBaud = _migrated_attribute(
        "availableBaud", "available_baud"
    )
    bus_address, busAddress = _migrated_attribute("busAddress", "bus_address")
    default_baud, defaultBaud = _migrated_attribute("defaultBaud", "default_baud")
    logical_name, logicalName = _migrated_attribute("logicalName", "logical_name")
