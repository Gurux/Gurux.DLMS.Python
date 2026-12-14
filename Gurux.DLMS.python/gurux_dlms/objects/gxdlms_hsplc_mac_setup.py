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
"""COSEM interface class 140: HsplcMacSetup."""

from ._cosem_support import _CosemObject, _alias
from .GXDLMSObject import GXDLMSObject
from ..enums import DataType, ObjectType


class GXDLMSHsplcMacSetup(_CosemObject):
    """Implement HsplcMacSetup attributes and protocol serialization.

    Fields use snake_case; camelCase properties delegate with a
    DeprecationWarning. See the migration guide for interface aliases.
    """

    _ATTRIBUTES = (
        ("group_id", "GroupId", DataType.UINT64),
        ("secondary_group_id", "SecondaryGroupId", DataType.UINT64),
        ("station_id", "StationId", DataType.UINT64),
        ("parent_station_id", "ParentStationId", DataType.UINT64),
        ("repeater_status", "RepeaterStatus", DataType.BOOLEAN),
        ("encryption_mode", "EncryptionMode", DataType.ENUM),
        ("initial_encryption_key", "InitialEncryptionKey", DataType.OCTET_STRING),
        ("rts_cts", "RtsCts", DataType.BOOLEAN),
    )
    """Attribute field names, XML tags and nested AXDR types."""
    _METHODS = ()
    """Action labels in protocol index order."""
    _MAX_VERSION = 0
    """Highest supported interface version."""

    _XML_FIELDS = (
        ("GroupId", "group_id", "named", None),
        ("SecondaryGroupId", "secondary_group_id", "named", None),
        ("StationId", "station_id", "named", None),
        ("ParentStationId", "parent_station_id", "named", None),
        ("RepeaterStatus", "repeater_status", "named", None),
        ("EncryptionMode", "encryption_mode", "named", None),
        ("InitialEncryptionKey", "initial_encryption_key", "named", None),
        ("RtsCts", "rts_cts", "named", None),
    )
    """Reference XML tags, canonical field paths and serialization modes."""

    def __init__(self, ln: str = "0.0.33.0.0.255", sn: int = 0) -> None:
        """Initialize protocol defaults.

        Args:
            ln: Six-component OBIS logical name, or None for an unassigned name.
            sn: Base address for short-name referencing; zero for logical names.
        """
        GXDLMSObject.__init__(self, ObjectType.HSPLC_MAC_SETUP, ln, sn)
        self.version = 0
        self.group_id = 0
        self.secondary_group_id = 0
        self.station_id = 0
        self.parent_station_id = 0
        self.repeater_status = False
        self.encryption_mode = 0
        self.initial_encryption_key = bytearray(16)
        self.rts_cts = False

    groupId = _alias("group_id", "groupId")
    secondaryGroupId = _alias("secondary_group_id", "secondaryGroupId")
    stationId = _alias("station_id", "stationId")
    parentStationId = _alias("parent_station_id", "parentStationId")
    repeaterStatus = _alias("repeater_status", "repeaterStatus")
    encryptionMode = _alias("encryption_mode", "encryptionMode")
    initialEncryptionKey = _alias("initial_encryption_key", "initialEncryptionKey")
    rtsCts = _alias("rts_cts", "rtsCts")
