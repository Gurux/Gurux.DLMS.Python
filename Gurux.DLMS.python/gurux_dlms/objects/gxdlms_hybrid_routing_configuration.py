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
"""Typed fields for the GXDLMSHybridRoutingConfiguration COSEM structure."""

from ._cosem_support import _CosemStructure, _alias
from ..enums import DataType


class GXDLMSHybridRoutingConfiguration(_CosemStructure):
    """Mutable protocol record; fields follow the .NET reference wire order."""

    _FIELDS = (
        ("kq", "Kq", DataType.UINT8),
        ("kh", "Kh", DataType.UINT8),
        ("krt", "Krt", DataType.UINT8),
        ("kdc", "Kdc", DataType.UINT8),
    )
    """Ordered field names, XML tags and AXDR type descriptors."""

    def __init__(self) -> None:
        """Initialize an independent record with the protocol defaults."""
        self.kq = 10
        self.kh = 4
        self.krt = 0
        self.kdc = 10
