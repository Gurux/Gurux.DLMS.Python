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
"""COSEM interface class 126: SchcLpwanSetup."""

from ._cosem_support import _CosemObject, _alias
from .GXDLMSObject import GXDLMSObject
from ..enums import DataType, ObjectType
from .gx_schc_compression_rule import GXSchcCompressionRule
from .gx_schc_fragmentation_parameters import GXSchcFragmentationParameters


class GXDLMSSchcLpwanSetup(_CosemObject):
    """Implement SchcLpwanSetup attributes and protocol serialization.

    Fields use snake_case; camelCase properties delegate with a
    DeprecationWarning. See the migration guide for interface aliases.
    """

    _ATTRIBUTES = (
        ("lpwan_reference", "LpwanReference", "logical_name"),
        (
            "compression_decompression_rules",
            "CompressionDecompressionRules",
            ("array", GXSchcCompressionRule),
        ),
        (
            "fragmentation_reassembly_parameters",
            "FragmentationReassemblyParameters",
            GXSchcFragmentationParameters,
        ),
    )
    """Attribute field names, XML tags and nested AXDR types."""
    _METHODS = ()
    """Action labels in protocol index order."""
    _MAX_VERSION = 0
    """Highest supported interface version."""

    _XML_FIELDS = (
        ("LpwanReference", "lpwan_reference", "typed", None),
        (
            "CompressionDecompressionRules",
            "compression_decompression_rules",
            "axdr",
            None,
        ),
        (
            "FragmentationReassemblyParameters",
            "fragmentation_reassembly_parameters",
            "typed",
            None,
        ),
    )
    """Reference XML tags, canonical field paths and serialization modes."""

    def __init__(self, ln: str = "0.0.25.12.0.255", sn: int = 0) -> None:
        """Initialize protocol defaults.

        Args:
            ln: Six-component OBIS logical name, or None for an unassigned name.
            sn: Base address for short-name referencing; zero for logical names.
        """
        GXDLMSObject.__init__(self, ObjectType.SCHC_LPWAN_SETUP, ln, sn)
        self.version = 0
        self.lpwan_reference = "0.0.0.0.0.0"
        self.compression_decompression_rules = []
        self.fragmentation_reassembly_parameters = GXSchcFragmentationParameters()

    lpwanReference = _alias("lpwan_reference", "lpwanReference")
    compressionDecompressionRules = _alias(
        "compression_decompression_rules", "compressionDecompressionRules"
    )
    fragmentationReassemblyParameters = _alias(
        "fragmentation_reassembly_parameters", "fragmentationReassemblyParameters"
    )
