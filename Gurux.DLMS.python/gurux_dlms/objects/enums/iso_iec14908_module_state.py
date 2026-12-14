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
"""Protocol values for IsoIec14908ModuleState from the Gurux .NET reference."""

from ...GXIntEnum import GXIntEnum


class IsoIec14908ModuleState(GXIntEnum):
    """IsoIec14908ModuleState values; member names follow the existing uppercase convention."""

    INVALID = 0
    """Invalid."""

    UNCONFIGURED = 2
    """Unconfigured."""

    APPLICATIONLESS = 3
    """Applicationless."""

    CONFIGURED = 4
    """Configured."""

    HARD_OFFLINE = 6
    """Hard Offline."""

    SOFT_OFFLINE = 12
    """Soft Offline."""

    BYPASS = 140
    """Bypass."""

    NO_REPLY = 255
    """No Reply."""
