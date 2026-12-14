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
"""Public protocol APIs for GXDLMSMonitoredValue; obsolete spellings remain compatible."""

from .._api_migration import _api_value, _migrated_attribute

from ..enums import ObjectType


###Python 2 requires this
# pylint: disable=bad-option-value,old-style-class,too-few-public-methods
class GXDLMSMonitoredValue:
    #
    # Constructor.
    #
    """Protocol state and operations for GXDLMSMonitoredValue."""

    def __init__(self):
        """Initialize independent protocol state using the supplied configuration."""
        self.object_type = ObjectType.NONE
        self.logical_name = None
        self.attribute_index = 0

    def update(self, value, index):
        """Update the stored reference using the supplied object and attribute index."""
        self.object_type = _api_value(value, "object_type", "objectType")
        self.logical_name = _api_value(value, "logical_name", "logicalName")
        self.attribute_index = index

    def __str__(self):
        """Return the existing textual representation of this protocol value."""
        return (
            str(self.object_type)
            + " "
            + self.logical_name
            + " "
            + str(self.attribute_index)
        )

    attribute_index, attributeIndex = _migrated_attribute(
        "attributeIndex", "attribute_index"
    )
    logical_name, logicalName = _migrated_attribute("logicalName", "logical_name")
    object_type, objectType = _migrated_attribute("objectType", "object_type")
