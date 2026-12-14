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
"""Public protocol APIs for GXDLMSIECLocalPortSetup; obsolete spellings remain compatible."""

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
from .enums import OpticalProtocolMode, BaudRate, LocalPortResponseTime
from ..internal._GXLocalizer import _GXLocalizer


# pylint: disable=too-many-instance-attributes
class GXDLMSIECLocalPortSetup(GXDLMSObject, IGXDLMSBase):
    """
    Online help:
    http://www.gurux.fi/Gurux.DLMS.Objects.GXDLMSIECLocalPortSetup
    """

    def __init__(self, ln="0.0.20.0.0.255", sn=0):
        """
        Constructor.

        ln : Logical Name of the object.
        sn : Short Name of the object.
        """
        GXDLMSObject.__init__(self, ObjectType.IEC_LOCAL_PORT_SETUP, ln, sn)
        self.default_mode = OpticalProtocolMode.DEFAULT
        self.default_baudrate = BaudRate.BAUDRATE_300
        self.proposed_baudrate = BaudRate.BAUDRATE_300
        self.response_time = LocalPortResponseTime.ms20
        self.password1 = None
        self.password2 = None
        self.password5 = None
        self.device_address = None
        self.version = 1

    @_canonical_api("getValues", "get_values", "instance", {}, "method")
    def get_values(self):
        """Return native COSEM attribute values in protocol index order."""
        return [
            self.logical_name,
            self.default_mode,
            self.default_baudrate,
            self.proposed_baudrate,
            self.response_time,
            self.device_address,
            self.password1,
            self.password2,
            self.password5,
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
        #  DefaultMode
        if all_ or not self.is_read(2):
            attributes.append(2)
        #  DefaultBaudrate
        if all_ or not self.is_read(3):
            attributes.append(3)
        #  ProposedBaudrate
        if all_ or not self.is_read(4):
            attributes.append(4)
        #  ResponseTime
        if all_ or not self.is_read(5):
            attributes.append(5)
        #  DeviceAddress
        if all_ or not self.is_read(6):
            attributes.append(6)
        #  Password1
        if all_ or not self.is_read(7):
            attributes.append(7)
        #  Password2
        if all_ or not self.is_read(8):
            attributes.append(8)
        #  Password5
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
            _GXLocalizer.gettext("Default mode"),
            _GXLocalizer.gettext("Default baud rate"),
            _GXLocalizer.gettext("Proposed baud rate"),
            _GXLocalizer.gettext("Response time"),
            _GXLocalizer.gettext("Device address"),
            _GXLocalizer.gettext("Password 1"),
            _GXLocalizer.gettext("Password 2"),
            _GXLocalizer.gettext("Password 5"),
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
            ret = DataType.ENUM
        elif index == 6:
            ret = DataType.OCTET_STRING
        elif index == 7:
            ret = DataType.OCTET_STRING
        elif index == 8:
            ret = DataType.OCTET_STRING
        elif index == 9:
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
            ret = _GXCommon.logical_name_to_bytes(self.logical_name)
        elif e.index == 2:
            ret = self.default_mode
        elif e.index == 3:
            ret = self.default_baudrate
        elif e.index == 4:
            ret = self.proposed_baudrate
        elif e.index == 5:
            ret = self.response_time
        elif e.index == 6:
            ret = _GXCommon.get_bytes(self.device_address)
        elif e.index == 7:
            ret = _GXCommon.get_bytes(self.password1)
        elif e.index == 8:
            ret = _GXCommon.get_bytes(self.password2)
        elif e.index == 9:
            ret = _GXCommon.get_bytes(self.password5)
        else:
            ret = None
            e.error = ErrorCode.READ_WRITE_DENIED
        return ret

    getValue = _deprecated_method(get_value, "getValue", "get_value")

    @_canonical_api("setValue", "set_value", "instance", {}, "method")
    def set_value(self, settings, e):
        """Assign a decoded COSEM attribute and report invalid access in the event."""
        if e.index == 1:
            self.logical_name = _GXCommon.to_logical_name(e.value)
        elif e.index == 2:
            self.default_mode = e.value
        elif e.index == 3:
            self.default_baudrate = e.value
        elif e.index == 4:
            self.proposed_baudrate = e.value
        elif e.index == 5:
            self.response_time = e.value
        elif e.index == 6:
            self.device_address = _GXCommon.change_type(
                settings, e.value, DataType.STRING
            )
        elif e.index == 7:
            self.password1 = _GXCommon.change_type(settings, e.value, DataType.STRING)
        elif e.index == 8:
            self.password2 = _GXCommon.change_type(settings, e.value, DataType.STRING)
        elif e.index == 9:
            self.password5 = _GXCommon.change_type(settings, e.value, DataType.STRING)
        else:
            e.error = ErrorCode.READ_WRITE_DENIED

    setValue = _deprecated_method(set_value, "setValue", "set_value")

    def load(self, reader):
        """Restore COSEM attributes from the supplied Gurux XML reader."""
        self.default_mode = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("DefaultMode")
        self.default_baudrate = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("DefaultBaudrate")
        self.proposed_baudrate = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("ProposedBaudrate")
        self.response_time = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("ResponseTime")
        self.device_address = _api_value(
            reader, "read_element_content_as_string", "readElementContentAsString"
        )("DeviceAddress")
        self.password1 = _api_value(
            reader, "read_element_content_as_string", "readElementContentAsString"
        )("Password1")
        self.password2 = _api_value(
            reader, "read_element_content_as_string", "readElementContentAsString"
        )("Password2")
        self.password5 = _api_value(
            reader, "read_element_content_as_string", "readElementContentAsString"
        )("Password5")

    def save(self, writer):
        """Write the current COSEM attributes to the supplied Gurux XML writer."""
        _api_value(writer, "write_element_string", "writeElementString")(
            "DefaultMode", int(self.default_mode)
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "DefaultBaudrate", int(self.default_baudrate)
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "ProposedBaudrate", int(self.proposed_baudrate)
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "ResponseTime", int(self.response_time)
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "DeviceAddress", self.device_address
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "Password1", self.password1
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "Password2", self.password2
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "Password5", self.password5
        )

    default_baudrate, defaultBaudrate = _migrated_attribute(
        "defaultBaudrate", "default_baudrate"
    )
    default_mode, defaultMode = _migrated_attribute("defaultMode", "default_mode")
    device_address, deviceAddress = _migrated_attribute(
        "deviceAddress", "device_address"
    )
    logical_name, logicalName = _migrated_attribute("logicalName", "logical_name")
    proposed_baudrate, proposedBaudrate = _migrated_attribute(
        "proposedBaudrate", "proposed_baudrate"
    )
    response_time, responseTime = _migrated_attribute("responseTime", "response_time")


class GXDLMSIECOpticalPortSetup(GXDLMSIECLocalPortSetup):
    """Obsolete. Use GXDLMSIECLocalPortSetup instead."""
