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
"""COSEM interface class 105: ZigBeeTunnelSetup."""

from ._cosem_support import _CosemObject, _alias
from .GXDLMSObject import GXDLMSObject
from ..enums import DataType, ObjectType


class GXDLMSZigBeeTunnelSetup(_CosemObject):
    """Implement ZigBeeTunnelSetup attributes and protocol serialization.

    Fields use snake_case; camelCase properties delegate with a
    DeprecationWarning. See the migration guide for interface aliases.
    """

    _ATTRIBUTES = (
        (
            "maximum_incoming_transfer_size",
            "MaximumIncomingTransferSize",
            DataType.UINT16,
        ),
        (
            "maximum_outgoing_transfer_size",
            "MaximumOutgoingTransferSize",
            DataType.UINT16,
        ),
        ("protocol_address", "ProtocolAddress", DataType.OCTET_STRING),
        ("close_tunnel_timeout", "CloseTunnelTimeout", DataType.UINT16),
    )
    """Attribute field names, XML tags and nested AXDR types."""
    _METHODS = ()
    """Action labels in protocol index order."""
    _MAX_VERSION = 0
    """Highest supported interface version."""

    _XML_FIELDS = (
        (
            "MaximumIncomingTransferSize",
            "maximum_incoming_transfer_size",
            "named",
            None,
        ),
        (
            "MaximumOutgoingTransferSize",
            "maximum_outgoing_transfer_size",
            "named",
            None,
        ),
        ("ProtocolAddress", "protocol_address", "named", None),
        ("CloseTunnelTimeout", "close_tunnel_timeout", "named", None),
    )
    """Reference XML tags, canonical field paths and serialization modes."""

    def __init__(self, ln: str = "0.0.30.4.0.255", sn: int = 0) -> None:
        """Initialize protocol defaults.

        Args:
            ln: Six-component OBIS logical name, or None for an unassigned name.
            sn: Base address for short-name referencing; zero for logical names.
        """
        GXDLMSObject.__init__(self, ObjectType.ZIG_BEE_TUNNEL_SETUP, ln, sn)
        self.version = 0
        self.maximum_incoming_transfer_size = 1500
        self.maximum_outgoing_transfer_size = 1500
        self.protocol_address = bytearray(6)
        self.close_tunnel_timeout = 65535

    maximumIncomingTransferSize = _alias(
        "maximum_incoming_transfer_size", "maximumIncomingTransferSize"
    )
    maximumOutgoingTransferSize = _alias(
        "maximum_outgoing_transfer_size", "maximumOutgoingTransferSize"
    )
    protocolAddress = _alias("protocol_address", "protocolAddress")
    closeTunnelTimeout = _alias("close_tunnel_timeout", "closeTunnelTimeout")
