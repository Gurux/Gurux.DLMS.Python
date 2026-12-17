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
"""Public protocol APIs for GXDLMSClient; obsolete spellings remain compatible."""

from __future__ import print_function

from ._api_migration import (
    _api_slot,
    _api_value,
    _canonical_api,
    _deprecated_method,
    _deprecated_property,
    _keyword_aliases,
    _migrated_attribute,
)


from .GXDLMSSettings import GXDLMSSettings
from .enums import (
    Authentication,
    InterfaceType,
    SourceDiagnostic,
    DataType,
    Conformance,
)
from .ConnectionState import ConnectionState
from .GXByteBuffer import GXByteBuffer
from .GXHdlcSettings import GXHdlcSettings
from .enums import Command, ObjectType
from .GXDLMS import GXDLMS
from ._GXAPDU import _GXAPDU
from ._HDLCInfo import _HDLCInfo
from .GXDLMSLNParameters import GXDLMSLNParameters
from .ActionRequestType import ActionRequestType
from .internal._GXCommon import _GXCommon
from .GetCommandType import GetCommandType
from .objects import GXDLMSObject, GXDLMSObjectCollection, GXDLMSData
from .internal._GXDataInfo import _GXDataInfo
from .ValueEventArgs import ValueEventArgs
from .GXDateTime import GXDateTime
from .SetRequestType import SetRequestType
from .GXDLMSSNParameters import GXDLMSSNParameters
from .VariableAccessSpecification import VariableAccessSpecification
from .GXSecure import GXSecure
from .GXDLMSConverter import GXDLMSConverter
from .GXDLMSLNCommandHandler import GXDLMSLNCommandHandler
from .GXDLMSSNCommandHandler import GXDLMSSNCommandHandler
from .enums.AccessServiceCommandType import AccessServiceCommandType
from .enums.ErrorCode import ErrorCode
from .GXDLMSTranslatorStructure import GXDLMSTranslatorStructure
from .enums.RequestTypes import RequestTypes
from .SerialnumberCounter import SerialNumberCounter
from ._GXObjectFactory import _GXObjectFactory
from .enums.AccessMode import AccessMode
from .enums.MethodAccessMode import MethodAccessMode
from .enums.AccessMode3 import AccessMode3
from .enums.MethodAccessMode3 import MethodAccessMode3
from .internal._GXLocalizer import _GXLocalizer
from .ecdsa.GXEcdsa import GXEcdsa


