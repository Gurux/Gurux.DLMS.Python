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
"""Public protocol APIs for GXObisCodeCollection; obsolete spellings remain compatible."""

from .._api_migration import _api_value, _canonical_api, _deprecated_method

from ..enums import ObjectType


class GXObisCodeCollection(list):
    """Protocol state and operations for GXObisCodeCollection."""

    @_canonical_api(
        "findByLN", "find_by_ln", "instance", {"skipItem": "skip_item"}, "method"
    )
    def find_by_ln(self, ot, ln, skip_item):
        """Execute the find by ln operation using the supplied protocol state."""
        for it in self:
            if (
                ot in (_api_value(it, "object_type", "objectType"), ObjectType.NONE)
                and _api_value(it, "logical_name", "logicalName") == ln
                and it != skip_item
            ):
                return it
        return None

    findByLN = _deprecated_method(find_by_ln, "findByLN", "find_by_ln")
