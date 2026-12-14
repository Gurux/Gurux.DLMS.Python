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
"""Public protocol APIs for GXDLMSXmlSettings; obsolete spellings remain compatible."""

from ._api_migration import (
    _api_slot,
    _canonical_api,
    _deprecated_method,
    _keyword_aliases,
    _migrated_attribute,
)


from .enums.TranslatorOutputType import TranslatorOutputType
from .enums.InterfaceType import InterfaceType
from .GXCiphering import GXCiphering
from .enums.AssociationResult import AssociationResult
from .enums.SourceDiagnostic import SourceDiagnostic
from .GXByteBuffer import GXByteBuffer
from .GXDLMSSettings import GXDLMSSettings


# pylint:disable=bad-option-value,old-style-class
class GXDLMSXmlSettings:
    #
    # Constructor.
    #
    # pylint: disable=too-many-instance-attributes
    #
    """Protocol state and operations for GXDLMSXmlSettings."""

    @_keyword_aliases({"numericsAsHex": "numerics_as_hex", "isHex": "is_hex"})
    def __init__(self, type_, numerics_as_hex, is_hex, list_):
        """Initialize GXDLMSXmlSettings with the supplied configuration."""
        self.settings = GXDLMSSettings(True, None)
        self.output_type = type_
        # Are numeric values shows as hex.
        self.show_numerics_as_hex = (
            self.output_type != TranslatorOutputType.STANDARD_XML and numerics_as_hex
        )
        self.show_string_as_hex = is_hex
        _api_slot(self.settings, "interface_type", "interfaceType").value = (
            InterfaceType.PDU
        )
        self.settings.register_cipher(GXCiphering("ABCDEFGH".encode()))
        self.tags = list_
        self.result = AssociationResult.ACCEPTED
        self.diagnostic = SourceDiagnostic.NONE
        self.reason = 0
        self.command = 0
        self.gw_command = 0
        #  GW newtork ID.
        self.network_id = 0
        self.physical_device_address = []
        self.count = 0
        self.request_type = 0xFF
        self.attribute_descriptor = GXByteBuffer()
        self.data = GXByteBuffer()
        self.time = None
        # Is xml used as a reply template.
        self.template = False

    @_canonical_api("parseInt", "parse_int", "instance", {}, "method")
    def parse_int(self, value):
        """Execute the parse int operation using the supplied protocol state."""
        if not value:
            return 0
        if self.show_numerics_as_hex:
            return int(value, 16)
        return int(value)

    parseInt = _deprecated_method(parse_int, "parseInt", "parse_int")

    @_canonical_api("parseShort", "parse_short", "instance", {}, "method")
    def parse_short(self, value):
        """Execute the parse short operation using the supplied protocol state."""
        if not value:
            return 0
        if self.show_numerics_as_hex:
            return int(value, 16)
        return int(value)

    parseShort = _deprecated_method(parse_short, "parseShort", "parse_short")

    @_canonical_api("parseLong", "parse_long", "instance", {}, "method")
    def parse_long(self, value):
        """Execute the parse long operation using the supplied protocol state."""
        if not value:
            return 0
        if self.show_numerics_as_hex:
            return int(value, 16)
        return int(value)

    parseLong = _deprecated_method(parse_long, "parseLong", "parse_long")

    #
    # the outputType
    #
    @_canonical_api("getOutputType", "get_output_type", "instance", {}, "method")
    def get_output_type(self):
        """Return the current output type value."""
        return self.output_type

    getOutputType = _deprecated_method(
        get_output_type, "getOutputType", "get_output_type"
    )

    @_canonical_api("getNetworkId", "get_network_id", "instance", {}, "method")
    def get_network_id(self):
        """Return the current network id value."""
        return self.network_id

    getNetworkId = _deprecated_method(get_network_id, "getNetworkId", "get_network_id")

    @_canonical_api("setNetworkId", "set_network_id", "instance", {}, "method")
    def set_network_id(self, value):
        """Update the configured network id value."""
        self.network_id = value

    setNetworkId = _deprecated_method(set_network_id, "setNetworkId", "set_network_id")

    @_canonical_api(
        "getPhysicalDeviceAddress",
        "get_physical_device_address",
        "instance",
        {},
        "method",
    )
    def get_physical_device_address(self):
        """Return the current physical device address value."""
        return self.physical_device_address

    getPhysicalDeviceAddress = _deprecated_method(
        get_physical_device_address,
        "getPhysicalDeviceAddress",
        "get_physical_device_address",
    )

    @_canonical_api(
        "setPhysicalDeviceAddress",
        "set_physical_device_address",
        "instance",
        {},
        "method",
    )
    def set_physical_device_address(self, value):
        """Update the configured physical device address value."""
        self.physical_device_address = value

    setPhysicalDeviceAddress = _deprecated_method(
        set_physical_device_address,
        "setPhysicalDeviceAddress",
        "set_physical_device_address",
    )

    attribute_descriptor, attributeDescriptor = _migrated_attribute(
        "attributeDescriptor", "attribute_descriptor"
    )
    gw_command, gwCommand = _migrated_attribute("gwCommand", "gw_command")
    network_id, networkId = _migrated_attribute("networkId", "network_id")
    output_type, outputType = _migrated_attribute("outputType", "output_type")
    physical_device_address, physicalDeviceAddress = _migrated_attribute(
        "physicalDeviceAddress", "physical_device_address"
    )
    request_type, requestType = _migrated_attribute("requestType", "request_type")
    show_numerics_as_hex, showNumericsAsHex = _migrated_attribute(
        "showNumericsAsHex", "show_numerics_as_hex"
    )
    show_string_as_hex, showStringAsHex = _migrated_attribute(
        "showStringAsHex", "show_string_as_hex"
    )
