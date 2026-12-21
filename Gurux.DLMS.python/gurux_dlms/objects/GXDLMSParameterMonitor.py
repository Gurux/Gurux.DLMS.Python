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
"""Public protocol APIs for GXDLMSParameterMonitor; obsolete spellings remain compatible."""

from .._api_migration import (
    _api_slot,
    _api_value,
    _canonical_api,
    _deprecated_method,
    _migrated_attribute,
)


from .GXDLMSObject import GXDLMSObject
from .IGXDLMSBase import IGXDLMSBase
from ..GXStructure import GXStructure
from ..enums import ErrorCode
from ..internal._GXCommon import _GXCommon
from ..GXByteBuffer import GXByteBuffer
from ..enums import ObjectType, DataType
from .GXDLMSTarget import GXDLMSTarget
from ..internal._GXLocalizer import _GXLocalizer


# pylint: disable=too-many-instance-attributes
class GXDLMSParameterMonitor(GXDLMSObject, IGXDLMSBase):
    """
    Online help:
    http://www.gurux.fi/Gurux.DLMS.Objects.GXDLMSParameterMonitor
    """

    def __init__(self, ln="0.0.16.2.0.255", sn=0):
        """
        Constructor.

        ln : Logical Name of the object.
        sn : Short Name of the object.
        """
        # pylint: disable=super-with-arguments
        self.parameter_list_name = bytearray()
        self.hash_algorithm_id = 0
        self.parameter_value_digest = bytearray()
        self.parameter_values = GXStructure()
        super(GXDLMSParameterMonitor, self).__init__(
            ObjectType.PARAMETER_MONITOR, ln, sn
        )
        self.parameters = []
        self.capture_time = None
        self.changed_parameter = GXDLMSTarget()

    @_canonical_api("getValues", "get_values", "instance", {}, "method")
    def get_values(self):
        """Return native COSEM attribute values in protocol index order."""
        return [
            self.logical_name,
            self.changed_parameter,
            self.capture_time,
            self.parameters,
        ] + ([
            self.parameter_list_name,
            self.hash_algorithm_id,
            self.parameter_value_digest,
            self.parameter_values,
        ] if self.version >= 1 else [])

    getValues = _deprecated_method(get_values, "getValues", "get_values")

    #
    # Inserts a new entry in the table.
    #
    # @param client
    # DLMS Client.
    # @param entry
    # Removed entry.
    # If a special day with the same index or with the same date
    #      as an
    # already defined day is inserted, the old entry will be
    # overwritten.
    #
    def insert(self, client, entry):
        """Inserts a new entry in the table. DLMS Client. Removed entry. If a special day with the same index or with the same date as an already defined day is inserted, the old entry will be overwritten."""
        bb = GXByteBuffer()
        _api_value(bb, "set_uint8", "setUInt8")(DataType.STRUCTURE)
        _api_value(bb, "set_uint8", "setUInt8")(3)
        _GXCommon.set_data(
            None,
            bb,
            DataType.UINT16,
            _api_value(entry.target, "object_type", "objectType"),
        )
        _GXCommon.set_data(
            None,
            bb,
            DataType.OCTET_STRING,
            _GXCommon.logical_name_to_bytes(
                _api_value(entry.target, "logical_name", "logicalName")
            ),
        )
        _GXCommon.set_data(
            None,
            bb,
            DataType.INT8,
            _api_value(entry, "attribute_index", "attributeIndex"),
        )
        return client.method(self, 1, bb.array(), DataType.ARRAY)

    def delete(self, client, entry):
        """Delete using the supplied protocol values."""
        bb = GXByteBuffer()
        _api_value(bb, "set_uint8", "setUInt8")(DataType.STRUCTURE)
        _api_value(bb, "set_uint8", "setUInt8")(3)
        _GXCommon.set_data(
            None,
            bb,
            DataType.UINT16,
            _api_value(entry.target, "object_type", "objectType"),
        )
        _GXCommon.set_data(
            None,
            bb,
            DataType.OCTET_STRING,
            _GXCommon.logical_name_to_bytes(
                _api_value(entry.target, "logical_name", "logicalName")
            ),
        )
        _GXCommon.set_data(
            None,
            bb,
            DataType.INT8,
            _api_value(entry, "attribute_index", "attributeIndex"),
        )
        return client.method(self, 2, bb.array(), DataType.ARRAY)

    def invoke(self, settings, e):
        """Dispatch a COSEM method request and record unsupported access on the event."""
        if e.index not in (1, 2):
            e.error = ErrorCode.READ_WRITE_DENIED
        else:
            if e.index == 1:
                # pylint: disable=import-outside-toplevel
                from .._GXObjectFactory import _GXObjectFactory

                tmp = e.parameters
                type_ = ObjectType(tmp[0])
                ln = _GXCommon.to_logical_name(tmp[1])
                index = tmp[2]
                for item in self.parameters:
                    if (
                        _api_value(item.target, "object_type", "objectType") == type_
                        and _api_value(item.target, "logical_name", "logicalName") == ln
                        and _api_value(item, "attribute_index", "attributeIndex")
                        == index
                    ):
                        self.parameters.remove(item)
                        break
                it = GXDLMSTarget()
                it.target = _api_value(settings.objects, "find_by_ln", "findByLN")(
                    type_, ln
                )
                if it.target is None:
                    it.target = _GXObjectFactory.create_object(type_)
                    _api_slot(it.target, "logical_name", "logicalName").value = ln
                _api_slot(it, "attribute_index", "attributeIndex").value = index
                self.parameters.append(it)
            elif e.index == 2:
                tmp = e.parameters
                type_ = ObjectType(tmp[0])
                ln = _GXCommon.to_logical_name(tmp[1])
                index = tmp[2]
                for item in self.parameters:
                    if (
                        _api_value(item.target, "object_type", "objectType") == type_
                        and _api_value(item.target, "logical_name", "logicalName") == ln
                        and _api_value(item, "attribute_index", "attributeIndex")
                        == index
                    ):
                        self.parameters.remove(item)
                        break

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
        if all_ or self.can_read(3):
            attributes.append(3)
        if all_ or self.can_read(4):
            attributes.append(4)
        if self.version >= 1:
            attributes.extend(i for i in range(5, 9) if all_ or self.can_read(i))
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
        if self.version >= 1:
            return 8
        return 4

    getAttributeCount = _deprecated_method(
        get_attribute_count, "getAttributeCount", "get_attribute_count"
    )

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
            _GXLocalizer.gettext("Changed parameter"),
            _GXLocalizer.gettext("Capture time"),
            _GXLocalizer.gettext("Parameters"),
        ) + ((
            _GXLocalizer.gettext("Parameter list name"),
            _GXLocalizer.gettext("Hash algorithm id"),
            _GXLocalizer.gettext("Parameter value digest"),
            _GXLocalizer.gettext("Parameter values"),
        ) if self.version >= 1 else ())

    getNames = _deprecated_method(get_names, "getNames", "get_names")

    @_canonical_api("getMethodNames", "get_method_names", "instance", {}, "method")
    def get_method_names(self):
        """Return display labels in COSEM method-index order."""
        return (
            _GXLocalizer.gettext("Add parameter"),
            _GXLocalizer.gettext("Delete parameter"),
        )

    getMethodNames = _deprecated_method(
        get_method_names, "getMethodNames", "get_method_names"
    )

    @_canonical_api("getDataType", "get_data_type", "instance", {}, "method")
    def get_data_type(self, index):
        """Return the DLMS wire type of the requested attribute or value."""
        if self.version >= 1:
            if index == 5:
                return DataType.OCTET_STRING
            if index == 6:
                return DataType.ENUM
            if index == 7:
                return DataType.OCTET_STRING
            if index == 8:
                return DataType.STRUCTURE
        if index == 1:
            ret = DataType.OCTET_STRING
        elif index == 2:
            ret = DataType.STRUCTURE
        elif index == 3:
            ret = DataType.OCTET_STRING
        elif index == 4:
            ret = DataType.ARRAY
        else:
            raise ValueError("getDataType failed. Invalid attribute index.")
        return ret

    getDataType = _deprecated_method(get_data_type, "getDataType", "get_data_type")

    @_canonical_api("getValue", "get_value", "instance", {}, "method")
    def get_value(self, settings, e):
        # pylint: disable=bad-option-value,redefined-variable-type
        """Read the requested COSEM attribute and report invalid access in the event."""
        if self.version >= 1:
            if e.index == 5:
                return self.parameter_list_name
            if e.index == 6:
                return self.hash_algorithm_id
            if e.index == 7:
                return self.parameter_value_digest
            if e.index == 8:
                return self.parameter_values
        if e.index == 1:
            ret = _GXCommon.logical_name_to_bytes(self.logical_name)
        elif e.index == 2:
            data = GXByteBuffer()
            _api_value(data, "set_uint8", "setUInt8")(DataType.STRUCTURE)
            _api_value(data, "set_uint8", "setUInt8")(4)
            if self.changed_parameter is None or self.changed_parameter.target is None:
                _GXCommon.set_data(settings, data, DataType.UINT16, 0)
                _GXCommon.set_data(
                    settings, data, DataType.OCTET_STRING, [0, 0, 0, 0, 0, 0]
                )
                _GXCommon.set_data(settings, data, DataType.INT8, 1)
                _GXCommon.set_data(settings, data, DataType.NONE, None)
            else:
                _GXCommon.set_data(
                    settings,
                    data,
                    DataType.UINT16,
                    _api_value(
                        self.changed_parameter.target, "object_type", "objectType"
                    ),
                )
                _GXCommon.set_data(
                    settings,
                    data,
                    DataType.OCTET_STRING,
                    _GXCommon.logical_name_to_bytes(
                        _api_value(
                            self.changed_parameter.target, "logical_name", "logicalName"
                        )
                    ),
                )
                _GXCommon.set_data(
                    settings,
                    data,
                    DataType.INT8,
                    _api_value(
                        self.changed_parameter, "attribute_index", "attributeIndex"
                    ),
                )
                _GXCommon.set_data(
                    settings,
                    data,
                    _GXCommon.get_dlms_data_type(self.changed_parameter.value),
                    self.changed_parameter.value,
                )
            ret = data
        elif e.index == 3:
            ret = self.capture_time
        elif e.index == 4:
            data = GXByteBuffer()
            _api_value(data, "set_uint8", "setUInt8")(DataType.ARRAY)
            if self.parameters is None:
                _api_value(data, "set_uint8", "setUInt8")(0)
            else:
                _api_value(data, "set_uint8", "setUInt8")(len(self.parameters))
                for it in self.parameters:
                    _api_value(data, "set_uint8", "setUInt8")(DataType.STRUCTURE)
                    _api_value(data, "set_uint8", "setUInt8")(3)
                    _GXCommon.set_data(
                        settings,
                        data,
                        DataType.UINT16,
                        _api_value(it.target, "object_type", "objectType"),
                    )
                    _GXCommon.set_data(
                        settings,
                        data,
                        DataType.OCTET_STRING,
                        _GXCommon.logical_name_to_bytes(
                            _api_value(it.target, "logical_name", "logicalName")
                        ),
                    )
                    _GXCommon.set_data(
                        settings,
                        data,
                        DataType.INT8,
                        _api_value(it, "attribute_index", "attributeIndex"),
                    )
            ret = data
        else:
            ret = None
            e.error = ErrorCode.READ_WRITE_DENIED
        return ret

    getValue = _deprecated_method(get_value, "getValue", "get_value")

    @_canonical_api("setValue", "set_value", "instance", {}, "method")
    def set_value(self, settings, e):
        # pylint: disable=import-outside-toplevel
        """Assign a decoded COSEM attribute and report invalid access in the event."""
        if self.version >= 1:
            if e.index == 5:
                self.parameter_list_name = bytearray(e.value or b"")
                return
            if e.index == 6:
                self.hash_algorithm_id = int(e.value)
                return
            if e.index == 7:
                self.parameter_value_digest = bytearray(e.value or b"")
                return
            if e.index == 8:
                self.parameter_values = GXStructure()
                self.parameter_values.extend(e.value or [])
                return
        from .._GXObjectFactory import _GXObjectFactory

        if e.index == 1:
            self.logical_name = _GXCommon.to_logical_name(e.value)
        elif e.index == 2:
            self.changed_parameter = GXDLMSTarget()
            if len(e.value) != 4:
                raise Exception("Invalid structure format.")
            type_ = ObjectType(e.value[0])
            ln = _GXCommon.to_logical_name(e.value[1])
            self.changed_parameter.target = _api_value(
                settings.objects, "find_by_ln", "findByLN"
            )(type_, ln)
            if self.changed_parameter.target is None:
                self.changed_parameter.target = _GXObjectFactory.create_object(type_)
                _api_slot(
                    self.changed_parameter.target, "logical_name", "logicalName"
                ).value = ln
            _api_slot(
                self.changed_parameter, "attribute_index", "attributeIndex"
            ).value = e.value[2]
            self.changed_parameter.value = e.value[3]
        elif e.index == 3:
            if e.value is None:
                self.capture_time = None
            else:
                if isinstance(e.value, bytearray):
                    self.capture_time = _GXCommon.change_type(
                        settings, e.value, DataType.DATETIME
                    )
                else:
                    self.capture_time = e.value
        elif e.index == 4:
            self.parameters = []
            if e.value:
                for i in e.value:
                    if len(i) != 3:
                        raise Exception("Invalid structure format.")
                    obj = GXDLMSTarget()
                    type_ = ObjectType(i[0])
                    ln = _GXCommon.to_logical_name(i[1])
                    obj.target = _api_value(settings.objects, "find_by_ln", "findByLN")(
                        type_, ln
                    )
                    if obj.target is None:
                        obj.target = _GXObjectFactory.create_object(type_)
                        _api_slot(obj.target, "logical_name", "logicalName").value = ln
                    _api_slot(obj, "attribute_index", "attributeIndex").value = i[2]
                    self.parameters.append(obj)
        else:
            e.error = ErrorCode.READ_WRITE_DENIED

    setValue = _deprecated_method(set_value, "setValue", "set_value")

    def load(self, reader):
        # pylint: disable=import-outside-toplevel
        """Restore COSEM attributes from the supplied Gurux XML reader."""
        from .._GXObjectFactory import _GXObjectFactory

        self.changed_parameter = GXDLMSTarget()
        if _api_value(reader, "is_start_element", "isStartElement")(
            "ChangedParameter", True
        ):
            ot = ObjectType(
                _api_value(
                    reader, "read_element_content_as_int", "readElementContentAsInt"
                )("Type")
            )
            ln = _api_value(
                reader, "read_element_content_as_string", "readElementContentAsString"
            )("LN")
            self.changed_parameter.target = _api_value(
                reader.objects, "find_by_ln", "findByLN"
            )(ot, ln)
            if self.changed_parameter.target is None:
                self.changed_parameter.target = _GXObjectFactory.create_object(ot)
                _api_slot(
                    self.changed_parameter.target, "logical_name", "logicalName"
                ).value = ln
            _api_slot(
                self.changed_parameter, "attribute_index", "attributeIndex"
            ).value = _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )(
                "Index"
            )
            self.changed_parameter.value = _api_value(
                reader, "read_element_content_as_object", "readElementContentAsObject"
            )("Value", None)
            _api_value(reader, "read_end_element", "readEndElement")("ChangedParameter")
        self.capture_time = _api_value(
            reader, "read_element_content_as_date_time", "readElementContentAsDateTime"
        )("Time")
        self.parameters = []
        if _api_value(reader, "is_start_element", "isStartElement")("Parameters", True):
            while _api_value(reader, "is_start_element", "isStartElement")(
                "Item", True
            ):
                obj = GXDLMSTarget()
                ot = ObjectType(
                    _api_value(
                        reader, "read_element_content_as_int", "readElementContentAsInt"
                    )("Type")
                )
                ln = _api_value(
                    reader,
                    "read_element_content_as_string",
                    "readElementContentAsString",
                )("LN")
                obj.target = _api_value(reader.objects, "find_by_ln", "findByLN")(
                    ot, ln
                )
                if obj.target is None:
                    obj.target = _GXObjectFactory.create_object(ot)
                    _api_slot(obj.target, "logical_name", "logicalName").value = ln
                _api_slot(obj, "attribute_index", "attributeIndex").value = _api_value(
                    reader, "read_element_content_as_int", "readElementContentAsInt"
                )("Index")
                self.parameters.append(obj)
            _api_value(reader, "read_end_element", "readEndElement")("Parameters")

    def save(self, writer):
        """Write the current COSEM attributes to the supplied Gurux XML writer."""
        if self.changed_parameter and self.changed_parameter.target:
            _api_value(writer, "write_start_element", "writeStartElement")(
                "ChangedParameter"
            )
            _api_value(writer, "write_element_string", "writeElementString")(
                "Type",
                int(
                    _api_value(
                        self.changed_parameter.target, "object_type", "objectType"
                    )
                ),
            )
            _api_value(writer, "write_element_string", "writeElementString")(
                "LN",
                _api_value(
                    self.changed_parameter.target, "logical_name", "logicalName"
                ),
            )
            _api_value(writer, "write_element_string", "writeElementString")(
                "Index",
                _api_value(self.changed_parameter, "attribute_index", "attributeIndex"),
            )
            _api_value(writer, "write_element_object", "writeElementObject")(
                "Value", self.changed_parameter.value
            )
            _api_value(writer, "write_end_element", "writeEndElement")()
        _api_value(writer, "write_element_string", "writeElementString")(
            "Time", self.capture_time
        )
        _api_value(writer, "write_start_element", "writeStartElement")("Parameters")
        for it in self.parameters:
            _api_value(writer, "write_start_element", "writeStartElement")("Item")
            _api_value(writer, "write_element_string", "writeElementString")(
                "Type", int(_api_value(it.target, "object_type", "objectType"))
            )
            _api_value(writer, "write_element_string", "writeElementString")(
                "LN", _api_value(it.target, "logical_name", "logicalName")
            )
            _api_value(writer, "write_element_string", "writeElementString")(
                "Index", _api_value(it, "attribute_index", "attributeIndex")
            )
            _api_value(writer, "write_end_element", "writeEndElement")()
        _api_value(writer, "write_end_element", "writeEndElement")()

    capture_time, captureTime = _migrated_attribute("captureTime", "capture_time")
    changed_parameter, changedParameter = _migrated_attribute(
        "changedParameter", "changed_parameter"
    )
    logical_name, logicalName = _migrated_attribute("logicalName", "logical_name")
