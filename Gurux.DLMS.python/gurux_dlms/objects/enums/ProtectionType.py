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
"""Public protocol APIs for ProtectionType; obsolete spellings remain compatible."""

from ..._api_migration import _canonical_api, _deprecated_method

from gurux_dlms.GXIntEnum import GXIntEnum


class ProtectionType(GXIntEnum):
    """
    Enumerated data protection types.
    """

    AUTHENTICATION = 0
    """
    Authentication.
    """
    ENCRYPTION = 1
    """
    Encryption
    """
    AUTHENTICATION_ENCRYPTION = 2
    """
    Authentication and encryption.
    """
    DIGITAL_SIGNATURE = 3
    """
    Digital signature
    """

    @classmethod
    @_canonical_api("valueofString", "valueof_string", "class", {}, "method")
    def valueof_string(cls, value):
        """Resolve a textual protocol enumeration value to its numeric member."""
        if value == "Authentication":
            ret = ProtectionType.AUTHENTICATION
        elif value == "Encryption":
            ret = ProtectionType.ENCRYPTION
        elif value == "AuthenticationEncryption":
            ret = ProtectionType.AUTHENTICATION_ENCRYPTION
        elif value == "DigitalSignature":
            ret = ProtectionType.DIGITAL_SIGNATURE
        else:
            raise ValueError("Unknown enum value: " + str(value))
        return ret

    valueofString = _deprecated_method(
        valueof_string, "valueofString", "valueof_string"
    )

    def __str__(self):
        if self.value == ProtectionType.AUTHENTICATION:
            ret = "Authentication"
        elif self.value == ProtectionType.ENCRYPTION:
            ret = "Encryption"
        elif self.value == ProtectionType.AUTHENTICATION_ENCRYPTION:
            ret = "AuthenticationEncryption"
        elif self.value == ProtectionType.DIGITAL_SIGNATURE:
            ret = "DigitalSignature"
        else:
            raise ValueError("Unknown enum value: " + str(self.value))
        return ret
