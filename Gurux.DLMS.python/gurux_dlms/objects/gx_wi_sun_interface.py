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
"""Typed fields for the GXWiSunInterface COSEM structure."""

from ._cosem_support import _CosemStructure, _alias
from ..enums import DataType


# pylint: disable=too-many-instance-attributes
class GXWiSunInterface(_CosemStructure):
    """Mutable protocol record; fields follow the .NET reference wire order."""

    _FIELDS = (
        ("description", "Description", DataType.OCTET_STRING),
        ("physical_address", "PhysicalAddress", DataType.OCTET_STRING),
        ("in_octets", "InOctets", DataType.UINT32),
        ("in_unicast_packets", "InUnicastPackets", DataType.UINT32),
        ("in_non_unicast_packets", "InNonUnicastPackets", DataType.UINT32),
        ("in_errors", "InErrors", DataType.UINT32),
        ("in_unknown_protocols", "InUnknownProtocols", DataType.UINT32),
        ("out_octets", "OutOctets", DataType.UINT32),
        ("out_unicast_packets", "OutUnicastPackets", DataType.UINT32),
        ("out_non_unicast_packets", "OutNonUnicastPackets", DataType.UINT32),
        ("out_errors", "OutErrors", DataType.UINT32),
        ("out_queue_length", "OutQueueLength", DataType.UINT32),
    )
    """Ordered field names, XML tags and AXDR type descriptors."""

    def __init__(self) -> None:
        """Initialize an independent record with the protocol defaults."""
        self.description = bytearray()
        self.physical_address = bytearray()
        self.in_octets = 0
        self.in_unicast_packets = 0
        self.in_non_unicast_packets = 0
        self.in_errors = 0
        self.in_unknown_protocols = 0
        self.out_octets = 0
        self.out_unicast_packets = 0
        self.out_non_unicast_packets = 0
        self.out_errors = 0
        self.out_queue_length = 0

    physicalAddress = _alias("physical_address", "physicalAddress")
    inOctets = _alias("in_octets", "inOctets")
    inUnicastPackets = _alias("in_unicast_packets", "inUnicastPackets")
    inNonUnicastPackets = _alias("in_non_unicast_packets", "inNonUnicastPackets")
    inErrors = _alias("in_errors", "inErrors")
    inUnknownProtocols = _alias("in_unknown_protocols", "inUnknownProtocols")
    outOctets = _alias("out_octets", "outOctets")
    outUnicastPackets = _alias("out_unicast_packets", "outUnicastPackets")
    outNonUnicastPackets = _alias("out_non_unicast_packets", "outNonUnicastPackets")
    outErrors = _alias("out_errors", "outErrors")
    outQueueLength = _alias("out_queue_length", "outQueueLength")
