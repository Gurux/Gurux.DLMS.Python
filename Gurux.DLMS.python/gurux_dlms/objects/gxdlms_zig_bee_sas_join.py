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
"""COSEM interface class 102: ZigBeeSasJoin."""

from ._cosem_support import _CosemObject, _alias
from .GXDLMSObject import GXDLMSObject
from ..enums import DataType, ObjectType


class GXDLMSZigBeeSasJoin(_CosemObject):
    """Implement ZigBeeSasJoin attributes and protocol serialization.

    Fields use snake_case; camelCase properties delegate with a
    DeprecationWarning. See the migration guide for interface aliases.
    """

    _ATTRIBUTES = (
        ("scan_attempts", "ScanAttempts", DataType.UINT8),
        ("time_between_scans", "TimeBetweenScans", DataType.UINT16),
        ("rejoin_interval", "RejoinInterval", DataType.UINT16),
        ("rejoin_retry_interval", "RejoinRetryInterval", DataType.UINT16),
    )
    """Attribute field names, XML tags and nested AXDR types."""
    _METHODS = ()
    """Action labels in protocol index order."""
    _MAX_VERSION = 0
    """Highest supported interface version."""

    _XML_FIELDS = (
        ("ScanAttempts", "scan_attempts", "named", None),
        ("TimeBetweenScans", "time_between_scans", "named", None),
        ("RejoinInterval", "rejoin_interval", "named", None),
        ("RejoinRetryInterval", "rejoin_retry_interval", "named", None),
    )
    """Reference XML tags, canonical field paths and serialization modes."""

    def __init__(self, ln: str = "0.0.30.1.0.255", sn: int = 0) -> None:
        """Initialize protocol defaults.

        Args:
            ln: Six-component OBIS logical name, or None for an unassigned name.
            sn: Base address for short-name referencing; zero for logical names.
        """
        GXDLMSObject.__init__(self, ObjectType.ZIG_BEE_SAS_JOIN, ln, sn)
        self.version = 0
        self.scan_attempts = 3
        self.time_between_scans = 1
        self.rejoin_interval = 60
        self.rejoin_retry_interval = 900

    scanAttempts = _alias("scan_attempts", "scanAttempts")
    timeBetweenScans = _alias("time_between_scans", "timeBetweenScans")
    rejoinInterval = _alias("rejoin_interval", "rejoinInterval")
    rejoinRetryInterval = _alias("rejoin_retry_interval", "rejoinRetryInterval")
