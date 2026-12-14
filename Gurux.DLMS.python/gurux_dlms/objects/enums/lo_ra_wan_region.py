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
"""Protocol values for LoRaWanRegion from the Gurux .NET reference."""

from ...GXIntEnum import GXIntEnum


class LoRaWanRegion(GXIntEnum):
    """LoRaWanRegion values; member names follow the existing uppercase convention."""

    EU868 = 0
    """Eu868."""

    US915 = 1
    """Us915."""

    CN779 = 2
    """Cn779."""

    EU433 = 3
    """Eu433."""

    AU915 = 4
    """Au915."""

    CN470 = 5
    """Cn470."""

    AS923_1 = 6
    """As923_1."""

    AS923_2 = 7
    """As923_2."""

    AS923_3 = 8
    """As923_3."""

    KR920 = 9
    """Kr920."""

    IN865 = 10
    """In865."""

    RU864 = 11
    """Ru864."""
