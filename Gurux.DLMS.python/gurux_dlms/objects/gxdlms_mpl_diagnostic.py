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
"""COSEM interface class 98: MplDiagnostic."""

from ._cosem_support import _CosemObject, _alias
from .GXDLMSObject import GXDLMSObject
from ..enums import DataType, ObjectType, ErrorCode


class GXDLMSMplDiagnostic(_CosemObject):
    """Implement MplDiagnostic attributes and protocol serialization.

    Fields use snake_case; camelCase properties delegate with a
    DeprecationWarning. See the migration guide for interface aliases.
    """

    _ATTRIBUTES = (
        ("proactive_forwarding", "ProactiveForwarding", DataType.BOOLEAN),
        ("z", "Z", DataType.UINT8),
        ("time_unit", "TimeUnit", DataType.UINT8),
        ("seed_entry_lifetime", "SeedEntryLifetime", DataType.UINT16),
        ("data_message_k", "DataMessageK", DataType.UINT8),
        (
            "data_message_minimum_interval",
            "DataMessageMinimumInterval",
            DataType.UINT16,
        ),
        ("data_message_maximum_interval", "DataMessageMaximumInterval", DataType.UINT8),
        (
            "data_message_timer_expirations",
            "DataMessageTimerExpirations",
            DataType.UINT16,
        ),
        ("control_message_k", "ControlMessageK", DataType.UINT8),
        (
            "control_message_minimum_interval",
            "ControlMessageMinimumInterval",
            DataType.UINT16,
        ),
        (
            "control_message_maximum_interval",
            "ControlMessageMaximumInterval",
            DataType.UINT8,
        ),
        (
            "control_message_timer_expirations",
            "ControlMessageTimerExpirations",
            DataType.UINT16,
        ),
    )
    """Attribute field names, XML tags and nested AXDR types."""
    _METHODS = ("Reset Label",)
    """Action labels in protocol index order."""
    _MAX_VERSION = 0
    """Highest supported interface version."""

    _XML_FIELDS = (
        ("ProactiveForwarding", "proactive_forwarding", "typed", None),
        ("Z", "z", "typed", None),
        ("TimeUnit", "time_unit", "typed", None),
        ("SeedEntryLifetime", "seed_entry_lifetime", "typed", None),
        ("DataMessageK", "data_message_k", "typed", None),
        ("DataMessageMinimumInterval", "data_message_minimum_interval", "typed", None),
        ("DataMessageMaximumInterval", "data_message_maximum_interval", "typed", None),
        (
            "DataMessageTimerExpirations",
            "data_message_timer_expirations",
            "typed",
            None,
        ),
        ("ControlMessageK", "control_message_k", "typed", None),
        (
            "ControlMessageMinimumInterval",
            "control_message_minimum_interval",
            "typed",
            None,
        ),
        (
            "ControlMessageMaximumInterval",
            "control_message_maximum_interval",
            "typed",
            None,
        ),
        (
            "ControlMessageTimerExpirations",
            "control_message_timer_expirations",
            "typed",
            None,
        ),
    )
    """Reference XML tags, canonical field paths and serialization modes."""

    def __init__(self, ln: str = "0.0.34.3.0.255", sn: int = 0) -> None:
        """Initialize protocol defaults.

        Args:
            ln: Six-component OBIS logical name, or None for an unassigned name.
            sn: Base address for short-name referencing; zero for logical names.
        """
        GXDLMSObject.__init__(self, ObjectType.MPL_DIAGNOSTIC, ln, sn)
        self.version = 0
        self.proactive_forwarding = False
        self.z = 0
        self.time_unit = 0
        self.seed_entry_lifetime = 0
        self.data_message_k = 0
        self.data_message_minimum_interval = 0
        self.data_message_maximum_interval = 0
        self.data_message_timer_expirations = 0
        self.control_message_k = 0
        self.control_message_minimum_interval = 0
        self.control_message_maximum_interval = 0
        self.control_message_timer_expirations = 0

    proactiveForwarding = _alias("proactive_forwarding", "proactiveForwarding")
    timeUnit = _alias("time_unit", "timeUnit")
    seedEntryLifetime = _alias("seed_entry_lifetime", "seedEntryLifetime")
    dataMessageK = _alias("data_message_k", "dataMessageK")
    dataMessageMinimumInterval = _alias(
        "data_message_minimum_interval", "dataMessageMinimumInterval"
    )
    dataMessageMaximumInterval = _alias(
        "data_message_maximum_interval", "dataMessageMaximumInterval"
    )
    dataMessageTimerExpirations = _alias(
        "data_message_timer_expirations", "dataMessageTimerExpirations"
    )
    controlMessageK = _alias("control_message_k", "controlMessageK")
    controlMessageMinimumInterval = _alias(
        "control_message_minimum_interval", "controlMessageMinimumInterval"
    )
    controlMessageMaximumInterval = _alias(
        "control_message_maximum_interval", "controlMessageMaximumInterval"
    )
    controlMessageTimerExpirations = _alias(
        "control_message_timer_expirations", "controlMessageTimerExpirations"
    )

    def reset(self, client):
        """Encode action 1 using client.method and return its request frames."""
        return client.method(self, 1, 0, DataType.INT8)

    def invoke(self, settings, e):
        """Apply the reference reset for an integer-zero parameter; deny other actions."""
        if (
            e.index != 1
            or not isinstance(e.parameters, int)
            or isinstance(e.parameters, bool)
            or e.parameters != 0
        ):
            e.error = ErrorCode.READ_WRITE_DENIED
            return None
        self.proactive_forwarding = 0
        self.z = 0
        self.time_unit = 0
        self.seed_entry_lifetime = 0
        self.data_message_k = 0
        self.data_message_minimum_interval = 0
        self.data_message_maximum_interval = 0
        self.data_message_timer_expirations = 0
        self.control_message_k = 0
        self.control_message_minimum_interval = 0
        self.control_message_maximum_interval = 0
        self.control_message_timer_expirations = 0
        return None
