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
"""Public protocol APIs for SingleActionScheduleType; obsolete spellings remain compatible."""

from gurux_dlms.GXIntEnum import GXIntEnum


class SingleActionScheduleType(GXIntEnum):
    # pylint: disable=too-few-public-methods

    #
    # Size of execution_time = 1.  Wildcard in date allowed.
    #
    """Protocol state and operations for SingleActionScheduleType."""
    SingleActionScheduleType1 = 1

    SINGLE_ACTION_SCHEDULE_TYPE1 = SingleActionScheduleType1
    """Canonical spelling; SingleActionScheduleType1 is an obsolete compatibility alias."""

    #
    # Size of execution_time = n.  All time values are the same, wildcards in
    # date not allowed.
    #
    SingleActionScheduleType2 = 2

    SINGLE_ACTION_SCHEDULE_TYPE2 = SingleActionScheduleType2
    """Canonical spelling; SingleActionScheduleType2 is an obsolete compatibility alias."""

    #
    # Size of execution_time = n.  All time values are the same, wildcards in
    # date are allowed,
    #
    SingleActionScheduleType3 = 3

    SINGLE_ACTION_SCHEDULE_TYPE3 = SingleActionScheduleType3
    """Canonical spelling; SingleActionScheduleType3 is an obsolete compatibility alias."""

    #
    # Size of execution_time = n.  Time values may be different, wildcards in
    # date not allowed,
    #
    SingleActionScheduleType4 = 4

    SINGLE_ACTION_SCHEDULE_TYPE4 = SingleActionScheduleType4
    """Canonical spelling; SingleActionScheduleType4 is an obsolete compatibility alias."""

    #
    # Size of execution_time = n.  Time values may be different, wildcards in
    # date are allowed
    #
    SingleActionScheduleType5 = 5

    SINGLE_ACTION_SCHEDULE_TYPE5 = SingleActionScheduleType5
    """Canonical spelling; SingleActionScheduleType5 is an obsolete compatibility alias."""

    __deprecated_members__ = {
        "SingleActionScheduleType1": "SINGLE_ACTION_SCHEDULE_TYPE1",
        "SingleActionScheduleType2": "SINGLE_ACTION_SCHEDULE_TYPE2",
        "SingleActionScheduleType3": "SINGLE_ACTION_SCHEDULE_TYPE3",
        "SingleActionScheduleType4": "SINGLE_ACTION_SCHEDULE_TYPE4",
        "SingleActionScheduleType5": "SINGLE_ACTION_SCHEDULE_TYPE5",
    }
    """Obsolete member spellings; enum aliases retain their original serialized names."""
