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
"""COSEM interface class 141: HsplcCpasSetup."""

from ._cosem_support import _CosemObject, _alias
from .GXDLMSObject import GXDLMSObject
from ..enums import DataType, ObjectType


class GXDLMSHsplcCpasSetup(_CosemObject):
    """Implement HsplcCpasSetup attributes and protocol serialization.

    Fields use snake_case; camelCase properties delegate with a
    DeprecationWarning. See the migration guide for interface aliases.
    """

    _ATTRIBUTES = (
        ("cpas_address", "CpasAddress", DataType.UINT64),
        ("cpas_ether_type", "CpasEtherType", DataType.UINT16),
        ("master_station_cpas_address", "MasterStationCpasAddress", DataType.UINT64),
    )
    """Attribute field names, XML tags and nested AXDR types."""
    _METHODS = ()
    """Action labels in protocol index order."""
    _MAX_VERSION = 0
    """Highest supported interface version."""

    _XML_FIELDS = (
        ("CpasAddress", "cpas_address", "named", None),
        ("CpasEtherType", "cpas_ether_type", "named", None),
        ("MasterStationCpasAddress", "master_station_cpas_address", "named", None),
    )
    """Reference XML tags, canonical field paths and serialization modes."""

    def __init__(self, ln: str = "0.0.33.1.0.255", sn: int = 0) -> None:
        """Initialize protocol defaults.

        Args:
            ln: Six-component OBIS logical name, or None for an unassigned name.
            sn: Base address for short-name referencing; zero for logical names.
        """
        GXDLMSObject.__init__(self, ObjectType.HSPLC_CPAS_SETUP, ln, sn)
        self.version = 0
        self.cpas_address = 0
        self.cpas_ether_type = 0
        self.master_station_cpas_address = 0

    cpasAddress = _alias("cpas_address", "cpasAddress")
    cpasEtherType = _alias("cpas_ether_type", "cpasEtherType")
    masterStationCpasAddress = _alias(
        "master_station_cpas_address", "masterStationCpasAddress"
    )
