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
"""Typed fields for the GXCoapMessagesCounter COSEM structure."""

from ._cosem_support import _CosemStructure, _alias
from ..enums import DataType


# pylint: disable=too-many-instance-attributes
class GXCoapMessagesCounter(_CosemStructure):
    """Mutable protocol record; fields follow the .NET reference wire order."""

    _FIELDS = (
        ("tx", "Tx", DataType.UINT32),
        ("rx", "Rx", DataType.UINT32),
        ("tx_resend", "TxResend", DataType.UINT32),
        ("tx_reset", "TxReset", DataType.UINT32),
        ("rx_reset", "RxReset", DataType.UINT32),
        ("tx_ack", "TxAck", DataType.UINT32),
        ("rx_ack", "RxAck", DataType.UINT32),
        ("rx_drop", "RxDrop", DataType.UINT32),
        ("tx_non_piggybacked", "TxNonPiggybacked", DataType.UINT32),
        ("max_rtx_exceeded", "MaxRtxExceeded", DataType.UINT32),
    )
    """Ordered field names, XML tags and AXDR type descriptors."""

    def __init__(self) -> None:
        """Initialize an independent record with the protocol defaults."""
        self.tx = 0
        self.rx = 0
        self.tx_resend = 0
        self.tx_reset = 0
        self.rx_reset = 0
        self.tx_ack = 0
        self.rx_ack = 0
        self.rx_drop = 0
        self.tx_non_piggybacked = 0
        self.max_rtx_exceeded = 0

    txResend = _alias("tx_resend", "txResend")
    txReset = _alias("tx_reset", "txReset")
    rxReset = _alias("rx_reset", "rxReset")
    txAck = _alias("tx_ack", "txAck")
    rxAck = _alias("rx_ack", "rxAck")
    rxDrop = _alias("rx_drop", "rxDrop")
    txNonPiggybacked = _alias("tx_non_piggybacked", "txNonPiggybacked")
    maxRtxExceeded = _alias("max_rtx_exceeded", "maxRtxExceeded")
