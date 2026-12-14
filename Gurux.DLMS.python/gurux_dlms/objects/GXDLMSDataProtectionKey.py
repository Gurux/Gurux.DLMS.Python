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
"""Public protocol APIs for GXDLMSDataProtectionKey; obsolete spellings remain compatible."""

from .._api_migration import _canonical_api, _deprecated_property

from .enums.DataProtectionKeyType import DataProtectionKeyType
from .GXDLMSDataProtectionIdentifiedKey import GXDLMSDataProtectionIdentifiedKey
from .GXDLMSDataProtectionWrappeddKey import GXDLMSDataProtectionWrappeddKey
from .GXDLMSDataProtectionAgreedKey import GXDLMSDataProtectionAgreedKey


class GXDLMSDataProtectionKey:
    """
    Data protection Key.
    """

    def __init__(self):
        """
        Constructor.
        """

        self.__identifiedKey = GXDLMSDataProtectionIdentifiedKey()
        self.__wrappedKey = GXDLMSDataProtectionWrappeddKey()
        self.__agreedKey = GXDLMSDataProtectionAgreedKey()
        self.__dataProtectionKeyType = DataProtectionKeyType.IDENTIFIED

    @property
    @_canonical_api(
        "dataProtectionKeyType", "data_protection_key_type", "instance", {}, "fget"
    )
    def data_protection_key_type(self):
        """Data protection key type."""
        return self.__dataProtectionKeyType

    @data_protection_key_type.setter
    @_canonical_api(
        "dataProtectionKeyType", "data_protection_key_type", "instance", {}, "fset"
    )
    def data_protection_key_type(self, value):
        """Execute the data protection key type operation using the supplied protocol state."""
        self.__dataProtectionKeyType = value

    dataProtectionKeyType = _deprecated_property(
        data_protection_key_type, "dataProtectionKeyType", "data_protection_key_type"
    )

    @property
    @_canonical_api("identifiedKey", "identified_key", "instance", {}, "fget")
    def identified_key(self):
        """Identified key parameters."""
        return self.__identifiedKey

    @identified_key.setter
    @_canonical_api("identifiedKey", "identified_key", "instance", {}, "fset")
    def identified_key(self, value):
        """Execute the identified key operation using the supplied protocol state."""
        self.__identifiedKey = value

    identifiedKey = _deprecated_property(
        identified_key, "identifiedKey", "identified_key"
    )

    @property
    @_canonical_api("wrappedKey", "wrapped_key", "instance", {}, "fget")
    def wrapped_key(self):
        """Wrapped key parameters."""
        return self.__wrappedKey

    @wrapped_key.setter
    @_canonical_api("wrappedKey", "wrapped_key", "instance", {}, "fset")
    def wrapped_key(self, value):
        """Execute the wrapped key operation using the supplied protocol state."""
        self.__wrappedKey = value

    wrappedKey = _deprecated_property(wrapped_key, "wrappedKey", "wrapped_key")

    @property
    @_canonical_api("agreedKey", "agreed_key", "instance", {}, "fget")
    def agreed_key(self):
        """Agreed key parameters."""
        return self.__agreedKey

    @agreed_key.setter
    @_canonical_api("agreedKey", "agreed_key", "instance", {}, "fset")
    def agreed_key(self, value):
        """Execute the agreed key operation using the supplied protocol state."""
        self.__agreedKey = value

    agreedKey = _deprecated_property(agreed_key, "agreedKey", "agreed_key")
