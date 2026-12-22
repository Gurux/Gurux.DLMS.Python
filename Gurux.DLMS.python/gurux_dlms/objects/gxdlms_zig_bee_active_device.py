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
"""Typed fields for the GXDLMSZigBeeActiveDevice COSEM structure."""

from ._cosem_support import _CosemStructure, _alias
from ..enums import DataType
from ..GXBitString import GXBitString
from ..GXDateTime import GXDateTime


# pylint: disable=too-many-instance-attributes
class GXDLMSZigBeeActiveDevice(_CosemStructure):
    """Mutable protocol record; fields follow the .NET reference wire order."""

    _FIELDS = (
        ("mac_address", "MacAddress", DataType.OCTET_STRING),
        ("status", "Status", DataType.BITSTRING),
        ("max_rssi", "MaxRssi", DataType.INT8),
        ("average_rssi", "AverageRssi", DataType.INT8),
        ("min_rssi", "MinRssi", DataType.INT8),
        ("max_lqi", "MaxLqi", DataType.UINT8),
        ("average_lqi", "AverageLqi", DataType.UINT8),
        ("min_lqi", "MinLqi", DataType.UINT8),
        ("last_communication", "LastCommunication", "datetime_octets"),
        ("number_of_hops", "NumberOfHops", DataType.UINT8),
        ("transmission_failures", "TransmissionFailures", DataType.UINT8),
        ("transmission_successes", "TransmissionSuccesses", DataType.UINT8),
        ("application_version", "ApplicationVersion", DataType.UINT8),
        ("stack_version", "StackVersion", DataType.UINT8),
    )
    """Ordered field names, XML tags and AXDR type descriptors."""

    def __init__(self) -> None:
        """Initialize an independent record with the protocol defaults."""
        self.mac_address = bytearray(8)
        self.status = GXBitString("00000000")
        self.max_rssi = 0
        self.average_rssi = 0
        self.min_rssi = 0
        self.max_lqi = 0
        self.average_lqi = 0
        self.min_lqi = 0
        self.last_communication = GXDateTime()
        self.number_of_hops = 0
        self.transmission_failures = 0
        self.transmission_successes = 0
        self.application_version = 0
        self.stack_version = 0

    macAddress = _alias("mac_address", "macAddress")
    maxRssi = _alias("max_rssi", "maxRssi")
    averageRssi = _alias("average_rssi", "averageRssi")
    minRssi = _alias("min_rssi", "minRssi")
    maxLqi = _alias("max_lqi", "maxLqi")
    averageLqi = _alias("average_lqi", "averageLqi")
    minLqi = _alias("min_lqi", "minLqi")
    lastCommunication = _alias("last_communication", "lastCommunication")
    numberOfHops = _alias("number_of_hops", "numberOfHops")
    transmissionFailures = _alias("transmission_failures", "transmissionFailures")
    transmissionSuccesses = _alias("transmission_successes", "transmissionSuccesses")
    applicationVersion = _alias("application_version", "applicationVersion")
    stackVersion = _alias("stack_version", "stackVersion")
