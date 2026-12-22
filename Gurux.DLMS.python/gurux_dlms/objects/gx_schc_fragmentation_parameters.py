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
"""Typed fields for the GXSchcFragmentationParameters COSEM structure."""

from ._cosem_support import _CosemStructure, _alias
from ..enums import DataType
from .gx_schc_fragmentation_rule import GXSchcFragmentationRule


# pylint: disable=too-many-instance-attributes
class GXSchcFragmentationParameters(_CosemStructure):
    """Mutable protocol record; fields follow the .NET reference wire order."""

    _FIELDS = (
        ("rule_id_scheme", "RuleIdScheme", DataType.ENUM),
        ("maximum_packet_size", "MaximumPacketSize", DataType.UINT16),
        ("padding_layer2_word_size", "PaddingLayer2WordSize", DataType.UINT8),
        ("padding_bits_value", "PaddingBitsValue", DataType.UINT8),
        ("delay_after_transmission", "DelayAfterTransmission", DataType.UINT16),
        (
            "interleaved_packet_transmission",
            "InterleavedPacketTransmission",
            DataType.BOOLEAN,
        ),
        ("window_size", "WindowSize", DataType.UINT8),
        ("rule_parameters", "RuleParameters", ("array", GXSchcFragmentationRule)),
    )
    """Ordered field names, XML tags and AXDR type descriptors."""

    def __init__(self) -> None:
        """Initialize an independent record with the protocol defaults."""
        self.rule_id_scheme = 0
        self.maximum_packet_size = 0
        self.padding_layer2_word_size = 0
        self.padding_bits_value = 0
        self.delay_after_transmission = 0
        self.interleaved_packet_transmission = False
        self.window_size = 0
        self.rule_parameters = []

    ruleIdScheme = _alias("rule_id_scheme", "ruleIdScheme")
    maximumPacketSize = _alias("maximum_packet_size", "maximumPacketSize")
    paddingLayer2WordSize = _alias("padding_layer2_word_size", "paddingLayer2WordSize")
    paddingBitsValue = _alias("padding_bits_value", "paddingBitsValue")
    delayAfterTransmission = _alias(
        "delay_after_transmission", "delayAfterTransmission"
    )
    interleavedPacketTransmission = _alias(
        "interleaved_packet_transmission", "interleavedPacketTransmission"
    )
    windowSize = _alias("window_size", "windowSize")
    ruleParameters = _alias("rule_parameters", "ruleParameters")
