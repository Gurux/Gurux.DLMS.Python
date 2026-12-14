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
"""COSEM interface class 127: SchcLpwanDiagnostic."""

from ._cosem_support import _CosemObject, _alias
from .GXDLMSObject import GXDLMSObject
from ..enums import DataType, ObjectType, ErrorCode


class GXDLMSSchcLpwanDiagnostic(_CosemObject):
    """Implement SchcLpwanDiagnostic attributes and protocol serialization.

    Fields use snake_case; camelCase properties delegate with a
    DeprecationWarning. See the migration guide for interface aliases.
    """

    _ATTRIBUTES = (
        ("packets_tx_counter", "PacketsTxCounter", DataType.UINT32),
        ("packets_rx_counter", "PacketsRxCounter", DataType.UINT32),
        ("fragments_tx_counter", "FragmentsTxCounter", DataType.UINT32),
        ("fragments_rx_counter", "FragmentsRxCounter", DataType.UINT32),
        ("ack_tx_counter", "AckTxCounter", DataType.UINT32),
        ("ack_rx_counter", "AckRxCounter", DataType.UINT32),
    )
    """Attribute field names, XML tags and nested AXDR types."""
    _METHODS = ("Reset Label",)
    """Action labels in protocol index order."""
    _MAX_VERSION = 0
    """Highest supported interface version."""

    _XML_FIELDS = (
        ("PacketsTxCounter", "packets_tx_counter", "typed", None),
        ("PacketsRxCounter", "packets_rx_counter", "typed", None),
        ("FragmentsTxCounter", "fragments_tx_counter", "typed", None),
        ("FragmentsRxCounter", "fragments_rx_counter", "typed", None),
        ("AckTxCounter", "ack_tx_counter", "typed", None),
        ("AckRxCounter", "ack_rx_counter", "typed", None),
    )
    """Reference XML tags, canonical field paths and serialization modes."""

    def __init__(self, ln: str = "0.0.25.13.0.255", sn: int = 0) -> None:
        """Initialize protocol defaults.

        Args:
            ln: Six-component OBIS logical name, or None for an unassigned name.
            sn: Base address for short-name referencing; zero for logical names.
        """
        GXDLMSObject.__init__(self, ObjectType.SCHC_LPWAN_DIAGNOSTIC, ln, sn)
        self.version = 0
        self.packets_tx_counter = 0
        self.packets_rx_counter = 0
        self.fragments_tx_counter = 0
        self.fragments_rx_counter = 0
        self.ack_tx_counter = 0
        self.ack_rx_counter = 0

    packetsTxCounter = _alias("packets_tx_counter", "packetsTxCounter")
    packetsRxCounter = _alias("packets_rx_counter", "packetsRxCounter")
    fragmentsTxCounter = _alias("fragments_tx_counter", "fragmentsTxCounter")
    fragmentsRxCounter = _alias("fragments_rx_counter", "fragmentsRxCounter")
    ackTxCounter = _alias("ack_tx_counter", "ackTxCounter")
    ackRxCounter = _alias("ack_rx_counter", "ackRxCounter")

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
        self.packets_tx_counter = 0
        self.packets_rx_counter = 0
        self.fragments_tx_counter = 0
        self.fragments_rx_counter = 0
        self.ack_tx_counter = 0
        self.ack_rx_counter = 0
        return None
