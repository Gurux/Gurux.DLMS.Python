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
"""Public protocol APIs for GXICipher; obsolete spellings remain compatible."""

from ._api_migration import _canonical_api, _deprecated_method, _interface_base


from abc import ABCMeta, abstractmethod

ABC = _interface_base()


# pylint: disable=too-many-public-methods
class GXICipher(ABC):
    #
    # Reset encrypt settings.
    #
    """Protocol state and operations for GXICipher."""

    @abstractmethod
    def reset(self):
        raise ValueError("abstract method is called.")

    # Is ciphering used.
    @_canonical_api("isCiphered", "is_ciphered", "instance", {}, "method")
    @abstractmethod
    def is_ciphered(self):
        """Report whether ciphered."""
        raise ValueError("abstract method is called.")

    isCiphered = _deprecated_method(is_ciphered, "isCiphered", "is_ciphered")

    #
    # Used security.
    #
    @_canonical_api("getSecurity", "get_security", "instance", {}, "method")
    @abstractmethod
    def get_security(self):
        """Return the current security value."""
        raise ValueError("abstract method is called.")

    getSecurity = _deprecated_method(get_security, "getSecurity", "get_security")

    #
    # @param value
    #            Used security.
    #
    @_canonical_api("setSecurity", "set_security", "instance", {}, "method")
    @abstractmethod
    def set_security(self, value):
        """Update the configured security value."""
        raise ValueError("abstract method is called.")

    setSecurity = _deprecated_method(set_security, "setSecurity", "set_security")

    #
    # System title.
    #
    @_canonical_api("getSystemTitle", "get_system_title", "instance", {}, "method")
    @abstractmethod
    def get_system_title(self):
        """Return the current system title value."""
        raise ValueError("abstract method is called.")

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
    @abstractmethod
    def get_recipient_system_title(self):
        """Recipient system Title."""
        raise ValueError("abstract method is called.")

    getRecipientSystemTitle = _deprecated_method(
        get_recipient_system_title,
        "getRecipientSystemTitle",
        "get_recipient_system_title",
    )

    #
    # Block cipher key.
    #
    @_canonical_api(
        "getBlockCipherKey", "get_block_cipher_key", "instance", {}, "method"
    )
    @abstractmethod
    def get_block_cipher_key(self):
        """Return the current block cipher key value."""
        raise ValueError("abstract method is called.")

    getBlockCipherKey = _deprecated_method(
        get_block_cipher_key, "getBlockCipherKey", "get_block_cipher_key"
    )

    #
    # Authentication key.
    #
    @_canonical_api(
        "getAuthenticationKey", "get_authentication_key", "instance", {}, "method"
    )
    @abstractmethod
    def get_authentication_key(self):
        """Return the current authentication key value."""
        raise ValueError("abstract method is called.")

    getAuthenticationKey = _deprecated_method(
        get_authentication_key, "getAuthenticationKey", "get_authentication_key"
    )

    #
    # @param value
    #            Authentication key.
    #
    @_canonical_api(
        "setAuthenticationKey", "set_authentication_key", "instance", {}, "method"
    )
    @abstractmethod
    def set_authentication_key(self, value):
        """Update the configured authentication key value."""
        raise ValueError("abstract method is called.")

    setAuthenticationKey = _deprecated_method(
        set_authentication_key, "setAuthenticationKey", "set_authentication_key"
    )

    #
    # Invocation counter.
    #
    @_canonical_api(
        "getInvocationCounter", "get_invocation_counter", "instance", {}, "method"
    )
    @abstractmethod
    def get_invocation_counter(self):
        """Return the current invocation counter value."""
        raise ValueError("abstract method is called.")

    getInvocationCounter = _deprecated_method(
        get_invocation_counter, "getInvocationCounter", "get_invocation_counter"
    )

    #
    # Used security suite.
    #
    @_canonical_api("getSecuritySuite", "get_security_suite", "instance", {}, "method")
    @abstractmethod
    def get_security_suite(self):
        """Return the current security suite value."""
        raise ValueError("abstract method is called.")

    getSecuritySuite = _deprecated_method(
        get_security_suite, "getSecuritySuite", "get_security_suite"
    )

    #
    # Ephemeral key pair.
    #
    @_canonical_api(
        "getEphemeralKeyPair", "get_ephemeral_key_pair", "instance", {}, "method"
    )
    @abstractmethod
    def get_ephemeral_key_pair(self):
        """Return the current ephemeral key pair value."""
        raise ValueError("abstract method is called.")

    getEphemeralKeyPair = _deprecated_method(
        get_ephemeral_key_pair, "getEphemeralKeyPair", "get_ephemeral_key_pair"
    )

    #
    # @param value
    #            Ephemeral key pair.
    #
    @_canonical_api(
        "setEphemeralKeyPair", "set_ephemeral_key_pair", "instance", {}, "method"
    )
    @abstractmethod
    def set_ephemeral_key_pair(self, value):
        """Update the configured ephemeral key pair value."""
        raise ValueError("abstract method is called.")

    setEphemeralKeyPair = _deprecated_method(
        set_ephemeral_key_pair, "setEphemeralKeyPair", "set_ephemeral_key_pair"
    )

    #
    # Client's key agreement key pair.
    #
    @_canonical_api(
        "getKeyAgreementKeyPair", "get_key_agreement_key_pair", "instance", {}, "method"
    )
    @abstractmethod
    def get_key_agreement_key_pair(self):
        """Client's key agreement key pair."""
        raise ValueError("abstract method is called.")

    getKeyAgreementKeyPair = _deprecated_method(
        get_key_agreement_key_pair,
        "getKeyAgreementKeyPair",
        "get_key_agreement_key_pair",
    )

    #
    # @param value
    #            Client's key agreement key pair.
    #
    @_canonical_api(
        "setKeyAgreementKeyPair", "set_key_agreement_key_pair", "instance", {}, "method"
    )
    @abstractmethod
    def set_key_agreement_key_pair(self, value):
        """Client's key agreement key pair."""
        raise ValueError("abstract method is called.")

    setKeyAgreementKeyPair = _deprecated_method(
        set_key_agreement_key_pair,
        "setKeyAgreementKeyPair",
        "set_key_agreement_key_pair",
    )

    #
    # Target (Server or client) Public key.
    #
    @_canonical_api("getPublicKeys", "get_public_keys", "instance", {}, "method")
    @abstractmethod
    def get_public_keys(self):
        """Target (Server or client) Public key."""
        raise ValueError("abstract method is called.")

    getPublicKeys = _deprecated_method(
        get_public_keys, "getPublicKeys", "get_public_keys"
    )

    #
    # Available certificates.
    #
    @_canonical_api("getCertificates", "get_certificates", "instance", {}, "method")
    @abstractmethod
    def get_certificates(self):
        """Available certificates."""
        raise ValueError("abstract method is called.")

    getCertificates = _deprecated_method(
        get_certificates, "getCertificates", "get_certificates"
    )

    #
    # Signing key pair.
    #
    @_canonical_api(
        "getSigningKeyPair", "get_signing_key_pair", "instance", {}, "method"
    )
    @abstractmethod
    def get_signing_key_pair(self):
        """Return the current signing key pair value."""
        raise ValueError("abstract method is called.")

    getSigningKeyPair = _deprecated_method(
        get_signing_key_pair, "getSigningKeyPair", "get_signing_key_pair"
    )

    #
    # @param value
    #            Signing key pair.
    #
    @_canonical_api(
        "setSigningKeyPair", "set_signing_key_pair", "instance", {}, "method"
    )
    @abstractmethod
    def set_signing_key_pair(self, value):
        """Update the configured signing key pair value."""
        raise ValueError("abstract method is called.")

    setSigningKeyPair = _deprecated_method(
        set_signing_key_pair, "setSigningKeyPair", "set_signing_key_pair"
    )

    #
    # Shared secret is generated when connection is made.
    #
    @_canonical_api("getSharedSecret", "get_shared_secret", "instance", {}, "method")
    @abstractmethod
    def get_shared_secret(self):
        """Shared secret is generated when connection is made."""
        raise ValueError("abstract method is called.")

    getSharedSecret = _deprecated_method(
        get_shared_secret, "getSharedSecret", "get_shared_secret"
    )

    #
    # @param value
    #            Shared secret is generated when connection is made.
    #
    @_canonical_api("setSharedSecret", "set_shared_secret", "instance", {}, "method")
    @abstractmethod
    def set_shared_secret(self, value):
        """Shared secret is generated when connection is made."""
        raise ValueError("abstract method is called.")

    setSharedSecret = _deprecated_method(
        set_shared_secret, "setSharedSecret", "set_shared_secret"
    )

    #
    # Dedicated key.
    #
    @_canonical_api("getDedicatedKey", "get_dedicated_key", "instance", {}, "method")
    @abstractmethod
    def get_dedicated_key(self):
        """Return the current dedicated key value."""
        raise ValueError("abstract method is called.")

    getDedicatedKey = _deprecated_method(
        get_dedicated_key, "getDedicatedKey", "get_dedicated_key"
    )

    #
    # @param value
    #            Dedicated key.
    #
    @_canonical_api("setDedicatedKey", "set_dedicated_key", "instance", {}, "method")
    @abstractmethod
    def set_dedicated_key(self, value):
        """Update the configured dedicated key value."""
        raise ValueError("abstract method is called.")

    setDedicatedKey = _deprecated_method(
        set_dedicated_key, "setDedicatedKey", "set_dedicated_key"
    )
