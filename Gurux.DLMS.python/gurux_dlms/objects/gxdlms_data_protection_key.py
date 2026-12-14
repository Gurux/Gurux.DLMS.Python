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
"""Typed fields for the GXDLMSDataProtectionKey COSEM structure."""

from ..internal._GXLocalizer import _GXLocalizer

from ._cosem_support import _CosemStructure, _alias
from ..enums import DataType
from .gxdlms_data_protection_agreed_key import GXDLMSDataProtectionAgreedKey
from .gxdlms_data_protection_identified_key import GXDLMSDataProtectionIdentifiedKey
from .gxdlms_data_protection_wrappedd_key import GXDLMSDataProtectionWrappeddKey


class GXDLMSDataProtectionKey(_CosemStructure):
    """Mutable protocol record; fields follow the .NET reference wire order."""

    _FIELDS = (
        ("data_protection_key_type", "DataProtectionKeyType", DataType.ENUM),
        ("identified_key", "IdentifiedKey", GXDLMSDataProtectionIdentifiedKey),
        ("wrapped_key", "WrappedKey", GXDLMSDataProtectionWrappeddKey),
        ("agreed_key", "AgreedKey", GXDLMSDataProtectionAgreedKey),
    )
    """Ordered field names, XML tags and AXDR type descriptors."""

    def __init__(self) -> None:
        """Initialize an independent record with the protocol defaults."""
        self.data_protection_key_type = 0
        self.identified_key = GXDLMSDataProtectionIdentifiedKey()
        self.wrapped_key = GXDLMSDataProtectionWrappeddKey()
        self.agreed_key = GXDLMSDataProtectionAgreedKey()

    dataProtectionKeyType = _alias("data_protection_key_type", "dataProtectionKeyType")
    identifiedKey = _alias("identified_key", "identifiedKey")
    wrappedKey = _alias("wrapped_key", "wrappedKey")
    agreedKey = _alias("agreed_key", "agreedKey")

    def to_value(self, version=1):
        """Return the key selector and its identified, wrapped or agreed CHOICE."""
        from ._cosem_support import _native, _structure

        if self.data_protection_key_type == 0:
            option = _native(DataType.ENUM, self.identified_key.key_type)
        elif self.data_protection_key_type == 1:
            option = self.wrapped_key.to_value(version)
        elif self.data_protection_key_type == 2:
            option = self.agreed_key.to_value(version)
        else:
            raise ValueError(_GXLocalizer.gettext("Invalid data protection key type."))
        return _structure(
            [_native(DataType.ENUM, self.data_protection_key_type), option]
        )

    @classmethod
    def from_value(cls, value, settings=None):
        """Decode the selected key alternative; reject unknown selectors."""
        from ._cosem_support import _convert

        key_type, option = _convert(
            ("structure", (DataType.ENUM, DataType.NONE)), value, settings
        )
        result = cls()
        result.data_protection_key_type = key_type
        if key_type == 0:
            result.identified_key.key_type = _convert(DataType.ENUM, option, settings)
        elif key_type == 1:
            result.wrapped_key = GXDLMSDataProtectionWrappeddKey.from_value(
                option, settings
            )
        elif key_type == 2:
            result.agreed_key = GXDLMSDataProtectionAgreedKey.from_value(
                option, settings
            )
        else:
            raise ValueError(_GXLocalizer.gettext("Invalid data protection key type."))
        return result
