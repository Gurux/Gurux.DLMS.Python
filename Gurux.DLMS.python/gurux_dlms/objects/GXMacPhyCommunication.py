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
"""Public protocol APIs for GXMacPhyCommunication; obsolete spellings remain compatible."""

from .._api_migration import _migrated_attribute


# pylint: disable=too-few-public-methods
class GXMacPhyCommunication:
    #
    # Constructor.
    #
    # pylint: disable=too-many-instance-attributes
    """Protocol state and operations for GXMacPhyCommunication."""

    def __init__(self):
        # EUI is the EUI-48 of the other device.
        """Initialize independent protocol state using the supplied configuration."""
        self.eui = None
        # The tx power of GPDU packets sent to the device.
        self.tx_power = 0
        # The Tx coding of GPDU packets sent to the device.
        self.tx_coding = 0
        # The Rx coding of GPDU packets received from the device.
        self.rx_coding = 0
        # The Rx power level of GPDU packets received from the device.
        self.rx_lvl = 0
        # SNR of GPDU packets received from the device.
        self.snr = 0
        # The number of times the Tx power was modified.
        self.tx_power_modified = 0
        # The number of times the Tx coding was modified.
        self.tx_coding_modified = 0
        # The number of times the Rx coding was modified.
        self.rx_coding_modified = 0

    rx_coding, rxCoding = _migrated_attribute("rxCoding", "rx_coding")
    rx_coding_modified, rxCodingModified = _migrated_attribute(
        "rxCodingModified", "rx_coding_modified"
    )
    rx_lvl, rxLvl = _migrated_attribute("rxLvl", "rx_lvl")
    tx_coding, txCoding = _migrated_attribute("txCoding", "tx_coding")
    tx_coding_modified, txCodingModified = _migrated_attribute(
        "txCodingModified", "tx_coding_modified"
    )
    tx_power, txPower = _migrated_attribute("txPower", "tx_power")
    tx_power_modified, txPowerModified = _migrated_attribute(
        "txPowerModified", "tx_power_modified"
    )
