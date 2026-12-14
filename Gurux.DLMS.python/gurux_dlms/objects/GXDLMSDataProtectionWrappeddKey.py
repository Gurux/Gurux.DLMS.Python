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
"""Public protocol APIs for GXDLMSDataProtectionWrappeddKey; obsolete spellings remain compatible."""

from .._api_migration import _canonical_api, _deprecated_property

from .enums.DataProtectionWrappedKeyType import DataProtectionWrappedKeyType


class GXDLMSDataProtectionWrappeddKey:
    """
    Data protection wrapped key.
    """

    def __init__(self):
        """
        Constructor.
        """
        self.__keyType = DataProtectionWrappedKeyType.MASTER_KEY
        self.__key = bytearray()

    @property
    @_canonical_api("keyType", "key_type", "instance", {}, "fget")
    def key_type(self):
        """Data protectionKey type."""
        return self.__keyType

    @key_type.setter
    @_canonical_api("keyType", "key_type", "instance", {}, "fset")
    def key_type(self, value):
        """Execute the key type operation using the supplied protocol state."""
        self.__keyType = value

    keyType = _deprecated_property(key_type, "keyType", "key_type")

    @property
    def key(self):
        """
        Key ciphered data.
        """
        return self.__key

    @key.setter
    def key(self, value):
        self.__key = value
