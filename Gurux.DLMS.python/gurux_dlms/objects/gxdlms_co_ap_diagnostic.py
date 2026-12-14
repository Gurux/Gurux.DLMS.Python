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
"""COSEM interface class 153: CoAPDiagnostic."""

from ._cosem_support import _CosemObject, _alias
from .GXDLMSObject import GXDLMSObject
from ..enums import DataType, ObjectType
from .gx_coap_bt_counter import GXCoapBtCounter
from .gx_coap_capture_time import GXCoapCaptureTime
from .gx_coap_messages_counter import GXCoapMessagesCounter
from .gx_coap_request_response_counter import GXCoapRequestResponseCounter


class GXDLMSCoAPDiagnostic(_CosemObject):
    """Implement CoAPDiagnostic attributes and protocol serialization.

    Fields use snake_case; camelCase properties delegate with a
    DeprecationWarning. See the migration guide for interface aliases.
    """

    _ATTRIBUTES = (
        ("messages_counter", "MessagesCounter", GXCoapMessagesCounter),
        (
            "request_response_counter",
            "RequestResponseCounter",
            GXCoapRequestResponseCounter,
        ),
        ("bt_counter", "BtCounter", GXCoapBtCounter),
        ("capture_time", "CaptureTime", GXCoapCaptureTime),
    )
    """Attribute field names, XML tags and nested AXDR types."""
    _METHODS = ("Reset",)
    """Action labels in protocol index order."""
    _MAX_VERSION = 0
    """Highest supported interface version."""

    _XML_FIELDS = (
        ("Tx", "messages_counter.tx", "named", None),
        ("Rx", "messages_counter.rx", "named", None),
        ("TxResend", "messages_counter.tx_resend", "named", None),
        ("TxReset", "messages_counter.tx_reset", "named", None),
        ("RxReset", "messages_counter.rx_reset", "named", None),
        ("TxAck", "messages_counter.tx_ack", "named", None),
        ("RxAck", "messages_counter.rx_ack", "named", None),
        ("RxDrop", "messages_counter.rx_drop", "named", None),
        ("TxNonPiggybacked", "messages_counter.tx_non_piggybacked", "named", None),
        ("MaxRtxExceeded", "messages_counter.max_rtx_exceeded", "named", None),
        ("RxRequests", "request_response_counter.rx_requests", "named", None),
        ("TxRequests", "request_response_counter.tx_requests", "named", None),
        ("RxResponse", "request_response_counter.rx_response", "named", None),
        ("TxResponse", "request_response_counter.tx_response", "named", None),
        ("TxClientError", "request_response_counter.tx_client_error", "named", None),
        ("RxClientError", "request_response_counter.rx_client_error", "named", None),
        ("TxServerError", "request_response_counter.tx_server_error", "named", None),
        ("RxServerError", "request_response_counter.rx_server_error", "named", None),
        ("TransferStarted", "bt_counter.block_wise_transfer_started", "named", None),
        (
            "TransferCompleted",
            "bt_counter.block_wise_transfer_completed",
            "named",
            None,
        ),
        ("TransferTimeout", "bt_counter.block_wise_transfer_timeout", "named", None),
        ("AttributeId", "capture_time.attribute_id", "named", None),
        ("TimeStamp", "capture_time.time_stamp", "named", None),
    )
    """Reference XML tags, canonical field paths and serialization modes."""

    def __init__(self, ln: str = "0.0.25.17.0.255", sn: int = 0) -> None:
        """Initialize protocol defaults.

        Args:
            ln: Six-component OBIS logical name, or None for an unassigned name.
            sn: Base address for short-name referencing; zero for logical names.
        """
        GXDLMSObject.__init__(self, ObjectType.COAP_DIAGNOSTIC, ln, sn)
        self.version = 0
        self.messages_counter = GXCoapMessagesCounter()
        self.request_response_counter = GXCoapRequestResponseCounter()
        self.bt_counter = GXCoapBtCounter()
        self.capture_time = GXCoapCaptureTime()

    messagesCounter = _alias("messages_counter", "messagesCounter")
    requestResponseCounter = _alias(
        "request_response_counter", "requestResponseCounter"
    )
    btCounter = _alias("bt_counter", "btCounter")
    captureTime = _alias("capture_time", "captureTime")

    def reset(self, client):
        """Encode action 1 using client.method and return its request frames."""
        return client.method(self, 1, 0, DataType.INT8)
