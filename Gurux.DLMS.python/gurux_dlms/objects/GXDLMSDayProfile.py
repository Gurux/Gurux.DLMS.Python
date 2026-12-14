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
"""Public protocol APIs for GXDLMSDayProfile; obsolete spellings remain compatible."""

from .._api_migration import _migrated_attribute


class GXDLMSDayProfile:
    """
    Activity Calendar's Day profile is defined on the standard.
    """

    # pylint: disable=bad-option-value,old-style-class,too-few-public-methods

    def __init__(self, day=0, schedules=None):
        """
        # Constructor.

        day: value of the day.
        schedules: Collection of schedules.
        """
        self.day_id = day
        self.day_schedules = schedules

    def __str__(self):
        """Return the existing textual representation of this protocol value."""
        str_ = str(self.day_id)
        if self.day_schedules:
            for it in self.day_schedules:
                str_ += " " + it.__str__()
        return str_

    day_id, dayId = _migrated_attribute("dayId", "day_id")
    day_schedules, daySchedules = _migrated_attribute("daySchedules", "day_schedules")
