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
"""Public protocol APIs for GXEccPoint; obsolete spellings remain compatible."""

from .._api_migration import _keyword_aliases


# pylint: disable=too-few-public-methods
class GXEccPoint:
    """Protocol state and operations for GXEccPoint."""

    @_keyword_aliases({"xValue": "x_value", "yValue": "y_value"})
    def __init__(self, x_value=None, y_value=None):
        """Constructor.

        Parameters:
            x_value: ECC x point in the curve.
            y_value: ECC y point in the curve."""

        self.x = x_value
        self.y = y_value