# pylint:disable=bad-option-value,too-many-instance-attributes,too-many-arguments,too-many-public-methods,useless-object-inheritance
class GXDLMSClient(object):
    """
    GXDLMS implements methods to communicate with DLMS/COSEM metering devices.
    """

    #
    # Constructor.
    #
    # useLogicalNameReferencing: Is Logical Name referencing used.
    # clientAddress: Server address.
    # serverAddress: Client address.
    # forAuthentication: Authentication type.
    # password: Password if authentication is used.
    # interfaceType: Interface type.
    @_keyword_aliases(
        {
            "useLogicalNameReferencing": "use_logical_name_referencing",
            "clientAddress": "client_address",
            "serverAddress": "server_address",
            "forAuthentication": "for_authentication",
            "interfaceType": "interface_type",
        }
    )
    def __init__(
        self,
        use_logical_name_referencing=True,
        client_address=16,
        server_address=1,
        for_authentication=Authentication.NONE,
        password=None,
        interface_type=InterfaceType.HDLC,
    ):
        # DLMS settings.
        """Initialize GXDLMSClient with the supplied configuration."""
        self.settings = GXDLMSSettings(False, self)
        self.manufacturer_id = None
        _api_value(
            self.settings,
            "set_use_logical_name_referencing",
            "setUseLogicalNameReferencing",
        )(use_logical_name_referencing)
        self.client_address = client_address
        self.server_address = server_address
        self.authentication = for_authentication
        if not password:
            self.password = None
        elif isinstance(password, str):
            self.password = _GXCommon.get_bytes(password)
        elif isinstance(password, (bytes, bytearray)):
            self.password = password
        self.interface_type = interface_type
        self.translator = None
        self.throw_exceptions = True
        self.obis_codes = None
        # Is authentication required.
        self.is_authentication_required = False
        # Auto increase Invoke ID.
        self.auto_increase_invoke_id = False
        # If protected release is used release is including a ciphered xDLMS
        # Initiate request.
        self.use_protected_release = False

        # Initialize challenge that is restored after the connection is closed.
        self.initialize_challenge = None
        # Initialize PDU size that is restored after the connection is closed.
        self.initialize_pdu_size = 0
        # Initialize Max HDLC transmission size that is restored after the connection is closed.
        self.initialize_max_info_tx = 0
        # Initialize Max HDLC receive size that is restored after the connection is closed.
        self.initialize_max_info_rx = 0
        # Initialize max HDLC window size in transmission that is restored after the connection is closed.
        self.initialize_window_size_tx = 0
        # Initialize max HDLC window size in receive that is restored after the connection is closed.
        self.initialize_window_size_rx = 0

    @_canonical_api("getObjects", "get_objects", "instance", {}, "method")
    def get_objects(self):
        """Return the current objects value."""
        return self.settings.objects

    getObjects = _deprecated_method(get_objects, "getObjects", "get_objects")

    objects = property(get_objects)

    #
    # Set starting packet index.  Default is One based, but some meters
    #      use Zero
    # based value.  Usually this is not used.
    #
    # value
    # Zero based starting index.
    #
    @_canonical_api(
        "setStartingPacketIndex", "set_starting_packet_index", "instance", {}, "method"
    )
    def set_starting_packet_index(self, value):
        """Set starting packet index.  Default is One based, but some meters use Zero based value.  Usually this is not used. value Zero based starting index."""
        _api_value(
            self.settings, "set_starting_packet_index", "setStartingPacketIndex"
        )(value)

    setStartingPacketIndex = _deprecated_method(
        set_starting_packet_index, "setStartingPacketIndex", "set_starting_packet_index"
    )

    @_canonical_api("getUserId", "get_user_id", "instance", {}, "method")
    def get_user_id(self):
        """Return the current user id value."""
        return _api_value(self.settings, "user_id", "userId")

    getUserId = _deprecated_method(get_user_id, "getUserId", "get_user_id")

    @_canonical_api("setUserId", "set_user_id", "instance", {}, "method")
    def set_user_id(self, value):
        """Update the configured user id value."""
        if value < -1 or value > 255:
            raise ValueError("Invalid user Id.")
        _api_slot(self.settings, "user_id", "userId").value = value

    setUserId = _deprecated_method(set_user_id, "setUserId", "set_user_id")

    #
    # User id is the identifier of the user.  This value is used if user
    # list on Association LN is used.
    user_id = property(get_user_id, set_user_id)

    userId = _deprecated_property(user_id, "userId", "user_id")

    @_canonical_api("getClientAddress", "get_client_address", "instance", {}, "method")
    def get_client_address(self):
        """Return the current client address value."""
        return _api_value(self.settings, "client_address", "clientAddress")

    getClientAddress = _deprecated_method(
        get_client_address, "getClientAddress", "get_client_address"
    )

    @_canonical_api("setClientAddress", "set_client_address", "instance", {}, "method")
    def set_client_address(self, value):
        """Update the configured client address value."""
        _api_slot(self.settings, "client_address", "clientAddress").value = value

    setClientAddress = _deprecated_method(
        set_client_address, "setClientAddress", "set_client_address"
    )

    #
    # Client address.
    #
    client_address = property(get_client_address, set_client_address)

    clientAddress = _deprecated_property(
        client_address, "clientAddress", "client_address"
    )

    def __getServerAddress(self):
        # pylint: disable=unused-private-member
        """Return the protocol representation of server address."""
        return _api_value(self.settings, "server_address", "serverAddress")

    def __setServerAddress(self, value):
        # pylint: disable=unused-private-member
        _api_slot(self.settings, "server_address", "serverAddress").value = value

    #
    # Server Address.
    #
    server_address = property(__getServerAddress, __setServerAddress)

    serverAddress = _deprecated_property(
        server_address, "serverAddress", "server_address"
    )

    @property
    @_canonical_api("compressionOptions", "compression_options", "instance", {}, "fget")
    def compression_options(self):
        """Gets the compression options used for data transmission."""
        return _api_value(self.settings, "compression_options", "compressionOptions")

    @compression_options.setter
    @_canonical_api("compressionOptions", "compression_options", "instance", {}, "fset")
    def compression_options(self, value):
        if value is None:
            raise ValueError("Compression options are required.")
        _api_slot(self.settings, "compression_options", "compressionOptions").value = (
            value
        )

    compressionOptions = _deprecated_property(
        compression_options, "compressionOptions", "compression_options"
    )

    @_canonical_api(
        "getServerAddressSize", "get_server_address_size", "instance", {}, "method"
    )
    def get_server_address_size(self):
        """Return the current server address size value."""
        return _api_value(self.settings, "server_address_size", "serverAddressSize")

    getServerAddressSize = _deprecated_method(
        get_server_address_size, "getServerAddressSize", "get_server_address_size"
    )

    @_canonical_api(
        "setServerAddressSize", "set_server_address_size", "instance", {}, "method"
    )
    def set_server_address_size(self, value):
        """Update the configured server address size value."""
        _api_slot(self.settings, "server_address_size", "serverAddressSize").value = (
            value
        )

    setServerAddressSize = _deprecated_method(
        set_server_address_size, "setServerAddressSize", "set_server_address_size"
    )

    #
    # Server address size in bytes.  If it is Zero it is counted
    # automatically.
    #
    server_address_size = property(get_server_address_size, set_server_address_size)

    serverAddressSize = _deprecated_property(
        server_address_size, "serverAddressSize", "server_address_size"
    )

    @_canonical_api(
        "getSourceSystemTitle", "get_source_system_title", "instance", {}, "method"
    )
    def get_source_system_title(self):
        """Return the current source system title value."""
        return _api_value(self.settings, "source_system_title", "sourceSystemTitle")

    getSourceSystemTitle = _deprecated_method(
        get_source_system_title, "getSourceSystemTitle", "get_source_system_title"
    )

    #
    # Source system title.
    # Meter returns system title when ciphered connection is made or GMAC
    # authentication is used.
    #
    source_system_title = property(get_source_system_title)

    sourceSystemTitle = _deprecated_property(
        source_system_title, "sourceSystemTitle", "source_system_title"
    )

    @_canonical_api("getGbtWindowSize", "get_gbt_window_size", "instance", {}, "method")
    def get_gbt_window_size(self):
        """Return the current gbt window size value."""
        return _api_value(self.settings, "gbt_window_size", "gbtWindowSize")

    getGbtWindowSize = _deprecated_method(
        get_gbt_window_size, "getGbtWindowSize", "get_gbt_window_size"
    )

    @_canonical_api("setGbtWindowSize", "set_gbt_window_size", "instance", {}, "method")
    def set_gbt_window_size(self, value):
        """Update the configured gbt window size value."""
        _api_slot(self.settings, "gbt_window_size", "gbtWindowSize").value = value

    setGbtWindowSize = _deprecated_method(
        set_gbt_window_size, "setGbtWindowSize", "set_gbt_window_size"
    )

    #
    # GBT window size.
    #
    gbt_wndow_size = property(get_gbt_window_size, set_gbt_window_size)

    gbtWndowSize = _deprecated_property(
        gbt_wndow_size, "gbtWndowSize", "gbt_wndow_size"
    )

    @_canonical_api(
        "getMaxReceivePDUSize", "get_max_receive_pdu_size", "instance", {}, "method"
    )
    def get_max_receive_pdu_size(self):
        """Return the current max receive pdusize value."""
        return _api_value(self.settings, "max_pdu_size", "maxPduSize")

    getMaxReceivePDUSize = _deprecated_method(
        get_max_receive_pdu_size, "getMaxReceivePDUSize", "get_max_receive_pdu_size"
    )

    @_canonical_api(
        "setMaxReceivePDUSize", "set_max_receive_pdu_size", "instance", {}, "method"
    )
    def set_max_receive_pdu_size(self, value):
        """Update the configured max receive pdusize value."""
        _api_slot(self.settings, "max_pdu_size", "maxPduSize").value = value

    setMaxReceivePDUSize = _deprecated_method(
        set_max_receive_pdu_size, "setMaxReceivePDUSize", "set_max_receive_pdu_size"
    )

    #
    # Retrieves the maximum size of received PDU.  PDU size tells
    #      maximum size
    # of PDU packet.  Value can be from 0 to 0xFFFF.  By default the
    #      value is
    # 0xFFFF.
    #
    # @see GXDLMSClient.clientAddress
    # @see GXDLMSClient.serverAddress
    # @see GXDLMSClient.useLogicalNameReferencing
    # Maximum size of received PDU.
    #
    max_receive_pdu_size = property(get_max_receive_pdu_size, set_max_receive_pdu_size)

    maxReceivePDUSize = _deprecated_property(
        max_receive_pdu_size, "maxReceivePDUSize", "max_receive_pdu_size"
    )

    @_canonical_api(
        "getUseLogicalNameReferencing",
        "get_use_logical_name_referencing",
        "instance",
        {},
        "method",
    )
    def get_use_logical_name_referencing(self):
        """Return the current use logical name referencing value."""
        return _api_value(
            self.settings,
            "get_use_logical_name_referencing",
            "getUseLogicalNameReferencing",
        )()

    getUseLogicalNameReferencing = _deprecated_method(
        get_use_logical_name_referencing,
        "getUseLogicalNameReferencing",
        "get_use_logical_name_referencing",
    )

    @_canonical_api(
        "setUseLogicalNameReferencing",
        "set_use_logical_name_referencing",
        "instance",
        {},
        "method",
    )
    def set_use_logical_name_referencing(self, value):
        """Update the configured use logical name referencing value."""
        _api_value(
            self.settings,
            "set_use_logical_name_referencing",
            "setUseLogicalNameReferencing",
        )(value)

    setUseLogicalNameReferencing = _deprecated_method(
        set_use_logical_name_referencing,
        "setUseLogicalNameReferencing",
        "set_use_logical_name_referencing",
    )

    #
    # Determines, whether Logical, or Short name, referencing is used.
    # Referencing depends on the device to communicate with.  Normally,
    #      a device
    # supports only either Logical or Short name referencing.  The
    #      referencing
    # is defined by the device manufacturer.  If the referencing is
    #      wrong, the
    # SNMR message will fail.
    #
    # Is Logical Name referencing used.
    #
    use_logical_name_referencing = property(
        get_use_logical_name_referencing, set_use_logical_name_referencing
    )

    useLogicalNameReferencing = _deprecated_property(
        use_logical_name_referencing,
        "useLogicalNameReferencing",
        "use_logical_name_referencing",
    )

    @_canonical_api("getCtoSChallenge", "get_client_to_server_challenge", "instance", {}, "method")
    def get_client_to_server_challenge(self):
        """Return the current client-to-server challenge value."""
        return _api_value(self.settings, "client_to_server_challenge", "ctoSChallenge")

    getCtoSChallenge = _deprecated_method(
        get_client_to_server_challenge, "getCtoSChallenge", "get_client_to_server_challenge"
    )
    get_cto_s_challenge = _deprecated_method(
        get_client_to_server_challenge, "get_cto_s_challenge", "get_client_to_server_challenge"
    )

    @_canonical_api("setCtoSChallenge", "set_client_to_server_challenge", "instance", {}, "method")
    def set_client_to_server_challenge(self, value):
        """Update the configured client-to-server challenge value."""
        _api_slot(self.settings, "use_custom_challenge", "useCustomChallenge").value = (
            value is not None
        )
        _api_slot(self.settings, "client_to_server_challenge", "ctoSChallenge").value = value

    setCtoSChallenge = _deprecated_method(
        set_client_to_server_challenge, "setCtoSChallenge", "set_client_to_server_challenge"
    )
    set_cto_s_challenge = _deprecated_method(
        set_client_to_server_challenge, "set_cto_s_challenge", "set_client_to_server_challenge"
    )

    #
    # Client to Server custom challenge.
    # This is for debugging purposes.  Reset custom challenge settings
    # CtoSChallenge to null.
    #
    # Client to Server custom challenge.
    #
    # Client to Server custom challenge.
    #
    client_to_server_challenge = property(get_client_to_server_challenge, set_client_to_server_challenge)

    ctoSChallenge = _deprecated_property(
        client_to_server_challenge, "ctoSChallenge", "client_to_server_challenge"
    )
    cto_s_challenge = _deprecated_property(
        client_to_server_challenge, "cto_s_challenge", "client_to_server_challenge"
    )

    @_canonical_api(
        "getUseUtc2NormalTime", "get_use_utc2_normal_time", "instance", {}, "method"
    )
    def get_use_utc2_normal_time(self):
        """Return the current use utc2 normal time value."""
        return _api_value(self.settings, "use_utc2_normal_time", "useUtc2NormalTime")

    getUseUtc2NormalTime = _deprecated_method(
        get_use_utc2_normal_time, "getUseUtc2NormalTime", "get_use_utc2_normal_time"
    )

    @_canonical_api(
        "setUseUtc2NormalTime", "set_use_utc2_normal_time", "instance", {}, "method"
    )
    def set_use_utc2_normal_time(self, value):
        """Update the configured use utc2 normal time value."""
        _api_slot(self.settings, "use_utc2_normal_time", "useUtc2NormalTime").value = (
            value
        )

    setUseUtc2NormalTime = _deprecated_method(
        set_use_utc2_normal_time, "setUseUtc2NormalTime", "set_use_utc2_normal_time"
    )

    #
    # Standard says that Time zone is from normal time to UTC in minutes.
    # If meter is configured to use UTC time (UTC to normal time) set this to
    # true.
    #
    # True, if UTC time is used.
    #
    use_utc2_normal_time = property(get_use_utc2_normal_time, set_use_utc2_normal_time)

    useUtc2NormalTime = _deprecated_property(
        use_utc2_normal_time, "useUtc2NormalTime", "use_utc2_normal_time"
    )

    @_canonical_api(
        "getIncreaseInvocationCounterForGMacAuthentication",
        "get_increase_invocation_counter_for_g_mac_authentication",
        "instance",
        {},
        "method",
    )
    def get_increase_invocation_counter_for_g_mac_authentication(self):
        """Return the current increase invocation counter for gmac authentication value."""
        return _api_value(
            self.settings,
            "increase_invocation_counter_for_g_mac_authentication",
            "increaseInvocationCounterForGMacAuthentication",
        )

    getIncreaseInvocationCounterForGMacAuthentication = _deprecated_method(
        get_increase_invocation_counter_for_g_mac_authentication,
        "getIncreaseInvocationCounterForGMacAuthentication",
        "get_increase_invocation_counter_for_g_mac_authentication",
    )

    @_canonical_api(
        "setIncreaseInvocationCounterForGMacAuthentication",
        "set_increase_invocation_counter_for_g_mac_authentication",
        "instance",
        {},
        "method",
    )
    def set_increase_invocation_counter_for_g_mac_authentication(self, value):
        """Update the configured increase invocation counter for gmac authentication value."""
        _api_slot(
            self.settings,
            "increase_invocation_counter_for_g_mac_authentication",
            "increaseInvocationCounterForGMacAuthentication",
        ).value = value

    setIncreaseInvocationCounterForGMacAuthentication = _deprecated_method(
        set_increase_invocation_counter_for_g_mac_authentication,
        "setIncreaseInvocationCounterForGMacAuthentication",
        "set_increase_invocation_counter_for_g_mac_authentication",
    )

    increase_invocation_counter_for_g_mac_authentication = property(
        get_increase_invocation_counter_for_g_mac_authentication,
        set_increase_invocation_counter_for_g_mac_authentication,
    )

    increaseInvocationCounterForGMacAuthentication = _deprecated_property(
        increase_invocation_counter_for_g_mac_authentication,
        "increaseInvocationCounterForGMacAuthentication",
        "increase_invocation_counter_for_g_mac_authentication",
    )
    """Some meters expect that Invocation Counter is increased for GMAC Authentication when connection is established."""

    @_canonical_api("getDateTimeSkips", "get_date_time_skips", "instance", {}, "method")
    def get_date_time_skips(self):
        """Return the current date time skips value."""
        return _api_value(self.settings, "date_time_skips", "dateTimeSkips")

    getDateTimeSkips = _deprecated_method(
        get_date_time_skips, "getDateTimeSkips", "get_date_time_skips"
    )

    @_canonical_api("setDateTimeSkips", "set_date_time_skips", "instance", {}, "method")
    def set_date_time_skips(self, value):
        """Update the configured date time skips value."""
        _api_slot(self.settings, "date_time_skips", "dateTimeSkips").value = value

    setDateTimeSkips = _deprecated_method(
        set_date_time_skips, "setDateTimeSkips", "set_date_time_skips"
    )

    date_time_skips = property(get_date_time_skips, set_date_time_skips)

    dateTimeSkips = _deprecated_property(
        date_time_skips, "dateTimeSkips", "date_time_skips"
    )
    """Skipped date time fields. This value can be used if meter can't handle deviation or status."""

    @_canonical_api("getStandard", "get_standard", "instance", {}, "method")
    def get_standard(self):
        """Return the current standard value."""
        return self.settings.standard

    getStandard = _deprecated_method(get_standard, "getStandard", "get_standard")

    @_canonical_api("setStandard", "set_standard", "instance", {}, "method")
    def set_standard(self, value):
        """Update the configured standard value."""
        self.settings.standard = value

    setStandard = _deprecated_method(set_standard, "setStandard", "set_standard")

    #
    # Used standard.
    #
    standard = property(get_standard, set_standard)

    @_canonical_api("getPassword", "get_password", "instance", {}, "method")
    def get_password(self):
        """Return the current password value."""
        return self.settings.password

    getPassword = _deprecated_method(get_password, "getPassword", "get_password")

    @_canonical_api("setPassword", "set_password", "instance", {}, "method")
    def set_password(self, value):
        """Update the configured password value."""
        self.settings.password = value

    setPassword = _deprecated_method(set_password, "setPassword", "set_password")

    #
    # Retrieves the password that is used in communication.  If
    #      authentication
    # is set to none, password is not used.
    #
    # @see GXDLMSClient#getAuthentication
    # Used password.
    #
    password = property(get_password, set_password)

    @_canonical_api(
        "getNegotiatedConformance",
        "get_negotiated_conformance",
        "instance",
        {},
        "method",
    )
    def get_negotiated_conformance(self):
        """Return the current negotiated conformance value."""
        return _api_value(
            self.settings, "negotiated_conformance", "negotiatedConformance"
        )

    getNegotiatedConformance = _deprecated_method(
        get_negotiated_conformance,
        "getNegotiatedConformance",
        "get_negotiated_conformance",
    )

    @_canonical_api(
        "setNegotiatedConformance",
        "set_negotiated_conformance",
        "instance",
        {},
        "method",
    )
    def set_negotiated_conformance(self, value):
        """Update the configured negotiated conformance value."""
        _api_slot(
            self.settings, "negotiated_conformance", "negotiatedConformance"
        ).value = value

    setNegotiatedConformance = _deprecated_method(
        set_negotiated_conformance,
        "setNegotiatedConformance",
        "set_negotiated_conformance",
    )

    #
    # Functionality what server offers.
    #
    negotiated_conformance = property(
        get_negotiated_conformance, set_negotiated_conformance
    )

    negotiatedConformance = _deprecated_property(
        negotiated_conformance, "negotiatedConformance", "negotiated_conformance"
    )

    @_canonical_api(
        "getProposedConformance", "get_proposed_conformance", "instance", {}, "method"
    )
    def get_proposed_conformance(self):
        """Return the current proposed conformance value."""
        return _api_value(self.settings, "proposed_conformance", "proposedConformance")

    getProposedConformance = _deprecated_method(
        get_proposed_conformance, "getProposedConformance", "get_proposed_conformance"
    )

    @_canonical_api(
        "setProposedConformance", "set_proposed_conformance", "instance", {}, "method"
    )
    def set_proposed_conformance(self, value):
        """Update the configured proposed conformance value."""
        _api_slot(
            self.settings, "proposed_conformance", "proposedConformance"
        ).value = value

    setProposedConformance = _deprecated_method(
        set_proposed_conformance, "setProposedConformance", "set_proposed_conformance"
    )

    #
    # When connection is made client tells what kind of services
    # it want's to use.
    #
    proposed_conformance = property(get_proposed_conformance, set_proposed_conformance)

    proposedConformance = _deprecated_property(
        proposed_conformance, "proposedConformance", "proposed_conformance"
    )

    @_canonical_api("getAuthentication", "get_authentication", "instance", {}, "method")
    def get_authentication(self):
        """Return the current authentication value."""
        return self.settings.authentication

    getAuthentication = _deprecated_method(
        get_authentication, "getAuthentication", "get_authentication"
    )

    @_canonical_api("setAuthentication", "set_authentication", "instance", {}, "method")
    def set_authentication(self, value):
        """Update the configured authentication value."""
        self.settings.authentication = value

    setAuthentication = _deprecated_method(
        set_authentication, "setAuthentication", "set_authentication"
    )

    #
    # Retrieves the authentication used in communicating with the
    #      device.  By
    # default authentication is not used.  If authentication is used,
    #      set the
    # password with the Password property.
    #
    # @see GXDLMSClient#getPassword
    # @see GXDLMSClient#getClientAddress
    # Used authentication.
    #
    authentication = property(get_authentication, set_authentication)

    @_canonical_api("getPriority", "get_priority", "instance", {}, "method")
    def get_priority(self):
        """Return the current priority value."""
        return self.settings.priority

    getPriority = _deprecated_method(get_priority, "getPriority", "get_priority")

    @_canonical_api("setPriority", "set_priority", "instance", {}, "method")
    def set_priority(self, value):
        """Update the configured priority value."""
        self.settings.priority = value

    setPriority = _deprecated_method(set_priority, "setPriority", "set_priority")

    #
    # Used Priority.
    #
    priority = property(get_priority, set_priority)

    @_canonical_api("getServiceClass", "get_service_class", "instance", {}, "method")
    def get_service_class(self):
        """Return the current service class value."""
        return _api_value(self.settings, "service_class", "serviceClass")

    getServiceClass = _deprecated_method(
        get_service_class, "getServiceClass", "get_service_class"
    )

    @_canonical_api("setServiceClass", "set_service_class", "instance", {}, "method")
    def set_service_class(self, value):
        """Update the configured service class value."""
        _api_slot(self.settings, "service_class", "serviceClass").value = value

    setServiceClass = _deprecated_method(
        set_service_class, "setServiceClass", "set_service_class"
    )

    #
    # Used service class.
    #
    service_class = property(get_service_class, set_service_class)

    serviceClass = _deprecated_property(service_class, "serviceClass", "service_class")

    @_canonical_api("getInvokeID", "get_invoke_id", "instance", {}, "method")
    def get_invoke_id(self):
        """Return the current invoke id value."""
        return _api_value(self.settings, "invoke_id", "invokeId")

    getInvokeID = _deprecated_method(get_invoke_id, "getInvokeID", "get_invoke_id")

    @_canonical_api("setInvokeID", "set_invoke_id", "instance", {}, "method")
    def set_invoke_id(self, value):
        """Update the configured invoke id value."""
        _api_slot(self.settings, "invoke_id", "invokeID").value = value

    setInvokeID = _deprecated_method(set_invoke_id, "setInvokeID", "set_invoke_id")

    #
    # Invoke ID.
    #
    invoke_id = property(get_invoke_id, set_invoke_id)

    invokeID = _deprecated_property(invoke_id, "invokeID", "invoke_id")

    @_canonical_api("getInterfaceType", "get_interface_type", "instance", {}, "method")
    def get_interface_type(self):
        """Return the current interface type value."""
        return _api_value(self.settings, "interface_type", "interfaceType")

    getInterfaceType = _deprecated_method(
        get_interface_type, "getInterfaceType", "get_interface_type"
    )

    @_canonical_api("setInterfaceType", "set_interface_type", "instance", {}, "method")
    def set_interface_type(self, value):
        """Update the configured interface type value."""
        _api_slot(self.settings, "interface_type", "interfaceType").value = value

    setInterfaceType = _deprecated_method(
        set_interface_type, "setInterfaceType", "set_interface_type"
    )

    #
    # Interface type.
    #
    interface_type = property(get_interface_type, set_interface_type)

    interfaceType = _deprecated_property(
        interface_type, "interfaceType", "interface_type"
    )
    """Interface type."""

    #
    # Information from the connection size that server can
    #      handle.
    #
    @property
    def limits(self):
        """Obsolete. Use hdlcSettings instead."""
        return self.settings.hdlc

    #
    # HDLC framing settings.
    #
    @property
    @_canonical_api("hdlcSettings", "hdlc_settings", "instance", {}, "fget")
    def hdlc_settings(self):
        """HDLC framing settings."""
        return self.settings.hdlc

    hdlcSettings = _deprecated_property(hdlc_settings, "hdlcSettings", "hdlc_settings")

    @_canonical_api("getGateway", "get_gateway", "instance", {}, "method")
    def get_gateway(self):
        """Return the current gateway value."""
        return self.settings.gateway

    getGateway = _deprecated_method(get_gateway, "getGateway", "get_gateway")

    @_canonical_api("setGateway", "set_gateway", "instance", {}, "method")
    def set_gateway(self, value):
        """Update the configured gateway value."""
        self.settings.gateway = value

    setGateway = _deprecated_method(set_gateway, "setGateway", "set_gateway")

    #
    # Gateway settings.
    #
    gateway = property(get_gateway, set_gateway)

    @_canonical_api(
        "getProtocolVersion", "get_protocol_version", "instance", {}, "method"
    )
    def get_protocol_version(self):
        """Return the current protocol version value."""
        return _api_value(self.settings, "protocol_version", "protocolVersion")

    getProtocolVersion = _deprecated_method(
        get_protocol_version, "getProtocolVersion", "get_protocol_version"
    )

    @_canonical_api(
        "setProtocolVersion", "set_protocol_version", "instance", {}, "method"
    )
    def set_protocol_version(self, value):
        """Update the configured protocol version value."""
        _api_slot(self.settings, "protocol_version", "protocolVersion").value = value

    setProtocolVersion = _deprecated_method(
        set_protocol_version, "setProtocolVersion", "set_protocol_version"
    )

    #
    # Protocol version.
    #
    protocol_version = property(get_protocol_version, set_protocol_version)

    protocolVersion = _deprecated_property(
        protocol_version, "protocolVersion", "protocol_version"
    )

    #
    # Generates SNRM request.  his method is used to generate send
    #      SNRMRequest.
    # Before the SNRM request can be generated, at least the following
    # properties must be set:
    # <ul>
    # <li>ClientAddress</li>
    # <li>ServerAddress</li>
    # </ul>
    # <b>Note!  </b>According to IEC 62056-47: when communicating using
    #      TCP/IP,
    # the SNRM request is not send.
    #
    # @see GXDLMSClient#getClientAddress
    # @see GXDLMSClient#getServerAddress
    # @see GXDLMSClient#parseUAResponse
    # SNRM request as byte array.
    #
    @_canonical_api("snrmRequest", "snrm_request", "instance", {}, "method")
    def snrm_request(self):
        # Save default values.
        """Generates SNRM request.  his method is used to generate send SNRMRequest. Before the SNRM request can be generated, at least the following properties must be set: <ul> <li>ClientAddress</li> <li>ServerAddress</li> </ul> <b>Note!  </b>According to IEC 62056-47: when communicating using TCP/IP, the SNRM request is not send. SNRM request as byte array."""
        self.initialize_max_info_tx = _api_value(
            self.hdlc_settings, "max_info_tx", "maxInfoTX"
        )
        self.initialize_max_info_rx = _api_value(
            self.hdlc_settings, "max_info_rx", "maxInfoRX"
        )
        self.initialize_window_size_tx = _api_value(
            self.hdlc_settings, "window_size_tx", "windowSizeTX"
        )
        self.initialize_window_size_rx = _api_value(
            self.hdlc_settings, "window_size_rx", "windowSizeRX"
        )
        self.settings.connected = ConnectionState.NONE
        self.is_authentication_required = False
        #  SNRM request is not used in network connections.
        if self.interface_type == InterfaceType.WRAPPER:
            return None
        data = GXByteBuffer(25)
        _api_value(data, "set_uint8", "setUInt8")(0x81)
        #  FromatID
        _api_value(data, "set_uint8", "setUInt8")(0x80)
        #  GroupID
        _api_value(data, "set_uint8", "setUInt8")(0)
        #  Length.
        #  If custom HDLC parameters are used.
        if GXHdlcSettings.DEFAULT_MAX_INFO_TX != _api_value(
            self.hdlc_settings, "max_info_tx", "maxInfoTX"
        ):
            _api_value(data, "set_uint8", "setUInt8")(_HDLCInfo.MAX_INFO_TX)
            GXDLMS.append_hdlc_parameter(
                data, _api_value(self.hdlc_settings, "max_info_tx", "maxInfoTX")
            )
        if GXHdlcSettings.DEFAULT_MAX_INFO_RX != _api_value(
            self.hdlc_settings, "max_info_rx", "maxInfoRX"
        ):
            _api_value(data, "set_uint8", "setUInt8")(_HDLCInfo.MAX_INFO_RX)
            GXDLMS.append_hdlc_parameter(
                data, _api_value(self.hdlc_settings, "max_info_rx", "maxInfoRX")
            )
        if GXHdlcSettings.DEFAULT_WINDOWS_SIZE_TX != _api_value(
            self.hdlc_settings, "window_size_tx", "windowSizeTX"
        ):
            _api_value(data, "set_uint8", "setUInt8")(_HDLCInfo.WINDOW_SIZE_TX)
            _api_value(data, "set_uint8", "setUInt8")(4)
            _api_value(data, "set_uint32", "setUInt32")(
                _api_value(self.hdlc_settings, "window_size_tx", "windowSizeTX")
            )
        if GXHdlcSettings.DEFAULT_WINDOWS_SIZE_RX != _api_value(
            self.hdlc_settings, "window_size_rx", "windowSizeRX"
        ):
            _api_value(data, "set_uint8", "setUInt8")(_HDLCInfo.WINDOW_SIZE_RX)
            _api_value(data, "set_uint8", "setUInt8")(4)
            _api_value(data, "set_uint32", "setUInt32")(
                _api_value(self.hdlc_settings, "window_size_rx", "windowSizeRX")
            )
        #  If default HDLC parameters are not used.
        if data.size != 3:
            _api_value(data, "set_uint8", "setUInt8")(len(data) - 3, 2)
        else:
            data = None
        return GXDLMS.get_hdlc_frame(self.settings, Command.SNRM, data)

    snrmRequest = _deprecated_method(snrm_request, "snrmRequest", "snrm_request")

    #
    # Parses UAResponse from byte array.
    #
    # data: # Received message from the server.
    # @see GXDLMSClient#snrmRequest
    #
    @_canonical_api("parseUAResponse", "parse_ua_response", "instance", {}, "method")
    def parse_ua_response(self, data):
        """Parses UAResponse from byte array. data: # Received message from the server."""
        if not isinstance(data, GXByteBuffer):
            data = GXByteBuffer(data)

        GXDLMS.parse_snrm_ua_response(data, self.settings.hdlc)
        self.settings.connected = ConnectionState.HDLC

    parseUAResponse = _deprecated_method(
        parse_ua_response, "parseUAResponse", "parse_ua_response"
    )

    #
    # Generate AARQ request.  Because all_ meters can't read all_ data in
    #      one
    # packet, the packet must be split first, by using
    #      SplitDataToPackets
    # method.
    #
    # AARQ request as byte array.
    # @see GXDLMSClient#parseAareResponse
    #
    @_canonical_api("aarqRequest", "aarq_request", "instance", {}, "method")
    def aarq_request(self):
        # pylint: disable=bad-option-value,redefined-variable-type
        # Save default values.
        """Generate AARQ request.  Because all_ meters can't read all_ data in one packet, the packet must be split first, by using SplitDataToPackets method. AARQ request as byte array."""
        self.initialize_pdu_size = self.max_receive_pdu_size
        self.initialize_challenge = _api_value(
            self.settings, "get_server_to_client_challenge", "getStoCChallenge"
        )()
        self.settings.connected = self.settings.connected & ~ConnectionState.DLMS
        buff = GXByteBuffer(20)
        _api_value(self.settings, "reset_block_index", "resetBlockIndex")()
        GXDLMS.check_init(self.settings)
        _api_value(self.settings, "set_server_to_client_challenge", "setStoCChallenge")(None)
        if self.auto_increase_invoke_id:
            _api_value(self.settings, "set_invoke_id", "setInvokeID")(0)
        else:
            _api_value(self.settings, "set_invoke_id", "setInvokeID")(1)
        #  If authentication or ciphering is used.
        if self.authentication > Authentication.LOW:
            if not _api_value(
                self.settings, "use_custom_challenge", "useCustomChallenge"
            ):
                _api_slot(self.settings, "client_to_server_challenge", "ctoSChallenge").value = (
                    GXSecure.generate_challenge()
                )
        else:
            _api_value(self.settings, "set_client_to_server_challenge", "setCtoSChallenge")(None)
        _GXAPDU.generate_aarq(self.settings, self.settings.cipher, None, buff)
        reply = None
        if _api_value(
            self.settings,
            "get_use_logical_name_referencing",
            "getUseLogicalNameReferencing",
        )():
            p = GXDLMSLNParameters(self.settings, 0, Command.AARQ, 0, buff, None, 0xFF)
            reply = GXDLMS.get_ln_messages(p)
        else:
            p = GXDLMSSNParameters(self.settings, Command.AARQ, 0, 0, None, buff)
            reply = GXDLMS.get_sn_messages(p)
        return reply

    aarqRequest = _deprecated_method(aarq_request, "aarqRequest", "aarq_request")

    #
    # Parses the AARE response.  Parse method will update the following
    #      data:
    # <ul>
    # <li>DLMSVersion</li>
    # <li>MaxReceivePDUSize</li>
    # <li>UseLogicalNameReferencing</li>
    # <li>LNSettings or SNSettings</li>
    # </ul>
    # LNSettings or SNSettings will be updated, depending on the
    #      referencing,
    # Logical name or Short name.
    #
    # reply
    # Received data.
    # @see GXDLMSClient#aarqRequest
    # @see GXDLMSClient#useLogicalNameReferencing
    # @see GXDLMSClient#negotiatedConformance
    # @see GXDLMSClient#proposedConformance
    #
    @_canonical_api(
        "parseAareResponse", "parse_aare_response", "instance", {}, "method"
    )
    def parse_aare_response(self, reply):
        """data: <ul> <li>DLMSVersion</li> <li>MaxReceivePDUSize</li> <li>UseLogicalNameReferencing</li> <li>LNSettings or SNSettings</li> </ul> LNSettings or SNSettings will be updated, depending on the referencing, Logical name or Short name. reply Received data."""
        self.is_authentication_required = (
            _GXAPDU.parse_pdu(self.settings, self.settings.cipher, reply, None)
            == SourceDiagnostic.AUTHENTICATION_REQUIRED
        )
        if _api_value(self.settings, "dlms_version", "dlmsVersion") != 6:
            raise ValueError("Invalid DLMS version number.")
        if not self.is_authentication_required:
            self.settings.connected = self.settings.connected | ConnectionState.DLMS

    parseAareResponse = _deprecated_method(
        parse_aare_response, "parseAareResponse", "parse_aare_response"
    )

    #
    # Is authentication Required.
    #
    @_canonical_api(
        "getIsAuthenticationRequired",
        "get_is_authentication_required",
        "instance",
        {},
        "method",
    )
    def get_is_authentication_required(self):
        """Is authentication Required."""
        return self.is_authentication_required

    getIsAuthenticationRequired = _deprecated_method(
        get_is_authentication_required,
        "getIsAuthenticationRequired",
        "get_is_authentication_required",
    )

    #
    # Get challenge request if HLS authentication is used.
    #
    @_canonical_api(
        "getApplicationAssociationRequest",
        "get_application_association_request",
        "instance",
        {},
        "method",
    )
    def get_application_association_request(self):
        """Get challenge request if HLS authentication is used."""
        if (
            self.settings.authentication != Authentication.HIGH_ECDSA
            and self.settings.authentication != Authentication.HIGH_GMAC
            and not self.settings.password
        ):
            raise ValueError("Password is invalid.")
        _api_value(self.settings, "reset_block_index", "resetBlockIndex")()
        # Count challenge for Landis+Gyr.  L+G is using custom way to count the
        # challenge.
        if (
            self.manufacturer_id == "LGZ"
            and self.settings.authentication == Authentication.HIGH
        ):
            challenge = self.encrypt_landis_gyr_high_level_authentication(
                self.settings.password,
                _api_value(self.settings, "server_to_client_challenge", "stoCChallenge"),
            )
            if self.use_logical_name_referencing:
                return self.__method(
                    "0.0.40.0.0.255",
                    ObjectType.ASSOCIATION_LOGICAL_NAME,
                    1,
                    challenge,
                    DataType.OCTET_STRING,
                )
            return self.__method(
                0xFA00,
                ObjectType.ASSOCIATION_SHORT_NAME,
                8,
                challenge,
                DataType.OCTET_STRING,
            )

        if self.settings.authentication == Authentication.HIGH_GMAC:
            pw = _api_value(self.settings.cipher, "system_title", "systemTitle")
        elif self.settings.authentication == Authentication.HIGH_SHA256:
            tmp = GXByteBuffer()
            tmp.set(self.settings.password)
            tmp.set(_api_value(self.settings.cipher, "system_title", "systemTitle"))
            tmp.set(
                _api_value(self.settings, "source_system_title", "sourceSystemTitle")
            )
            tmp.set(_api_value(self.settings, "server_to_client_challenge", "stoCChallenge"))
            tmp.set(_api_value(self.settings, "client_to_server_challenge", "ctoSChallenge"))
            pw = tmp.array()
        elif self.settings.authentication == Authentication.HIGH_ECDSA:
            tmp = GXByteBuffer()
            tmp.set(_api_value(self.settings.cipher, "system_title", "systemTitle"))
            tmp.set(
                _api_value(self.settings, "source_system_title", "sourceSystemTitle")
            )
            tmp.set(_api_value(self.settings, "server_to_client_challenge", "stoCChallenge"))
            tmp.set(_api_value(self.settings, "client_to_server_challenge", "ctoSChallenge"))
            pw = tmp.array()
        else:
            pw = self.settings.password
        challenge = GXSecure.secure(
            self.settings,
            self.settings.cipher,
            _api_value(self.settings.cipher, "invocation_counter", "invocationCounter"),
            _api_value(self.settings, "get_server_to_client_challenge", "getStoCChallenge")(),
            pw,
        )
        _api_slot(
            self.settings.cipher, "invocation_counter", "invocationCounter"
        ).value += 1
        if self.use_logical_name_referencing:
            return self.__method(
                "0.0.40.0.0.255",
                ObjectType.ASSOCIATION_LOGICAL_NAME,
                1,
                challenge,
                DataType.OCTET_STRING,
            )
        return self.__method(
            0xFA00,
            ObjectType.ASSOCIATION_SHORT_NAME,
            8,
            challenge,
            DataType.OCTET_STRING,
        )

    getApplicationAssociationRequest = _deprecated_method(
        get_application_association_request,
        "getApplicationAssociationRequest",
        "get_application_association_request",
    )

    #
    # Parse server's challenge if HLS authentication is used.
    #
    # reply
    # Received reply from the server.
    #
    @_canonical_api(
        "parseApplicationAssociationResponse",
        "parse_application_association_response",
        "instance",
        {},
        "method",
    )
    def parse_application_association_response(self, reply):
        # Landis+Gyr is not returning StoC.
        """Parse server's challenge if HLS authentication is used. reply Received reply from the server."""
        if (
            self.manufacturer_id == "LGZ"
            and self.settings.authentication == Authentication.HIGH
        ):
            self.settings.connected |= ConnectionState.DLMS
        else:
            info = _GXDataInfo()
            equals = False
            ic = 0
            value = _GXCommon.get_data(self.settings, reply, info)
            if value:
                if self.settings.authentication == Authentication.HIGH_ECDSA:
                    if not _api_value(
                        self.settings.cipher, "signing_key_pair", "signingKeyPair"
                    ):
                        raise ValueError("SigningKeyPair is empty.")
                    tmp2 = GXByteBuffer()
                    tmp2.set(
                        _api_value(
                            self.settings, "source_system_title", "sourceSystemTitle"
                        )
                    )
                    tmp2.set(
                        _api_value(self.settings.cipher, "system_title", "systemTitle")
                    )
                    tmp2.set(
                        _api_value(self.settings, "client_to_server_challenge", "ctoSChallenge")
                    )
                    tmp2.set(
                        _api_value(self.settings, "server_to_client_challenge", "stoCChallenge")
                    )
                    sig = GXEcdsa(
                        _api_value(
                            self.settings.cipher, "signing_key_pair", "signingKeyPair"
                        )[0]
                    )
                    equals = sig.verify(value, tmp2.array())
                else:
                    if self.settings.authentication == Authentication.HIGH_GMAC:
                        secret = _api_value(
                            self.settings, "source_system_title", "sourceSystemTitle"
                        )
                        bb = GXByteBuffer(value)
                        _api_value(bb, "get_uint8", "getUInt8")()
                        ic = _api_value(bb, "get_uint32", "getUInt32")()
                    elif self.settings.authentication == Authentication.HIGH_SHA256:
                        tmp2 = GXByteBuffer()
                        tmp2.set(self.settings.password)
                        tmp2.set(
                            _api_value(
                                self.settings,
                                "source_system_title",
                                "sourceSystemTitle",
                            )
                        )
                        tmp2.set(
                            _api_value(
                                self.settings.cipher, "system_title", "systemTitle"
                            )
                        )
                        tmp2.set(
                            _api_value(
                                self.settings, "client_to_server_challenge", "ctoSChallenge"
                            )
                        )
                        tmp2.set(
                            _api_value(
                                self.settings, "server_to_client_challenge", "stoCChallenge"
                            )
                        )
                        secret = tmp2.array()
                    else:
                        secret = self.settings.password
                    tmp = GXSecure.secure(
                        self.settings,
                        self.settings.cipher,
                        ic,
                        _api_value(
                            self.settings, "get_client_to_server_challenge", "getCtoSChallenge"
                        )(),
                        secret,
                    )
                    challenge = GXByteBuffer(tmp)
                    equals = challenge.compare(value)
                if not equals:
                    print(
                        "Invalid StoC:"
                        + GXByteBuffer.hex(value, True)
                        + "-"
                        + GXByteBuffer.hex(tmp, True)
                    )
            else:
                print("Server did not accept CtoS.")
            if not equals:
                raise Exception(
                    "parseApplicationAssociationResponse failed. "
                    + " Server to Client do not match."
                )
            self.settings.connected |= ConnectionState.DLMS

    parseApplicationAssociationResponse = _deprecated_method(
        parse_application_association_response,
        "parseApplicationAssociationResponse",
        "parse_application_association_response",
    )

    @_canonical_api("releaseRequest", "release_request", "instance", {}, "method")
    def release_request(self):
        """Execute the release request operation using the supplied protocol state."""
        if (self.settings.connected & ConnectionState.DLMS) == 0:
            return None
        buff = GXByteBuffer()
        # Restore default values.
        self.max_receive_pdu_size = self.initialize_pdu_size
        _api_value(self.settings, "set_client_to_server_challenge", "setCtoSChallenge")(
            self.initialize_challenge
        )
        if self.use_protected_release:
            _api_value(buff, "set_uint8", "setUInt8")(0)
            _api_value(buff, "set_uint8", "setUInt8")(0x80)
            _api_value(buff, "set_uint8", "setUInt8")(1)
            _api_value(buff, "set_uint8", "setUInt8")(0)
            # Increase IC.
            if self.settings.cipher and _api_value(
                self.settings.cipher, "is_ciphered", "isCiphered"
            ):
                _api_slot(
                    self.settings.cipher, "invocation_counter", "invocationCounter"
                ).value = (
                    _api_value(
                        self.settings.cipher, "invocation_counter", "invocationCounter"
                    )
                    + 1
                )
            _GXAPDU.generate_user_information(
                self.settings, self.settings.cipher, None, buff
            )
            _api_value(buff, "set_uint8", "setUInt8")(len(buff) - 1, 0)
        else:
            _api_value(buff, "set_uint8", "setUInt8")(3)
            _api_value(buff, "set_uint8", "setUInt8")(0x80)
            _api_value(buff, "set_uint8", "setUInt8")(1)
            _api_value(buff, "set_uint8", "setUInt8")(0)

        if self.use_logical_name_referencing:
            p = GXDLMSLNParameters(
                self.settings, 0, Command.RELEASE_REQUEST, 0, buff, None, 0xFF
            )
            reply = GXDLMS.get_ln_messages(p)
        else:
            reply = GXDLMS.get_sn_messages(
                GXDLMSSNParameters(
                    self.settings, Command.RELEASE_REQUEST, 0xFF, 0xFF, None, buff
                )
            )
        self.settings.connected = self.settings.connected & ~ConnectionState.DLMS
        return reply

    releaseRequest = _deprecated_method(
        release_request, "releaseRequest", "release_request"
    )

    @_canonical_api("disconnectRequest", "disconnect_request", "instance", {}, "method")
    def disconnect_request(self, force=False):
        """Execute the disconnect request operation using the supplied protocol state."""
        if not force and self.settings.connected == ConnectionState.NONE:
            return None
        if GXDLMS.use_hdlc(self.interface_type):
            self.settings.connected = ConnectionState.NONE
            reply = GXDLMS.get_hdlc_frame(
                self.settings, Command.DISCONNECT_REQUEST, None
            )
        elif force or self.settings.connected == ConnectionState.DLMS:
            reply = self.release_request()
            if reply:
                reply = reply[0]
        if GXDLMS.use_hdlc(
            _api_value(self.settings, "interface_type", "interfaceType")
        ):
            # Restore default HDLC values.
            _api_slot(self.hdlc_settings, "max_info_tx", "maxInfoTX").value = (
                self.initialize_max_info_tx
            )
            _api_slot(self.hdlc_settings, "max_info_rx", "maxInfoRX").value = (
                self.initialize_max_info_rx
            )
            _api_slot(self.hdlc_settings, "window_size_tx", "windowSizeTX").value = (
                self.initialize_window_size_tx
            )
            _api_slot(self.hdlc_settings, "window_size_rx", "windowSizeRX").value = (
                self.initialize_window_size_rx
            )
        # Restore default values.
        self.max_receive_pdu_size = self.initialize_pdu_size
        self.settings.connected = ConnectionState.NONE
        _api_value(self.settings, "reset_frame_sequence", "resetFrameSequence")()
        return reply

    disconnectRequest = _deprecated_method(
        disconnect_request, "disconnectRequest", "disconnect_request"
    )

    @classmethod
    def __createDLMSObject(
        cls, classID, version, baseName, ln, accessRights, lnVersion
    ):
        """Construct an object with the supplied class ID and referencing metadata."""
        type_ = classID
        obj = cls.create_object(type_)
        GXDLMSClient.__updateObjectData(
            obj, type_, version, baseName, ln, accessRights, lnVersion
        )
        return obj

    @_canonical_api(
        "parseSNObjects",
        "parse_sn_objects",
        "instance",
        {
            "onlyKnownObjects": "only_known_objects",
            "ignoreInactiveObjects": "ignore_inactive_objects",
        },
        "method",
    )
    def parse_sn_objects(self, buff, only_known_objects, ignore_inactive_objects):
        # pylint: disable=unidiomatic-typecheck
        """Execute the parse snobjects operation using the supplied protocol state."""
        buff.position = 0
        size = _api_value(buff, "get_uint8", "getUInt8")()
        if size != 0x01:
            raise Exception("Invalid response.")
        items = GXDLMSObjectCollection(self)
        cnt = _GXCommon.get_object_count(buff)
        info = _GXDataInfo()
        objPos = 0
        while objPos != cnt:
            if buff.position == len(buff):
                break
            info.count = 0
            info.index = 0
            info.type_ = DataType.NONE
            objects = _GXCommon.get_data(self.settings, buff, info)
            if len(objects) != 4:
                raise Exception("Invalid structure format.")
            classID = objects[1]
            baseName = int(objects[0]) & 0xFFFF
            comp = GXDLMSClient.__createDLMSObject(
                classID, objects[2], baseName, objects[3], None, 2
            )
            if not only_known_objects or type(comp) != GXDLMSObject:
                if (
                    not ignore_inactive_objects
                    or _api_value(comp, "logical_name", "logicalName")
                    != "0.0.127.0.0.0"
                ):
                    items.append(comp)
            else:
                print("Unknown object : " + str(classID) + " " + str(baseName))
            objPos += 1
        return items

    parseSNObjects = _deprecated_method(
        parse_sn_objects, "parseSNObjects", "parse_sn_objects"
    )

    @classmethod
    def __updateObjectData(
        cls, obj, objectType, version, baseName, logicalName, accessRights, lnVersion
    ):
        """Update an object using decoded protocol data and attribute metadata."""
        _api_slot(obj, "object_type", "objectType").value = objectType
        if accessRights:
            for attributeAccess in accessRights[0]:
                id_ = attributeAccess[0]
                if id_ > 0:
                    mode = attributeAccess[1]
                    if lnVersion < 3:
                        _api_value(obj, "set_access", "setAccess")(
                            id_, AccessMode(mode)
                        )
                    else:
                        _api_value(obj, "set_access3", "setAccess3")(
                            id_, AccessMode3(mode)
                        )
            for methodAccess in accessRights[1]:
                id_ = methodAccess[0]
                tmp = 0
                if isinstance(methodAccess[1], bool):
                    if bool((methodAccess)[1]):
                        tmp = 1
                    else:
                        tmp = 0
                else:
                    tmp = methodAccess[1]
                if lnVersion < 3:
                    _api_value(obj, "set_method_access", "setMethodAccess")(
                        id_, MethodAccessMode(tmp)
                    )
                else:
                    _api_value(obj, "set_method_access3", "setMethodAccess3")(
                        id_, MethodAccessMode3(tmp)
                    )
        if baseName is not None:
            _api_slot(obj, "short_name", "shortName").value = int(baseName)
        if version is not None:
            obj.version = int(version)
        _api_slot(obj, "logical_name", "logicalName").value = _GXCommon.to_logical_name(
            logicalName
        )

    @_canonical_api(
        "parseObjects",
        "parse_objects",
        "instance",
        {
            "onlyKnownObjects": "only_known_objects",
            "ignoreInactiveObjects": "ignore_inactive_objects",
        },
        "method",
    )
    def parse_objects(
        self, data, only_known_objects=True, ignore_inactive_objects=True
    ):
        """Execute the parse objects operation using the supplied protocol state."""
        if not data:
            raise Exception("Invalid parameter.")
        objects = None
        if self.use_logical_name_referencing:
            objects = self.parse_ln_objects(
                data, only_known_objects, ignore_inactive_objects
            )
        else:
            objects = self.parse_sn_objects(
                data, only_known_objects, ignore_inactive_objects
            )
        self.settings.objects = objects

        c = GXDLMSConverter(self.standard)
        _api_value(c, "update_obis_code_information", "updateOBISCodeInformation")(
            objects
        )
        return objects

    parseObjects = _deprecated_method(parse_objects, "parseObjects", "parse_objects")

    @_canonical_api(
        "parseLNObjects",
        "parse_ln_objects",
        "instance",
        {
            "onlyKnownObjects": "only_known_objects",
            "ignoreInactiveObjects": "ignore_inactive_objects",
        },
        "method",
    )
    def parse_ln_objects(self, buff, only_known_objects, ignore_inactive_objects):
        # pylint: disable=unidiomatic-typecheck
        """Execute the parse lnobjects operation using the supplied protocol state."""
        size = _api_value(buff, "get_int8", "getInt8")()
        if size != 0x01:
            raise Exception("Invalid response.")
        items = GXDLMSObjectCollection(self)
        info = _GXDataInfo()
        cnt = _GXCommon.get_object_count(buff)
        lnVersion = 2
        objPos = 0
        # Find LN Version because some meters don't add LN Association the first object.
        pos = buff.position
        while objPos != cnt:
            if buff.position == len(buff):
                break
            info.type_ = DataType.NONE
            info.index = 0
            info.count = 0
            objects = _GXCommon.get_data(self.settings, buff, info)
            if len(objects) != 4:
                raise Exception("Invalid structure format.")
            ot = objects[0]
            # Get LN association version.
            if (
                ot == int(ObjectType.ASSOCIATION_LOGICAL_NAME)
                and _GXCommon.to_logical_name(objects[2]) == "0.0.40.0.0.255"
            ):
                lnVersion = int(objects[1])
                break

        objPos = 0
        buff.position = pos
        while objPos != cnt:
            if buff.position == len(buff):
                break
            info.type_ = DataType.NONE
            info.index = 0
            info.count = 0
            objects = _GXCommon.get_data(self.settings, buff, info)
            if len(objects) != 4:
                raise Exception("Invalid structure format.")
            classID = objects[0]
            if classID > 0:
                comp = GXDLMSClient.__createDLMSObject(
                    classID, objects[1], 0, objects[2], objects[3], lnVersion
                )
                if not only_known_objects or type(comp) != GXDLMSObject:
                    if (
                        not ignore_inactive_objects
                        or _api_value(comp, "logical_name", "logicalName")
                        != "0.0.127.0.0.0"
                    ):
                        items.append(comp)
                else:
                    print(
                        "Unknown object : "
                        + str(classID)
                        + " "
                        + _GXCommon.to_logical_name(objects[2])
                    )
            objPos += 1
        return items

    parseLNObjects = _deprecated_method(
        parse_ln_objects, "parseLNObjects", "parse_ln_objects"
    )

    @_canonical_api(
        "updateValue",
        "update_value",
        "instance",
        {"attributeIndex": "attribute_index"},
        "method",
    )
    def update_value(self, target, attribute_index, value, parameters=None):
        """Execute the update value operation using the supplied protocol state."""
        if (
            value
            and _api_value(target, "get_data_type", "getDataType")(attribute_index)
            == DataType.NONE
        ):
            _api_value(target, "set_data_type", "setDataType")(
                attribute_index, _GXCommon.get_dlms_data_type(value)
            )

        if isinstance(value, (bytes, bytearray)):
            type_ = _api_value(target, "get_ui_data_type", "getUIDataType")(
                attribute_index
            )
            if type_ == DataType.DATETIME and len(value) == 5:
                type_ = DataType.DATE
                _api_value(target, "set_ui_data_type", "setUIDataType")(
                    attribute_index, type_
                )
            if type_ != DataType.NONE:
                value = self.change_type(
                    value,
                    type_,
                    _api_value(
                        self.settings, "use_utc2_normal_time", "useUtc2NormalTime"
                    ),
                )
        e = ValueEventArgs(self.settings, target, attribute_index, 0, parameters)
        e.value = value
        _api_value(target, "set_value", "setValue")(self.settings, e)
        return _api_value(target, "get_values", "getValues")()[attribute_index - 1]

    updateValue = _deprecated_method(update_value, "updateValue", "update_value")

    @classmethod
    @_canonical_api("getValue", "get_value", "class", {"useUtc": "use_utc"}, "method")
    def get_value(cls, data, use_utc):
        """Read the requested COSEM attribute and report invalid access in the event."""
        settings = GXDLMSSettings(False, None)
        _api_slot(settings, "use_utc2_normal_time", "useUtc2NormalTime").value = use_utc
        info = _GXDataInfo()
        return _GXCommon.get_data(settings, data, info)

    getValue = _deprecated_method(get_value, "getValue", "get_value")

    @_canonical_api("updateValues", "update_values", "instance", {}, "method")
    def update_values(self, list_, values):
        """Execute the update values operation using the supplied protocol state."""
        pos = 0
        for k, v in list_:
            e = ValueEventArgs(self.settings, k, v, 0, None)
            e.value = values[pos]
            _api_value(k, "set_value", "setValue")(self.settings, e)
            pos += 1

    updateValues = _deprecated_method(update_values, "updateValues", "update_values")

    @classmethod
    @_canonical_api(
        "changeType", "change_type", "class", {"useUtc": "use_utc"}, "method"
    )
    def change_type(cls, value, type_, use_utc=False):
        """Execute the change type operation using the supplied protocol state."""
        settings = GXDLMSSettings(False, None)
        _api_slot(settings, "use_utc2_normal_time", "useUtc2NormalTime").value = use_utc
        return _GXCommon.change_type(settings, value, type_)

    changeType = _deprecated_method(change_type, "changeType", "change_type")

    @_canonical_api(
        "getObjectsRequest", "get_objects_request", "instance", {}, "method"
    )
    def get_objects_request(self):
        # pylint: disable=bad-option-value,redefined-variable-type
        """Return the current objects request value."""
        _api_value(self.settings, "reset_block_index", "resetBlockIndex")()
        if self.use_logical_name_referencing:
            name = "0.0.40.0.0.255"
        else:
            name = int(0xFA00)
        return self._read(name, ObjectType.ASSOCIATION_LOGICAL_NAME, 2)[0]

    getObjectsRequest = _deprecated_method(
        get_objects_request, "getObjectsRequest", "get_objects_request"
    )

    def method(self, item, index, data, type_):
        """Construct a DLMS action request using the supplied object and method arguments."""
        return self.__method(
            item.name, _api_value(item, "object_type", "objectType"), index, data, type_
        )

    def __method(self, name, objectType, methodIndex, value, dataType=DataType.NONE):
        # pylint:
        # disable=bad-option-value,redefined-variable-type,too-many-locals
        """Build the protocol representation of the requested object method."""
        if not name or methodIndex < 1:
            raise ValueError("Invalid parameter")
        _api_value(self.settings, "reset_block_index", "resetBlockIndex")()
        if self.auto_increase_invoke_id:
            _api_value(self.settings, "set_invoke_id", "setInvokeID")(
                int(((_api_value(self.settings, "invoke_id", "invokeId") + 1) & 0xF))
            )
        index = methodIndex
        type_ = dataType
        if type_ == DataType.NONE:
            raise Exception("Invalid parameter. In python value type must give.")
        reply = None
        data = GXByteBuffer()
        attributeDescriptor = GXByteBuffer()
        _GXCommon.set_data(self.settings, data, type_, value)
        if self.use_logical_name_referencing:
            _api_value(attributeDescriptor, "set_uint16", "setUInt16")(objectType)
            attributeDescriptor.set(_GXCommon.logical_name_to_bytes(str(name)))
            _api_value(attributeDescriptor, "set_uint8", "setUInt8")(int(methodIndex))
            if type_ == DataType.NONE:
                _api_value(attributeDescriptor, "set_uint8", "setUInt8")(0)
            else:
                _api_value(attributeDescriptor, "set_uint8", "setUInt8")(1)
            p = GXDLMSLNParameters(
                self.settings,
                0,
                Command.METHOD_REQUEST,
                ActionRequestType.NORMAL,
                attributeDescriptor,
                data,
                0xFF,
            )
            reply = GXDLMS.get_ln_messages(p)
        else:
            ind = [0]
            count = [0]
            GXDLMS.get_action_info(objectType, ind, count)
            if index > count[0]:
                raise ValueError("methodIndex")
            sn = name
            index = ind[0] + (index - 1) * 0x8
            sn += index
            _api_value(attributeDescriptor, "set_uint16", "setUInt16")(sn)
            if type_ != DataType.NONE:
                _api_value(attributeDescriptor, "set_uint8", "setUInt8")(1)
            else:
                _api_value(attributeDescriptor, "set_uint8", "setUInt8")(0)
            p = GXDLMSSNParameters(
                self.settings,
                Command.WRITE_REQUEST,
                1,
                VariableAccessSpecification.VARIABLE_NAME,
                attributeDescriptor,
                data,
            )
            reply = GXDLMS.get_sn_messages(p)
        return reply

    def write(self, item, index):
        """Construct a DLMS write request for the supplied attribute data."""
        e = ValueEventArgs(self.settings, item, index, 0, None)
        value = _api_value(item, "get_value", "getValue")(self.settings, e)
        type_ = _api_value(item, "get_data_type", "getDataType")(index)
        if type_ == DataType.OCTET_STRING and isinstance(value, (str,)):
            ui = _api_value(item, "get_ui_data_type", "getUIDataType")(index)
            if ui == DataType.STRING:
                return self.__write(
                    item.name,
                    str(value).encode(),
                    type_,
                    _api_value(item, "object_type", "objectType"),
                    index,
                )
        return self.__write(
            item.name,
            value,
            type_,
            _api_value(item, "object_type", "objectType"),
            index,
        )

    def __write(self, name, value, dataType, objectType, index):
        # pylint: disable=bad-option-value,redefined-variable-type
        """Build the protocol representation of the requested attribute write."""
        if index < 1:
            raise Exception("Invalid parameter")
        _api_value(self.settings, "reset_block_index", "resetBlockIndex")()
        if self.auto_increase_invoke_id:
            _api_value(self.settings, "set_invoke_id", "setInvokeID")(
                int(((_api_value(self.settings, "invoke_id", "invokeId") + 1) & 0xF))
            )
        type_ = dataType
        if value is not None and type_ == DataType.NONE:
            raise Exception("Invalid parameter. In python value type must give.")
        reply = None
        data = GXByteBuffer()
        attributeDescriptor = GXByteBuffer()
        _GXCommon.set_data(self.settings, data, type_, value)
        if self.use_logical_name_referencing:
            _api_value(attributeDescriptor, "set_uint16", "setUInt16")(objectType)
            attributeDescriptor.set(_GXCommon.logical_name_to_bytes(str(name)))
            _api_value(attributeDescriptor, "set_uint8", "setUInt8")(index)
            _api_value(attributeDescriptor, "set_uint8", "setUInt8")(0)
            p = GXDLMSLNParameters(
                self.settings,
                0,
                Command.SET_REQUEST,
                SetRequestType.NORMAL,
                attributeDescriptor,
                data,
                0xFF,
            )
            _api_slot(p, "block_index", "blockIndex").value = _api_value(
                self.settings, "block_index", "blockIndex"
            )
            _api_slot(p, "block_number_ack", "blockNumberAck").value = _api_value(
                self.settings, "block_number_ack", "blockNumberAck"
            )
            p.streaming = False
            reply = GXDLMS.get_ln_messages(p)
        else:
            sn = name
            sn += (index - 1) * 8
            _api_value(attributeDescriptor, "set_uint16", "setUInt16")(sn)
            _api_value(attributeDescriptor, "set_uint8", "setUInt8")(1)
            p = GXDLMSSNParameters(
                self.settings,
                Command.WRITE_REQUEST,
                1,
                VariableAccessSpecification.VARIABLE_NAME,
                attributeDescriptor,
                data,
            )
            reply = GXDLMS.get_sn_messages(p)
        return reply

    @_canonical_api("writeList", "write_list", "instance", {}, "method")
    def write_list(self, list_):
        """Execute the write list operation using the supplied protocol state."""
        if not list_:
            raise ValueError("Invalid parameter.")
        value = None
        reply = None
        _api_value(self.settings, "reset_block_index", "resetBlockIndex")()
        data = GXByteBuffer()
        bb = GXByteBuffer()
        if self.use_logical_name_referencing:
            _api_value(bb, "set_uint8", "setUInt8")(len(list_))
            for it in list_:
                _api_value(bb, "set_uint16", "setUInt16")(
                    _api_value(it.target, "object_type", "objectType")
                )
                bb.set(
                    _GXCommon.logical_name_to_bytes(
                        _api_value(it.target, "logical_name", "logicalName")
                    )
                )
                _api_value(bb, "set_uint8", "setUInt8")(it.index)
                _api_value(bb, "set_uint8", "setUInt8")(0)
        else:
            for it in list_:
                _api_value(bb, "set_uint8", "setUInt8")(2)
                sn = _api_value(it.target, "short_name", "shortName")
                sn += (it.index - 1) * 8
                _api_value(bb, "set_uint16", "setUInt16")(sn)
        _GXCommon.set_object_count(len(list_), bb)
        for it in list_:
            e = ValueEventArgs(
                self.settings, it.target, it.index, it.selector, it.parameters
            )
            value = _api_value(it.target, "get_value", "getValue")(self.settings, e)
            type_ = _api_value(it, "get_data_type", "getDataType")()
            if (type_ is None or type_ == DataType.NONE) and value:
                type_ = _api_value(it.target, "get_data_type", "getDataType")(it.index)
                if type_ == DataType.NONE:
                    raise Exception(
                        "Invalid parameter. In python value type must give."
                    )
            _GXCommon.set_data(self.settings, data, type_, value)
        if self.use_logical_name_referencing:
            p = GXDLMSLNParameters(
                self.settings,
                0,
                Command.SET_REQUEST,
                SetRequestType.WITH_LIST,
                bb,
                data,
                0xFF,
            )
            reply = GXDLMS.get_ln_messages(p)
        else:
            p2 = GXDLMSSNParameters(
                self.settings, Command.WRITE_REQUEST, len(list_), 4, bb, data
            )
            reply = GXDLMS.get_sn_messages(p2)
        return reply

    writeList = _deprecated_method(write_list, "writeList", "write_list")

    def _read(self, name, objectType, attributeOrdinal, data=None):
        """Build a DLMS read request using the supplied attribute descriptors."""
        if attributeOrdinal < 1:
            raise ValueError("Invalid parameter")
        attributeDescriptor = GXByteBuffer()
        reply = None
        _api_value(self.settings, "reset_block_index", "resetBlockIndex")()
        if self.auto_increase_invoke_id:
            _api_value(self.settings, "set_invoke_id", "setInvokeID")(
                int(((_api_value(self.settings, "invoke_id", "invokeId") + 1) & 0xF))
            )
        if self.use_logical_name_referencing:
            _api_value(attributeDescriptor, "set_uint16", "setUInt16")(int(objectType))
            attributeDescriptor.set(_GXCommon.logical_name_to_bytes(str(name)))
            _api_value(attributeDescriptor, "set_uint8", "setUInt8")(attributeOrdinal)
            if not data:
                _api_value(attributeDescriptor, "set_uint8", "setUInt8")(0)
            else:
                _api_value(attributeDescriptor, "set_uint8", "setUInt8")(1)
            p = GXDLMSLNParameters(
                self.settings,
                0,
                Command.GET_REQUEST,
                GetCommandType.NORMAL,
                attributeDescriptor,
                data,
                0xFF,
            )
            reply = GXDLMS.get_ln_messages(p)
        else:
            # pylint: disable=bad-option-value,redefined-variable-type
            sn = name
            sn += (attributeOrdinal - 1) * 8
            _api_value(attributeDescriptor, "set_uint16", "setUInt16")(sn)
            if data:
                requestType = VariableAccessSpecification.PARAMETERISED_ACCESS
            else:
                requestType = VariableAccessSpecification.VARIABLE_NAME
            p = GXDLMSSNParameters(
                self.settings,
                Command.READ_REQUEST,
                1,
                requestType,
                attributeDescriptor,
                data,
            )
            reply = GXDLMS.get_sn_messages(p)
        return reply

    @_keyword_aliases({"attributeOrdinal": "attribute_ordinal"})
    def read(self, item, attribute_ordinal):
        """Execute the read operation using the supplied protocol state."""
        return self._read(
            item.name, _api_value(item, "object_type", "objectType"), attribute_ordinal
        )

    @_canonical_api("readList", "read_list", "instance", {}, "method")
    def read_list(self, list_):
        """Execute the read list operation using the supplied protocol state."""
        if not list_:
            raise ValueError("Invalid parameter.")
        if self.negotiated_conformance & Conformance.MULTIPLE_REFERENCES == 0:
            raise ValueError(
                "Meter doesn't support multiple objects reading with one request."
            )

        messages = []
        data = GXByteBuffer()
        _api_value(self.settings, "reset_block_index", "resetBlockIndex")()
        if self.use_logical_name_referencing:
            p = GXDLMSLNParameters(
                self.settings,
                0,
                Command.GET_REQUEST,
                GetCommandType.WITH_LIST,
                data,
                None,
                0xFF,
            )
            pos = 0
            capacity = (_api_value(self.settings, "max_pdu_size", "maxPduSize") - 12) // 10
            count = min(len(list_), 10, max(1, capacity))
            _GXCommon.set_object_count(count, data)
            for k, v in list_:
                _api_value(data, "set_uint16", "setUInt16")(
                    _api_value(k, "object_type", "objectType")
                )
                data.set(
                    _GXCommon.logical_name_to_bytes(
                        _api_value(k, "logical_name", "logicalName")
                    )
                )
                _api_value(data, "set_uint8", "setUInt8")(v)
                _api_value(data, "set_uint8", "setUInt8")(0)
                pos += 1
                if pos % count == 0 and len(list_) != pos:
                    messages.append(GXDLMS.get_ln_messages(p))
                    data.clear()
                    if len(list_) - pos < count:
                        _GXCommon.set_object_count(len(list_) - pos, data)
                    else:
                        _GXCommon.set_object_count(count, data)
            messages.append(GXDLMS.get_ln_messages(p))
        else:
            p2 = GXDLMSSNParameters(
                self.settings, Command.READ_REQUEST, len(list_), 0xFF, data, None
            )
            for k, v in list_:
                _api_value(data, "set_uint8", "setUInt8")(
                    VariableAccessSpecification.VARIABLE_NAME
                )
                sn = _api_value(k, "short_name", "shortName")
                sn += (v - 1) * 8
                _api_value(data, "set_uint16", "setUInt16")(sn)
            messages.append(GXDLMS.get_sn_messages(p2))
        return messages

    readList = _deprecated_method(read_list, "readList", "read_list")

    @_canonical_api("keepAlive", "keep_alive", "instance", {}, "method")
    def keep_alive(self):
        """Execute the keep alive operation using the supplied protocol state."""
        if self.interface_type == InterfaceType.WRAPPER:
            return None
        return GXDLMS.get_hdlc_frame(
            self.settings,
            _api_value(self.settings, "get_receiver_ready", "getReceiverReady")(),
            None,
        )

    keepAlive = _deprecated_method(keep_alive, "keepAlive", "keep_alive")

    @_canonical_api("readRowsByEntry", "read_rows_by_entry", "instance", {}, "method")
    def read_rows_by_entry(self, pg, index, count, columns=None):
        """Execute the read rows by entry operation using the supplied protocol state."""
        if index < 0:
            raise ValueError("index")
        if count < 0:
            raise ValueError("count")
        pg.buffer = []
        buff = GXByteBuffer(19)
        _api_value(buff, "set_uint8", "setUInt8")(0x02)
        _api_value(buff, "set_uint8", "setUInt8")(DataType.STRUCTURE)
        _api_value(buff, "set_uint8", "setUInt8")(0x04)
        _GXCommon.set_data(self.settings, buff, DataType.UINT32, index)
        if count == 0:
            _GXCommon.set_data(self.settings, buff, DataType.UINT32, count)
        else:
            _GXCommon.set_data(self.settings, buff, DataType.UINT32, index + count - 1)
        columnIndex = 1
        columnCount = 0
        pos = 0
        if columns:
            if not _api_value(pg, "capture_objects", "captureObjects"):
                raise ValueError("Read capture objects first.")
            columnIndex = len(_api_value(pg, "capture_objects", "captureObjects"))
            columnCount = 1
            for c in columns:
                pos = 0
                found = False
                for k, v in _api_value(pg, "capture_objects", "captureObjects"):
                    pos += 1
                    if (
                        _api_value(k, "object_type", "objectType")
                        == _api_value(k, "object_type", "objectType")
                        and _api_value(k, "logical_name", "logicalName")
                        == _api_value(c[0], "logical_name", "logicalName")
                        and _api_value(v, "attribute_index", "attributeIndex")
                        == _api_value(c[1], "attribute_index", "attributeIndex")
                        and _api_value(v, "data_index", "dataIndex")
                        == _api_value(c[1], "data_index", "dataIndex")
                    ):
                        found = True
                        columnIndex = min(columnIndex, pos)
                        columnCount = pos - columnIndex + 1
                        break
                if not found:
                    raise ValueError(
                        "Invalid column: "
                        + _api_value(c, "logical_name", "logicalName")
                    )
        _GXCommon.set_data(self.settings, buff, DataType.UINT16, columnIndex)
        _GXCommon.set_data(self.settings, buff, DataType.UINT16, columnCount)
        return self._read(pg.name, ObjectType.PROFILE_GENERIC, 2, buff)

    readRowsByEntry = _deprecated_method(
        read_rows_by_entry, "readRowsByEntry", "read_rows_by_entry"
    )

    @_canonical_api("readRowsByRange", "read_rows_by_range", "instance", {}, "method")
    def read_rows_by_range(self, pg, start, end, columns=None):
        """Execute the read rows by range operation using the supplied protocol state."""
        pg.buffer = []
        _api_value(self.settings, "reset_block_index", "resetBlockIndex")()
        if not isinstance(start, GXDateTime):
            start = GXDateTime(start)
        if not isinstance(end, GXDateTime):
            end = GXDateTime(end)
        sort = _api_value(pg, "sort_object", "sortObject")
        if not sort and _api_value(pg, "capture_objects", "captureObjects"):
            sort = _api_value(pg, "capture_objects", "captureObjects")[0][0]
        buff = GXByteBuffer(51)
        _api_value(buff, "set_uint8", "setUInt8")(0x01)
        _api_value(buff, "set_uint8", "setUInt8")(DataType.STRUCTURE)
        _api_value(buff, "set_uint8", "setUInt8")(0x04)
        _api_value(buff, "set_uint8", "setUInt8")(DataType.STRUCTURE)
        _api_value(buff, "set_uint8", "setUInt8")(0x04)
        if sort:
            ot = _api_value(sort, "object_type", "objectType")
            ln = _api_value(sort, "logical_name", "logicalName")
        else:
            ot = ObjectType.CLOCK
            ln = "0.0.1.0.0.255"
        _GXCommon.set_data(self.settings, buff, DataType.UINT16, ot)
        _GXCommon.set_data(
            self.settings,
            buff,
            DataType.OCTET_STRING,
            _GXCommon.logical_name_to_bytes(ln),
        )
        _GXCommon.set_data(self.settings, buff, DataType.INT8, 2)
        _GXCommon.set_data(self.settings, buff, DataType.UINT16, 0)
        if (
            sort
            and isinstance(sort, GXDLMSData)
            and _api_value(sort, "logical_name", "logicalName") == "0.0.1.1.0.255"
        ):
            _GXCommon.set_data(
                self.settings, buff, DataType.UINT32, GXDateTime.to_unix_time(start)
            )
            _GXCommon.set_data(
                self.settings, buff, DataType.UINT32, GXDateTime.to_unix_time(end)
            )
        else:
            _GXCommon.set_data(self.settings, buff, DataType.OCTET_STRING, start)
            _GXCommon.set_data(self.settings, buff, DataType.OCTET_STRING, end)
        _api_value(buff, "set_uint8", "setUInt8")(DataType.ARRAY)
        if not columns:
            _api_value(buff, "set_uint8", "setUInt8")(0x00)
        else:
            _GXCommon.set_object_count(len(columns), buff)
            for it in columns:
                _api_value(buff, "set_uint8", "setUInt8")(DataType.STRUCTURE)
                _api_value(buff, "set_uint8", "setUInt8")(4)
                _GXCommon.set_data(
                    self.settings,
                    buff,
                    DataType.UINT16,
                    _api_value(it[0], "object_type", "objectType"),
                )
                _GXCommon.set_data(
                    self.settings,
                    buff,
                    DataType.OCTET_STRING,
                    _GXCommon.logical_name_to_bytes(
                        _api_value(it[0], "logical_name", "logicalName")
                    ),
                )
                _GXCommon.set_data(
                    self.settings,
                    buff,
                    DataType.INT8,
                    _api_value(it[1], "attribute_index", "attributeIndex"),
                )
                _GXCommon.set_data(
                    self.settings,
                    buff,
                    DataType.UINT16,
                    _api_value(it[1], "data_index", "dataIndex"),
                )
        return self._read(pg.name, ObjectType.PROFILE_GENERIC, 2, buff)

    readRowsByRange = _deprecated_method(
        read_rows_by_range, "readRowsByRange", "read_rows_by_range"
    )

    @classmethod
    @_canonical_api("createObject", "create_object", "class", {}, "method")
    def create_object(cls, type_):
        """Execute the create object operation using the supplied protocol state."""
        return _GXObjectFactory.create_object(type_)

    createObject = _deprecated_method(create_object, "createObject", "create_object")

    def data_notification_confirm(self, notify):
        """Acknowledge a complete confirmed data notification (Push Setup v2)."""
        if (
            notify is None
            or not self.use_logical_name_referencing
            or not notify.complete
            or notify.more_data != RequestTypes.NONE
            or notify.error
            or notify.command != Command.DATA_NOTIFICATION
            or not notify.invoke_id & 0x40000000
        ):
            raise ValueError("Expected a complete confirmed data notification.")
        if notify.ciphered_command != Command.NONE and (
            self.settings.cipher is None or not self.settings.cipher.security
        ):
            raise ValueError("Protected notification requires a protected confirmation.")
        p = GXDLMSLNParameters(
            self.settings, notify.invoke_id & 0x40FFFFFF,
            Command.DATA_NOTIFICATION_CONFIRM, 0, None, None, 0xFF
        )
        return GXDLMS.get_ln_messages(p)

    @_canonical_api("receiverReady", "receiver_ready", "instance", {}, "method")
    def receiver_ready(self, type_):
        """Execute the receiver ready operation using the supplied protocol state."""
        return GXDLMS.receiver_ready(self.settings, type_)

    receiverReady = _deprecated_method(
        receiver_ready, "receiverReady", "receiver_ready"
    )

    @_canonical_api("getData", "get_data", "instance", {}, "method")
    def get_data(self, reply, data, notify=None):
        # pylint: disable=broad-except
        """Return the current data value."""
        data.xml = None
        ret = False
        if isinstance(reply, bytearray):
            reply = GXByteBuffer(reply)
        elif isinstance(reply, bytes):
            reply = GXByteBuffer(reply)
        try:
            ret = GXDLMS.get_data(self.settings, reply, data, notify)
        except Exception as ex:
            if self.translator is None or self.throw_exceptions:
                raise ex
            ret = True
        if (
            ret
            and self.translator
            and _api_value(data, "more_data", "moreData") == RequestTypes.NONE
        ):
            if data.xml is None:
                data.xml = GXDLMSTranslatorStructure(
                    _api_value(self.translator, "output_type", "outputType"),
                    _api_value(
                        self.translator, "omit_xml_name_space", "omitXmlNameSpace"
                    ),
                    self.translator.hex,
                    _api_value(
                        self.translator, "show_string_as_hex", "showStringAsHex"
                    ),
                    self.translator.comments,
                    self.translator.tags,
                )
            pos = data.data.position
            try:
                data2 = data.data
                if data.command == Command.GET_RESPONSE:
                    tmp = GXByteBuffer((4 + data.data.size))
                    _api_value(tmp, "set_uint8", "setUInt8")(data.command)
                    _api_value(tmp, "set_uint8", "setUInt8")(GetCommandType.NORMAL)
                    _api_value(tmp, "set_uint8", "setUInt8")(
                        int(_api_value(data, "invoke_id", "invokeId"))
                    )
                    _api_value(tmp, "set_uint8", "setUInt8")(0)
                    tmp.set(data.data)
                    data.data = tmp
                elif data.command == Command.METHOD_RESPONSE:
                    tmp = GXByteBuffer((6 + data.data.size))
                    _api_value(tmp, "set_uint8", "setUInt8")(data.command)
                    _api_value(tmp, "set_uint8", "setUInt8")(GetCommandType.NORMAL)
                    _api_value(tmp, "set_uint8", "setUInt8")(
                        int(_api_value(data, "invoke_id", "invokeId"))
                    )
                    _api_value(tmp, "set_uint8", "setUInt8")(0)
                    _api_value(tmp, "set_uint8", "setUInt8")(1)
                    _api_value(tmp, "set_uint8", "setUInt8")(0)
                    tmp.set(data.data)
                    data.data = tmp
                elif data.command == Command.READ_RESPONSE:
                    tmp = GXByteBuffer(3 + data.data.size)
                    _api_value(tmp, "set_uint8", "setUInt8")(data.command)
                    _api_value(tmp, "set_uint8", "setUInt8")(
                        VariableAccessSpecification.VARIABLE_NAME
                    )
                    _api_value(tmp, "set_uint8", "setUInt8")(
                        int(_api_value(data, "invoke_id", "invokeId"))
                    )
                    _api_value(tmp, "set_uint8", "setUInt8")(0)
                    tmp.set(data.data)
                    data.data = tmp
                data.data.position = 0
                if data.command in (Command.SNRM, Command.UA):
                    _api_value(data.xml, "append_start_tag", "appendStartTag")(
                        data.command
                    )
                    if data.data.size != 0:
                        # pylint: disable=protected-access
                        self.translator._pduToXml2(
                            data.xml,
                            data.data,
                            _api_value(
                                self.translator,
                                "omit_xml_declaration",
                                "omitXmlDeclaration",
                            ),
                            _api_value(
                                self.translator,
                                "omit_xml_name_space",
                                "omitXmlNameSpace",
                            ),
                            True,
                        )
                    _api_value(data.xml, "append_end_tag", "appendEndTag")(data.command)
                else:
                    if data.data.size != 0:
                        # pylint: disable=protected-access
                        self.translator._pduToXml2(
                            data.xml,
                            data.data,
                            _api_value(
                                self.translator,
                                "omit_xml_declaration",
                                "omitXmlDeclaration",
                            ),
                            _api_value(
                                self.translator,
                                "omit_xml_name_space",
                                "omitXmlNameSpace",
                            ),
                            True,
                        )
                    data.data = data2
            finally:
                data.data.position = pos
        return ret

    getData = _deprecated_method(get_data, "getData", "get_data")

    @classmethod
    @_canonical_api(
        "getServerAddressFromSerialNumber",
        "get_server_address_from_serial_number",
        "class",
        {"serialNumber": "serial_number", "logicalAddress": "logical_address"},
        "method",
    )
    def get_server_address_from_serial_number(
        cls, serial_number, logical_address=1, formula=None
    ):
        """Return the current server address from serial number value."""
        if not formula:
            ret = SerialNumberCounter.count(serial_number, "SN % 10000 + 1000")
        else:
            ret = SerialNumberCounter.count(serial_number, formula)
        if logical_address:
            ret |= logical_address << 14
        return ret

    getServerAddressFromSerialNumber = _deprecated_method(
        get_server_address_from_serial_number,
        "getServerAddressFromSerialNumber",
        "get_server_address_from_serial_number",
    )

    # Encrypt Landis+Gyr High level password.
    @classmethod
    @_canonical_api(
        "encryptLandisGyrHighLevelAuthentication",
        "encrypt_landis_gyr_high_level_authentication",
        "class",
        {},
        "method",
    )
    def encrypt_landis_gyr_high_level_authentication(cls, password, seed):
        """Encrypt Landis+Gyr High level password."""
        crypted = bytearray(seed)
        for pos, digit in enumerate(password):
            if digit != ord("0"):
                value = (crypted[pos] + digit - ord("0")) & 0xFF
                if ord("9") < value < ord("A"):
                    value += 7
                if value > ord("F"):
                    value = ord("0") + value - ord("G")
                crypted[pos] = value
        return crypted

    encryptLandisGyrHighLevelAuthentication = _deprecated_method(
        encrypt_landis_gyr_high_level_authentication,
        "encryptLandisGyrHighLevelAuthentication",
        "encrypt_landis_gyr_high_level_authentication",
    )

    @classmethod
    @_canonical_api(
        "getServerAddress",
        "get_server_address",
        "class",
        {
            "logicalAddress": "logical_address",
            "physicalAddress": "physical_address",
            "addressSize": "address_size",
        },
        "method",
    )
    def get_server_address(cls, logical_address, physical_address, address_size=0):
        """Return the current server address value."""
        if address_size < 4 and physical_address < 0x80 and logical_address < 0x80:
            return logical_address << 7 | physical_address
        if physical_address < 0x4000 and logical_address < 0x4000:
            return logical_address << 14 | physical_address
        raise ValueError("Invalid logical or physical address.")

    getServerAddress = _deprecated_method(
        get_server_address, "getServerAddress", "get_server_address"
    )

    @_canonical_api("accessRequest", "access_request", "instance", {}, "method")
    def access_request(self, time, list_):
        """Execute the access request operation using the supplied protocol state."""
        bb = GXByteBuffer()
        _GXCommon.set_object_count(len(list_), bb)
        for it in list_:
            _api_value(bb, "set_uint8", "setUInt8")(it.command)
            _api_value(bb, "set_uint16", "setUInt16")(
                _api_value(it.target, "object_type", "objectType")
            )
            bb.set(
                _GXCommon.logical_name_to_bytes(
                    _api_value(it.target, "logical_name", "logicalName")
                )
            )
            _api_value(bb, "set_uint8", "setUInt8")(it.index)
        _GXCommon.set_object_count(len(list_), bb)
        for it in list_:
            if it.command == AccessServiceCommandType.GET:
                _api_value(bb, "set_uint8", "setUInt8")(0)
            elif it.command in (
                AccessServiceCommandType.SET,
                AccessServiceCommandType.ACTION,
            ):
                value = _api_value((it.target), "get_value", "getValue")(
                    self.settings, ValueEventArgs(it.target, it.index, 0, None)
                )
                type_ = _api_value(it.target, "get_data_type", "getDataType")(it.index)
                if type_ == DataType.NONE:
                    raise Exception(
                        "Invalid parameter. In python value type must give."
                    )
                _GXCommon.set_data(self.settings, bb, type_, value)
            else:
                raise ValueError("Invalid command.")

        p = GXDLMSLNParameters(
            self.settings, 0, Command.ACCESS_REQUEST, 0xFF, None, bb, 0xFF
        )
        if time:
            p.time = GXDateTime(time)
        return GXDLMS.get_ln_messages(p)

    accessRequest = _deprecated_method(
        access_request, "accessRequest", "access_request"
    )

    @_canonical_api(
        "parseAccessResponse", "parse_access_response", "instance", {}, "method"
    )
    def parse_access_response(self, list_, data):
        """Execute the parse access response operation using the supplied protocol state."""
        info = _GXDataInfo()
        cnt = _GXCommon.get_object_count(data)
        if len(list_) != cnt:
            raise ValueError("List size and values size do not match.")
        for it in list_:
            info.clear()
            it.value = _GXCommon.get_data(self.settings, data, info)
        cnt = _GXCommon.get_object_count(data)
        if len(list_) != cnt:
            raise ValueError("List size and values size do not match.")
        for it in list_:
            # Get access type.
            _api_value(data, "get_uint8", "getUInt8")()
            # Get status.
            it.error = ErrorCode(_api_value(data, "get_uint8", "getUInt8")())
            if it.command == AccessServiceCommandType.GET and it.error == ErrorCode.OK:
                self.update_value(it.target, it.index, it.value)

    parseAccessResponse = _deprecated_method(
        parse_access_response, "parseAccessResponse", "parse_access_response"
    )

    @classmethod
    @_canonical_api(
        "getInitialConformance",
        "get_initial_conformance",
        "class",
        {"useLogicalNameReferencing": "use_logical_name_referencing"},
        "method",
    )
    def get_initial_conformance(cls, use_logical_name_referencing):
        """Return the current initial conformance value."""
        return GXDLMSSettings.get_initial_conformance(use_logical_name_referencing)

    getInitialConformance = _deprecated_method(
        get_initial_conformance, "getInitialConformance", "get_initial_conformance"
    )

    @_canonical_api("parseReport", "parse_report", "instance", {}, "method")
    def parse_report(self, reply, list_):
        """Execute the parse report operation using the supplied protocol state."""
        if reply.command == Command.EVENT_NOTIFICATION:
            GXDLMSLNCommandHandler.handle_event_notification(
                self.settings, reply, list_
            )
            return None
        if reply.command == Command.INFORMATION_REPORT:
            GXDLMSSNCommandHandler.handle_information_report(
                self.settings, reply, list_
            )
            return None
        if reply.command == Command.DATA_NOTIFICATION:
            return reply.value
        raise ValueError("Invalid command. " + reply.command)

    parseReport = _deprecated_method(parse_report, "parseReport", "parse_report")

    @_canonical_api("parsePushObjects", "parse_push_objects", "instance", {}, "method")
    def parse_push_objects(self, data):
        """Execute the parse push objects operation using the supplied protocol state."""
        objects = []
        if data:
            c = GXDLMSConverter(self.standard)
            for it in data:
                tmp = it
                classID = tmp[0]
                if classID > 0:
                    comp = None
                    comp = _api_value(self.objects, "find_by_ln", "findByLN")(
                        classID, _GXCommon.to_logical_name(tmp[1])
                    )
                    if comp is None:
                        comp = GXDLMSClient.__createDLMSObject(
                            classID, 0, 0, tmp[1], None, 2
                        )
                        self.settings.objects.append(comp)
                        _api_value(
                            c,
                            "update_obis_code_information",
                            "updateOBISCodeInformation",
                        )(comp)
                    if comp.__class__ != GXDLMSObject.__class__:
                        objects.append((comp, tmp[2]))
                    else:
                        print(
                            "Unknown object: "
                            + str(classID)
                            + " "
                            + _GXCommon.to_logical_name(tmp[1])
                        )
        return objects

    parsePushObjects = _deprecated_method(
        parse_push_objects, "parsePushObjects", "parse_push_objects"
    )

    @_canonical_api("getFrameSize", "get_frame_size", "instance", {}, "method")
    def get_frame_size(self, data):
        """Return the current frame size value."""
        if self.interface_type == InterfaceType.WRAPPER:
            if (
                data.available() < 8
                or _api_value(data, "get_uint16", "getUInt16")(data.position) != 1
            ):
                return 8 - data.available()
            return (
                8
                + _api_value(data, "get_uint16", "getUInt16")(data.position + 6)
                - data.available()
            )
        return 1

    getFrameSize = _deprecated_method(get_frame_size, "getFrameSize", "get_frame_size")

    @staticmethod
    def localize(lang_code):
        """Localize error messages."""
        _GXLocalizer.init(lang_code)

    auto_increase_invoke_id, autoIncreaseInvokeID = _migrated_attribute(
        "autoIncreaseInvokeID", "auto_increase_invoke_id"
    )
    initialize_challenge, initializeChallenge = _migrated_attribute(
        "initializeChallenge", "initialize_challenge"
    )
    initialize_max_info_rx, initializeMaxInfoRX = _migrated_attribute(
        "initializeMaxInfoRX", "initialize_max_info_rx"
    )
    initialize_max_info_tx, initializeMaxInfoTX = _migrated_attribute(
        "initializeMaxInfoTX", "initialize_max_info_tx"
    )
    initialize_pdu_size, initializePduSize = _migrated_attribute(
        "initializePduSize", "initialize_pdu_size"
    )
    initialize_window_size_rx, initializeWindowSizeRX = _migrated_attribute(
        "initializeWindowSizeRX", "initialize_window_size_rx"
    )
    initialize_window_size_tx, initializeWindowSizeTX = _migrated_attribute(
        "initializeWindowSizeTX", "initialize_window_size_tx"
    )
    is_authentication_required, isAuthenticationRequired = _migrated_attribute(
        "isAuthenticationRequired", "is_authentication_required"
    )
    manufacturer_id, manufacturerId = _migrated_attribute(
        "manufacturerId", "manufacturer_id"
    )
    obis_codes, obisCodes = _migrated_attribute("obisCodes", "obis_codes")
    throw_exceptions, throwExceptions = _migrated_attribute(
        "throwExceptions", "throw_exceptions"
    )
    use_protected_release, useProtectedRelease = _migrated_attribute(
        "useProtectedRelease", "use_protected_release"
    )
