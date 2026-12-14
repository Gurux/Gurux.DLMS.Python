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
"""COSEM interface class 58: Iec8802LlcType2Setup."""

from ._cosem_support import _CosemObject, _alias
from .GXDLMSObject import GXDLMSObject
from ..enums import DataType, ObjectType


class GXDLMSIec8802LlcType2Setup(_CosemObject):
    """Implement Iec8802LlcType2Setup attributes and protocol serialization.

    Fields use snake_case; camelCase properties delegate with a
    DeprecationWarning. See the migration guide for interface aliases.
    """

    _ATTRIBUTES = (
        ("transmit_window_size_k", "TransmitWindowSizeK", DataType.UINT8),
        ("transmit_window_size_rw", "TransmitWindowSizeRW", DataType.UINT8),
        ("maximum_octets_pdu", "MaximumOctetsPdu", DataType.UINT16),
        ("maximum_number_transmissions", "MaximumNumberTransmissions", DataType.UINT8),
        ("acknowledgement_timer", "AcknowledgementTimer", DataType.UINT16),
        ("bit_timer", "BitTimer", DataType.UINT16),
        ("reject_timer", "RejectTimer", DataType.UINT16),
        ("busy_state_timer", "BusyStateTimer", DataType.UINT16),
    )
    """Attribute field names, XML tags and nested AXDR types."""
    _METHODS = ()
    """Action labels in protocol index order."""
    _MAX_VERSION = 0
    """Highest supported interface version."""

    _XML_FIELDS = (
        ("TransmitWindowSizeK", "transmit_window_size_k", "named", None),
        ("TransmitWindowSizeRW", "transmit_window_size_rw", "named", None),
        ("MaximumOctetsPdu", "maximum_octets_pdu", "named", None),
        ("MaximumNumberTransmissions", "maximum_number_transmissions", "named", None),
        ("AcknowledgementTimer", "acknowledgement_timer", "named", None),
        ("BitTimer", "bit_timer", "named", None),
        ("RejectTimer", "reject_timer", "named", None),
        ("BusyStateTimer", "busy_state_timer", "named", None),
    )
    """Reference XML tags, canonical field paths and serialization modes."""

    def __init__(self, ln: str = "0.0.27.1.0.255", sn: int = 0) -> None:
        """Initialize protocol defaults.

        Args:
            ln: Six-component OBIS logical name, or None for an unassigned name.
            sn: Base address for short-name referencing; zero for logical names.
        """
        GXDLMSObject.__init__(self, ObjectType.IEC8802_LLC_TYPE2_SETUP, ln, sn)
        self.version = 0
        self.transmit_window_size_k = 1
        self.transmit_window_size_rw = 1
        self.maximum_octets_pdu = 128
        self.maximum_number_transmissions = 0
        self.acknowledgement_timer = 0
        self.bit_timer = 0
        self.reject_timer = 0
        self.busy_state_timer = 0

    transmitWindowSizeK = _alias("transmit_window_size_k", "transmitWindowSizeK")
    transmitWindowSizeRW = _alias("transmit_window_size_rw", "transmitWindowSizeRW")
    maximumOctetsPdu = _alias("maximum_octets_pdu", "maximumOctetsPdu")
    maximumNumberTransmissions = _alias(
        "maximum_number_transmissions", "maximumNumberTransmissions"
    )
    acknowledgementTimer = _alias("acknowledgement_timer", "acknowledgementTimer")
    bitTimer = _alias("bit_timer", "bitTimer")
    rejectTimer = _alias("reject_timer", "rejectTimer")
    busyStateTimer = _alias("busy_state_timer", "busyStateTimer")
