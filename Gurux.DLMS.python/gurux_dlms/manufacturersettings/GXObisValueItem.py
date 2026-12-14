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
"""Public protocol APIs for GXObisValueItem; obsolete spellings remain compatible."""

from .._api_migration import _keyword_aliases, _migrated_attribute


class GXObisValueItem:
    # pylint: disable=too-few-public-methods
    """Protocol state and operations for GXObisValueItem."""

    @_keyword_aliases({"devValue": "dev_value", "userValue": "user_value"})
    def __init__(self, dev_value=None, user_value=None):
        """Constructor.

        dev_value: Device value.
        user_value: Value that is shown to the user."""
        self.value = dev_value
        self.ui_value = user_value

    ui_value, uiValue = _migrated_attribute("uiValue", "ui_value")
