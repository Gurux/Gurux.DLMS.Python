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
"""Typed fields for the GXDLMSHybridRfPosEntry COSEM structure."""

from ._cosem_support import _CosemStructure, _alias
from ..enums import DataType


# pylint: disable=too-many-instance-attributes
class GXDLMSHybridRfPosEntry(_CosemStructure):
    """Mutable protocol record; fields follow the .NET reference wire order."""

    _FIELDS = (
        ("short_address", "ShortAddress", DataType.UINT16),
        ("forward_lqi", "ForwardLqi", DataType.UINT8),
        ("reverse_lqi", "ReverseLqi", DataType.UINT8),
        ("duty_cycle", "DutyCycle", DataType.UINT8),
        ("forward_tx_power_offset", "ForwardTxPowerOffset", DataType.UINT8),
        ("reverse_tx_power_offset", "ReverseTxPowerOffset", DataType.UINT8),
        ("pos_valid_time", "PosValidTime", DataType.UINT8),
        ("slot_number", "SlotNumber", DataType.UINT16),
        ("offset", "Offset", DataType.UINT8),
        ("clock_drift", "ClockDrift", DataType.UINT8),
        ("timing_accuracy", "TimingAccuracy", DataType.UINT8),
        ("reverse_lqi_valid_time", "ReverseLqiValidTime", DataType.UINT8),
    )
    """Ordered field names, XML tags and AXDR type descriptors."""

    def __init__(self) -> None:
        """Initialize an independent record with the protocol defaults."""
        self.short_address = 0
        self.forward_lqi = 0
        self.reverse_lqi = 0
        self.duty_cycle = 0
        self.forward_tx_power_offset = 0
        self.reverse_tx_power_offset = 0
        self.pos_valid_time = 0
        self.slot_number = 0
        self.offset = 0
        self.clock_drift = 0
        self.timing_accuracy = 0
        self.reverse_lqi_valid_time = 0

    shortAddress = _alias("short_address", "shortAddress")
    forwardLqi = _alias("forward_lqi", "forwardLqi")
    reverseLqi = _alias("reverse_lqi", "reverseLqi")
    dutyCycle = _alias("duty_cycle", "dutyCycle")
    forwardTxPowerOffset = _alias("forward_tx_power_offset", "forwardTxPowerOffset")
    reverseTxPowerOffset = _alias("reverse_tx_power_offset", "reverseTxPowerOffset")
    posValidTime = _alias("pos_valid_time", "posValidTime")
    slotNumber = _alias("slot_number", "slotNumber")
    clockDrift = _alias("clock_drift", "clockDrift")
    timingAccuracy = _alias("timing_accuracy", "timingAccuracy")
    reverseLqiValidTime = _alias("reverse_lqi_valid_time", "reverseLqiValidTime")
