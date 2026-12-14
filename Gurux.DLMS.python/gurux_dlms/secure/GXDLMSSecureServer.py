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
"""Public protocol APIs for GXDLMSSecureServer; obsolete spellings remain compatible."""

from .._api_migration import _canonical_api, _deprecated_method, _keyword_aliases

from abc import ABCMeta, abstractmethod
from ..GXDLMSServer import GXDLMSServer
from ..GXCiphering import GXCiphering


class GXDLMSSecureServer(GXDLMSServer):
    """Protocol state and operations for GXDLMSSecureServer."""

    __metaclass__ = ABCMeta
    """
    Implements secured DLMS server.
    """

    @_keyword_aliases({"interfaceType": "interface_type"})
    def __init__(self, association, interface_type):
        """# Constructor.
        #
        # association: Association logical name.
        # type: Interface type."""
        # pylint:disable=super-with-arguments
        super(GXDLMSSecureServer, self).__init__(association, interface_type)
        self.settings.cipher = GXCiphering("ABCDEFGH".encode())
        self.settings.ciphering = self.settings.cipher
        self.kek = None

    @property
    def compression_options(self):
        """Compression settings for protected server messages."""
        return self.settings.compression_options

    @compression_options.setter
    def compression_options(self, value):
        if value is None:
            raise ValueError("Compression options are required.")
        self.settings.compression_options = value

    @_canonical_api("getCiphering", "get_ciphering", "instance", {}, "method")
    def get_ciphering(self):
        """Return the current ciphering value."""
        return self.settings.cipher

    getCiphering = _deprecated_method(get_ciphering, "getCiphering", "get_ciphering")

    @_canonical_api("getKek", "get_kek", "instance", {}, "method")
    def get_kek(self):
        """Return the current kek value."""
        return self.settings.kek

    getKek = _deprecated_method(get_kek, "getKek", "get_kek")

    @_canonical_api("setKek", "set_kek", "instance", {}, "method")
    def set_kek(self, value):
        """Update the configured kek value."""
        self.settings.kek = value

    setKek = _deprecated_method(set_kek, "setKek", "set_kek")

    kek = property(
        get_kek, set_kek, None, "Key Encrypting Key, also known as Master key."
    )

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
