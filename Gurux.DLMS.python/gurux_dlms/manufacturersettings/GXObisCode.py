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
"""Public protocol APIs for GXObisCode; obsolete spellings remain compatible."""

from .._api_migration import _migrated_attribute

from ..enums import ObjectType
from .GXAttributeCollection import GXAttributeCollection


class GXObisCode:
    # pylint: disable=too-few-public-methods

    #
    # Constructor.
    #
    # ln: Logical name.
    # ot: Object type.
    # index: Attribute index.
    #
    """Protocol state and operations for GXObisCode."""

    def __init__(self, ln=None, ot=ObjectType.NONE, index=0, desc=None):
        """Initialize independent protocol state using the supplied configuration."""
        self.version = 0
        self.attribute_index = index
        self.logical_name = ln
        self.description = desc
        self.object_type = ot
        self.attributes = GXAttributeCollection(self)
        self.attributes.parent = self
        # UI data types.
        self.ui_data_type = None

    def __str__(self):
        """Return the existing textual representation of this protocol value."""
        return str(self.object_type)

    attribute_index, attributeIndex = _migrated_attribute(
        "attributeIndex", "attribute_index"
    )
    logical_name, logicalName = _migrated_attribute("logicalName", "logical_name")
    object_type, objectType = _migrated_attribute("objectType", "object_type")
    ui_data_type, uiDataType = _migrated_attribute("uiDataType", "ui_data_type")
