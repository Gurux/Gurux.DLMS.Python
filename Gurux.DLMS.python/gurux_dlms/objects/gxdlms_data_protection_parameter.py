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
"""Typed fields for the GXDLMSDataProtectionParameter COSEM structure."""

from ._cosem_support import _CosemStructure, _alias
from ..enums import DataType
from .gxdlms_data_protection_key import GXDLMSDataProtectionKey


class GXDLMSDataProtectionParameter(_CosemStructure):
    """Mutable protocol record; fields follow the .NET reference wire order."""

    _FIELDS = (
        ("protection_type", "ProtectionType", DataType.ENUM),
        ("transaction_id", "TransactionId", DataType.OCTET_STRING),
        ("originator_system_title", "OriginatorSystemTitle", DataType.OCTET_STRING),
        ("recipient_system_title", "RecipientSystemTitle", DataType.OCTET_STRING),
        ("other_information", "OtherInformation", DataType.OCTET_STRING),
        ("key_info", "KeyInfo", GXDLMSDataProtectionKey),
    )
    """Ordered field names, XML tags and AXDR type descriptors."""

    def __init__(self) -> None:
        """Initialize an independent record with the protocol defaults."""
        self.protection_type = 0
        self.transaction_id = bytearray()
        self.originator_system_title = bytearray()
        self.recipient_system_title = bytearray()
        self.other_information = bytearray()
        self.key_info = GXDLMSDataProtectionKey()

    protectionType = _alias("protection_type", "protectionType")
    transactionId = _alias("transaction_id", "transactionId")
    originatorSystemTitle = _alias("originator_system_title", "originatorSystemTitle")
    recipientSystemTitle = _alias("recipient_system_title", "recipientSystemTitle")
    otherInformation = _alias("other_information", "otherInformation")
    keyInfo = _alias("key_info", "keyInfo")

    def to_value(self, version=1):
        """Return the protection type and the five-field options structure."""
        from ._cosem_support import _native, _structure

        return _structure(
            [
                _native(DataType.ENUM, self.protection_type),
                _structure(
                    [
                        _native(DataType.OCTET_STRING, self.transaction_id),
                        _native(DataType.OCTET_STRING, self.originator_system_title),
                        _native(DataType.OCTET_STRING, self.recipient_system_title),
                        _native(DataType.OCTET_STRING, self.other_information),
                        self.key_info.to_value(version),
                    ]
                ),
            ]
        )

    @classmethod
    def from_value(cls, value, settings=None):
        """Validate and decode the two-level parameter structure atomically."""
        from ._cosem_support import _convert

        protection_type, options = _convert(
            (
                "structure",
                (
                    DataType.ENUM,
                    (
                        "structure",
                        (
                            DataType.OCTET_STRING,
                            DataType.OCTET_STRING,
                            DataType.OCTET_STRING,
                            DataType.OCTET_STRING,
                            GXDLMSDataProtectionKey,
                        ),
                    ),
                ),
            ),
            value,
            settings,
        )
        result = cls()
        result.protection_type = protection_type
        (
            result.transaction_id,
            result.originator_system_title,
            result.recipient_system_title,
            result.other_information,
            result.key_info,
        ) = options
        return result
