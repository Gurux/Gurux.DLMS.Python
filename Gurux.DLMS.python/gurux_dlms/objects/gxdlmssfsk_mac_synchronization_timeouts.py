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
"""COSEM interface class 52: SFSKMacSynchronizationTimeouts."""

from ._cosem_support import _CosemObject, _alias
from .GXDLMSObject import GXDLMSObject
from ..enums import DataType, ObjectType


class GXDLMSSFSKMacSynchronizationTimeouts(_CosemObject):
    """Implement SFSKMacSynchronizationTimeouts attributes and protocol serialization.

    Fields use snake_case; camelCase properties delegate with a
    DeprecationWarning. See the migration guide for interface aliases.
    """

    _ATTRIBUTES = (
        ("search_initiator_timeout", "SearchInitiatorTimeout", DataType.UINT16),
        (
            "synchronization_confirmation_timeout",
            "SynchronizationConfirmationTimeout",
            DataType.UINT16,
        ),
        ("time_out_not_addressed", "TimeOutNotAddressed", DataType.UINT16),
        ("time_out_frame_not_ok", "TimeOutFrameNotOK", DataType.UINT16),
    )
    """Attribute field names, XML tags and nested AXDR types."""
    _METHODS = ()
    """Action labels in protocol index order."""
    _MAX_VERSION = 0
    """Highest supported interface version."""

    _XML_FIELDS = (
        ("SearchInitiatorTimeout", "search_initiator_timeout", "named", None),
        (
            "SynchronizationConfirmationTimeout",
            "synchronization_confirmation_timeout",
            "named",
            None,
        ),
        ("TimeOutNotAddressed", "time_out_not_addressed", "named", None),
        ("TimeOutFrameNotOK", "time_out_frame_not_ok", "named", None),
    )
    """Reference XML tags, canonical field paths and serialization modes."""

    def __init__(self, ln: str = "0.0.26.2.0.255", sn: int = 0) -> None:
        """Initialize protocol defaults.

        Args:
            ln: Six-component OBIS logical name, or None for an unassigned name.
            sn: Base address for short-name referencing; zero for logical names.
        """
        GXDLMSObject.__init__(
            self, ObjectType.SFSK_MAC_SYNCHRONIZATION_TIMEOUTS, ln, sn
        )
        self.version = 0
        self.search_initiator_timeout = 0
        self.synchronization_confirmation_timeout = 0
        self.time_out_not_addressed = 0
        self.time_out_frame_not_ok = 0

    searchInitiatorTimeout = _alias(
        "search_initiator_timeout", "searchInitiatorTimeout"
    )
    synchronizationConfirmationTimeout = _alias(
        "synchronization_confirmation_timeout", "synchronizationConfirmationTimeout"
    )
    timeOutNotAddressed = _alias("time_out_not_addressed", "timeOutNotAddressed")
    timeOutFrameNotOK = _alias("time_out_frame_not_ok", "timeOutFrameNotOK")
