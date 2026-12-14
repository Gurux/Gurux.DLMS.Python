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
"""Public protocol APIs for Authentication; obsolete spellings remain compatible."""

from .._api_migration import _canonical_api, _deprecated_method

from ..GXIntEnum import GXIntEnum


class Authentication(GXIntEnum):
    """
    Authentication enumerates the authentication levels.
    """

    # pylint: disable=too-few-public-methods

    # No authentication is used.
    NONE = 0

    # Low authentication is used.
    LOW = 1

    # High authentication is used.
    HIGH = 2

    # High authentication is used.  Password is hashed with MD5.
    HIGH_MD5 = 3

    # High authentication is used.  Password is hashed with SHA1.
    HIGH_SHA1 = 4

    # High authentication is used.  Password is hashed with GMAC.
    HIGH_GMAC = 5

    # High authentication is used.  Password is hashed with SHA-256.
    HIGH_SHA256 = 6

    # High authentication is used.  Password is hashed with ECDSA.
    HIGH_ECDSA = 7

    @classmethod
    @_canonical_api("valueofString", "valueof_string", "class", {}, "method")
    def valueof_string(cls, value):
        """Resolve a textual protocol enumeration value to its numeric member."""
        return Authentication[value.upper()]

    valueofString = _deprecated_method(
        valueof_string, "valueofString", "valueof_string"
    )

    @classmethod
    @_canonical_api("toString", "to_string", "class", {}, "method")
    def to_string(cls, value):
        """Execute the to string operation using the supplied protocol state."""
        if value == 0:
            tmp = "None"
        elif value == 1:
            tmp = "Low"
        elif value == 2:
            tmp = "High"
        elif value == 3:
            tmp = "HighMd5"
        elif value == 4:
            tmp = "HighSha1"
        elif value == 5:
            tmp = "HighGmac"
        elif value == 6:
            tmp = "HighSha256"
        elif value == 7:
            tmp = "HighEcdsa"
        else:
            raise ValueError("Invalid Authentication value.")
        return tmp

    toString = _deprecated_method(to_string, "toString", "to_string")
