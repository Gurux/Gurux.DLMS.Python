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
"""COSEM interface class 30: DataProtection."""

from ._cosem_support import _CosemObject, _alias
from .GXDLMSObject import GXDLMSObject
from ..enums import DataType, ObjectType
from .gxdlms_data_protection_parameter import GXDLMSDataProtectionParameter


class GXDLMSDataProtection(_CosemObject):
    """Implement DataProtection attributes and protocol serialization.

    Fields use snake_case; camelCase properties delegate with a
    DeprecationWarning. See the migration guide for interface aliases.
    """

    _ATTRIBUTES = (
        ("buffer", "Buffer", DataType.OCTET_STRING),
        ("objects", "Objects", "protected_objects"),
        ("get_parameters", "GetParameters", ("array", GXDLMSDataProtectionParameter)),
        ("set_parameters", "SetParameters", ("array", GXDLMSDataProtectionParameter)),
        ("required_protection", "RequiredProtection", DataType.ENUM),
    )
    """Attribute field names, XML tags and nested AXDR types."""
    _METHODS = (
        "GetProtectedAttributes",
        "SetProtectedAttributes",
        "InvokeProtectedMethod",
    )
    """Action labels in protocol index order."""
    _MAX_VERSION = 0
    """Highest supported interface version."""

    _XML_FIELDS = (
        ("Buffer", "buffer", "named", None),
        ("Objects", "objects", "named", None),
        ("GetParameters", "get_parameters", "named", None),
        ("SetParameters", "set_parameters", "named", None),
        ("RequiredProtection", "required_protection", "named", None),
    )
    """Reference XML tags, canonical field paths and serialization modes."""

    def __init__(self, ln: str = "0.0.43.2.0.255", sn: int = 0) -> None:
        """Initialize protocol defaults.

        Args:
            ln: Six-component OBIS logical name, or None for an unassigned name.
            sn: Base address for short-name referencing; zero for logical names.
        """
        GXDLMSObject.__init__(self, ObjectType.DATA_PROTECTION, ln, sn)
        self.version = 0
        self.buffer = bytearray()
        self.objects = []
        self.get_parameters = []
        self.set_parameters = []
        self.required_protection = 0

    getParameters = _alias("get_parameters", "getParameters")
    setParameters = _alias("set_parameters", "setParameters")
    requiredProtection = _alias("required_protection", "requiredProtection")
