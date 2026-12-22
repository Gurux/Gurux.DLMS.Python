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
"""Public protocol APIs for GXDLMSRoutingConfiguration; obsolete spellings remain compatible."""

from .._api_migration import _canonical_api, _deprecated_property


# pylint: disable=too-many-instance-attributes
class GXDLMSRoutingConfiguration:
    """
    The routing configuration element specifies all parameters linked to the routing mechanism described in ITU-T G.9903:2014.
    """

    def __init__(self):
        """
        Constructor.
        """

        self.__netTraversalTime = 0
        self.__routingTableEntryTtl = 0
        self.__kr = 0
        self.__km = 0
        self.__kc = 0
        self.__kq = 0
        self.__kh = 0
        self.__krt = 0
        self.__rreqRetries = 0
        self.__rreqReqWait = 0
        self.__blacklistTableEntryTtl = 0
        self.__unicastRreqGenEnable = False
        self.__rlcEnabled = False
        self.__addRevLinkCost = 0

    @property
    @_canonical_api("netTraversalTime", "net_traversal_time", "instance", {}, "fget")
    def net_traversal_time(self):
        """Maximum time that a packet is expected to take to reach any node from any node in seconds."""
        return self.__netTraversalTime

    @net_traversal_time.setter
    @_canonical_api("netTraversalTime", "net_traversal_time", "instance", {}, "fset")
    def net_traversal_time(self, value):
        """Execute the net traversal time operation using the supplied protocol state."""
        self.__netTraversalTime = value

    netTraversalTime = _deprecated_property(
        net_traversal_time, "netTraversalTime", "net_traversal_time"
    )

    @property
    @_canonical_api(
        "routingTableEntryTtl", "routing_table_entry_ttl", "instance", {}, "fget"
    )
    def routing_table_entry_ttl(self):
        """Maximum time-to-live of a routing table entry (in minutes)."""
        return self.__routingTableEntryTtl

    @routing_table_entry_ttl.setter
    @_canonical_api(
        "routingTableEntryTtl", "routing_table_entry_ttl", "instance", {}, "fset"
    )
    def routing_table_entry_ttl(self, value):
        """Execute the routing table entry ttl operation using the supplied protocol state."""
        self.__routingTableEntryTtl = value

    routingTableEntryTtl = _deprecated_property(
        routing_table_entry_ttl, "routingTableEntryTtl", "routing_table_entry_ttl"
    )

    @property
    def kr(self):
        """
        A weight factor for the Robust Mode to calculate link cost.
        """
        return self.__kr

    @kr.setter
    def kr(self, value):
        self.__kr = value

    @property
    def km(self):
        """
        A weight factor for modulation to calculate link cost.
        """
        return self.__km

    @km.setter
    def km(self, value):
        self.__km = value

    @property
    def kc(self):
        """
        A weight factor for number of active tones to calculate link cost.
        """
        return self.__kc

    @kc.setter
    def kc(self, value):
        self.__kc = value

    @property
    def kq(self):
        """
        A weight factor for LQI to calculate route cost.
        """
        return self.__kq

    @kq.setter
    def kq(self, value):
        self.__kq = value

    @property
    def kh(self):
        """
        A weight factor for hop to calculate link cost.
        """
        return self.__kh

    @kh.setter
    def kh(self, value):
        self.__kh = value

    @property
    def krt(self):
        """
        A weight factor for the number of active routes in the routing table to calculate link cost.
        """
        return self.__krt

    @krt.setter
    def krt(self, value):
        self.__krt = value

    @property
    @_canonical_api("rreqRetries", "rreq_retries", "instance", {}, "fget")
    def rreq_retries(self):
        """The number of RREQ retransmission in case of RREP reception time out."""
        return self.__rreqRetries

    @rreq_retries.setter
    @_canonical_api("rreqRetries", "rreq_retries", "instance", {}, "fset")
    def rreq_retries(self, value):
        """Execute the rreq retries operation using the supplied protocol state."""
        self.__rreqRetries = value

    rreqRetries = _deprecated_property(rreq_retries, "rreqRetries", "rreq_retries")

    @property
    @_canonical_api("rreqReqWait", "rreq_req_wait", "instance", {}, "fget")
    def rreq_req_wait(self):
        """The number of seconds to wait between two consecutive RREQ ÃƒÂ¯Ã‚Â¿Ã‚Â½ RERR generations."""
        return self.__rreqReqWait

    @rreq_req_wait.setter
    @_canonical_api("rreqReqWait", "rreq_req_wait", "instance", {}, "fset")
    def rreq_req_wait(self, value):
        """Execute the rreq req wait operation using the supplied protocol state."""
        self.__rreqReqWait = value

    rreqReqWait = _deprecated_property(rreq_req_wait, "rreqReqWait", "rreq_req_wait")

    @property
    @_canonical_api(
        "blacklistTableEntryTtl", "blacklist_table_entry_ttl", "instance", {}, "fget"
    )
    def blacklist_table_entry_ttl(self):
        """Maximum time-to-live of a blacklisted neighbour entry (in minutes)."""
        return self.__blacklistTableEntryTtl

    @blacklist_table_entry_ttl.setter
    @_canonical_api(
        "blacklistTableEntryTtl", "blacklist_table_entry_ttl", "instance", {}, "fset"
    )
    def blacklist_table_entry_ttl(self, value):
        """Execute the blacklist table entry ttl operation using the supplied protocol state."""
        self.__blacklistTableEntryTtl = value

    blacklistTableEntryTtl = _deprecated_property(
        blacklist_table_entry_ttl, "blacklistTableEntryTtl", "blacklist_table_entry_ttl"
    )

    @property
    @_canonical_api(
        "unicastRreqGenEnable", "unicast_rreq_gen_enable", "instance", {}, "fget"
    )
    def unicast_rreq_gen_enable(self):
        """If TRUE, the RREQ shall be generated with its 'unicast RREQ'."""
        return self.__unicastRreqGenEnable

    @unicast_rreq_gen_enable.setter
    @_canonical_api(
        "unicastRreqGenEnable", "unicast_rreq_gen_enable", "instance", {}, "fset"
    )
    def unicast_rreq_gen_enable(self, value):
        """Execute the unicast rreq gen enable operation using the supplied protocol state."""
        self.__unicastRreqGenEnable = value

    unicastRreqGenEnable = _deprecated_property(
        unicast_rreq_gen_enable, "unicastRreqGenEnable", "unicast_rreq_gen_enable"
    )

    @property
    @_canonical_api("rlcEnabled", "rlc_enabled", "instance", {}, "fget")
    def rlc_enabled(self):
        """Enable the sending of RLCREQ frame by the device."""
        return self.__rlcEnabled

    @rlc_enabled.setter
    @_canonical_api("rlcEnabled", "rlc_enabled", "instance", {}, "fset")
    def rlc_enabled(self, value):
        """Execute the rlc enabled operation using the supplied protocol state."""
        self.__rlcEnabled = value

    rlcEnabled = _deprecated_property(rlc_enabled, "rlcEnabled", "rlc_enabled")

    @property
    @_canonical_api("addRevLinkCost", "add_rev_link_cost", "instance", {}, "fget")
    def add_rev_link_cost(self):
        """It represents an additional cost to take into account a possible asymmetry in the link."""
        return self.__addRevLinkCost

    @add_rev_link_cost.setter
    @_canonical_api("addRevLinkCost", "add_rev_link_cost", "instance", {}, "fset")
    def add_rev_link_cost(self, value):
        """Execute the add rev link cost operation using the supplied protocol state."""
        self.__addRevLinkCost = value

    addRevLinkCost = _deprecated_property(
        add_rev_link_cost, "addRevLinkCost", "add_rev_link_cost"
    )
