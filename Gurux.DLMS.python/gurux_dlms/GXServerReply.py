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
"""Public protocol APIs for GXServerReply; obsolete spellings remain compatible."""

from ._api_migration import _canonical_api, _deprecated_method, _migrated_attribute


# pylint: disable=too-few-public-methods
class GXServerReply:
    #
    # Constructor.
    #
    # @param value
    #            Received data.
    #
    """Protocol state and operations for GXServerReply."""

    def __init__(self, value):
        # Connection info.
        """Initialize independent protocol state using the supplied configuration."""
        self.connection_info = None
        # Server reply message.
        self.reply = []
        # Message count to send.
        self.count = 0
        # Server received data.
        self.data = value

    #
    # Is GBT streaming in progress.
    #
    @_canonical_api("isStreaming", "is_streaming", "instance", {}, "method")
    def is_streaming(self):
        """Is GBT streaming in progress."""
        return self.count != 0

    isStreaming = _deprecated_method(is_streaming, "isStreaming", "is_streaming")

    connection_info, connectionInfo = _migrated_attribute(
        "connectionInfo", "connection_info"
    )
