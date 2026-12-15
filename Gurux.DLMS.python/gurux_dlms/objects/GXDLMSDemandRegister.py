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
"""Public protocol APIs for GXDLMSDemandRegister; obsolete spellings remain compatible."""

import math
import datetime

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
from ..enums import ObjectType, DataType, Unit
from ..internal._GXLocalizer import _GXLocalizer


# pylint: disable=too-many-instance-attributes
class GXDLMSDemandRegister(GXDLMSObject, IGXDLMSBase):
    """
    Online help:
    http://www.gurux.fi/Gurux.DLMS.Objects.GXDLMSDemandRegister
    """

    def __init__(self, ln=None, sn=0):
        """
        Constructor.

        ln : Logical Name of the object.
        sn : Short Name of the object.
        """
        GXDLMSObject.__init__(self, ObjectType.DEMAND_REGISTER, ln, sn)
        self.current_average_value = None
        self.last_average_value = None
        self.scaler = 1
        self.unit = Unit.NONE
        self.status = None
        self.capture_time = None
        self.start_time_current = None
        self.period = 0
        self.number_of_periods = 0

    @_canonical_api("getValues", "get_values", "instance", {}, "method")
    def get_values(self):
        """Return native COSEM attribute values in protocol index order."""
        return [
            self.logical_name,
            self.current_average_value,
            self.last_average_value,
            [self.scaler, self.unit],
            self.status,
            self.capture_time,
            self.start_time_current,
            self.period,
            self.number_of_periods,
        ]

    getValues = _deprecated_method(get_values, "getValues", "get_values")

    def reset(self, client):
        """Reset value."""
        return client.method(self, 1, 0, DataType.INT8)

    @_canonical_api("nextPeriod", "next_period", "instance", {}, "method")
    def next_period(self, client):
        """Closes the current period and starts a new one."""
        return client.method(self, 2, 0, DataType.INT8)

    nextPeriod = _deprecated_method(next_period, "nextPeriod", "next_period")

    def invoke(self, settings, e):
        #  Resets the value to the default value.
        #  The default value is an instance specific constant.
        """Dispatch a COSEM method request and record unsupported access on the event."""
        if e.index == 1:
            self.current_average_value = None
            self.last_average_value = None
            self.start_time_current = self.capture_time = datetime.datetime.now()
        elif e.index == 2:
            self.last_average_value = self.current_average_value
            self.current_average_value = None
            self.start_time_current = self.capture_time = datetime.datetime.now()
        else:
            e.error = ErrorCode.READ_WRITE_DENIED

    @_canonical_api("isRead", "is_read", "instance", {}, "method")
    def is_read(self, index):
        """Report whether read."""
        if index == 4:
            return self.unit != 0
        # pylint: disable=super-with-arguments
        return super(GXDLMSDemandRegister, self).is_read(index)

    isRead = _deprecated_method(is_read, "isRead", "is_read")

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
        #  ScalerUnit
        if all_ or not self.is_read(4):
            attributes.append(4)
        #  CurrentAvarageValue
        if all_ or self.can_read(2):
            attributes.append(2)
        #  LastAvarageValue
        if all_ or self.can_read(3):
            attributes.append(3)
        #  Status
        if all_ or self.can_read(5):
            attributes.append(5)
        #  CaptureTime
        if all_ or self.can_read(6):
            attributes.append(6)
        #  StartTimeCurrent
        if all_ or self.can_read(7):
            attributes.append(7)
        #  Period
        if all_ or self.can_read(8):
            attributes.append(8)
        #  NumberOfPeriods
        if all_ or self.can_read(9):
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
        return 2

    getMethodCount = _deprecated_method(
        get_method_count, "getMethodCount", "get_method_count"
    )

    @_canonical_api("getNames", "get_names", "instance", {}, "method")
    def get_names(self):
        """Return display labels in COSEM attribute-index order."""
        return (
            _GXLocalizer.gettext("Logical name"),
            _GXLocalizer.gettext("Current average value"),
            _GXLocalizer.gettext("Last average value"),
            _GXLocalizer.gettext("Scaler and unit"),
            _GXLocalizer.gettext("Status"),
            _GXLocalizer.gettext("Capture time"),
            _GXLocalizer.gettext("Start time current"),
            _GXLocalizer.gettext("Period"),
            _GXLocalizer.gettext("Number of periods"),
        )

    getNames = _deprecated_method(get_names, "getNames", "get_names")

    @_canonical_api("getMethodNames", "get_method_names", "instance", {}, "method")
    def get_method_names(self):
        """Return display labels in COSEM method-index order."""
        return (_GXLocalizer.gettext("Reset"), _GXLocalizer.gettext("Next period"))

    getMethodNames = _deprecated_method(
        get_method_names, "getMethodNames", "get_method_names"
    )

    @_canonical_api("getDataType", "get_data_type", "instance", {}, "method")
    def get_data_type(self, index):
        # pylint: disable=super-with-arguments
        """Return the DLMS wire type of the requested attribute or value."""
        if index == 1:
            ret = DataType.OCTET_STRING
        elif index == 2:
            ret = super(GXDLMSDemandRegister, self).get_data_type(index)
        elif index == 3:
            ret = super(GXDLMSDemandRegister, self).get_data_type(index)
        elif index == 4:
            ret = DataType.ARRAY
        elif index == 5:
            ret = super(GXDLMSDemandRegister, self).get_data_type(index)
        elif index == 6:
            ret = DataType.OCTET_STRING
        elif index == 7:
            ret = DataType.OCTET_STRING
        elif index == 8:
            ret = DataType.UINT32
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
        """Read the requested COSEM attribute and report invalid access in the event."""
        if e.index == 1:
            ret = _GXCommon.logical_name_to_bytes(self.logical_name)
        elif e.index == 2:
            ret = self.current_average_value
        elif e.index == 3:
            ret = self.last_average_value
        elif e.index == 4:
            data = GXByteBuffer()
            _api_value(data, "set_uint8", "setUInt8")(DataType.STRUCTURE)
            _api_value(data, "set_uint8", "setUInt8")(2)
            _GXCommon.set_data(
                settings, data, DataType.INT8, math.floor(math.log(self.scaler, 10))
            )
            _GXCommon.set_data(settings, data, DataType.ENUM, int(self.unit))
            ret = data.array()
        elif e.index == 5:
            ret = self.status
        elif e.index == 6:
            ret = self.capture_time
        elif e.index == 7:
            ret = self.start_time_current
        elif e.index == 8:
            ret = self.period
        elif e.index == 9:
            ret = self.number_of_periods
        else:
            e.error = ErrorCode.READ_WRITE_DENIED
            ret = None
        return ret

    getValue = _deprecated_method(get_value, "getValue", "get_value")

    #
    # Set value of given attribute.
    # pylint: disable=broad-except
    @_canonical_api("setValue", "set_value", "instance", {}, "method")
    def set_value(self, settings, e):
        """Assign a decoded COSEM attribute and report invalid access in the event."""
        if e.index == 1:
            self.logical_name = _GXCommon.to_logical_name(e.value)
        elif e.index == 2:
            if self.scaler != 1 and e.value:
                try:
                    if _api_value(settings, "is_server", "isServer"):
                        self.current_average_value = e.value
                    else:
                        self.current_average_value = e.value * self.scaler
                except Exception:
                    #  Sometimes scaler is set for wrong Object type.
                    self.current_average_value = e.value
            else:
                self.current_average_value = e.value
        elif e.index == 3:
            if self.scaler != 1 and e.value:
                try:
                    if _api_value(settings, "is_server", "isServer"):
                        self.last_average_value = e.value
                    else:
                        self.last_average_value = e.value * self.scaler
                except Exception:
                    #  Sometimes scaler is set for wrong Object type.
                    self.last_average_value = e.value
            else:
                self.last_average_value = e.value
        elif e.index == 4:
            #  Set default values.
            if e.value is None:
                self.scaler = 1
                self.unit = Unit.NONE
            else:
                if len(e.value) != 2:
                    raise ValueError("setValue failed. Invalid scaler unit value.")
                self.scaler = math.pow(10, e.value[0])
                self.unit = Unit(e.value[1])
        elif e.index == 5:
            if e.value is None:
                self.status = None
            else:
                self.status = e.value
        elif e.index == 6:
            if e.value is None:
                self.capture_time = None
            else:
                tmp = None
                if isinstance(e.value, bytearray):
                    tmp = _GXCommon.change_type(settings, e.value, DataType.DATETIME)
                else:
                    tmp = e.value
                self.capture_time = tmp
        elif e.index == 7:
            if e.value is None:
                self.start_time_current = None
            else:
                tmp = None
                if isinstance(e.value, bytearray):
                    tmp = _GXCommon.change_type(settings, e.value, DataType.DATETIME)
                else:
                    tmp = e.value
                self.start_time_current = tmp
        elif e.index == 8:
            if e.value is None:
                self.period = 0
            else:
                self.period = e.value
        elif e.index == 9:
            if e.value is None:
                self.number_of_periods = 0
            else:
                self.number_of_periods = e.value
        else:
            e.error = ErrorCode.READ_WRITE_DENIED

    setValue = _deprecated_method(set_value, "setValue", "set_value")

    def load(self, reader):
        """Restore COSEM attributes from the supplied Gurux XML reader."""
        self.current_average_value = _api_value(
            reader, "read_element_content_as_object", "readElementContentAsObject"
        )("CurrentAverageValue", None, self, 2)
        self.last_average_value = _api_value(
            reader, "read_element_content_as_object", "readElementContentAsObject"
        )("LastAverageValue", None, self, 3)
        self.scaler = _api_value(
            reader, "read_element_content_as_double", "readElementContentAsDouble"
        )("Scaler", 1)
        self.unit = Unit(
            _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )("Unit")
        )
        self.status = _api_value(
            reader, "read_element_content_as_object", "readElementContentAsObject"
        )("Status", None, self, 5)
        self.capture_time = _api_value(
            reader, "read_element_content_as_date_time", "readElementContentAsDateTime"
        )("CaptureTime")
        self.start_time_current = _api_value(
            reader, "read_element_content_as_date_time", "readElementContentAsDateTime"
        )("StartTimeCurrent")
        self.period = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("Period")
        self.number_of_periods = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("NumberOfPeriods")

    def save(self, writer):
        """Write the current COSEM attributes to the supplied Gurux XML writer."""
        _api_value(writer, "write_element_object", "writeElementObject")(
            "CurrentAverageValue", self.current_average_value
        )
        _api_value(writer, "write_element_object", "writeElementObject")(
            "LastAverageValue", self.last_average_value
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "Scaler", self.scaler, 1
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "Unit", int(self.unit)
        )
        _api_value(writer, "write_element_object", "writeElementObject")(
            "Status", self.status
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "CaptureTime", self.capture_time
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "StartTimeCurrent", self.start_time_current
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "Period", self.period
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "NumberOfPeriods", self.number_of_periods
        )

    capture_time, captureTime = _migrated_attribute("captureTime", "capture_time")
    current_average_value, currentAverageValue = _migrated_attribute(
        "currentAverageValue", "current_average_value"
    )
    last_average_value, lastAverageValue = _migrated_attribute(
        "lastAverageValue", "last_average_value"
    )
    logical_name, logicalName = _migrated_attribute("logicalName", "logical_name")
    number_of_periods, numberOfPeriods = _migrated_attribute(
        "numberOfPeriods", "number_of_periods"
    )
    start_time_current, startTimeCurrent = _migrated_attribute(
        "startTimeCurrent", "start_time_current"
    )
