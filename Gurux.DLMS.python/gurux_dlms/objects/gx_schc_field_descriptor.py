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
"""Typed fields for the GXSchcFieldDescriptor COSEM structure."""

from ._cosem_support import _CosemStructure, _alias
from ..enums import DataType


class GXSchcFieldDescriptor(_CosemStructure):
    """Mutable protocol record; fields follow the .NET reference wire order."""

    _FIELDS = (
        ("field_id", "FieldId", DataType.ENUM),
        ("field_length", "FieldLength", DataType.UINT8),
        ("field_position", "FieldPosition", DataType.UINT8),
        ("direction_indicator", "DirectionIndicator", DataType.ENUM),
        ("target_value", "TargetValue", DataType.NONE),
        ("matching_operator", "MatchingOperator", DataType.ENUM),
        (
            "compression_decompression_action",
            "CompressionDecompressionAction",
            DataType.ENUM,
        ),
    )
    """Ordered field names, XML tags and AXDR type descriptors."""

    def __init__(self) -> None:
        """Initialize an independent record with the protocol defaults."""
        self.field_id = 0
        self.field_length = 0
        self.field_position = 0
        self.direction_indicator = 0
        self.target_value = None
        self.matching_operator = 0
        self.compression_decompression_action = 0

    fieldId = _alias("field_id", "fieldId")
    fieldLength = _alias("field_length", "fieldLength")
    fieldPosition = _alias("field_position", "fieldPosition")
    directionIndicator = _alias("direction_indicator", "directionIndicator")
    targetValue = _alias("target_value", "targetValue")
    matchingOperator = _alias("matching_operator", "matchingOperator")
    compressionDecompressionAction = _alias(
        "compression_decompression_action", "compressionDecompressionAction"
    )
