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
"""Public protocol APIs for GXDLMSData; obsolete spellings remain compatible."""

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
from ..enums import ObjectType, DataType
from ..internal._GXLocalizer import _GXLocalizer


# pylint: disable=too-many-instance-attributes
class GXDLMSData(GXDLMSObject, IGXDLMSBase):
    """
    Represents a COSEM Data object that holds a value and provides access to its logical name and data attributes.


    The GXDLMSData class is used to model a COSEM Data object as defined in the DLMS/COSEM
    specification. It allows reading and writing of the data value and supports both logical name (LN) and short
    name (SN) referencing. This class is typically used in DLMS/COSEM server or client implementations to represent
    simple data points, such as configuration parameters or measurement values.


    Online help:
    http://www.gurux.fi/Gurux.DLMS.Objects.GXDLMSData
    """

    def __init__(self, ln=None, sn=0):
        """
        Constructor.

        ln : Logical Name of the object.
        sn : Short Name of the object.
        """
        GXDLMSObject.__init__(self, ObjectType.DATA, ln, sn)
        self.value = None

    @_canonical_api("getValues", "get_values", "instance", {}, "method")
    def get_values(self):
        """Return native COSEM attribute values in protocol index order."""
        return [self.logical_name, self.value]

    getValues = _deprecated_method(get_values, "getValues", "get_values")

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
        # LN is static and read only once.
        if all_ or not self.logical_name:
            attributes.append(1)
        # Value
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
        return 2

    getAttributeCount = _deprecated_method(
        get_attribute_count, "getAttributeCount", "get_attribute_count"
    )

    @_canonical_api("getMethodCount", "get_method_count", "instance", {}, "method")
    def get_method_count(self):
        """See IGXDLMSBase.getMethodCount."""
        return 0

    getMethodCount = _deprecated_method(
        get_method_count, "getMethodCount", "get_method_count"
    )

    @_canonical_api("getNames", "get_names", "instance", {}, "method")
    def get_names(self):
        """See IGXDLMSBase.getNames."""
        return (_GXLocalizer.gettext("Logical name"), _GXLocalizer.gettext("Value"))

    getNames = _deprecated_method(get_names, "getNames", "get_names")

    @_canonical_api("getDataType", "get_data_type", "instance", {}, "method")
    def get_data_type(self, index):
        """See IGXDLMSBase.getDataType."""
        if index == 1:
            dt = DataType.OCTET_STRING
        elif index == 2:
            # pylint: disable=super-with-arguments
            dt = super(GXDLMSData, self).get_data_type(index)
            if dt == DataType.NONE:
                dt = _GXCommon.get_dlms_data_type(self.value)
        else:
            raise ValueError("getDataType failed. Invalid attribute index.")
        return dt

    getDataType = _deprecated_method(get_data_type, "getDataType", "get_data_type")

    @_canonical_api("getValue", "get_value", "instance", {}, "method")
    def get_value(self, settings, e):
        """See IGXDLMSBase.getValue."""
        if e.index == 1:
            ret = _GXCommon.logical_name_to_bytes(self.logical_name)
        elif e.index == 2:
            ret = self.value
        else:
            e.error = ErrorCode.READ_WRITE_DENIED
            ret = None
        return ret

    getValue = _deprecated_method(get_value, "getValue", "get_value")

    @_canonical_api("setValue", "set_value", "instance", {}, "method")
    def set_value(self, settings, e):
        """See IGXDLMSBase.setValue."""
        if e.index == 1:
            self.logical_name = _GXCommon.to_logical_name(e.value)
        elif e.index == 2:
            self.value = e.value
        else:
            e.error = ErrorCode.READ_WRITE_DENIED

    setValue = _deprecated_method(set_value, "setValue", "set_value")

    def load(self, reader):
        """See IGXDLMSBase.load."""
        self.value = _api_value(
            reader, "read_element_content_as_object", "readElementContentAsObject"
        )("Value", None, self, 2)

    def save(self, writer):
        """See IGXDLMSBase.save."""
        _api_value(writer, "write_element_object", "writeElementObject")(
            "Value", self.value, self.get_data_type(2), self.get_ui_data_type(2)
        )

    logical_name, logicalName = _migrated_attribute("logicalName", "logical_name")
