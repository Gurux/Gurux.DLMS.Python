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
"""Public protocol APIs for GXDLMSProfileGeneric; obsolete spellings remain compatible."""

from __future__ import print_function

from datetime import timedelta, timezone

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
from ..GXByteBuffer import GXByteBuffer
from ..GXDateTime import GXDateTime
from ..enums import ObjectType, DataType
from .enums import SortMethod
from .GXDLMSCaptureObject import GXDLMSCaptureObject
from .GXDLMSDemandRegister import GXDLMSDemandRegister
from .GXDLMSRegister import GXDLMSRegister
from ..ValueEventArgs import ValueEventArgs
from ..internal._GXLocalizer import _GXLocalizer


# pylint: disable=too-many-instance-attributes
class GXDLMSProfileGeneric(GXDLMSObject, IGXDLMSBase):
    """
    Online help:
    http://www.gurux.fi/Gurux.DLMS.Objects.GXDLMSProfileGeneric
    """

    #
    # Constructor.
    #
    # @param ln
    # Logical Name of the object.
    # @param sn
    # Short Name of the object.
    def __init__(self, ln=None, sn=0):
        # pylint: disable=super-with-arguments
        """Initialize independent protocol state using the supplied configuration."""
        super(GXDLMSProfileGeneric, self).__init__(ObjectType.PROFILE_GENERIC, ln, sn)
        self.version = 1
        self.buffer = []
        self.capture_objects = []
        self.capture_period = 0
        self.sort_method = SortMethod.FIFO
        self.sort_object = None
        self.entries_in_use = 0
        self.profile_entries = 0
        self.sort_object_attribute_index = 0
        self.sort_object_data_index = 0

    #
    # Clears the buffer.
    #
    # @param client
    # DLMS client.
    # Action bytes.
    def reset(self, client):
        return client.method(self, 1, 0, DataType.INT8)

    # Copies the values of the objects to capture into the buffer by
    #      reading
    # each capture object.
    #
    # @param client
    # DLMS client.
    # Action bytes.
    def capture(self, client):
        from .. import GXDLMSClient
        from ..secure import GXDLMSSecureClient

        if isinstance(client, (GXDLMSClient, GXDLMSSecureClient)):
            return client.method(self, 2, 0, DataType.INT8)
        self.__capture(client)
        return None

    #
    # Add new capture object (column) to the profile generic.
    #
    @_canonical_api(
        "addCaptureObject",
        "add_capture_object",
        "instance",
        {"attributeIndex": "attribute_index", "dataIndex": "data_index"},
        "method",
    )
    def add_capture_object(self, item, attribute_index, data_index):
        """Add new capture object (column) to the profile generic."""
        if item is None:
            raise ValueError("Invalid Object")
        # Don't check attributeIndex. Some meters are using -1.
        if data_index < 0:
            raise ValueError("Invalid data index")
        co = GXDLMSCaptureObject(attribute_index, data_index)
        self.capture_objects.append((item, co))

    addCaptureObject = _deprecated_method(
        add_capture_object, "addCaptureObject", "add_capture_object"
    )

    @_canonical_api("getValues", "get_values", "instance", {}, "method")
    def get_values(self):
        """Return native COSEM attribute values in protocol index order."""
        return [
            self.logical_name,
            self.buffer,
            self.capture_objects,
            self.capture_period,
            self.sort_method,
            self.sort_object,
            self.entries_in_use,
            self.profile_entries,
        ]

    getValues = _deprecated_method(get_values, "getValues", "get_values")

    def invoke(self, settings, e):
        if e.index == 1:
            #  Reset.
            self.__reset()
        elif e.index == 2:
            #  Capture.
            self.__capture(e.server)
        else:
            e.error = ErrorCode.READ_WRITE_DENIED

    #
    # Returns collection of attributes to read.
    # If attribute is static and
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
        #  Buffer
        if all_ or not self.is_read(2):
            attributes.append(2)
        #  CaptureObjects
        if all_ or not self.is_read(3):
            attributes.append(3)
        #  CapturePeriod
        if all_ or not self.is_read(4):
            attributes.append(4)
        #  SortMethod
        if all_ or not self.is_read(5):
            attributes.append(5)
        #  SortObject
        if all_ or not self.is_read(6):
            attributes.append(6)
        #  EntriesInUse
        if all_ or not self.is_read(7):
            attributes.append(7)
        #  ProfileEntries
        if all_ or not self.is_read(8):
            attributes.append(8)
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
        return 8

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

    #
    # Returns captured columns.
    #
    def __getColumns(self, settings):
        """Returns captured columns."""
        cnt = len(self.capture_objects)
        data = GXByteBuffer()
        _api_value(data, "set_uint8", "setUInt8")(DataType.ARRAY)
        #  Add count
        _GXCommon.set_object_count(cnt, data)
        for k, v in self.capture_objects:
            _api_value(data, "set_uint8", "setUInt8")(DataType.STRUCTURE)
            #  Count
            _api_value(data, "set_uint8", "setUInt8")(4)
            #  ClassID
            _GXCommon.set_data(
                settings,
                data,
                DataType.UINT16,
                _api_value(k, "object_type", "objectType"),
            )
            _GXCommon.set_data(
                settings,
                data,
                DataType.OCTET_STRING,
                _GXCommon.logical_name_to_bytes(
                    _api_value(k, "logical_name", "logicalName")
                ),
            )
            _GXCommon.set_data(
                settings,
                data,
                DataType.INT8,
                _api_value(v, "attribute_index", "attributeIndex"),
            )
            _GXCommon.set_data(
                settings,
                data,
                DataType.UINT16,
                _api_value(v, "data_index", "dataIndex"),
            )
        return data

    @_canonical_api("getData", "get_data", "instance", {}, "method")
    def get_data(self, settings, e, table, columns):
        """Return the current data value."""
        if not columns:
            columns = self.capture_objects
        data = GXByteBuffer()
        if settings.index == 0:
            _api_value(data, "set_uint8", "setUInt8")(DataType.ARRAY)
            if _api_value(e, "row_end_index", "rowEndIndex") != 0:
                _GXCommon.set_object_count(
                    _api_value(e, "row_end_index", "rowEndIndex")
                    - _api_value(e, "row_begin_index", "rowBeginIndex"),
                    data,
                )
            else:
                _GXCommon.set_object_count(len(table), data)
        types = [None] * len(self.capture_objects)
        pos = 0
        for k, v in self.capture_objects:
            types[pos] = _api_value(k, "get_data_type", "getDataType")(
                _api_value(v, "attribute_index", "attributeIndex")
            )
            pos += 1
        tp = None
        for row in table:
            items = row
            _api_value(data, "set_uint8", "setUInt8")(DataType.STRUCTURE)
            if not columns:
                _GXCommon.set_object_count(0, data)
            else:
                _GXCommon.set_object_count(len(columns), data)
            pos = 0
            for value in items:
                if columns is None or self.capture_objects[pos] in columns:
                    tp = types[pos]
                    if tp == DataType.NONE:
                        tp = _GXCommon.get_dlms_data_type(value)
                        types[pos] = tp
                    _GXCommon.set_data(settings, data, tp, value)
                pos += 1
            settings.index = settings.index + 1
        if _api_value(e, "row_end_index", "rowEndIndex") != 0:
            _api_slot(e, "row_begin_index", "rowBeginIndex").value = len(table)
        else:
            settings.index = 0
        return data.array()

    getData = _deprecated_method(get_data, "getData", "get_data")

    @_canonical_api("getColumns", "get_columns", "instance", {}, "method")
    def get_columns(self, cols):
        """Return the current columns value."""
        columns = None
        if cols:
            columns = []
            for it in cols:
                ot = ObjectType(it[0])
                ln = _GXCommon.to_logical_name(it[1])
                attributeIndex = it[2]
                dataIndex = it[3]
                for k, v in self.capture_objects:
                    if (
                        _api_value(k, "object_type", "objectType") == ot
                        and _api_value(v, "attribute_index", "attributeIndex")
                        == attributeIndex
                        and _api_value(v, "data_index", "dataIndex") == dataIndex
                        and _api_value(k, "logical_name", "logicalName") == ln
                    ):
                        columns.append((k, v))
                        break
        else:
            return list(self.capture_objects)
        return columns

    getColumns = _deprecated_method(get_columns, "getColumns", "get_columns")

    @_canonical_api(
        "getSelectedColumns", "get_selected_columns", "instance", {}, "method"
    )
    def get_selected_columns(self, selector, parameters):
        """Return the current selected columns value."""
        if selector == 0:
            return list(self.capture_objects)
        if selector == 1:
            return self.get_columns(parameters[3])
        if selector == 2:
            first = int(parameters[2] or 1) if len(parameters) > 2 else 1
            last = (
                int(parameters[3] or len(self.capture_objects))
                if len(parameters) > 3
                else len(self.capture_objects)
            )
            if not 1 <= first <= last <= len(self.capture_objects):
                raise ValueError("Invalid capture column range")
            return list(self.capture_objects[first - 1 : last])
        raise ValueError("Invalid selector")

    getSelectedColumns = _deprecated_method(
        get_selected_columns, "getSelectedColumns", "get_selected_columns"
    )

    def __getProfileGenericData(self, settings, e):
        # pylint: disable=bad-option-value,chained-comparison
        """Return the protocol representation of profile generic data."""
        if e.selector == 0 or e.parameters is None:
            return self.get_data(settings, e, self.buffer, None)
        arr = e.parameters
        columns = self.get_selected_columns(e.selector, arr)
        if e.selector == 2:
            first = max(1, int(arr[0]))
            last = int(arr[1] or len(self.buffer))
            if last < first:
                table = []
            else:
                table = self.buffer[first - 1 : min(last, len(self.buffer))]
        elif e.selector == 1:
            descriptor = arr[0]
            matches = [
                i
                for i, (o, c) in enumerate(self.capture_objects)
                if int(o.object_type) == int(descriptor[0])
                and o.logical_name == _GXCommon.to_logical_name(descriptor[1])
                and c.attribute_index == descriptor[2]
                and c.data_index == descriptor[3]
            ]
            if len(matches) != 1:
                raise ValueError("Unknown restricting object")

            def instant(value):
                if isinstance(value, (bytes, bytearray)):
                    value = _GXCommon.change_type(settings, value, DataType.DATETIME)
                if isinstance(value, GXDateTime):
                    value = value.value
                if value.tzinfo is None:
                    value = value.replace(tzinfo=timezone.utc)
                return value.timestamp()

            start, end = instant(arr[1]), instant(arr[2])
            table = [
                row for row in self.buffer if start <= instant(row[matches[0]]) <= end
            ]
        else:
            raise ValueError("Invalid selector")
        return self.get_data(settings, e, table, columns)

    @_canonical_api("getNames", "get_names", "instance", {}, "method")
    def get_names(self):
        """Return display labels in COSEM attribute-index order."""
        return (
            _GXLocalizer.gettext("Logical name"),
            _GXLocalizer.gettext("Buffer"),
            _GXLocalizer.gettext("Capture objects"),
            _GXLocalizer.gettext("Capture period"),
            _GXLocalizer.gettext("Sort method"),
            _GXLocalizer.gettext("Sort object"),
            _GXLocalizer.gettext("Entries in use"),
            _GXLocalizer.gettext("Profile entries"),
        )

    getNames = _deprecated_method(get_names, "getNames", "get_names")

    @_canonical_api("getMethodNames", "get_method_names", "instance", {}, "method")
    def get_method_names(self):
        """Return display labels in COSEM method-index order."""
        return (_GXLocalizer.gettext("Reset"), _GXLocalizer.gettext("Capture"))

    getMethodNames = _deprecated_method(
        get_method_names, "getMethodNames", "get_method_names"
    )

    @_canonical_api("getDataType", "get_data_type", "instance", {}, "method")
    def get_data_type(self, index):
        """Return the DLMS wire type of the requested attribute or value."""
        if index == 1:
            ret = DataType.OCTET_STRING
        elif index == 2:
            ret = DataType.ARRAY
        elif index == 3:
            ret = DataType.ARRAY
        elif index == 4:
            ret = DataType.UINT32
        elif index == 5:
            ret = DataType.ENUM
        elif index == 6:
            ret = DataType.STRUCTURE
        elif index == 7:
            ret = DataType.UINT32
        elif index == 8:
            ret = DataType.UINT32
        else:
            raise ValueError("getDataType failed. Invalid attribute index.")
        return ret

    getDataType = _deprecated_method(get_data_type, "getDataType", "get_data_type")

    @_canonical_api("getValue", "get_value", "instance", {}, "method")
    def get_value(self, settings, e):
        # pylint: disable=bad-option-value,redefined-variable-type
        """Read the requested COSEM attribute and report invalid access in the event."""
        if e.index == 1:
            ret = _GXCommon.logical_name_to_bytes(self.logical_name)
        elif e.index == 2:
            ret = self.__getProfileGenericData(settings, e)
        elif e.index == 3:
            ret = self.__getColumns(settings)
        elif e.index == 4:
            ret = self.capture_period
        elif e.index == 5:
            ret = self.sort_method
        elif e.index == 6:
            data = GXByteBuffer()
            _api_value(data, "set_uint8", "setUInt8")(DataType.STRUCTURE)
            _api_value(data, "set_uint8", "setUInt8")(int(4))
            if self.sort_object is None:
                _GXCommon.set_data(settings, data, DataType.UINT16, 0)
                _GXCommon.set_data(settings, data, DataType.OCTET_STRING, bytearray(6))
                _GXCommon.set_data(settings, data, DataType.INT8, 0)
                _GXCommon.set_data(settings, data, DataType.UINT16, 0)
            else:
                _GXCommon.set_data(
                    settings,
                    data,
                    DataType.UINT16,
                    _api_value(self.sort_object, "object_type", "objectType"),
                )
                _GXCommon.set_data(
                    settings,
                    data,
                    DataType.OCTET_STRING,
                    _GXCommon.logical_name_to_bytes(
                        _api_value(self.sort_object, "logical_name", "logicalName")
                    ),
                )
                _GXCommon.set_data(
                    settings, data, DataType.INT8, self.sort_object_attribute_index
                )
                _GXCommon.set_data(
                    settings, data, DataType.UINT16, self.sort_object_data_index
                )
            ret = data.array()
        elif e.index == 7:
            ret = self.entries_in_use
        elif e.index == 8:
            ret = self.profile_entries
        else:
            ret = None
            e.error = ErrorCode.READ_WRITE_DENIED
        return ret

    getValue = _deprecated_method(get_value, "getValue", "get_value")

    @_canonical_api("setValue", "set_value", "instance", {}, "method")
    def set_value(self, settings, e):
        # pylint: disable=import-outside-toplevel
        """Assign a decoded COSEM attribute and report invalid access in the event."""
        from .._GXObjectFactory import _GXObjectFactory

        if e.index == 1:
            self.logical_name = _GXCommon.to_logical_name(e.value)
        elif e.index == 2:
            self.__setBuffer(settings, e)
        elif e.index == 3:
            self.capture_objects = []
            self.buffer = []
            self.entries_in_use = 0
            if e.value:
                for it in e.value:
                    tmp = it
                    if len(tmp) != 4:
                        raise Exception("Invalid structure format.")
                    type_ = tmp[0]
                    ln = _GXCommon.to_logical_name(tmp[1])
                    obj = None
                    if settings and settings.objects:
                        obj = _api_value(settings.objects, "find_by_ln", "findByLN")(
                            type_, ln
                        )
                    if obj is None:
                        obj = _GXObjectFactory.create_object(type_)
                        _api_slot(obj, "logical_name", "logicalName").value = ln
                    index = tmp[2]
                    self.add_capture_object(obj, index, tmp[3])
        elif e.index == 4:
            if settings and _api_value(settings, "is_server", "isServer"):
                self.__reset()
            if e.value is None:
                self.capture_period = 0
            else:
                self.capture_period = e.value
        elif e.index == 5:
            # pylint: disable=bad-option-value,redefined-variable-type
            if settings and _api_value(settings, "is_server", "isServer"):
                self.__reset()
            if e.value is None:
                self.sort_method = SortMethod.FIFO
            else:
                self.sort_method = SortMethod(e.value)
        elif e.index == 6:
            if settings and _api_value(settings, "is_server", "isServer"):
                self.__reset()
            if e.value is None:
                self.sort_object = None
            else:
                tmp = e.value
                if len(tmp) != 4:
                    raise ValueError("Invalid structure format.")
                type_ = ObjectType(tmp[0])
                ln = _GXCommon.to_logical_name(tmp[1])
                attributeIndex = tmp[2]
                dataIndex = tmp[3]
                self.sort_object = _api_value(
                    settings.objects, "find_by_ln", "findByLN"
                )(type_, ln)
                if self.sort_object is None:
                    self.sort_object = _GXObjectFactory.create_object(type_)
                    _api_slot(self.sort_object, "logical_name", "logicalName").value = (
                        ln
                    )
                self.sort_object_attribute_index = attributeIndex
                self.sort_object_data_index = dataIndex
        elif e.index == 7:
            if e.value is None:
                self.entries_in_use = 0
            else:
                self.entries_in_use = e.value
        elif e.index == 8:
            self.profile_entries = int(e.value or 0)
            if self.profile_entries and len(self.buffer) > self.profile_entries:
                self.buffer = self.buffer[-self.profile_entries :]
            self.entries_in_use = len(self.buffer)
        else:
            e.error = ErrorCode.READ_WRITE_DENIED

    setValue = _deprecated_method(set_value, "setValue", "set_value")

    def __setBuffer(self, settings, e):
        # pylint: disable=broad-except,too-many-nested-blocks,consider-using-enumerate
        """Update the stored buffer protocol state."""
        cols = e.parameters
        colIndex = 0
        if cols is None:
            cols = self.capture_objects
        if cols is None or not cols:
            raise ValueError("Read capture objects first.")
        if e.value:
            colIndex += 1
            lastDate = None
            types = []
            colIndex = 0
            for k, v in cols:
                types.append(
                    _api_value(k, "get_ui_data_type", "getUIDataType")(
                        _api_value(v, "attribute_index", "attributeIndex")
                    )
                )
            for it in e.value:
                row = it
                if len(row) != len(cols):
                    raise ValueError("Number of columns do not match.")
                for colIndex in range(len(row)):
                    data = row[colIndex]
                    type_ = types[colIndex]
                    if type_ != DataType.NONE and isinstance(data, bytearray):
                        data = _GXCommon.change_type(settings, data, type_)
                        if isinstance(data, GXDateTime):
                            lastDate = data.value
                        row[colIndex] = data
                    elif type_ == DataType.DATETIME and data is None:
                        if not lastDate and self.buffer:
                            lastDate = self.buffer[len(self.buffer) - 1][colIndex].value
                        if lastDate:
                            if self.sort_method in (
                                SortMethod.FIFO,
                                SortMethod.SMALLEST,
                            ):
                                lastDate += timedelta(seconds=self.capture_period)
                            else:
                                lastDate -= timedelta(seconds=self.capture_period)
                            row[colIndex] = GXDateTime(lastDate)
                    elif type_ == DataType.DATETIME and not isinstance(
                        row[colIndex], GXDateTime
                    ):
                        row[colIndex] = GXDateTime.from_unix_time(row[colIndex])
                    item = cols[colIndex]
                    if (
                        isinstance(item[0], GXDLMSRegister)
                        and _api_value(item[1], "attribute_index", "attributeIndex")
                        == 2
                    ):
                        scaler_ = item[0].scaler
                        if scaler_ != 1 and data:
                            try:
                                row[colIndex] = data * scaler_
                            except Exception:
                                print(
                                    f"Scalar failed for: {_api_value(item[0], 'logical_name', 'logicalName')}"
                                )
                    elif isinstance(item[0], GXDLMSDemandRegister) and _api_value(
                        item[1], "attribute_index", "attributeIndex"
                    ) in (2, 3):
                        scaler_ = item[0].scaler
                        if scaler_ != 1 and data:
                            try:
                                row[colIndex] = data * scaler_
                            except Exception:
                                print(
                                    f"Scalar failed for: {_api_value(item[0], 'logical_name', 'logicalName')}"
                                )
                    colIndex += 1
                self.buffer.append(row)
            if _api_value(e.settings, "is_server", "isServer"):
                self.entries_in_use = len(self.buffer)

    def __reset(self):
        """Reset using the supplied protocol values."""
        self.buffer = []
        self.entries_in_use = 0

    def __capture(self, server):
        """Read the configured capture sources and update the captured values."""
        srv = server
        values = [None] * len(self.capture_objects)
        pos = 0
        args = [ValueEventArgs(srv, self, 2)]
        # srv.onPreGet(args)
        if not args[0].handled:
            for k, v in self.capture_objects:
                values[pos] = _api_value(k, "get_values", "getValues")()[
                    _api_value(v, "attribute_index", "attributeIndex") - 1
                ]
                pos += 1
            if self.profile_entries and len(self.buffer)>=self.profile_entries:
                self.buffer.pop(0)
            self.buffer.append(values)
            self.entries_in_use = len(self.buffer)
        # srv.onPostGet(args)
        # srv.onAction(args)
        # srv.onPostAction(args)

    def load(self, reader):
        # pylint: disable=import-outside-toplevel
        """Restore COSEM attributes from the supplied Gurux XML reader."""
        from .._GXObjectFactory import _GXObjectFactory

        self.buffer = []
        if _api_value(reader, "is_start_element", "isStartElement")("Buffer", True):
            while _api_value(reader, "is_start_element", "isStartElement")("Row", True):
                row = []
                while _api_value(reader, "is_start_element", "isStartElement")(
                    "Cell", False
                ):
                    row.append(
                        _api_value(
                            reader,
                            "read_element_content_as_object",
                            "readElementContentAsObject",
                        )("Cell", None)
                    )
                self.buffer.append(row)
            _api_value(reader, "read_end_element", "readEndElement")("Buffer")
        self.capture_objects = []
        if _api_value(reader, "is_start_element", "isStartElement")(
            "CaptureObjects", True
        ):
            while _api_value(reader, "is_start_element", "isStartElement")(
                "Item", True
            ):
                ot = _api_value(
                    reader, "read_element_content_as_int", "readElementContentAsInt"
                )("ObjectType")
                ln = _api_value(
                    reader,
                    "read_element_content_as_string",
                    "readElementContentAsString",
                )("LN")
                ai = _api_value(
                    reader, "read_element_content_as_int", "readElementContentAsInt"
                )("Attribute")
                di = _api_value(
                    reader, "read_element_content_as_int", "readElementContentAsInt"
                )("Data")
                co = GXDLMSCaptureObject(ai, di)
                obj = _api_value(reader.objects, "find_by_ln", "findByLN")(ot, ln)
                if obj is None:
                    obj = _GXObjectFactory.create_object(ot)
                    _api_slot(obj, "logical_name", "logicalName").value = ln
                self.capture_objects.append((obj, co))
            _api_value(reader, "read_end_element", "readEndElement")("CaptureObjects")
        self.capture_period = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("CapturePeriod")
        self.sort_method = SortMethod(
            _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )("SortMethod")
        )
        if _api_value(reader, "is_start_element", "isStartElement")("SortObject", True):
            self.capture_period = _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )("CapturePeriod")
            ot = _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )("ObjectType")
            ln = _api_value(
                reader, "read_element_content_as_string", "readElementContentAsString"
            )("LN")
            self.sort_object = _api_value(reader.objects, "find_by_ln", "findByLN")(
                ot, ln
            )
            _api_value(reader, "read_end_element", "readEndElement")("SortObject")
        self.entries_in_use = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("EntriesInUse")
        self.profile_entries = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("ProfileEntries")

    def save(self, writer):
        """Write the current COSEM attributes to the supplied Gurux XML writer."""
        _api_value(writer, "write_start_element", "writeStartElement")("Buffer")
        if self.buffer:
            for row in self.buffer:
                _api_value(writer, "write_start_element", "writeStartElement")("Row")
                for it in row:
                    _api_value(writer, "write_element_object", "writeElementObject")(
                        "Cell", it
                    )
                _api_value(writer, "write_end_element", "writeEndElement")()
        _api_value(writer, "write_end_element", "writeEndElement")()
        _api_value(writer, "write_start_element", "writeStartElement")("CaptureObjects")
        if self.capture_objects:
            for k, v in self.capture_objects:
                _api_value(writer, "write_start_element", "writeStartElement")("Item")
                _api_value(writer, "write_element_string", "writeElementString")(
                    "ObjectType", int(_api_value(k, "object_type", "objectType"))
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "LN", _api_value(k, "logical_name", "logicalName")
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "Attribute", _api_value(v, "attribute_index", "attributeIndex")
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "Data", _api_value(v, "data_index", "dataIndex")
                )
                _api_value(writer, "write_end_element", "writeEndElement")()
        _api_value(writer, "write_end_element", "writeEndElement")()
        _api_value(writer, "write_element_string", "writeElementString")(
            "CapturePeriod", self.capture_period
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "SortMethod", int(self.sort_method)
        )
        if self.sort_object:
            _api_value(writer, "write_start_element", "writeStartElement")("SortObject")
            _api_value(writer, "write_element_string", "writeElementString")(
                "ObjectType",
                int(_api_value(self.sort_object, "object_type", "objectType")),
            )
            _api_value(writer, "write_element_string", "writeElementString")(
                "LN", _api_value(self.sort_object, "logical_name", "logicalName")
            )
            _api_value(writer, "write_end_element", "writeEndElement")()
        _api_value(writer, "write_element_string", "writeElementString")(
            "EntriesInUse", self.entries_in_use
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "ProfileEntries", self.profile_entries
        )

    capture_objects, captureObjects = _migrated_attribute(
        "captureObjects", "capture_objects"
    )
    capture_period, capturePeriod = _migrated_attribute(
        "capturePeriod", "capture_period"
    )
    entries_in_use, entriesInUse = _migrated_attribute("entriesInUse", "entries_in_use")
    logical_name, logicalName = _migrated_attribute("logicalName", "logical_name")
    profile_entries, profileEntries = _migrated_attribute(
        "profileEntries", "profile_entries"
    )
    sort_method, sortMethod = _migrated_attribute("sortMethod", "sort_method")
    sort_object, sortObject = _migrated_attribute("sortObject", "sort_object")
    sort_object_attribute_index, sortObjectAttributeIndex = _migrated_attribute(
        "sortObjectAttributeIndex", "sort_object_attribute_index"
    )
    sort_object_data_index, sortObjectDataIndex = _migrated_attribute(
        "sortObjectDataIndex", "sort_object_data_index"
    )
