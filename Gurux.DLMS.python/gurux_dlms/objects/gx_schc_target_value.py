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
"""Explicit DLMS CHOICE alternatives for SCHC compression target values."""

from ..enums import DataType
from ._cosem_support import _alias


# pylint: disable=too-few-public-methods
class GXSchcTargetValue:
    """Retain wire tags that share a Python representation.

    Ordinary values infer their DLMS type from the project's numeric wrappers,
    GXArray and GXStructure. Use this record for UTF-8 strings, BCD values and
    already encoded compact arrays, whose tags otherwise cannot be inferred.
    """

    def __init__(self, dlms_type: DataType = DataType.NONE, value=None) -> None:
        """Store the chosen type and value without encoding or transport I/O.

        Args:
            dlms_type: Explicit DLMS data type for the target alternative.
            value: Value to encode, or complete AXDR bytes for COMPACT_ARRAY.
        """
        self.dlms_type = DataType(dlms_type)
        self.value = value

    type = _alias("dlms_type", "type")
