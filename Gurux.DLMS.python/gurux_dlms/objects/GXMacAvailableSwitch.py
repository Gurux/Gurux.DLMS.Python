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
"""Public protocol APIs for GXMacAvailableSwitch; obsolete spellings remain compatible."""

from .._api_migration import _migrated_attribute


# pylint: disable=too-few-public-methods
class GXMacAvailableSwitch:
    #
    # Constructor.
    #
    """Protocol state and operations for GXMacAvailableSwitch."""

    def __init__(self):
        # EUI-48 of the subnetwork.
        """Initialize independent protocol state using the supplied configuration."""
        self.sna = None
        # SID of this switch.
        self.ls_id = 0
        # Level of this switch in subnetwork hierarchy.
        self.level = 0
        # The received signal level for this switch.
        self.rx_level = 0
        # The signal to noise ratio for this switch.
        self.rx_snr = 0

    ls_id, lsId = _migrated_attribute("lsId", "ls_id")
    rx_level, rxLevel = _migrated_attribute("rxLevel", "rx_level")
    rx_snr, rxSnr = _migrated_attribute("rxSnr", "rx_snr")
