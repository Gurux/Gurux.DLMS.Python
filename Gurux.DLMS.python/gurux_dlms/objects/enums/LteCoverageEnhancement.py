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
"""Public protocol APIs for LteCoverageEnhancement; obsolete spellings remain compatible."""

from ..._api_migration import _canonical_api, _deprecated_method

from gurux_dlms.GXIntEnum import GXIntEnum


class LteCoverageEnhancement(GXIntEnum):
    """
    Lte coverage enhancement.
    """

    LEVEL0 = 0
    """
    CE Mode A in LTE Cat M1 and CE Level 0 in NB-Iot.
    """
    LEVEL1 = 1
    """
    CE Mode B in LTE Cat M1 and CE Level 1 in NB-Iot.
    """
    LEVEL2 = 2
    """
    CE Level 2 in NB-Iot.
    """

    @classmethod
    @_canonical_api("valueofString", "valueof_string", "class", {}, "method")
    def valueof_string(cls, value):
        """Resolve a textual protocol enumeration value to its numeric member."""
        if value == "Level0":
            ret = LteCoverageEnhancement.LEVEL0
        elif value == "Level1":
            ret = LteCoverageEnhancement.LEVEL1
        elif value == "Level2":
            ret = LteCoverageEnhancement.LEVEL2
        else:
            raise ValueError("Unknown enum value: " + str(value))
        return ret

    valueofString = _deprecated_method(
        valueof_string, "valueofString", "valueof_string"
    )

    def __str__(self):
        if self.value == LteCoverageEnhancement.LEVEL0:
            ret = "Level0"
        elif self.value == LteCoverageEnhancement.LEVEL1:
            ret = "Level1"
        elif self.value == LteCoverageEnhancement.LEVEL2:
            ret = "Level2"
        else:
            raise ValueError("Unknown enum value: " + str(self.value))
        return ret
