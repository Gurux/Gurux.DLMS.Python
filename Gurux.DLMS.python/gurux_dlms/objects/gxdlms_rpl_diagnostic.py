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
"""COSEM interface class 97: RplDiagnostic."""

from ._cosem_support import _CosemObject, _alias
from .GXDLMSObject import GXDLMSObject
from ..enums import DataType, ObjectType, ErrorCode


class GXDLMSRplDiagnostic(_CosemObject):
    """Implement RplDiagnostic attributes and protocol serialization.

    Fields use snake_case; camelCase properties delegate with a
    DeprecationWarning. See the migration guide for interface aliases.
    """

    _ATTRIBUTES = (
        ("rpl_instance_id", "RplInstanceId", DataType.UINT8),
        ("dodag_version_number", "DodagVersionNumber", DataType.UINT8),
        ("dodag_rank", "DodagRank", DataType.INT16),
        ("grounded", "Grounded", DataType.BOOLEAN),
        ("mode_of_operation", "ModeOfOperation", DataType.ENUM),
        ("dodag_preference", "DodagPreference", DataType.UINT8),
        (
            "dodag_destination_advertisement_trigger_sequence_number",
            "DodagDestinationAdvertisementTriggerSequenceNumber",
            DataType.UINT8,
        ),
        ("dodag_id", "DodagId", DataType.OCTET_STRING),
    )
    """Attribute field names, XML tags and nested AXDR types."""
    _METHODS = ("Reset Label",)
    """Action labels in protocol index order."""
    _MAX_VERSION = 0
    """Highest supported interface version."""

    _XML_FIELDS = (
        ("RplInstanceId", "rpl_instance_id", "typed", None),
        ("DodagVersionNumber", "dodag_version_number", "typed", None),
        ("DodagRank", "dodag_rank", "typed", None),
        ("Grounded", "grounded", "typed", None),
        ("ModeOfOperation", "mode_of_operation", "typed", None),
        ("DodagPreference", "dodag_preference", "typed", None),
        (
            "DodagDestinationAdvertisementTriggerSequenceNumber",
            "dodag_destination_advertisement_trigger_sequence_number",
            "typed",
            None,
        ),
        ("DodagId", "dodag_id", "typed", None),
    )
    """Reference XML tags, canonical field paths and serialization modes."""

    def __init__(self, ln: str = "0.0.34.2.0.255", sn: int = 0) -> None:
        """Initialize protocol defaults.

        Args:
            ln: Six-component OBIS logical name, or None for an unassigned name.
            sn: Base address for short-name referencing; zero for logical names.
        """
        GXDLMSObject.__init__(self, ObjectType.RPL_DIAGNOSTIC, ln, sn)
        self.version = 0
        self.rpl_instance_id = 191
        self.dodag_version_number = 0
        self.dodag_rank = 0
        self.grounded = False
        self.mode_of_operation = 0
        self.dodag_preference = 0
        self.dodag_destination_advertisement_trigger_sequence_number = 0
        self.dodag_id = bytearray()

    rplInstanceId = _alias("rpl_instance_id", "rplInstanceId")
    dodagVersionNumber = _alias("dodag_version_number", "dodagVersionNumber")
    dodagRank = _alias("dodag_rank", "dodagRank")
    modeOfOperation = _alias("mode_of_operation", "modeOfOperation")
    dodagPreference = _alias("dodag_preference", "dodagPreference")
    dodagDestinationAdvertisementTriggerSequenceNumber = _alias(
        "dodag_destination_advertisement_trigger_sequence_number",
        "dodagDestinationAdvertisementTriggerSequenceNumber",
    )
    dodagId = _alias("dodag_id", "dodagId")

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
        self.rpl_instance_id = 191
        self.dodag_version_number = 0
        self.dodag_rank = 0
        self.grounded = 0
        self.mode_of_operation = 0
        self.dodag_preference = 0
        self.dodag_destination_advertisement_trigger_sequence_number = 0
        self.dodag_id = []
        return None
