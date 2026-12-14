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
"""Typed fields for the GXWiSunTransmission COSEM structure."""

from ._cosem_support import _CosemStructure, _alias
from ..enums import DataType


class GXWiSunTransmission(_CosemStructure):
    """Mutable protocol record; fields follow the .NET reference wire order."""

    _FIELDS = (
        ("neighbour_id", "NeighbourId", DataType.OCTET_STRING),
        ("number_of_receptions", "NumberOfReceptions", DataType.UINT32),
        (
            "number_of_successful_transmissions",
            "NumberOfSuccessfulTransmissions",
            DataType.UINT32,
        ),
        (
            "number_of_failed_transmissions",
            "NumberOfFailedTransmissions",
            DataType.UINT32,
        ),
    )
    """Ordered field names, XML tags and AXDR type descriptors."""

    def __init__(self) -> None:
        """Initialize an independent record with the protocol defaults."""
        self.neighbour_id = bytearray()
        self.number_of_receptions = 0
        self.number_of_successful_transmissions = 0
        self.number_of_failed_transmissions = 0

    neighbourId = _alias("neighbour_id", "neighbourId")
    numberOfReceptions = _alias("number_of_receptions", "numberOfReceptions")
    numberOfSuccessfulTransmissions = _alias(
        "number_of_successful_transmissions", "numberOfSuccessfulTransmissions"
    )
    numberOfFailedTransmissions = _alias(
        "number_of_failed_transmissions", "numberOfFailedTransmissions"
    )
