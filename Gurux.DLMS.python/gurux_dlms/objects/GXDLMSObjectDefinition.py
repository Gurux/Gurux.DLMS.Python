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
"""Public protocol APIs for GXDLMSObjectDefinition; obsolete spellings remain compatible."""

from .._api_migration import _migrated_attribute


# pylint: disable=too-few-public-methods
class GXDLMSObjectDefinition:
    """Protocol state and operations for GXDLMSObjectDefinition."""

    def __init__(self, ot=None, ln=None):
        """
        Constructor
        """
        self.object_type = ot
        self.logical_name = ln

    def __str__(self):
        """Return the existing textual representation of this protocol value."""
        return str(self.object_type) + " " + self.logical_name

    logical_name, logicalName = _migrated_attribute("logicalName", "logical_name")
    object_type, objectType = _migrated_attribute("objectType", "object_type")
