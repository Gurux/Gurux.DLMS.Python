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
"""Public protocol APIs for GXDLMSCaptureObject; obsolete spellings remain compatible."""

from .._api_migration import _keyword_aliases, _migrated_attribute

from .GXDLMSRestriction import GXDLMSRestriction


###Python 2 requires this
# pylint: disable=bad-option-value,old-style-class,too-few-public-methods
class GXDLMSCaptureObject:
    #
    # Constructor.
    #
    # aindex: Attribute index.
    # dIndex: Data index.
    #
    """Protocol state and operations for GXDLMSCaptureObject."""

    @_keyword_aliases({"aIndex": "a_index", "dIndex": "d_index"})
    def __init__(self, a_index=0, d_index=0):
        """Initialize GXDLMSCaptureObject with the supplied configuration."""
        self.attribute_index = a_index
        self.data_index = d_index
        self.restriction = GXDLMSRestriction()
        self.columns = []

    attribute_index, attributeIndex = _migrated_attribute(
        "attributeIndex", "attribute_index"
    )
    data_index, dataIndex = _migrated_attribute("dataIndex", "data_index")
