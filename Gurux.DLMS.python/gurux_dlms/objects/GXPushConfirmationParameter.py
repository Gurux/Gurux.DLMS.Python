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
"""Public protocol APIs for GXPushConfirmationParameter; obsolete spellings remain compatible."""

from .._api_migration import _canonical_api, _deprecated_property


class GXPushConfirmationParameter:
    """
    Push confirmation parameters.
    """

    def __init__(self):
        self.__startDate = None
        self.__interval = 0

    @property
    @_canonical_api("startDate", "start_date", "instance", {}, "fget")
    def start_date(self):
        """Confirmation start date. Fields of date-time not specified are not used."""
        return self.__startDate

    @start_date.setter
    @_canonical_api("startDate", "start_date", "instance", {}, "fset")
    def start_date(self, value):
        """Execute the start date operation using the supplied protocol state."""
        self.__startDate = value

    startDate = _deprecated_property(start_date, "startDate", "start_date")

    @property
    def interval(self):
        """
        Confirmation time interval in seconds. Disabled, if zero.
        """
        return self.__interval

    @interval.setter
    def interval(self, value):
        self.__interval = value
