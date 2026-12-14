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
"""Public protocol APIs for GXDLMSTranslatorMessage; obsolete spellings remain compatible."""

from ._api_migration import _migrated_attribute


class GXDLMSTranslatorMessage:
    ##pylint: disable=too-many-instance-attributes,too-few-public-methods
    """Protocol state and operations for GXDLMSTranslatorMessage."""

    def __init__(self):
        """
        Constructor.
        """
        self.message = None
        """Message to convert to XML."""
        # Converted XML.
        self.xml = None
        # Executed Command.
        self.command = None
        # System title from AARQ or AARE messages.
        self.system_title = None
        # Dedicated key from AARQ messages.
        self.dedicated_key = None
        # Interface type.
        self.interface_type = None
        # Client address.
        self.source_address = 0
        # Server address.
        self.target_address = 0
        # Is more data available. Return None if more data is not available or Frame or Block type.
        self.more_data = 0
        # Occurred exception.
        self.exception = None

    dedicated_key, dedicatedKey = _migrated_attribute("dedicatedKey", "dedicated_key")
    interface_type, interfaceType = _migrated_attribute(
        "interfaceType", "interface_type"
    )
    more_data, moreData = _migrated_attribute("moreData", "more_data")
    source_address, sourceAddress = _migrated_attribute(
        "sourceAddress", "source_address"
    )
    system_title, systemTitle = _migrated_attribute("systemTitle", "system_title")
    target_address, targetAddress = _migrated_attribute(
        "targetAddress", "target_address"
    )
