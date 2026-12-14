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
"""Typed fields for the GXLoRaWanDeviceOperation COSEM structure."""

from ._cosem_support import _CosemStructure, _alias
from ..enums import DataType


class GXLoRaWanDeviceOperation(_CosemStructure):
    """Mutable protocol record; fields follow the .NET reference wire order."""

    _FIELDS = (
        ("total_join_request_counter", "TotalJoinRequestCounter", DataType.UINT16),
        ("time_since_last_join_request", "TimeSinceLastJoinRequest", DataType.UINT16),
        ("time_since_last_join_accept", "TimeSinceLastJoinAccept", DataType.UINT16),
    )
    """Ordered field names, XML tags and AXDR type descriptors."""

    def __init__(self) -> None:
        """Initialize an independent record with the protocol defaults."""
        self.total_join_request_counter = 0
        self.time_since_last_join_request = 0
        self.time_since_last_join_accept = 0

    totalJoinRequestCounter = _alias(
        "total_join_request_counter", "totalJoinRequestCounter"
    )
    timeSinceLastJoinRequest = _alias(
        "time_since_last_join_request", "timeSinceLastJoinRequest"
    )
    timeSinceLastJoinAccept = _alias(
        "time_since_last_join_accept", "timeSinceLastJoinAccept"
    )
