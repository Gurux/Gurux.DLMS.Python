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
"""Public protocol APIs for GXAdjacentCell; obsolete spellings remain compatible."""

from .._api_migration import _migrated_attribute


# pylint: disable=too-few-public-methods
class GXAdjacentCell:
    #
    # Constructor.
    #
    """Protocol state and operations for GXAdjacentCell."""

    def __init__(self):
        # Four-byte cell ID.
        """Initialize independent protocol state using the supplied configuration."""
        self.cell_id = 0
        # Signal quality.
        self.signal_quality = 0

    cell_id, cellId = _migrated_attribute("cellId", "cell_id")
    signal_quality, signalQuality = _migrated_attribute(
        "signalQuality", "signal_quality"
    )
