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
"""COSEM interface class 128: LoRaWanSetup."""

from .._api_migration import _canonical_api


from ._cosem_support import _CosemObject, _alias, _legacy
from .GXDLMSObject import GXDLMSObject
from ..enums import DataType, ObjectType
from .gx_lo_ra_wan_device_operation import GXLoRaWanDeviceOperation
from .gx_lo_ra_wan_modem_versions import GXLoRaWanModemVersions
from .gx_lo_ra_wan_multicast_parameters import GXLoRaWanMulticastParameters


class GXDLMSLoRaWanSetup(_CosemObject):
    """Implement LoRaWanSetup attributes and protocol serialization.

    Fields use snake_case; camelCase properties delegate with a
    DeprecationWarning. See the migration guide for interface aliases.
    """

    _ATTRIBUTES = (
        ("class_", "Class", DataType.ENUM),
        ("state", "State", DataType.ENUM),
        ("maximum_transmit_eirp_setting", "MaximumTransmitEirpSetting", DataType.INT8),
        ("adaptive_data_rate_mode", "AdaptiveDataRateMode", DataType.BOOLEAN),
        ("regional_parameters", "RegionalParameters", DataType.ENUM),
        ("device_operation", "DeviceOperation", GXLoRaWanDeviceOperation),
        ("modem_versions", "ModemVersions", GXLoRaWanModemVersions),
        ("device_address", "DeviceAddress", DataType.UINT32),
        ("join_strategy", "JoinStrategy", DataType.ENUM),
        (
            "multicast_parameters",
            "MulticastParameters",
            ("array", GXLoRaWanMulticastParameters),
        ),
    )
    """Attribute field names, XML tags and nested AXDR types."""
    _METHODS = ("Disconnect From Network", "Change Class", "Change Region")
    """Action labels in protocol index order."""
    _MAX_VERSION = 0
    """Highest supported interface version."""

    _XML_FIELDS = (
        ("Class", "class_", "typed", None),
        ("State", "state", "typed", None),
        ("MaximumTransmitEirpSetting", "maximum_transmit_eirp_setting", "typed", None),
        ("AdaptiveDataRateMode", "adaptive_data_rate_mode", "typed", None),
        ("RegionalParameters", "regional_parameters", "typed", None),
        ("DeviceOperation", "device_operation", "typed", None),
        ("ModemVersions", "modem_versions", "typed", None),
        ("DeviceAddress", "device_address", "typed", None),
        ("JoinStrategy", "join_strategy", "typed", None),
        ("MulticastParameters", "multicast_parameters", "typed", None),
    )
    """Reference XML tags, canonical field paths and serialization modes."""

    def __init__(self, ln: str = "0.0.25.14.0.255", sn: int = 0) -> None:
        """Initialize protocol defaults.

        Args:
            ln: Six-component OBIS logical name, or None for an unassigned name.
            sn: Base address for short-name referencing; zero for logical names.
        """
        GXDLMSObject.__init__(self, ObjectType.LORAWAN_SETUP, ln, sn)
        self.version = 0
        self.class_ = 0
        self.state = 0
        self.maximum_transmit_eirp_setting = 0
        self.adaptive_data_rate_mode = False
        self.regional_parameters = 0
        self.device_operation = GXLoRaWanDeviceOperation()
        self.modem_versions = GXLoRaWanModemVersions()
        self.device_address = 0
        self.join_strategy = 0
        self.multicast_parameters = []

    maximumTransmitEirpSetting = _alias(
        "maximum_transmit_eirp_setting", "maximumTransmitEirpSetting"
    )
    adaptiveDataRateMode = _alias("adaptive_data_rate_mode", "adaptiveDataRateMode")
    regionalParameters = _alias("regional_parameters", "regionalParameters")
    deviceOperation = _alias("device_operation", "deviceOperation")
    modemVersions = _alias("modem_versions", "modemVersions")
    deviceAddress = _alias("device_address", "deviceAddress")
    joinStrategy = _alias("join_strategy", "joinStrategy")
    multicastParameters = _alias("multicast_parameters", "multicastParameters")

    @_canonical_api(
        "disconnectFromNetwork", "disconnect_from_network", "instance", {}, "method"
    )
    def disconnect_from_network(self, client):
        """Encode action 1 using client.method and return its request frames."""
        return client.method(self, 1, 0, DataType.INT8)

    disconnectFromNetwork = _legacy("disconnect_from_network")

    @_canonical_api("changeClass", "change_class", "instance", {}, "method")
    def change_class(self, client, value):
        """Encode action 2 using client.method and return its request frames."""
        return client.method(self, 2, value, DataType.ENUM)

    changeClass = _legacy("change_class")

    @_canonical_api("changeRegion", "change_region", "instance", {}, "method")
    def change_region(self, client, value):
        """Encode action 3 using client.method and return its request frames."""
        return client.method(self, 3, value, DataType.ENUM)

    changeRegion = _legacy("change_region")
