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
"""Public protocol APIs for GXDLMSSecureClient; obsolete spellings remain compatible."""

from .._api_migration import (
    _api_slot,
    _api_value,
    _canonical_api,
    _deprecated_method,
    _deprecated_property,
    _keyword_aliases,
)


from ..enums import InterfaceType, Authentication
from ..GXDLMSClient import GXDLMSClient
from ..GXCiphering import GXCiphering
from ..GXDLMSChipperingStream import GXDLMSChipperingStream


# pylint: disable=too-many-arguments
class GXDLMSSecureClient(GXDLMSClient):
    """
    GXDLMSSecureClient implements secure client where all messages are secured
    using transport security.
    """

    #
    # Constructor.
    #      *
    # @param useLogicalNameReferencing
    #            Is Logical Name referencing used.
    # @param clientAddress
    #            Server address.
    # @param serverAddress
    #            Client address.
    # @param forAuthentication
    #            Authentication type.
    # @param password
    #            Password if authentication is used.
    # @param interfaceType
    #            Object type.
    #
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
        use_logical_name_referencing=False,
        client_address=16,
        server_address=1,
        for_authentication=Authentication.NONE,
        password=None,
        interface_type=InterfaceType.HDLC,
    ):
        """Initialize GXDLMSSecureClient with the supplied configuration."""
        GXDLMSClient.__init__(
            self,
            use_logical_name_referencing,
            client_address,
            server_address,
            for_authentication,
            password,
            interface_type,
        )
        # Ciphering settings.
        self.settings.register_cipher(GXCiphering("ABCDEFGH".encode()))

    #
    # Encrypt data using Key Encrypting Key.
    #      *
    # @param kek
    #            Key Encrypting Key, also known as Master key.
    # @param data
    #            Data to encrypt.
    # @return Encrypt data.
    #
    @classmethod
    def encrypt(cls, kek, data):
        """Encrypt the supplied data using the configured security parameters."""
        if len(kek) != 16:
            raise ValueError("Key Encrypting Key")
        if not data:
            raise ValueError("data")
        gcm = GXDLMSChipperingStream(None, True, kek, None, None, 0)
        return _api_value(gcm, "encrypt_aes", "encryptAes")(data)

    #
    # Decrypt data using Key Encrypting Key.
    #      *
    # @param kek
    #            Key Encrypting Key, also known as Master key.
    # @param data
    #            Data to decrypt.
    # @return Decrypted data.
    #
    @classmethod
    def decrypt(cls, kek, data):
        """Decrypt the supplied data using the configured security parameters."""
        if len(kek) != 16:
            raise ValueError("Key Encrypting Key")
        if not data:
            raise ValueError("data")
        gcm = GXDLMSChipperingStream(None, False, kek, None, None, 0)
        return _api_value(gcm, "decrypt_aes", "decryptAes")(data)

    @_canonical_api("getSecuritySuite", "get_security_suite", "instance", {}, "method")
    def get_security_suite(self):
        """Return the current security suite value."""
        return _api_value(self.ciphering, "security_suite", "securitySuite")

    getSecuritySuite = _deprecated_method(
        get_security_suite, "getSecuritySuite", "get_security_suite"
    )

    @_canonical_api("setSecuritySuite", "set_security_suite", "instance", {}, "method")
    def set_security_suite(self, value):
        """Update the configured security suite value."""
        _api_slot(self.ciphering, "security_suite", "securitySuite").value = value

    setSecuritySuite = _deprecated_method(
        set_security_suite, "setSecuritySuite", "set_security_suite"
    )

    # Used security suite.
    security_suite = property(get_security_suite, set_security_suite)

    securitySuite = _deprecated_property(
        security_suite, "securitySuite", "security_suite"
    )

    @_canonical_api(
        "getServerSystemTitle", "get_server_system_title", "instance", {}, "method"
    )
    def get_server_system_title(self):
        """Return the current server system title value."""
        return _api_value(
            self.settings, "pre_established_system_title", "preEstablishedSystemTitle"
        )

    getServerSystemTitle = _deprecated_method(
        get_server_system_title, "getServerSystemTitle", "get_server_system_title"
    )

    @_canonical_api(
        "setServerSystemTitle", "set_server_system_title", "instance", {}, "method"
    )
    def set_server_system_title(self, value):
        """Update the configured server system title value."""
        _api_slot(
            self.settings, "pre_established_system_title", "preEstablishedSystemTitle"
        ).value = value

    setServerSystemTitle = _deprecated_method(
        set_server_system_title, "setServerSystemTitle", "set_server_system_title"
    )

    # Server system title.
    server_system_title = property(get_server_system_title, set_server_system_title)

    serverSystemTitle = _deprecated_property(
        server_system_title, "serverSystemTitle", "server_system_title"
    )

    @_canonical_api("getCiphering", "get_ciphering", "instance", {}, "method")
    def get_ciphering(self):
        """Return the current ciphering value."""
        return self.settings.cipher

    getCiphering = _deprecated_method(get_ciphering, "getCiphering", "get_ciphering")

    # Ciphering.
    ciphering = property(get_ciphering)
