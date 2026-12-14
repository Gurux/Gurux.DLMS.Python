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
"""Public protocol APIs for GXDLMSPlcMeterInfo; obsolete spellings remain compatible."""

from .._api_migration import _migrated_attribute


class GXDLMSPlcMeterInfo:
    # pylint: disable=too-few-public-methods
    # Constructor.
    """Protocol state and operations for GXDLMSPlcMeterInfo."""

    def __init__(self):
        # Source Address.
        """Initialize independent protocol state using the supplied configuration."""
        self.source_address = 0
        # Destination Address.
        self.destination_address = 0
        # System title
        self.system_title = None
        # Alarm descriptor
        self.alarm_descriptor = None

    alarm_descriptor, alarmDescriptor = _migrated_attribute(
        "alarmDescriptor", "alarm_descriptor"
    )
    destination_address, destinationAddress = _migrated_attribute(
        "destinationAddress", "destination_address"
    )
    source_address, sourceAddress = _migrated_attribute(
        "sourceAddress", "source_address"
    )
    system_title, systemTitle = _migrated_attribute("systemTitle", "system_title")
