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
"""COSEM interface class 96: WiSunDiagnostic."""

from ._cosem_support import _CosemObject, _alias
from .GXDLMSObject import GXDLMSObject
from ..enums import DataType, ObjectType, ErrorCode
from .gx_wi_sun_interface import GXWiSunInterface
from .gx_wi_sun_neighbour import GXWiSunNeighbour
from .gx_wi_sun_transmission import GXWiSunTransmission


class GXDLMSWiSunDiagnostic(_CosemObject):
    """Implement WiSunDiagnostic attributes and protocol serialization.

    Fields use snake_case; camelCase properties delegate with a
    DeprecationWarning. See the migration guide for interface aliases.
    """

    _ATTRIBUTES = (
        ("system_description", "SystemDescription", DataType.OCTET_STRING),
        ("interface_number", "InterfaceNumber", DataType.INT8),
        ("interface_table", "InterfaceTable", ("array", GXWiSunInterface)),
        (
            "neighbour_table_information",
            "NeighbourTableInformation",
            ("array", GXWiSunNeighbour),
        ),
        (
            "transmission_information",
            "TransmissionInformation",
            ("array", GXWiSunTransmission),
        ),
    )
    """Attribute field names, XML tags and nested AXDR types."""
    _METHODS = ("Reset Label",)
    """Action labels in protocol index order."""
    _MAX_VERSION = 0
    """Highest supported interface version."""

    _XML_FIELDS = (
        ("SystemDescription", "system_description", "typed", None),
        ("InterfaceNumber", "interface_number", "typed", None),
        ("InterfaceTable", "interface_table", "typed", None),
        ("NeighbourTableInformation", "neighbour_table_information", "typed", None),
        ("TransmissionInformation", "transmission_information", "typed", None),
    )
    """Reference XML tags, canonical field paths and serialization modes."""

    def __init__(self, ln: str = "0.0.34.1.0.255", sn: int = 0) -> None:
        """Initialize protocol defaults.

        Args:
            ln: Six-component OBIS logical name, or None for an unassigned name.
            sn: Base address for short-name referencing; zero for logical names.
        """
        GXDLMSObject.__init__(self, ObjectType.WI_SUN_DIAGNOSTIC, ln, sn)
        self.version = 0
        self.system_description = bytearray()
        self.interface_number = 1
        self.interface_table = []
        self.neighbour_table_information = []
        self.transmission_information = []

    systemDescription = _alias("system_description", "systemDescription")
    interfaceNumber = _alias("interface_number", "interfaceNumber")
    interfaceTable = _alias("interface_table", "interfaceTable")
    neighbourTableInformation = _alias(
        "neighbour_table_information", "neighbourTableInformation"
    )
    transmissionInformation = _alias(
        "transmission_information", "transmissionInformation"
    )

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
        self.system_description = []
        self.interface_number = 0
        self.interface_table.clear()
        return None
