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
"""COSEM interface class 132: IsoIec14908Status."""

from ..internal._GXLocalizer import _GXLocalizer

from ._cosem_support import _convert, _CosemObject, _alias
from .GXDLMSObject import GXDLMSObject
from ..enums import DataType, ObjectType, ErrorCode


class GXDLMSIsoIec14908Status(_CosemObject):
    """Implement IsoIec14908Status attributes and protocol serialization.

    Fields use snake_case; camelCase properties delegate with a
    DeprecationWarning. See the migration guide for interface aliases.
    """

    _ATTRIBUTES = (
        ("transmission_errors", "TransmissionErrors", DataType.UINT16),
        ("transmit_tx_failure", "TransmitTxFailure", DataType.UINT16),
        ("transmit_tx_retries", "TransmitTxRetries", DataType.UINT16),
        ("receive_tx_full", "ReceiveTxFull", DataType.UINT16),
        ("lost_messages", "LostMessages", DataType.UINT16),
        ("missed_messages", "MissedMessages", DataType.UINT16),
        ("layer2_received", "Layer2Received", DataType.UINT16),
        ("layer3_received", "Layer3Received", DataType.UINT16),
        ("messages_received", "MessagesReceived", DataType.UINT32),
        ("messages_validated", "MessagesValidated", DataType.UINT32),
    )
    """Attribute field names, XML tags and nested AXDR types."""
    _METHODS = ("Reset",)
    _VERSION_COUNTS = (11, 0)
    """Action labels in protocol index order."""
    _MAX_VERSION = 1
    """Highest supported interface version."""

    _XML_FIELDS = (
        ("TransmissionErrors", "transmission_errors", "named", None),
        ("TransmitTxFailure", "transmit_tx_failure", "named", None),
        ("TransmitTxRetries", "transmit_tx_retries", "named", None),
        ("ReceiveTxFull", "receive_tx_full", "named", None),
        ("LostMessages", "lost_messages", "named", None),
        ("MissedMessages", "missed_messages", "named", None),
        ("Layer2Received", "layer2_received", "named", None),
        ("Layer3Received", "layer3_received", "named", None),
        ("MessagesReceived", "messages_received", "named", None),
        ("MessagesValidated", "messages_validated", "named", None),
        ("DefaultTransmissionErrors", "reset_defaults.0", "named", DataType.UINT32),
        ("DefaultTransmitTxFailure", "reset_defaults.1", "named", DataType.UINT32),
        ("DefaultTransmitTxRetries", "reset_defaults.2", "named", DataType.UINT32),
        ("DefaultReceiveTxFull", "reset_defaults.3", "named", DataType.UINT32),
        ("DefaultLostMessages", "reset_defaults.4", "named", DataType.UINT32),
        ("DefaultMissedMessages", "reset_defaults.5", "named", DataType.UINT32),
        ("DefaultLayer2Received", "reset_defaults.6", "named", DataType.UINT32),
        ("DefaultLayer3Received", "reset_defaults.7", "named", DataType.UINT32),
        ("DefaultMessagesReceived", "reset_defaults.8", "named", DataType.UINT32),
        ("DefaultMessagesValidated", "reset_defaults.9", "named", DataType.UINT32),
    )
    """Reference XML tags, canonical field paths and serialization modes."""

    def __init__(self, ln: str = "0.0.32.2.0.255", sn: int = 0) -> None:
        """Initialize protocol defaults.

        Args:
            ln: Six-component OBIS logical name, or None for an unassigned name.
            sn: Base address for short-name referencing; zero for logical names.
        """
        GXDLMSObject.__init__(self, ObjectType.ISO_IEC14908_STATUS, ln, sn)
        self.version = 1
        self.transmission_errors = 0
        self.transmit_tx_failure = 0
        self.transmit_tx_retries = 0
        self.receive_tx_full = 0
        self.lost_messages = 0
        self.missed_messages = 0
        self.layer2_received = 0
        self.layer3_received = 0
        self.messages_received = 0
        self.messages_validated = 0
        self.reset_defaults = [0] * 10

    transmissionErrors = _alias("transmission_errors", "transmissionErrors")
    transmitTxFailure = _alias("transmit_tx_failure", "transmitTxFailure")
    transmitTxRetries = _alias("transmit_tx_retries", "transmitTxRetries")
    receiveTxFull = _alias("receive_tx_full", "receiveTxFull")
    lostMessages = _alias("lost_messages", "lostMessages")
    missedMessages = _alias("missed_messages", "missedMessages")
    layer2Received = _alias("layer2_received", "layer2Received")
    layer3Received = _alias("layer3_received", "layer3Received")
    messagesReceived = _alias("messages_received", "messagesReceived")
    messagesValidated = _alias("messages_validated", "messagesValidated")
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
        fields = [name for name, _, _ in self._ATTRIBUTES]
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
