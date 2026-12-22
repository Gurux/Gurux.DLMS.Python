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
"""Public protocol APIs for GXDLMSScriptTable; obsolete spellings remain compatible."""

from .._api_migration import (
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
from .GXDLMSScript import GXDLMSScript
from .GXDLMSScriptAction import GXDLMSScriptAction
from .enums import ScriptActionType
from ..internal._GXLocalizer import _GXLocalizer


# pylint: disable=too-many-instance-attributes
class GXDLMSScriptTable(GXDLMSObject, IGXDLMSBase):
    """
    Online help:
    http://www.gurux.fi/Gurux.DLMS.Objects.GXDLMSScriptTable
    """

    def __init__(self, ln=None, sn=0):
        """
        Constructor.

        ln : Logical Name of the object.
        sn : Short Name of the object.
        """
        super(GXDLMSScriptTable, self).__init__(ObjectType.SCRIPT_TABLE, ln, sn)
        self.scripts = []

    @_canonical_api("getValues", "get_values", "instance", {}, "method")
    def get_values(self):
        """Return native COSEM attribute values in protocol index order."""
        return [self.logical_name, self.scripts]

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
        #  Scripts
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
        return 1

    getMethodCount = _deprecated_method(
        get_method_count, "getMethodCount", "get_method_count"
    )

    @_canonical_api("getNames", "get_names", "instance", {}, "method")
    def get_names(self):
        """Return display labels in COSEM attribute-index order."""
        return (_GXLocalizer.gettext("Logical name"), _GXLocalizer.gettext("Scripts"))

    getNames = _deprecated_method(get_names, "getNames", "get_names")

    @_canonical_api("getMethodNames", "get_method_names", "instance", {}, "method")
    def get_method_names(self):
        """Return display labels in COSEM method-index order."""
        return (_GXLocalizer.gettext("Execute"),)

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

    #
    # Returns value of given attribute.
    #
    @_canonical_api("getValue", "get_value", "instance", {}, "method")
    def get_value(self, settings, e):
        """Read the requested COSEM attribute and report invalid access in the event."""
        if e.index == 1:
            return _GXCommon.logical_name_to_bytes(self.logical_name)
        if e.index == 2:
            cnt = len(self.scripts)
            data = GXByteBuffer()
            data.set_uint8(DataType.ARRAY)
            #  Add count
            _GXCommon.set_object_count(cnt, data)
            for it in self.scripts:
                data.set_uint8(DataType.STRUCTURE)
                #  Count
                data.set_uint8(2)
                #  Script_identifier:
                _GXCommon.set_data(settings, data, DataType.UINT16, it.id)
                data.set_uint8(DataType.ARRAY)
                #  Count
                data.set_uint8(len(it.actions))
                for a in it.actions:
                    data.set_uint8(DataType.STRUCTURE)
                    data.set_uint8(5)
                    #  service_id
                    _GXCommon.set_data(settings, data, DataType.ENUM, a.type_)
                    if not a.target:
                        #  class_id
                        _GXCommon.set_data(
                            settings,
                            data,
                            DataType.UINT16,
                            a.object_type,
                        )
                        #  logical_name
                        _GXCommon.set_data(
                            settings,
                            data,
                            DataType.OCTET_STRING,
                            _GXCommon.logical_name_to_bytes(a.logical_name),
                        )
                    else:
                        #  class_id
                        _GXCommon.set_data(
                            settings,
                            data,
                            DataType.UINT16,
                            a.target.object_type,
                        )
                        _GXCommon.set_data(
                            settings,
                            data,
                            DataType.OCTET_STRING,
                            _GXCommon.logical_name_to_bytes(a.target.logical_name),
                        )
                    _GXCommon.set_data(settings, data, DataType.INT8, a.index)
                    _GXCommon.set_data(
                        settings,
                        data,
                        a.parameter_data_type,
                        a.parameter,
                    )
            return data
        e.error = ErrorCode.READ_WRITE_DENIED
        return None

    getValue = _deprecated_method(get_value, "getValue", "get_value")

    @_canonical_api("setValue", "set_value", "instance", {}, "method")
    def set_value(self, settings, e):
        # pylint: disable=import-outside-toplevel,bad-option-value,too-many-nested-blocks,redefined-variable-type
        """Assign a decoded COSEM attribute and report invalid access in the event."""
        from .._GXObjectFactory import _GXObjectFactory

        if e.index == 1:
            self.logical_name = _GXCommon.to_logical_name(e.value)
        elif e.index == 2:
            self.scripts = []
            if isinstance(e.value, list) and e.value:
                if isinstance(e.value[0], list):
                    for item in e.value:
                        script = GXDLMSScript()
                        script.id = item[0]
                        self.scripts.append(script)
                        for arr in item[1]:
                            it = GXDLMSScriptAction()
                            it.type_ = arr[0]
                            ot = arr[1]
                            ln = _GXCommon.to_logical_name(arr[2])
                            t = settings.objects.find_by_ln(ot, ln)
                            if t is None:
                                t = _GXObjectFactory.create_object(ot)
                                t.logical_name = ln
                            it.target = t
                            it.index = arr[3]
                            it.parameter = arr[4]
                            it.parameter_data_type = _GXCommon.get_dlms_data_type(
                                it.parameter
                            )
                            script.actions.append(it)
                else:
                    script = GXDLMSScript()
                    script.id = e.value[0]
                    arr = e.value[1]
                    it = GXDLMSScriptAction()
                    it.type_ = arr[0]
                    ot = arr[1]
                    ln = _GXCommon.to_logical_name(arr[2])
                    t = settings.objects.find_by_ln(ot, ln)
                    if t is None:
                        t = _GXObjectFactory.create_object(ot)
                        t.logical_name = ln
                    it.target = t
                    it.index = arr[3]
                    it.parameter = arr[4]
                    script.actions.append(it)
        else:
            e.error = ErrorCode.READ_WRITE_DENIED

    setValue = _deprecated_method(set_value, "setValue", "set_value")

    def execute(self, client, script):
        if isinstance(script, GXDLMSScript):
            script = script.id
        return client.method(self, 1, script, DataType.UINT16)

    def load(self, reader):
        # pylint: disable=import-outside-toplevel
        """Restore COSEM attributes from the supplied Gurux XML reader."""
        from .._GXObjectFactory import _GXObjectFactory

        self.scripts = []
        if reader.is_start_element("Scripts", True):
            while reader.is_start_element("Script", True):
                it = GXDLMSScript()
                self.scripts.append(it)
                it.id = reader.read_element_content_as_int("ID")
                if reader.is_start_element("Actions", True):
                    while reader.is_start_element("Action", True):
                        a = GXDLMSScriptAction()
                        a.type_ = ScriptActionType(
                            reader.read_element_content_as_int("Type")
                        )
                        ot = ObjectType(
                            reader.read_element_content_as_int("ObjectType")
                        )
                        ln = reader.read_element_content_as_string("LN")
                        t = reader.objects.find_by_ln(ot, ln)
                        if t is None:
                            t = _GXObjectFactory.create_object(ot)
                            t.logical_name = ln
                        a.target = t
                        a.index = reader.read_element_content_as_int("Index")
                        a.parameter_data_type = reader.read_element_content_as_int(
                            "ParameterDataType"
                        )
                        a.parameter = reader.read_element_content_as_object(
                            "Parameter", None
                        )
                        it.actions.append(a)
                    reader.read_end_element("Actions")
            reader.read_end_element("Scripts")

    def save(self, writer):
        """Write the current COSEM attributes to the supplied Gurux XML writer."""
        if self.scripts:
            writer.write_start_element("Scripts")
            for it in self.scripts:
                writer.write_start_element("Script")
                writer.write_element_string("ID", it.id)
                writer.write_start_element("Actions")
                for a in it.actions:
                    writer.write_start_element("Action")
                    writer.write_element_string("Type", int(a.type_))
                    if a.target is None:
                        writer.write_element_string("ObjectType", int(ObjectType.NONE))
                        writer.write_element_string("LN", "0.0.0.0.0.0")
                        writer.write_element_string("Index", "0")
                        writer.write_element_string(
                            "ParameterDataType", int(DataType.NONE)
                        )
                        writer.write_element_object("Parameter", "")
                    else:
                        writer.write_element_string(
                            "ObjectType",
                            int(a.target.object_type),
                        )
                        writer.write_element_string("LN", a.target.logical_name)
                        writer.write_element_string("Index", a.index)
                        writer.write_element_string(
                            "ParameterDataType",
                            int(a.parameter_data_type),
                        )
                        writer.write_element_object("Parameter", a.parameter)
                    writer.write_end_element()
                writer.write_end_element()
                writer.write_end_element()
            writer.write_end_element()

    logical_name, logicalName = _migrated_attribute("logicalName", "logical_name")
