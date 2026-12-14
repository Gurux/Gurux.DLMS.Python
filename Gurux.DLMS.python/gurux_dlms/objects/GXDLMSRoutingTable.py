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
"""Public protocol APIs for GXDLMSRoutingTable; obsolete spellings remain compatible."""

from .._api_migration import _canonical_api, _deprecated_property


class GXDLMSRoutingTable:
    """
    G3-PLC 6LoWPAN routing table.
    """

    __destinationAddress = None
    __nextHopAddress = None
    __routeCost = None
    __hopCount = 0
    __weakLinkCount = 0
    __validTime = None

    @property
    @_canonical_api("destinationAddress", "destination_address", "instance", {}, "fget")
    def destination_address(self):
        """Address of the destination."""
        return self.__destinationAddress

    @destination_address.setter
    @_canonical_api("destinationAddress", "destination_address", "instance", {}, "fset")
    def destination_address(self, value):
        """Execute the destination address operation using the supplied protocol state."""
        self.__destinationAddress = value

    destinationAddress = _deprecated_property(
        destination_address, "destinationAddress", "destination_address"
    )

    @property
    @_canonical_api("nextHopAddress", "next_hop_address", "instance", {}, "fget")
    def next_hop_address(self):
        """Address of the next hop on the route towards the destination."""
        return self.__nextHopAddress

    @next_hop_address.setter
    @_canonical_api("nextHopAddress", "next_hop_address", "instance", {}, "fset")
    def next_hop_address(self, value):
        """Execute the next hop address operation using the supplied protocol state."""
        self.__nextHopAddress = value

    nextHopAddress = _deprecated_property(
        next_hop_address, "nextHopAddress", "next_hop_address"
    )

    @property
    @_canonical_api("routeCost", "route_cost", "instance", {}, "fget")
    def route_cost(self):
        """Cumulative link cost along the route towards the destination."""
        return self.__routeCost

    @route_cost.setter
    @_canonical_api("routeCost", "route_cost", "instance", {}, "fset")
    def route_cost(self, value):
        """Execute the route cost operation using the supplied protocol state."""
        self.__routeCost = value

    routeCost = _deprecated_property(route_cost, "routeCost", "route_cost")

    @property
    @_canonical_api("hopCount", "hop_count", "instance", {}, "fget")
    def hop_count(self):
        """Number of hops of the selected route to the destination."""
        return self.__hopCount

    @hop_count.setter
    @_canonical_api("hopCount", "hop_count", "instance", {}, "fset")
    def hop_count(self, value):
        """Execute the hop count operation using the supplied protocol state."""
        self.__hopCount = value

    hopCount = _deprecated_property(hop_count, "hopCount", "hop_count")

    @property
    @_canonical_api("weakLinkCount", "weak_link_count", "instance", {}, "fget")
    def weak_link_count(self):
        """Number of weak links to destination."""
        return self.__weakLinkCount

    @weak_link_count.setter
    @_canonical_api("weakLinkCount", "weak_link_count", "instance", {}, "fset")
    def weak_link_count(self, value):
        """Execute the weak link count operation using the supplied protocol state."""
        self.__weakLinkCount = value

    weakLinkCount = _deprecated_property(
        weak_link_count, "weakLinkCount", "weak_link_count"
    )

    @property
    @_canonical_api("validTime", "valid_time", "instance", {}, "fget")
    def valid_time(self):
        """Remaining time in minutes until when this entry in the routing table is considered valid."""
        return self.__validTime

    @valid_time.setter
    @_canonical_api("validTime", "valid_time", "instance", {}, "fset")
    def valid_time(self, value):
        """Execute the valid time operation using the supplied protocol state."""
        self.__validTime = value

    validTime = _deprecated_property(valid_time, "validTime", "valid_time")
