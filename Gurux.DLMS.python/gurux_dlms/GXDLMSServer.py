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
"""Public protocol APIs for GXDLMSServer; obsolete spellings remain compatible."""

from abc import ABCMeta, abstractmethod
import datetime
from typing import Optional
import logging
from weakref import WeakKeyDictionary
from ._api_migration import (
    _canonical_api,
    _deprecated_method,
    _deprecated_property,
    _keyword_aliases,
    _migrated_attribute,
)

from .GXReplyData import GXReplyData
from .GXDLMSSettings import GXDLMSSettings
from .enums.Command import Command
from .GXDLMSLongTransaction import GXDLMSLongTransaction
from .ServiceError import ServiceError
from .enums.Service import Service
from .ConfirmedServiceError import ConfirmedServiceError
from .internal._GXCommon import _GXCommon
from .enums.InterfaceType import InterfaceType
from .GXDLMS import GXDLMS
from .GXDLMSSNCommandHandler import GXDLMSSNCommandHandler
from .ConnectionState import ConnectionState
from .GXDLMSLNParameters import GXDLMSLNParameters
from .GXDLMSSNParameters import GXDLMSSNParameters
from .GXByteBuffer import GXByteBuffer
from .enums.ErrorCode import ErrorCode
from .GXDLMSConfirmedServiceError import GXDLMSConfirmedServiceError
from .enums.RequestTypes import RequestTypes
from .enums.Authentication import Authentication
from ._HDLCInfo import _HDLCInfo
from .GXSecure import GXSecure
from ._GXAPDU import _GXAPDU
from .GXDLMSException import GXDLMSException
from .enums.AssociationResult import AssociationResult
from .objects.enums.AssociationStatus import AssociationStatus
from .enums.SourceDiagnostic import SourceDiagnostic
from .objects.enums.ApplicationContextName import ApplicationContextName
from .enums.ObjectType import ObjectType
from .ValueEventArgs import ValueEventArgs
from .enums.DataType import DataType
from .objects.GXDLMSAssociationLogicalName import GXDLMSAssociationLogicalName
from .objects.GXDLMSAssociationShortName import GXDLMSAssociationShortName
from .GXDateTime import GXDateTime
from .enums.Conformance import Conformance
from .objects.IGXDLMSBase import IGXDLMSBase
from .enums.Initiate import Initiate
from .enums.Security import Security
from .GXDLMSLNCommandHandler import GXDLMSLNCommandHandler
from .GXHdlcSettings import GXHdlcSettings


