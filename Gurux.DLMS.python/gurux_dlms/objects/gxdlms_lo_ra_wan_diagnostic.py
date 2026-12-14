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
"""COSEM interface class 129: LoRaWanDiagnostic."""

from ._cosem_support import _CosemObject, _alias
from .GXDLMSObject import GXDLMSObject
from ..enums import DataType, ObjectType, ErrorCode


class GXDLMSLoRaWanDiagnostic(_CosemObject):
    """Implement LoRaWanDiagnostic attributes and protocol serialization.

    Fields use snake_case; camelCase properties delegate with a
    DeprecationWarning. See the migration guide for interface aliases.
    """

    _ATTRIBUTES = (
        ("internal_error_code", "InternalErrorCode", DataType.ENUM),
        (
            "out_frames_unconfirmed_counter",
            "OutFramesUnconfirmedCounter",
            DataType.UINT32,
        ),
        ("out_frames_confirmed_counter", "OutFramesConfirmedCounter", DataType.UINT32),
        (
            "in_frames_unconfirmed_counter",
            "InFramesUnconfirmedCounter",
            DataType.UINT32,
        ),
        ("in_frames_confirmed_counter", "InFramesConfirmedCounter", DataType.UINT32),
        ("in_mac_command_counter", "InMacCommandCounter", DataType.UINT32),
        ("in_mac_answer_error_counter", "InMacAnswerErrorCounter", DataType.UINT32),
        ("in_mac_ignored_counter", "InMacIgnoredCounter", DataType.UINT32),
        ("packet_error_rate", "PacketErrorRate", DataType.INT8),
        ("mean_rssi_rx1", "MeanRssiRx1", DataType.INT8),
        ("mean_snr_rx1", "MeanSnrRx1", DataType.INT8),
        ("mean_rssi_rx2", "MeanRssiRx2", DataType.INT8),
        ("mean_snr_rx2", "MeanSnrRx2", DataType.INT8),
    )
    """Attribute field names, XML tags and nested AXDR types."""
    _METHODS = ("Reset Label",)
    """Action labels in protocol index order."""
    _MAX_VERSION = 0
    """Highest supported interface version."""

    _XML_FIELDS = (
        ("InternalErrorCode", "internal_error_code", "typed", None),
        (
            "OutFramesUnconfirmedCounter",
            "out_frames_unconfirmed_counter",
            "typed",
            None,
        ),
        ("OutFramesConfirmedCounter", "out_frames_confirmed_counter", "typed", None),
        ("InFramesUnconfirmedCounter", "in_frames_unconfirmed_counter", "typed", None),
        ("InFramesConfirmedCounter", "in_frames_confirmed_counter", "typed", None),
        ("InMacCommandCounter", "in_mac_command_counter", "typed", None),
        ("InMacAnswerErrorCounter", "in_mac_answer_error_counter", "typed", None),
        ("InMacIgnoredCounter", "in_mac_ignored_counter", "typed", None),
        ("PacketErrorRate", "packet_error_rate", "typed", None),
        ("MeanRssiRx1", "mean_rssi_rx1", "typed", None),
        ("MeanSnrRx1", "mean_snr_rx1", "typed", None),
        ("MeanRssiRx2", "mean_rssi_rx2", "typed", None),
        ("MeanSnrRx2", "mean_snr_rx2", "typed", None),
    )
    """Reference XML tags, canonical field paths and serialization modes."""

    def __init__(self, ln: str = "0.0.25.15.0.255", sn: int = 0) -> None:
        """Initialize protocol defaults.

        Args:
            ln: Six-component OBIS logical name, or None for an unassigned name.
            sn: Base address for short-name referencing; zero for logical names.
        """
        GXDLMSObject.__init__(self, ObjectType.LORAWAN_DIAGNOSTIC, ln, sn)
        self.version = 0
        self.internal_error_code = 0
        self.out_frames_unconfirmed_counter = 0
        self.out_frames_confirmed_counter = 0
        self.in_frames_unconfirmed_counter = 0
        self.in_frames_confirmed_counter = 0
        self.in_mac_command_counter = 0
        self.in_mac_answer_error_counter = 0
        self.in_mac_ignored_counter = 0
        self.packet_error_rate = 0
        self.mean_rssi_rx1 = 0
        self.mean_snr_rx1 = 0
        self.mean_rssi_rx2 = 0
        self.mean_snr_rx2 = 0

    internalErrorCode = _alias("internal_error_code", "internalErrorCode")
    outFramesUnconfirmedCounter = _alias(
        "out_frames_unconfirmed_counter", "outFramesUnconfirmedCounter"
    )
    outFramesConfirmedCounter = _alias(
        "out_frames_confirmed_counter", "outFramesConfirmedCounter"
    )
    inFramesUnconfirmedCounter = _alias(
        "in_frames_unconfirmed_counter", "inFramesUnconfirmedCounter"
    )
    inFramesConfirmedCounter = _alias(
        "in_frames_confirmed_counter", "inFramesConfirmedCounter"
    )
    inMacCommandCounter = _alias("in_mac_command_counter", "inMacCommandCounter")
    inMacAnswerErrorCounter = _alias(
        "in_mac_answer_error_counter", "inMacAnswerErrorCounter"
    )
    inMacIgnoredCounter = _alias("in_mac_ignored_counter", "inMacIgnoredCounter")
    packetErrorRate = _alias("packet_error_rate", "packetErrorRate")
    meanRssiRx1 = _alias("mean_rssi_rx1", "meanRssiRx1")
    meanSnrRx1 = _alias("mean_snr_rx1", "meanSnrRx1")
    meanRssiRx2 = _alias("mean_rssi_rx2", "meanRssiRx2")
    meanSnrRx2 = _alias("mean_snr_rx2", "meanSnrRx2")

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
        self.out_frames_unconfirmed_counter = 0
        self.out_frames_confirmed_counter = 0
        self.in_frames_unconfirmed_counter = 0
        self.in_frames_confirmed_counter = 0
        self.in_mac_command_counter = 0
        self.in_mac_answer_error_counter = 0
        self.in_mac_ignored_counter = 0
        return None
