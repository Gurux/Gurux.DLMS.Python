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
"""Public protocol APIs for GXCiphering; obsolete spellings remain compatible."""

from ._api_migration import (
    _api_slot,
    _api_value,
    _canonical_api,
    _deprecated_method,
    _migrated_attribute,
)


from .enums import Security
from .GXICipher import GXICipher
from .objects.enums import SecuritySuite
from .GXDLMSChippering import GXDLMSChippering
from .AesGcmParameter import AesGcmParameter
from .GXByteBuffer import GXByteBuffer


# pylint: disable=too-many-instance-attributes, too-many-function-args, too-many-public-methods
class GXCiphering(GXICipher):
    """
    Gurux DLMS/COSEM Transport security (Ciphering) settings.
    """

    def __init__(self, title):
        """
        # Constructor. Default values are from the Green Book.
        title: Used system title.
        """
        self.public_keys = []
        self.certificates = []
        self.security = Security.NONE
        self.signing = 0
        self.broadcast_block_cipher_key = None
        # System title.
        self.system_title = title
        # Block cipher key.
        self.block_cipher_key = bytearray(
            (
                0x00,
                0x01,
                0x02,
                0x03,
                0x04,
                0x05,
                0x06,
                0x07,
                0x08,
                0x09,
                0x0A,
                0x0B,
                0x0C,
                0x0D,
                0x0E,
                0x0F,
            )
        )
        self.authentication_key = bytearray(
            (
                0xD0,
                0xD1,
                0xD2,
                0xD3,
                0xD4,
                0xD5,
                0xD6,
                0xD7,
                0xD8,
                0xD9,
                0xDA,
                0xDB,
                0xDC,
                0xDD,
                0xDE,
                0xDF,
            )
        )
        # Dedicated key.
        self.dedicated_key = None
        # Certificates.
        self.certificates = None
        # Ephemeral key pair.
        self.ephemeral_key_pair = None
        # recipient system title.
        self.recipient_system_title = None
        # Invocation Counter.
        self.invocation_counter = 1
        # Used security suite.
        self.security_suite = SecuritySuite.SUITE_0
        # Signing key pair.
        self.signing_key_pair = None
        # Client key agreement key pair.
        self.key_agreement_key_pair = None
        # Target (Server or client) Public key.
        self.public_keys = None
        # Shared secret is generated when connection is made.
        self.shared_secret = None

    @classmethod
    def decrypt(cls, settings, p, data):
        """Decrypt the supplied data using the configured security parameters."""
        tmp = []
        _api_slot(p, "shared_secret", "sharedSecret").value = _api_value(
            settings.cipher, "shared_secret", "sharedSecret"
        )
        tmp = GXDLMSChippering.decrypt_aes_gcm(settings, p, data)
        if settings.is_server and p.xml is None:
            floor=getattr(settings,'expected_invocation_counter',0)
            if p.invocation_counter < floor:
                from .GXDLMSExceptionResponse import GXDLMSExceptionResponse
                from .enums.StateError import StateError
                from .enums.ExceptionServiceError import ExceptionServiceError
                raise GXDLMSExceptionResponse(StateError.SERVICE_NOT_ALLOWED,ExceptionServiceError.INVOCATION_COUNTER_ERROR,floor)
            settings.expected_invocation_counter=p.invocation_counter+1
        _api_slot(settings.cipher, "shared_secret", "sharedSecret").value = _api_value(
            p, "shared_secret", "sharedSecret"
        )
        return tmp

    #
    # Cipher PDU.
    #      *
    # @param p
    #            Aes GCM Parameter.
    # @param data
    #            Plain text.
    # @return Secured data.
    #
    @classmethod
    def encrypt(cls, p, data):
        """Encrypt the supplied data using the configured security parameters."""
        if p.security != Security.NONE:
            tmp = GXDLMSChippering.encrypt_aes_gcm(p, data)
            return tmp
        return data

    def reset(self):
        """
        Reset encrypt settings.
        """
        self.security = Security.NONE

    @_canonical_api("isCiphered", "is_ciphered", "instance", {}, "method")
    def is_ciphered(self):
        """Is ciphering used."""
        return self.security != Security.NONE

    isCiphered = _deprecated_method(is_ciphered, "isCiphered", "is_ciphered")

    #
    # Generate GMAC password from given challenge.
    #      *
    # @param challenge
    #            Client to Server or Server to Client challenge.
    # @return Generated challenge.
    #
    @_canonical_api(
        "generateGmacPassword", "generate_gmac_password", "instance", {}, "method"
    )
    def generate_gmac_password(self, challenge):
        """Generate GMAC password from given challenge. * Client to Server or Server to Client challenge."""
        p = AesGcmParameter(
            0x10, self.system_title, self.block_cipher_key, self.authentication_key
        )
        p.security = Security.AUTHENTICATION
        _api_slot(p, "invocation_counter", "invocationCounter").value = (
            self.invocation_counter
        )
        bb = GXByteBuffer()
        GXDLMSChippering.encrypt_aes_gcm(p, challenge)
        _api_value(bb, "set_uint8", "setUInt8")(0x10)
        _api_value(bb, "set_uint32", "setUInt32")(self.invocation_counter)
        bb.set(_api_value(p, "count_tag", "countTag"))
        return bb.array()

    generateGmacPassword = _deprecated_method(
        generate_gmac_password, "generateGmacPassword", "generate_gmac_password"
    )

    @_canonical_api("getSecurity", "get_security", "instance", {}, "method")
    def get_security(self):
        """Used security."""
        return self.security

    getSecurity = _deprecated_method(get_security, "getSecurity", "get_security")

    @_canonical_api("setSecurity", "set_security", "instance", {}, "method")
    def set_security(self, value):
        """Used security."""
        self.security = value

    setSecurity = _deprecated_method(set_security, "setSecurity", "set_security")

    @_canonical_api("getSystemTitle", "get_system_title", "instance", {}, "method")
    def get_system_title(self):
        """System title."""
        return self.system_title

    getSystemTitle = _deprecated_method(
        get_system_title, "getSystemTitle", "get_system_title"
    )

    #
    # Recipient system Title.
    #
    @_canonical_api(
        "getRecipientSystemTitle",
        "get_recipient_system_title",
        "instance",
        {},
        "method",
    )
    def get_recipient_system_title(self):
        """Recipient system Title."""
        return self.recipient_system_title

    getRecipientSystemTitle = _deprecated_method(
        get_recipient_system_title,
        "getRecipientSystemTitle",
        "get_recipient_system_title",
    )

    @_canonical_api(
        "getBlockCipherKey", "get_block_cipher_key", "instance", {}, "method"
    )
    def get_block_cipher_key(self):
        # Block cipher key.
        """Return the current block cipher key value."""
        return self.block_cipher_key

    getBlockCipherKey = _deprecated_method(
        get_block_cipher_key, "getBlockCipherKey", "get_block_cipher_key"
    )

    @_canonical_api(
        "getAuthenticationKey", "get_authentication_key", "instance", {}, "method"
    )
    def get_authentication_key(self):
        # Authentication key.
        """Return the current authentication key value."""
        return self.authentication_key

    getAuthenticationKey = _deprecated_method(
        get_authentication_key, "getAuthenticationKey", "get_authentication_key"
    )

    @_canonical_api(
        "setAuthenticationKey", "set_authentication_key", "instance", {}, "method"
    )
    def set_authentication_key(self, value):
        # Authentication key.
        """Update the configured authentication key value."""
        self.authentication_key = value

    setAuthenticationKey = _deprecated_method(
        set_authentication_key, "setAuthenticationKey", "set_authentication_key"
    )

    @_canonical_api(
        "getInvocationCounter", "get_invocation_counter", "instance", {}, "method"
    )
    def get_invocation_counter(self):
        # Invocation counter.
        """Return the current invocation counter value."""
        return self.invocation_counter

    getInvocationCounter = _deprecated_method(
        get_invocation_counter, "getInvocationCounter", "get_invocation_counter"
    )

    @_canonical_api("getSecuritySuite", "get_security_suite", "instance", {}, "method")
    def get_security_suite(self):
        # Used security suite.
        """Return the current security suite value."""
        return self.security_suite

    getSecuritySuite = _deprecated_method(
        get_security_suite, "getSecuritySuite", "get_security_suite"
    )

    @_canonical_api(
        "getEphemeralKeyPair", "get_ephemeral_key_pair", "instance", {}, "method"
    )
    def get_ephemeral_key_pair(self):
        # Ephemeral key pair.
        """Return the current ephemeral key pair value."""
        return self.ephemeral_key_pair

    getEphemeralKeyPair = _deprecated_method(
        get_ephemeral_key_pair, "getEphemeralKeyPair", "get_ephemeral_key_pair"
    )

    @_canonical_api(
        "setEphemeralKeyPair", "set_ephemeral_key_pair", "instance", {}, "method"
    )
    def set_ephemeral_key_pair(self, value):
        # Ephemeral key pair.
        """Update the configured ephemeral key pair value."""
        self.ephemeral_key_pair = value

    setEphemeralKeyPair = _deprecated_method(
        set_ephemeral_key_pair, "setEphemeralKeyPair", "set_ephemeral_key_pair"
    )

    @_canonical_api(
        "getKeyAgreementKeyPair", "get_key_agreement_key_pair", "instance", {}, "method"
    )
    def get_key_agreement_key_pair(self):
        # Client's key agreement key pair.
        """Return the current key agreement key pair value."""
        return self.key_agreement_key_pair

    getKeyAgreementKeyPair = _deprecated_method(
        get_key_agreement_key_pair,
        "getKeyAgreementKeyPair",
        "get_key_agreement_key_pair",
    )

    @_canonical_api(
        "setKeyAgreementKeyPair", "set_key_agreement_key_pair", "instance", {}, "method"
    )
    def set_key_agreement_key_pair(self, value):
        # Client's key agreement key pair.
        """Update the configured key agreement key pair value."""
        self.key_agreement_key_pair = value

    setKeyAgreementKeyPair = _deprecated_method(
        set_key_agreement_key_pair,
        "setKeyAgreementKeyPair",
        "set_key_agreement_key_pair",
    )

    @_canonical_api("getPublicKeys", "get_public_keys", "instance", {}, "method")
    def get_public_keys(self):
        # Target (Server or client) Public key.
        """Return the current public keys value."""
        return self.public_keys

    getPublicKeys = _deprecated_method(
        get_public_keys, "getPublicKeys", "get_public_keys"
    )

    @_canonical_api("getCertificates", "get_certificates", "instance", {}, "method")
    def get_certificates(self):
        # Available certificates.
        """Return the current certificates value."""
        return self.certificates

    getCertificates = _deprecated_method(
        get_certificates, "getCertificates", "get_certificates"
    )

    @_canonical_api(
        "getSigningKeyPair", "get_signing_key_pair", "instance", {}, "method"
    )
    def get_signing_key_pair(self):
        # Signing key pair.
        """Return the current signing key pair value."""
        return self.signing_key_pair

    getSigningKeyPair = _deprecated_method(
        get_signing_key_pair, "getSigningKeyPair", "get_signing_key_pair"
    )

    @_canonical_api(
        "setSigningKeyPair", "set_signing_key_pair", "instance", {}, "method"
    )
    def set_signing_key_pair(self, value):
        # Signing key pair.
        """Update the configured signing key pair value."""
        self.signing_key_pair = value

    setSigningKeyPair = _deprecated_method(
        set_signing_key_pair, "setSigningKeyPair", "set_signing_key_pair"
    )

    @_canonical_api("getSharedSecret", "get_shared_secret", "instance", {}, "method")
    def get_shared_secret(self):
        # Shared secret is generated when connection is made.
        """Return the current shared secret value."""
        return self.shared_secret

    getSharedSecret = _deprecated_method(
        get_shared_secret, "getSharedSecret", "get_shared_secret"
    )

    @_canonical_api("setSharedSecret", "set_shared_secret", "instance", {}, "method")
    def set_shared_secret(self, value):
        # Shared secret is generated when connection is made.
        """Update the configured shared secret value."""
        self.shared_secret = value

    setSharedSecret = _deprecated_method(
        set_shared_secret, "setSharedSecret", "set_shared_secret"
    )

    @_canonical_api("getDedicatedKey", "get_dedicated_key", "instance", {}, "method")
    def get_dedicated_key(self):
        # Dedicated key.
        """Return the current dedicated key value."""
        return self.dedicated_key

    getDedicatedKey = _deprecated_method(
        get_dedicated_key, "getDedicatedKey", "get_dedicated_key"
    )

    @_canonical_api("setDedicatedKey", "set_dedicated_key", "instance", {}, "method")
    def set_dedicated_key(self, value):
        # Dedicated key.
        """Update the configured dedicated key value."""
        self.dedicated_key = value

    setDedicatedKey = _deprecated_method(
        set_dedicated_key, "setDedicatedKey", "set_dedicated_key"
    )

    authentication_key, authenticationKey = _migrated_attribute(
        "authenticationKey", "authentication_key"
    )
    block_cipher_key, blockCipherKey = _migrated_attribute(
        "blockCipherKey", "block_cipher_key"
    )
    dedicated_key, dedicatedKey = _migrated_attribute("dedicatedKey", "dedicated_key")
    ephemeral_key_pair, ephemeralKeyPair = _migrated_attribute(
        "ephemeralKeyPair", "ephemeral_key_pair"
    )
    invocation_counter, invocationCounter = _migrated_attribute(
        "invocationCounter", "invocation_counter"
    )
    key_agreement_key_pair, keyAgreementKeyPair = _migrated_attribute(
        "keyAgreementKeyPair", "key_agreement_key_pair"
    )
    public_keys, publicKeys = _migrated_attribute("publicKeys", "public_keys")
    recipient_system_title, recipientSystemTitle = _migrated_attribute(
        "recipientSystemTitle", "recipient_system_title"
    )
    security_suite, securitySuite = _migrated_attribute(
        "securitySuite", "security_suite"
    )
    shared_secret, sharedSecret = _migrated_attribute("sharedSecret", "shared_secret")
    signing_key_pair, signingKeyPair = _migrated_attribute(
        "signingKeyPair", "signing_key_pair"
    )
    system_title, systemTitle = _migrated_attribute("systemTitle", "system_title")
