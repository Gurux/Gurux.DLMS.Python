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
"""COSEM interface class 50: SFSKPhyMacSetUp."""

from ._cosem_support import _CosemObject, _alias
from .GXDLMSObject import GXDLMSObject
from ..enums import DataType, ObjectType


class GXDLMSSFSKPhyMacSetUp(_CosemObject):
    """Implement SFSKPhyMacSetUp attributes and protocol serialization.

    Fields use snake_case; camelCase properties delegate with a
    DeprecationWarning. See the migration guide for interface aliases.
    """

    _ATTRIBUTES = (
        ("initiator_electrical_phase", "InitiatorElectricalPhase", DataType.ENUM),
        ("delta_electrical_phase", "DeltaElectricalPhase", DataType.ENUM),
        ("max_receiving_gain", "MaxReceivingGain", DataType.UINT8),
        ("max_transmitting_gain", "MaxTransmittingGain", DataType.UINT8),
        ("search_initiator_threshold", "SearchInitiatorThreshold", DataType.UINT8),
        (
            ("mark_frequency", "space_frequency"),
            "Frequency",
            (
                "structure",
                (
                    DataType.UINT32,
                    DataType.UINT32,
                ),
            ),
        ),
        ("mac_address", "MacAddress", DataType.UINT16),
        ("mac_group_addresses", "MacGroupAddresses", ("array", DataType.UINT16)),
        ("repeater", "Repeater", DataType.ENUM),
        ("repeater_status", "RepeaterStatus", DataType.BOOLEAN),
        ("min_delta_credit", "MinDeltaCredit", DataType.UINT8),
        ("initiator_mac_address", "InitiatorMacAddress", DataType.UINT16),
        ("synchronization_locked", "SynchronizationLocked", DataType.BOOLEAN),
        ("transmission_speed", "TransmissionSpeed", DataType.ENUM),
    )
    """Attribute field names, XML tags and nested AXDR types."""
    _METHODS = ()
    """Action labels in protocol index order."""
    _MAX_VERSION = 0
    """Highest supported interface version."""

    _XML_FIELDS = (
        ("InitiatorElectricalPhase", "initiator_electrical_phase", "named", None),
        ("DeltaElectricalPhase", "delta_electrical_phase", "named", None),
        ("MaxReceivingGain", "max_receiving_gain", "named", None),
        ("MaxTransmittingGain", "max_transmitting_gain", "named", None),
        ("SearchInitiatorThreshold", "search_initiator_threshold", "named", None),
        ("MarkFrequency", "mark_frequency", "named", None),
        ("SpaceFrequency", "space_frequency", "named", None),
        ("MacAddress", "mac_address", "named", None),
        ("MacGroupAddresses", "mac_group_addresses", "Value", None),
        ("Repeater", "repeater", "named", None),
        ("RepeaterStatus", "repeater_status", "named", None),
        ("MinDeltaCredit", "min_delta_credit", "named", None),
        ("InitiatorMacAddress", "initiator_mac_address", "named", None),
        ("SynchronizationLocked", "synchronization_locked", "named", None),
        ("TransmissionSpeed", "transmission_speed", "named", None),
    )
    """Reference XML tags, canonical field paths and serialization modes."""

    def __init__(self, ln: str = "0.0.26.0.0.255", sn: int = 0) -> None:
        """Initialize protocol defaults.

        Args:
            ln: Six-component OBIS logical name, or None for an unassigned name.
            sn: Base address for short-name referencing; zero for logical names.
        """
        GXDLMSObject.__init__(self, ObjectType.SFSK_PHY_MAC_SETUP, ln, sn)
        self.version = 0
        self.initiator_electrical_phase = 0
        self.delta_electrical_phase = 0
        self.max_receiving_gain = 0
        self.max_transmitting_gain = 0
        self.search_initiator_threshold = 0
        self.mark_frequency = 0
        self.space_frequency = 0
        self.mac_address = 0
        self.mac_group_addresses = []
        self.repeater = 0
        self.repeater_status = False
        self.min_delta_credit = 0
        self.initiator_mac_address = 0
        self.synchronization_locked = False
        self.transmission_speed = 0

    initiatorElectricalPhase = _alias(
        "initiator_electrical_phase", "initiatorElectricalPhase"
    )
    deltaElectricalPhase = _alias("delta_electrical_phase", "deltaElectricalPhase")
    maxReceivingGain = _alias("max_receiving_gain", "maxReceivingGain")
    maxTransmittingGain = _alias("max_transmitting_gain", "maxTransmittingGain")
    searchInitiatorThreshold = _alias(
        "search_initiator_threshold", "searchInitiatorThreshold"
    )
    markFrequency = _alias("mark_frequency", "markFrequency")
    spaceFrequency = _alias("space_frequency", "spaceFrequency")
    macAddress = _alias("mac_address", "macAddress")
    macGroupAddresses = _alias("mac_group_addresses", "macGroupAddresses")
    repeaterStatus = _alias("repeater_status", "repeaterStatus")
    minDeltaCredit = _alias("min_delta_credit", "minDeltaCredit")
    initiatorMacAddress = _alias("initiator_mac_address", "initiatorMacAddress")
    synchronizationLocked = _alias("synchronization_locked", "synchronizationLocked")
    transmissionSpeed = _alias("transmission_speed", "transmissionSpeed")
