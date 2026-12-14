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
"""Typed fields for the GXDLMSLlcReplyStatus COSEM structure."""

from ._cosem_support import _CosemStructure, _alias
from ..enums import DataType


class GXDLMSLlcReplyStatus(_CosemStructure):
    """Mutable protocol record; fields follow the .NET reference wire order."""

    _FIELDS = (
        ("l_sap_selector", "LSapSelector", DataType.UINT8),
        ("length_of_waiting_l_sdu", "LengthOfWaitingLSdu", DataType.UINT8),
    )
    """Ordered field names, XML tags and AXDR type descriptors."""

    def __init__(self) -> None:
        """Initialize an independent record with the protocol defaults."""
        self.l_sap_selector = 0
        self.length_of_waiting_l_sdu = 0

    lSapSelector = _alias("l_sap_selector", "lSapSelector")
    lengthOfWaitingLSdu = _alias("length_of_waiting_l_sdu", "lengthOfWaitingLSdu")
