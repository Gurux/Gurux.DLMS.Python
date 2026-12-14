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
"""Public protocol APIs for GXDLMSConnectionEventArgs; obsolete spellings remain compatible."""

from ._api_migration import _migrated_attribute


class GXDLMSConnectionEventArgs:
    # pylint: disable=too-few-public-methods
    #
    # Server ID that client try to use to make connection.
    #
    """Protocol state and operations for GXDLMSConnectionEventArgs."""
    server_id, serverID = _migrated_attribute("serverID", "server_id", 0)
    """Requested server address; the legacy field retains its class default."""
