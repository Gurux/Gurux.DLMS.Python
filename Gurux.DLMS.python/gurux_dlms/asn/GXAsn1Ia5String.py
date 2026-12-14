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
"""Public protocol APIs for GXAsn1Ia5String; obsolete spellings remain compatible."""

from .._api_migration import _canonical_api, _deprecated_method


class GXAsn1Ia5String:
    """Protocol state and operations for GXAsn1Ia5String."""

    __value = ""

    @property
    def value(self):
        """Return or update the stored value through its existing property accessors."""
        return self.__ia5String

    @value.setter
    def value(self, value):
        self.__value = value

    @_canonical_api("toString", "to_string", "instance", {}, "method")
    def to_string(self):
        """Execute the to string operation using the supplied protocol state."""
        return self.__value

    toString = _deprecated_method(to_string, "toString", "to_string")

    def __init__(self, value=None):
        """
        Constructor.

            Parameters:
                str: IA5 string.
        """

        self.__ia5String = value
