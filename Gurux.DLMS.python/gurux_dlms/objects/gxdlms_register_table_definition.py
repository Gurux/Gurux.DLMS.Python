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
"""Typed fields for the GXDLMSRegisterTableDefinition COSEM structure."""

from ..internal._GXLocalizer import _GXLocalizer

from ._cosem_support import _CosemStructure, _alias
from ..enums import DataType


class GXDLMSRegisterTableDefinition(_CosemStructure):
    """Mutable protocol record; fields follow the .NET reference wire order."""

    _FIELDS = (
        ("class_id", "ClassId", DataType.UINT16),
        ("logical_name", "LogicalName", "logical_name"),
        ("group_e_values", "GroupEValues", ("array", DataType.UINT8)),
        ("attribute_index", "AttributeIndex", DataType.INT8),
    )
    """Ordered field names, XML tags and AXDR type descriptors."""

    def __init__(self) -> None:
        """Initialize an independent record with the protocol defaults."""
        self.class_id = 3
        self.logical_name = "0.0.0.0.255.255"
        self.group_e_values = bytearray(0)
        self.attribute_index = 2

    classId = _alias("class_id", "classId")
    logicalName = _alias("logical_name", "logicalName")
    groupEValues = _alias("group_e_values", "groupEValues")
    attributeIndex = _alias("attribute_index", "attributeIndex")

    def validate(self) -> None:
        """Require a positive class ID, group E wildcard and nonnegative index."""
        from ._cosem_support import _convert

        logical_name = _convert("logical_name", self.logical_name)
        if (
            logical_name.split(".")[4] != "255"
            or not 1 <= self.class_id <= 65535
            or not 0 <= self.attribute_index <= 127
            or self.group_e_values is None
        ):
            raise ValueError(
                _GXLocalizer.gettext("Invalid register-table cell definition.")
            )
        _convert(("array", DataType.UINT8), list(self.group_e_values))

    @classmethod
    def from_value(cls, value, settings=None):
        """Decode and validate a four-field cell definition."""
        record = super(GXDLMSRegisterTableDefinition, cls).from_value(value, settings)
        record.validate()
        return record
