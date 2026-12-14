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
"""Backup identity and hashed trust-center key for a ZigBee device."""

from ._cosem_support import _CosemStructure, _alias
from ..enums import DataType


class GXDLMSZigBeeBackupDevice(_CosemStructure):
    """Store the two octet strings used by the restore-PAN action."""

    _FIELDS = (
        ("mac_address", "MacAddress", DataType.OCTET_STRING),
        (
            "hashed_trust_center_link_key",
            "HashedTrustCenterLinkKey",
            DataType.OCTET_STRING,
        ),
    )
    """The MAC address followed by the hashed trust-center link key."""

    def __init__(self) -> None:
        """Initialize an eight-octet address and a sixteen-octet hashed key."""
        self.mac_address = bytearray(8)
        self.hashed_trust_center_link_key = bytearray(16)

    macAddress = _alias("mac_address", "macAddress")
    hashedTrustCenterLinkKey = _alias(
        "hashed_trust_center_link_key", "hashedTrustCenterLinkKey"
    )
