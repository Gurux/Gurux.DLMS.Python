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
"""Public protocol APIs for GXDLMSArrayManager; obsolete spellings remain compatible."""

from .._api_migration import (
    _api_slot,
    _api_value,
    _canonical_api,
    _deprecated_method,
    _migrated_attribute,
)


from gurux_dlms.objects.GXDLMSArrayManagerItem import GXDLMSArrayManagerItem
from .GXDLMSObject import GXDLMSObject
from .IGXDLMSBase import IGXDLMSBase
from ..enums import ErrorCode
from ..internal._GXCommon import _GXCommon
from ..GXByteBuffer import GXByteBuffer
from ..enums import ObjectType, DataType
from ..internal._GXLocalizer import _GXLocalizer
from ..internal._GXDataInfo import _GXDataInfo
from ..ValueEventArgs import ValueEventArgs
from .GXDLMSProfileGeneric import GXDLMSProfileGeneric
from .GXDLMSTargetObject import GXDLMSTargetObject


# pylint: disable=too-many-public-methods
class GXDLMSArrayManager(GXDLMSObject, IGXDLMSBase):
    """
    DLMS/COSEM Array Manager.

    Online help:
    https://www.gurux.fi/Gurux.DLMS.Objects.GXDLMSArrayManager
    """

    def __init__(self, ln="0.0.18.0.0.255", sn=0):
        super().__init__(ObjectType.ARRAY_MANAGER, ln, sn)
        self.elements = []

    @_canonical_api("getValues", "get_values", "instance", {}, "method")
    def get_values(self):
        """Return native COSEM attribute values in protocol index order."""
        return [self.logical_name, self.elements]

    getValues = _deprecated_method(get_values, "getValues", "get_values")

    @_canonical_api("numberOfEntries", "number_of_entries", "instance", {}, "method")
    def number_of_entries(self, client, id_):
        """Returns the number of entries in the selected array."""
        return client.method(self, 1, id_)

    numberOfEntries = _deprecated_method(
        number_of_entries, "numberOfEntries", "number_of_entries"
    )

    @_canonical_api(
        "parseNumberOfEntries", "parse_number_of_entries", "instance", {}, "method"
    )
    def parse_number_of_entries(self, reply):
        """Parse number of entries from meter reply."""
        if isinstance(reply, (bytes, bytearray)):
            reply = GXByteBuffer(reply)

        info = _GXDataInfo()
        return int(_GXCommon.get_data(None, reply, info))

    parseNumberOfEntries = _deprecated_method(
        parse_number_of_entries, "parseNumberOfEntries", "parse_number_of_entries"
    )

    @_canonical_api("retrieveEntries", "retrieve_entries", "instance", {}, "method")
    def retrieve_entries(self, client, id_, from_, to):
        """Returns entries from the selected range."""
        data = GXByteBuffer()
        _api_value(data, "set_uint8", "setUInt8")(DataType.STRUCTURE)
        _api_value(data, "set_uint8", "setUInt8")(2)
        _GXCommon.set_data(None, data, DataType.UINT8, id_)
        _api_value(data, "set_uint8", "setUInt8")(DataType.STRUCTURE)
        _api_value(data, "set_uint8", "setUInt8")(2)
        _GXCommon.set_data(None, data, DataType.UINT16, from_)
        _GXCommon.set_data(None, data, DataType.UINT16, to)
        return client.method(self, 2, data.array(), DataType.STRUCTURE)

    retrieveEntries = _deprecated_method(
        retrieve_entries, "retrieveEntries", "retrieve_entries"
    )

    @_canonical_api("parseEntries", "parse_entries", "instance", {}, "method")
    def parse_entries(self, reply):
        """Parse returned entries from meter reply."""
        info = _GXDataInfo()
        return _GXCommon.get_data(None, reply, info)

    parseEntries = _deprecated_method(parse_entries, "parseEntries", "parse_entries")

    @_canonical_api("insertEntry", "insert_entry", "instance", {}, "method")
    def insert_entry(self, client, id_, index, entry):
        """Insert a new entry."""
        data = self.__build_index_entry_structure(id_, index, entry)
        return client.method(self, 3, data.array(), DataType.STRUCTURE)

    insertEntry = _deprecated_method(insert_entry, "insertEntry", "insert_entry")

    @_canonical_api("updateEntry", "update_entry", "instance", {}, "method")
    def update_entry(self, client, id_, index, entry):
        """Update an existing entry."""
        data = self.__build_index_entry_structure(id_, index, entry)
        return client.method(self, 4, data.array(), DataType.STRUCTURE)

    updateEntry = _deprecated_method(update_entry, "updateEntry", "update_entry")

    @_canonical_api("removeEntries", "remove_entries", "instance", {}, "method")
    def remove_entries(self, client, id_, from_, to):
        """Remove entries from the selected range."""
        data = GXByteBuffer()
        _api_value(data, "set_uint8", "setUInt8")(DataType.STRUCTURE)
        _api_value(data, "set_uint8", "setUInt8")(2)
        _GXCommon.set_data(None, data, DataType.UINT8, id_)
        _api_value(data, "set_uint8", "setUInt8")(DataType.STRUCTURE)
        _api_value(data, "set_uint8", "setUInt8")(2)
        _GXCommon.set_data(None, data, DataType.UINT16, from_)
        _GXCommon.set_data(None, data, DataType.UINT16, to)
        return client.method(self, 5, data.array(), DataType.STRUCTURE)

    removeEntries = _deprecated_method(
        remove_entries, "removeEntries", "remove_entries"
    )

    def __build_index_entry_structure(self, id_, index, entry):
        """Build index entry structure using the supplied protocol values."""
        data = GXByteBuffer()
        _api_value(data, "set_uint8", "setUInt8")(DataType.STRUCTURE)
        _api_value(data, "set_uint8", "setUInt8")(2)
        _GXCommon.set_data(None, data, DataType.UINT8, id_)
        _api_value(data, "set_uint8", "setUInt8")(DataType.STRUCTURE)
        _api_value(data, "set_uint8", "setUInt8")(2)
        _GXCommon.set_data(None, data, DataType.UINT16, index)
        _GXCommon.set_data(None, data, _GXCommon.get_dlms_data_type(type(entry)), entry)
        return data

    # pylint: disable=too-many-function-args
    def invoke(self, settings, e):
        e.byte_array = True
        reply = GXByteBuffer()

        if e.index == 1:
            self.__number_of_entries(settings, e, int(e.parameters), reply)
        elif e.index == 2:
            self.__retrieve_entries(settings, e, e.parameters, reply)
        elif e.index == 3:
            self.__insert_entry(settings, e, e.parameters)
        elif e.index == 4:
            self.__update_entry(settings, e, e.parameters)
        elif e.index == 5:
            self.__remove_entries(settings, e, e.parameters, reply)
        else:
            e.error = ErrorCode.READ_WRITE_DENIED
        return reply.array() if reply.size != 0 else None

    # pylint: disable=too-many-arguments, too-many-positional-arguments
    def _get_data(self, settings, target, attribute_index, selector=0, parameters=None):
        """Return the protocol representation of data."""
        if target.get_data_type(attribute_index) == DataType.ARRAY:
            arg = ValueEventArgs(target, attribute_index, selector, parameters)
            value = _api_value(target, "get_value", "getValue")(settings, arg)

            if isinstance(value, (bytes, bytearray)):
                bb = GXByteBuffer(value)
                if _api_value(bb, "get_uint8", "getUInt8")() == DataType.ARRAY:
                    return bb

        raise ValueError("Target attribute is not an array.")

    def __number_of_entries(self, settings, e, id_, reply):
        """Number of entries using the supplied protocol values."""
        found = False
        for item in self.elements:
            if item.id == id_:
                target = item.element.target

                if isinstance(target, GXDLMSProfileGeneric):
                    if item.element.attribute_index == 2:
                        _GXCommon.set_data(
                            settings, reply, DataType.UINT32, target.entries_in_use
                        )
                        found = True
                if not found:
                    value = self._get_data(
                        settings, target, item.element.attribute_index
                    )
                    count = _GXCommon.get_object_count(value)
                    if count <= 0xFF:
                        dt = DataType.UINT8
                    elif count <= 0xFFFF:
                        dt = DataType.UINT16
                    else:
                        dt = DataType.UINT32
                    _GXCommon.set_data(settings, reply, dt, count)
                    found = True
                break

        if not found:
            e.error = ErrorCode.READ_WRITE_DENIED

    # pylint: disable=chained-comparison
    def __retrieve_entries(self, settings, e, args, reply):
        """Retrieve entries using the supplied protocol values."""
        found = False
        id_ = int(args[0])
        from_ = int(args[1][0])
        to = int(args[1][1])

        for item in self.elements:
            if item.id == id_ and from_ <= to and from_ > 0:
                parameters = None

                if isinstance(item.element.target, GXDLMSProfileGeneric):
                    parameters = [None, None, from_, to]

                arg = ValueEventArgs(
                    item.element.target, item.element.attribute_index, 2, parameters
                )

                bb = GXByteBuffer(
                    _api_value(item.element.target, "get_value", "getValue")(
                        settings, arg
                    )
                )
                info = _GXDataInfo()
                arr = _GXCommon.get_data(settings, bb, info)

                from_ -= 1

                if to < len(arr):
                    del arr[to:]

                if from_ != 0:
                    del arr[:from_]

                _GXCommon.set_data(settings, reply, DataType.ARRAY, arr)
                found = True
                break

        if not found:
            e.error = ErrorCode.READ_WRITE_DENIED

    def __insert_entry(self, settings, e, args):
        """Insert entry using the supplied protocol values."""
        found = False
        id_ = int(args[0])

        for item in self.elements:
            if item.id == id_:
                index = int(args[1][0])
                value = args[1][1]

                arg = ValueEventArgs(
                    item.element.target, item.element.attribute_index, 0, None
                )

                bb = GXByteBuffer(
                    _api_value(item.element.target, "get_value", "getValue")(
                        settings, arg
                    )
                )
                info = _GXDataInfo()
                arr = _GXCommon.get_data(settings, bb, info)

                if index == 0:
                    arr.insert(0, value)
                elif index > len(arr):
                    arr.append(value)
                else:
                    arr.insert(index, value)

                arg.value = arr
                _api_value(item.element.target, "set_value", "setValue")(settings, arg)
                found = True
                break

        if not found:
            e.error = ErrorCode.READ_WRITE_DENIED

    def __update_entry(self, settings, e, args):
        """Update entry using the supplied protocol values."""
        found = False
        id_ = int(args[0])

        for item in self.elements:
            if item.id == id_:
                index = int(args[1][0])
                value = args[1][1]

                if index > 0:
                    index -= 1

                    arg = ValueEventArgs(
                        item.element.target, item.element.attribute_index, 0, None
                    )

                    bb = GXByteBuffer(
                        _api_value(item.element.target, "get_value", "getValue")(
                            settings, arg
                        )
                    )
                    info = _GXDataInfo()
                    arr = _GXCommon.get_data(settings, bb, info)

                    if index < len(arr):
                        arr[index] = value
                        arg.value = arr
                        _api_value(item.element.target, "set_value", "setValue")(
                            settings, arg
                        )
                        found = True

                break

        if not found:
            e.error = ErrorCode.READ_WRITE_DENIED

    def __remove_entries(self, settings, e, args):
        """Remove entries using the supplied protocol values."""
        found = False
        id_ = int(args[0])
        from_ = int(args[1][0])
        to = int(args[1][1])

        if from_ != 0 and from_ <= to:
            for item in self.elements:
                if item.id == id_:
                    arg = ValueEventArgs(
                        item.element.target, item.element.attribute_index, 0, None
                    )

                    bb = GXByteBuffer(
                        _api_value(item.element.target, "get_value", "getValue")(
                            settings, arg
                        )
                    )
                    info = _GXDataInfo()
                    arr = _GXCommon.get_data(settings, bb, info)

                    from_ -= 1
                    del arr[from_:to]

                    arg.value = arr
                    _api_value(item.element.target, "set_value", "setValue")(
                        settings, arg
                    )
                    found = True
                    break

        if not found:
            e.error = ErrorCode.READ_WRITE_DENIED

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

        if all_ or not self.logical_name:
            attributes.append(1)

        if all_ or self.can_read(2):
            attributes.append(2)

        return attributes

    getAttributeIndexToRead = _deprecated_method(
        get_attribute_index_to_read,
        "getAttributeIndexToRead",
        "get_attribute_index_to_read",
    )

    @_canonical_api("getNames", "get_names", "instance", {}, "method")
    def get_names(self):
        """Return display labels in COSEM attribute-index order."""
        return (_GXLocalizer.gettext("Logical name"), _GXLocalizer.gettext("Objects"))

    getNames = _deprecated_method(get_names, "getNames", "get_names")

    @_canonical_api("getMethodNames", "get_method_names", "instance", {}, "method")
    def get_method_names(self):
        """Return display labels in COSEM method-index order."""
        return (
            _GXLocalizer.gettext("Amount"),
            _GXLocalizer.gettext("Retrieve"),
            _GXLocalizer.gettext("Insert"),
            _GXLocalizer.gettext("Update"),
            _GXLocalizer.gettext("Remove"),
        )

    getMethodNames = _deprecated_method(
        get_method_names, "getMethodNames", "get_method_names"
    )

    @_canonical_api(
        "getMaxSupportedVersion", "get_max_supported_version", "instance", {}, "method"
    )
    def get_max_supported_version(self):
        """Return the current max supported version value."""
        return 0

    getMaxSupportedVersion = _deprecated_method(
        get_max_supported_version, "getMaxSupportedVersion", "get_max_supported_version"
    )

    @_canonical_api(
        "getAttributeCount", "get_attribute_count", "instance", {}, "method"
    )
    def get_attribute_count(self):
        """Return the number of attributes supported by this object version."""
        return 2

    getAttributeCount = _deprecated_method(
        get_attribute_count, "getAttributeCount", "get_attribute_count"
    )

    @_canonical_api("getMethodCount", "get_method_count", "instance", {}, "method")
    def get_method_count(self):
        """Return the number of methods supported by this object version."""
        return 5

    getMethodCount = _deprecated_method(
        get_method_count, "getMethodCount", "get_method_count"
    )

    @_canonical_api("getDataType", "get_data_type", "instance", {}, "method")
    def get_data_type(self, index):
        """Return the DLMS wire type of the requested attribute or value."""
        if index == 1:
            return DataType.OCTET_STRING
        if index == 2:
            return DataType.ARRAY

        raise ValueError("get_data_type failed. Invalid attribute index.")

    getDataType = _deprecated_method(get_data_type, "getDataType", "get_data_type")

    #
    # Attribute get/set.
    #
    @_canonical_api("getValue", "get_value", "instance", {}, "method")
    def get_value(self, settings, e):
        """Read the requested COSEM attribute and report invalid access in the event."""
        if e.index == 1:
            return _GXCommon.logical_name_to_bytes(self.logical_name)

        if e.index == 2:
            data = GXByteBuffer()
            count = len(self.elements) if self.elements else 0

            _api_value(data, "set_uint8", "setUInt8")(DataType.ARRAY)
            _GXCommon.set_object_count(count, data)

            for item in self.elements:
                _api_value(data, "set_uint8", "setUInt8")(DataType.STRUCTURE)
                _api_value(data, "set_uint8", "setUInt8")(2)

                _GXCommon.set_data(settings, data, DataType.UINT8, item.id)

                _api_value(data, "set_uint8", "setUInt8")(DataType.STRUCTURE)
                _api_value(data, "set_uint8", "setUInt8")(3)

                _GXCommon.set_data(
                    settings, data, DataType.UINT16, item.element.target.object_type
                )
                _GXCommon.set_data(
                    settings,
                    data,
                    DataType.OCTET_STRING,
                    _GXCommon.logical_name_to_bytes(
                        _api_value(item.element.target, "logical_name", "logicalName")
                    ),
                )
                _GXCommon.set_data(
                    settings, data, DataType.INT8, item.element.attribute_index
                )

            return data.array()

        e.error = ErrorCode.READ_WRITE_DENIED
        return None

    getValue = _deprecated_method(get_value, "getValue", "get_value")

    @_canonical_api("setValue", "set_value", "instance", {}, "method")
    def set_value(self, settings, e):
        # pylint: disable=import-outside-toplevel
        """Assign a decoded COSEM attribute and report invalid access in the event."""
        from .._GXObjectFactory import _GXObjectFactory

        if e.index == 1:
            self.logical_name = _GXCommon.to_logical_name(e.value)
        elif e.index == 2:
            self.elements.clear()
            if e.value is not None:
                for tmp in e.value:
                    item_data = list(tmp)
                    item = GXDLMSArrayManagerItem()
                    item.id = int(item_data[0])
                    target_data = item_data[1]
                    object_type = ObjectType(int(target_data[0]))
                    obj = _GXObjectFactory.create_object(object_type)
                    _api_slot(obj, "logical_name", "logicalName").value = (
                        _GXCommon.to_logical_name(target_data[1])
                    )
                    attribute_index = int(target_data[2])
                    item.element = GXDLMSTargetObject(obj, attribute_index)
                    self.elements.append(item)
        else:
            e.error = ErrorCode.READ_WRITE_DENIED

    setValue = _deprecated_method(set_value, "setValue", "set_value")

    def load(self, reader):
        # pylint: disable=import-outside-toplevel
        """Restore COSEM attributes from the supplied Gurux XML reader."""
        from .._GXObjectFactory import _GXObjectFactory

        self.elements.clear()
        if reader.is_start_element("Elements", True):
            while reader.is_start_element("Item", True):
                item = GXDLMSArrayManagerItem()
                item.id = int(reader.read_element_content_as_int("Id"))
                if reader.is_start_element("Target", True):
                    object_type = ObjectType(reader.read_element_content_as_int("Type"))
                    obj = _GXObjectFactory.create_object(object_type)
                    _api_slot(obj, "logical_name", "logicalName").value = (
                        reader.read_element_content_as_string("LN")
                    )
                    index = reader.read_element_content_as_int("Index")
                    item.element = GXDLMSTargetObject(obj, index)
                    reader.read_end_element("Target")
                reader.read_end_element("Item")
                self.elements.append(item)

            reader.read_end_element("Elements")

    def save(self, writer):
        """Write the current COSEM attributes to the supplied Gurux XML writer."""
        writer.write_start_element("Elements")

        if self.elements:
            for item in self.elements:
                writer.write_start_element("Item")
                writer.write_element_string("Id", item.id)

                writer.write_start_element("Target")
                writer.write_element_string(
                    "Type", int(item.element.target.object_type)
                )
                writer.write_element_string(
                    "LN", _api_value(item.element.target, "logical_name", "logicalName")
                )
                writer.write_element_string("Index", item.element.attribute_index)
                writer.write_end_element()

                writer.write_end_element()

        writer.write_end_element()

    @_canonical_api("postLoad", "post_load", "instance", {}, "method")
    def post_load(self, reader):
        """Update element target objects after XML loading."""
        for item in self.elements:
            if item.element and item.element.target:
                obj = reader.objects.find_by_ln(
                    item.element.target.object_type,
                    _api_value(item.element.target, "logical_name", "logicalName"),
                )
                if obj is not None:
                    item.element.target = obj

    postLoad = _deprecated_method(post_load, "postLoad", "post_load")

    logical_name, logicalName = _migrated_attribute("logicalName", "logical_name")
