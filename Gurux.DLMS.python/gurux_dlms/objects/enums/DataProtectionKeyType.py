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
"""Public protocol APIs for DataProtectionKeyType; obsolete spellings remain compatible."""

from ..._api_migration import _canonical_api, _deprecated_method

from gurux_dlms.GXIntEnum import GXIntEnum


class DataProtectionKeyType(GXIntEnum):
    """
    Enumerates data protection key types.
    """

    IDENTIFIED = 0
    """
    Identified key.
    """
    WRAPPED = 1
    """
    Wrapped key.
    """
    AGREED = 2
    """
    Agreed.
    """

    @classmethod
    @_canonical_api("valueofString", "valueof_string", "class", {}, "method")
    def valueof_string(cls, value):
        """Resolve a textual protocol enumeration value to its numeric member."""
        if value == "Identified":
            ret = DataProtectionKeyType.IDENTIFIED
        elif value == "Wrapped":
            ret = DataProtectionKeyType.WRAPPED
        elif value == "Agreed":
            ret = DataProtectionKeyType.AGREED
        else:
            raise ValueError("Unknown enum value: " + str(value))
        return ret

    valueofString = _deprecated_method(
        valueof_string, "valueofString", "valueof_string"
    )

    def __str__(self):
        if self.value == DataProtectionKeyType.IDENTIFIED:
            ret = "Identified"
        elif self.value == DataProtectionKeyType.WRAPPED:
            ret = "Wrapped"
        elif self.value == DataProtectionKeyType.AGREED:
            ret = "Agreed"
        else:
            raise ValueError("Unknown enum value: " + str(self.value))
        return ret
