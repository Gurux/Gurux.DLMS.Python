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
"""Public protocol APIs for GXDLMSActivityCalendar; obsolete spellings remain compatible."""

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
from ..GXDateTime import GXDateTime
from ..internal._GXCommon import _GXCommon
from ..GXByteBuffer import GXByteBuffer
from ..enums import ObjectType, DataType
from .GXDLMSSeasonProfile import GXDLMSSeasonProfile
from .GXDLMSWeekProfile import GXDLMSWeekProfile
from .GXDLMSDayProfile import GXDLMSDayProfile
from .GXDLMSDayProfileAction import GXDLMSDayProfileAction
from ..internal._GXLocalizer import _GXLocalizer


# pylint: disable=too-many-public-methods, too-many-instance-attributes
class GXDLMSActivityCalendar(GXDLMSObject, IGXDLMSBase):
    """
    Online help:
    http://www.gurux.fi/Gurux.DLMS.Objects.GXDLMSActivityCalendar
    """

    def __init__(self, ln="0.0.13.0.0.255", sn=0):
        """
        Constructor.

        ln : Logical Name of the object.
        sn : Short Name of the object.
        """
        GXDLMSObject.__init__(self, ObjectType.ACTIVITY_CALENDAR, ln, sn)
        self.calendar_name_active = None
        self.season_profile_active = None
        self.week_profile_table_active = None
        self.day_profile_table_active = None
        self.calendar_name_passive = None
        self.season_profile_passive = None
        self.week_profile_table_passive = None
        self.day_profile_table_passive = None
        self.time = GXDateTime(__import__("datetime").datetime(1970,1,1))
        self.is_sec = False

    @_canonical_api("getValues", "get_values", "instance", {}, "method")
    def get_values(self):
        """Return native COSEM attribute values in protocol index order."""
        return [
            self.logical_name,
            self.calendar_name_active,
            self.season_profile_active,
            self.week_profile_table_active,
            self.day_profile_table_active,
            self.calendar_name_passive,
            self.season_profile_passive,
            self.week_profile_table_passive,
            self.day_profile_table_passive,
            self.time,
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
        #  CalendarNameActive
        if all_ or self.can_read(2):
            attributes.append(2)
        #  SeasonProfileActive
        if all_ or self.can_read(3):
            attributes.append(3)
        #  WeekProfileTableActive
        if all_ or self.can_read(4):
            attributes.append(4)
        #  DayProfileTableActive
        if all_ or self.can_read(5):
            attributes.append(5)
        #  CalendarNamePassive
        if all_ or self.can_read(6):
            attributes.append(6)
        #  SeasonProfilePassive
        if all_ or self.can_read(7):
            attributes.append(7)
        #  WeekProfileTablePassive
        if all_ or self.can_read(8):
            attributes.append(8)
        #  DayProfileTablePassive
        if all_ or self.can_read(9):
            attributes.append(9)
        #  Time.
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
    # This method copies all passive properties to the active.
    #
    @_canonical_api(
        "activatePassiveCalendar", "activate_passive_calendar", "instance", {}, "method"
    )
    def activate_passive_calendar(self, client):
        """This method copies all passive properties to the active."""
        return client.method(self, 1, int(0), DataType.INT8)

    activatePassiveCalendar = _deprecated_method(
        activate_passive_calendar,
        "activatePassiveCalendar",
        "activate_passive_calendar",
    )

    #
    # Returns amount of methods.
    #
    @_canonical_api("getMethodCount", "get_method_count", "instance", {}, "method")
    def get_method_count(self):
        """Return the number of methods supported by this object version."""
        return 1

    getMethodCount = _deprecated_method(
        get_method_count, "getMethodCount", "get_method_count"
    )

    @_canonical_api("getNames", "get_names", "instance", {}, "method")
    def get_names(self):
        """Return display labels in COSEM attribute-index order."""
        return (
            _GXLocalizer.gettext("Logical name"),
            _GXLocalizer.gettext("Active calendar name"),
            _GXLocalizer.gettext("Active season profile"),
            _GXLocalizer.gettext("Active week profile table"),
            _GXLocalizer.gettext("Active day profile table"),
            _GXLocalizer.gettext("Passive calendar name"),
            _GXLocalizer.gettext("Passive season profile"),
            _GXLocalizer.gettext("Passive week profile table"),
            _GXLocalizer.gettext("Passive day profile table"),
            _GXLocalizer.gettext("Time"),
        )

    getNames = _deprecated_method(get_names, "getNames", "get_names")

    @_canonical_api("getMethodNames", "get_method_names", "instance", {}, "method")
    def get_method_names(self):
        """Return display labels in COSEM method-index order."""
        return (_GXLocalizer.gettext("Activate passive calendar"),)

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
            ret = DataType.ARRAY
        elif index == 4:
            ret = DataType.ARRAY
        elif index == 5:
            ret = DataType.ARRAY
        elif index == 6:
            ret = DataType.OCTET_STRING
        elif index == 7:
            ret = DataType.ARRAY
        elif index == 8:
            ret = DataType.ARRAY
        elif index == 9:
            ret = DataType.ARRAY
        elif index == 10:
            if self.is_sec:
                ret = DataType.DATETIME
            else:
                ret = DataType.OCTET_STRING
        else:
            raise ValueError("getDataType failed. Invalid attribute index.")
        return ret

    getDataType = _deprecated_method(get_data_type, "getDataType", "get_data_type")

    @classmethod
    def __getSeasonProfile(cls, settings, target):
        """Return the protocol representation of season profile."""
        data = GXByteBuffer()
        _api_value(data, "set_uint8", "setUInt8")(DataType.ARRAY)
        if target is None:
            #  Add count
            _GXCommon.set_object_count(0, data)
        else:
            #  Add count
            _GXCommon.set_object_count(len(target), data)
            for it in target:
                _api_value(data, "set_uint8", "setUInt8")(DataType.STRUCTURE)
                _api_value(data, "set_uint8", "setUInt8")(3)
                _GXCommon.set_data(settings, data, DataType.OCTET_STRING, it.name)
                _GXCommon.set_data(settings, data, DataType.OCTET_STRING, it.start)
                _GXCommon.set_data(
                    settings,
                    data,
                    DataType.OCTET_STRING,
                    _api_value(it, "week_name", "weekName"),
                )
        return data.array()

    @classmethod
    def __getWeekProfileTable(cls, settings, target):
        """Return the protocol representation of week profile table."""
        data = GXByteBuffer()
        _api_value(data, "set_uint8", "setUInt8")(DataType.ARRAY)
        if target is None:
            #  Add count
            _GXCommon.set_object_count(0, data)
        else:
            #  Add count
            _GXCommon.set_object_count(len(target), data)
            for it in target:
                _api_value(data, "set_uint8", "setUInt8")(DataType.STRUCTURE)
                _api_value(data, "set_uint8", "setUInt8")(8)
                _GXCommon.set_data(settings, data, DataType.OCTET_STRING, it.name)
                _GXCommon.set_data(settings, data, DataType.UINT8, it.monday)
                _GXCommon.set_data(settings, data, DataType.UINT8, it.tuesday)
                _GXCommon.set_data(settings, data, DataType.UINT8, it.wednesday)
                _GXCommon.set_data(settings, data, DataType.UINT8, it.thursday)
                _GXCommon.set_data(settings, data, DataType.UINT8, it.friday)
                _GXCommon.set_data(settings, data, DataType.UINT8, it.saturday)
                _GXCommon.set_data(settings, data, DataType.UINT8, it.sunday)
        return data.array()

    @classmethod
    def __getDayProfileTable(cls, settings, target):
        """Return the protocol representation of day profile table."""
        data = GXByteBuffer()
        _api_value(data, "set_uint8", "setUInt8")(DataType.ARRAY)
        if target is None:
            #  Add count
            _GXCommon.set_object_count(0, data)
        else:
            #  Add count
            _GXCommon.set_object_count(len(target), data)
            for it in target:
                _api_value(data, "set_uint8", "setUInt8")(DataType.STRUCTURE)
                _api_value(data, "set_uint8", "setUInt8")(2)
                _GXCommon.set_data(
                    settings, data, DataType.UINT8, _api_value(it, "day_id", "dayId")
                )
                _api_value(data, "set_uint8", "setUInt8")(DataType.ARRAY)
                #  Add count
                _GXCommon.set_object_count(
                    len(_api_value(it, "day_schedules", "daySchedules")), data
                )
                for action in _api_value(it, "day_schedules", "daySchedules"):
                    _api_value(data, "set_uint8", "setUInt8")(DataType.STRUCTURE)
                    _api_value(data, "set_uint8", "setUInt8")(3)
                    _GXCommon.set_data(
                        settings,
                        data,
                        DataType.OCTET_STRING,
                        _api_value(action, "start_time", "startTime"),
                    )
                    _GXCommon.set_data(
                        settings,
                        data,
                        DataType.OCTET_STRING,
                        _GXCommon.logical_name_to_bytes(
                            _api_value(
                                action, "script_logical_name", "scriptLogicalName"
                            )
                        ),
                    )
                    _GXCommon.set_data(
                        settings,
                        data,
                        DataType.UINT16,
                        int(_api_value(action, "script_selector", "scriptSelector")),
                    )
        return data.array()

    #
    # Returns value of given attribute.
    #
    @_canonical_api("getValue", "get_value", "instance", {}, "method")
    def get_value(self, settings, e):
        """Read the requested COSEM attribute and report invalid access in the event."""
        if e.index == 1:
            ret = _GXCommon.logical_name_to_bytes(self.logical_name)
        elif e.index == 2:
            # pylint: disable=bad-option-value,redefined-variable-type
            if not self.calendar_name_active:
                ret = None
            elif self.is_sec:
                ret = GXByteBuffer.hex_to_bytes(self.calendar_name_active)
            else:
                ret = self.calendar_name_active.encode("utf-8")
        elif e.index == 3:
            ret = self.__getSeasonProfile(settings, self.season_profile_active)
        elif e.index == 4:
            ret = self.__getWeekProfileTable(settings, self.week_profile_table_active)
        elif e.index == 5:
            ret = self.__getDayProfileTable(settings, self.day_profile_table_active)
        elif e.index == 6:
            if self.calendar_name_passive is None:
                ret = None
            elif self.is_sec:
                ret = GXByteBuffer.hex_to_bytes(self.calendar_name_passive)
            else:
                ret = self.calendar_name_passive.encode()
        elif e.index == 7:
            ret = self.__getSeasonProfile(settings, self.season_profile_passive)
        elif e.index == 8:
            ret = self.__getWeekProfileTable(settings, self.week_profile_table_passive)
        elif e.index == 9:
            ret = self.__getDayProfileTable(settings, self.day_profile_table_passive)
        elif e.index == 10:
            ret = self.time
        else:
            ret = None
            e.error = ErrorCode.READ_WRITE_DENIED
        return ret

    getValue = _deprecated_method(get_value, "getValue", "get_value")

    @classmethod
    def __setSeasonProfile(cls, settings, value):
        """Update the stored season profile protocol state."""
        items = []
        if value:
            for item in value:
                it = GXDLMSSeasonProfile()
                it.name = item[0]
                it.start = _GXCommon.change_type(settings, item[1], DataType.DATETIME)
                _api_slot(it, "week_name", "weekName").value = item[2]
                items.append(it)
        return items

    @classmethod
    def __setWeekProfileTable(cls, value):
        items = []
        if value:
            for item in value:
                it = GXDLMSWeekProfile()
                it.name = item[0]
                it.monday = item[1]
                it.tuesday = item[2]
                it.wednesday = item[3]
                it.thursday = item[4]
                it.friday = item[5]
                it.saturday = item[6]
                it.sunday = item[7]
                items.append(it)
        return items

    @classmethod
    def __setDayProfileTable(cls, settings, value):
        """Update the stored day profile table protocol state."""
        items = []
        if value:
            for item in value:
                it = GXDLMSDayProfile()
                _api_slot(it, "day_id", "dayId").value = item[0]
                _api_slot(it, "day_schedules", "daySchedules").value = []
                for it2 in item[1]:
                    ac = GXDLMSDayProfileAction()
                    _api_slot(ac, "start_time", "startTime").value = (
                        _GXCommon.change_type(settings, it2[0], DataType.TIME)
                    )
                    _api_slot(ac, "script_logical_name", "scriptLogicalName").value = (
                        _GXCommon.to_logical_name(it2[1])
                    )
                    _api_slot(ac, "script_selector", "scriptSelector").value = it2[2]
                    _api_value(it, "day_schedules", "daySchedules").append(ac)
                items.append(it)
        return items

    #
    # Set value of given attribute.
    #
    @_canonical_api("setValue", "set_value", "instance", {}, "method")
    def set_value(self, settings, e):
        """Assign a decoded COSEM attribute and report invalid access in the event."""
        if e.index == 1:
            self.logical_name = _GXCommon.to_logical_name(e.value)
        elif e.index == 2:
            if self.is_sec or not GXByteBuffer.is_ascii_string(e.value):
                self.calendar_name_active = GXByteBuffer.hex(e.value)
            else:
                self.calendar_name_active = e.value.decode("utf-8").strip("\x00")
        elif e.index == 3:
            self.season_profile_active = self.__setSeasonProfile(settings, e.value)
        elif e.index == 4:
            self.week_profile_table_active = self.__setWeekProfileTable(e.value)
        elif e.index == 5:
            self.day_profile_table_active = self.__setDayProfileTable(settings, e.value)
        elif e.index == 6:
            if self.is_sec or not GXByteBuffer.is_ascii_string(e.value):
                self.calendar_name_passive = GXByteBuffer.hex(e.value)
            else:
                self.calendar_name_passive = e.value.decode("utf-8").strip("\x00")
        elif e.index == 7:
            self.season_profile_passive = self.__setSeasonProfile(settings, e.value)
        elif e.index == 8:
            self.week_profile_table_passive = self.__setWeekProfileTable(e.value)
        elif e.index == 9:
            self.day_profile_table_passive = self.__setDayProfileTable(
                settings, e.value
            )
        elif e.index == 10:
            if isinstance(e.value, GXDateTime):
                self.time = e.value
            else:
                self.time = _GXCommon.change_type(settings, e.value, DataType.DATETIME)
        else:
            e.error = ErrorCode.READ_WRITE_DENIED

    setValue = _deprecated_method(set_value, "setValue", "set_value")

    @classmethod
    @_canonical_api("loadSeasonProfile", "load_season_profile", "class", {}, "method")
    def load_season_profile(cls, reader, name):
        """Execute the load season profile operation using the supplied protocol state."""
        list_ = []
        if _api_value(reader, "is_start_element", "isStartElement")(name, True):
            while _api_value(reader, "is_start_element", "isStartElement")(
                "Item", True
            ):
                it = GXDLMSSeasonProfile()
                it.name = GXByteBuffer.hex_to_bytes(
                    _api_value(
                        reader,
                        "read_element_content_as_string",
                        "readElementContentAsString",
                    )("Name")
                )
                it.start = _api_value(
                    reader,
                    "read_element_content_as_date_time",
                    "readElementContentAsDateTime",
                )("Start")
                _api_slot(it, "week_name", "weekName").value = (
                    GXByteBuffer.hex_to_bytes(
                        _api_value(
                            reader,
                            "read_element_content_as_string",
                            "readElementContentAsString",
                        )("WeekName")
                    )
                )
                list_.append(it)
            _api_value(reader, "read_end_element", "readEndElement")(name)
        return list_

    loadSeasonProfile = _deprecated_method(
        load_season_profile, "loadSeasonProfile", "load_season_profile"
    )

    @classmethod
    @_canonical_api(
        "loadWeekProfileTable", "load_week_profile_table", "class", {}, "method"
    )
    def load_week_profile_table(cls, reader, name):
        """Execute the load week profile table operation using the supplied protocol state."""
        list_ = []
        if _api_value(reader, "is_start_element", "isStartElement")(name, True):
            while _api_value(reader, "is_start_element", "isStartElement")(
                "Item", True
            ):
                it = GXDLMSWeekProfile()
                it.name = GXByteBuffer.hex_to_bytes(
                    _api_value(
                        reader,
                        "read_element_content_as_string",
                        "readElementContentAsString",
                    )("Name")
                )
                it.monday = _api_value(
                    reader, "read_element_content_as_int", "readElementContentAsInt"
                )("Monday")
                it.tuesday = _api_value(
                    reader, "read_element_content_as_int", "readElementContentAsInt"
                )("Tuesday")
                it.wednesday = _api_value(
                    reader, "read_element_content_as_int", "readElementContentAsInt"
                )("Wednesday")
                it.thursday = _api_value(
                    reader, "read_element_content_as_int", "readElementContentAsInt"
                )("Thursday")
                it.friday = _api_value(
                    reader, "read_element_content_as_int", "readElementContentAsInt"
                )("Friday")
                it.saturday = _api_value(
                    reader, "read_element_content_as_int", "readElementContentAsInt"
                )("Saturday")
                it.sunday = _api_value(
                    reader, "read_element_content_as_int", "readElementContentAsInt"
                )("Sunday")
                list_.append(it)
            _api_value(reader, "read_end_element", "readEndElement")(name)
        return list_

    loadWeekProfileTable = _deprecated_method(
        load_week_profile_table, "loadWeekProfileTable", "load_week_profile_table"
    )

    @classmethod
    @_canonical_api(
        "loadDayProfileTable", "load_day_profile_table", "class", {}, "method"
    )
    def load_day_profile_table(cls, reader, name):
        """Execute the load day profile table operation using the supplied protocol state."""
        list_ = []
        if _api_value(reader, "is_start_element", "isStartElement")(name, True):
            while _api_value(reader, "is_start_element", "isStartElement")(
                "Item", True
            ):
                it = GXDLMSDayProfile()
                _api_slot(it, "day_id", "dayId").value = _api_value(
                    reader, "read_element_content_as_int", "readElementContentAsInt"
                )("DayId")
                list_.append(it)
                _api_slot(it, "day_schedules", "daySchedules").value = []
                if _api_value(reader, "is_start_element", "isStartElement")(
                    "Actions", True
                ):
                    while _api_value(reader, "is_start_element", "isStartElement")(
                        "Action", True
                    ):
                        d = GXDLMSDayProfileAction()
                        _api_value(it, "day_schedules", "daySchedules").append(d)
                        _api_slot(d, "start_time", "startTime").value = _api_value(
                            reader,
                            "read_element_content_as_time",
                            "readElementContentAsTime",
                        )("Start")
                        _api_slot(
                            d, "script_logical_name", "scriptLogicalName"
                        ).value = _api_value(
                            reader,
                            "read_element_content_as_string",
                            "readElementContentAsString",
                        )(
                            "LN"
                        )
                        _api_slot(d, "script_selector", "scriptSelector").value = (
                            _api_value(
                                reader,
                                "read_element_content_as_int",
                                "readElementContentAsInt",
                            )("Selector")
                        )
                    _api_value(reader, "read_end_element", "readEndElement")("Actions")
            _api_value(reader, "read_end_element", "readEndElement")(name)
        return list_

    loadDayProfileTable = _deprecated_method(
        load_day_profile_table, "loadDayProfileTable", "load_day_profile_table"
    )

    def load(self, reader):
        """Restore COSEM attributes from the supplied Gurux XML reader."""
        self.calendar_name_active = _api_value(
            reader, "read_element_content_as_string", "readElementContentAsString"
        )("CalendarNameActive")
        self.season_profile_active = self.load_season_profile(
            reader, "SeasonProfileActive"
        )
        self.week_profile_table_active = self.load_week_profile_table(
            reader, "WeekProfileTableActive"
        )
        self.day_profile_table_active = self.load_day_profile_table(
            reader, "DayProfileTableActive"
        )
        self.calendar_name_passive = _api_value(
            reader, "read_element_content_as_string", "readElementContentAsString"
        )("CalendarNamePassive")
        self.season_profile_passive = self.load_season_profile(
            reader, "SeasonProfilePassive"
        )
        self.week_profile_table_passive = self.load_week_profile_table(
            reader, "WeekProfileTablePassive"
        )
        self.day_profile_table_passive = self.load_day_profile_table(
            reader, "DayProfileTablePassive"
        )
        self.time = _api_value(
            reader, "read_element_content_as_date_time", "readElementContentAsDateTime"
        )("Time")

    @classmethod
    @_canonical_api("saveSeasonProfile", "save_season_profile", "class", {}, "method")
    def save_season_profile(cls, writer, list_, name):
        """Execute the save season profile operation using the supplied protocol state."""
        if list_:
            _api_value(writer, "write_start_element", "writeStartElement")(name)
            for it in list_:
                _api_value(writer, "write_start_element", "writeStartElement")("Item")
                str_ = it.name
                if isinstance(str_, (bytearray, bytes)):
                    str_ = GXByteBuffer.hex(str_)
                _api_value(writer, "write_element_string", "writeElementString")(
                    "Name", str_
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "Start", it.start
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "WeekName",
                    GXByteBuffer.hex(_api_value(it, "week_name", "weekName")),
                )
                _api_value(writer, "write_end_element", "writeEndElement")()
            _api_value(writer, "write_end_element", "writeEndElement")()

    saveSeasonProfile = _deprecated_method(
        save_season_profile, "saveSeasonProfile", "save_season_profile"
    )

    @classmethod
    @_canonical_api(
        "saveWeekProfileTable", "save_week_profile_table", "class", {}, "method"
    )
    def save_week_profile_table(cls, writer, list_, name):
        """Execute the save week profile table operation using the supplied protocol state."""
        if list_:
            _api_value(writer, "write_start_element", "writeStartElement")(name)
            for it in list_:
                _api_value(writer, "write_start_element", "writeStartElement")("Item")
                _api_value(writer, "write_element_string", "writeElementString")(
                    "Name", GXByteBuffer.hex(it.name)
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "Monday", it.monday
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "Tuesday", it.tuesday
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "Wednesday", it.wednesday
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "Thursday", it.thursday
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "Friday", it.friday
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "Saturday", it.saturday
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "Sunday", it.sunday
                )
                _api_value(writer, "write_end_element", "writeEndElement")()
            _api_value(writer, "write_end_element", "writeEndElement")()

    saveWeekProfileTable = _deprecated_method(
        save_week_profile_table, "saveWeekProfileTable", "save_week_profile_table"
    )

    @classmethod
    @_canonical_api(
        "saveDayProfileTable", "save_day_profile_table", "class", {}, "method"
    )
    def save_day_profile_table(cls, writer, list_, name):
        """Execute the save day profile table operation using the supplied protocol state."""
        if list_:
            _api_value(writer, "write_start_element", "writeStartElement")(name)
            for it in list_:
                _api_value(writer, "write_start_element", "writeStartElement")("Item")
                _api_value(writer, "write_element_string", "writeElementString")(
                    "DayId", _api_value(it, "day_id", "dayId")
                )
                _api_value(writer, "write_start_element", "writeStartElement")(
                    "Actions"
                )
                for d in _api_value(it, "day_schedules", "daySchedules"):
                    _api_value(writer, "write_start_element", "writeStartElement")(
                        "Action"
                    )
                    _api_value(writer, "write_element_string", "writeElementString")(
                        "Start", _api_value(d, "start_time", "startTime")
                    )
                    _api_value(writer, "write_element_string", "writeElementString")(
                        "LN", _api_value(d, "script_logical_name", "scriptLogicalName")
                    )
                    _api_value(writer, "write_element_string", "writeElementString")(
                        "Selector", _api_value(d, "script_selector", "scriptSelector")
                    )
                    _api_value(writer, "write_end_element", "writeEndElement")()
                _api_value(writer, "write_end_element", "writeEndElement")()
                _api_value(writer, "write_end_element", "writeEndElement")()
            _api_value(writer, "write_end_element", "writeEndElement")()

    saveDayProfileTable = _deprecated_method(
        save_day_profile_table, "saveDayProfileTable", "save_day_profile_table"
    )

    def save(self, writer):
        """Write the current COSEM attributes to the supplied Gurux XML writer."""
        _api_value(writer, "write_element_string", "writeElementString")(
            "CalendarNameActive", self.calendar_name_active
        )
        self.save_season_profile(
            writer, self.season_profile_active, "SeasonProfileActive"
        )
        self.save_week_profile_table(
            writer, self.week_profile_table_active, "WeekProfileTableActive"
        )
        self.save_day_profile_table(
            writer, self.day_profile_table_active, "DayProfileTableActive"
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "CalendarNamePassive", self.calendar_name_passive
        )
        self.save_season_profile(
            writer, self.season_profile_passive, "SeasonProfilePassive"
        )
        self.save_week_profile_table(
            writer, self.week_profile_table_passive, "WeekProfileTablePassive"
        )
        self.save_day_profile_table(
            writer, self.day_profile_table_passive, "DayProfileTablePassive"
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "Time", self.time
        )

    calendar_name_active, calendarNameActive = _migrated_attribute(
        "calendarNameActive", "calendar_name_active"
    )
    calendar_name_passive, calendarNamePassive = _migrated_attribute(
        "calendarNamePassive", "calendar_name_passive"
    )
    day_profile_table_active, dayProfileTableActive = _migrated_attribute(
        "dayProfileTableActive", "day_profile_table_active"
    )
    day_profile_table_passive, dayProfileTablePassive = _migrated_attribute(
        "dayProfileTablePassive", "day_profile_table_passive"
    )
    is_sec, isSec = _migrated_attribute("isSec", "is_sec")
    logical_name, logicalName = _migrated_attribute("logicalName", "logical_name")
    season_profile_active, seasonProfileActive = _migrated_attribute(
        "seasonProfileActive", "season_profile_active"
    )
    season_profile_passive, seasonProfilePassive = _migrated_attribute(
        "seasonProfilePassive", "season_profile_passive"
    )
    week_profile_table_active, weekProfileTableActive = _migrated_attribute(
        "weekProfileTableActive", "week_profile_table_active"
    )
    week_profile_table_passive, weekProfileTablePassive = _migrated_attribute(
        "weekProfileTablePassive", "week_profile_table_passive"
    )
