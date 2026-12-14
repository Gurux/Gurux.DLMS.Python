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
"""COSEM interface class 51: SFSKActiveInitiator."""

from ._cosem_support import _CosemObject, _alias
from .GXDLMSObject import GXDLMSObject
from ..enums import DataType, ObjectType


class GXDLMSSFSKActiveInitiator(_CosemObject):
    """Implement SFSKActiveInitiator attributes and protocol serialization.

    Fields use snake_case; camelCase properties delegate with a
    DeprecationWarning. See the migration guide for interface aliases.
    """

    _ATTRIBUTES = (
        (
            ("system_title", "mac_address", "l_sap_selector"),
            "ActiveInitiator",
            (
                "structure",
                (
                    DataType.OCTET_STRING,
                    DataType.UINT16,
                    DataType.UINT8,
                ),
            ),
        ),
    )
    """Attribute field names, XML tags and nested AXDR types."""
    _METHODS = ("Reset NEW not synchronized",)
    """Action labels in protocol index order."""
    _MAX_VERSION = 0
    """Highest supported interface version."""

    _XML_FIELDS = (
        ("SystemTitle", "system_title", "named", None),
        ("MacAddress", "mac_address", "named", None),
        ("LSapSelector", "l_sap_selector", "named", None),
    )
    """Reference XML tags, canonical field paths and serialization modes."""

    def __init__(self, ln: str = "0.0.26.1.0.255", sn: int = 0) -> None:
        """Initialize protocol defaults.

        Args:
            ln: Six-component OBIS logical name, or None for an unassigned name.
            sn: Base address for short-name referencing; zero for logical names.
        """
        GXDLMSObject.__init__(self, ObjectType.SFSK_ACTIVE_INITIATOR, ln, sn)
        self.version = 0
        self.system_title = bytearray()
        self.mac_address = 0
        self.l_sap_selector = 0

    systemTitle = _alias("system_title", "systemTitle")
    macAddress = _alias("mac_address", "macAddress")
    lSapSelector = _alias("l_sap_selector", "lSapSelector")
