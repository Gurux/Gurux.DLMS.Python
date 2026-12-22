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
"""Public protocol APIs for GXNeighborDiscoverySetup; obsolete spellings remain compatible."""

from .._api_migration import _migrated_attribute


# pylint: disable=too-few-public-methods
class GXNeighborDiscoverySetup:
    """
    Contains the configuration to be used for both routers and hosts to
    support the Neighbor Discovery protocol for IPv6.
    Online help:
    http://www.gurux.fi/Gurux.DLMS.Objects.GXDLMSIp6Setup
    """

    # Constructor.
    def __init__(self):
        """Initialize independent protocol state using the supplied configuration."""
        self.max_retry = 3
        self.retry_wait_time = 10000
        self.send_period = 0

    max_retry, maxRetry = _migrated_attribute("maxRetry", "max_retry")
    retry_wait_time, retryWaitTime = _migrated_attribute(
        "retryWaitTime", "retry_wait_time"
    )
    send_period, sendPeriod = _migrated_attribute("sendPeriod", "send_period")
