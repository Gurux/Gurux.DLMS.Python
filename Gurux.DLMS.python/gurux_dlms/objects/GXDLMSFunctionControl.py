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
"""Public protocol APIs for GXDLMSFunctionControl; obsolete spellings remain compatible."""

from .._api_migration import (
    _api_slot,
    _api_value,
    _canonical_api,
    _deprecated_method,
    _deprecated_property,
    _migrated_attribute,
)


from .GXDLMSObject import GXDLMSObject
from .IGXDLMSBase import IGXDLMSBase
from ..internal._GXCommon import _GXCommon
from ..GXByteBuffer import GXByteBuffer
from ..enums import ObjectType, DataType, ErrorCode
from ..internal._GXLocalizer import _GXLocalizer


class GXDLMSFunctionControl(GXDLMSObject, IGXDLMSBase):
    """
    Online help:
        https://www.gurux.fi/Gurux.DLMS.Objects.GXDLMSFunctionControl
    """

    def __init__(self, ln="0.0.1.0.0.255", sn=0):
        """
        Constructor.

            Parameters:
                ln: Logical Name of the object.
                sn: Short Name of the object.
        """
        GXDLMSObject.__init__(self, ObjectType.FUNCTION_CONTROL, ln, sn)
        self.__activationStatus = []
        self.__functionList = []

    @property
    @_canonical_api("activationStatus", "activation_status", "instance", {}, "fget")
    def activation_status(self):
        """The current status of each functional block defined in the functions property."""
        return self.__activationStatus

    @activation_status.setter
    @_canonical_api("activationStatus", "activation_status", "instance", {}, "fset")
    def activation_status(self, value):
        """Execute the activation status operation using the supplied protocol state."""
        self.__activationStatus = value

    activationStatus = _deprecated_property(
        activation_status, "activationStatus", "activation_status"
    )

    @property
    @_canonical_api("functionList", "function_list", "instance", {}, "fget")
    def function_list(self):
        """List of modified functions."""
        return self.__functionList

    @function_list.setter
    @_canonical_api("functionList", "function_list", "instance", {}, "fset")
    def function_list(self, value):
        """Execute the function list operation using the supplied protocol state."""
        self.__functionList = value

    functionList = _deprecated_property(function_list, "functionList", "function_list")

    @classmethod
    def __functionStatusToByteArray(cls, functions):
        """
        Convert function states to byte array.

            Parameters:
                functions: Functions.

            Returns:
        """
        bb = GXByteBuffer()
        _api_value(bb, "set_uint8", "setUInt8")(DataType.ARRAY)
        _GXCommon.set_object_count(len(functions), bb)
        for k, v in functions:
            _api_value(bb, "set_uint8", "setUInt8")(DataType.STRUCTURE)
            _api_value(bb, "set_uint8", "setUInt8")(2)
            _api_value(bb, "set_uint8", "setUInt8")(DataType.OCTET_STRING)
            _GXCommon.set_object_count(len(k), bb)
            bb.set(k.encode())
            _api_value(bb, "set_uint8", "setUInt8")(DataType.BOOLEAN)
            _api_value(bb, "set_uint8", "setUInt8")((1 if v else 0))
        return bb.array()

    @classmethod
    def __functionStatusFromByteArray(cls, values):
        """
        Get function states from byte array.

            Parameters:
                values: Byte buffer.

            Returns:
                Function statuses.
        """
        functions = []
        if values:
            for it in values:
                functions.append((it[0].decode(), it[1]))
        return functions

    @classmethod
    def __functionListToByteArray(cls, functions):
        """
        Convert function list to byte array.

            Parameters:
                functions: Functions.

            Returns:
                Action bytes.
        """
        bb = GXByteBuffer()
        _api_value(bb, "set_uint8", "setUInt8")(DataType.ARRAY)
        _GXCommon.set_object_count(len(functions), bb)
        for k, v in functions:
            _api_value(bb, "set_uint8", "setUInt8")(DataType.STRUCTURE)
            _api_value(bb, "set_uint8", "setUInt8")(2)
            _api_value(bb, "set_uint8", "setUInt8")(DataType.OCTET_STRING)
            _GXCommon.set_object_count(len(k), bb)
            bb.set(str(k))
            _api_value(bb, "set_uint8", "setUInt8")(DataType.ARRAY)
            _GXCommon.set_object_count(len(v), bb)
            for obj in v:
                _api_value(bb, "set_uint8", "setUInt8")(DataType.STRUCTURE)
                _api_value(bb, "set_uint8", "setUInt8")(2)
                # Object type.
                _api_value(bb, "set_uint8", "setUInt8")(DataType.UINT16)
                _api_value(bb, "set_uint16", "setUInt16")(
                    _api_value(obj, "object_type", "objectType")
                )
                # LN
                _GXCommon.set_data(
                    None,
                    bb,
                    DataType.OCTET_STRING,
                    _GXCommon.logical_name_to_bytes(
                        _api_value(obj, "logical_name", "logicalName")
                    ),
                )
        return bb.array()

    @classmethod
    def __functionListFromByteArray(cls, values):
        """
        Convert function list to byte array.

            Parameters:
                functions: Functions.

            Returns:
                Action bytes.
        """
        # pylint: disable=import-outside-toplevel,unidiomatic-typecheck
        from .._GXObjectFactory import _GXObjectFactory

        functions = []
        if values:
            for it in values:
                fn = it[0].decode()
                objects = []
                for it2 in it[1]:
                    ot = ObjectType(it2[0])
                    obj = _GXObjectFactory.create_object(ot)
                    _api_slot(obj, "logical_name", "logicalName").value = (
                        _GXCommon.to_logical_name(it2[1])
                    )
                    objects.append(obj)
                functions.append((fn, objects))
        return functions

    def invoke(self, settings, e):
        # pylint: disable=import-outside-toplevel,unidiomatic-typecheck
        """Dispatch a COSEM method request and record unsupported access on the event."""
        from .._GXObjectFactory import _GXObjectFactory

        if e.index == 1:
            functions = self.__functionStatusFromByteArray(e.parameters)
            for k, v in functions:
                for pos in range(0, len(self.__activationStatus) - 1):
                    it = self.__activationStatus[pos]
                    if k == it:
                        it = v
        elif e.index == 2:
            fn = e.parameters[0].decode()
            objects = []
            for it2 in it[1]:
                obj = _GXObjectFactory.create_object(it2[0])
                _api_slot(obj, "logical_name", "logicalName").value = (
                    _GXCommon.to_logical_name(it2[1])
                )
                objects.append(obj)
            for it in self.__functionList:
                if it[0] == fn:
                    self.__functionList.remove(it)
            self.__functionList.append((fn, objects))
            self.__activationStatus.append((fn, True))
        elif e.index == 3:
            fn = e.parameters.decode()
            for it in self.__functionList:
                if it[0] == fn:
                    self.__functionList.remove(it)
            for it in self.__activationStatus:
                if it[0] == fn:
                    self.__activationStatus.remove(it)
        else:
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
        # LN is static and read only once.
        if all_ or not self.logical_name:
            attributes.append(1)
        # activation_status
        if all_ or self.can_read(2):
            attributes.append(2)
        # function_list
        if all_ or self.can_read(3):
            attributes.append(3)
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
        return 3

    getAttributeCount = _deprecated_method(
        get_attribute_count, "getAttributeCount", "get_attribute_count"
    )

    @_canonical_api("getMethodCount", "get_method_count", "instance", {}, "method")
    def get_method_count(self):
        """Return the number of methods supported by this object version."""
        return 3

    getMethodCount = _deprecated_method(
        get_method_count, "getMethodCount", "get_method_count"
    )

    @_canonical_api("getValue", "get_value", "instance", {}, "method")
    def get_value(self, settings, e):
        """Read the requested COSEM attribute and report invalid access in the event."""
        ret = None
        if e.index == 1:
            ret = _GXCommon.logical_name_to_bytes(self.logical_name)
        elif e.index == 2:
            ret = self.__functionStatusToByteArray(self.__activationStatus)
        elif e.index == 3:
            ret = self.__functionListToByteArray(self.__functionList)
        else:
            e.error = ErrorCode.READ_WRITE_DENIED
        return ret

    getValue = _deprecated_method(get_value, "getValue", "get_value")

    @_canonical_api("setValue", "set_value", "instance", {}, "method")
    def set_value(self, settings, e):
        """Assign a decoded COSEM attribute and report invalid access in the event."""
        if e.index == 1:
            self.logical_name = _GXCommon.to_logical_name(e.value)
        elif e.index == 2:
            self.__activationStatus = self.__functionStatusFromByteArray(e.value)
        elif e.index == 3:
            self.__functionList = self.__functionListFromByteArray(e.value)
        else:
            e.error = ErrorCode.READ_WRITE_DENIED

    setValue = _deprecated_method(set_value, "setValue", "set_value")

    @_canonical_api("getValues", "get_values", "instance", {}, "method")
    def get_values(self):
        """Return native COSEM attribute values in protocol index order."""
        return (self.logical_name, self.__activationStatus, self.__functionList)

    getValues = _deprecated_method(get_values, "getValues", "get_values")

    @_canonical_api(
        "setFunctionStatus", "set_function_status", "instance", {}, "method"
    )
    def set_function_status(self, client, functions):
        """Adjusts the value of the current credit amount attribute.

        Parameters:
            client: DLMS client.
            functions: Enabled or disabled functions.

        Returns:
            Action bytes."""
        return client.method(
            self, 1, self.__functionStatusToByteArray(functions), DataType.ARRAY
        )

    setFunctionStatus = _deprecated_method(
        set_function_status, "setFunctionStatus", "set_function_status"
    )

    @_canonical_api("addFunction", "add_function", "instance", {}, "method")
    def add_function(self, client, name, functions):
        """Adds a new function to the attribute function list.

        Parameters:
            client: DLMS client.
            functions: Added functions.

        Returns:
            Action bytes."""
        bb = GXByteBuffer()
        _api_value(bb, "set_uint8", "setUInt8")(DataType.STRUCTURE)
        _api_value(bb, "set_uint8", "setUInt8")(2)
        _api_value(bb, "set_uint8", "setUInt8")(DataType.OCTET_STRING)
        _GXCommon.set_object_count(len(name), bb)
        bb.set(name.encode())
        _api_value(bb, "set_uint8", "setUInt8")(DataType.ARRAY)
        _GXCommon.set_object_count(len(functions), bb)
        for it in functions:
            _api_value(bb, "set_uint8", "setUInt8")(DataType.STRUCTURE)
            _api_value(bb, "set_uint8", "setUInt8")(2)
            _GXCommon.set_data(
                None, bb, DataType.UINT16, _api_value(it, "object_type", "objectType")
            )
            _GXCommon.set_data(
                None,
                bb,
                DataType.OCTET_STRING,
                _GXCommon.logical_name_to_bytes(
                    _api_value(it, "logical_name", "logicalName")
                ),
            )
        return client.method(self, 2, bb.array(), DataType.ARRAY)

    addFunction = _deprecated_method(add_function, "addFunction", "add_function")

    @_canonical_api("removeFunction", "remove_function", "instance", {}, "method")
    def remove_function(self, client, name):
        """Removes a function from the attribute function list.

        Parameters:
            client: DLMS client.
            functions: Removed function name.

        Returns:
            Action bytes."""
        bb = GXByteBuffer()
        _api_value(bb, "set_uint8", "setUInt8")(DataType.OCTET_STRING)
        _GXCommon.set_object_count(len(name), bb)
        bb.set(name.encode())
        return client.method(self, 3, bb.array(), DataType.ARRAY)

    removeFunction = _deprecated_method(
        remove_function, "removeFunction", "remove_function"
    )

    @_canonical_api("getNames", "get_names", "instance", {}, "method")
    def get_names(self):
        """Return display labels in COSEM attribute-index order."""
        return (
            _GXLocalizer.gettext("Logical name"),
            _GXLocalizer.gettext("Activation status"),
            _GXLocalizer.gettext("Function list"),
        )

    getNames = _deprecated_method(get_names, "getNames", "get_names")

    @_canonical_api("getMethodNames", "get_method_names", "instance", {}, "method")
    def get_method_names(self):
        """Return display labels in COSEM method-index order."""
        return (
            _GXLocalizer.gettext("Set function status"),
            _GXLocalizer.gettext("Add function"),
            _GXLocalizer.gettext("Remove function"),
        )

    getMethodNames = _deprecated_method(
        get_method_names, "getMethodNames", "get_method_names"
    )

    @_canonical_api("getDataType", "get_data_type", "instance", {}, "method")
    def get_data_type(self, index):
        """Returns device data type of selected attribute index.

        Parameters:
            index: Attribute index of the object.

        Returns:
            Device data type of the object."""
        if index == 1:
            return DataType.OCTET_STRING
        if index in (2, 3):
            return DataType.ARRAY
        raise ValueError("GetDataType failed. Invalid attribute index.")

    getDataType = _deprecated_method(get_data_type, "getDataType", "get_data_type")

    def load(self, reader):
        # pylint: disable=import-outside-toplevel,unidiomatic-typecheck
        """Restore COSEM attributes from the supplied Gurux XML reader."""
        from .._GXObjectFactory import _GXObjectFactory

        if _api_value(reader, "is_start_element", "isStartElement")(
            "Activations", True
        ):
            self.__activationStatus.clear()
            while _api_value(reader, "is_start_element", "isStartElement")(
                "Item", True
            ):
                name = _api_value(
                    reader,
                    "read_element_content_as_string",
                    "readElementContentAsString",
                )("Name")
                status = (
                    _api_value(
                        reader, "read_element_content_as_int", "readElementContentAsInt"
                    )("Status")
                    != 0
                )
                self.__activationStatus.append((name, status))
            _api_value(reader, "read_end_element", "readEndElement")("Activations")
        if _api_value(reader, "is_start_element", "isStartElement")("Functions", True):
            self.function_list.clear()
            while _api_value(reader, "is_start_element", "isStartElement")(
                "Item", True
            ):
                name = _api_value(
                    reader,
                    "read_element_content_as_string",
                    "readElementContentAsString",
                )("Name")
                objects = []
                self.__functionList.append((name, objects))
                if _api_value(reader, "is_start_element", "isStartElement")(
                    "Objects", True
                ):
                    while _api_value(reader, "is_start_element", "isStartElement")(
                        "Object", True
                    ):
                        ot = ObjectType(
                            _api_value(
                                reader,
                                "read_element_content_as_int",
                                "readElementContentAsInt",
                            )("ObjectType")
                        )
                        ln = _api_value(
                            reader,
                            "read_element_content_as_string",
                            "readElementContentAsString",
                        )("LN")
                        obj = _GXObjectFactory.create_object(ot)
                        _api_slot(obj, "logical_name", "logicalName").value = ln
                        objects.append(obj)
                    _api_value(reader, "read_end_element", "readEndElement")("Objects")
            _api_value(reader, "read_end_element", "readEndElement")("Functions")

    def save(self, writer):
        """Write the current COSEM attributes to the supplied Gurux XML writer."""
        _api_value(writer, "write_start_element", "writeStartElement")("Activations")
        for k, v in self.__activationStatus:
            _api_value(writer, "write_start_element", "writeStartElement")("Item")
            _api_value(writer, "write_element_string", "writeElementString")("Name", k)
            _api_value(writer, "write_element_string", "writeElementString")(
                "Status", v
            )
            _api_value(writer, "write_end_element", "writeEndElement")()
        _api_value(writer, "write_end_element", "writeEndElement")()  # Activations

        _api_value(writer, "write_start_element", "writeStartElement")("Functions")
        for k, v in self.__functionList:
            _api_value(writer, "write_start_element", "writeStartElement")("Item")
            _api_value(writer, "write_element_string", "writeElementString")("Name", k)
            _api_value(writer, "write_start_element", "writeStartElement")("Objects")
            for obj in v:
                _api_value(writer, "write_start_element", "writeStartElement")("Object")
                _api_value(writer, "write_element_string", "writeElementString")(
                    "ObjectType", _api_value(obj, "object_type", "objectType")
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "LN", _api_value(obj, "logical_name", "logicalName")
                )
                _api_value(writer, "write_end_element", "writeEndElement")()  # Object
            _api_value(writer, "write_end_element", "writeEndElement")()  # Objects
            _api_value(writer, "write_end_element", "writeEndElement")()  # Item
        _api_value(writer, "write_end_element", "writeEndElement")()  # Functions

    logical_name, logicalName = _migrated_attribute("logicalName", "logical_name")
