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
"""COSEM interface class 95: WiSunSetup."""

from .._api_migration import _canonical_api


from ._cosem_support import _CosemObject, _alias, _legacy
from .GXDLMSObject import GXDLMSObject
from ..enums import DataType, ObjectType, ErrorCode
from .gx_wi_sun_channel_exclusions import GXWiSunChannelExclusions
from .gx_wi_sun_channel_plan import GXWiSunChannelPlan
from .gx_wi_sun_excluded_channels import GXWiSunExcludedChannels


class GXDLMSWiSunSetup(_CosemObject):
    """Implement WiSunSetup attributes and protocol serialization.

    Fields use snake_case; camelCase properties delegate with a
    DeprecationWarning. See the migration guide for interface aliases.
    """

    _ATTRIBUTES = (
        ("network_name", "NetworkName", DataType.OCTET_STRING),
        ("routing_method", "RoutingMethod", DataType.ENUM),
        ("pan_id", "PanId", DataType.UINT16),
        ("discovery_minimum_interval", "DiscoveryMinimumInterval", DataType.UINT8),
        ("discovery_maximum_interval", "DiscoveryMaximumInterval", DataType.UINT8),
        ("data_message_minimum_interval", "DataMessageMinimumInterval", DataType.UINT8),
        ("data_message_maximum_interval", "DataMessageMaximumInterval", DataType.UINT8),
        ("default_dio_interval_minimum", "DefaultDioIntervalMinimum", DataType.UINT8),
        (
            "default_dio_interval_doublings",
            "DefaultDioIntervalDoublings",
            DataType.UINT8,
        ),
        ("channel_plan", "ChannelPlan", GXWiSunChannelPlan),
        ("channel_function", "ChannelFunction", DataType.ENUM),
        ("excluded_channels", "ExcludedChannels", GXWiSunExcludedChannels),
        ("join_state", "JoinState", DataType.ENUM),
        (
            "regulatory_channel_exclusions",
            "RegulatoryChannelExclusions",
            GXWiSunChannelExclusions,
        ),
    )
    """Attribute field names, XML tags and nested AXDR types."""
    _METHODS = ("Reset Join State",)
    """Action labels in protocol index order."""
    _MAX_VERSION = 0
    """Highest supported interface version."""

    _XML_FIELDS = (
        ("NetworkName", "network_name", "typed", None),
        ("RoutingMethod", "routing_method", "typed", None),
        ("PanId", "pan_id", "typed", None),
        ("DiscoveryMinimumInterval", "discovery_minimum_interval", "typed", None),
        ("DiscoveryMaximumInterval", "discovery_maximum_interval", "typed", None),
        ("DataMessageMinimumInterval", "data_message_minimum_interval", "typed", None),
        ("DataMessageMaximumInterval", "data_message_maximum_interval", "typed", None),
        ("DefaultDioIntervalMinimum", "default_dio_interval_minimum", "typed", None),
        (
            "DefaultDioIntervalDoublings",
            "default_dio_interval_doublings",
            "typed",
            None,
        ),
        ("ChannelPlan", "channel_plan", "typed", None),
        ("ChannelFunction", "channel_function", "typed", None),
        ("ExcludedChannels", "excluded_channels", "typed", None),
        ("JoinState", "join_state", "typed", None),
        ("RegulatoryChannelExclusions", "regulatory_channel_exclusions", "typed", None),
    )
    """Reference XML tags, canonical field paths and serialization modes."""

    def __init__(self, ln: str = "0.0.34.0.0.255", sn: int = 0) -> None:
        """Initialize protocol defaults.

        Args:
            ln: Six-component OBIS logical name, or None for an unassigned name.
            sn: Base address for short-name referencing; zero for logical names.
        """
        GXDLMSObject.__init__(self, ObjectType.WI_SUN_SETUP, ln, sn)
        self.version = 0
        self.network_name = bytearray()
        self.routing_method = 1
        self.pan_id = 0
        self.discovery_minimum_interval = 0
        self.discovery_maximum_interval = 0
        self.data_message_minimum_interval = 10
        self.data_message_maximum_interval = 3
        self.default_dio_interval_minimum = 0
        self.default_dio_interval_doublings = 0
        self.channel_plan = GXWiSunChannelPlan()
        self.channel_function = 0
        self.excluded_channels = GXWiSunExcludedChannels()
        self.join_state = 0
        self.regulatory_channel_exclusions = GXWiSunChannelExclusions()

    networkName = _alias("network_name", "networkName")
    routingMethod = _alias("routing_method", "routingMethod")
    panId = _alias("pan_id", "panId")
    discoveryMinimumInterval = _alias(
        "discovery_minimum_interval", "discoveryMinimumInterval"
    )
    discoveryMaximumInterval = _alias(
        "discovery_maximum_interval", "discoveryMaximumInterval"
    )
    dataMessageMinimumInterval = _alias(
        "data_message_minimum_interval", "dataMessageMinimumInterval"
    )
    dataMessageMaximumInterval = _alias(
        "data_message_maximum_interval", "dataMessageMaximumInterval"
    )
    defaultDioIntervalMinimum = _alias(
        "default_dio_interval_minimum", "defaultDioIntervalMinimum"
    )
    defaultDioIntervalDoublings = _alias(
        "default_dio_interval_doublings", "defaultDioIntervalDoublings"
    )
    channelPlan = _alias("channel_plan", "channelPlan")
    channelFunction = _alias("channel_function", "channelFunction")
    excludedChannels = _alias("excluded_channels", "excludedChannels")
    joinState = _alias("join_state", "joinState")
    regulatoryChannelExclusions = _alias(
        "regulatory_channel_exclusions", "regulatoryChannelExclusions"
    )

    @_canonical_api("resetJoinState", "reset_join_state", "instance", {}, "method")
    def reset_join_state(self, client):
        """Encode action 1 using client.method and return its request frames."""
        return client.method(self, 1, 0, DataType.INT8)

    resetJoinState = _legacy("reset_join_state")

    def invoke(self, settings, e):
        """Apply the reference reset for an integer-zero parameter; deny other actions."""
        if (
            e.index != 1
            or not isinstance(e.parameters, int)
            or isinstance(e.parameters, bool)
            or e.parameters != 0
        ):
            e.error = ErrorCode.READ_WRITE_DENIED
            return None
        self.join_state = 0
        return None
