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
"""Public protocol APIs for Service; obsolete spellings remain compatible."""

from .._api_migration import _canonical_api, _deprecated_method

from ..GXIntEnum import GXIntEnum


class Service(GXIntEnum):
    """Service describes service errors."""

    # pylint: disable=too-few-public-methods
    # Other error.
    OTHER = 0
    # PDU size is wrong.
    PDU_SIZE = 1
    # Service is unsupported.
    UNSUPPORTED = 2

    @classmethod
    @_canonical_api("valueofString", "valueof_string", "class", {}, "method")
    def valueof_string(cls, value):
        """Resolve a textual protocol enumeration value to its numeric member."""
        return Service[value.upper()]

    valueofString = _deprecated_method(
        valueof_string, "valueofString", "valueof_string"
    )
