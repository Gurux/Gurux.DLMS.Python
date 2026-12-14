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
"""Public protocol APIs for GXAsn1Integer; obsolete spellings remain compatible."""

from .._api_migration import _canonical_api, _deprecated_method


class GXAsn1Integer(int):
    # Integer length in bytes.
    """Protocol state and operations for GXAsn1Integer."""
    length = 0

    """
    ASN1 integer value.
    """

    def __new__(cls, value):
        if isinstance(value, (bytearray, bytes)):
            tmp = super().__new__(cls, int.from_bytes(value, byteorder="big"))
            tmp.length = len(value)
        elif isinstance(value, int):
            tmp = super().__new__(cls, value)
            tmp.length = int((7 + value.bit_length()) / 8)
        else:
            raise ValueError("Invalid value.")
        return tmp

    @_canonical_api("toArray", "to_array", "instance", {}, "method")
    def to_array(self):
        """Execute the to array operation using the supplied protocol state."""
        return self.to_bytes(self.length, byteorder="big")

    toArray = _deprecated_method(to_array, "toArray", "to_array")
