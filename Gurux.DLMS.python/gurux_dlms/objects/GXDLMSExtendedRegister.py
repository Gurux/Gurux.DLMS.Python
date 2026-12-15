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
"""Public protocol APIs for GXDLMSExtendedRegister; obsolete spellings remain compatible."""

import math
import datetime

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
from ..GXDateTime import GXDateTime
from ..enums import ObjectType, DataType, Unit
from .GXDLMSRegister import GXDLMSRegister
from ..internal._GXLocalizer import _GXLocalizer


# pylint: disable=too-many-instance-attributes
class GXDLMSExtendedRegister(GXDLMSRegister, IGXDLMSBase):
    """
    Online help:
    http://www.gurux.fi/Gurux.DLMS.Objects.GXDLMSExtendedRegister
    """

    def __init__(self, ln=None, sn=0):
        """
        Constructor.

        ln : Logical Name of the object.
        sn : Short Name of the object.
        """
        # pylint: disable=non-parent-init-called, super-init-not-called
        GXDLMSObject.__init__(self, ObjectType.EXTENDED_REGISTER, ln, sn)
        self.value = None
        self.scaler = 1
        self.unit = Unit.NONE
        self.status = None
        self.capture_time = GXDateTime(__import__("datetime").datetime(1970,1,1))

    @_canonical_api("getUIDataType", "get_ui_data_type", "instance", {}, "method")
    def get_ui_data_type(self, index):
        """Return the display conversion type configured for an attribute."""
        if index == 5:
            return DataType.DATETIME
        # pylint: disable=super-with-arguments
        return super(GXDLMSExtendedRegister, self).get_ui_data_type(index)

    getUIDataType = _deprecated_method(
        get_ui_data_type, "getUIDataType", "get_ui_data_type"
    )

    @_canonical_api("getValues", "get_values", "instance", {}, "method")
    def get_values(self):
        """Return native COSEM attribute values in protocol index order."""
        return [
            self.logical_name,
            self.value,
            [self.scaler, self.unit],
            self.status,
            self.capture_time,
        ]

    getValues = _deprecated_method(get_values, "getValues", "get_values")

    def reset(self, client):
        """Reset value."""
        return client.method(self, 1, 0, DataType.INT8)

    def invoke(self, settings, e):
        #  Resets the value to the default value.
        #  The default value is an instance specific constant.
        """Dispatch a COSEM method request and record unsupported access on the event."""
        if e.index == 1:
            self.value = None
            self.capture_time = datetime.datetime.now()
        else:
            e.error = ErrorCode.READ_WRITE_DENIED

    #
    #      Returns collection of attributes to read.  If attribute is static
    #      and
    #      already read or device is returned HW error it is not returned.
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
        #  ScalerUnit
        if all_ or not self.is_read(3):
            attributes.append(3)
        #  Value
        if all_ or self.can_read(2):
            attributes.append(2)
        #  Status
        if all_ or self.can_read(4):
            attributes.append(4)
        #  CaptureTime
        if all_ or self.can_read(5):
            attributes.append(5)
        return attributes

    getAttributeIndexToRead = _deprecated_method(
        get_attribute_index_to_read,
        "getAttributeIndexToRead",
        "get_attribute_index_to_read",
    )

    #
    #      Returns amount of attributes.
    #
    @_canonical_api(
        "getAttributeCount", "get_attribute_count", "instance", {}, "method"
    )
    def get_attribute_count(self):
        """Return the number of attributes supported by this object version."""
        return 5

    getAttributeCount = _deprecated_method(
        get_attribute_count, "getAttributeCount", "get_attribute_count"
    )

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
            _GXLocalizer.gettext("Value"),
            _GXLocalizer.gettext("Scaler and unit"),
            _GXLocalizer.gettext("Status"),
            _GXLocalizer.gettext("Capture time"),
        )

    getNames = _deprecated_method(get_names, "getNames", "get_names")

    @_canonical_api("getDataType", "get_data_type", "instance", {}, "method")
    def get_data_type(self, index):
        # pylint: disable=super-with-arguments
        """Return the DLMS wire type of the requested attribute or value."""
        if index == 1:
            ret = DataType.OCTET_STRING
        elif index == 2:
            ret = super(GXDLMSExtendedRegister, self).get_data_type(index)
        elif index == 3:
            ret = DataType.ARRAY
        elif index == 4:
            ret = super(GXDLMSRegister, self).get_data_type(index)
        elif index == 5:
            ret = DataType.OCTET_STRING
        else:
            raise ValueError("getDataType failed. Invalid attribute index.")
        return ret

    getDataType = _deprecated_method(get_data_type, "getDataType", "get_data_type")

    #
    #      Returns value of given attribute.
    #
    @_canonical_api("getValue", "get_value", "instance", {}, "method")
    def get_value(self, settings, e):
        """Read the requested COSEM attribute and report invalid access in the event."""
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
        if e.index == 4:
            return self.status
        if e.index == 5:
            return self.capture_time
        e.error = ErrorCode.READ_WRITE_DENIED
        return None

    getValue = _deprecated_method(get_value, "getValue", "get_value")

    #
    #      Set value of given attribute.
    #
    @_canonical_api("setValue", "set_value", "instance", {}, "method")
    def set_value(self, settings, e):
        # pylint: disable=broad-except
        """Assign a decoded COSEM attribute and report invalid access in the event."""
        if e.index == 1:
            self.logical_name = _GXCommon.to_logical_name(e.value)
        elif e.index == 2:
            if self.scaler != 1 and e.value:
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
                self.scaler = 0
                self.unit = Unit.NONE
            else:
                if not e.value:
                    self.scaler = 0
                    self.unit = Unit.NONE
                else:
                    self.scaler = math.pow(10, e.value[0])
                    self.unit = Unit(e.value[1])
        elif e.index == 4:
            self.status = e.value
        elif e.index == 5:
            if e.value is None:
                self.capture_time = GXDateTime()
            else:
                if isinstance(e.value, bytearray):
                    self.capture_time = _GXCommon.change_type(
                        settings, e.value, DataType.DATETIME
                    )
                else:
                    self.capture_time = e.value
        else:
            e.error = ErrorCode.READ_WRITE_DENIED

    setValue = _deprecated_method(set_value, "setValue", "set_value")

    def load(self, reader):
        """Restore COSEM attributes from the supplied Gurux XML reader."""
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
        self.status = _api_value(
            reader, "read_element_content_as_object", "readElementContentAsObject"
        )("Status", None, self, 4)
        self.capture_time = _api_value(
            reader, "read_element_content_as_date_time", "readElementContentAsDateTime"
        )("CaptureTime")

    def save(self, writer):
        """Write the current COSEM attributes to the supplied Gurux XML writer."""
        _api_value(writer, "write_element_string", "writeElementString")(
            "Unit", int(self.unit)
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "Scaler", self.scaler, 1
        )
        _api_value(writer, "write_element_object", "writeElementObject")(
            "Value", self.value, self.get_data_type(2), self.get_ui_data_type(2)
        )
        _api_value(writer, "write_element_object", "writeElementObject")(
            "Status", self.status, self.get_data_type(4), self.get_ui_data_type(4)
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "CaptureTime", self.capture_time
        )

    capture_time, captureTime = _migrated_attribute("captureTime", "capture_time")
    logical_name, logicalName = _migrated_attribute("logicalName", "logical_name")
