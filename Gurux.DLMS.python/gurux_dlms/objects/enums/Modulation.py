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
"""Public protocol APIs for Modulation; obsolete spellings remain compatible."""

from ..._api_migration import _canonical_api, _deprecated_method

from gurux_dlms.GXIntEnum import GXIntEnum


class Modulation(GXIntEnum):
    """
    Enumerates modulation types.
    """

    ROBUST_MODE = 0
    """
    Robust Mode.
    """
    DB_PSK = 1
    """
    DBPSK.
    """
    DQ_PSK = 2
    """
    DQPSK.
    """
    D8PSK = 3
    """
    D8PSK.
    """
    QAM16 = 4
    """
    16-QAM.
    """

    @classmethod
    @_canonical_api("valueofString", "valueof_string", "class", {}, "method")
    def valueof_string(cls, value):
        """Resolve a textual protocol enumeration value to its numeric member."""
        if value == "RobustMode":
            ret = Modulation.ROBUST_MODE
        elif value == "DbPsk":
            ret = Modulation.DB_PSK
        elif value == "DqPsk":
            ret = Modulation.DQ_PSK
        elif value == "D8Psk":
            ret = Modulation.D8PSK
        elif value == "Qam16":
            ret = Modulation.QAM16
        else:
            raise ValueError("Unknown enum value: " + str(value))
        return ret

    valueofString = _deprecated_method(
        valueof_string, "valueofString", "valueof_string"
    )

    def __str__(self):
        if self.value == Modulation.ROBUST_MODE:
            ret = "RobustMode"
        elif self.value == Modulation.DB_PSK:
            ret = "DbPsk"
        elif self.value == Modulation.DQ_PSK:
            ret = "DqPsk"
        elif self.value == Modulation.D8PSK:
            ret = "D8Psk"
        elif self.value == Modulation.QAM16:
            ret = "Qam16"
        else:
            raise ValueError("Unknown enum value: " + str(self.value))
        return ret
