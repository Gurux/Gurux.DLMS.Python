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
"""Public protocol APIs for GXDLMSRegisterMonitor; obsolete spellings remain compatible."""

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
from ..enums import ObjectType, DataType
from .GXDLMSMonitoredValue import GXDLMSMonitoredValue
from .GXDLMSActionSet import GXDLMSActionSet
from ..internal._GXLocalizer import _GXLocalizer


# pylint: disable=too-many-instance-attributes
class GXDLMSRegisterMonitor(GXDLMSObject, IGXDLMSBase):
    """
    Online help:
    http://www.gurux.fi/Gurux.DLMS.Objects.GXDLMSRegisterMonitor
    """

    def __init__(self, ln=None, sn=0):
        """
        Constructor.

        ln : Logical Name of the object.
        sn : Short Name of the object.
        """
        # pylint: disable=super-with-arguments
        super(GXDLMSRegisterMonitor, self).__init__(ObjectType.REGISTER_MONITOR, ln, sn)
        self.thresholds = []
        self.monitored_value = GXDLMSMonitoredValue()
        self.actions = []

    @_canonical_api("getValues", "get_values", "instance", {}, "method")
    def get_values(self):
        """Return native COSEM attribute values in protocol index order."""
        return (self.logical_name, self.thresholds, self.monitored_value, self.actions)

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
        #  Thresholds
        if all_ or not self.is_read(2):
            attributes.append(2)
        #  MonitoredValue
        if all_ or not self.is_read(3):
            attributes.append(3)
        #  Actions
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

    @_canonical_api("getNames", "get_names", "instance", {}, "method")
    def get_names(self):
        """Return display labels in COSEM attribute-index order."""
        return (
            _GXLocalizer.gettext("Logical name"),
            _GXLocalizer.gettext("Thresholds"),
            _GXLocalizer.gettext("Monitored value"),
            _GXLocalizer.gettext("Actions"),
        )

    getNames = _deprecated_method(get_names, "getNames", "get_names")

    @_canonical_api("getDataType", "get_data_type", "instance", {}, "method")
    def get_data_type(self, index):
        """Return the DLMS wire type of the requested attribute or value."""
        if index == 1:
            return DataType.OCTET_STRING
        if index == 2:
            return DataType.ARRAY
        if index == 3:
            return DataType.STRUCTURE
        if index == 4:
            return DataType.ARRAY
        raise ValueError("getDataType failed. Invalid attribute index.")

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
            return self.thresholds
        if e.index == 3:
            bb = GXByteBuffer()
            _api_value(bb, "set_uint8", "setUInt8")(DataType.STRUCTURE)
            _api_value(bb, "set_uint8", "setUInt8")(3)
            #  ClassID
            _GXCommon.set_data(
                settings,
                bb,
                DataType.UINT16,
                _api_value(self.monitored_value, "object_type", "objectType"),
            )
            #  LN.
            _GXCommon.set_data(
                settings,
                bb,
                DataType.OCTET_STRING,
                _GXCommon.logical_name_to_bytes(
                    _api_value(self.monitored_value, "logical_name", "logicalName")
                ),
            )
            #  Attribute index.
            _GXCommon.set_data(
                settings,
                bb,
                DataType.INT8,
                _api_value(self.monitored_value, "attribute_index", "attributeIndex"),
            )
            return bb
        if e.index == 4:
            bb = GXByteBuffer()
            _api_value(bb, "set_uint8", "setUInt8")(DataType.ARRAY)
            if not self.actions:
                _api_value(bb, "set_uint8", "setUInt8")(0)
            else:
                _api_value(bb, "set_uint8", "setUInt8")(len(self.actions))
                for it in self.actions:
                    _api_value(bb, "set_uint8", "setUInt8")(DataType.STRUCTURE)
                    _api_value(bb, "set_uint8", "setUInt8")(2)
                    _api_value(bb, "set_uint8", "setUInt8")(DataType.STRUCTURE)
                    _api_value(bb, "set_uint8", "setUInt8")(2)
                    #  LN
                    _GXCommon.set_data(
                        settings,
                        bb,
                        DataType.OCTET_STRING,
                        _GXCommon.logical_name_to_bytes(
                            _api_value(
                                _api_value(it, "action_up", "actionUp"),
                                "logical_name",
                                "logicalName",
                            )
                        ),
                    )
                    #  ScriptSelector
                    _GXCommon.set_data(
                        settings,
                        bb,
                        DataType.UINT16,
                        _api_value(
                            _api_value(it, "action_up", "actionUp"),
                            "script_selector",
                            "scriptSelector",
                        ),
                    )
                    _api_value(bb, "set_uint8", "setUInt8")(DataType.STRUCTURE)
                    _api_value(bb, "set_uint8", "setUInt8")(2)
                    #  LN
                    _GXCommon.set_data(
                        settings,
                        bb,
                        DataType.OCTET_STRING,
                        _GXCommon.logical_name_to_bytes(
                            _api_value(
                                _api_value(it, "action_down", "actionDown"),
                                "logical_name",
                                "logicalName",
                            )
                        ),
                    )
                    #  ScriptSelector
                    _GXCommon.set_data(
                        settings,
                        bb,
                        DataType.UINT16,
                        _api_value(
                            _api_value(it, "action_down", "actionDown"),
                            "script_selector",
                            "scriptSelector",
                        ),
                    )
            return bb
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
            self.thresholds = e.value
        elif e.index == 3:
            if self.monitored_value is None:
                self.monitored_value = GXDLMSMonitoredValue()
            _api_slot(self.monitored_value, "object_type", "objectType").value = (
                e.value[0]
            )
            _api_slot(self.monitored_value, "logical_name", "logicalName").value = (
                _GXCommon.to_logical_name(e.value[1])
            )
            _api_slot(
                self.monitored_value, "attribute_index", "attributeIndex"
            ).value = e.value[2]
        elif e.index == 4:
            self.actions = []
            if e.value:
                for as_ in e.value:
                    set_ = GXDLMSActionSet()
                    target = as_[0]
                    _api_slot(
                        _api_value(set_, "action_up", "actionUp"),
                        "logical_name",
                        "logicalName",
                    ).value = _GXCommon.to_logical_name(target[0])
                    _api_slot(
                        _api_value(set_, "action_up", "actionUp"),
                        "script_selector",
                        "scriptSelector",
                    ).value = target[1]
                    target = as_[1]
                    _api_slot(
                        _api_value(set_, "action_down", "actionDown"),
                        "logical_name",
                        "logicalName",
                    ).value = _GXCommon.to_logical_name(target[0])
                    _api_slot(
                        _api_value(set_, "action_down", "actionDown"),
                        "script_selector",
                        "scriptSelector",
                    ).value = target[1]
                    self.actions.append(set_)
        else:
            e.error = ErrorCode.READ_WRITE_DENIED

    setValue = _deprecated_method(set_value, "setValue", "set_value")

    def load(self, reader):
        """Restore COSEM attributes from the supplied Gurux XML reader."""
        self.thresholds = []
        if _api_value(reader, "is_start_element", "isStartElement")("Thresholds", True):
            while _api_value(reader, "is_start_element", "isStartElement")(
                "Value", False
            ):
                it = _api_value(
                    reader,
                    "read_element_content_as_object",
                    "readElementContentAsObject",
                )("Value", None)
                self.thresholds.append(it)
            _api_value(reader, "read_end_element", "readEndElement")("Thresholds")
        if _api_value(reader, "is_start_element", "isStartElement")(
            "MonitoredValue", True
        ):
            _api_slot(self.monitored_value, "object_type", "objectType").value = (
                ObjectType(
                    _api_value(
                        reader, "read_element_content_as_int", "readElementContentAsInt"
                    )("ObjectType")
                )
            )
            _api_slot(self.monitored_value, "logical_name", "logicalName").value = (
                _api_value(
                    reader,
                    "read_element_content_as_string",
                    "readElementContentAsString",
                )("LN")
            )
            _api_slot(
                self.monitored_value, "attribute_index", "attributeIndex"
            ).value = _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )(
                "Index"
            )
            _api_value(reader, "read_end_element", "readEndElement")("MonitoredValue")
        self.actions = []
        if _api_value(reader, "is_start_element", "isStartElement")("Actions", True):
            while _api_value(reader, "is_start_element", "isStartElement")(
                "Item", True
            ):
                it = GXDLMSActionSet()
                self.actions.append(it)
                if _api_value(reader, "is_start_element", "isStartElement")("Up", True):
                    _api_slot(
                        _api_value(it, "action_up", "actionUp"),
                        "logical_name",
                        "logicalName",
                    ).value = _api_value(
                        reader,
                        "read_element_content_as_string",
                        "readElementContentAsString",
                    )(
                        "LN", None
                    )
                    _api_slot(
                        _api_value(it, "action_up", "actionUp"),
                        "script_selector",
                        "scriptSelector",
                    ).value = _api_value(
                        reader, "read_element_content_as_int", "readElementContentAsInt"
                    )(
                        "Selector"
                    )
                    _api_value(reader, "read_end_element", "readEndElement")("Up")
                if _api_value(reader, "is_start_element", "isStartElement")(
                    "Down", True
                ):
                    _api_slot(
                        _api_value(it, "action_down", "actionDown"),
                        "logical_name",
                        "logicalName",
                    ).value = _api_value(
                        reader,
                        "read_element_content_as_string",
                        "readElementContentAsString",
                    )(
                        "LN", None
                    )
                    _api_slot(
                        _api_value(it, "action_down", "actionDown"),
                        "script_selector",
                        "scriptSelector",
                    ).value = _api_value(
                        reader, "read_element_content_as_int", "readElementContentAsInt"
                    )(
                        "Selector"
                    )
                    _api_value(reader, "read_end_element", "readEndElement")("Down")
            _api_value(reader, "read_end_element", "readEndElement")("Actions")

    def save(self, writer):
        """Write the current COSEM attributes to the supplied Gurux XML writer."""
        if self.thresholds:
            _api_value(writer, "write_start_element", "writeStartElement")("Thresholds")
            for it in self.thresholds:
                _api_value(writer, "write_element_object", "writeElementObject")(
                    "Value", it
                )
            _api_value(writer, "write_end_element", "writeEndElement")()
        if self.monitored_value:
            _api_value(writer, "write_start_element", "writeStartElement")(
                "MonitoredValue"
            )
            _api_value(writer, "write_element_string", "writeElementString")(
                "ObjectType",
                int(_api_value(self.monitored_value, "object_type", "objectType")),
            )
            _api_value(writer, "write_element_string", "writeElementString")(
                "LN", _api_value(self.monitored_value, "logical_name", "logicalName")
            )
            _api_value(writer, "write_element_string", "writeElementString")(
                "Index",
                _api_value(self.monitored_value, "attribute_index", "attributeIndex"),
            )
            _api_value(writer, "write_end_element", "writeEndElement")()
        if self.actions:
            _api_value(writer, "write_start_element", "writeStartElement")("Actions")
            for it in self.actions:
                _api_value(writer, "write_start_element", "writeStartElement")("Item")
                _api_value(writer, "write_start_element", "writeStartElement")("Up")
                _api_value(writer, "write_element_string", "writeElementString")(
                    "LN",
                    _api_value(
                        _api_value(it, "action_up", "actionUp"),
                        "logical_name",
                        "logicalName",
                    ),
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "Selector",
                    _api_value(
                        _api_value(it, "action_up", "actionUp"),
                        "script_selector",
                        "scriptSelector",
                    ),
                )
                _api_value(writer, "write_end_element", "writeEndElement")()
                _api_value(writer, "write_start_element", "writeStartElement")("Down")
                _api_value(writer, "write_element_string", "writeElementString")(
                    "LN",
                    _api_value(
                        _api_value(it, "action_down", "actionDown"),
                        "logical_name",
                        "logicalName",
                    ),
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "Selector",
                    _api_value(
                        _api_value(it, "action_down", "actionDown"),
                        "script_selector",
                        "scriptSelector",
                    ),
                )
                _api_value(writer, "write_end_element", "writeEndElement")()
                _api_value(writer, "write_end_element", "writeEndElement")()
            _api_value(writer, "write_end_element", "writeEndElement")()

    logical_name, logicalName = _migrated_attribute("logicalName", "logical_name")
    monitored_value, monitoredValue = _migrated_attribute(
        "monitoredValue", "monitored_value"
    )
