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
"""Public protocol APIs for GXAttributeCollection; obsolete spellings remain compatible."""

from .._api_migration import _keyword_aliases

from .GXDLMSAttributeSettings import GXDLMSAttributeSettings


class GXAttributeCollection(list):
    #
    # Constructor.
    #
    # forParent: Parent object.
    #
    """Protocol state and operations for GXAttributeCollection."""

    @_keyword_aliases({"forParent": "for_parent"})
    def __init__(self, for_parent=None):
        """Initialize GXAttributeCollection with the supplied configuration."""
        list.__init__(self)
        # Parent object.
        self.parent = for_parent

    def append(self, item):
        if not isinstance(item, GXDLMSAttributeSettings):
            raise TypeError("item is not of type GXDLMSAttributeSettings")
        # pylint: disable=super-with-arguments
        super(GXAttributeCollection, self).append(item)
        item.parent = self

    def find(self, index):
        for it in self:
            if it.index == index:
                return it
        return None
