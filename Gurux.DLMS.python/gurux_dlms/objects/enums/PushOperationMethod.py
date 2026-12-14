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
"""Public protocol APIs for PushOperationMethod; obsolete spellings remain compatible."""

from ..._api_migration import _canonical_api, _deprecated_method

from gurux_dlms.GXIntEnum import GXIntEnum


class PushOperationMethod(GXIntEnum):
    """
    Push operation method defines what service class is used with push messages.
    """

    UNCONFIRMED_FAILURE = 0
    """
    Unconfirmed, retry on supporting protocol layer failure.
    """
    UNCONFIRMED_MISSING = 1
    """
    Unconfirmed, retry on missing supporting protocol layer confirmation.
    """
    CONFIRMED = 2
    """
    Confirmed, retry on missing confirmation.
    """

    @classmethod
    @_canonical_api("valueofString", "valueof_string", "class", {}, "method")
    def valueof_string(cls, value):
        """Resolve a textual protocol enumeration value to its numeric member."""
        if value == "UnconfirmedFailure":
            ret = PushOperationMethod.UNCONFIRMED_FAILURE
        elif value == "UnconfirmedMissing":
            ret = PushOperationMethod.UNCONFIRMED_MISSING
        elif value == "Confirmed":
            ret = PushOperationMethod.CONFIRMED
        else:
            raise ValueError("Unknown enum value: " + str(value))
        return ret

    valueofString = _deprecated_method(
        valueof_string, "valueofString", "valueof_string"
    )

    def __str__(self):
        if self.value == PushOperationMethod.UNCONFIRMED_FAILURE:
            ret = "UnconfirmedFailure"
        elif self.value == PushOperationMethod.UNCONFIRMED_MISSING:
            ret = "UnconfirmedMissing"
        elif self.value == PushOperationMethod.CONFIRMED:
            ret = "Confirmed"
        else:
            raise ValueError("Unknown enum value: " + str(self.value))
        return ret
