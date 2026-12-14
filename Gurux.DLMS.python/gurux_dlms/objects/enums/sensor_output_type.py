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
"""Protocol values for SensorOutputType from the Gurux .NET reference."""

from ...GXIntEnum import GXIntEnum


class SensorOutputType(GXIntEnum):
    """SensorOutputType values; member names follow the existing uppercase convention."""

    NOT_SPECIFIED = 0
    """Not Specified."""

    CURRENT4_TO20_MILLIAMPERE = 1
    """Current4To20Milliampere."""

    CURRENT0_TO20_MILLIAMPERE = 2
    """Current0To20Milliampere."""

    VOLTAGE0_TO5_VOLT = 3
    """Voltage0To5Volt."""

    VOLTAGE0_TO10_VOLT = 4
    """Voltage0To10Volt."""

    PT100 = 5
    """Pt100."""

    PT500 = 6
    """Pt500."""

    PT1000 = 7
    """Pt1000."""

    HART = 8
    """Hart."""

    MANUFACTURER_SPECIFIC = 128
    """Manufacturer Specific."""
