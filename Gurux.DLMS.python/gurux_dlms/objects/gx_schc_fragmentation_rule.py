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
"""Typed fields for the GXSchcFragmentationRule COSEM structure."""

from ._cosem_support import _CosemStructure, _alias
from ..enums import DataType


# pylint: disable=too-many-instance-attributes
class GXSchcFragmentationRule(_CosemStructure):
    """Mutable protocol record; fields follow the .NET reference wire order."""

    _FIELDS = (
        ("rule_id", "RuleId", DataType.UINT8),
        ("rule_id_length", "RuleIdLength", DataType.UINT8),
        ("datagram_tag_length", "DatagramTagLength", DataType.UINT8),
        ("window_length", "WindowLength", DataType.UINT8),
        (
            "fragment_compressed_number_length",
            "FragmentCompressedNumberLength",
            DataType.UINT8,
        ),
        ("rcs_algorithm", "RcsAlgorithm", DataType.ENUM),
        ("reliability_mode", "ReliabilityMode", DataType.ENUM),
        ("retransmission_timer", "RetransmissionTimer", DataType.UINT16),
        ("inactivity_timer", "InactivityTimer", DataType.UINT16),
        ("maximum_ack_requests", "MaximumAckRequests", DataType.UINT8),
    )
    """Ordered field names, XML tags and AXDR type descriptors."""

    def __init__(self) -> None:
        """Initialize an independent record with the protocol defaults."""
        self.rule_id = 0
        self.rule_id_length = 0
        self.datagram_tag_length = 0
        self.window_length = 0
        self.fragment_compressed_number_length = 0
        self.rcs_algorithm = 0
        self.reliability_mode = 0
        self.retransmission_timer = 0
        self.inactivity_timer = 0
        self.maximum_ack_requests = 0

    ruleId = _alias("rule_id", "ruleId")
    ruleIdLength = _alias("rule_id_length", "ruleIdLength")
    datagramTagLength = _alias("datagram_tag_length", "datagramTagLength")
    windowLength = _alias("window_length", "windowLength")
    fragmentCompressedNumberLength = _alias(
        "fragment_compressed_number_length", "fragmentCompressedNumberLength"
    )
    rcsAlgorithm = _alias("rcs_algorithm", "rcsAlgorithm")
    reliabilityMode = _alias("reliability_mode", "reliabilityMode")
    retransmissionTimer = _alias("retransmission_timer", "retransmissionTimer")
    inactivityTimer = _alias("inactivity_timer", "inactivityTimer")
    maximumAckRequests = _alias("maximum_ack_requests", "maximumAckRequests")
