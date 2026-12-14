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
"""Typed fields for the GXLoRaWanModemVersions COSEM structure."""

from ..internal._GXLocalizer import _GXLocalizer

from ._cosem_support import _CosemStructure, _alias
from ..enums import DataType


class GXLoRaWanModemVersions(_CosemStructure):
    """Mutable protocol record; fields follow the .NET reference wire order."""

    _FIELDS = (
        ("hardware_version", "HardwareVersion", DataType.NONE),
        ("software_version", "SoftwareVersion", DataType.NONE),
        ("regional_parameters_version", "RegionalParametersVersion", DataType.NONE),
        ("protocol_version", "ProtocolVersion", DataType.NONE),
    )
    """Ordered field names, XML tags and AXDR type descriptors."""

    def __init__(self) -> None:
        """Initialize an independent record with the protocol defaults."""
        self.hardware_version = bytearray()
        self.software_version = bytearray()
        self.regional_parameters_version = bytearray()
        self.protocol_version = bytearray()

    hardwareVersion = _alias("hardware_version", "hardwareVersion")
    softwareVersion = _alias("software_version", "softwareVersion")
    regionalParametersVersion = _alias(
        "regional_parameters_version", "regionalParametersVersion"
    )
    protocolVersion = _alias("protocol_version", "protocolVersion")

    def to_value(self, version=1):
        """Return the four version CHOICEs; each must be visible text or octets."""
        from ._cosem_support import _structure

        values = [
            self.hardware_version,
            self.software_version,
            self.regional_parameters_version,
            self.protocol_version,
        ]
        if any(not isinstance(value, (str, bytes, bytearray)) for value in values):
            raise ValueError(
                _GXLocalizer.gettext(
                    "A modem version must be a visible string or octet string."
                )
            )
        return _structure(values)

    @classmethod
    def from_value(cls, value, settings=None):
        """Decode four version values and validate their protocol alternatives."""
        result = super(GXLoRaWanModemVersions, cls).from_value(value, settings)
        result.to_value()
        return result
