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
"""Public protocol APIs for GXDLMSMacPosTable; obsolete spellings remain compatible."""

from .._api_migration import _canonical_api, _deprecated_property


class GXDLMSMacPosTable:
    """Protocol state and operations for GXDLMSMacPosTable."""

    __shortAddress = None
    "The 16-bit address the device is using to communicate through the PAN."

    __lQI = 0
    "Link Quality Indicator."

    __validTime = None
    "Valid time."

    @property
    @_canonical_api("shortAddress", "short_address", "instance", {}, "fget")
    def short_address(self):
        """The 16-bit address the device is using to communicate through the PAN."""
        return self.__shortAddress

    @short_address.setter
    @_canonical_api("shortAddress", "short_address", "instance", {}, "fset")
    def short_address(self, value):
        """Execute the short address operation using the supplied protocol state."""
        self.__shortAddress = value

    shortAddress = _deprecated_property(short_address, "shortAddress", "short_address")

    @property
    @_canonical_api("lQI", "l_qi", "instance", {}, "fget")
    def l_qi(self):
        """Link Quality Indicator."""
        return self.__lQI

    @l_qi.setter
    @_canonical_api("lQI", "l_qi", "instance", {}, "fset")
    def l_qi(self, value):
        """Execute the l qi operation using the supplied protocol state."""
        self.__lQI = value

    lQI = _deprecated_property(l_qi, "lQI", "l_qi")

    @property
    @_canonical_api("validTime", "valid_time", "instance", {}, "fget")
    def valid_time(self):
        """Valid time,"""
        return self.__validTime

    @valid_time.setter
    @_canonical_api("validTime", "valid_time", "instance", {}, "fset")
    def valid_time(self, value):
        """Execute the valid time operation using the supplied protocol state."""
        self.__validTime = value

    validTime = _deprecated_property(valid_time, "validTime", "valid_time")
