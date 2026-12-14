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
"""Protocol values for WeeklyActivation from the Gurux .NET reference."""

from ...GXIntFlag import GXIntFlag


class WeeklyActivation(GXIntFlag):
    """WeeklyActivation values; member names follow the existing uppercase convention."""

    JANUARY1 = 0
    """January1."""

    JANUARY6 = 1
    """January6."""

    EASTER_MONDAY = 2
    """Easter Monday."""

    APRIL25 = 3
    """April25."""

    MAY1 = 4
    """May1."""

    JUNE2 = 5
    """June2."""

    AUGUST15 = 6
    """August15."""

    NOVEMBER1 = 7
    """November1."""

    DECEMBER8 = 8
    """December8."""

    DECEMBER25 = 9
    """December25."""

    DECEMBER26 = 10
    """December26."""
