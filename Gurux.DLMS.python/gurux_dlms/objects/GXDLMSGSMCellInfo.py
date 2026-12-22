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
"""Public protocol APIs for GXDLMSGSMCellInfo; obsolete spellings remain compatible."""

from .._api_migration import _migrated_attribute


# pylint: disable=too-few-public-methods
class GXDLMSGSMCellInfo:
    """Protocol state and operations for GXDLMSGSMCellInfo."""

    def __init__(self):
        """
        Constructor.
        """
        self.cell_id = 0
        self.ber = 0
        self.location_id = 0
        self.signal_quality = 0
        self.mobile_country_code = 0
        self.mobile_network_code = 0
        self.channel_number = 0

    cell_id, cellId = _migrated_attribute("cellId", "cell_id")
    channel_number, channelNumber = _migrated_attribute(
        "channelNumber", "channel_number"
    )
    location_id, locationId = _migrated_attribute("locationId", "location_id")
    mobile_country_code, mobileCountryCode = _migrated_attribute(
        "mobileCountryCode", "mobile_country_code"
    )
    mobile_network_code, mobileNetworkCode = _migrated_attribute(
        "mobileNetworkCode", "mobile_network_code"
    )
    signal_quality, signalQuality = _migrated_attribute(
        "signalQuality", "signal_quality"
    )
