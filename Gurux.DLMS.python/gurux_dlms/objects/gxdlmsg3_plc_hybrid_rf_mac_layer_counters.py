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
"""COSEM interface class 160: G3PlcHybridRfMacLayerCounters."""

from ._cosem_support import _CosemObject, _alias
from .GXDLMSObject import GXDLMSObject
from ..enums import DataType, ObjectType, ErrorCode


class GXDLMSG3PlcHybridRfMacLayerCounters(_CosemObject):
    """Implement G3PlcHybridRfMacLayerCounters attributes and protocol serialization.

    Fields use snake_case; camelCase properties delegate with a
    DeprecationWarning. See the migration guide for interface aliases.
    """

    _ATTRIBUTES = (
        ("mac_retry_count_rf", "MacRetryCountRf", DataType.UINT32),
        ("mac_multiple_retry_count_rf", "MacMultipleRetryCountRf", DataType.UINT32),
        ("mac_tx_fail_count_rf", "MacTxFailCountRf", DataType.UINT32),
        ("mac_tx_success_count_rf", "MacTxSuccessCountRf", DataType.UINT32),
        ("mac_fcs_error_count_rf", "MacFcsErrorCountRf", DataType.UINT32),
        ("mac_security_failure_count_rf", "MacSecurityFailureCountRf", DataType.UINT32),
        ("mac_duplicate_frame_count_rf", "MacDuplicateFrameCountRf", DataType.UINT32),
        ("mac_rx_success_count_rf", "MacRxSuccessCountRf", DataType.UINT32),
    )
    """Attribute field names, XML tags and nested AXDR types."""
    _METHODS = ("Reset Label",)
    """Action labels in protocol index order."""
    _MAX_VERSION = 0
    """Highest supported interface version."""

    _XML_FIELDS = (
        ("MacRetryCountRf", "mac_retry_count_rf", "named", None),
        ("MacMultipleRetryCountRf", "mac_multiple_retry_count_rf", "named", None),
        ("MacTxFailCountRf", "mac_tx_fail_count_rf", "named", None),
        ("MacTxSuccessCountRf", "mac_tx_success_count_rf", "named", None),
        ("MacFcsErrorCountRf", "mac_fcs_error_count_rf", "named", None),
        ("MacSecurityFailureCountRf", "mac_security_failure_count_rf", "named", None),
        ("MacDuplicateFrameCountRf", "mac_duplicate_frame_count_rf", "named", None),
        ("MacRxSuccessCountRf", "mac_rx_success_count_rf", "named", None),
    )
    """Reference XML tags, canonical field paths and serialization modes."""

    def __init__(self, ln: str = "0.0.29.3.0.255", sn: int = 0) -> None:
        """Initialize protocol defaults.

        Args:
            ln: Six-component OBIS logical name, or None for an unassigned name.
            sn: Base address for short-name referencing; zero for logical names.
        """
        GXDLMSObject.__init__(
            self, ObjectType.G3_PLC_HYBRID_RF_MAC_LAYER_COUNTERS, ln, sn
        )
        self.version = 0
        self.mac_retry_count_rf = 0
        self.mac_multiple_retry_count_rf = 0
        self.mac_tx_fail_count_rf = 0
        self.mac_tx_success_count_rf = 0
        self.mac_fcs_error_count_rf = 0
        self.mac_security_failure_count_rf = 0
        self.mac_duplicate_frame_count_rf = 0
        self.mac_rx_success_count_rf = 0

    macRetryCountRf = _alias("mac_retry_count_rf", "macRetryCountRf")
    macMultipleRetryCountRf = _alias(
        "mac_multiple_retry_count_rf", "macMultipleRetryCountRf"
    )
    macTxFailCountRf = _alias("mac_tx_fail_count_rf", "macTxFailCountRf")
    macTxSuccessCountRf = _alias("mac_tx_success_count_rf", "macTxSuccessCountRf")
    macFcsErrorCountRf = _alias("mac_fcs_error_count_rf", "macFcsErrorCountRf")
    macSecurityFailureCountRf = _alias(
        "mac_security_failure_count_rf", "macSecurityFailureCountRf"
    )
    macDuplicateFrameCountRf = _alias(
        "mac_duplicate_frame_count_rf", "macDuplicateFrameCountRf"
    )
    macRxSuccessCountRf = _alias("mac_rx_success_count_rf", "macRxSuccessCountRf")

    def reset(self, client):
        """Encode action 1 using client.method and return its request frames."""
        return client.method(self, 1, 0, DataType.INT8)

    def invoke(self, settings, e):
        """Reset all RF counters for action one and an integer-zero parameter."""
        if e.index != 1:
            e.error = ErrorCode.READ_WRITE_DENIED
        elif (
            not isinstance(e.parameters, int)
            or isinstance(e.parameters, bool)
            or e.parameters != 0
        ):
            e.error = ErrorCode.UNMATCHED_TYPE
        else:
            for name, _, _ in self._ATTRIBUTES:
                setattr(self, name, 0)
        return None
