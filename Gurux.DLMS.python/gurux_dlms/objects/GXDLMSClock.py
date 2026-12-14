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
"""Public protocol APIs for GXDLMSClock; obsolete spellings remain compatible."""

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
from ..GXDateTime import GXDateTime
from ..enums import ObjectType, DataType, ClockStatus
from .enums import ClockBase
from ..internal._GXLocalizer import _GXLocalizer


# pylint: disable=too-many-instance-attributes
class GXDLMSClock(GXDLMSObject, IGXDLMSBase):
    """
    Online help:
    http://www.gurux.fi/Gurux.DLMS.Objects.GXDLMSClock
    """

    def __init__(self, ln="0.0.1.0.0.255", sn=0):
        """
        Constructor.

        ln : Logical Name of the object.
        sn : Short Name of the object.
        """
        GXDLMSObject.__init__(self, ObjectType.CLOCK, ln, sn)
        self.time = None
        self.time_zone = 0
        self.status = ClockStatus.OK
        self.deviation = 0
        self.begin = GXDateTime()
        self.end = GXDateTime()
        self.enabled = False
        self.clock_base = ClockBase.NONE

    @_canonical_api("getUIDataType", "get_ui_data_type", "instance", {}, "method")
    def get_ui_data_type(self, index):
        """Return the display conversion type configured for an attribute."""
        if index in (2, 5, 6):
            return DataType.DATETIME
        # pylint: disable=super-with-arguments
        return super(GXDLMSClock, self).get_ui_data_type(index)

    getUIDataType = _deprecated_method(
        get_ui_data_type, "getUIDataType", "get_ui_data_type"
    )

    @_canonical_api("getValues", "get_values", "instance", {}, "method")
    def get_values(self):
        """Return native COSEM attribute values in protocol index order."""
        return [
            self.logical_name,
            self.time,
            self.time_zone,
            self.status,
            self.begin,
            self.end,
            self.deviation,
            self.enabled,
            self.clock_base,
        ]

    getValues = _deprecated_method(get_values, "getValues", "get_values")

    def invoke(self, settings, e):
        e.error = ErrorCode.READ_WRITE_DENIED

    #
    # Sets the meter's time to the nearest (+/-) quarter of an hour
    #      value
    # (*:00, *:15, *:30, *:45).
    #
    @_canonical_api("adjustToQuarter", "adjust_to_quarter", "instance", {}, "method")
    def adjust_to_quarter(self, client):
        """Sets the meter's time to the nearest (+/-) quarter of an hour value (*:00, *:15, *:30, *:45)."""
        return client.method(self, 1, 0, DataType.INT8)

    adjustToQuarter = _deprecated_method(
        adjust_to_quarter, "adjustToQuarter", "adjust_to_quarter"
    )

    @_canonical_api(
        "adjustToMeasuringPeriod",
        "adjust_to_measuring_period",
        "instance",
        {},
        "method",
    )
    def adjust_to_measuring_period(self, client):
        """Execute the adjust to measuring period operation using the supplied protocol state."""
        return client.method(self, 2, 0, DataType.INT8)

    adjustToMeasuringPeriod = _deprecated_method(
        adjust_to_measuring_period,
        "adjustToMeasuringPeriod",
        "adjust_to_measuring_period",
    )

    @_canonical_api("adjustToMinute", "adjust_to_minute", "instance", {}, "method")
    def adjust_to_minute(self, client):
        """Execute the adjust to minute operation using the supplied protocol state."""
        return client.method(self, 3, 0, DataType.INT8)

    adjustToMinute = _deprecated_method(
        adjust_to_minute, "adjustToMinute", "adjust_to_minute"
    )

    @_canonical_api(
        "adjustToPresetTime", "adjust_to_preset_time", "instance", {}, "method"
    )
    def adjust_to_preset_time(self, client):
        """Execute the adjust to preset time operation using the supplied protocol state."""
        return client.method(self, 4, 0, DataType.INT8)

    adjustToPresetTime = _deprecated_method(
        adjust_to_preset_time, "adjustToPresetTime", "adjust_to_preset_time"
    )

    @_canonical_api(
        "presetAdjustingTime",
        "preset_adjusting_time",
        "instance",
        {
            "presetTime": "preset_time",
            "validityIntervalStart": "validity_interval_start",
            "validityIntervalEnd": "validity_interval_end",
        },
        "method",
    )
    def preset_adjusting_time(
        self, client, preset_time, validity_interval_start, validity_interval_end
    ):
        """Execute the preset adjusting time operation using the supplied protocol state."""
        buff = GXByteBuffer(44)
        _api_value(buff, "set_uint8", "setUInt8")(DataType.STRUCTURE)
        _api_value(buff, "set_uint8", "setUInt8")(3)
        _GXCommon.set_data(None, buff, DataType.OCTET_STRING, preset_time)
        _GXCommon.set_data(None, buff, DataType.OCTET_STRING, validity_interval_start)
        _GXCommon.set_data(None, buff, DataType.OCTET_STRING, validity_interval_end)
        return client.method(self, 5, buff.array(), DataType.ARRAY)

    presetAdjustingTime = _deprecated_method(
        preset_adjusting_time, "presetAdjustingTime", "preset_adjusting_time"
    )

    #
    # Shifts the time by n (-900 <= n <= 900) s.
    #
    @_canonical_api(
        "shiftTime", "shift_time", "instance", {"forTime": "for_time"}, "method"
    )
    def shift_time(self, client, for_time):
        """Shifts the time by n (-900 <= n <= 900) s."""
        if for_time < -900 or for_time > 900:
            raise ValueError("Invalid shift time.")
        return client.method(self, 6, int(for_time), DataType.INT16)

    shiftTime = _deprecated_method(shift_time, "shiftTime", "shift_time")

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
        #  Time
        if all_ or self.can_read(2):
            attributes.append(2)
        #  TimeZone
        if all_ or not self.is_read(3):
            attributes.append(3)
        #  Status
        if all_ or self.can_read(4):
            attributes.append(4)
        #  Begin
        if all_ or not self.is_read(5):
            attributes.append(5)
        #  End
        if all_ or not self.is_read(6):
            attributes.append(6)
        #  Deviation
        if all_ or not self.is_read(7):
            attributes.append(7)
        #  Enabled
        if all_ or not self.is_read(8):
            attributes.append(8)
        #  ClockBase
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
        return 6

    getMethodCount = _deprecated_method(
        get_method_count, "getMethodCount", "get_method_count"
    )

    @_canonical_api("getNames", "get_names", "instance", {}, "method")
    def get_names(self):
        """Return display labels in COSEM attribute-index order."""
        return (
            _GXLocalizer.gettext("Logical name"),
            _GXLocalizer.gettext("Time"),
            _GXLocalizer.gettext("Time zone"),
            _GXLocalizer.gettext("Status"),
            _GXLocalizer.gettext("Begin"),
            _GXLocalizer.gettext("End"),
            _GXLocalizer.gettext("Deviation"),
            _GXLocalizer.gettext("Enabled"),
            _GXLocalizer.gettext("Clock base"),
        )

    getNames = _deprecated_method(get_names, "getNames", "get_names")

    @_canonical_api("getMethodNames", "get_method_names", "instance", {}, "method")
    def get_method_names(self):
        """Return display labels in COSEM method-index order."""
        return (
            _GXLocalizer.gettext("Adjust to quarter"),
            _GXLocalizer.gettext("Adjust to measuring period"),
            _GXLocalizer.gettext("Adjust to minute"),
            _GXLocalizer.gettext("Adjust to preset time"),
            _GXLocalizer.gettext("Preset adjusting time"),
            _GXLocalizer.gettext("Shift time"),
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
            ret = DataType.INT16
        elif index == 4:
            ret = DataType.UINT8
        elif index == 5:
            ret = DataType.OCTET_STRING
        elif index == 6:
            ret = DataType.OCTET_STRING
        elif index == 7:
            ret = DataType.INT8
        elif index == 8:
            ret = DataType.BOOLEAN
        elif index == 9:
            ret = DataType.ENUM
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
            ret = self.time
        elif e.index == 3:
            ret = int(self.time_zone)
        elif e.index == 4:
            ret = self.status
        elif e.index == 5:
            ret = self.begin
        elif e.index == 6:
            ret = self.end
        elif e.index == 7:
            ret = self.deviation
        elif e.index == 8:
            ret = self.enabled
        elif e.index == 9:
            ret = self.clock_base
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
        # pylint: disable=bad-option-value,redefined-variable-type
        """Assign a decoded COSEM attribute and report invalid access in the event."""
        if e.index == 1:
            self.logical_name = _GXCommon.to_logical_name(e.value)
        elif e.index == 2:
            if isinstance(e.value, bytearray):
                self.time = _GXCommon.change_type(settings, e.value, DataType.DATETIME)
            else:
                self.time = e.value
        elif e.index == 3:
            if e.value is None:
                self.time_zone = 0
            else:
                self.time_zone = e.value
        elif e.index == 4:
            if e.value is None:
                self.status = ClockStatus.OK
            else:
                self.status = e.value
        elif e.index == 5:
            if e.value is None:
                self.begin = GXDateTime()
            elif isinstance(e.value, bytearray):
                self.begin = _GXCommon.change_type(settings, e.value, DataType.DATETIME)
            else:
                self.begin = e.value
        elif e.index == 6:
            if e.value is None:
                self.end = GXDateTime()
            elif isinstance(e.value, bytearray):
                self.end = _GXCommon.change_type(settings, e.value, DataType.DATETIME)
            else:
                self.end = e.value
        elif e.index == 7:
            if e.value is None:
                self.deviation = 0
            else:
                self.deviation = e.value
        elif e.index == 8:
            if e.value is None:
                self.enabled = False
            else:
                self.enabled = e.value
        elif e.index == 9:
            if e.value is None:
                self.clock_base = ClockBase.NONE
            else:
                self.clock_base = e.value
        else:
            e.error = ErrorCode.READ_WRITE_DENIED

    setValue = _deprecated_method(set_value, "setValue", "set_value")

    def load(self, reader):
        """Restore COSEM attributes from the supplied Gurux XML reader."""
        self.time = _api_value(
            reader, "read_element_content_as_date_time", "readElementContentAsDateTime"
        )("Time")
        self.time_zone = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("TimeZone")
        self.status = ClockStatus(
            _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )("Status")
        )
        self.begin = _api_value(
            reader, "read_element_content_as_date_time", "readElementContentAsDateTime"
        )("Begin")
        self.end = _api_value(
            reader, "read_element_content_as_date_time", "readElementContentAsDateTime"
        )("End")
        self.deviation = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("Deviation")
        self.enabled = (
            _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )("Enabled")
            != 0
        )
        self.clock_base = ClockBase(
            _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )("ClockBase")
        )

    def save(self, writer):
        """Write the current COSEM attributes to the supplied Gurux XML writer."""
        _api_value(writer, "write_element_string", "writeElementString")(
            "Time", self.time
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "TimeZone", self.time_zone
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "Status", int(self.status)
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "Begin", self.begin
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "End", self.end
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "Deviation", self.deviation
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "Enabled", self.enabled
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "ClockBase", int(self.clock_base)
        )

    clock_base, clockBase = _migrated_attribute("clockBase", "clock_base")
    logical_name, logicalName = _migrated_attribute("logicalName", "logical_name")
    time_zone, timeZone = _migrated_attribute("timeZone", "time_zone")
