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
"""Public protocol APIs for GXDLMSSeasonProfile; obsolete spellings remain compatible."""

from .._api_migration import _keyword_aliases, _migrated_attribute

from ..GXByteBuffer import GXByteBuffer


###Python 2 requires this
# pylint: disable=bad-option-value,old-style-class,too-few-public-methods
class GXDLMSSeasonProfile:
    # Constructor.
    #
    # @param forName
    # name of season profile.
    # @param forStart
    # Start time.
    # @param forWeekName
    # Week name.
    """Protocol state and operations for GXDLMSSeasonProfile."""

    @_keyword_aliases(
        {"forName": "for_name", "forStart": "for_start", "forWeekName": "for_week_name"}
    )
    def __init__(self, for_name=None, for_start=None, for_week_name=None):
        """Initialize GXDLMSSeasonProfile with the supplied configuration."""
        self.name = for_name
        self.start = for_start
        self.week_name = for_week_name

    def __str__(self):
        """Return the existing textual representation of this protocol value."""
        if GXByteBuffer.is_ascii_string(self.name):
            tmp = self.name.decode("utf-8")
        else:
            tmp = GXByteBuffer.hex(self.name)
        tmp = tmp + " " + str(self.start) + " "
        if GXByteBuffer.is_ascii_string(self.week_name):
            tmp += self.week_name.decode("utf-8")
        else:
            tmp += GXByteBuffer.hex(self.week_name)
        return tmp

    week_name, weekName = _migrated_attribute("weekName", "week_name")
