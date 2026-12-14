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
"""Public protocol APIs for GXWriteItem; obsolete spellings remain compatible."""

from ._api_migration import _keyword_aliases, _migrated_attribute

from .enums import DataType


# pylint: disable=bad-option-value,old-style-class,too-few-public-methods
class GXWriteItem:
    #
    # Constructor.
    #
    # @param object
    #            Object to write.
    # @param attributeIndex
    #            Attribute index.
    #
    """Protocol state and operations for GXWriteItem."""

    @_keyword_aliases({"attributeIndex": "attribute_index"})
    def __init__(self, object_=None, attribute_index=0):
        """Initialize GXWriteItem with the supplied configuration."""
        self.data_type = DataType.NONE
        self.target = object_
        # Attribute index to write.
        self.index = attribute_index
        # Written object.
        self.target = None
        # Data type to write.
        self.data_type = None
        # Parameter selector.
        self.selector = 0
        # Optional parameters.
        self.parameters = None

    data_type, dataType = _migrated_attribute("dataType", "data_type")
