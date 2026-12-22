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
"""Public protocol APIs for GXMacDirectTable; obsolete spellings remain compatible."""

from .._api_migration import _migrated_attribute


# pylint: disable=too-few-public-methods
class GXMacDirectTable:
    #
    # Constructor.
    #
    """Protocol state and operations for GXMacDirectTable."""

    def __init__(self):
        # SID of switch through which the source service node is connected.
        """Initialize independent protocol state using the supplied configuration."""
        self.source_s_id = 0
        # NID allocated to the source service node.
        self.source_ln_id = 0
        # LCID allocated to this connection at the source.
        self.source_lc_id = 0
        # SID of the switch through which the destination service node is
        # connected.
        self.destination_s_id = 0
        # NID allocated to the destination service node.
        self.destination_ln_id = 0
        # LCID allocated to this connection at the destination.
        self.destination_lc_id = 0
        # Entry DID is the EUI-48 of the direct switch.
        self.did = None

    destination_lc_id, destinationLcId = _migrated_attribute(
        "destinationLcId", "destination_lc_id"
    )
    destination_ln_id, destinationLnId = _migrated_attribute(
        "destinationLnId", "destination_ln_id"
    )
    destination_s_id, destinationSId = _migrated_attribute(
        "destinationSId", "destination_s_id"
    )
    source_lc_id, sourceLcId = _migrated_attribute("sourceLcId", "source_lc_id")
    source_ln_id, sourceLnId = _migrated_attribute("sourceLnId", "source_ln_id")
    source_s_id, sourceSId = _migrated_attribute("sourceSId", "source_s_id")
