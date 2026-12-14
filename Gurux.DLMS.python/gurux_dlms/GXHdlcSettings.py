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
"""Public protocol APIs for GXHdlcSettings; obsolete spellings remain compatible."""

from ._api_migration import _api_value, _migrated_attribute


class GXHdlcSettings:
    # pylint: disable=too-few-public-methods
    """Protocol state and operations for GXHdlcSettings."""
    DEFAULT_MAX_INFO_TX = 128
    DEFAULT_MAX_INFO_RX = 128
    DEFAULT_WINDOWS_SIZE_TX = 1
    DEFAULT_WINDOWS_SIZE_RX = 1

    #
    # Constructor.
    #
    def __init__(self):
        """Initialize independent protocol state using the supplied configuration."""
        self.max_info_tx = self.DEFAULT_MAX_INFO_TX
        self.max_info_rx = self.DEFAULT_MAX_INFO_RX
        self.window_size_tx = self.DEFAULT_WINDOWS_SIZE_TX
        self.window_size_rx = self.DEFAULT_WINDOWS_SIZE_RX

    # Update HDLC settings from HdlcSetup COSEM object.
    def _update(self, hdlc):
        """Update HDLC settings from HdlcSetup COSEM object."""
        if hdlc:
            self.max_info_rx = _api_value(
                hdlc, "maximum_info_length_receive", "maximumInfoLengthReceive"
            )
            self.max_info_tx = _api_value(
                hdlc, "maximum_info_length_transmit", "maximumInfoLengthTransmit"
            )
            self.window_size_rx = _api_value(
                hdlc, "window_size_receive", "windowSizeReceive"
            )
            self.window_size_tx = _api_value(
                hdlc, "window_size_transmit", "windowSizeTransmit"
            )

    max_info_rx, maxInfoRX = _migrated_attribute("maxInfoRX", "max_info_rx")
    max_info_tx, maxInfoTX = _migrated_attribute("maxInfoTX", "max_info_tx")
    window_size_rx, windowSizeRX = _migrated_attribute("windowSizeRX", "window_size_rx")
    window_size_tx, windowSizeTX = _migrated_attribute("windowSizeTX", "window_size_tx")
