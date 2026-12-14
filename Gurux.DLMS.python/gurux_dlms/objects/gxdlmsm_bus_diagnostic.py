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
"""COSEM interface class 77: MBusDiagnostic."""

from ._cosem_support import _CosemObject, _alias
from .GXDLMSObject import GXDLMSObject
from ..enums import DataType, ObjectType
from .gx_broadcast_frame_counter import GXBroadcastFrameCounter
from .gx_capture_time import GXCaptureTime


class GXDLMSMBusDiagnostic(_CosemObject):
    """Implement MBusDiagnostic attributes and protocol serialization.

    Fields use snake_case; camelCase properties delegate with a
    DeprecationWarning. See the migration guide for interface aliases.
    """

    _ATTRIBUTES = (
        ("received_signal_strength", "ReceivedSignalStrength", DataType.UINT8),
        ("channel_id", "ChannelId", DataType.UINT8),
        ("link_status", "LinkStatus", DataType.ENUM),
        ("broadcast_frames", "BroadcastFrames", ("array", GXBroadcastFrameCounter)),
        ("transmissions", "Transmissions", DataType.UINT32),
        ("received_frames", "ReceivedFrames", DataType.UINT32),
        ("failed_received_frames", "FailedReceivedFrames", DataType.UINT32),
        ("capture_time", "CaptureTime", GXCaptureTime),
    )
    """Attribute field names, XML tags and nested AXDR types."""
    _METHODS = ("Reset",)
    """Action labels in protocol index order."""
    _MAX_VERSION = 0
    """Highest supported interface version."""

    _XML_FIELDS = (
        ("ReceivedSignalStrength", "received_signal_strength", "named", None),
        ("ChannelId", "channel_id", "named", None),
        ("LinkStatus", "link_status", "named", None),
        ("BroadcastFrames", "broadcast_frames", "named", None),
        ("Transmissions", "transmissions", "named", None),
        ("ReceivedFrames", "received_frames", "named", None),
        ("FailedReceivedFrames", "failed_received_frames", "named", None),
        ("CaptureTime", "capture_time", "named", None),
    )
    """Reference XML tags, canonical field paths and serialization modes."""

    def __init__(self, ln: str = "0.0.24.9.0.255", sn: int = 0) -> None:
        """Initialize protocol defaults.

        Args:
            ln: Six-component OBIS logical name, or None for an unassigned name.
            sn: Base address for short-name referencing; zero for logical names.
        """
        GXDLMSObject.__init__(self, ObjectType.MBUS_DIAGNOSTIC, ln, sn)
        self.version = 0
        self.received_signal_strength = 0
        self.channel_id = 0
        self.link_status = 0
        self.broadcast_frames = []
        self.transmissions = 0
        self.received_frames = 0
        self.failed_received_frames = 0
        self.capture_time = GXCaptureTime()

    receivedSignalStrength = _alias(
        "received_signal_strength", "receivedSignalStrength"
    )
    channelId = _alias("channel_id", "channelId")
    linkStatus = _alias("link_status", "linkStatus")
    broadcastFrames = _alias("broadcast_frames", "broadcastFrames")
    receivedFrames = _alias("received_frames", "receivedFrames")
    failedReceivedFrames = _alias("failed_received_frames", "failedReceivedFrames")
    captureTime = _alias("capture_time", "captureTime")

    def reset(self, client):
        """Encode action 1 using client.method and return its request frames."""
        return client.method(self, 1, 0, DataType.INT8)
