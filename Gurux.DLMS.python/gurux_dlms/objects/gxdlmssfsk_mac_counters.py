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
"""COSEM interface class 53: SFSKMacCounters."""

from ._cosem_support import _CosemObject, _alias
from .GXDLMSObject import GXDLMSObject
from ..enums import DataType, ObjectType


class GXDLMSSFSKMacCounters(_CosemObject):
    """Implement SFSKMacCounters attributes and protocol serialization.

    Fields use snake_case; camelCase properties delegate with a
    DeprecationWarning. See the migration guide for interface aliases.
    """

    _ATTRIBUTES = (
        (
            "synchronization_register",
            "SynchronizationRegister",
            (
                "array",
                (
                    "structure",
                    (
                        DataType.UINT16,
                        DataType.UINT32,
                    ),
                ),
            ),
        ),
        (
            (
                "physical_layer_desynchronization",
                "time_out_not_addressed_desynchronization",
                "time_out_frame_not_ok_desynchronization",
                "write_request_desynchronization",
                "wrong_initiator_desynchronization",
            ),
            "Desynchronization",
            (
                "structure",
                (
                    DataType.UINT32,
                    DataType.UINT32,
                    DataType.UINT32,
                    DataType.UINT32,
                    DataType.UINT32,
                ),
            ),
        ),
        (
            "broadcast_frames_counter",
            "BroadcastFramesCounter",
            (
                "array",
                (
                    "structure",
                    (
                        DataType.UINT16,
                        DataType.UINT32,
                    ),
                ),
            ),
        ),
        ("repetitions_counter", "RepetitionsCounter", DataType.UINT32),
        ("transmissions_counter", "TransmissionsCounter", DataType.UINT32),
        ("crc_ok_frames_counter", "CrcOkFramesCounter", DataType.UINT32),
        ("crc_n_ok_frames_counter", "CrcNOkFramesCounter", DataType.UINT32),
    )
    """Attribute field names, XML tags and nested AXDR types."""
    _METHODS = ("Reset",)
    """Action labels in protocol index order."""
    _MAX_VERSION = 0
    """Highest supported interface version."""

    _XML_FIELDS = (
        ("SynchronizationRegisters", "synchronization_register", "named", None),
        (
            "PhysicalLayerDesynchronization",
            "physical_layer_desynchronization",
            "named",
            None,
        ),
        (
            "TimeOutNotAddressedDesynchronization",
            "time_out_not_addressed_desynchronization",
            "named",
            None,
        ),
        (
            "TimeOutFrameNotOkDesynchronization",
            "time_out_frame_not_ok_desynchronization",
            "named",
            None,
        ),
        (
            "WriteRequestDesynchronization",
            "write_request_desynchronization",
            "named",
            None,
        ),
        (
            "WrongInitiatorDesynchronization",
            "wrong_initiator_desynchronization",
            "named",
            None,
        ),
        ("BroadcastFramesCounters", "broadcast_frames_counter", "named", None),
        ("RepetitionsCounter", "repetitions_counter", "named", None),
        ("TransmissionsCounter", "transmissions_counter", "named", None),
        ("CrcOkFramesCounter", "crc_ok_frames_counter", "named", None),
        ("CrcNOkFramesCounter", "crc_n_ok_frames_counter", "named", None),
    )
    """Reference XML tags, canonical field paths and serialization modes."""

    def __init__(self, ln: str = "0.0.26.3.0.255", sn: int = 0) -> None:
        """Initialize protocol defaults.

        Args:
            ln: Six-component OBIS logical name, or None for an unassigned name.
            sn: Base address for short-name referencing; zero for logical names.
        """
        GXDLMSObject.__init__(self, ObjectType.SFSK_MAC_COUNTERS, ln, sn)
        self.version = 0
        self.synchronization_register = []
        self.physical_layer_desynchronization = 0
        self.time_out_not_addressed_desynchronization = 0
        self.time_out_frame_not_ok_desynchronization = 0
        self.write_request_desynchronization = 0
        self.wrong_initiator_desynchronization = 0
        self.broadcast_frames_counter = []
        self.repetitions_counter = 0
        self.transmissions_counter = 0
        self.crc_ok_frames_counter = 0
        self.crc_n_ok_frames_counter = 0

    synchronizationRegister = _alias(
        "synchronization_register", "synchronizationRegister"
    )
    physicalLayerDesynchronization = _alias(
        "physical_layer_desynchronization", "physicalLayerDesynchronization"
    )
    timeOutNotAddressedDesynchronization = _alias(
        "time_out_not_addressed_desynchronization",
        "timeOutNotAddressedDesynchronization",
    )
    timeOutFrameNotOkDesynchronization = _alias(
        "time_out_frame_not_ok_desynchronization", "timeOutFrameNotOkDesynchronization"
    )
    writeRequestDesynchronization = _alias(
        "write_request_desynchronization", "writeRequestDesynchronization"
    )
    wrongInitiatorDesynchronization = _alias(
        "wrong_initiator_desynchronization", "wrongInitiatorDesynchronization"
    )
    broadcastFramesCounter = _alias(
        "broadcast_frames_counter", "broadcastFramesCounter"
    )
    repetitionsCounter = _alias("repetitions_counter", "repetitionsCounter")
    transmissionsCounter = _alias("transmissions_counter", "transmissionsCounter")
    crcOkFramesCounter = _alias("crc_ok_frames_counter", "crcOkFramesCounter")
    crcNOkFramesCounter = _alias("crc_n_ok_frames_counter", "crcNOkFramesCounter")
