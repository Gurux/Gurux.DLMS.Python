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
"""Public protocol APIs for GXDLMSActionSchedule; obsolete spellings remain compatible."""

from .._api_migration import (
    _api_value,
    _canonical_api,
    _deprecated_method,
    _migrated_attribute,
)

from .GXDLMSObject import GXDLMSObject
from .IGXDLMSBase import IGXDLMSBase
from ..enums import ErrorCode, DateTimeSkips
from ..internal._GXCommon import _GXCommon
from ..GXByteBuffer import GXByteBuffer
from ..GXDateTime import GXDateTime
from ..GXTime import GXTime
from ..GXDate import GXDate
from ..enums import ObjectType, DataType
from .enums import SingleActionScheduleType
from .GXDLMSScriptTable import GXDLMSScriptTable
from ..internal._GXLocalizer import _GXLocalizer


# pylint: disable=too-many-instance-attributes
class GXDLMSActionSchedule(GXDLMSObject, IGXDLMSBase):
    """
    Online help:
    http://www.gurux.fi/Gurux.DLMS.Objects.GXDLMSActionSchedule
    """

    def __init__(self, ln="0.0.15.0.0.255", sn=0):
        """
        Constructor.

        ln : Logical Name of the object.
        sn : Short Name of the object.
        """
        GXDLMSObject.__init__(self, ObjectType.ACTION_SCHEDULE, ln, sn)
        self.type_ = SingleActionScheduleType.SINGLE_ACTION_SCHEDULE_TYPE1
        # Script to execute.
        self.target = None
        self.executed_script_selector = 0
        self.execution_time = []

    @_canonical_api("getValues", "get_values", "instance", {}, "method")
    def get_values(self):
        """Return native COSEM attribute values in protocol index order."""
        if self.target:
            ln = self.target.logical_name if self.target else "0.0.0.0.0.0"
        else:
            ln = ""
        return [
            self.logical_name,
            [ln, self.executed_script_selector],
            self.type_,
            self.execution_time,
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
        #  ExecutedScriptLogicalName is static and read only once.
        if all_ or not self.is_read(2):
            attributes.append(2)
        #  Type is static and read only once.
        if all_ or not self.is_read(3):
            attributes.append(3)
        #  ExecutionTime is static and read only once.
        if all_ or not self.is_read(4):
            attributes.append(4)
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
        return 4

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

    #
    # Returns attribute names.
    #
    @_canonical_api("getNames", "get_names", "instance", {}, "method")
    def get_names(self):
        """Return display labels in COSEM attribute-index order."""
        return (
            _GXLocalizer.gettext("Logical name"),
            _GXLocalizer.gettext("Executed script logical name"),
            _GXLocalizer.gettext("Type"),
            _GXLocalizer.gettext("Execution time"),
        )

    getNames = _deprecated_method(get_names, "getNames", "get_names")

    #
    # Returns method names.
    #
    @_canonical_api("getMethodNames", "get_method_names", "instance", {}, "method")
    def get_method_names(self):
        """Return display labels in COSEM method-index order."""
        return None

    getMethodNames = _deprecated_method(
        get_method_names, "getMethodNames", "get_method_names"
    )

    @_canonical_api("getDataType", "get_data_type", "instance", {}, "method")
    def get_data_type(self, index):
        """Return the DLMS wire type of the requested attribute or value."""
        if index == 1:
            ret = DataType.OCTET_STRING
        elif index == 2:
            ret = DataType.STRUCTURE
        elif index == 3:
            return DataType.ENUM
        elif index == 4:
            return DataType.ARRAY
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
            bb = GXByteBuffer()
            _api_value(bb, "set_uint8", "setUInt8")(DataType.STRUCTURE)
            _api_value(bb, "set_uint8", "setUInt8")(2)
            _GXCommon.set_data(
                settings,
                bb,
                DataType.OCTET_STRING,
                _GXCommon.logical_name_to_bytes(
                    self.target.logical_name if self.target else "0.0.0.0.0.0"
                ),
            )
            _GXCommon.set_data(
                settings, bb, DataType.UINT16, int(self.executed_script_selector)
            )
            return bb.array()
        if e.index == 3:
            return self.type_
        if e.index == 4:
            bb = GXByteBuffer()
            _api_value(bb, "set_uint8", "setUInt8")(DataType.ARRAY)
            if not self.execution_time:
                _GXCommon.set_object_count(0, bb)
            else:
                _GXCommon.set_object_count(len(self.execution_time), bb)
                for it in self.execution_time:
                    _api_value(bb, "set_uint8", "setUInt8")(DataType.STRUCTURE)
                    #  Count
                    _api_value(bb, "set_uint8", "setUInt8")(2)
                    #  Time
                    _GXCommon.set_data(settings, bb, DataType.OCTET_STRING, GXTime(it))
                    #  Date
                    _GXCommon.set_data(settings, bb, DataType.OCTET_STRING, GXDate(it))
            return bb.array()
        e.error = ErrorCode.READ_WRITE_DENIED
        return None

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
            if e.value:
                ln = _GXCommon.to_logical_name(e.value[0])
                self.target = _api_value(settings.objects, "find_by_ln", "findByLN")(
                    ObjectType.SCRIPT_TABLE, ln
                )
                if not self.target:
                    self.target = GXDLMSScriptTable(ln)
                self.executed_script_selector = e.value[1]
            else:
                self.target = None
                self.executed_script_selector = 0
        elif e.index == 3:
            self.type_ = e.value
        elif e.index == 4:
            self.execution_time = []
            if e.value:
                for it in e.value:
                    time = GXDateTime(
                        _GXCommon.change_type(settings, it[0], DataType.TIME)
                    )
                    date = GXDateTime(
                        _GXCommon.change_type(settings, it[1], DataType.DATE)
                    )
                    tmp = GXDateTime(date)
                    tmp.value = tmp.value.replace(
                        hour=time.value.hour,
                        minute=time.value.minute,
                        second=time.value.second,
                    )
                    tmp.skip = date.skip & (
                        DateTimeSkips.YEAR
                        | DateTimeSkips.MONTH
                        | DateTimeSkips.DAY
                        | DateTimeSkips.DAY_OF_WEEK
                    )
                    tmp.skip |= time.skip & (
                        DateTimeSkips.HOUR
                        | DateTimeSkips.MINUTE
                        | DateTimeSkips.SECOND
                        | DateTimeSkips.MILLISECOND
                    )
                    self.execution_time.append(tmp)
        else:
            e.error = ErrorCode.READ_WRITE_DENIED

    setValue = _deprecated_method(set_value, "setValue", "set_value")

    def load(self, reader):
        """Restore COSEM attributes from the supplied Gurux XML reader."""
        ot = ObjectType(
            _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )("ObjectType")
        )
        ln = _api_value(
            reader, "read_element_content_as_string", "readElementContentAsString"
        )("TargetLN" if reader.name() == "TargetLN" else "LN")
        if ot != ObjectType.NONE and ln:
            self.target = _api_value(reader.objects, "find_by_ln", "findByLN")(ot, ln)
            #  if object is not load yet.
            if not self.target:
                self.target = GXDLMSScriptTable(ln)
        self.executed_script_selector = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("ExecutedScriptSelector")
        self.type_ = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("Type")
        self.execution_time = []
        if _api_value(reader, "is_start_element", "isStartElement")(
            "ExecutionTime", True
        ):
            while _api_value(reader, "is_start_element", "isStartElement")(
                "Time", False
            ):
                last = reader.is_eof()
                it = _api_value(
                    reader,
                    "read_element_content_as_date_time",
                    "readElementContentAsDateTime",
                )("Time")
                self.execution_time.append(it)
                if last:
                    break
            _api_value(reader, "read_end_element", "readEndElement")("ExecutionTime")

    def save(self, writer):
        """Write the current COSEM attributes to the supplied Gurux XML writer."""
        if self.target:
            _api_value(writer, "write_element_string", "writeElementString")(
                "ObjectType", int(_api_value(self.target, "object_type", "objectType"))
            )
            _api_value(writer, "write_element_string", "writeElementString")(
                "TargetLN", self.target.logical_name if self.target else "0.0.0.0.0.0"
            )
        _api_value(writer, "write_element_string", "writeElementString")(
            "ExecutedScriptSelector", self.executed_script_selector
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "Type", int(self.type_)
        )
        if self.execution_time:
            _api_value(writer, "write_start_element", "writeStartElement")(
                "ExecutionTime"
            )
            for it in self.execution_time:
                _api_value(writer, "write_element_string", "writeElementString")(
                    "Time", it
                )
            _api_value(writer, "write_end_element", "writeEndElement")()

    @_canonical_api("postLoad", "post_load", "instance", {}, "method")
    def post_load(self, reader):
        #  Upload target after load.
        """Resolve object references after loading a COSEM collection from XML."""
        if self.target:
            t = _api_value(reader.objects, "find_by_ln", "findByLN")(
                ObjectType.SCRIPT_TABLE,
                self.target.logical_name if self.target else "0.0.0.0.0.0",
            )
            if t and self.target != t:
                self.target = t

    postLoad = _deprecated_method(post_load, "postLoad", "post_load")

    executed_script_selector, executedScriptSelector = _migrated_attribute(
        "executedScriptSelector", "executed_script_selector"
    )
    execution_time, executionTime = _migrated_attribute(
        "executionTime", "execution_time"
    )
    logical_name, logicalName = _migrated_attribute("logicalName", "logical_name")
