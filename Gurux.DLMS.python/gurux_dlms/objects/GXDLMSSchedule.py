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
"""Public protocol APIs for GXDLMSSchedule; obsolete spellings remain compatible."""

from .._api_migration import (
    _canonical_api,
    _deprecated_method,
    _migrated_attribute,
)


from .GXDLMSObject import GXDLMSObject
from .IGXDLMSBase import IGXDLMSBase
from ..enums import ErrorCode
from ..internal._GXCommon import _GXCommon
from .enums import Weekdays
from ..enums import ObjectType, DataType
from .GXDLMSScheduleEntry import GXDLMSScheduleEntry
from ..GXDate import GXDate
from ..GXTime import GXTime
from ..GXByteBuffer import GXByteBuffer
from ..GXBitString import GXBitString
from ..internal._GXLocalizer import _GXLocalizer


# pylint: disable=too-many-instance-attributes
class GXDLMSSchedule(GXDLMSObject, IGXDLMSBase):
    """
    Online help:
    http://www.gurux.fi/Gurux.DLMS.Objects.GXDLMSSchedule
    """

    def __init__(self, ln=None, sn=0):
        """
        Constructor.

        ln : Logical Name of the object.
        sn : Short Name of the object.
        """
        # pylint: disable=super-with-arguments
        super(GXDLMSSchedule, self).__init__(ObjectType.SCHEDULE, ln, sn)
        # Specifies the scripts to be executed at given times.
        self.entries = []

    @_canonical_api("getValues", "get_values", "instance", {}, "method")
    def get_values(self):
        """Return native COSEM attribute values in protocol index order."""
        return [self.logical_name, self.entries]

    getValues = _deprecated_method(get_values, "getValues", "get_values")

    #
    # Add entry to entries list.
    #
    # client: DLMS client.
    # entry: Schedule entry.
    # Returns Action bytes.
    def insert(self, client, entry):
        """Add entry to entries list. client: DLMS client. entry: Schedule entry. Returns Action bytes."""
        data = GXByteBuffer()
        self.add_entry(entry, data)
        return client.method(self, 2, data.array(), DataType.STRUCTURE)

    #
    # Remove entry from entries list.
    #
    # client: DLMS client.
    # entry: Schedule entry.
    # Returns Action bytes.
    def delete(self, client, entry):
        """Remove entry from entries list. client: DLMS client. entry: Schedule entry. Returns Action bytes."""
        data = GXByteBuffer()
        data.set_uint8(DataType.STRUCTURE)
        # Add structure size.
        data.set_uint8(2)
        # firstIndex
        _GXCommon.set_data(None, data, DataType.UINT16, entry.index)
        # lastIndex
        _GXCommon.set_data(None, data, DataType.UINT16, entry.index)
        return client.method(self, 3, data.array(), DataType.STRUCTURE)

    #
    # Enable entry from entries list.
    #
    # client: DLMS client.
    # entry: Schedule entries.
    # Returns Action bytes.
    def enable(self, client, entry):
        """Enable entry from entries list. client: DLMS client. entry: Schedule entries. Returns Action bytes."""
        data = GXByteBuffer()
        data.set_uint8(DataType.STRUCTURE)
        # Add structure size.
        data.set_uint8(4)
        # firstIndex
        _GXCommon.set_data(None, data, DataType.UINT16, entry.index)
        # lastIndex
        _GXCommon.set_data(None, data, DataType.UINT16, entry.index)
        _GXCommon.set_data(None, data, DataType.UINT16, 0)
        _GXCommon.set_data(None, data, DataType.UINT16, 0)
        return client.method(self, 1, data.array(), DataType.STRUCTURE)

    #
    # Disable entry from entries list.
    #
    # client: DLMS client.
    # entry: Schedule entries.
    # Returns Action bytes.
    def disable(self, client, entry):
        """Disable entry from entries list. client: DLMS client. entry: Schedule entries. Returns Action bytes."""
        data = GXByteBuffer()
        data.set_uint8(DataType.STRUCTURE)
        # Add structure size.
        data.set_uint8(4)
        # firstIndex
        _GXCommon.set_data(None, data, DataType.UINT16, 0)
        _GXCommon.set_data(None, data, DataType.UINT16, 0)
        _GXCommon.set_data(None, data, DataType.UINT16, entry.index)
        # lastIndex
        _GXCommon.set_data(None, data, DataType.UINT16, entry.index)
        return client.method(self, 1, data.array(), DataType.STRUCTURE)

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
        #  Entries
        if all_ or not self.is_read(2):
            attributes.append(2)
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
        return 2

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
        return (_GXLocalizer.gettext("Logical name"), _GXLocalizer.gettext("Entries"))

    getNames = _deprecated_method(get_names, "getNames", "get_names")

    @_canonical_api("getMethodNames", "get_method_names", "instance", {}, "method")
    def get_method_names(self):
        """Return display labels in COSEM method-index order."""
        return (
            _GXLocalizer.gettext("Enable/disable"),
            _GXLocalizer.gettext("Insert"),
            _GXLocalizer.gettext("Delete"),
        )

    getMethodNames = _deprecated_method(
        get_method_names, "getMethodNames", "get_method_names"
    )

    @_canonical_api("getDataType", "get_data_type", "instance", {}, "method")
    def get_data_type(self, index):
        """Return the DLMS wire type of the requested attribute or value."""
        if index == 1:
            return DataType.OCTET_STRING
        if index == 2:
            return DataType.ARRAY
        raise ValueError("getDataType failed. Invalid attribute index.")

    getDataType = _deprecated_method(get_data_type, "getDataType", "get_data_type")

    @classmethod
    @_canonical_api("addEntry", "add_entry", "class", {}, "method")
    def add_entry(cls, it, data):
        """Execute the add entry operation using the supplied protocol state."""
        data.set_uint8(DataType.STRUCTURE)
        data.set_uint8(10)
        # Add index.
        data.set_uint8(DataType.UINT16)
        data.set_uint16(it.index)
        # Add enable.
        data.set_uint8(DataType.BOOLEAN)
        data.set_uint8(it.enable)
        # Add logical Name.
        data.set_uint8(DataType.OCTET_STRING)
        data.set_uint8(6)
        data.set(_GXCommon.logical_name_to_bytes(it.logical_name))
        # Add script selector.
        data.set_uint8(DataType.UINT16)
        data.set_uint16(it.script_selector)
        # Add switch time.
        _GXCommon.set_data(
            None,
            data,
            DataType.OCTET_STRING,
            GXTime(it.switch_time),
        )
        # Add validity window.
        data.set_uint8(DataType.UINT16)
        data.set_uint16(it.validity_window)
        # Add exec week days.
        _GXCommon.set_data(
            None,
            data,
            DataType.BITSTRING,
            GXBitString(it.exec_weekdays, 7),
        )
        # Add exec spec days.
        _GXCommon.set_data(
            None,
            data,
            DataType.BITSTRING,
            it.exec_spec_days,
        )
        # Add begin date.
        _GXCommon.set_data(
            None,
            data,
            DataType.OCTET_STRING,
            GXDate(it.begin_date),
        )
        # Add end date.
        _GXCommon.set_data(
            None,
            data,
            DataType.OCTET_STRING,
            GXDate(it.end_date),
        )

    addEntry = _deprecated_method(add_entry, "addEntry", "add_entry")

    #
    # Returns value of given attribute.
    #
    @_canonical_api("getValue", "get_value", "instance", {}, "method")
    def get_value(self, settings, e):
        """Read the requested COSEM attribute and report invalid access in the event."""
        if e.index == 1:
            return _GXCommon.logical_name_to_bytes(self.logical_name)
        if e.index == 2:
            data = GXByteBuffer()
            data.set_uint8(DataType.ARRAY)
            _GXCommon.set_object_count(len(self.entries), data)
            for it in self.entries:
                self.add_entry(it, data)
            return data.array()
        e.error = ErrorCode.READ_WRITE_DENIED
        return None

    getValue = _deprecated_method(get_value, "getValue", "get_value")

    #
    # Create a new entry.
    #
    @classmethod
    @_canonical_api("createEntry", "create_entry", "class", {}, "method")
    def create_entry(cls, settings, it):
        """Execute the create entry operation using the supplied protocol state."""
        item = GXDLMSScheduleEntry()
        item.index = it[0]
        item.enable = it[1]
        item.logical_name = _GXCommon.to_logical_name(it[2])
        item.script_selector = it[3]
        item.switch_time = _GXCommon.change_type(settings, it[4], DataType.TIME)
        item.validity_window = it[5]
        item.exec_weekdays = Weekdays(it[6].to_integer())
        item.exec_spec_days = str(it[7])
        item.begin_date = _GXCommon.change_type(settings, it[8], DataType.DATE)
        item.end_date = _GXCommon.change_type(settings, it[9], DataType.DATE)
        return item

    createEntry = _deprecated_method(create_entry, "createEntry", "create_entry")

    #
    # Set value of given attribute.
    #
    @_canonical_api("setValue", "set_value", "instance", {}, "method")
    def set_value(self, settings, e):
        """Assign a decoded COSEM attribute and report invalid access in the event."""
        if e.index == 1:
            self.logical_name = _GXCommon.to_logical_name(e.value)
        elif e.index == 2:
            self.entries = []
            if e.value:
                for it in e.value:
                    self.entries.append(self.create_entry(settings, it))
        else:
            e.error = ErrorCode.READ_WRITE_DENIED

    setValue = _deprecated_method(set_value, "setValue", "set_value")

    def load(self, reader):
        """Restore COSEM attributes from the supplied Gurux XML reader."""
        self.entries = []
        if reader.is_start_element("Entries", True):
            while reader.is_start_element("Item", True):
                it = GXDLMSScheduleEntry()
                it.index = reader.read_element_content_as_int("Index")
                it.enable = reader.read_element_content_as_int("Enable") != 0
                it.logical_name = reader.read_element_content_as_string("LogicalName")
                it.script_selector = reader.read_element_content_as_int(
                    "ScriptSelector"
                )
                it.switch_time = reader.read_element_content_as_time("SwitchTime")
                it.validity_window = reader.read_element_content_as_int(
                    "ValidityWindow"
                )
                it.exec_weekdays = Weekdays(
                    reader.read_element_content_as_int("ExecWeekdays")
                )
                it.exec_spec_days = reader.read_element_content_as_string(
                    "ExecSpecDays"
                )
                it.begin_date = reader.read_element_content_as_date("BeginDate")
                it.end_date = reader.read_element_content_as_date("EndDate")
                self.entries.append(it)
            reader.read_end_element("Entries")

    def save(self, writer):
        """Write the current COSEM attributes to the supplied Gurux XML writer."""
        if self.entries:
            writer.write_start_element("Entries")
            for it in self.entries:
                writer.write_start_element("Item")
                writer.write_element_string("Index", it.index)
                writer.write_element_string("Enable", it.enable)
                writer.write_element_string("LogicalName", it.logical_name)
                writer.write_element_string(
                    "ScriptSelector",
                    it.script_selector,
                )
                writer.write_element_string("SwitchTime", it.switch_time)
                writer.write_element_string(
                    "ValidityWindow",
                    it.validity_window,
                )
                writer.write_element_string("ExecWeekdays", int(it.exec_weekdays))
                writer.write_element_string("ExecSpecDays", it.exec_spec_days)
                writer.write_element_string("BeginDate", it.begin_date)
                writer.write_element_string("EndDate", it.end_date)
                writer.write_end_element()
            writer.write_end_element()

    logical_name, logicalName = _migrated_attribute("logicalName", "logical_name")
