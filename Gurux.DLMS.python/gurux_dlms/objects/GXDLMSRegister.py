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
"""Public protocol APIs for GXDLMSRegister; obsolete spellings remain compatible."""

import math

from .._api_migration import (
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
from ..enums import ObjectType, DataType, Unit
from ..internal._GXLocalizer import _GXLocalizer


# pylint: disable=too-many-instance-attributes
class GXDLMSRegister(GXDLMSObject, IGXDLMSBase):
    """
    Represents a COSEM Register object that holds a value with an associated scaler and unit, as defined by the
    DLMS/COSEM standard.


    The GXDLMSRegister class provides access to the value, scaler, and unit attributes of a COSEM
    Register object. It supports reading and writing the register value, as well as resetting it to its default
    state. This class is typically used in DLMS/COSEM client and server implementations to interact with
    register-type data points.
    """

    def __init__(self, ln=None, sn=0):
        """
        Constructor.

        ln : Logical Name of the object.
        sn : Short Name of the object.
        """
        # pylint: disable=super-with-arguments
        super(GXDLMSRegister, self).__init__(ObjectType.REGISTER, ln, sn)
        self.value = None
        self.scaler = 1
        self.unit = Unit.NONE

    def reset(self, client):
        """Reset value."""
        return client.method(self, 1, 0, DataType.INT8)

    @_canonical_api("getValues", "get_values", "instance", {}, "method")
    def get_values(self):
        """Return native COSEM attribute values in protocol index order."""
        return [self.logical_name, self.value, [self.scaler, self.unit]]

    getValues = _deprecated_method(get_values, "getValues", "get_values")

    def invoke(self, settings, e):
        """See IGXDLMSBase.invoke."""
        #  Resets the value to the default value.
        #  The default value is an instance specific constant.
        if e.index == 1:
            self.value = None
        else:
            e.error = ErrorCode.READ_WRITE_DENIED

    @_canonical_api("isRead", "is_read", "instance", {}, "method")
    def is_read(self, index):
        """See IGXDLMSBase.isRead."""
        if index == 3:
            return self.unit != 0
        # pylint: disable=super-with-arguments
        return super(GXDLMSRegister, self).is_read(index)

    isRead = _deprecated_method(is_read, "isRead", "is_read")

    @_canonical_api(
        "getAttributeIndexToRead",
        "get_attribute_index_to_read",
        "instance",
        {},
        "method",
    )
    def get_attribute_index_to_read(self, all_):
        """See IGXDLMSBase.getAttributeIndexToRead."""
        attributes = []
        #  LN is static and read only once.
        if all_ or not self.logical_name:
            attributes.append(1)
        #  ScalerUnit
        if all_ or not self.is_read(3):
            attributes.append(3)
        #  Value
        if all_ or self.can_read(2):
            attributes.append(2)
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
        """See IGXDLMSBase.getAttributeCount."""
        return 3

    getAttributeCount = _deprecated_method(
        get_attribute_count, "getAttributeCount", "get_attribute_count"
    )

    @_canonical_api("getMethodCount", "get_method_count", "instance", {}, "method")
    def get_method_count(self):
        """See IGXDLMSBase.getMethodCount."""
        return 1

    getMethodCount = _deprecated_method(
        get_method_count, "getMethodCount", "get_method_count"
    )

    @_canonical_api("getNames", "get_names", "instance", {}, "method")
    def get_names(self):
        """See IGXDLMSBase.getNames."""
        return (
            _GXLocalizer.gettext("Logical name"),
            _GXLocalizer.gettext("Value"),
            _GXLocalizer.gettext("Scaler and unit"),
        )

    getNames = _deprecated_method(get_names, "getNames", "get_names")

    @_canonical_api("getMethodNames", "get_method_names", "instance", {}, "method")
    def get_method_names(self):
        """See IGXDLMSBase.getMethodNames."""
        return (_GXLocalizer.gettext("Reset"),)

    getMethodNames = _deprecated_method(
        get_method_names, "getMethodNames", "get_method_names"
    )

    @_canonical_api("getDataType", "get_data_type", "instance", {}, "method")
    def get_data_type(self, index):
        """See IGXDLMSBase.getDataType."""
        # pylint: disable=super-with-arguments
        if index == 1:
            return DataType.OCTET_STRING
        if index == 2:
            dt = super(GXDLMSRegister, self).get_data_type(index)
            if dt == DataType.NONE:
                dt = _GXCommon.get_dlms_data_type(self.value)
            return dt
        if index == 3:
            return DataType.STRUCTURE
        raise ValueError("getDataType failed. Invalid attribute index.")

    getDataType = _deprecated_method(get_data_type, "getDataType", "get_data_type")

    #
    # Returns value of given attribute.
    #
    @_canonical_api("getValue", "get_value", "instance", {}, "method")
    def get_value(self, settings, e):
        """See IGXDLMSBase.getValue."""
        if e.index == 1:
            return _GXCommon.logical_name_to_bytes(self.logical_name)
        if e.index == 2:
            return self.value
        if e.index == 3:
            data = GXByteBuffer()
            _api_value(data, "set_uint8", "setUInt8")(DataType.STRUCTURE)
            _api_value(data, "set_uint8", "setUInt8")(2)
            _GXCommon.set_data(
                settings, data, DataType.INT8, math.floor(math.log(self.scaler, 10))
            )
            _GXCommon.set_data(settings, data, DataType.ENUM, int(self.unit))
            return data.array()
        e.error = ErrorCode.READ_WRITE_DENIED
        return None

    getValue = _deprecated_method(get_value, "getValue", "get_value")

    # pylint: disable=broad-except
    @_canonical_api("setValue", "set_value", "instance", {}, "method")
    def set_value(self, settings, e):
        """See IGXDLMSBase.setValue."""
        if e.index == 1:
            self.logical_name = _GXCommon.to_logical_name(e.value)
        elif e.index == 2:
            if self.scaler != 1 and e.value is not None:
                try:
                    if _api_value(settings, "is_server", "isServer"):
                        self.value = e.value
                    else:
                        self.value = e.value * self.scaler
                except Exception:
                    #  Sometimes scaler is set for wrong Object type.
                    self.value = e.value
            else:
                self.value = e.value
        elif e.index == 3:
            #  Set default values.
            if not e.value:
                self.scaler = 1
                self.unit = Unit.NONE
            else:
                self.scaler = math.pow(10, e.value[0])
                self.unit = Unit(e.value[1])
        else:
            e.error = ErrorCode.READ_WRITE_DENIED

    setValue = _deprecated_method(set_value, "setValue", "set_value")

    def load(self, reader):
        """See IGXDLMSBase.load."""
        self.unit = Unit(
            _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )("Unit", 0)
        )
        self.scaler = _api_value(
            reader, "read_element_content_as_double", "readElementContentAsDouble"
        )("Scaler", 1)
        self.value = _api_value(
            reader, "read_element_content_as_object", "readElementContentAsObject"
        )("Value", None, self, 2)

    def save(self, writer):
        """See IGXDLMSBase.save."""
        _api_value(writer, "write_element_string", "writeElementString")(
            "Unit", int(self.unit)
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "Scaler", self.scaler, 1
        )
        _api_value(writer, "write_element_object", "writeElementObject")(
            "Value", self.value, self.get_data_type(2), self.get_ui_data_type(2)
        )

    logical_name, logicalName = _migrated_attribute("logicalName", "logical_name")
