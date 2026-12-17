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
"""Public protocol APIs for GXDLMSLimiter; obsolete spellings remain compatible."""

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
from .GXDLMSEmergencyProfile import GXDLMSEmergencyProfile
from .GXDLMSActionItem import GXDLMSActionItem
from ..internal._GXLocalizer import _GXLocalizer


# pylint: disable=too-many-instance-attributes
class GXDLMSLimiter(GXDLMSObject, IGXDLMSBase):
    """
    Online help:
    http://www.gurux.fi/Gurux.DLMS.Objects.GXDLMSLimiter

    """

    def __init__(self, ln=None, sn=0):
        """
        Constructor.

        ln : Logical Name of the object.
        sn : Short Name of the object.
        """
        # pylint: disable=super-with-arguments
        super(GXDLMSLimiter, self).__init__(ObjectType.LIMITER, ln, sn)
        self.monitored_value = None
        self.monitored_attribute_index = 0
        self.threshold_active = None
        self.threshold_normal = None
        self.threshold_emergency = None
        self.min_over_threshold_duration = 0
        self.min_under_threshold_duration = 0
        self.emergency_profile_group_i_ds = []
        self.emergency_profile_active = None
        self.emergency_profile = GXDLMSEmergencyProfile()
        self.action_over_threshold = GXDLMSActionItem()
        self.action_under_threshold = GXDLMSActionItem()

    @_canonical_api("getValues", "get_values", "instance", {}, "method")
    def get_values(self):
        """Return native COSEM attribute values in protocol index order."""
        return [
            self.logical_name,
            self.monitored_value,
            self.threshold_active,
            self.threshold_normal,
            self.threshold_emergency,
            self.min_over_threshold_duration,
            self.min_under_threshold_duration,
            self.emergency_profile,
            self.emergency_profile_group_i_ds,
            self.emergency_profile_active,
            [self.action_over_threshold, self.action_under_threshold],
        ]

    getValues = _deprecated_method(get_values, "getValues", "get_values")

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
        #  MonitoredValue
        if all_ or self.can_read(2):
            attributes.append(2)
        #  ThresholdActive
        if all_ or self.can_read(3):
            attributes.append(3)
        #  ThresholdNormal
        if all_ or self.can_read(4):
            attributes.append(4)
        #  ThresholdEmergency
        if all_ or self.can_read(5):
            attributes.append(5)
        #  MinOverThresholdDuration
        if all_ or self.can_read(6):
            attributes.append(6)
        #  MinUnderThresholdDuration
        if all_ or self.can_read(7):
            attributes.append(7)
        #  EmergencyProfile
        if all_ or self.can_read(8):
            attributes.append(8)
        #  EmergencyProfileGroup
        if all_ or self.can_read(9):
            attributes.append(9)
        #  EmergencyProfileActive
        if all_ or self.can_read(10):
            attributes.append(10)
        #  Actions
        if all_ or self.can_read(11):
            attributes.append(11)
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
        return 11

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
            _GXLocalizer.gettext("Monitored value"),
            _GXLocalizer.gettext("Active threshold"),
            _GXLocalizer.gettext("Normal threshold"),
            _GXLocalizer.gettext("Emergency threshold"),
            _GXLocalizer.gettext("Threshold duration min over"),
            _GXLocalizer.gettext("Threshold duration min under"),
            _GXLocalizer.gettext("Emergency profile"),
            _GXLocalizer.gettext("Emergency profile group"),
            _GXLocalizer.gettext("Emergency profile active"),
            _GXLocalizer.gettext("Actions"),
        )

    getNames = _deprecated_method(get_names, "getNames", "get_names")

    @_canonical_api("getDataType", "get_data_type", "instance", {}, "method")
    def get_data_type(self, index):
        # pylint: disable=super-with-arguments
        """Return the DLMS wire type of the requested attribute or value."""
        if index == 1:
            ret = DataType.OCTET_STRING
        elif index == 2:
            ret = DataType.STRUCTURE
        elif index == 3:
            ret = super(GXDLMSLimiter, self).get_data_type(index)
        elif index == 4:
            ret = super(GXDLMSLimiter, self).get_data_type(index)
        elif index == 5:
            ret = super(GXDLMSLimiter, self).get_data_type(index)
        elif index == 6:
            ret = DataType.UINT32
        elif index == 7:
            ret = DataType.UINT32
        elif index == 8:
            ret = DataType.STRUCTURE
        elif index == 9:
            ret = DataType.ARRAY
        elif index == 10:
            ret = DataType.BOOLEAN
        elif index == 11:
            ret = DataType.STRUCTURE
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
            data = GXByteBuffer()
            _api_value(data, "set_uint8", "setUInt8")(DataType.STRUCTURE)
            _api_value(data, "set_uint8", "setUInt8")(3)
            if self.monitored_value is None:
                _GXCommon.set_data(settings, data, DataType.UINT16, int(0))
                _GXCommon.set_data(
                    settings,
                    data,
                    DataType.OCTET_STRING,
                    _GXCommon.logical_name_to_bytes(None),
                )
                _GXCommon.set_data(settings, data, DataType.INT8, 0)
            else:
                _GXCommon.set_data(
                    settings,
                    data,
                    DataType.UINT16,
                    int(_api_value(self.monitored_value, "object_type", "objectType")),
                )
                _GXCommon.set_data(
                    settings,
                    data,
                    DataType.OCTET_STRING,
                    _GXCommon.logical_name_to_bytes(
                        _api_value(self.monitored_value, "logical_name", "logicalName")
                    ),
                )
                _GXCommon.set_data(
                    settings, data, DataType.INT8, self.monitored_attribute_index
                )
            ret = data
        elif e.index == 3:
            ret = self.threshold_active
        elif e.index == 4:
            ret = self.threshold_normal
        elif e.index == 5:
            ret = self.threshold_emergency
        elif e.index == 6:
            ret = self.min_over_threshold_duration
        elif e.index == 7:
            ret = self.min_under_threshold_duration
        elif e.index == 8:
            data = GXByteBuffer()
            _api_value(data, "set_uint8", "setUInt8")(DataType.STRUCTURE)
            _api_value(data, "set_uint8", "setUInt8")(3)
            _GXCommon.set_data(
                settings, data, DataType.UINT16, self.emergency_profile.id
            )
            _GXCommon.set_data(
                settings,
                data,
                DataType.OCTET_STRING,
                _api_value(self.emergency_profile, "activation_time", "activationTime"),
            )
            _GXCommon.set_data(
                settings, data, DataType.UINT32, self.emergency_profile.duration
            )
            ret = data
        elif e.index == 9:
            data = GXByteBuffer()
            _api_value(data, "set_uint8", "setUInt8")(DataType.ARRAY)
            _api_value(data, "set_uint8", "setUInt8")(
                len(self.emergency_profile_group_i_ds)
            )
            for it in self.emergency_profile_group_i_ds:
                _GXCommon.set_data(settings, data, DataType.UINT16, it)
            ret = data
        elif e.index == 10:
            ret = self.emergency_profile_active
        elif e.index == 11:
            data = GXByteBuffer()
            _api_value(data, "set_uint8", "setUInt8")(DataType.STRUCTURE)
            _api_value(data, "set_uint8", "setUInt8")(2)
            _api_value(data, "set_uint8", "setUInt8")(DataType.STRUCTURE)
            _api_value(data, "set_uint8", "setUInt8")(2)
            _GXCommon.set_data(
                settings,
                data,
                DataType.OCTET_STRING,
                _GXCommon.logical_name_to_bytes(
                    _api_value(
                        self.action_over_threshold, "logical_name", "logicalName"
                    )
                ),
            )
            _GXCommon.set_data(
                settings,
                data,
                DataType.UINT16,
                _api_value(
                    self.action_over_threshold, "script_selector", "scriptSelector"
                ),
            )
            _api_value(data, "set_uint8", "setUInt8")(DataType.STRUCTURE)
            _api_value(data, "set_uint8", "setUInt8")(2)
            _GXCommon.set_data(
                settings,
                data,
                DataType.OCTET_STRING,
                _GXCommon.logical_name_to_bytes(
                    _api_value(
                        self.action_under_threshold, "logical_name", "logicalName"
                    )
                ),
            )
            _GXCommon.set_data(
                settings,
                data,
                DataType.UINT16,
                _api_value(
                    self.action_under_threshold, "script_selector", "scriptSelector"
                ),
            )
            ret = data
        else:
            e.error = ErrorCode.READ_WRITE_DENIED
            ret = None
        return ret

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
            ot = e.value[0]
            ln = _GXCommon.to_logical_name(e.value[1])
            self.monitored_attribute_index = e.value[2]
            self.monitored_value = _api_value(
                settings.objects, "find_by_ln", "findByLN"
            )(ot, ln)
        elif e.index == 3:
            self.threshold_active = e.value
        elif e.index == 4:
            self.threshold_normal = e.value
        elif e.index == 5:
            self.threshold_emergency = e.value
        elif e.index == 6:
            self.min_over_threshold_duration = e.value
        elif e.index == 7:
            self.min_under_threshold_duration = e.value
        elif e.index == 8:
            self.emergency_profile.id = e.value[0]
            _api_slot(
                self.emergency_profile, "activation_time", "activationTime"
            ).value = _GXCommon.change_type(settings, e.value[1], DataType.DATETIME)
            self.emergency_profile.duration = e.value[2]
        elif e.index == 9:
            self.emergency_profile_group_i_ds = []
            if e.value:
                for it in e.value:
                    self.emergency_profile_group_i_ds.append(it)
        elif e.index == 10:
            self.emergency_profile_active = e.value
        elif e.index == 11:
            _api_slot(
                self.action_over_threshold, "logical_name", "logicalName"
            ).value = _GXCommon.to_logical_name(e.value[0][0])
            _api_slot(
                self.action_over_threshold, "script_selector", "scriptSelector"
            ).value = e.value[0][1]
            _api_slot(
                self.action_under_threshold, "logical_name", "logicalName"
            ).value = _GXCommon.to_logical_name(e.value[1][0])
            _api_slot(
                self.action_under_threshold, "script_selector", "scriptSelector"
            ).value = e.value[1][1]
        else:
            e.error = ErrorCode.READ_WRITE_DENIED

    setValue = _deprecated_method(set_value, "setValue", "set_value")

    def load(self, reader):
        # pylint: disable=import-outside-toplevel
        """Restore COSEM attributes from the supplied Gurux XML reader."""
        from .._GXObjectFactory import _GXObjectFactory

        if _api_value(reader, "is_start_element", "isStartElement")(
            "MonitoredValue", True
        ):
            ot = _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )("ObjectType")
            ln = _api_value(
                reader, "read_element_content_as_string", "readElementContentAsString"
            )("LN")
            if ot != ObjectType.NONE and ln:
                self.monitored_value = _api_value(
                    reader.objects, "find_by_ln", "findByLN"
                )(ot, ln)
                #  If item is not serialized yet.
                if self.monitored_value is None:
                    self.monitored_value = _GXObjectFactory.create_object(ot)
                    _api_slot(
                        self.monitored_value, "logical_name", "logicalName"
                    ).value = ln
            self.monitored_attribute_index = reader.read_element_content_as_int("Index")
            _api_value(reader, "read_end_element", "readEndElement")("MonitoredValue")
        self.threshold_active = _api_value(
            reader, "read_element_content_as_object", "readElementContentAsObject"
        )("ThresholdActive", None, self, 3)
        self.threshold_normal = _api_value(
            reader, "read_element_content_as_object", "readElementContentAsObject"
        )("ThresholdNormal", None, self, 4)
        self.threshold_emergency = _api_value(
            reader, "read_element_content_as_object", "readElementContentAsObject"
        )("ThresholdEmergency", None, self, 5)
        self.min_over_threshold_duration = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("MinOverThresholdDuration")
        self.min_under_threshold_duration = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("MinUnderThresholdDuration")
        if _api_value(reader, "is_start_element", "isStartElement")(
            "EmergencyProfile", True
        ):
            self.emergency_profile.id = _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )("ID")
            _api_slot(
                self.emergency_profile, "activation_time", "activationTime"
            ).value = _api_value(
                reader,
                "read_element_content_as_date_time",
                "readElementContentAsDateTime",
            )(
                "Time"
            )
            self.emergency_profile.duration = _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )("Duration")
            _api_value(reader, "read_end_element", "readEndElement")("EmergencyProfile")
        self.emergency_profile_group_i_ds = []
        if _api_value(reader, "is_start_element", "isStartElement")(
            "EmergencyProfileGroupIDs", True
        ):
            while _api_value(reader, "is_start_element", "isStartElement")(
                "Value", False
            ):
                self.emergency_profile_group_i_ds.append(
                    _api_value(
                        reader, "read_element_content_as_int", "readElementContentAsInt"
                    )("Value")
                )
            _api_value(reader, "read_end_element", "readEndElement")(
                "EmergencyProfileGroupIDs"
            )
        self.emergency_profile_active = (
            _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )("Active")
            != 0
        )
        if _api_value(reader, "is_start_element", "isStartElement")(
            "ActionOverThreshold", True
        ):
            _api_slot(
                self.action_over_threshold, "logical_name", "logicalName"
            ).value = _api_value(
                reader, "read_element_content_as_string", "readElementContentAsString"
            )(
                "LN"
            )
            _api_slot(
                self.action_over_threshold, "script_selector", "scriptSelector"
            ).value = _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )(
                "ScriptSelector"
            )
            _api_value(reader, "read_end_element", "readEndElement")(
                "ActionOverThreshold"
            )
        if _api_value(reader, "is_start_element", "isStartElement")(
            "ActionUnderThreshold", True
        ):
            _api_slot(
                self.action_under_threshold, "logical_name", "logicalName"
            ).value = _api_value(
                reader, "read_element_content_as_string", "readElementContentAsString"
            )(
                "LN"
            )
            _api_slot(
                self.action_under_threshold, "script_selector", "scriptSelector"
            ).value = _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )(
                "ScriptSelector"
            )
            _api_value(reader, "read_end_element", "readEndElement")(
                "ActionUnderThreshold"
            )

    def save(self, writer):
        """Write the current COSEM attributes to the supplied Gurux XML writer."""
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
            writer.write_element_string("Index", self.monitored_attribute_index)
            _api_value(writer, "write_end_element", "writeEndElement")()
        _api_value(writer, "write_element_object", "writeElementObject")(
            "ThresholdActive",
            self.threshold_active,
            self.get_data_type(3),
            self.get_ui_data_type(3),
        )
        _api_value(writer, "write_element_object", "writeElementObject")(
            "ThresholdNormal",
            self.threshold_normal,
            self.get_data_type(4),
            self.get_ui_data_type(4),
        )
        _api_value(writer, "write_element_object", "writeElementObject")(
            "ThresholdEmergency",
            self.threshold_emergency,
            self.get_data_type(5),
            self.get_ui_data_type(5),
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "MinOverThresholdDuration", self.min_over_threshold_duration
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "MinUnderThresholdDuration", self.min_under_threshold_duration
        )
        if self.emergency_profile:
            _api_value(writer, "write_start_element", "writeStartElement")(
                "EmergencyProfile"
            )
            _api_value(writer, "write_element_string", "writeElementString")(
                "ID", self.emergency_profile.id
            )
            _api_value(writer, "write_element_string", "writeElementString")(
                "Time",
                _api_value(self.emergency_profile, "activation_time", "activationTime"),
            )
            _api_value(writer, "write_element_string", "writeElementString")(
                "Duration", self.emergency_profile.duration
            )
            _api_value(writer, "write_end_element", "writeEndElement")()
        _api_value(writer, "write_start_element", "writeStartElement")(
            "EmergencyProfileGroupIDs"
        )
        if self.emergency_profile_group_i_ds:
            for it in self.emergency_profile_group_i_ds:
                _api_value(writer, "write_element_string", "writeElementString")(
                    "Value", it
                )
        _api_value(writer, "write_end_element", "writeEndElement")()
        _api_value(writer, "write_element_string", "writeElementString")(
            "Active", self.emergency_profile_active
        )
        if self.action_over_threshold:
            _api_value(writer, "write_start_element", "writeStartElement")(
                "ActionOverThreshold"
            )
            _api_value(writer, "write_element_string", "writeElementString")(
                "LN",
                _api_value(self.action_over_threshold, "logical_name", "logicalName"),
            )
            _api_value(writer, "write_element_string", "writeElementString")(
                "ScriptSelector",
                _api_value(
                    self.action_over_threshold, "script_selector", "scriptSelector"
                ),
            )
            _api_value(writer, "write_end_element", "writeEndElement")()
        if self.action_under_threshold:
            _api_value(writer, "write_start_element", "writeStartElement")(
                "ActionUnderThreshold"
            )
            _api_value(writer, "write_element_string", "writeElementString")(
                "LN",
                _api_value(self.action_under_threshold, "logical_name", "logicalName"),
            )
            _api_value(writer, "write_element_string", "writeElementString")(
                "ScriptSelector",
                _api_value(
                    self.action_under_threshold, "script_selector", "scriptSelector"
                ),
            )
            _api_value(writer, "write_end_element", "writeEndElement")()

    @_canonical_api("postLoad", "post_load", "instance", {}, "method")
    def post_load(self, reader):
        #  Upload Monitored Value after load.
        """Resolve object references after loading a COSEM collection from XML."""
        if self.monitored_value:
            target = _api_value(reader.objects, "find_by_ln", "findByLN")(
                _api_value(self.monitored_value, "object_type", "objectType"),
                _api_value(self.monitored_value, "logical_name", "logicalName"),
            )
            if target is not None and target != self.monitored_value:
                self.monitored_value = target

    postLoad = _deprecated_method(post_load, "postLoad", "post_load")

    action_over_threshold, actionOverThreshold = _migrated_attribute(
        "actionOverThreshold", "action_over_threshold"
    )
    action_under_threshold, actionUnderThreshold = _migrated_attribute(
        "actionUnderThreshold", "action_under_threshold"
    )
    emergency_profile, emergencyProfile = _migrated_attribute(
        "emergencyProfile", "emergency_profile"
    )
    emergency_profile_active, emergencyProfileActive = _migrated_attribute(
        "emergencyProfileActive", "emergency_profile_active"
    )
    emergency_profile_group_i_ds, emergencyProfileGroupIDs = _migrated_attribute(
        "emergencyProfileGroupIDs", "emergency_profile_group_i_ds"
    )
    logical_name, logicalName = _migrated_attribute("logicalName", "logical_name")
    min_over_threshold_duration, minOverThresholdDuration = _migrated_attribute(
        "minOverThresholdDuration", "min_over_threshold_duration"
    )
    min_under_threshold_duration, minUnderThresholdDuration = _migrated_attribute(
        "minUnderThresholdDuration", "min_under_threshold_duration"
    )
    monitored_attribute_index, monitoredAttributeIndex = _migrated_attribute(
        "monitoredAttributeIndex", "monitored_attribute_index"
    )
    monitored_value, monitoredValue = _migrated_attribute(
        "monitoredValue", "monitored_value"
    )
    threshold_active, thresholdActive = _migrated_attribute(
        "thresholdActive", "threshold_active"
    )
    threshold_emergency, thresholdEmergency = _migrated_attribute(
        "thresholdEmergency", "threshold_emergency"
    )
    threshold_normal, thresholdNormal = _migrated_attribute(
        "thresholdNormal", "threshold_normal"
    )
