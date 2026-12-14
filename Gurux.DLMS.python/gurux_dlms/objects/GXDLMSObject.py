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
"""Public protocol APIs for GXDLMSObject; obsolete spellings remain compatible."""

from .._api_migration import (
    _api_slot,
    _api_value,
    _canonical_api,
    _deprecated_method,
    _migrated_attribute,
)


from abc import abstractmethod
from ..internal._GXCommon import _GXCommon
from ..manufacturersettings import GXAttributeCollection, GXDLMSAttributeSettings
from ..enums.DataType import DataType
from ..enums.AccessMode import AccessMode
from ..enums.MethodAccessMode import MethodAccessMode
from ..enums.AccessMode3 import AccessMode3
from ..enums.MethodAccessMode3 import MethodAccessMode3


#
# pylint: disable=too-many-public-methods,too-many-instance-attributes,useless-object-inheritance
class GXDLMSObject(object):
    #
    # Constructor,
    #
    """Protocol state and operations for GXDLMSObject."""

    def __init__(self, ot, ln=None, sn=0):
        # DLMS version number.
        """Initialize independent protocol state using the supplied configuration."""
        self.version = 0
        self.object_type = ot
        self.short_name = sn
        # Description of COSEM object.
        self.description = ""
        self.attributes = GXAttributeCollection()
        self.method_attributes = GXAttributeCollection()
        if ln:
            items = ln.split(".")
            if len(items) != 6:
                raise Exception("Invalid Logical Name.")
        # Logical Name of COSEM object.
        self.logical_name = ln
        self.read_times = dict()

    #
    # Validate logical name.
    # value: Logical Name.
    #
    @classmethod
    @_canonical_api(
        "validateLogicalName", "validate_logical_name", "class", {}, "method"
    )
    def validate_logical_name(cls, value):
        """Validate logical name."""
        _GXCommon.logical_name_to_bytes(value)

    validateLogicalName = _deprecated_method(
        validate_logical_name, "validateLogicalName", "validate_logical_name"
    )

    #
    # Is attribute read.  This can be used with static attributes to
    #      make meter
    # reading faster.
    #
    @_canonical_api("isRead", "is_read", "instance", {}, "method")
    def is_read(self, index):
        """Is attribute read.  This can be used with static attributes to make meter reading faster."""
        if not self.can_read(index):
            return True
        return not self.get_last_read_time(index)

    isRead = _deprecated_method(is_read, "isRead", "is_read")

    @_canonical_api("canRead", "can_read", "instance", {}, "method")
    def can_read(self, index):
        """Execute the can read operation using the supplied protocol state."""
        return int(self.get_access(index)) and int(AccessMode.READ) != 0

    canRead = _deprecated_method(can_read, "canRead", "can_read")

    #
    # Returns time when attribute was last time read.  -
    #
    # @param attributeIndex
    # Attribute index.
    # Is attribute read only.
    #
    @_canonical_api(
        "getLastReadTime",
        "get_last_read_time",
        "instance",
        {"attributeIndex": "attribute_index"},
        "method",
    )
    def get_last_read_time(self, attribute_index):
        """Returns time when attribute was last time read.  - Attribute index. Is attribute read only."""
        for k, v in self.read_times.items():
            if k == attribute_index:
                return v
        return None

    getLastReadTime = _deprecated_method(
        get_last_read_time, "getLastReadTime", "get_last_read_time"
    )

    #
    # Set time when attribute was last time read.
    # @param attributeIndex Attribute index.
    # @param tm Read time.
    #
    @_canonical_api(
        "setLastReadTime",
        "set_last_read_time",
        "instance",
        {"attributeIndex": "attribute_index"},
        "method",
    )
    def set_last_read_time(self, attribute_index, tm):
        """Set time when attribute was last time read."""
        self.read_times[attribute_index] = tm

    setLastReadTime = _deprecated_method(
        set_last_read_time, "setLastReadTime", "set_last_read_time"
    )

    #
    # Logical or Short Name of DLMS object.
    #
    def __str__(self):
        """Return the existing textual representation of this protocol value."""
        str_ = None
        if self.short_name != 0:
            str_ = str(self.short_name)
        else:
            str_ = self.logical_name
        if self.description:
            str_ += " " + self.description
        return str_

    #
    # Interface type of the COSEM object.
    #
    @_canonical_api("getObjectType", "get_object_type", "instance", {}, "method")
    def get_object_type(self):
        """Interface type of the COSEM object."""
        return self.object_type

    getObjectType = _deprecated_method(
        get_object_type, "getObjectType", "get_object_type"
    )

    #
    # The base name of the object, if using SN.  When using SN
    #      referencing,
    # retrieves the base name of the DLMS object.  When using LN
    #      referencing,
    # the value is 0.
    #
    # The base name of the object.
    #
    @_canonical_api("getShortName", "get_short_name", "instance", {}, "method")
    def get_short_name(self):
        """The base name of the object, if using SN.  When using SN referencing, retrieves the base name of the DLMS object.  When using LN referencing, the value is 0. The base name of the object."""
        return self.short_name

    getShortName = _deprecated_method(get_short_name, "getShortName", "get_short_name")

    @_canonical_api("getName", "get_name", "instance", {}, "method")
    def get_name(self):
        """Return the current name value."""
        if self.short_name != 0:
            return self.short_name
        return self.logical_name

    getName = _deprecated_method(get_name, "getName", "get_name")

    #
    # Logical or Short Name of DLMS object.
    #
    # Logical or Short Name of DLMS object
    #
    name = property(get_name)

    #
    # Object attribute collection.
    #
    @_canonical_api("getAttributes", "get_attributes", "instance", {}, "method")
    def get_attributes(self):
        """Object attribute collection."""
        return self.attributes

    getAttributes = _deprecated_method(
        get_attributes, "getAttributes", "get_attributes"
    )

    #
    # Object method attribute collection.
    #
    @_canonical_api(
        "getMethodAttributes", "get_method_attributes", "instance", {}, "method"
    )
    def get_method_attributes(self):
        """Object method attribute collection."""
        return self.method_attributes

    getMethodAttributes = _deprecated_method(
        get_method_attributes, "getMethodAttributes", "get_method_attributes"
    )

    #
    # Returns is attribute read only.  -
    #
    # @param index
    # Attribute index.
    # Is attribute read only.
    #
    @_canonical_api("getAccess", "get_access", "instance", {}, "method")
    def get_access(self, index):
        """Returns is attribute read only.  - Attribute index. Is attribute read only."""
        if index == 1:
            return AccessMode.READ
        att = self.attributes.find(index)
        if att is None:
            return AccessMode.READ_WRITE
        return att.access

    getAccess = _deprecated_method(get_access, "getAccess", "get_access")

    #
    # Set attribute access.
    #
    # @param index
    # Attribute index.
    # @param access
    # Attribute access.
    #
    @_canonical_api("setAccess", "set_access", "instance", {}, "method")
    def set_access(self, index, access):
        """Set attribute access. Attribute index. Attribute access."""
        att = self.attributes.find(index)
        if att is None:
            att = GXDLMSAttributeSettings(index)
            self.attributes.append(att)
        att.access = access

    setAccess = _deprecated_method(set_access, "setAccess", "set_access")

    #
    # Returns is attribute read only.  -
    #
    # @param index
    # Attribute index.
    # Is attribute read only.
    #
    @_canonical_api("getAccess3", "get_access3", "instance", {}, "method")
    def get_access3(self, index):
        """Returns is attribute read only.  - Attribute index. Is attribute read only."""
        if index == 1:
            return AccessMode3.READ
        att = self.attributes.find(index)
        if att is None:
            return AccessMode3.READ_WRITE
        return att.access3

    getAccess3 = _deprecated_method(get_access3, "getAccess3", "get_access3")

    #
    # Set attribute access.
    #
    # @param index
    # Attribute index.
    # @param access
    # Attribute access.
    #
    @_canonical_api("setAccess3", "set_access3", "instance", {}, "method")
    def set_access3(self, index, access):
        """Set attribute access. Attribute index. Attribute access."""
        att = self.attributes.find(index)
        if att is None:
            att = GXDLMSAttributeSettings(index)
            self.attributes.append(att)
        att.access3 = access

    setAccess3 = _deprecated_method(set_access3, "setAccess3", "set_access3")

    #
    # Returns amount of methods.
    #
    @_canonical_api("getMethodCount", "get_method_count", "instance", {}, "method")
    @abstractmethod
    def get_method_count(self):
        """Return the number of methods supported by this object version."""
        raise ValueError("getMethodCount")

    getMethodCount = _deprecated_method(
        get_method_count, "getMethodCount", "get_method_count"
    )

    #
    # Returns is Method attribute read only.
    #
    # @param index
    # Method Attribute index.
    # Is attribute read only.
    #
    @_canonical_api("getMethodAccess", "get_method_access", "instance", {}, "method")
    def get_method_access(self, index):
        """Returns is Method attribute read only. Method Attribute index. Is attribute read only."""
        att = self.get_method_attributes().find(index)
        if att:
            return _api_value(att, "method_access", "methodAccess")
        return MethodAccessMode.ACCESS

    getMethodAccess = _deprecated_method(
        get_method_access, "getMethodAccess", "get_method_access"
    )

    #
    # Set Method attribute access.
    #
    # @param index
    # Method index.
    # @param access
    # Method access mode.
    #
    @_canonical_api("setMethodAccess", "set_method_access", "instance", {}, "method")
    def set_method_access(self, index, access):
        """Set Method attribute access. Method index. Method access mode."""
        att = self.get_method_attributes().find(index)
        if att is None:
            att = GXDLMSAttributeSettings(index)
            self.method_attributes.append(att)
        _api_slot(att, "method_access", "methodAccess").value = access

    setMethodAccess = _deprecated_method(
        set_method_access, "setMethodAccess", "set_method_access"
    )

    #

    # Returns is Method attribute read only.
    #
    # @param index
    # Method Attribute index.
    # Is attribute read only.
    #
    @_canonical_api("getMethodAccess3", "get_method_access3", "instance", {}, "method")
    def get_method_access3(self, index):
        """Returns is Method attribute read only. Method Attribute index. Is attribute read only."""
        att = self.get_method_attributes().find(index)
        if att:
            return _api_value(att, "method_access3", "methodAccess3")
        return MethodAccessMode3.ACCESS

    getMethodAccess3 = _deprecated_method(
        get_method_access3, "getMethodAccess3", "get_method_access3"
    )

    #
    # Set Method attribute access.
    #
    # @param index
    # Method index.
    # @param access
    # Method access mode.
    #
    @_canonical_api("setMethodAccess3", "set_method_access3", "instance", {}, "method")
    def set_method_access3(self, index, access):
        """Set Method attribute access. Method index. Method access mode."""
        att = self.get_method_attributes().find(index)
        if att is None:
            att = GXDLMSAttributeSettings(index)
            self.method_attributes.append(att)
        _api_slot(att, "method_access3", "methodAccess3").value = access

    setMethodAccess3 = _deprecated_method(
        set_method_access3, "setMethodAccess3", "set_method_access3"
    )

    @_canonical_api("getDataType", "get_data_type", "instance", {}, "method")
    def get_data_type(self, index):
        """Return the DLMS wire type of the requested attribute or value."""
        att = self.attributes.find(index)
        if not att:
            return DataType.NONE
        return att.type_

    getDataType = _deprecated_method(get_data_type, "getDataType", "get_data_type")

    @_canonical_api("getUIDataType", "get_ui_data_type", "instance", {}, "method")
    def get_ui_data_type(self, index):
        """Return the display conversion type configured for an attribute."""
        att = self.attributes.find(index)
        if not att:
            return DataType.NONE
        return _api_value(att, "ui_type", "uiType")

    getUIDataType = _deprecated_method(
        get_ui_data_type, "getUIDataType", "get_ui_data_type"
    )

    #
    # Amount of attributes.
    #
    @_canonical_api(
        "getAttributeCount", "get_attribute_count", "instance", {}, "method"
    )
    @abstractmethod
    def get_attribute_count(self):
        """Return the number of attributes supported by this object version."""
        raise ValueError("getAttributeCount")

    getAttributeCount = _deprecated_method(
        get_attribute_count, "getAttributeCount", "get_attribute_count"
    )

    #
    # Object values as an array.
    #
    @_canonical_api("getValues", "get_values", "instance", {}, "method")
    @abstractmethod
    def get_values(self):
        """Return native COSEM attribute values in protocol index order."""
        raise ValueError("getValues")

    getValues = _deprecated_method(get_values, "getValues", "get_values")

    @_canonical_api("getValue", "get_value", "instance", {}, "method")
    @abstractmethod
    def get_value(self, settings, e):
        #
        # Get value.
        # settings: DLMS settings.
        # e: Value event parameters.
        #
        """Read the requested COSEM attribute and report invalid access in the event."""
        raise ValueError("getValue")

    getValue = _deprecated_method(get_value, "getValue", "get_value")

    @_canonical_api("setValue", "set_value", "instance", {}, "method")
    @abstractmethod
    def set_value(self, settings, e):
        #
        # Set value of given attribute.
        #
        # settings: DLMS settings.
        # e: event parameters.
        """Assign a decoded COSEM attribute and report invalid access in the event."""
        raise ValueError("setValue")

    setValue = _deprecated_method(set_value, "setValue", "set_value")

    #
    # Server calls this invokes method.
    # @param settings DLMS settings.
    # @param e Value event parameters.
    def invoke(self, settings, e):
        # pylint: disable=unused-argument
        raise ValueError("invoke")

    @_canonical_api("setDataType", "set_data_type", "instance", {}, "method")
    def set_data_type(self, index, type_):
        """Configure the DLMS wire type used to encode an attribute."""
        att = self.attributes.find(index)
        if att is None:
            att = GXDLMSAttributeSettings(index)
            self.attributes.append(att)
        att.type_ = type_

    setDataType = _deprecated_method(set_data_type, "setDataType", "set_data_type")

    @_canonical_api("setUIDataType", "set_ui_data_type", "instance", {}, "method")
    def set_ui_data_type(self, index, type_):
        """Configure the display conversion type used for an attribute."""
        att = self.attributes.find(index)
        if att is None:
            att = GXDLMSAttributeSettings(index)
            self.attributes.append(att)
        _api_slot(att, "ui_type", "uiType").value = type_

    setUIDataType = _deprecated_method(
        set_ui_data_type, "setUIDataType", "set_ui_data_type"
    )

    @_canonical_api(
        "setStatic", "set_static", "instance", {"isStatic": "is_static"}, "method"
    )
    def set_static(self, index, is_static):
        """Update the configured static value."""
        att = self.attributes.find(index)
        if att is None:
            att = GXDLMSAttributeSettings(index)
            self.attributes.append(att)
        att.static = is_static

    setStatic = _deprecated_method(set_static, "setStatic", "set_static")

    @_canonical_api("getStatic", "get_static", "instance", {}, "method")
    def get_static(self, index):
        """Return the current static value."""
        att = self.attributes.find(index)
        if att is None:
            att = GXDLMSAttributeSettings(index)
            self.attributes.append(att)
        return att.static

    getStatic = _deprecated_method(get_static, "getStatic", "get_static")

    @_canonical_api("getMethodNames", "get_method_names", "instance", {}, "method")
    def get_method_names(self):
        # The object doesn't have any methods.
        """Return display labels in COSEM method-index order."""
        pass

    getMethodNames = _deprecated_method(
        get_method_names, "getMethodNames", "get_method_names"
    )

    logical_name, logicalName = _migrated_attribute("logicalName", "logical_name")
    method_attributes, methodAttributes = _migrated_attribute(
        "methodAttributes", "method_attributes"
    )
    object_type, objectType = _migrated_attribute("objectType", "object_type")
    read_times, readTimes = _migrated_attribute("readTimes", "read_times")
    short_name, shortName = _migrated_attribute("shortName", "short_name")
