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
"""Italian tariff plan holiday masks (UNI/TS 11291-11-2:2017, Table I.4)."""

from ...GXIntFlag import GXIntFlag


class WeeklyActivation(GXIntFlag):
    """Recurring holidays in the 16-bit weekly activation field."""

    NONE = 0
    JANUARY1 = 1 << 0
    JANUARY6 = 1 << 1
    EASTER_MONDAY = 1 << 2
    APRIL25 = 1 << 3
    MAY1 = 1 << 4
    JUNE2 = 1 << 5
    AUGUST15 = 1 << 6
    NOVEMBER1 = 1 << 7
    DECEMBER8 = 1 << 8
    DECEMBER25 = 1 << 9
    DECEMBER26 = 1 << 10