# pylint:disable=too-many-public-methods,too-many-instance-attributes,useless-object-inheritance
class GXDLMSServer(object):
    """Protocol state and operations for GXDLMSServer."""

    __metaclass__ = ABCMeta

    #
    # Constructor.
    # logicalNameReferencing: Is logical name referencing used.
    # interfaceType: Interface type.
    #
    @_keyword_aliases(
        {
            "logicalNameReferencing": "logical_name_referencing",
            "interfaceType": "interface_type",
        }
    )
    def __init__(self, logical_name_referencing, interface_type):
        """Initialize GXDLMSServer with the supplied configuration."""
        self.info = GXReplyData()
        # Received data.
        self.received_data = GXByteBuffer()
        self.last_hdlc_octet = None
        # Reply data.
        self.reply_data = GXByteBuffer()
        # Long get or read transaction information.
        self.transaction = None
        self._signed_blocks = None
        # Server settings.
        self.settings = GXDLMSSettings(True, self)
        # Is server initialized.
        self.initialized = False
        # When data was received last time.
        self.data_received = 0
        self.settings.set_use_logical_name_referencing(logical_name_referencing)
        self.settings.interface_type = interface_type

        self._execution_times = WeakKeyDictionary()
        self._last_connection_info = None
        self.hdlc = None
        self.wrapper = None
        self.reset()

    def run(self, now: datetime.datetime) -> Optional[datetime.timedelta]:
        """Run due server tasks synchronously at the given timezone-aware datetime.

        Schedules use UTC. Return the delay from now to the next task,
        or None if none is pending.
        Serialize calls with request handling. Callback exceptions propagate.
        """
        # pylint: disable=import-outside-toplevel
        from ._ServerScheduler import run

        return run(self, now)

    @_canonical_api("getItems", "get_items", "instance", {}, "method")
    def get_items(self):
        """Return the current items value."""
        return self.settings.objects

    getItems = _deprecated_method(get_items, "getItems", "get_items")

    # List of objects that meter supports.
    items = property(get_items)

    @_canonical_api("getGbtWindowSize", "get_gbt_window_size", "instance", {}, "method")
    def get_gbt_window_size(self):
        """Return the current gbt window size value."""
        return self.settings.gbt_window_size

    getGbtWindowSize = _deprecated_method(
        get_gbt_window_size, "getGbtWindowSize", "get_gbt_window_size"
    )

    @_canonical_api("setGbtWindowSize", "set_gbt_window_size", "instance", {}, "method")
    def set_gbt_window_size(self, value):
        """Update the configured gbt window size value."""
        self.settings.gbt_window_size = value

    setGbtWindowSize = _deprecated_method(
        set_gbt_window_size, "setGbtWindowSize", "set_gbt_window_size"
    )

    # GBT Window size.
    gbt_window_size = property(get_gbt_window_size, set_gbt_window_size)

    gbtWindowSize = _deprecated_property(
        gbt_window_size, "gbtWindowSize", "gbt_window_size"
    )

    @_canonical_api(
        "getPushClientAddress", "get_push_client_address", "instance", {}, "method"
    )
    def get_push_client_address(self):
        """Return the current push client address value."""
        return self.settings.push_client_address

    getPushClientAddress = _deprecated_method(
        get_push_client_address, "getPushClientAddress", "get_push_client_address"
    )

    @_canonical_api(
        "setPushClientAddress", "set_push_client_address", "instance", {}, "method"
    )
    def set_push_client_address(self, value):
        """Update the configured push client address value."""
        self.settings.push_client_address = value

    setPushClientAddress = _deprecated_method(
        set_push_client_address, "setPushClientAddress", "set_push_client_address"
    )

    # client address for push messages.
    push_client_address = property(get_push_client_address, set_push_client_address)

    pushClientAddress = _deprecated_property(
        push_client_address, "pushClientAddress", "push_client_address"
    )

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

    @_canonical_api(
        "getMaxReceivePDUSize", "get_max_receive_pdu_size", "instance", {}, "method"
    )
    def get_max_receive_pdu_size(self):
        """Return the current max receive pdusize value."""
        return self.settings.max_server_pdu_size

    getMaxReceivePDUSize = _deprecated_method(
        get_max_receive_pdu_size, "getMaxReceivePDUSize", "get_max_receive_pdu_size"
    )

    @_canonical_api(
        "setMaxReceivePDUSize", "set_max_receive_pdu_size", "instance", {}, "method"
    )
    def set_max_receive_pdu_size(self, value):
        """Update the configured max receive pdusize value."""
        if not 1 <= value <= 0xFFFF:
            raise ValueError("Invalid PDU size")
        self.settings.max_server_pdu_size = value
        self.settings.max_pdu_size = value

    setMaxReceivePDUSize = _deprecated_method(
        set_max_receive_pdu_size, "setMaxReceivePDUSize", "set_max_receive_pdu_size"
    )

    #
    # Retrieves the maximum size of received PDU.  PDU size tells maximum size
    # of PDU packet.  Value can be from 0 to 0xFFFF.  By default the value is
    # 0xFFFF.
    #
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
        return self.settings.get_use_logical_name_referencing()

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
        self.settings.set_use_logical_name_referencing(value)

    setUseLogicalNameReferencing = _deprecated_method(
        set_use_logical_name_referencing,
        "setUseLogicalNameReferencing",
        "set_use_logical_name_referencing",
    )

    #
    # Determines, whether Logical, or Short name, referencing is used.
    # Referencing depends on the device to communicate with.  Normally, a
    # device
    # supports only either Logical or Short name referencing.  The referencing
    # is defined by the device manufacturer.  If the referencing is wrong, the
    # SNMR message will fail.
    #
    # @see #getMaxReceivePDUSize
    # Is logical name referencing used.
    #
    use_logical_name_referencing = property(
        get_use_logical_name_referencing, set_use_logical_name_referencing
    )

    useLogicalNameReferencing = _deprecated_property(
        use_logical_name_referencing,
        "useLogicalNameReferencing",
        "use_logical_name_referencing",
    )

    @_canonical_api("getConformance", "get_conformance", "instance", {}, "method")
    def get_conformance(self):
        """Return the current conformance value."""
        return self.settings.proposed_conformance

    getConformance = _deprecated_method(
        get_conformance, "getConformance", "get_conformance"
    )

    @_canonical_api("setConformance", "set_conformance", "instance", {}, "method")
    def set_conformance(self, value):
        """Update the configured conformance value."""
        self.settings.proposed_conformance = value

    setConformance = _deprecated_method(
        set_conformance, "setConformance", "set_conformance"
    )

    #
    # What kind of services server is offering.
    #
    conformance = property(get_conformance, set_conformance)

    #
    # Check is data sent to this server.
    #
    # @param serverAddress
    #            Server address.
    # @param clientAddress
    #            Client address.
    # True, if data is sent to this server.
    #
    @_canonical_api(
        "isTarget",
        "is_target",
        "instance",
        {"serverAddress": "server_address", "clientAddress": "client_address"},
        "method",
    )
    @abstractmethod
    def is_target(self, server_address, client_address):
        """Check is data sent to this server. Server address. Client address. True, if data is sent to this server."""
        raise ValueError("isTarget is called.")

    isTarget = _deprecated_method(is_target, "isTarget", "is_target")

    #
    # Check whether the authentication and password are correct.
    #
    # @param authentication
    #            Authentication level.
    # @param password
    #            Password.
    # Source diagnostic.
    #
    @_canonical_api(
        "onValidateAuthentication",
        "on_validate_authentication",
        "instance",
        {},
        "method",
    )
    @abstractmethod
    def on_validate_authentication(self, authentication, password):
        """Check whether the authentication and password are correct. Authentication level. Password. Source diagnostic."""
        raise ValueError("isTarget is called.")

    onValidateAuthentication = _deprecated_method(
        on_validate_authentication,
        "onValidateAuthentication",
        "on_validate_authentication",
    )

    #
    # Get selected value(s).  This is called when example profile generic
    # request current value.
    #
    # @param args
    #            Value event arguments.
    #
    @_canonical_api("onPreGet", "on_pre_get", "instance", {}, "method")
    @abstractmethod
    def on_pre_get(self, args):
        """Get selected value(s).  This is called when example profile generic request current value. Value event arguments."""
        raise ValueError("isTarget is called.")

    onPreGet = _deprecated_method(on_pre_get, "onPreGet", "on_pre_get")

    #
    # Get selected value(s).  This is called when example profile generic
    # request current value.
    #
    # @param args
    #            Value event arguments.
    #
    @_canonical_api("onPostGet", "on_post_get", "instance", {}, "method")
    @abstractmethod
    def on_post_get(self, args):
        """Get selected value(s).  This is called when example profile generic request current value. Value event arguments."""
        raise ValueError("isTarget is called.")

    onPostGet = _deprecated_method(on_post_get, "onPostGet", "on_post_get")

    #
    # Find object.
    #
    # @param objectType
    #            Object type.
    # @param sn
    #            Short Name.  In Logical name referencing this is not used.
    # @param ln
    #            Logical Name.  In Short Name referencing this is not used.
    # Found object or null if object is not found.
    #
    @_canonical_api(
        "onFindObject",
        "on_find_object",
        "instance",
        {"objectType": "object_type"},
        "method",
    )
    @abstractmethod
    def on_find_object(self, object_type, sn, ln):
        """Find object. Object type. Short Name.  In Logical name referencing this is not used. Logical Name.  In Short Name referencing this is not used. Found object or null if object is not found."""
        raise ValueError("isTarget is called.")

    onFindObject = _deprecated_method(on_find_object, "onFindObject", "on_find_object")

    #
    # Called before read is executed.
    #
    # @param args
    #            Handled read requests.
    #
    @_canonical_api("onPreRead", "on_pre_read", "instance", {}, "method")
    @abstractmethod
    def on_pre_read(self, args):
        """Called before read is executed. Handled read requests."""
        raise ValueError("isTarget is called.")

    onPreRead = _deprecated_method(on_pre_read, "onPreRead", "on_pre_read")

    #
    # Called after read is executed.
    #
    # @param args
    #            Handled read requests.
    #
    @_canonical_api("onPostRead", "on_post_read", "instance", {}, "method")
    @abstractmethod
    def on_post_read(self, args):
        """Called after read is executed. Handled read requests."""
        raise ValueError("isTarget is called.")

    onPostRead = _deprecated_method(on_post_read, "onPostRead", "on_post_read")

    #
    # Called before write is executed..
    #
    # @param args
    #            Handled write requests.
    #
    @_canonical_api("onPreWrite", "on_pre_write", "instance", {}, "method")
    @abstractmethod
    def on_pre_write(self, args):
        """Called before write is executed.. Handled write requests."""
        raise ValueError("isTarget is called.")

    onPreWrite = _deprecated_method(on_pre_write, "onPreWrite", "on_pre_write")

    #
    # Called after write is executed.
    #
    # @param args
    #            Handled write requests.
    #
    @_canonical_api("onPostWrite", "on_post_write", "instance", {}, "method")
    @abstractmethod
    def on_post_write(self, args):
        """Called after write is executed. Handled write requests."""
        raise ValueError("isTarget is called.")

    onPostWrite = _deprecated_method(on_post_write, "onPostWrite", "on_post_write")

    #
    # Accepted connection is made for the server.  All initialization is done
    # here.
    #
    # @param connectionInfo
    #            Connection info.
    #
    @_canonical_api(
        "onConnected",
        "on_connected",
        "instance",
        {"connectionInfo": "connection_info"},
        "method",
    )
    @abstractmethod
    def on_connected(self, connection_info):
        """Accepted connection is made for the server.  All initialization is done here. Connection info."""
        raise ValueError("isTarget is called.")

    onConnected = _deprecated_method(on_connected, "onConnected", "on_connected")

    #
    # Client has try to made invalid connection.  Password is incorrect.
    #
    # @param connectionInfo
    #            Connection info.
    #
    @_canonical_api(
        "onInvalidConnection",
        "on_invalid_connection",
        "instance",
        {"connectionInfo": "connection_info"},
        "method",
    )
    @abstractmethod
    def on_invalid_connection(self, connection_info):
        """Client has try to made invalid connection.  Password is incorrect. Connection info."""
        raise ValueError("isTarget is called.")

    onInvalidConnection = _deprecated_method(
        on_invalid_connection, "onInvalidConnection", "on_invalid_connection"
    )

    #
    # Server has close the connection.  All clean up is made here.
    #
    # @param connectionInfo
    #            Connection info.
    #
    @_canonical_api(
        "onDisconnected",
        "on_disconnected",
        "instance",
        {"connectionInfo": "connection_info"},
        "method",
    )
    @abstractmethod
    def on_disconnected(self, connection_info):
        """Server has close the connection.  All clean up is made here. Connection info."""
        raise ValueError("isTarget is called.")

    onDisconnected = _deprecated_method(
        on_disconnected, "onDisconnected", "on_disconnected"
    )

    #
    # Get attribute access mode.
    #
    # @param arg
    #            Value event argument.
    # Access mode.
    #
    @_canonical_api(
        "onGetAttributeAccess", "on_get_attribute_access", "instance", {}, "method"
    )
    @abstractmethod
    def on_get_attribute_access(self, arg):
        """Get attribute access mode. Value event argument. Access mode."""
        raise ValueError("isTarget is called.")

    onGetAttributeAccess = _deprecated_method(
        on_get_attribute_access, "onGetAttributeAccess", "on_get_attribute_access"
    )

    #
    # Get method access mode.
    #
    # @param arg
    #            Value event argument.
    # Method access mode.
    #
    @_canonical_api(
        "onGetMethodAccess", "on_get_method_access", "instance", {}, "method"
    )
    @abstractmethod
    def on_get_method_access(self, arg):
        """Get method access mode. Value event argument. Method access mode."""
        raise ValueError("onGetMethodAccess is called.")

    onGetMethodAccess = _deprecated_method(
        on_get_method_access, "onGetMethodAccess", "on_get_method_access"
    )

    #
    # Called before action is executed.
    #
    # @param args
    #            Handled action requests.
    #
    @_canonical_api("onPreAction", "on_pre_action", "instance", {}, "method")
    @abstractmethod
    def on_pre_action(self, args):
        """Called before action is executed. Handled action requests."""
        raise ValueError("onPreAction is called.")

    onPreAction = _deprecated_method(on_pre_action, "onPreAction", "on_pre_action")

    #
    # Called after action is executed.
    #
    # @param args
    #            Handled action requests.
    #
    @_canonical_api("onPostAction", "on_post_action", "instance", {}, "method")
    @abstractmethod
    def on_post_action(self, args):
        """Called after action is executed. Handled action requests."""
        raise ValueError("onPostAction is called.")

    onPostAction = _deprecated_method(on_post_action, "onPostAction", "on_post_action")

    #
    # Add value of COSEM object to byte buffer.  AddData method can be used
    # with
    # GetDataNotificationMessage -method.  DLMS specification do not specify
    # the
    # structure of Data-Notification body.  So each manufacture can sent
    # different data.
    #
    # @param obj
    #            COSEM object.
    # @param index
    #            Attribute index.
    # @param buff
    #            Byte buffer.
    #
    @_canonical_api("addData", "add_data", "instance", {}, "method")
    def add_data(self, obj, index, buff):
        """Add value of COSEM object to byte buffer.  AddData method can be used with GetDataNotificationMessage -method.  DLMS specification do not specify the structure of Data-Notification body.  So each manufacture can sent different data. COSEM object. Attribute index. Byte buffer."""
        dt = None
        e = ValueEventArgs(self.settings, obj, index, 0, None)
        value = obj.get_value(self.settings, e)
        dt = obj.get_data_type(index)
        if dt == DataType.NONE and value:
            dt = _GXCommon.get_dlms_data_type(value)
        _GXCommon.set_data(self.settings, buff, dt, value)

    addData = _deprecated_method(add_data, "addData", "add_data")

    #
    # Generates data notification message.
    #
    # @param time
    #            Date time.  Set Date(0) if not added.
    # @param data
    #            Notification body.
    # Generated data notification message(s).
    #
    @_canonical_api(
        "generateDataNotificationMessages",
        "generate_data_notification_messages",
        "instance",
        {},
        "method",
    )
    def generate_data_notification_messages(self, time, data):
        """Generates data notification message. Date time.  Set Date(0) if not added. Notification body. Generated data notification message(s)."""
        if self.use_logical_name_referencing:
            p = GXDLMSLNParameters(
                self.settings, 0, Command.DATA_NOTIFICATION, 0, None, data, 0xFF
            )
            if time is None:
                p.time = None
            else:
                p.time = GXDateTime(time)
            reply = GXDLMS.get_ln_messages(p)
        else:
            p2 = GXDLMSSNParameters(
                self.settings, Command.DATA_NOTIFICATION, 1, 0, data, None
            )
            reply = GXDLMS.get_sn_messages(p2)
        if (
            self.settings.negotiated_conformance & Conformance.GENERAL_BLOCK_TRANSFER
        ) == 0 and len(reply) != 1:
            raise ValueError("Data is not fit to one PDU. Use general block transfer.")
        return reply

    generateDataNotificationMessages = _deprecated_method(
        generate_data_notification_messages,
        "generateDataNotificationMessages",
        "generate_data_notification_messages",
    )

    @_canonical_api(
        "generatePushSetupMessages",
        "generate_push_setup_messages",
        "instance",
        {},
        "method",
    )
    def generate_push_setup_messages(self, date, push):
        """Execute the generate push setup messages operation using the supplied protocol state."""
        if push is None:
            raise ValueError("push")
        buff = GXByteBuffer()
        buff.set_uint8(DataType.STRUCTURE)
        _GXCommon.set_object_count(len(push.push_object_list), buff)
        for k, v in push.push_object_list:
            self.add_data(k, v.attribute_index, buff)
        if push.version >= 2 and push.push_operation_method == 2:
            # pylint: disable-next=protected-access
            return push._confirmed_frames(self.settings, date, buff.array())
        # pylint: disable=import-outside-toplevel
        from .enums.ServiceClass import ServiceClass

        previous = self.settings.service_class
        try:
            self.settings.service_class = ServiceClass.UN_CONFIRMED
            return self.generate_data_notification_messages(date, buff)
        finally:
            self.settings.service_class = previous

    def retry_push(self, push, timeout_seconds):
        """Poll from the original transport loop and send any returned frames."""
        # pylint: disable-next=protected-access
        return push._confirmed_frames(self.settings, timeout=timeout_seconds)

    generatePushSetupMessages = _deprecated_method(
        generate_push_setup_messages,
        "generatePushSetupMessages",
        "generate_push_setup_messages",
    )

    @_canonical_api(
        "getStoCChallenge", "get_server_to_client_challenge", "instance", {}, "method"
    )
    def get_server_to_client_challenge(self):
        """Return the current server-to-client challenge value."""
        return self.settings.server_to_client_challenge

    getStoCChallenge = _deprecated_method(
        get_server_to_client_challenge,
        "getStoCChallenge",
        "get_server_to_client_challenge",
    )
    get_sto_c_challenge = _deprecated_method(
        get_server_to_client_challenge,
        "get_sto_c_challenge",
        "get_server_to_client_challenge",
    )

    @_canonical_api(
        "setStoCChallenge", "set_server_to_client_challenge", "instance", {}, "method"
    )
    def set_server_to_client_challenge(self, value):
        """Update the configured server-to-client challenge value."""
        self.settings.use_custom_challenge = value is not None
        self.settings.server_to_client_challenge = value

    setStoCChallenge = _deprecated_method(
        set_server_to_client_challenge,
        "setStoCChallenge",
        "set_server_to_client_challenge",
    )
    set_sto_c_challenge = _deprecated_method(
        set_server_to_client_challenge,
        "set_sto_c_challenge",
        "set_server_to_client_challenge",
    )

    #
    # Server to Client custom challenge.  This is for debugging
    #      purposes.  Reset
    # custom challenge settings StoCChallenge to null.
    # @param value Server to Client challenge.
    #
    server_to_client_challenge = property(
        get_server_to_client_challenge, set_server_to_client_challenge
    )

    stoCChallenge = _deprecated_property(
        server_to_client_challenge, "stoCChallenge", "server_to_client_challenge"
    )
    sto_c_challenge = _deprecated_property(
        server_to_client_challenge, "sto_c_challenge", "server_to_client_challenge"
    )

    #
    # Interface type.
    #
    @_canonical_api("getInterfaceType", "get_interface_type", "instance", {}, "method")
    def get_interface_type(self):
        """Return the current interface type value."""
        return self.settings.interface_type

    getInterfaceType = _deprecated_method(
        get_interface_type, "getInterfaceType", "get_interface_type"
    )

    @_canonical_api(
        "getStartingPacketIndex", "get_starting_packet_index", "instance", {}, "method"
    )
    def get_starting_packet_index(self):
        """Return the current starting packet index value."""
        return self.settings.block_index

    getStartingPacketIndex = _deprecated_method(
        get_starting_packet_index, "getStartingPacketIndex", "get_starting_packet_index"
    )

    @_canonical_api(
        "setStartingPacketIndex", "set_starting_packet_index", "instance", {}, "method"
    )
    def set_starting_packet_index(self, value):
        """Update the configured starting packet index value."""
        self.settings.block_index = value

    setStartingPacketIndex = _deprecated_method(
        set_starting_packet_index, "setStartingPacketIndex", "set_starting_packet_index"
    )

    #
    # Set starting packet index.  Default is One based, but some meters
    #      use Zero
    # based value.  Usually this is not used.
    # @param value Zero based starting index.
    #
    starting_packet_index = property(
        get_starting_packet_index, set_starting_packet_index
    )

    startingPacketIndex = _deprecated_property(
        starting_packet_index, "startingPacketIndex", "starting_packet_index"
    )

    @_canonical_api("getInvokeID", "get_invoke_id", "instance", {}, "method")
    def get_invoke_id(self):
        """Return the current invoke id value."""
        return self.settings.invoke_id

    getInvokeID = _deprecated_method(get_invoke_id, "getInvokeID", "get_invoke_id")

    @_canonical_api("setInvokeID", "set_invoke_id", "instance", {}, "method")
    def set_invoke_id(self, value):
        """Update the configured invoke id value."""
        self.settings.invoke_id_legacy = value

    setInvokeID = _deprecated_method(set_invoke_id, "setInvokeID", "set_invoke_id")

    # Invoke ID.
    invoke_id = property(get_invoke_id, set_invoke_id)

    invokeID = _deprecated_property(invoke_id, "invokeID", "invoke_id")

    @_canonical_api("getServiceClass", "get_service_class", "instance", {}, "method")
    def get_service_class(self):
        """Return the current service class value."""
        return self.settings.service_class

    getServiceClass = _deprecated_method(
        get_service_class, "getServiceClass", "get_service_class"
    )

    @_canonical_api("setServiceClass", "set_service_class", "instance", {}, "method")
    def set_service_class(self, value):
        """Update the configured service class value."""
        self.settings.service_class = value

    setServiceClass = _deprecated_method(
        set_service_class, "setServiceClass", "set_service_class"
    )

    # Used service class.
    service_class = property(get_service_class, set_service_class)

    serviceClass = _deprecated_property(service_class, "serviceClass", "service_class")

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

    # Used priority.
    priority = property(get_priority, set_priority)

    #
    # Initialize server.  This must call after server objects are set.
    #
    def initialize(self):
        """Prepare the configured protocol state for subsequent requests."""
        associationObject = None
        self.initialized = True
        pos = 0
        while pos != len(self.settings.objects):
            it = self.settings.objects[pos]
            if not it.logical_name:
                raise ValueError("Invalid Logical Name.")
            it.start = self
            if (
                isinstance(it, (GXDLMSAssociationShortName,))
                and not self.use_logical_name_referencing
            ):
                if len(it.object_list) == 0:
                    it.object_list.append(self.items)
                associationObject = it
            elif (
                isinstance(it, (GXDLMSAssociationLogicalName,))
                and self.use_logical_name_referencing
            ):
                ln = it
                if len(ln.object_list) == 0:
                    ln.object_list.append(self.items)
                associationObject = it
                ln.x_dlms_context_info.max_receive_pdu_size = (
                    self.settings.max_server_pdu_size
                )
                ln.x_dlms_context_info.max_send_pdu_size = (
                    self.settings.max_server_pdu_size
                )
            elif not isinstance(it, IGXDLMSBase):
                self.settings.objects.remove(pos)
                pos -= 1
            pos += 1
        if not associationObject:
            if self.use_logical_name_referencing:
                it = GXDLMSAssociationLogicalName()
                it.x_dlms_context_info.max_receive_pdu_size = (
                    self.settings.max_server_pdu_size
                )
                it.x_dlms_context_info.max_send_pdu_size = (
                    self.settings.max_server_pdu_size
                )
                self.items.append(it)
                it.object_list.append(self.items)
            else:
                it2 = GXDLMSAssociationShortName()
                self.items.append(it2)
                it2.object_list.append(self.items)
        if not self.use_logical_name_referencing:
            self.update_short_names(False)

    @_canonical_api("updateShortNames", "update_short_names", "instance", {}, "method")
    def update_short_names(self, force):
        """Execute the update short names operation using the supplied protocol state."""
        sn = 0xA0
        offset = [0]
        count = [0]
        for it in self.settings.objects:
            if not isinstance(
                it, (GXDLMSAssociationShortName, GXDLMSAssociationLogicalName)
            ):
                if force or it.short_name == 0:
                    it.setShortName(sn)
                    GXDLMS.get_action_info(it.object_type, offset, count)
                    if count[0] != 0:
                        sn += offset[0] + (8 * count[0])
                    else:
                        sn += 8 * it.get_attribute_count()
                else:
                    sn = it.short_name

    updateShortNames = _deprecated_method(
        update_short_names, "updateShortNames", "update_short_names"
    )

    @_canonical_api(
        "handleAarqRequest",
        "handle_aarq_request",
        "instance",
        {"connectionInfo": "connection_info"},
        "method",
    )
    def handle_aarq_request(self, data, connection_info):
        # pylint: disable=too-many-nested-blocks
        """Execute the handle aarq request operation using the supplied protocol state."""
        result = AssociationResult.ACCEPTED
        error = None
        self.settings.set_client_to_server_challenge(None)
        if self.settings.cipher:
            self.settings.cipher.set_dedicated_key(None)
        if self.settings.interface_type == InterfaceType.WRAPPER:
            self.reset(True)
        diagnostic = SourceDiagnostic.NO_REASON_GIVEN
        try:
            diagnostic = _GXAPDU.parse_pdu(
                self.settings, self.settings.cipher, data, None
            )
            self.settings.dlms_version = min(self.settings.dlms_version, 6)
            if self.settings.negotiated_conformance == Conformance.NONE:
                result = AssociationResult.PERMANENT_REJECTED
                diagnostic = SourceDiagnostic.NO_REASON_GIVEN
                error = GXByteBuffer()
                error.set_uint8(0xE)
                error.set_uint8(ConfirmedServiceError.INITIATE_ERROR)
                error.set_uint8(ServiceError.INITIATE)
                error.set_uint8(Initiate.INCOMPATIBLE_CONFORMANCE)
            elif self.settings.max_pdu_size < 64:
                result = AssociationResult.PERMANENT_REJECTED
                diagnostic = SourceDiagnostic.NO_REASON_GIVEN
                error = GXByteBuffer()
                error.set_uint8(0xE)
                error.set_uint8(ConfirmedServiceError.INITIATE_ERROR)
                error.set_uint8(ServiceError.INITIATE)
                error.set_uint8(Initiate.PDU_SIZE_TOO_SHORT)
            elif self.settings.dlms_version < 6:
                self.settings.dlms_version = 6
                result = AssociationResult.PERMANENT_REJECTED
                diagnostic = SourceDiagnostic.NO_REASON_GIVEN
                error = GXByteBuffer()
                error.set_uint8(0xE)
                error.set_uint8(ConfirmedServiceError.INITIATE_ERROR)
                error.set_uint8(ServiceError.INITIATE)
                error.set_uint8(Initiate.DLMS_VERSION_TOO_LOW)
            elif diagnostic != SourceDiagnostic.NONE:
                result = AssociationResult.PERMANENT_REJECTED
                diagnostic = SourceDiagnostic.NOT_SUPPORTED
                self.on_invalid_connection(connection_info)
            else:
                diagnostic = self.on_validate_authentication(
                    self.settings.authentication, self.settings.password
                )
                if diagnostic != SourceDiagnostic.NONE:
                    result = AssociationResult.PERMANENT_REJECTED
                elif self.settings.authentication > Authentication.LOW:
                    result = AssociationResult.ACCEPTED
                    diagnostic = SourceDiagnostic.AUTHENTICATION_REQUIRED
                    if self.use_logical_name_referencing:
                        ln = self.items.find_by_ln(
                            ObjectType.ASSOCIATION_LOGICAL_NAME, "0.0.40.0.0.255"
                        )
                        if ln:
                            if (
                                self.settings.cipher is None
                                or self.settings.cipher.security == Security.NONE
                            ):
                                ln.application_context_name.context_id = (
                                    ApplicationContextName.LOGICAL_NAME
                                )
                            else:
                                ln.application_context_name.context_id = (
                                    ApplicationContextName.LOGICAL_NAME_WITH_CIPHERING
                                )
                            ln.authentication_mechanism_name.mechanism_id = (
                                self.settings.authentication
                            )
                            ln.association_status = (
                                AssociationStatus.ASSOCIATION_PENDING
                            )
                else:
                    if self.use_logical_name_referencing:
                        ln = self.items.find_by_ln(
                            ObjectType.ASSOCIATION_LOGICAL_NAME, "0.0.40.0.0.255"
                        )
                        if ln:
                            if (
                                self.settings.cipher is None
                                or self.settings.cipher.security == Security.NONE
                            ):
                                ln.application_context_name.context_id = (
                                    ApplicationContextName.LOGICAL_NAME
                                )
                            else:
                                ln.application_context_name.context_id = (
                                    ApplicationContextName.LOGICAL_NAME_WITH_CIPHERING
                                )
                            ln.authentication_mechanism_name.mechanism_id = (
                                self.settings.authentication
                            )
                            ln.association_status = AssociationStatus.ASSOCIATED
                    self.settings.connected = (
                        self.settings.connected | ConnectionState.DLMS
                    )
        except GXDLMSConfirmedServiceError as e:
            result = AssociationResult.PERMANENT_REJECTED
            diagnostic = SourceDiagnostic.NO_REASON_GIVEN
            error = GXByteBuffer()
            error.set_uint8(0xE)
            error.set_uint8(e.confirmed_service_error)
            error.set_uint8(e.service_error)
            error.set_uint8(e.service_error_value)
        except GXDLMSException as e:
            result = e.result
            diagnostic = e.diagnostic
        if self.settings.interface_type in (
            InterfaceType.HDLC,
            InterfaceType.HDLC_WITH_MODE_E,
        ):
            self.reply_data.set(_GXCommon.LLC_REPLY_BYTES)
        if self.settings.authentication > Authentication.LOW:
            self.settings.set_server_to_client_challenge(GXSecure.generate_challenge())
        _GXAPDU.generate_aare(
            self.settings,
            self.reply_data,
            result,
            diagnostic,
            self.settings.cipher,
            error,
            None,
        )

    handleAarqRequest = _deprecated_method(
        handle_aarq_request, "handleAarqRequest", "handle_aarq_request"
    )

    @_canonical_api(
        "handleReleaseRequest", "handle_release_request", "instance", {}, "method"
    )
    def handle_release_request(self, data):
        # pylint: disable=unused-argument
        """Execute the handle release request operation using the supplied protocol state."""
        if self.settings.interface_type in (
            InterfaceType.HDLC,
            InterfaceType.HDLC_WITH_MODE_E,
        ):
            self.reply_data.set(_GXCommon.LLC_REPLY_BYTES)
        tmp = _GXAPDU.get_user_information(self.settings, self.settings.cipher)
        user = GXByteBuffer()
        user.set_uint8(4)
        _GXCommon.set_object_count(len(tmp), user)
        user.set(tmp)
        content = GXByteBuffer(bytearray([0x80, 1, 0, 0xBE]))
        _GXCommon.set_object_count(user.size, content)
        content.set(user)
        self.reply_data.set_uint8(0x63)
        _GXCommon.set_object_count(content.size, self.reply_data)
        self.reply_data.set(content)

    handleReleaseRequest = _deprecated_method(
        handle_release_request, "handleReleaseRequest", "handle_release_request"
    )

    @_canonical_api(
        "handleSnrmRequest", "handle_snrm_request", "instance", {}, "method"
    )
    def handle_snrm_request(self, data):
        """Execute the handle snrm request operation using the supplied protocol state."""
        if self.hdlc:
            self.settings.hdlc.max_info_tx = 128
            self.settings.hdlc.max_info_rx = 128
            self.settings.hdlc.window_size_tx = 1
            self.settings.hdlc.window_size_rx = 1
        else:
            self.settings.hdlc.max_info_rx = GXHdlcSettings.DEFAULT_MAX_INFO_RX
            self.settings.hdlc.max_info_tx = GXHdlcSettings.DEFAULT_MAX_INFO_TX
            self.settings.hdlc.window_size_rx = GXHdlcSettings.DEFAULT_WINDOWS_SIZE_RX
            self.settings.hdlc.window_size_tx = GXHdlcSettings.DEFAULT_WINDOWS_SIZE_TX
        GXDLMS.parse_snrm_ua_response(data, self.settings.hdlc)
        self.reset(True)
        self.reply_data.set_uint8(0x81)
        self.reply_data.set_uint8(0x80)
        self.reply_data.set_uint8(0)
        if self.hdlc:
            hdlc = self.settings.hdlc
            hdlc.max_info_tx = min(
                hdlc.max_info_tx, self.hdlc.maximum_info_length_receive
            )
            hdlc.max_info_rx = min(
                hdlc.max_info_rx, self.hdlc.maximum_info_length_transmit
            )
            hdlc.window_size_tx = min(
                hdlc.window_size_tx, self.hdlc.window_size_receive
            )
            hdlc.window_size_rx = min(
                hdlc.window_size_rx, self.hdlc.window_size_transmit
            )
        self.reply_data.set_uint8(_HDLCInfo.MAX_INFO_TX)
        GXDLMS.append_hdlc_parameter(self.reply_data, self.settings.hdlc.max_info_tx)
        self.reply_data.set_uint8(_HDLCInfo.MAX_INFO_RX)
        GXDLMS.append_hdlc_parameter(self.reply_data, self.settings.hdlc.max_info_rx)
        self.reply_data.set_uint8(_HDLCInfo.WINDOW_SIZE_TX)
        self.reply_data.set_uint8(4)
        self.reply_data.set_uint32(self.settings.hdlc.window_size_tx)
        self.reply_data.set_uint8(_HDLCInfo.WINDOW_SIZE_RX)
        self.reply_data.set_uint8(4)
        self.reply_data.set_uint32(self.settings.hdlc.window_size_rx)
        self.reply_data.set_uint8(len(self.reply_data) - 3, 2)
        self.settings.connected = ConnectionState.HDLC

    handleSnrmRequest = _deprecated_method(
        handle_snrm_request, "handleSnrmRequest", "handle_snrm_request"
    )

    @_canonical_api(
        "generateDisconnectRequest",
        "generate_disconnect_request",
        "instance",
        {},
        "method",
    )
    def generate_disconnect_request(self):
        """Execute the generate disconnect request operation using the supplied protocol state."""
        self.reply_data.set_uint8(0x81)
        self.reply_data.set_uint8(0x80)
        self.reply_data.set_uint8(0)
        self.reply_data.set_uint8(_HDLCInfo.MAX_INFO_TX)
        self.reply_data.set_uint8(1)
        self.reply_data.set_uint8(self.settings.hdlc.max_info_tx)
        self.reply_data.set_uint8(_HDLCInfo.MAX_INFO_RX)
        self.reply_data.set_uint8(1)
        self.reply_data.set_uint8(self.settings.hdlc.max_info_rx)
        self.reply_data.set_uint8(_HDLCInfo.WINDOW_SIZE_TX)
        self.reply_data.set_uint8(4)
        self.reply_data.set_uint32(self.settings.hdlc.window_size_tx)
        self.reply_data.set_uint8(_HDLCInfo.WINDOW_SIZE_RX)
        self.reply_data.set_uint8(4)
        self.reply_data.set_uint32(self.settings.hdlc.window_size_rx)
        self.reply_data.set_uint8(len(self.reply_data) - 3, 2)

    generateDisconnectRequest = _deprecated_method(
        generate_disconnect_request,
        "generateDisconnectRequest",
        "generate_disconnect_request",
    )

    def reset(self, connect=False):
        """Reset the object locally or construct its reset request, as supported by this class."""
        if not connect:
            self.info.clear()
            self.settings.server_address = 0
            self.settings.client_address = 0
        self.settings.protocol_version = None
        self.settings.client_to_server_challenge = None
        self.settings.server_to_client_challenge = None
        self.received_data.clear()
        self.transaction = None
        self._signed_blocks = None
        self.settings.count = 0
        self.settings.index = 0
        self.settings.connected = ConnectionState.NONE
        self.reply_data.clear()
        self.settings.authentication = Authentication.NONE
        if self.settings.cipher:
            self.settings.cipher.reset()

    def reset_0(self):
        self.reset(False)

    def report_exception_response(self, service=2):
        data = GXByteBuffer()
        if self.settings.interface_type in (
            InterfaceType.HDLC,
            InterfaceType.HDLC_WITH_MODE_E,
        ):
            data.set(_GXCommon.LLC_REPLY_BYTES)
        data.set(bytearray([0xD8, 1, service]))
        if self.settings.interface_type == InterfaceType.WRAPPER:
            return GXDLMS.get_wrapper_frame(self.settings, Command.NONE, data)
        return GXDLMS.get_hdlc_frame(self.settings, 0, data)

    @_canonical_api("handleRequest", "handle_request", "instance", {}, "method")
    def handle_request(self, sr):
        # pylint: disable=too-many-return-statements,broad-except
        """Handles client request.

        buff: Received data from the client.
        Returns Response to the request. Response is null if request packet is not complete.
        """
        if not sr.is_streaming() and not sr.data:
            return
        if not self.initialized:
            raise ValueError("Server not Initialized.")
        self._last_connection_info = sr.connection_info
        is_hdlc = self.settings.interface_type in (
            InterfaceType.HDLC,
            InterfaceType.HDLC_WITH_MODE_E,
        )
        now = datetime.datetime.now()
        if is_hdlc:
            previous = self.last_hdlc_octet
            if (
                previous
                and (now - previous).total_seconds() > 0.5
                and self.received_data.size
            ):
                self.received_data.clear()
                self.info.clear()
            self.last_hdlc_octet = now
            if (
                self.data_received
                and self.hdlc
                and self.hdlc.inactivity_timeout
                and (now - self.data_received).total_seconds()
                >= self.hdlc.inactivity_timeout
            ):
                self.reset(True)
                self.settings.reset_frame_sequence()
                self.data_received = 0
        try:
            if not sr.is_streaming():
                self.received_data.set(sr.data)
                first = (
                    self.settings.server_address == 0
                    and self.settings.client_address == 0
                )
                try:
                    GXDLMS.get_data(self.settings, self.received_data, self.info, None)
                except Exception:
                    self.data_received = datetime.datetime.now()
                    self.received_data.size = 0
                    sr.reply = self.report_exception_response(5)
                    self.info.clear()
                    return
                if not self.info.complete:
                    return
                self.received_data.clear()
                if self.info.command == Command.DISCONNECT_REQUEST and (
                    self.settings.connected == ConnectionState.NONE
                ):
                    sr.reply = GXDLMS.get_hdlc_frame(
                        self.settings, Command.DISCONNECT_MODE, self.reply_data
                    )
                    self.info.clear()
                    return
                if (
                    first
                    or self.info.command == Command.SNRM
                    or (
                        self.settings.interface_type == InterfaceType.WRAPPER
                        and self.info.command == Command.AARQ
                    )
                ):
                    if not self.is_target(
                        self.settings.server_address,
                        self.settings.client_address,
                    ):
                        self.info.clear()
                        return
                if is_hdlc:
                    frame = self.info.frame_id
                    sequence_error = getattr(self.settings, "hdlc_sequence_error", 0)
                    response = None
                    if (
                        not self.settings.connected & ConnectionState.HDLC
                        and frame not in (0x93, 0x53)
                    ):
                        response = 0x1F
                    elif sequence_error in (2, 4):
                        response = 0x97
                    elif sequence_error in (1, 3):
                        response = 0x11 | (
                            ((((self.settings.receiver_frame >> 1) & 7) + 1) & 7) << 5
                        )
                    elif frame & 3 == 3 and frame not in (0x93, 0x53):
                        response = 0x97
                    if response is not None:
                        sr.reply = GXDLMS.get_hdlc_frame(
                            self.settings, response, GXByteBuffer()
                        )
                        self.info.clear()
                        return
                if (self.info.more_data & RequestTypes.FRAME) == RequestTypes.FRAME:
                    self.data_received = datetime.datetime.now()
                    sr.reply = GXDLMS.get_hdlc_frame(
                        self.settings,
                        self.settings.get_receiver_ready(),
                        self.reply_data,
                    )
                    return
                if (
                    self.info.complete
                    and self.info.command == Command.DATA_NOTIFICATION_CONFIRM
                    and not self.info.more_data
                ):
                    for obj in self.settings.objects:
                        if (
                            obj.object_type == ObjectType.PUSH_SETUP
                            and obj.handle_push_confirmation(self.info)
                        ):
                            break
                    self.info.clear()
                    sr.reply = None
                    return
                if self.info.command == Command.NONE:
                    if self.transaction:
                        self.info.command = self.transaction.command
                    elif not self.reply_data:
                        sr.reply = GXDLMS.get_hdlc_frame(
                            self.settings,
                            self.settings.get_keep_alive(),
                            self.reply_data,
                        )
                        return
                if is_hdlc and self.hdlc and self.hdlc.inactivity_timeout != 0:
                    if self.info.command != Command.SNRM:
                        elapsed = (
                            (
                                datetime.datetime.now() - self.data_received
                            ).total_seconds()
                            if self.data_received
                            else 0
                        )
                        if elapsed >= self.hdlc.inactivity_timeout:
                            self.reset()
                            self.data_received = 0
                            return
                elif (
                    self.settings.interface_type == InterfaceType.WRAPPER
                    and self.wrapper
                    and self.wrapper.inactivity_timeout != 0
                ):
                    if self.info.command != Command.AARQ:
                        elapsed = (
                            (
                                datetime.datetime.now() - self.data_received
                            ).total_seconds()
                            if self.data_received
                            else 0
                        )
                        if elapsed >= self.wrapper.inactivity_timeout:
                            self.reset()
                            self.data_received = 0
                            return
            else:
                self.info.command = Command.GENERAL_BLOCK_TRANSFER
            try:
                sr.reply = self.handle_command(self.info.command, self.info.data, sr)
            except Exception:
                logging.getLogger(__name__).debug("Invalid DLMS service", exc_info=True)
                self.received_data.size = 0
                sr.reply = self.report_exception_response(2)
            self.data_received = datetime.datetime.now()
            self.info.clear()
        except Exception as e:
            if isinstance(e, (GXDLMSConfirmedServiceError,)):
                sr.reply = self.report_confirmed_service_error(e)
                self.transaction = None
                self.settings.set_count(0)
                self.settings.set_index(0)
                self.info.clear()
                self.received_data.clear()
            elif self.info.command != Command.NONE:
                sr.reply = self.report_error(
                    self.info.command, ErrorCode.HARDWARE_FAULT
                )
                self.transaction = None
                self.settings.set_count(0)
                self.settings.set_index(0)
                self.info.clear()
                self.received_data.clear()
            else:
                self.reset()
                if (self.settings.connected & ConnectionState.DLMS) != 0:
                    self.settings.connected = (
                        self.settings.connected & ~ConnectionState.DLMS
                    )
                    self.on_disconnected(sr.connection_info)

    handleRequest = _deprecated_method(
        handle_request, "handleRequest", "handle_request"
    )

    @_canonical_api(
        "reportConfirmedServiceError",
        "report_confirmed_service_error",
        "instance",
        {},
        "method",
    )
    def report_confirmed_service_error(self, e):
        """Execute the report confirmed service error operation using the supplied protocol state."""
        self.reply_data.clear()
        if self.settings.interface_type in (
            InterfaceType.HDLC,
            InterfaceType.HDLC_WITH_MODE_E,
        ):
            GXDLMS.add_llc_bytes(self.settings, self.reply_data)
        self.reply_data.set_uint8(Command.CONFIRMED_SERVICE_ERROR)
        self.reply_data.set_uint8(e.confirmed_service_error)
        self.reply_data.set_uint8(e.service_error)
        self.reply_data.set_uint8(e.service_error_value)
        if self.settings.interface_type == InterfaceType.WRAPPER:
            return GXDLMS.get_wrapper_frame(
                self.settings, Command.CONFIRMED_SERVICE_ERROR, self.reply_data
            )
        return GXDLMS.get_hdlc_frame(self.settings, int(0), self.reply_data)

    reportConfirmedServiceError = _deprecated_method(
        report_confirmed_service_error,
        "reportConfirmedServiceError",
        "report_confirmed_service_error",
    )

    @_canonical_api("reportError", "report_error", "instance", {}, "method")
    def report_error(self, command, error):
        """Execute the report error operation using the supplied protocol state."""
        cmd = 0
        if command == Command.READ_REQUEST:
            cmd = Command.READ_RESPONSE
        elif command == Command.WRITE_REQUEST:
            cmd = Command.WRITE_RESPONSE
        elif command == Command.GET_REQUEST:
            cmd = Command.GET_RESPONSE
        elif command == Command.SET_REQUEST:
            cmd = Command.SET_RESPONSE
        elif command == Command.METHOD_REQUEST:
            cmd = Command.METHOD_RESPONSE
        else:
            cmd = Command.NONE
        if self.settings.get_use_logical_name_referencing():
            p = GXDLMSLNParameters(self.settings, 0, cmd, 1, None, None, error)
            GXDLMS.get_ln_pdu(p, self.reply_data)
        else:
            bb = GXByteBuffer()
            bb.set_uint8(error)
            p2 = GXDLMSSNParameters(self.settings, cmd, 1, 1, None, bb)
            GXDLMS.get_sn_pdu(p2, self.reply_data)
        if self.settings.interface_type == InterfaceType.WRAPPER:
            return GXDLMS.get_wrapper_frame(self.settings, command, self.reply_data)
        return GXDLMS.get_hdlc_frame(self.settings, int(0), self.reply_data)

    reportError = _deprecated_method(report_error, "reportError", "report_error")

    @_canonical_api("handleCommand", "handle_command", "instance", {}, "method")
    def handle_command(self, cmd, data, sr):
        """Execute the handle command operation using the supplied protocol state."""
        if self.use_logical_name_referencing and cmd in (
            Command.READ_REQUEST,
            Command.WRITE_REQUEST,
        ):
            return self.report_exception_response(2)
        frame_ = 0
        if self.reply_data:
            frame_ = self.settings.get_next_send(False)
        if cmd not in (Command.NONE, Command.GENERAL_BLOCK_TRANSFER):
            self._signed_blocks = None
        if cmd == Command.ACCESS_REQUEST:
            GXDLMSLNCommandHandler.handle_access_request(
                self.settings, self, data, self.reply_data, None
            )
            if not self.reply_data:
                if GXDLMS.use_hdlc(self.settings.interface_type):
                    self.settings.get_receiver_ready()
                return None
        elif cmd == Command.SET_REQUEST:
            GXDLMSLNCommandHandler.handle_set_request(
                self.settings, self, data, self.reply_data, None
            )
        elif cmd == Command.WRITE_REQUEST:
            GXDLMSSNCommandHandler.handle_write_request(
                self.settings, self, data, self.reply_data, None
            )
        elif cmd == Command.GET_REQUEST:
            if data:
                GXDLMSLNCommandHandler.handle_get_request(
                    self.settings, self, data, self.reply_data, None
                )
        elif cmd == Command.READ_REQUEST:
            GXDLMSSNCommandHandler.handle_read_request(
                self.settings, self, data, self.reply_data, None
            )
        elif cmd == Command.METHOD_REQUEST:
            GXDLMSLNCommandHandler.handle_method_request(
                self.settings, self, data, sr.connection_info, self.reply_data, None
            )
        elif cmd == Command.SNRM:
            self.handle_snrm_request(data)
            frame_ = int(Command.UA)
        elif cmd == Command.AARQ:
            self.handle_aarq_request(data, sr.connection_info)
            if (self.settings.connected & ConnectionState.DLMS) != 0:
                self.on_connected(sr.connection_info)
        elif cmd == Command.RELEASE_REQUEST:
            self.handle_release_request(data)
            if (self.settings.connected & ConnectionState.DLMS) != 0:
                self.settings.connected = (
                    self.settings.connected & ~ConnectionState.DLMS
                )
                self.on_disconnected(sr.connection_info)
        elif cmd == Command.DISCONNECT_REQUEST:
            self.generate_disconnect_request()
            if (self.settings.connected & ConnectionState.DLMS) != 0:
                self.on_disconnected(sr.connection_info)
            self.settings.connected = ConnectionState.HDLC
            frame_ = Command.UA
        elif cmd == Command.GENERAL_BLOCK_TRANSFER:
            if self._signed_blocks is not None:
                self._next_signed_block(data)
            elif not self.handle_general_block_transfer(data, sr):
                return None
        elif cmd == Command.NONE:
            pass
        else:
            raise Exception("Invalid command: " + str(cmd))
        if (cmd in (Command.GET_REQUEST, Command.SET_REQUEST, Command.METHOD_REQUEST, Command.ACCESS_REQUEST)
                and self.settings.negotiated_conformance & Conformance.GENERAL_BLOCK_TRANSFER):
            offset = 3 if GXDLMS.use_hdlc(self.settings.interface_type) else 0
            if (self.reply_data.size - offset > self.settings.max_pdu_size
                    and self.reply_data.get_uint8(offset) == Command.GENERAL_SIGNING):
                self._signed_blocks = (self.reply_data.array()[offset:], 0, 0)
                self._next_signed_block(None)
        if self.settings.interface_type == InterfaceType.WRAPPER:
            reply = GXDLMS.get_wrapper_frame(self.settings, cmd, self.reply_data)
        else:
            reply = GXDLMS.get_hdlc_frame(self.settings, frame_, self.reply_data)
        if cmd == Command.DISCONNECT_REQUEST or (
            self.settings.interface_type == InterfaceType.WRAPPER
            and cmd == Command.RELEASE_REQUEST
        ):
            self.reset()
        return reply

    def _next_signed_block(self, ack):
        """Keep the original signed bytes until the last GBT block."""
        payload, start, sent = self._signed_blocks
        received = 0
        if ack is not None:
            ack.get_uint8()
            received = ack.get_uint16()
            if ack.get_uint16() != sent or _GXCommon.get_object_count(ack) or ack.available():
                raise ValueError("Invalid signed GBT acknowledgement")
        end = min(start + self.settings.max_pdu_size - 9, len(payload))
        if end <= start or sent >= 0xFFFF:
            raise ValueError("Invalid signed GBT size")
        last = end == len(payload)
        block = self.reply_data
        block.clear()
        block.set_uint8(Command.GENERAL_BLOCK_TRANSFER)
        block.set_uint8(0x81 if last else 1)
        block.set_uint16(sent + 1)
        block.set_uint16(received)
        _GXCommon.set_object_count(end - start, block)
        block.set(payload[start:end])
        if GXDLMS.use_hdlc(self.settings.interface_type):
            GXDLMS.add_llc_bytes(self.settings, block)
        self._signed_blocks = None if last else (payload, end, sent + 1)

    handleCommand = _deprecated_method(
        handle_command, "handleCommand", "handle_command"
    )

    @_canonical_api(
        "handleGeneralBlockTransfer",
        "handle_general_block_transfer",
        "instance",
        {},
        "method",
    )
    def handle_general_block_transfer(self, data, sr):
        """Execute the handle general block transfer operation using the supplied protocol state."""
        if self.transaction:
            if self.transaction.command == Command.GET_REQUEST:
                if sr.count == 0:
                    self.settings.set_block_number_ack(
                        self.settings.block_number_ack + 1
                    )
                    sr.set_count(self.settings.gbt_window_size)
                GXDLMSLNCommandHandler.get_request_next_data_block(
                    self.settings, 0, self, data, self.reply_data, None, True
                )
                if sr.count != 0:
                    sr.set_count(sr.get_count() - 1)
                if not self.transaction:
                    sr.set_count(0)
            else:
                bc = data.get_uint8()
                blockNumber = data.get_uint16()
                blockNumberAck = data.get_uint16()
                len_ = _GXCommon.get_object_count(data)
                if len_ > len(data) - data.position:
                    self.reply_data.set(
                        self.generate_confirmed_service_error(
                            ConfirmedServiceError.INITIATE_ERROR,
                            ServiceError.SERVICE,
                            Service.UNSUPPORTED,
                        )
                    )
                else:
                    self.transaction.data.set(data)
                    igonoreAck = (bc & 0x40) != 0 and (
                        blockNumberAck * self.settings.gbt_window_size
                    ) + 1 > blockNumber
                    gbtWindowSize = self.settings.gbt_window_size
                    bn = self.settings.block_index
                    if (bc & 0x80) != 0:
                        self.handle_command(
                            self.transaction.command, self.transaction.data, sr
                        )
                        self.transaction = None
                        igonoreAck = False
                        gbtWindowSize = 1
                    if igonoreAck:
                        return False
                    self.reply_data.set_uint8(Command.GENERAL_BLOCK_TRANSFER)
                    self.reply_data.set_uint8(int((0x80 | gbtWindowSize)))
                    self.settings.block_index = self.settings.block_index + 1
                    self.reply_data.set_uint16(bn)
                    self.reply_data.set_uint16(blockNumber)
                    self.reply_data.set_uint8(0)
        else:
            bc = data.get_uint8()
            blockNumber = data.get_uint16()
            blockNumberAck = data.get_uint16()
            len_ = _GXCommon.get_object_count(data)
            if len_ > len(data) - data.position:
                self.reply_data.set(
                    self.generate_confirmed_service_error(
                        ConfirmedServiceError.INITIATE_ERROR,
                        ServiceError.SERVICE,
                        Service.UNSUPPORTED,
                    )
                )
            else:
                self.transaction = GXDLMSLongTransaction(None, data.get_uint8(), data)
                self.reply_data.set_uint8(Command.GENERAL_BLOCK_TRANSFER)
                self.reply_data.set_uint8((0x80 | self.settings.gbt_window_size))
                self.reply_data.set_uint16(blockNumber)
                blockNumberAck += 1
                self.reply_data.set_uint16(blockNumberAck)
                self.reply_data.set_uint8(0)
        return True

    handleGeneralBlockTransfer = _deprecated_method(
        handle_general_block_transfer,
        "handleGeneralBlockTransfer",
        "handle_general_block_transfer",
    )

    @classmethod
    @_canonical_api(
        "generateConfirmedServiceError",
        "generate_confirmed_service_error",
        "class",
        {},
        "method",
    )
    def generate_confirmed_service_error(cls, service, type_, code_):
        """Execute the generate confirmed service error operation using the supplied protocol state."""
        return [Command.CONFIRMED_SERVICE_ERROR, service, type_, code_]

    generateConfirmedServiceError = _deprecated_method(
        generate_confirmed_service_error,
        "generateConfirmedServiceError",
        "generate_confirmed_service_error",
    )

    data_received, dataReceived = _migrated_attribute("dataReceived", "data_received")
    received_data, receivedData = _migrated_attribute("receivedData", "received_data")
    reply_data, replyData = _migrated_attribute("replyData", "reply_data")
