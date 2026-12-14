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
"""COSEM interface class 55: Iec61334_4_32LlcSetup."""

from ._cosem_support import _CosemObject, _alias
from .GXDLMSObject import GXDLMSObject
from ..enums import DataType, ObjectType
from .gxdlms_llc_reply_status import GXDLMSLlcReplyStatus


class GXDLMSIec61334432LlcSetup(_CosemObject):
    """Implement Iec61334_4_32LlcSetup attributes and protocol serialization.

    Fields use snake_case; camelCase properties delegate with a
    DeprecationWarning. See the migration guide for interface aliases.
    """

    _ATTRIBUTES = (
        ("max_frame_length", "MaxFrameLength", DataType.UINT16),
        ("reply_status_list", "ReplyStatusList", ("array", GXDLMSLlcReplyStatus)),
    )
    """Attribute field names, XML tags and nested AXDR types."""
    _METHODS = ()
    """Action labels in protocol index order."""
    _MAX_VERSION = 1
    """Highest supported interface version."""
    _VERSION_COUNTS = (2, 0)
    """Attribute and method counts for class version zero."""

    _XML_FIELDS = (
        ("MaxFrameLength", "max_frame_length", "named", None),
        ("ReplyStatusList", "reply_status_list", "named", None),
    )
    """Reference XML tags, canonical field paths and serialization modes."""

    def __init__(self, ln: str = "0.0.26.5.0.255", sn: int = 0) -> None:
        """Initialize protocol defaults.

        Args:
            ln: Six-component OBIS logical name, or None for an unassigned name.
            sn: Base address for short-name referencing; zero for logical names.
        """
        GXDLMSObject.__init__(self, ObjectType.IEC_61334_4_32_LLC_SETUP, ln, sn)
        self.version = 1
        self.max_frame_length = 134
        self.reply_status_list = []

    maxFrameLength = _alias("max_frame_length", "maxFrameLength")
    replyStatusList = _alias("reply_status_list", "replyStatusList")
