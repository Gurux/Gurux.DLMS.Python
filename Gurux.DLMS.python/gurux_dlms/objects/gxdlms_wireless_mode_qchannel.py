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
"""COSEM interface class 73: WirelessModeQchannel."""

from ._cosem_support import _CosemObject, _alias
from .GXDLMSObject import GXDLMSObject
from ..enums import DataType, ObjectType


class GXDLMSWirelessModeQchannel(_CosemObject):
    """Implement WirelessModeQchannel attributes and protocol serialization.

    Fields use snake_case; camelCase properties delegate with a
    DeprecationWarning. See the migration guide for interface aliases.
    """

    _ATTRIBUTES = (
        ("address_state", "AddressState", DataType.ENUM),
        ("device_address", "DeviceAddress", DataType.OCTET_STRING),
        ("address_mask", "AddressMask", DataType.OCTET_STRING),
    )
    """Attribute field names, XML tags and nested AXDR types."""
    _METHODS = ()
    """Action labels in protocol index order."""
    _MAX_VERSION = 1
    """Highest supported interface version."""

    _XML_FIELDS = (
        ("AddressState", "address_state", "named", None),
        ("DeviceAddress", "device_address", "named", None),
        ("AddressMask", "address_mask", "named", None),
    )
    """Reference XML tags, canonical field paths and serialization modes."""

    def __init__(self, ln: str = None, sn: int = 0) -> None:
        """Initialize protocol defaults.

        Args:
            ln: Six-component OBIS logical name, or None for an unassigned name.
            sn: Base address for short-name referencing; zero for logical names.
        """
        GXDLMSObject.__init__(self, ObjectType.WIRELESS_MODE_Q_CHANNEL, ln, sn)
        self.version = 1
        self.address_state = 0
        self.device_address = bytearray()
        self.address_mask = bytearray()

    addressState = _alias("address_state", "addressState")
    deviceAddress = _alias("device_address", "deviceAddress")
    addressMask = _alias("address_mask", "addressMask")
