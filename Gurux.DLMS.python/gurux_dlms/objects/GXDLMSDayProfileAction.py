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
"""Public protocol APIs for GXDLMSDayProfileAction; obsolete spellings remain compatible."""

from .._api_migration import _keyword_aliases, _migrated_attribute


class GXDLMSDayProfileAction:
    """
    Activity Calendar's Day Profile Action is defined on the standard.
    """

    # pylint: disable=bad-option-value,old-style-class,too-few-public-methods

    @_keyword_aliases(
        {
            "startTime": "start_time",
            "scriptLogicalName": "script_logical_name",
            "scriptSelector": "script_selector",
        }
    )
    def __init__(self, start_time=None, script_logical_name=None, script_selector=0):
        """Constructor.

        start_time: Start time.
        script_logical_name: Logical name.
        script_selector: Script selector."""
        self.start_time = start_time
        self.script_logical_name = script_logical_name
        self.script_selector = script_selector

    def __str__(self):
        """Return the existing textual representation of this protocol value."""
        return (
            str(self.start_time)
            + " "
            + self.script_logical_name
            + ":"
            + str(self.script_selector)
        )

    script_logical_name, scriptLogicalName = _migrated_attribute(
        "scriptLogicalName", "script_logical_name"
    )
    script_selector, scriptSelector = _migrated_attribute(
        "scriptSelector", "script_selector"
    )
    start_time, startTime = _migrated_attribute("startTime", "start_time")
