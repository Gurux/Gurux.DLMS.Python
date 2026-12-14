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
"""COSEM interface class 104: ZigBeeNetworkControl."""

from .._api_migration import _api_value, _canonical_api


from ._cosem_support import _CosemObject, _alias, _legacy
from .GXDLMSObject import GXDLMSObject
from ..enums import DataType, ObjectType
from .gxdlms_zig_bee_active_device import GXDLMSZigBeeActiveDevice
from ._cosem_support import _convert, _encode


class GXDLMSZigBeeNetworkControl(_CosemObject):
    """Implement ZigBeeNetworkControl attributes and protocol serialization.

    Fields use snake_case; camelCase properties delegate with a
    DeprecationWarning. See the migration guide for interface aliases.
    """

    _ATTRIBUTES = (
        ("enable_disable_joining", "EnableDisableJoining", DataType.BOOLEAN),
        ("join_timeout", "JoinTimeout", DataType.UINT16),
        ("active_devices", "ActiveDevices", ("array", GXDLMSZigBeeActiveDevice)),
    )
    """Attribute field names, XML tags and nested AXDR types."""
    _METHODS = (
        "Register Device",
        "Unregister Device",
        "Unregister All Devices",
        "Backup Pan",
        "Restore Pan",
        "Identify Device",
        "Remove Mirror",
        "Update Network Key",
        "Update Link Key",
        "Create Pan",
        "Remove Pan",
    )
    """Action labels in protocol index order."""
    _MAX_VERSION = 0
    """Highest supported interface version."""

    _XML_FIELDS = (
        ("EnableDisableJoining", "enable_disable_joining", "named", None),
        ("JoinTimeout", "join_timeout", "named", None),
        ("ActiveDevices", "active_devices", "typed", None),
    )
    """Reference XML tags, canonical field paths and serialization modes."""

    def __init__(self, ln: str = "0.0.30.3.0.255", sn: int = 0) -> None:
        """Initialize protocol defaults.

        Args:
            ln: Six-component OBIS logical name, or None for an unassigned name.
            sn: Base address for short-name referencing; zero for logical names.
        """
        GXDLMSObject.__init__(self, ObjectType.ZIG_BEE_NETWORK_CONTROL, ln, sn)
        self.version = 0
        self.enable_disable_joining = False
        self.join_timeout = 60
        self.active_devices = []

    enableDisableJoining = _alias("enable_disable_joining", "enableDisableJoining")
    joinTimeout = _alias("join_timeout", "joinTimeout")
    activeDevices = _alias("active_devices", "activeDevices")

    @_canonical_api("unregisterDevice", "unregister_device", "instance", {}, "method")
    def unregister_device(self, client, data):
        """Encode action 2 using client.method and return its request frames."""
        return client.method(self, 2, data, DataType.OCTET_STRING)

    unregisterDevice = _legacy("unregister_device")

    @_canonical_api(
        "unregisterAllDevices", "unregister_all_devices", "instance", {}, "method"
    )
    def unregister_all_devices(self, client):
        """Encode action 3 using client.method and return its request frames."""
        return client.method(self, 3, 0, DataType.INT8)

    unregisterAllDevices = _legacy("unregister_all_devices")

    @_canonical_api("backupPan", "backup_pan", "instance", {}, "method")
    def backup_pan(self, client):
        """Encode action 4 using client.method and return its request frames."""
        return client.method(self, 4, 0, DataType.INT8)

    backupPan = _legacy("backup_pan")

    @_canonical_api("identifyDevice", "identify_device", "instance", {}, "method")
    def identify_device(self, client, data):
        """Encode action 6 using client.method and return its request frames."""
        return client.method(self, 6, data, DataType.OCTET_STRING)

    identifyDevice = _legacy("identify_device")

    @_canonical_api("updateNetworkKey", "update_network_key", "instance", {}, "method")
    def update_network_key(self, client):
        """Encode action 8 using client.method and return its request frames."""
        return client.method(self, 8, 0, DataType.INT8)

    updateNetworkKey = _legacy("update_network_key")

    @_canonical_api("updateLinkKey", "update_link_key", "instance", {}, "method")
    def update_link_key(self, client, data):
        """Encode action 9 using client.method and return its request frames."""
        return client.method(self, 9, data, DataType.OCTET_STRING)

    updateLinkKey = _legacy("update_link_key")

    @_canonical_api("createPan", "create_pan", "instance", {}, "method")
    def create_pan(self, client):
        """Encode action 10 using client.method and return its request frames."""
        return client.method(self, 10, 0, DataType.INT8)

    createPan = _legacy("create_pan")

    @_canonical_api("removePan", "remove_pan", "instance", {}, "method")
    def remove_pan(self, client):
        """Encode action 11 using client.method and return its request frames."""
        return client.method(self, 11, 0, DataType.INT8)

    removePan = _legacy("remove_pan")

    @_canonical_api("registerDevice", "register_device", "instance", {}, "method")
    def register_device(
        self, client, ieee_address: bytes, key_type: int, key: bytes, device_type: int
    ):
        """Encode a device address, key CHOICE and device type for action one."""
        descriptor = (
            "structure",
            (
                DataType.OCTET_STRING,
                DataType.ENUM,
                DataType.OCTET_STRING,
                DataType.ENUM,
            ),
        )
        fields = _convert(descriptor, [ieee_address, key_type, key, device_type])
        return client.method(
            self, 1, _encode(None, descriptor, fields), DataType.STRUCTURE
        )

    @_canonical_api("restorePan", "restore_pan", "instance", {}, "method")
    def restore_pan(self, client, extended_pan_id: bytes, devices):
        """Encode a PAN identifier and iterable of backup device records for action five."""
        fields = []
        for device in devices:
            address = (
                device.mac_address
                if hasattr(device, "mac_address")
                else _api_value(device, "mac_address", "macAddress")
            )
            key = (
                device.hashed_trust_center_link_key
                if hasattr(device, "hashed_trust_center_link_key")
                else device.hashedTrustCenterLinkKey
            )
            fields.append([address, key])
        descriptor = (
            "structure",
            (
                DataType.OCTET_STRING,
                (
                    "array",
                    ("structure", (DataType.OCTET_STRING, DataType.OCTET_STRING)),
                ),
            ),
        )
        value = _convert(descriptor, [extended_pan_id, fields])
        return client.method(
            self, 5, _encode(None, descriptor, value), DataType.STRUCTURE
        )

    @_canonical_api("removeMirror", "remove_mirror", "instance", {}, "method")
    def remove_mirror(self, client, mac_address: bytes, mirror_control):
        """Encode the mirror address and exact control bit string for action seven."""
        descriptor = ("structure", (DataType.OCTET_STRING, DataType.BITSTRING))
        value = _convert(descriptor, [mac_address, mirror_control])
        return client.method(
            self, 7, _encode(None, descriptor, value), DataType.STRUCTURE
        )

    registerDevice = _legacy("register_device")
    restorePan = _legacy("restore_pan")
    removeMirror = _legacy("remove_mirror")
