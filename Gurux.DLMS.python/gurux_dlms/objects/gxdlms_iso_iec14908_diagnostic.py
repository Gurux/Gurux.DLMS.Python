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
"""COSEM interface class 133: IsoIec14908Diagnostic."""

from ..internal._GXLocalizer import _GXLocalizer

from ._cosem_support import _convert, _CosemObject, _alias
from .GXDLMSObject import GXDLMSObject
from ..enums import DataType, ObjectType, ErrorCode


class GXDLMSIsoIec14908Diagnostic(_CosemObject):
    """Implement IsoIec14908Diagnostic attributes and protocol serialization.

    Fields use snake_case; camelCase properties delegate with a
    DeprecationWarning. See the migration guide for interface aliases.
    """

    _ATTRIBUTES = (
        ("plc_signal_quality_status", "PlcSignalQualityStatus", DataType.ENUM),
        ("com_module_state", "ComModuleState", DataType.ENUM),
        ("received_message_status", "ReceivedMessageStatus", DataType.UINT8),
        ("no_receive_buffer", "NoReceiveBuffer", DataType.UINT16),
        ("transmit_no_data", "TransmitNoData", DataType.UINT16),
        ("backlog_overflows", "BacklogOverflows", DataType.UINT16),
        ("late_ack", "LateAck", DataType.UINT16),
        ("frequency_invalid", "FrequencyInvalid", DataType.UINT16),
    )
    """Attribute field names, XML tags and nested AXDR types."""
    _METHODS = ("Reset",)
    _VERSION_COUNTS = (9, 0)
    """Action labels in protocol index order."""
    _MAX_VERSION = 1
    """Highest supported interface version."""

    _XML_FIELDS = (
        ("PlcSignalQualityStatus", "plc_signal_quality_status", "named", None),
        ("ComModuleState", "com_module_state", "named", None),
        ("ReceivedMessageStatus", "received_message_status", "named", None),
        ("NoReceiveBuffer", "no_receive_buffer", "named", None),
        ("TransmitNoData", "transmit_no_data", "named", None),
        ("BacklogOverflows", "backlog_overflows", "named", None),
        ("LateAck", "late_ack", "named", None),
        ("FrequencyInvalid", "frequency_invalid", "named", None),
        ("DefaultNoReceiveBuffer", "reset_defaults.0", "named", DataType.UINT32),
        ("DefaultTransmitNoData", "reset_defaults.1", "named", DataType.UINT32),
        ("DefaultBacklogOverflows", "reset_defaults.2", "named", DataType.UINT32),
        ("DefaultLateAck", "reset_defaults.3", "named", DataType.UINT32),
        ("DefaultFrequencyInvalid", "reset_defaults.4", "named", DataType.UINT32),
    )
    """Reference XML tags, canonical field paths and serialization modes."""

    def __init__(self, ln: str = "0.0.32.3.0.255", sn: int = 0) -> None:
        """Initialize protocol defaults.

        Args:
            ln: Six-component OBIS logical name, or None for an unassigned name.
            sn: Base address for short-name referencing; zero for logical names.
        """
        GXDLMSObject.__init__(self, ObjectType.ISO_IEC14908_DIAGNOSTIC, ln, sn)
        self.version = 1
        self.plc_signal_quality_status = 0
        self.com_module_state = 0
        self.received_message_status = 0
        self.no_receive_buffer = 0
        self.transmit_no_data = 0
        self.backlog_overflows = 0
        self.late_ack = 0
        self.frequency_invalid = 0
        self.reset_defaults = [0] * 5

    plcSignalQualityStatus = _alias(
        "plc_signal_quality_status", "plcSignalQualityStatus"
    )
    comModuleState = _alias("com_module_state", "comModuleState")
    receivedMessageStatus = _alias("received_message_status", "receivedMessageStatus")
    noReceiveBuffer = _alias("no_receive_buffer", "noReceiveBuffer")
    transmitNoData = _alias("transmit_no_data", "transmitNoData")
    backlogOverflows = _alias("backlog_overflows", "backlogOverflows")
    lateAck = _alias("late_ack", "lateAck")
    frequencyInvalid = _alias("frequency_invalid", "frequencyInvalid")
    resetDefaults = _alias("reset_defaults", "resetDefaults")

    def reset(self, client):
        """Encode action 1 using client.method and return its request frames."""
        return client.method(self, 1, 0, DataType.INT8)

    def invoke(self, settings, e):
        """Reset counters after validating the action index and integer-zero parameter."""
        if e.index != 1 or self.get_method_count() == 0:
            e.error = ErrorCode.READ_WRITE_DENIED
            return None
        if (
            not isinstance(e.parameters, int)
            or isinstance(e.parameters, bool)
            or e.parameters != 0
        ):
            e.error = ErrorCode.UNMATCHED_TYPE
            return None
        fields = [
            "no_receive_buffer",
            "transmit_no_data",
            "backlog_overflows",
            "late_ack",
            "frequency_invalid",
        ]
        try:
            if self.reset_defaults is None or len(self.reset_defaults) != len(fields):
                raise ValueError(_GXLocalizer.gettext("Invalid reset defaults."))
            values = [
                _convert(
                    dict((name, dt) for name, _, dt in self._ATTRIBUTES)[name], value
                )
                for name, value in zip(fields, self.reset_defaults)
            ]
        except (ValueError, TypeError, OverflowError):
            e.error = ErrorCode.UNMATCHED_TYPE
            return None
        for name, value in zip(fields, values):
            setattr(self, name, value)
        return None
