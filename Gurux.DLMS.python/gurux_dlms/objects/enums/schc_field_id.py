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
"""Protocol values for SchcFieldId from the Gurux .NET reference."""

from ...GXIntEnum import GXIntEnum


class SchcFieldId(GXIntEnum):
    """SchcFieldId values; member names follow the existing uppercase convention."""

    IPV6_VERSION = 0
    """Ipv6Version."""

    IPV6_DIFF_SERV = 1
    """Ipv6Diff Serv."""

    IPV6_FLOW_LABEL = 2
    """Ipv6Flow Label."""

    IPV6_LENGTH = 3
    """Ipv6Length."""

    IPV6_NEXT_HEADER = 4
    """Ipv6Next Header."""

    IPV6_HOP_LIMIT = 5
    """Ipv6Hop Limit."""

    IPV6_DEVICE_PREFIX = 6
    """Ipv6Device Prefix."""

    IPV6_DEVICE_IID = 7
    """Ipv6Device Iid."""

    IPV6_APPLICATION_PREFIX = 8
    """Ipv6Application Prefix."""

    IPV6_APPLICATION_IID = 9
    """Ipv6Application Iid."""

    UDP_DEVICE_PORT = 10
    """Udp Device Port."""

    UDP_APPLICATION_PORT = 11
    """Udp Application Port."""

    UDP_LENGTH = 12
    """Udp Length."""

    UDP_CHECKSUM = 13
    """Udp Checksum."""

    WRAPPER_VERSION = 14
    """Wrapper Version."""

    WRAPPER_SSAP = 15
    """Wrapper Ssap."""

    WRAPPER_CSAP = 16
    """Wrapper Csap."""

    WRAPPER_LENGTH = 17
    """Wrapper Length."""
