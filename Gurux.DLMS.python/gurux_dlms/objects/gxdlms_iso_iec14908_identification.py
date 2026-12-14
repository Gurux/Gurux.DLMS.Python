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
"""COSEM interface class 130: IsoIec14908Identification."""

from ._cosem_support import _CosemObject, _alias
from .GXDLMSObject import GXDLMSObject
from ..enums import DataType, ObjectType


class GXDLMSIsoIec14908Identification(_CosemObject):
    """Implement IsoIec14908Identification attributes and protocol serialization.

    Fields use snake_case; camelCase properties delegate with a
    DeprecationWarning. See the migration guide for interface aliases.
    """

    _ATTRIBUTES = (
        ("node_id", "NodeId", DataType.UINT8),
        ("subnet_id", "SubnetId", DataType.UINT8),
        ("domain_id", "DomainId", DataType.OCTET_STRING),
        ("program_id", "ProgramId", DataType.OCTET_STRING),
        ("unique_node_id", "UniqueNodeId", DataType.OCTET_STRING),
    )
    """Attribute field names, XML tags and nested AXDR types."""
    _METHODS = ()
    """Action labels in protocol index order."""
    _MAX_VERSION = 0
    """Highest supported interface version."""

    _XML_FIELDS = (
        ("NodeId", "node_id", "named", None),
        ("SubnetId", "subnet_id", "named", None),
        ("DomainId", "domain_id", "named", None),
        ("ProgramId", "program_id", "named", None),
        ("UniqueNodeId", "unique_node_id", "named", None),
    )
    """Reference XML tags, canonical field paths and serialization modes."""

    def __init__(self, ln: str = "0.0.32.0.0.255", sn: int = 0) -> None:
        """Initialize protocol defaults.

        Args:
            ln: Six-component OBIS logical name, or None for an unassigned name.
            sn: Base address for short-name referencing; zero for logical names.
        """
        GXDLMSObject.__init__(self, ObjectType.ISO_IEC14908_IDENTIFICATION, ln, sn)
        self.version = 0
        self.node_id = 1
        self.subnet_id = 1
        self.domain_id = bytearray(3)
        self.program_id = bytearray(8)
        self.unique_node_id = bytearray(6)

    nodeId = _alias("node_id", "nodeId")
    subnetId = _alias("subnet_id", "subnetId")
    domainId = _alias("domain_id", "domainId")
    programId = _alias("program_id", "programId")
    uniqueNodeId = _alias("unique_node_id", "uniqueNodeId")
