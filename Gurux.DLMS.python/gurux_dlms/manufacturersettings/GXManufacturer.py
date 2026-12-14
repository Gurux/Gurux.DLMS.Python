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
"""Public protocol APIs for GXManufacturer; obsolete spellings remain compatible."""

from .._api_migration import (
    _api_value,
    _canonical_api,
    _deprecated_method,
    _migrated_attribute,
)

from .InactivityMode import InactivityMode
from .StartProtocolType import StartProtocolType
from .GXObisCodeCollection import GXObisCodeCollection


#
class GXManufacturer:
    # pylint: disable=too-many-instance-attributes
    """Protocol state and operations for GXManufacturer."""

    def __init__(self):
        """
        Constructor.
        """
        self.inactivity_mode = InactivityMode.KEEPALIVE
        self.use_iec47 = False
        self.force_inactivity = False
        self.use_logical_name_referencing = False
        self.identification = None
        self.obis_codes = GXObisCodeCollection()
        self.name = None
        self.settings = []
        self.server_settings = []
        self.keep_alive_interval = 40000
        self.start_protocol = StartProtocolType.IEC
        self.web_address = None
        self.info = None

    @_canonical_api("getServer", "get_server", "instance", {}, "method")
    def get_server(self, address):
        """Return the current server value."""
        for it in self.server_settings:
            if _api_value(it, "hdlc_address", "HDLCAddress") == address:
                return it
        return None

    getServer = _deprecated_method(get_server, "getServer", "get_server")

    #
    # Get authentication settings.
    #
    # @param authentication
    #            Authentication type.
    # Authentication settings.
    #
    @_canonical_api("getAuthentication", "get_authentication", "instance", {}, "method")
    def get_authentication(self, authentication):
        """Get authentication settings. Authentication type. Authentication settings."""
        for it in self.settings:
            if it.type_ == authentication:
                return it
        return None

    getAuthentication = _deprecated_method(
        get_authentication, "getAuthentication", "get_authentication"
    )

    force_inactivity, forceInactivity = _migrated_attribute(
        "forceInactivity", "force_inactivity"
    )
    inactivity_mode, inactivityMode = _migrated_attribute(
        "inactivityMode", "inactivity_mode"
    )
    keep_alive_interval, keepAliveInterval = _migrated_attribute(
        "keepAliveInterval", "keep_alive_interval"
    )
    obis_codes, obisCodes = _migrated_attribute("obisCodes", "obis_codes")
    server_settings, serverSettings = _migrated_attribute(
        "serverSettings", "server_settings"
    )
    start_protocol, startProtocol = _migrated_attribute(
        "startProtocol", "start_protocol"
    )
    use_iec47, useIEC47 = _migrated_attribute("useIEC47", "use_iec47")
    use_logical_name_referencing, useLogicalNameReferencing = _migrated_attribute(
        "useLogicalNameReferencing", "use_logical_name_referencing"
    )
    web_address, webAddress = _migrated_attribute("webAddress", "web_address")
