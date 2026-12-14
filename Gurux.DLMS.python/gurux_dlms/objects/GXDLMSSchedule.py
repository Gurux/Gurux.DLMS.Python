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
        _api_value(data, "set_uint8", "setUInt8")(DataType.STRUCTURE)
        # Add structure size.
        _api_value(data, "set_uint8", "setUInt8")(2)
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
        _api_value(data, "set_uint8", "setUInt8")(DataType.STRUCTURE)
        # Add structure size.
        _api_value(data, "set_uint8", "setUInt8")(4)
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
        _api_value(data, "set_uint8", "setUInt8")(DataType.STRUCTURE)
        # Add structure size.
        _api_value(data, "set_uint8", "setUInt8")(4)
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
        _api_value(data, "set_uint8", "setUInt8")(DataType.STRUCTURE)
        _api_value(data, "set_uint8", "setUInt8")(10)
        # Add index.
        _api_value(data, "set_uint8", "setUInt8")(DataType.UINT16)
        _api_value(data, "set_uint16", "setUInt16")(it.index)
        # Add enable.
        _api_value(data, "set_uint8", "setUInt8")(DataType.BOOLEAN)
        _api_value(data, "set_uint8", "setUInt8")(it.enable)
        # Add logical Name.
        _api_value(data, "set_uint8", "setUInt8")(DataType.OCTET_STRING)
        _api_value(data, "set_uint8", "setUInt8")(6)
        data.set(
            _GXCommon.logical_name_to_bytes(
                _api_value(it, "logical_name", "logicalName")
            )
        )
        # Add script selector.
        _api_value(data, "set_uint8", "setUInt8")(DataType.UINT16)
        _api_value(data, "set_uint16", "setUInt16")(
            _api_value(it, "script_selector", "scriptSelector")
        )
        # Add switch time.
        _GXCommon.set_data(
            None,
            data,
            DataType.OCTET_STRING,
            GXTime(_api_value(it, "switch_time", "switchTime")),
        )
        # Add validity window.
        _api_value(data, "set_uint8", "setUInt8")(DataType.UINT16)
        _api_value(data, "set_uint16", "setUInt16")(
            _api_value(it, "validity_window", "validityWindow")
        )
        # Add exec week days.
        _GXCommon.set_data(
            None,
            data,
            DataType.BITSTRING,
            GXBitString(_api_value(it, "exec_weekdays", "execWeekdays"), 7),
        )
        # Add exec spec days.
        _GXCommon.set_data(
            None,
            data,
            DataType.BITSTRING,
            _api_value(it, "exec_spec_days", "execSpecDays"),
        )
        # Add begin date.
        _GXCommon.set_data(
            None,
            data,
            DataType.OCTET_STRING,
            GXDate(_api_value(it, "begin_date", "beginDate")),
        )
        # Add end date.
        _GXCommon.set_data(
            None,
            data,
            DataType.OCTET_STRING,
            GXDate(_api_value(it, "end_date", "endDate")),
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
            _api_value(data, "set_uint8", "setUInt8")(DataType.ARRAY)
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
        _api_slot(item, "logical_name", "logicalName").value = (
            _GXCommon.to_logical_name(it[2])
        )
        _api_slot(item, "script_selector", "scriptSelector").value = it[3]
        _api_slot(item, "switch_time", "switchTime").value = _GXCommon.change_type(
            settings, it[4], DataType.TIME
        )
        _api_slot(item, "validity_window", "validityWindow").value = it[5]
        _api_slot(item, "exec_weekdays", "execWeekdays").value = Weekdays(
            _api_value(it[6], "to_integer", "toInteger")()
        )
        _api_slot(item, "exec_spec_days", "execSpecDays").value = str(it[7])
        _api_slot(item, "begin_date", "beginDate").value = _GXCommon.change_type(
            settings, it[8], DataType.DATE
        )
        _api_slot(item, "end_date", "endDate").value = _GXCommon.change_type(
            settings, it[9], DataType.DATE
        )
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
        if _api_value(reader, "is_start_element", "isStartElement")("Entries", True):
            while _api_value(reader, "is_start_element", "isStartElement")(
                "Item", True
            ):
                it = GXDLMSScheduleEntry()
                it.index = _api_value(
                    reader, "read_element_content_as_int", "readElementContentAsInt"
                )("Index")
                it.enable = (
                    _api_value(
                        reader, "read_element_content_as_int", "readElementContentAsInt"
                    )("Enable")
                    != 0
                )
                _api_slot(it, "logical_name", "logicalName").value = _api_value(
                    reader,
                    "read_element_content_as_string",
                    "readElementContentAsString",
                )("LogicalName")
                _api_slot(it, "script_selector", "scriptSelector").value = _api_value(
                    reader, "read_element_content_as_int", "readElementContentAsInt"
                )("ScriptSelector")
                _api_slot(it, "switch_time", "switchTime").value = _api_value(
                    reader, "read_element_content_as_time", "readElementContentAsTime"
                )("SwitchTime")
                _api_slot(it, "validity_window", "validityWindow").value = _api_value(
                    reader, "read_element_content_as_int", "readElementContentAsInt"
                )("ValidityWindow")
                _api_slot(it, "exec_weekdays", "execWeekdays").value = Weekdays(
                    _api_value(
                        reader, "read_element_content_as_int", "readElementContentAsInt"
                    )("ExecWeekdays")
                )
                _api_slot(it, "exec_spec_days", "execSpecDays").value = _api_value(
                    reader,
                    "read_element_content_as_string",
                    "readElementContentAsString",
                )("ExecSpecDays")
                _api_slot(it, "begin_date", "beginDate").value = _api_value(
                    reader, "read_element_content_as_date", "readElementContentAsDate"
                )("BeginDate")
                _api_slot(it, "end_date", "endDate").value = _api_value(
                    reader, "read_element_content_as_date", "readElementContentAsDate"
                )("EndDate")
                self.entries.append(it)
            _api_value(reader, "read_end_element", "readEndElement")("Entries")

    def save(self, writer):
        """Write the current COSEM attributes to the supplied Gurux XML writer."""
        if self.entries:
            _api_value(writer, "write_start_element", "writeStartElement")("Entries")
            for it in self.entries:
                _api_value(writer, "write_start_element", "writeStartElement")("Item")
                _api_value(writer, "write_element_string", "writeElementString")(
                    "Index", it.index
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "Enable", it.enable
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "LogicalName", _api_value(it, "logical_name", "logicalName")
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "ScriptSelector",
                    _api_value(it, "script_selector", "scriptSelector"),
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "SwitchTime", _api_value(it, "switch_time", "switchTime")
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "ValidityWindow",
                    _api_value(it, "validity_window", "validityWindow"),
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "ExecWeekdays", int(_api_value(it, "exec_weekdays", "execWeekdays"))
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "ExecSpecDays", _api_value(it, "exec_spec_days", "execSpecDays")
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "BeginDate", _api_value(it, "begin_date", "beginDate")
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "EndDate", _api_value(it, "end_date", "endDate")
                )
                _api_value(writer, "write_end_element", "writeEndElement")()
            _api_value(writer, "write_end_element", "writeEndElement")()

    logical_name, logicalName = _migrated_attribute("logicalName", "logical_name")
