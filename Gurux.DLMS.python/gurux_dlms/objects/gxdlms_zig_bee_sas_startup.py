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
"""COSEM interface class 101: ZigBeeSasStartup."""

from ._cosem_support import _CosemObject, _alias
from .GXDLMSObject import GXDLMSObject
from ..enums import DataType, ObjectType


class GXDLMSZigBeeSasStartup(_CosemObject):
    """Implement ZigBeeSasStartup attributes and protocol serialization.

    Fields use snake_case; camelCase properties delegate with a
    DeprecationWarning. See the migration guide for interface aliases.
    """

    _ATTRIBUTES = (
        ("short_address", "ShortAddress", DataType.UINT16),
        ("extended_pan_id", "ExtendedPanId", DataType.OCTET_STRING),
        ("pan_id", "PanId", DataType.UINT16),
        ("channel_mask", "ChannelMask", DataType.UINT32),
        ("protocol_version", "ProtocolVersion", DataType.UINT8),
        ("stack_profile", "StackProfile", DataType.ENUM),
        ("start_up_control", "StartUpControl", DataType.UINT8),
        ("trust_center_address", "TrustCenterAddress", DataType.OCTET_STRING),
        ("link_key", "LinkKey", DataType.OCTET_STRING),
        ("network_key", "NetworkKey", DataType.OCTET_STRING),
        ("use_insecure_join", "UseInsecureJoin", DataType.BOOLEAN),
    )
    """Attribute field names, XML tags and nested AXDR types."""
    _METHODS = ()
    """Action labels in protocol index order."""
    _MAX_VERSION = 0
    """Highest supported interface version."""

    _XML_FIELDS = (
        ("ShortAddress", "short_address", "named", None),
        ("ExtendedPanId", "extended_pan_id", "named", None),
        ("PanId", "pan_id", "named", None),
        ("ChannelMask", "channel_mask", "named", None),
        ("ProtocolVersion", "protocol_version", "named", None),
        ("StackProfile", "stack_profile", "named", None),
        ("StartUpControl", "start_up_control", "named", None),
        ("TrustCenterAddress", "trust_center_address", "named", None),
        ("LinkKey", "link_key", "named", None),
        ("NetworkKey", "network_key", "named", None),
        ("UseInsecureJoin", "use_insecure_join", "named", None),
    )
    """Reference XML tags, canonical field paths and serialization modes."""

    def __init__(self, ln: str = "0.0.30.0.0.255", sn: int = 0) -> None:
        """Initialize protocol defaults.

        Args:
            ln: Six-component OBIS logical name, or None for an unassigned name.
            sn: Base address for short-name referencing; zero for logical names.
        """
        GXDLMSObject.__init__(self, ObjectType.ZIG_BEE_SAS_STARTUP, ln, sn)
        self.version = 0
        self.short_address = 65535
        self.extended_pan_id = bytearray(8)
        self.pan_id = 65535
        self.channel_mask = 0
        self.protocol_version = 2
        self.stack_profile = 2
        self.start_up_control = 2
        self.trust_center_address = bytearray(8)
        self.link_key = bytearray(16)
        self.network_key = bytearray(16)
        self.use_insecure_join = False

    shortAddress = _alias("short_address", "shortAddress")
    extendedPanId = _alias("extended_pan_id", "extendedPanId")
    panId = _alias("pan_id", "panId")
    channelMask = _alias("channel_mask", "channelMask")
    protocolVersion = _alias("protocol_version", "protocolVersion")
    stackProfile = _alias("stack_profile", "stackProfile")
    startUpControl = _alias("start_up_control", "startUpControl")
    trustCenterAddress = _alias("trust_center_address", "trustCenterAddress")
    linkKey = _alias("link_key", "linkKey")
    networkKey = _alias("network_key", "networkKey")
    useInsecureJoin = _alias("use_insecure_join", "useInsecureJoin")
