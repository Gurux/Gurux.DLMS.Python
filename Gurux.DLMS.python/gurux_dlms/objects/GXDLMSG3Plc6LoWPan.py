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
"""Public protocol APIs for GXDLMSG3Plc6LoWPan; obsolete spellings remain compatible."""

from .._api_migration import (
    _api_slot,
    _api_value,
    _canonical_api,
    _deprecated_method,
    _deprecated_property,
    _migrated_attribute,
)


from .GXDLMSObject import GXDLMSObject
from .IGXDLMSBase import IGXDLMSBase
from ..enums import ObjectType, ErrorCode, DataType
from ..internal._GXCommon import _GXCommon
from ..GXByteBuffer import GXByteBuffer
from .enums.DeviceType import DeviceType
from .GXDLMSRoutingConfiguration import GXDLMSRoutingConfiguration
from .GXDLMSRoutingTable import GXDLMSRoutingTable
from .GXDLMSContextInformationTable import GXDLMSContextInformationTable
from .GXDLMSBroadcastLogTable import GXDLMSBroadcastLogTable
from ..internal._GXLocalizer import _GXLocalizer


# pylint: disable=too-many-instance-attributes, too-many-public-methods
class GXDLMSG3Plc6LoWPan(GXDLMSObject, IGXDLMSBase):
    """
    G3-PLC 6LoWPAN adaptation layer setup.

        Online help:
            https://www.gurux.fi/Gurux.DLMS.Objects.GXDLMSG3Plc6LoWPan
    """

    def __init__(self, ln="0.0.29.2.0.255", sn=0):
        """
        Constructor.

            Parameters:
                ln: Logical Name of the object.
                sn: Short Name of the object.
        """
        self.delay_low_lqi = 0
        self.delay_high_lqi = 0
        self.rreq_jitter_low_lqi = 52
        self.rreq_jitter_high_lqi = 120
        self.trickle_data_enabled = False
        self.trickle_lqi_threshold_low = 80
        self.trickle_step = 1
        self.trickle_imin = 1200
        self.trickle_max_ki = 3
        self.trickle_adaptive_imin = True
        self.trickle_adaptive_ki = False
        self.cluster_trickle_enabled = False
        self.cluster_min_lqi = 90
        self.cluster_trickle_k = 3
        self.cluster_rreq_route_cost_deviation = 4
        self.cluster_trickle_i = 0
        self.trickle_lqi_threshold_high = 90
        GXDLMSObject.__init__(self, ObjectType.G3_PLC6_LO_WPAN, ln, sn)
        self.version = 3
        self.__blacklistTable = []
        self.__contextInformationTable = []
        self.__prefixTable = bytearray()
        self.__routingConfiguration = []
        self.__routingTable = []
        self.__broadcastLogTable = []
        self.__groupTable = []
        self.__maxHops = 8
        self.__weakLqiValue = 52
        self.__securityLevel = 5
        self.__broadcastLogTableEntryTtl = 2
        self.__maxJoinWaitTime = 20
        self.__pathDiscoveryTime = 40
        self.__activeKeyIndex = 0
        self.__metricType = 0xF
        self.__coordShortAddress = 0
        self.__disableDefaultRouting = False
        self.__deviceType = DeviceType.NOT_DEFINED
        self.__defaultCoordRouteEnabled = 0
        self.__destinationAddress = []
        self.__lowLQI = 0
        self.__highLQI = 0

    @property
    @_canonical_api("maxHops", "max_hops", "instance", {}, "fget")
    def max_hops(self):
        """Defines the maximum number of hops to be used by the routing algorithm."""
        return self.__maxHops

    @max_hops.setter
    @_canonical_api("maxHops", "max_hops", "instance", {}, "fset")
    def max_hops(self, value):
        """Execute the max hops operation using the supplied protocol state."""
        self.__maxHops = value

    maxHops = _deprecated_property(max_hops, "maxHops", "max_hops")

    @property
    @_canonical_api("weakLqiValue", "weak_lqi_value", "instance", {}, "fget")
    def weak_lqi_value(self):
        """The weak link value defines the LQI value below which a link to a neighbour is considered as a weak link."""
        return self.__weakLqiValue

    @weak_lqi_value.setter
    @_canonical_api("weakLqiValue", "weak_lqi_value", "instance", {}, "fset")
    def weak_lqi_value(self, value):
        """Execute the weak lqi value operation using the supplied protocol state."""
        self.__weakLqiValue = value

    weakLqiValue = _deprecated_property(
        weak_lqi_value, "weakLqiValue", "weak_lqi_value"
    )

    @property
    @_canonical_api("securityLevel", "security_level", "instance", {}, "fget")
    def security_level(self):
        """The minimum security level to be used for incoming and outgoing adaptation frames."""
        return self.__securityLevel

    @security_level.setter
    @_canonical_api("securityLevel", "security_level", "instance", {}, "fset")
    def security_level(self, value):
        """Execute the security level operation using the supplied protocol state."""
        self.__securityLevel = value

    securityLevel = _deprecated_property(
        security_level, "securityLevel", "security_level"
    )

    @property
    @_canonical_api("prefixTable", "prefix_table", "instance", {}, "fget")
    def prefix_table(self):
        """Contains the list of prefixes defined on this PAN"""
        return self.__prefixTable

    @prefix_table.setter
    @_canonical_api("prefixTable", "prefix_table", "instance", {}, "fset")
    def prefix_table(self, value):
        """Execute the prefix table operation using the supplied protocol state."""
        self.__prefixTable = value

    prefixTable = _deprecated_property(prefix_table, "prefixTable", "prefix_table")

    @property
    @_canonical_api(
        "routingConfiguration", "routing_configuration", "instance", {}, "fget"
    )
    def routing_configuration(self):
        """The routing configuration element specifies all parameters linked to the routing mechanism described in ITU-T G.9903:2014."""
        return self.__routingConfiguration

    @routing_configuration.setter
    @_canonical_api(
        "routingConfiguration", "routing_configuration", "instance", {}, "fset"
    )
    def routing_configuration(self, value):
        """Execute the routing configuration operation using the supplied protocol state."""
        self.__routingConfiguration = value

    routingConfiguration = _deprecated_property(
        routing_configuration, "routingConfiguration", "routing_configuration"
    )

    @property
    @_canonical_api(
        "broadcastLogTableEntryTtl",
        "broadcast_log_table_entry_ttl",
        "instance",
        {},
        "fget",
    )
    def broadcast_log_table_entry_ttl(self):
        """Maximum time to live of an adpBroadcastLogTable entry (in minutes)."""
        return self.__broadcastLogTableEntryTtl

    @broadcast_log_table_entry_ttl.setter
    @_canonical_api(
        "broadcastLogTableEntryTtl",
        "broadcast_log_table_entry_ttl",
        "instance",
        {},
        "fset",
    )
    def broadcast_log_table_entry_ttl(self, value):
        """Execute the broadcast log table entry ttl operation using the supplied protocol state."""
        self.__broadcastLogTableEntryTtl = value

    broadcastLogTableEntryTtl = _deprecated_property(
        broadcast_log_table_entry_ttl,
        "broadcastLogTableEntryTtl",
        "broadcast_log_table_entry_ttl",
    )

    @property
    @_canonical_api("routingTable", "routing_table", "instance", {}, "fget")
    def routing_table(self):
        """Routing table."""
        return self.__routingTable

    @routing_table.setter
    @_canonical_api("routingTable", "routing_table", "instance", {}, "fset")
    def routing_table(self, value):
        """Execute the routing table operation using the supplied protocol state."""
        self.__routingTable = value

    routingTable = _deprecated_property(routing_table, "routingTable", "routing_table")

    @property
    @_canonical_api(
        "contextInformationTable", "context_information_table", "instance", {}, "fget"
    )
    def context_information_table(self):
        """Contains the context information associated to each CID extension field."""
        return self.__contextInformationTable

    @context_information_table.setter
    @_canonical_api(
        "contextInformationTable", "context_information_table", "instance", {}, "fset"
    )
    def context_information_table(self, value):
        """Execute the context information table operation using the supplied protocol state."""
        self.__contextInformationTable = value

    contextInformationTable = _deprecated_property(
        context_information_table,
        "contextInformationTable",
        "context_information_table",
    )

    @property
    @_canonical_api("blacklistTable", "blacklist_table", "instance", {}, "fget")
    def blacklist_table(self):
        """Contains the list of the blacklisted neighbours.Key is 16-bit address of the blacklisted neighbour.

        Value is Remaining time in minutes until which this entry in the blacklisted neighbour table is considered valid.
        """
        return self.__blacklistTable

    @blacklist_table.setter
    @_canonical_api("blacklistTable", "blacklist_table", "instance", {}, "fset")
    def blacklist_table(self, value):
        """Execute the blacklist table operation using the supplied protocol state."""
        self.__blacklistTable = value

    blacklistTable = _deprecated_property(
        blacklist_table, "blacklistTable", "blacklist_table"
    )

    @property
    @_canonical_api("broadcastLogTable", "broadcast_log_table", "instance", {}, "fget")
    def broadcast_log_table(self):
        """Broadcast log table"""
        return self.__broadcastLogTable

    @broadcast_log_table.setter
    @_canonical_api("broadcastLogTable", "broadcast_log_table", "instance", {}, "fset")
    def broadcast_log_table(self, value):
        """Execute the broadcast log table operation using the supplied protocol state."""
        self.__broadcastLogTable = value

    broadcastLogTable = _deprecated_property(
        broadcast_log_table, "broadcastLogTable", "broadcast_log_table"
    )

    @property
    @_canonical_api("groupTable", "group_table", "instance", {}, "fget")
    def group_table(self):
        """Contains the group addresses to which the device belongs. array"""
        return self.__groupTable

    @group_table.setter
    @_canonical_api("groupTable", "group_table", "instance", {}, "fset")
    def group_table(self, value):
        """Execute the group table operation using the supplied protocol state."""
        self.__groupTable = value

    groupTable = _deprecated_property(group_table, "groupTable", "group_table")

    @property
    @_canonical_api("maxJoinWaitTime", "max_join_wait_time", "instance", {}, "fget")
    def max_join_wait_time(self):
        """Network join timeout in seconds for LBD"""
        return self.__maxJoinWaitTime

    @max_join_wait_time.setter
    @_canonical_api("maxJoinWaitTime", "max_join_wait_time", "instance", {}, "fset")
    def max_join_wait_time(self, value):
        """Execute the max join wait time operation using the supplied protocol state."""
        self.__maxJoinWaitTime = value

    maxJoinWaitTime = _deprecated_property(
        max_join_wait_time, "maxJoinWaitTime", "max_join_wait_time"
    )

    @property
    @_canonical_api("pathDiscoveryTime", "path_discovery_time", "instance", {}, "fget")
    def path_discovery_time(self):
        """Timeout for path discovery in seconds."""
        return self.__pathDiscoveryTime

    @path_discovery_time.setter
    @_canonical_api("pathDiscoveryTime", "path_discovery_time", "instance", {}, "fset")
    def path_discovery_time(self, value):
        """Execute the path discovery time operation using the supplied protocol state."""
        self.__pathDiscoveryTime = value

    pathDiscoveryTime = _deprecated_property(
        path_discovery_time, "pathDiscoveryTime", "path_discovery_time"
    )

    @property
    @_canonical_api("activeKeyIndex", "active_key_index", "instance", {}, "fget")
    def active_key_index(self):
        """Index of the active GMK to be used for data transmission."""
        return self.__activeKeyIndex

    @active_key_index.setter
    @_canonical_api("activeKeyIndex", "active_key_index", "instance", {}, "fset")
    def active_key_index(self, value):
        """Execute the active key index operation using the supplied protocol state."""
        self.__activeKeyIndex = value

    activeKeyIndex = _deprecated_property(
        active_key_index, "activeKeyIndex", "active_key_index"
    )

    @property
    @_canonical_api("metricType", "metric_type", "instance", {}, "fget")
    def metric_type(self):
        """Metric Type to be used for routing purposes."""
        return self.__metricType

    @metric_type.setter
    @_canonical_api("metricType", "metric_type", "instance", {}, "fset")
    def metric_type(self, value):
        """Execute the metric type operation using the supplied protocol state."""
        self.__metricType = value

    metricType = _deprecated_property(metric_type, "metricType", "metric_type")

    @property
    @_canonical_api("coordShortAddress", "coord_short_address", "instance", {}, "fget")
    def coord_short_address(self):
        """Defines the short address of the coordinator."""
        return self.__coordShortAddress

    @coord_short_address.setter
    @_canonical_api("coordShortAddress", "coord_short_address", "instance", {}, "fset")
    def coord_short_address(self, value):
        """Execute the coord short address operation using the supplied protocol state."""
        self.__coordShortAddress = value

    coordShortAddress = _deprecated_property(
        coord_short_address, "coordShortAddress", "coord_short_address"
    )

    @property
    @_canonical_api(
        "disableDefaultRouting", "disable_default_routing", "instance", {}, "fget"
    )
    def disable_default_routing(self):
        """Is default routing (LOADng) disabled."""
        return self.__disableDefaultRouting

    @disable_default_routing.setter
    @_canonical_api(
        "disableDefaultRouting", "disable_default_routing", "instance", {}, "fset"
    )
    def disable_default_routing(self, value):
        """Execute the disable default routing operation using the supplied protocol state."""
        self.__disableDefaultRouting = value

    disableDefaultRouting = _deprecated_property(
        disable_default_routing, "disableDefaultRouting", "disable_default_routing"
    )

    @property
    @_canonical_api("deviceType", "device_type", "instance", {}, "fget")
    def device_type(self):
        """Defines the type of the device connected to the modem"""
        return self.__deviceType

    @device_type.setter
    @_canonical_api("deviceType", "device_type", "instance", {}, "fset")
    def device_type(self, value):
        """Execute the device type operation using the supplied protocol state."""
        self.__deviceType = value

    deviceType = _deprecated_property(device_type, "deviceType", "device_type")

    @property
    @_canonical_api(
        "defaultCoordRouteEnabled",
        "default_coord_route_enabled",
        "instance",
        {},
        "fget",
    )
    def default_coord_route_enabled(self):
        """If true, the default route will be created."""
        return self.__defaultCoordRouteEnabled

    @default_coord_route_enabled.setter
    @_canonical_api(
        "defaultCoordRouteEnabled",
        "default_coord_route_enabled",
        "instance",
        {},
        "fset",
    )
    def default_coord_route_enabled(self, value):
        """Execute the default coord route enabled operation using the supplied protocol state."""
        self.__defaultCoordRouteEnabled = value

    defaultCoordRouteEnabled = _deprecated_property(
        default_coord_route_enabled,
        "defaultCoordRouteEnabled",
        "default_coord_route_enabled",
    )

    @property
    @_canonical_api("destinationAddress", "destination_address", "instance", {}, "fget")
    def destination_address(self):
        """List of the addresses of the devices for which this LOADng

        router is providing connectivity."""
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
    @_canonical_api("lowLQI", "low_lqi", "instance", {}, "fget")
    def low_lqi(self):
        """PIB attribute 0x04."""
        return self.__lowLQI

    @low_lqi.setter
    @_canonical_api("lowLQI", "low_lqi", "instance", {}, "fset")
    def low_lqi(self, value):
        """Execute the low lqi operation using the supplied protocol state."""
        self.__lowLQI = value

    lowLQI = _deprecated_property(low_lqi, "lowLQI", "low_lqi")

    @property
    @_canonical_api("highLQI", "high_lqi", "instance", {}, "fget")
    def high_lqi(self):
        """PIB attribute 0x05."""
        return self.__highLQI

    @high_lqi.setter
    @_canonical_api("highLQI", "high_lqi", "instance", {}, "fset")
    def high_lqi(self, value):
        """Execute the high lqi operation using the supplied protocol state."""
        self.__highLQI = value

    highLQI = _deprecated_property(high_lqi, "highLQI", "high_lqi")

    @_canonical_api(
        "getAttributeIndexToRead",
        "get_attribute_index_to_read",
        "instance",
        {},
        "method",
    )
    def get_attribute_index_to_read(self, all_):
        """Select readable attributes using the access flags and prior read state."""
        attributes = []
        # LN is static and read only once.
        if all_ or not self.logical_name:
            attributes.append(1)
        # MaxHops
        if all_ or self.can_read(2):
            attributes.append(2)
        # WeakLqiValue
        if all_ or self.can_read(3):
            attributes.append(3)
        # SecurityLevel
        if all_ or self.can_read(4):
            attributes.append(4)
        # PrefixTable
        if all_ or self.can_read(5):
            attributes.append(5)
        # RoutingConfiguration
        if all_ or self.can_read(6):
            attributes.append(6)
        # BroadcastLogTableEntryTtl
        if all_ or self.can_read(7):
            attributes.append(7)
        # RoutingTable
        if all_ or self.can_read(8):
            attributes.append(8)
        # ContextInformationTable
        if all_ or self.can_read(9):
            attributes.append(9)
        # BlacklistTable
        if all_ or self.can_read(10):
            attributes.append(10)
        # BroadcastLogTable
        if all_ or self.can_read(11):
            attributes.append(11)
        # GroupTable
        if all_ or self.can_read(12):
            attributes.append(12)
        # MaxJoinWaitTime
        if all_ or self.can_read(13):
            attributes.append(13)
        # PathDiscoveryTime
        if all_ or self.can_read(14):
            attributes.append(14)
        # ActiveKeyIndex
        if all_ or self.can_read(15):
            attributes.append(15)
        # MetricType
        if all_ or self.can_read(16):
            attributes.append(16)
        if self.version > 0:
            # CoordShortAddress
            if all_ or self.can_read(17):
                attributes.append(17)
            # DisableDefaultRouting
            if all_ or self.can_read(18):
                attributes.append(18)
            # DeviceType
            if all_ or self.can_read(19):
                attributes.append(19)
            if self.version > 1:
                # DefaultCoordRouteEnabled
                if all_ or self.can_read(20):
                    attributes.append(20)
                # DestinationAddress
                if all_ or self.can_read(21):
                    attributes.append(21)
                if self.version > 2:
                    # LowLQI
                    if all_ or self.can_read(22):
                        attributes.append(22)
                    # HighLQI
                    if all_ or self.can_read(23):
                        attributes.append(23)
        if self.version >= 4:
            attributes.extend(i for i in range(24, 41) if all_ or self.can_read(i))
        return attributes

    getAttributeIndexToRead = _deprecated_method(
        get_attribute_index_to_read,
        "getAttributeIndexToRead",
        "get_attribute_index_to_read",
    )

    @_canonical_api(
        "getAttributeCount", "get_attribute_count", "instance", {}, "method"
    )
    def get_attribute_count(self):
        """Return the number of attributes supported by this object version."""
        if self.version >= 4:
            return 40
        if self.version == 0:
            return 16
        if self.version == 1:
            return 19
        if self.version == 2:
            return 21
        return 23

    getAttributeCount = _deprecated_method(
        get_attribute_count, "getAttributeCount", "get_attribute_count"
    )

    @_canonical_api("getMethodCount", "get_method_count", "instance", {}, "method")
    def get_method_count(self):
        """Return the number of methods supported by this object version."""
        return 0

    getMethodCount = _deprecated_method(
        get_method_count, "getMethodCount", "get_method_count"
    )

    @_canonical_api("getValue", "get_value", "instance", {}, "method")
    def get_value(self, settings, e):
        """Returns value of given attribute.

        Parameters:
            settings: DLMS settings.
            e: Get parameters.

        Returns:
            Value of the attribute index."""
        if self.version >= 4:
            if e.index == 24:
                return self.delay_low_lqi
            if e.index == 25:
                return self.delay_high_lqi
            if e.index == 26:
                return self.rreq_jitter_low_lqi
            if e.index == 27:
                return self.rreq_jitter_high_lqi
            if e.index == 28:
                return self.trickle_data_enabled
            if e.index == 29:
                return self.trickle_lqi_threshold_low
            if e.index == 30:
                return self.trickle_step
            if e.index == 31:
                return self.trickle_imin
            if e.index == 32:
                return self.trickle_max_ki
            if e.index == 33:
                return self.trickle_adaptive_imin
            if e.index == 34:
                return self.trickle_adaptive_ki
            if e.index == 35:
                return self.cluster_trickle_enabled
            if e.index == 36:
                return self.cluster_min_lqi
            if e.index == 37:
                return self.cluster_trickle_k
            if e.index == 38:
                return self.cluster_rreq_route_cost_deviation
            if e.index == 39:
                return self.cluster_trickle_i
            if e.index == 40:
                return self.trickle_lqi_threshold_high
        if e.index == 1:
            ret = _GXCommon.logical_name_to_bytes(self.logical_name)
        elif e.index == 2:
            ret = self.__maxHops
        elif e.index == 3:
            ret = self.__weakLqiValue
        elif e.index == 4:
            ret = self.__securityLevel
        elif e.index == 5:
            bb = GXByteBuffer()
            _api_value(bb, "set_uint8", "setUInt8")(DataType.ARRAY)
            if self.__prefixTable is None:
                _api_value(bb, "set_uint8", "setUInt8")(0)
            else:
                _GXCommon.set_object_count(len(self.__prefixTable), bb)
                for it in self.__prefixTable:
                    _GXCommon.set_data(settings, bb, DataType.UINT8, it)
            ret = bb.array()
        elif e.index == 6:
            bb = GXByteBuffer()
            _api_value(bb, "set_uint8", "setUInt8")(DataType.ARRAY)
            if self.__routingConfiguration is None:
                _api_value(bb, "set_uint8", "setUInt8")(0)
            else:
                _GXCommon.set_object_count(len(self.routing_configuration), bb)
                for it in self.__routingConfiguration:
                    _api_value(bb, "set_uint8", "setUInt8")(DataType.STRUCTURE)
                    _api_value(bb, "set_uint8", "setUInt8")(14)
                    _GXCommon.set_data(
                        settings,
                        bb,
                        DataType.UINT8,
                        _api_value(it, "net_traversal_time", "netTraversalTime"),
                    )
                    _GXCommon.set_data(
                        settings,
                        bb,
                        DataType.UINT16,
                        _api_value(
                            it, "routing_table_entry_ttl", "routingTableEntryTtl"
                        ),
                    )
                    _GXCommon.set_data(settings, bb, DataType.UINT8, it.kr)
                    _GXCommon.set_data(settings, bb, DataType.UINT8, it.km)
                    _GXCommon.set_data(settings, bb, DataType.UINT8, it.kc)
                    _GXCommon.set_data(settings, bb, DataType.UINT8, it.kq)
                    _GXCommon.set_data(settings, bb, DataType.UINT8, it.kh)
                    _GXCommon.set_data(settings, bb, DataType.UINT8, it.krt)
                    _GXCommon.set_data(
                        settings,
                        bb,
                        DataType.UINT8,
                        _api_value(it, "rreq_retries", "rreqRetries"),
                    )
                    _GXCommon.set_data(
                        settings,
                        bb,
                        DataType.UINT8,
                        _api_value(it, "rreq_req_wait", "rreqReqWait"),
                    )
                    _GXCommon.set_data(
                        settings,
                        bb,
                        DataType.UINT16,
                        _api_value(
                            it, "blacklist_table_entry_ttl", "blacklistTableEntryTtl"
                        ),
                    )
                    _GXCommon.set_data(
                        settings,
                        bb,
                        DataType.BOOLEAN,
                        _api_value(
                            it, "unicast_rreq_gen_enable", "unicastRreqGenEnable"
                        ),
                    )
                    _GXCommon.set_data(
                        settings,
                        bb,
                        DataType.BOOLEAN,
                        _api_value(it, "rlc_enabled", "rlcEnabled"),
                    )
                    _GXCommon.set_data(
                        settings,
                        bb,
                        DataType.UINT8,
                        _api_value(it, "add_rev_link_cost", "addRevLinkCost"),
                    )
            ret = bb.array()
        elif e.index == 7:
            ret = self.__broadcastLogTableEntryTtl
        elif e.index == 8:
            bb = GXByteBuffer()
            _api_value(bb, "set_uint8", "setUInt8")(DataType.ARRAY)
            if self.__routingTable is None:
                _api_value(bb, "set_uint8", "setUInt8")(0)
            else:
                _GXCommon.set_object_count(len(self.__routingTable), bb)
                for it in self.__routingTable:
                    _api_value(bb, "set_uint8", "setUInt8")(DataType.STRUCTURE)
                    _api_value(bb, "set_uint8", "setUInt8")(6)
                    _GXCommon.set_data(
                        settings,
                        bb,
                        DataType.UINT16,
                        _api_value(it, "destination_address", "destinationAddress"),
                    )
                    _GXCommon.set_data(
                        settings,
                        bb,
                        DataType.UINT16,
                        _api_value(it, "next_hop_address", "nextHopAddress"),
                    )
                    _GXCommon.set_data(
                        settings,
                        bb,
                        DataType.UINT16,
                        _api_value(it, "route_cost", "routeCost"),
                    )
                    _GXCommon.set_data(
                        settings,
                        bb,
                        DataType.UINT8,
                        _api_value(it, "hop_count", "hopCount"),
                    )
                    _GXCommon.set_data(
                        settings,
                        bb,
                        DataType.UINT8,
                        _api_value(it, "weak_link_count", "weakLinkCount"),
                    )
                    _GXCommon.set_data(
                        settings,
                        bb,
                        DataType.UINT16,
                        _api_value(it, "valid_time", "validTime"),
                    )
            ret = bb.array()
        elif e.index == 9:
            bb = GXByteBuffer()
            _api_value(bb, "set_uint8", "setUInt8")(DataType.ARRAY)
            if self.__contextInformationTable is None:
                _api_value(bb, "set_uint8", "setUInt8")(0)
            else:
                _GXCommon.set_object_count(len(self.__contextInformationTable), bb)
                for it in self.__contextInformationTable:
                    _api_value(bb, "set_uint8", "setUInt8")(DataType.STRUCTURE)
                    _api_value(bb, "set_uint8", "setUInt8")(5)
                    _GXCommon.set_data(settings, bb, DataType.BITSTRING, it.cid)
                    if it.context:
                        _GXCommon.set_data(
                            settings, bb, DataType.UINT8, len(it.context)
                        )
                    else:
                        _GXCommon.set_data(settings, bb, DataType.UINT8, 0)
                    _GXCommon.set_data(settings, bb, DataType.OCTET_STRING, it.context)
                    _GXCommon.set_data(settings, bb, DataType.BOOLEAN, it.compression)
                    _GXCommon.set_data(
                        settings,
                        bb,
                        DataType.UINT16,
                        _api_value(it, "valid_lifetime", "validLifetime"),
                    )
            ret = bb.array()
        elif e.index == 10:
            bb = GXByteBuffer()
            _api_value(bb, "set_uint8", "setUInt8")(DataType.ARRAY)
            if self.__blacklistTable is None:
                _api_value(bb, "set_uint8", "setUInt8")(0)
            else:
                _GXCommon.set_object_count(len(self.__blacklistTable), bb)
                for k, v in self.__blacklistTable:
                    _api_value(bb, "set_uint8", "setUInt8")(DataType.STRUCTURE)
                    _api_value(bb, "set_uint8", "setUInt8")(2)
                    _GXCommon.set_data(settings, bb, DataType.UINT16, k)
                    _GXCommon.set_data(settings, bb, DataType.UINT16, v)
            ret = bb.array()
        elif e.index == 11:
            bb = GXByteBuffer()
            _api_value(bb, "set_uint8", "setUInt8")(DataType.ARRAY)
            if self.__broadcastLogTable is None:
                _api_value(bb, "set_uint8", "setUInt8")(0)
            else:
                _GXCommon.set_object_count(len(self.__broadcastLogTable), bb)
                for it in self.__broadcastLogTable:
                    _api_value(bb, "set_uint8", "setUInt8")(DataType.STRUCTURE)
                    _api_value(bb, "set_uint8", "setUInt8")(3)
                    _GXCommon.set_data(
                        settings,
                        bb,
                        DataType.UINT16,
                        _api_value(it, "source_address", "sourceAddress"),
                    )
                    _GXCommon.set_data(
                        settings,
                        bb,
                        DataType.UINT8,
                        _api_value(it, "sequence_number", "sequenceNumber"),
                    )
                    _GXCommon.set_data(
                        settings,
                        bb,
                        DataType.UINT16,
                        _api_value(it, "valid_time", "validTime"),
                    )
            ret = bb.array()
        elif e.index == 12:
            bb = GXByteBuffer()
            _api_value(bb, "set_uint8", "setUInt8")(DataType.ARRAY)
            if self.__groupTable is None:
                _api_value(bb, "set_uint8", "setUInt8")(0)
            else:
                _GXCommon.set_object_count(len(self.__groupTable), bb)
                for it in self.__groupTable:
                    _GXCommon.set_data(settings, bb, DataType.UINT16, it)
            ret = bb.array()
        elif e.index == 13:
            ret = self.__maxJoinWaitTime
        elif e.index == 14:
            ret = self.__pathDiscoveryTime
        elif e.index == 15:
            ret = self.__activeKeyIndex
        elif e.index == 16:
            ret = self.__metricType
        elif e.index == 17:
            ret = self.__coordShortAddress
        elif e.index == 18:
            ret = self.__disableDefaultRouting
        elif e.index == 19:
            ret = self.__deviceType
        elif e.index == 20:
            ret = self.__defaultCoordRouteEnabled
        elif e.index == 21:
            bb = GXByteBuffer()
            _api_value(bb, "set_uint8", "setUInt8")(DataType.ARRAY)
            if self.__destinationAddress is None:
                _api_value(bb, "set_uint8", "setUInt8")(0)
            else:
                _GXCommon.set_object_count(len(self.__destinationAddress), bb)
                for it in self.__destinationAddress:
                    _GXCommon.set_data(settings, bb, DataType.UINT16, it)
            return bb.array()
        elif e.index == 22:
            ret = self.__lowLQI
        elif e.index == 23:
            ret = self.__highLQI
        else:
            ret = None
            e.error = ErrorCode.READ_WRITE_DENIED
        return ret

    getValue = _deprecated_method(get_value, "getValue", "get_value")

    @_canonical_api("setValue", "set_value", "instance", {}, "method")
    def set_value(self, settings, e):
        """Assign a decoded COSEM attribute and report invalid access in the event."""
        if self.version >= 4:
            if e.index == 24:
                self.delay_low_lqi = int(e.value)
                return
            if e.index == 25:
                self.delay_high_lqi = int(e.value)
                return
            if e.index == 26:
                self.rreq_jitter_low_lqi = int(e.value)
                return
            if e.index == 27:
                self.rreq_jitter_high_lqi = int(e.value)
                return
            if e.index == 28:
                self.trickle_data_enabled = bool(e.value)
                return
            if e.index == 29:
                self.trickle_lqi_threshold_low = int(e.value)
                return
            if e.index == 30:
                self.trickle_step = int(e.value)
                return
            if e.index == 31:
                self.trickle_imin = int(e.value)
                return
            if e.index == 32:
                self.trickle_max_ki = int(e.value)
                return
            if e.index == 33:
                self.trickle_adaptive_imin = bool(e.value)
                return
            if e.index == 34:
                self.trickle_adaptive_ki = bool(e.value)
                return
            if e.index == 35:
                self.cluster_trickle_enabled = bool(e.value)
                return
            if e.index == 36:
                self.cluster_min_lqi = int(e.value)
                return
            if e.index == 37:
                self.cluster_trickle_k = int(e.value)
                return
            if e.index == 38:
                self.cluster_rreq_route_cost_deviation = int(e.value)
                return
            if e.index == 39:
                self.cluster_trickle_i = int(e.value)
                return
            if e.index == 40:
                self.trickle_lqi_threshold_high = int(e.value)
                return
        if e.index == 1:
            self.logical_name = _GXCommon.to_logical_name(e.value)
        elif e.index == 2:
            self.__maxHops = e.value
        elif e.index == 3:
            self.__weakLqiValue = e.value
        elif e.index == 4:
            self.__securityLevel = e.value
        elif e.index == 5:
            self.__prefixTable.clear()
            if e.value:
                for it in e.value:
                    self.__prefixTable.append(it)
        elif e.index == 6:
            self.__routingConfiguration.clear()
            if e.value:
                for arr in e.value:
                    it = GXDLMSRoutingConfiguration()
                    _api_slot(it, "net_traversal_time", "netTraversalTime").value = arr[
                        0
                    ]
                    _api_slot(
                        it, "routing_table_entry_ttl", "routingTableEntryTtl"
                    ).value = arr[1]
                    it.kr = arr[2]
                    it.km = arr[3]
                    it.kc = arr[4]
                    it.kq = arr[5]
                    it.kh = arr[6]
                    it.krt = arr[7]
                    _api_slot(it, "rreq_retries", "rreqRetries").value = arr[8]
                    _api_slot(it, "rreq_req_wait", "rreqReqWait").value = arr[9]
                    _api_slot(
                        it, "blacklist_table_entry_ttl", "blacklistTableEntryTtl"
                    ).value = arr[10]
                    _api_slot(
                        it, "unicast_rreq_gen_enable", "unicastRreqGenEnable"
                    ).value = arr[11]
                    _api_slot(it, "rlc_enabled", "rlcEnabled").value = arr[12]
                    _api_slot(it, "add_rev_link_cost", "addRevLinkCost").value = arr[13]
                    self.__routingConfiguration.append(it)
        elif e.index == 7:
            self.__broadcastLogTableEntryTtl = e.value
        elif e.index == 8:
            self.__routingTable.clear()
            if e.value:
                for arr in e.value:
                    it = GXDLMSRoutingTable()
                    _api_slot(it, "destination_address", "destinationAddress").value = (
                        arr[0]
                    )
                    _api_slot(it, "next_hop_address", "nextHopAddress").value = arr[1]
                    _api_slot(it, "route_cost", "routeCost").value = arr[2]
                    _api_slot(it, "hop_count", "hopCount").value = arr[3]
                    _api_slot(it, "weak_link_count", "weakLinkCount").value = arr[4]
                    _api_slot(it, "valid_time", "validTime").value = arr[5]
                    self.__routingTable.append(it)
        elif e.index == 9:
            self.__contextInformationTable.clear()
            if e.value:
                for arr in e.value:
                    it = GXDLMSContextInformationTable()
                    it.cid = arr[0]
                    it.context = arr[2]
                    it.compression = arr[3]
                    _api_slot(it, "valid_lifetime", "validLifetime").value = arr[4]
                    self.__contextInformationTable.append(it)
        elif e.index == 10:
            self.__blacklistTable.clear()
            if e.value:
                for arr in e.value:
                    self.__blacklistTable.append((arr[0], arr[1]))
        elif e.index == 11:
            self.__broadcastLogTable.clear()
            if e.value:
                for arr in e.value:
                    it = GXDLMSBroadcastLogTable()
                    _api_slot(it, "source_address", "sourceAddress").value = arr[0]
                    _api_slot(it, "sequence_number", "sequenceNumber").value = arr[1]
                    _api_slot(it, "valid_time", "validTime").value = arr[2]
                    self.__broadcastLogTable.append(it)
        elif e.index == 12:
            self.__groupTable.clear()
            if e.value:
                for it in e.value:
                    self.__groupTable.append(it)
        elif e.index == 13:
            self.__maxJoinWaitTime = e.value
        elif e.index == 14:
            self.__pathDiscoveryTime = e.value
        elif e.index == 15:
            self.__activeKeyIndex = e.value
        elif e.index == 16:
            self.__metricType = e.value
        elif e.index == 17:
            self.__coordShortAddress = e.value
        elif e.index == 18:
            self.__disableDefaultRouting = e.value
        elif e.index == 19:
            self.__deviceType = DeviceType(e.value)
        elif e.index == 20:
            self.__defaultCoordRouteEnabled = e.value
        elif e.index == 21:
            self.__destinationAddress.clear()
            if e.value:
                for it in e.value:
                    self.__destinationAddress.append(it)
        elif e.index == 22:
            self.__lowLQI = e.value
        elif e.index == 23:
            self.__highLQI = e.value
        else:
            e.error = ErrorCode.READ_WRITE_DENIED

    setValue = _deprecated_method(set_value, "setValue", "set_value")

    @_canonical_api("getValues", "get_values", "instance", {}, "method")
    def get_values(self):
        """Returns attributes as an array.

        Returns:
            Collection of COSEM object values."""
        return (
            self.logical_name,
            self.__maxHops,
            self.__weakLqiValue,
            self.__securityLevel,
            self.__prefixTable,
            self.__routingConfiguration,
            self.__broadcastLogTableEntryTtl,
            self.__routingTable,
            self.__contextInformationTable,
            self.__blacklistTable,
            self.__broadcastLogTable,
            self.__groupTable,
            self.__maxJoinWaitTime,
            self.__pathDiscoveryTime,
            self.__activeKeyIndex,
            self.__metricType,
            self.__coordShortAddress,
            self.__disableDefaultRouting,
            self.__deviceType,
            self.__defaultCoordRouteEnabled,
            self.__destinationAddress,
            self.__lowLQI,
            self.__highLQI,
        ) + ((
            self.delay_low_lqi,
            self.delay_high_lqi,
            self.rreq_jitter_low_lqi,
            self.rreq_jitter_high_lqi,
            self.trickle_data_enabled,
            self.trickle_lqi_threshold_low,
            self.trickle_step,
            self.trickle_imin,
            self.trickle_max_ki,
            self.trickle_adaptive_imin,
            self.trickle_adaptive_ki,
            self.cluster_trickle_enabled,
            self.cluster_min_lqi,
            self.cluster_trickle_k,
            self.cluster_rreq_route_cost_deviation,
            self.cluster_trickle_i,
            self.trickle_lqi_threshold_high,
        ) if self.version >= 4 else ())

    getValues = _deprecated_method(get_values, "getValues", "get_values")

    @_canonical_api("getNames", "get_names", "instance", {}, "method")
    def get_names(self):
        """Return display labels in COSEM attribute-index order."""
        return (
            _GXLocalizer.gettext("Logical name"),
            _GXLocalizer.gettext("Max hops"),
            _GXLocalizer.gettext("Weak lqi value"),
            _GXLocalizer.gettext("Security level"),
            _GXLocalizer.gettext("Prefix table"),
            _GXLocalizer.gettext("Routing configuration"),
            _GXLocalizer.gettext("Broadcast log table entry ttl"),
            _GXLocalizer.gettext("Routing table"),
            _GXLocalizer.gettext("Context information table"),
            _GXLocalizer.gettext("Blacklist table"),
            _GXLocalizer.gettext("Broadcast log table"),
            _GXLocalizer.gettext("Group table"),
            _GXLocalizer.gettext("Max join wait time"),
            _GXLocalizer.gettext("Path discovery time"),
            _GXLocalizer.gettext("Active key index"),
            _GXLocalizer.gettext("Metric type"),
            _GXLocalizer.gettext("Coord short address"),
            _GXLocalizer.gettext("Disable default routing"),
            _GXLocalizer.gettext("Device type"),
            _GXLocalizer.gettext("Default coord route enabled"),
            _GXLocalizer.gettext("Destination address"),
            _GXLocalizer.gettext("Low lqi"),
            _GXLocalizer.gettext("High lqi"),
        ) + ((
            _GXLocalizer.gettext("Delay low lqi"),
            _GXLocalizer.gettext("Delay high lqi"),
            _GXLocalizer.gettext("Rreq jitter low lqi"),
            _GXLocalizer.gettext("Rreq jitter high lqi"),
            _GXLocalizer.gettext("Trickle data enabled"),
            _GXLocalizer.gettext("Trickle lqi threshold low"),
            _GXLocalizer.gettext("Trickle step"),
            _GXLocalizer.gettext("Trickle imin"),
            _GXLocalizer.gettext("Trickle max ki"),
            _GXLocalizer.gettext("Trickle adaptive imin"),
            _GXLocalizer.gettext("Trickle adaptive ki"),
            _GXLocalizer.gettext("Cluster trickle enabled"),
            _GXLocalizer.gettext("Cluster min lqi"),
            _GXLocalizer.gettext("Cluster trickle k"),
            _GXLocalizer.gettext("Cluster rreq route cost deviation"),
            _GXLocalizer.gettext("Cluster trickle i"),
            _GXLocalizer.gettext("Trickle lqi threshold high"),
        ) if self.version >= 4 else ())

    getNames = _deprecated_method(get_names, "getNames", "get_names")

    @_canonical_api("getDataType", "get_data_type", "instance", {}, "method")
    def get_data_type(self, index):
        """Returns device data type of selected attribute index.

        Parameters:
            index: Attribute index of the object.

        Returns:
            Device data type of the object."""
        # LN.
        if self.version >= 4:
            if index == 24:
                return DataType.UINT16
            if index == 25:
                return DataType.UINT16
            if index == 26:
                return DataType.UINT8
            if index == 27:
                return DataType.UINT8
            if index == 28:
                return DataType.BOOLEAN
            if index == 29:
                return DataType.UINT8
            if index == 30:
                return DataType.UINT8
            if index == 31:
                return DataType.UINT16
            if index == 32:
                return DataType.UINT8
            if index == 33:
                return DataType.BOOLEAN
            if index == 34:
                return DataType.BOOLEAN
            if index == 35:
                return DataType.BOOLEAN
            if index == 36:
                return DataType.UINT8
            if index == 37:
                return DataType.UINT8
            if index == 38:
                return DataType.UINT8
            if index == 39:
                return DataType.UINT16
            if index == 40:
                return DataType.UINT8
        if index == 1:
            return DataType.OCTET_STRING
        # MaxHops
        if index == 2:
            return DataType.UINT8
        # WeakLqiValue
        if index == 3:
            return DataType.UINT8
        # SecurityLevel
        if index == 4:
            return DataType.UINT8
        # PrefixTable
        if index == 5:
            return DataType.ARRAY
        # RoutingConfiguration
        if index == 6:
            return DataType.ARRAY
        # BroadcastLogTableEntryTtl
        if index == 7:
            return DataType.UINT16
        # RoutingTable
        if index == 8:
            return DataType.ARRAY
        # ContextInformationTable
        if index == 9:
            return DataType.ARRAY
        # BlacklistTable
        if index == 10:
            return DataType.ARRAY
        # BroadcastLogTable
        if index == 11:
            return DataType.ARRAY
        # GroupTable
        if index == 12:
            return DataType.ARRAY
        # MaxJoinWaitTime
        if index == 13:
            return DataType.UINT16
        # PathDiscoveryTime
        if index == 14:
            return DataType.UINT8
        # ActiveKeyIndex
        if index == 15:
            return DataType.UINT8
        # MetricType
        if index == 16:
            return DataType.UINT8
        if self.version > 0:
            # CoordShortAddress
            if index == 17:
                return DataType.UINT16
            # DisableDefaultRouting
            if index == 18:
                return DataType.BOOLEAN
            # DeviceType
            if index == 19:
                return DataType.ENUM
            if self.version > 1:
                # DefaultCoordRouteEnabled
                if index == 20:
                    return DataType.BOOLEAN
                # DestinationAddress
                if index == 21:
                    return DataType.ARRAY
                # LowLQI
                if index == 22:
                    return DataType.UINT8
                # HighLQI
                if index == 23:
                    return DataType.UINT8
        raise ValueError("GetDataType failed. Invalid attribute index.")

    getDataType = _deprecated_method(get_data_type, "getDataType", "get_data_type")

    def __loadPrefixTable(self, reader):
        """Restore the prefix table entries from their persisted representation."""
        self.__prefixTable.clear()
        if _api_value(reader, "is_start_element", "isStartElement")(
            "PrefixTable", True
        ):
            while _api_value(reader, "is_start_element", "isStartElement")(
                "Value", False
            ):
                self.__prefixTable.append(
                    _api_value(
                        reader, "read_element_content_as_int", "readElementContentAsInt"
                    )("Value")
                )
            _api_value(reader, "read_end_element", "readEndElement")("PrefixTable")

    def __loadRoutingConfiguration(self, reader):
        """Restore the routing configuration entries from their persisted representation."""
        self.__routingConfiguration.clear()
        if _api_value(reader, "is_start_element", "isStartElement")(
            "RoutingConfiguration", True
        ):
            while _api_value(reader, "is_start_element", "isStartElement")(
                "Item", True
            ):
                it = GXDLMSRoutingConfiguration()
                self.__routingConfiguration.append(it)
                _api_slot(it, "net_traversal_time", "netTraversalTime").value = (
                    _api_value(
                        reader, "read_element_content_as_int", "readElementContentAsInt"
                    )("NetTraversalTime")
                )
                _api_slot(
                    it, "routing_table_entry_ttl", "routingTableEntryTtl"
                ).value = _api_value(
                    reader, "read_element_content_as_int", "readElementContentAsInt"
                )(
                    "RoutingTableEntryTtl"
                )
                it.kr = _api_value(
                    reader, "read_element_content_as_int", "readElementContentAsInt"
                )("Kr")
                it.km = _api_value(
                    reader, "read_element_content_as_int", "readElementContentAsInt"
                )("Km")
                it.kc = _api_value(
                    reader, "read_element_content_as_int", "readElementContentAsInt"
                )("Kc")
                it.kq = _api_value(
                    reader, "read_element_content_as_int", "readElementContentAsInt"
                )("Kq")
                it.kh = _api_value(
                    reader, "read_element_content_as_int", "readElementContentAsInt"
                )("Kh")
                it.krt = _api_value(
                    reader, "read_element_content_as_int", "readElementContentAsInt"
                )("Krt")
                _api_slot(it, "rreq_retries", "rreqRetries").value = _api_value(
                    reader, "read_element_content_as_int", "readElementContentAsInt"
                )("RreqRetries")
                _api_slot(it, "rreq_req_wait", "rreqReqWait").value = _api_value(
                    reader, "read_element_content_as_int", "readElementContentAsInt"
                )("RreqReqWait")
                _api_slot(
                    it, "blacklist_table_entry_ttl", "blacklistTableEntryTtl"
                ).value = _api_value(
                    reader, "read_element_content_as_int", "readElementContentAsInt"
                )(
                    "BlacklistTableEntryTtl"
                )
                _api_slot(
                    it, "unicast_rreq_gen_enable", "unicastRreqGenEnable"
                ).value = (
                    _api_value(
                        reader, "read_element_content_as_int", "readElementContentAsInt"
                    )("UnicastRreqGenEnable")
                    != 0
                )
                _api_slot(it, "rlc_enabled", "rlcEnabled").value = (
                    _api_value(
                        reader, "read_element_content_as_int", "readElementContentAsInt"
                    )("RlcEnabled")
                    != 0
                )
                _api_slot(it, "add_rev_link_cost", "addRevLinkCost").value = _api_value(
                    reader, "read_element_content_as_int", "readElementContentAsInt"
                )("AddRevLinkCost")
            _api_value(reader, "read_end_element", "readEndElement")(
                "RoutingConfiguration"
            )

    def __loadRoutingTable(self, reader):
        """Restore the routing table entries from their persisted representation."""
        self.__routingTable.clear()
        if _api_value(reader, "is_start_element", "isStartElement")(
            "RoutingTable", True
        ):
            while _api_value(reader, "is_start_element", "isStartElement")(
                "Item", True
            ):
                it = GXDLMSRoutingTable()
                self.__routingTable.append(it)
                _api_slot(it, "destination_address", "destinationAddress").value = (
                    _api_value(
                        reader, "read_element_content_as_int", "readElementContentAsInt"
                    )("DestinationAddress")
                )
                _api_slot(it, "next_hop_address", "nextHopAddress").value = _api_value(
                    reader, "read_element_content_as_int", "readElementContentAsInt"
                )("NextHopAddress")
                _api_slot(it, "route_cost", "routeCost").value = _api_value(
                    reader, "read_element_content_as_int", "readElementContentAsInt"
                )("RouteCost")
                _api_slot(it, "hop_count", "hopCount").value = _api_value(
                    reader, "read_element_content_as_int", "readElementContentAsInt"
                )("HopCount")
                _api_slot(it, "weak_link_count", "weakLinkCount").value = _api_value(
                    reader, "read_element_content_as_int", "readElementContentAsInt"
                )("WeakLinkCount")
                _api_slot(it, "valid_time", "validTime").value = _api_value(
                    reader, "read_element_content_as_int", "readElementContentAsInt"
                )("ValidTime")
            _api_value(reader, "read_end_element", "readEndElement")("RoutingTable")

    def __loadContextInformationTable(self, reader):
        """Restore the context information table entries from their persisted representation."""
        self.__contextInformationTable.clear()
        if _api_value(reader, "is_start_element", "isStartElement")(
            "ContextInformationTable", True
        ):
            while _api_value(reader, "is_start_element", "isStartElement")(
                "Item", True
            ):
                it = GXDLMSContextInformationTable()
                self.__contextInformationTable.append(it)
                it.cid = _api_value(
                    reader,
                    "read_element_content_as_string",
                    "readElementContentAsString",
                )("CID")
                it.context = GXByteBuffer.hex_to_bytes(
                    _api_value(
                        reader,
                        "read_element_content_as_string",
                        "readElementContentAsString",
                    )("Context")
                )
                it.compression = (
                    _api_value(
                        reader, "read_element_content_as_int", "readElementContentAsInt"
                    )("Compression")
                    != 0
                )
                _api_slot(it, "valid_lifetime", "validLifetime").value = _api_value(
                    reader, "read_element_content_as_int", "readElementContentAsInt"
                )("ValidLifetime")
            _api_value(reader, "read_end_element", "readEndElement")(
                "ContextInformationTable"
            )

    def __loadBlacklistTable(self, reader):
        """Restore the blacklist table entries from their persisted representation."""
        self.__blacklistTable.clear()
        if _api_value(reader, "is_start_element", "isStartElement")(
            "BlacklistTable", True
        ):
            while _api_value(reader, "is_start_element", "isStartElement")(
                "Item", True
            ):
                k = _api_value(
                    reader, "read_element_content_as_int", "readElementContentAsInt"
                )("Key")
                v = _api_value(
                    reader, "read_element_content_as_int", "readElementContentAsInt"
                )("Value")
                self.__blacklistTable.append((k, v))
            _api_value(reader, "read_end_element", "readEndElement")("BlacklistTable")

    def __loadBroadcastLogTable(self, reader):
        """Restore the broadcast log table entries from their persisted representation."""
        self.__broadcastLogTable.clear()
        if _api_value(reader, "is_start_element", "isStartElement")(
            "BroadcastLogTable", True
        ):
            while _api_value(reader, "is_start_element", "isStartElement")(
                "Item", True
            ):
                it = GXDLMSBroadcastLogTable()
                self.__broadcastLogTable.append(it)
                _api_slot(it, "source_address", "sourceAddress").value = _api_value(
                    reader, "read_element_content_as_int", "readElementContentAsInt"
                )("SourceAddress")
                _api_slot(it, "sequence_number", "sequenceNumber").value = _api_value(
                    reader, "read_element_content_as_int", "readElementContentAsInt"
                )("SequenceNumber")
                _api_slot(it, "valid_time", "validTime").value = _api_value(
                    reader, "read_element_content_as_int", "readElementContentAsInt"
                )("ValidTime")
            _api_value(reader, "read_end_element", "readEndElement")(
                "BroadcastLogTable"
            )

    def __loadGroupTable(self, reader):
        """Restore the group table entries from their persisted representation."""
        self.__groupTable.clear()
        if _api_value(reader, "is_start_element", "isStartElement")("GroupTable", True):
            while _api_value(reader, "is_start_element", "isStartElement")(
                "Value", False
            ):
                self.__groupTable.append(
                    _api_value(
                        reader, "read_element_content_as_int", "readElementContentAsInt"
                    )("Value")
                )
            _api_value(reader, "read_end_element", "readEndElement")("GroupTable")

    def __loadDestinationAddress(self, reader):
        """Restore the destination address entries from their persisted representation."""
        self.__destinationAddress.clear()
        if _api_value(reader, "is_start_element", "isStartElement")(
            "DestinationAddress", True
        ):
            while _api_value(reader, "is_start_element", "isStartElement")(
                "Value", False
            ):
                self.__destinationAddress.append(
                    _api_value(
                        reader, "read_element_content_as_int", "readElementContentAsInt"
                    )("Value")
                )
            _api_value(reader, "read_end_element", "readEndElement")(
                "DestinationAddress"
            )

    def load(self, reader):
        """Restore COSEM attributes from the supplied Gurux XML reader."""
        self.__maxHops = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("MaxHops")
        self.__weakLqiValue = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("WeakLqiValue")
        self.__securityLevel = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("SecurityLevel")
        self.__loadPrefixTable(reader)
        self.__loadRoutingConfiguration(reader)
        self.__broadcastLogTableEntryTtl = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("BroadcastLogTableEntryTtl")
        self.__loadRoutingTable(reader)
        self.__loadContextInformationTable(reader)
        self.__loadBlacklistTable(reader)
        self.__loadBroadcastLogTable(reader)
        self.__loadGroupTable(reader)
        self.__maxJoinWaitTime = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("MaxJoinWaitTime")
        self.__pathDiscoveryTime = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("PathDiscoveryTime")
        self.__activeKeyIndex = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("ActiveKeyIndex")
        self.__metricType = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("MetricType")
        self.__coordShortAddress = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("CoordShortAddress")
        self.__disableDefaultRouting = (
            _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )("DisableDefaultRouting")
            != 0
        )
        self.__deviceType = DeviceType(
            _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )("DeviceType")
        )
        self.__defaultCoordRouteEnabled = (
            _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )("DefaultCoordRouteEnabled")
            != 0
        )
        self.__loadDestinationAddress(reader)
        self.__lowLQI = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("LowLQI")
        self.__highLQI = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("HighLQI")

    def __savePrefixTable(self, writer):
        """Write the prefix table entries to their persisted representation."""
        if self.__prefixTable:
            _api_value(writer, "write_start_element", "writeStartElement")(
                "PrefixTable"
            )
            for it in self.__prefixTable:
                _api_value(writer, "write_element_object", "writeElementObject")(
                    "Value", it
                )
            _api_value(writer, "write_end_element", "writeEndElement")()

    def __saveRoutingConfiguration(self, writer):
        """Write the routing configuration entries to their persisted representation."""
        if self.__routingConfiguration:
            _api_value(writer, "write_start_element", "writeStartElement")(
                "RoutingConfiguration"
            )
            for it in self.__routingConfiguration:
                _api_value(writer, "write_start_element", "writeStartElement")("Item")
                _api_value(writer, "write_element_string", "writeElementString")(
                    "NetTraversalTime",
                    _api_value(it, "net_traversal_time", "netTraversalTime"),
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "RoutingTableEntryTtl",
                    _api_value(it, "routing_table_entry_ttl", "routingTableEntryTtl"),
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "Kr", it.kr
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "Km", it.km
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "Kc", it.kc
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "Kq", it.kq
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "Kh", it.kh
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "Krt", it.krt
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "RreqRetries", _api_value(it, "rreq_retries", "rreqRetries")
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "RreqReqWait", _api_value(it, "rreq_req_wait", "rreqReqWait")
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "BlacklistTableEntryTtl",
                    _api_value(
                        it, "blacklist_table_entry_ttl", "blacklistTableEntryTtl"
                    ),
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "UnicastRreqGenEnable",
                    _api_value(it, "unicast_rreq_gen_enable", "unicastRreqGenEnable"),
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "RlcEnabled", _api_value(it, "rlc_enabled", "rlcEnabled")
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "AddRevLinkCost",
                    _api_value(it, "add_rev_link_cost", "addRevLinkCost"),
                )
                _api_value(writer, "write_end_element", "writeEndElement")()
            _api_value(writer, "write_end_element", "writeEndElement")()

    def __saveRoutingTable(self, writer):
        """Write the routing table entries to their persisted representation."""
        if self.__routingTable:
            _api_value(writer, "write_start_element", "writeStartElement")(
                "RoutingTable"
            )
            for it in self.__routingTable:
                _api_value(writer, "write_start_element", "writeStartElement")("Item")
                _api_value(writer, "write_element_string", "writeElementString")(
                    "DestinationAddress",
                    _api_value(it, "destination_address", "destinationAddress"),
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "NextHopAddress",
                    _api_value(it, "next_hop_address", "nextHopAddress"),
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "RouteCost", _api_value(it, "route_cost", "routeCost")
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "HopCount", _api_value(it, "hop_count", "hopCount")
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "WeakLinkCount", _api_value(it, "weak_link_count", "weakLinkCount")
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "ValidTime", _api_value(it, "valid_time", "validTime")
                )
                _api_value(writer, "write_end_element", "writeEndElement")()
            _api_value(writer, "write_end_element", "writeEndElement")()

    def __saveContextInformationTable(self, writer):
        """Write the context information table entries to their persisted representation."""
        if self.__contextInformationTable:
            _api_value(writer, "write_start_element", "writeStartElement")(
                "ContextInformationTable"
            )
            for it in self.__contextInformationTable:
                _api_value(writer, "write_start_element", "writeStartElement")("Item")
                _api_value(writer, "write_element_string", "writeElementString")(
                    "CID", it.cid
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "Context", GXByteBuffer.hex(it.context)
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "Compression", it.compression
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "ValidLifetime", _api_value(it, "valid_lifetime", "validLifetime")
                )
                _api_value(writer, "write_end_element", "writeEndElement")()
            _api_value(writer, "write_end_element", "writeEndElement")()

    def __saveBlacklistTable(self, writer):
        """Write the blacklist table entries to their persisted representation."""
        if self.__blacklistTable:
            _api_value(writer, "write_start_element", "writeStartElement")(
                "BlacklistTable"
            )
            for k, v in self.__blacklistTable:
                _api_value(writer, "write_start_element", "writeStartElement")("Item")
                _api_value(writer, "write_element_object", "writeElementObject")(
                    "Key", k
                )
                _api_value(writer, "write_element_object", "writeElementObject")(
                    "Value", v
                )
                _api_value(writer, "write_end_element", "writeEndElement")()
            _api_value(writer, "write_end_element", "writeEndElement")()

    def __saveBroadcastLogTable(self, writer):
        """Write the broadcast log table entries to their persisted representation."""
        if self.__broadcastLogTable:
            _api_value(writer, "write_start_element", "writeStartElement")(
                "BroadcastLogTable"
            )
            for it in self.__broadcastLogTable:
                _api_value(writer, "write_start_element", "writeStartElement")("Item")
                _api_value(writer, "write_element_object", "writeElementObject")(
                    "SourceAddress", _api_value(it, "source_address", "sourceAddress")
                )
                _api_value(writer, "write_element_object", "writeElementObject")(
                    "SequenceNumber",
                    _api_value(it, "sequence_number", "sequenceNumber"),
                )
                _api_value(writer, "write_element_object", "writeElementObject")(
                    "ValidTime", _api_value(it, "valid_time", "validTime")
                )
                _api_value(writer, "write_end_element", "writeEndElement")()
            _api_value(writer, "write_end_element", "writeEndElement")()

    def __saveGroupTable(self, writer):
        """Write the group table entries to their persisted representation."""
        if self.__groupTable:
            _api_value(writer, "write_start_element", "writeStartElement")("GroupTable")
            for it in self.__groupTable:
                _api_value(writer, "write_element_object", "writeElementObject")(
                    "Value", it
                )
            _api_value(writer, "write_end_element", "writeEndElement")()

    def __saveDestinationAddress(self, writer):
        """Write the destination address entries to their persisted representation."""
        if self.__destinationAddress:
            _api_value(writer, "write_start_element", "writeStartElement")(
                "DestinationAddress"
            )
            for it in self.__destinationAddress:
                _api_value(writer, "write_element_object", "writeElementObject")(
                    "Value", it
                )
            _api_value(writer, "write_end_element", "writeEndElement")()

    def save(self, writer):
        """Write the current COSEM attributes to the supplied Gurux XML writer."""
        _api_value(writer, "write_element_string", "writeElementString")(
            "MaxHops", self.__maxHops
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "WeakLqiValue", self.__weakLqiValue
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "SecurityLevel", self.__securityLevel
        )
        self.__savePrefixTable(writer)
        self.__saveRoutingConfiguration(writer)
        _api_value(writer, "write_element_string", "writeElementString")(
            "BroadcastLogTableEntryTtl", self.__broadcastLogTableEntryTtl
        )
        self.__saveRoutingTable(writer)
        self.__saveContextInformationTable(writer)
        self.__saveBlacklistTable(writer)
        self.__saveBroadcastLogTable(writer)
        self.__saveGroupTable(writer)
        _api_value(writer, "write_element_string", "writeElementString")(
            "MaxJoinWaitTime", self.__maxJoinWaitTime
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "PathDiscoveryTime", self.__pathDiscoveryTime
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "ActiveKeyIndex", self.__activeKeyIndex
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "MetricType", self.__metricType
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "CoordShortAddress", self.__coordShortAddress
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "DisableDefaultRouting", self.__disableDefaultRouting
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "DeviceType", self.__deviceType
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "DefaultCoordRouteEnabled", self.__defaultCoordRouteEnabled
        )
        self.__saveDestinationAddress(writer)
        _api_value(writer, "write_element_string", "writeElementString")(
            "LowLQI", self.__lowLQI
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "HighLQI", self.__highLQI
        )

    logical_name, logicalName = _migrated_attribute("logicalName", "logical_name")
