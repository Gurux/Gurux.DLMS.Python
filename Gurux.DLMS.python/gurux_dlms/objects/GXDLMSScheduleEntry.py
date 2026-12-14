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
"""Public protocol APIs for GXDLMSScheduleEntry; obsolete spellings remain compatible."""

from .._api_migration import _migrated_attribute


class GXDLMSScheduleEntry:
    """Executed scripts."""

    # pylint: disable=too-few-public-methods,too-many-instance-attributes

    def __init__(self):
        """#Constructor."""
        # Schedule entry index.
        self.index = 0
        # Is Schedule entry enabled.
        self.enable = False
        # Logical name of the Script table object.
        self.logical_name = None
        # Script identifier of the script to be executed.
        self.script_selector = 0
        self.switch_time = None
        # Defines a period in minutes, in which an entry shall be processed
        # after power fail.
        self.validity_window = 0
        # Days of the week on which the entry is valid.
        self.exec_weekdays = None
        # Perform the link to the IC Special days table, day_id.
        self.exec_spec_days = None
        # Date starting period in which the entry is valid.
        self.begin_date = None
        # Date starting period in which the entry is valid.
        self.end_date = None

    begin_date, beginDate = _migrated_attribute("beginDate", "begin_date")
    end_date, endDate = _migrated_attribute("endDate", "end_date")
    exec_spec_days, execSpecDays = _migrated_attribute("execSpecDays", "exec_spec_days")
    exec_weekdays, execWeekdays = _migrated_attribute("execWeekdays", "exec_weekdays")
    logical_name, logicalName = _migrated_attribute("logicalName", "logical_name")
    script_selector, scriptSelector = _migrated_attribute(
        "scriptSelector", "script_selector"
    )
    switch_time, switchTime = _migrated_attribute("switchTime", "switch_time")
    validity_window, validityWindow = _migrated_attribute(
        "validityWindow", "validity_window"
    )
