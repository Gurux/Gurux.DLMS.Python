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
"""Typed fields for the GXLoRaWanMulticastParameters COSEM structure."""

from ._cosem_support import _CosemStructure, _alias
from ..enums import DataType
from ..GXDateTime import GXDateTime


# pylint: disable=too-many-instance-attributes
class GXLoRaWanMulticastParameters(_CosemStructure):
    """Mutable protocol record; fields follow the .NET reference wire order."""

    _FIELDS = (
        ("address", "Address", DataType.UINT32),
        ("key", "Key", DataType.OCTET_STRING),
        ("minimum_frame_counter", "MinimumFrameCounter", DataType.UINT32),
        ("maximum_frame_counter", "MaximumFrameCounter", DataType.UINT32),
        ("start_time", "StartTime", DataType.DATETIME),
        ("duration", "Duration", DataType.UINT16),
        ("class_", "Class", DataType.ENUM),
        ("downlink_data_rate", "DownlinkDataRate", DataType.UINT8),
        ("downlink_frequency", "DownlinkFrequency", DataType.UINT32),
    )
    """Ordered field names, XML tags and AXDR type descriptors."""

    def __init__(self) -> None:
        """Initialize an independent record with the protocol defaults."""
        self.address = 0
        self.key = bytearray()
        self.minimum_frame_counter = 0
        self.maximum_frame_counter = 0
        self.start_time = GXDateTime()
        self.duration = 0
        self.class_ = 0
        self.downlink_data_rate = 0
        self.downlink_frequency = 0

    minimumFrameCounter = _alias("minimum_frame_counter", "minimumFrameCounter")
    maximumFrameCounter = _alias("maximum_frame_counter", "maximumFrameCounter")
    startTime = _alias("start_time", "startTime")
    downlinkDataRate = _alias("downlink_data_rate", "downlinkDataRate")
    downlinkFrequency = _alias("downlink_frequency", "downlinkFrequency")
