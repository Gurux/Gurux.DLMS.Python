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
"""Protocol values for MBusDeviceType from the Gurux .NET reference."""

from ...GXIntEnum import GXIntEnum


class MBusDeviceType(GXIntEnum):
    """MBusDeviceType values; member names follow the existing uppercase convention."""

    OTHER = 0
    """Other."""

    OIL = 1
    """Oil."""

    ELECTRICITY = 2
    """Electricity."""

    GAS = 3
    """Gas."""

    HEAT = 4
    """Heat."""

    STEAM = 5
    """Steam."""

    HOT_WATER = 6
    """Hot Water."""

    WATER = 7
    """Water."""

    HEAT_COST_ALLOCATOR = 8
    """Heat Cost Allocator."""

    RESERVED = 9
    """Reserved."""

    GAS_MODE2 = 10
    """Gas Mode2."""

    HEAT_MODE2 = 11
    """Heat Mode2."""

    HOT_WATER_MODE2 = 12
    """Hot Water Mode2."""

    WATER_MODE2 = 13
    """Water Mode2."""

    HEAT_COST_ALLOCATOR_MODE2 = 14
    """Heat Cost Allocator Mode2."""

    RESERVED2 = 15
    """Reserved2."""
