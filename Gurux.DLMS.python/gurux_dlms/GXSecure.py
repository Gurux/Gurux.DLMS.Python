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
"""Public protocol APIs for GXSecure; obsolete spellings remain compatible."""

from ._api_migration import _api_slot, _api_value, _canonical_api, _deprecated_method


import random
import hashlib
from .enums import Authentication, Security
from .GXDLMSChipperingStream import GXDLMSChipperingStream
from .GXByteBuffer import GXByteBuffer
from .CountType import CountType
from .GXDLMSChippering import GXDLMSChippering
from .objects.enums.CertificateType import CertificateType
from .ecdsa.GXEcdsa import GXEcdsa
from .AesGcmParameter import AesGcmParameter


class GXSecure:
    #
    #      * Chipher text.
    #      *
    #      * @param settings
    #      * DLMS settings.
    #      * @param cipher
    #      * Chipher settings.
    #      * @param ic
    #      * IC
    #      * @param data
    #      * Text to chipher.
    #      * @param secret
    #      * Secret.
    #      * @return Chiphered text.
    # pylint: disable=too-many-arguments, too-many-locals
    """Protocol state and operations for GXSecure."""

    @classmethod
    def secure(cls, settings, cipher, ic, data, secret):
        """Build the authentication value using the configured DLMS security settings."""
        if isinstance(secret, str):
            secret = secret.encode()
        d = []
        s = []
        if settings.authentication == Authentication.HIGH:
            len_ = len(data)
            if (len_ % 16) != 0:
                len_ += 16 - (len(data) % 16)

            if len(secret) > len(data):
                len_ = len(secret)
            if len_ % 16 != 0:
                len_ += 16 - (len(secret) % 16)
            s = bytearray(len_)
            d = bytearray(len_)
            s[0 : len(secret)] = secret[0:]
            d[0 : len(data)] = data[0:]
            pos = 0
            while pos < len(d) / 16:
                GXDLMSChipperingStream.aes1_encrypt(d, pos * 16, s)
                pos += 1
            return d
        #  Get server Challenge.
        challenge = GXByteBuffer()
        #  Get shared secret
        if settings.authentication == Authentication.HIGH_GMAC:
            challenge.set(data)
        elif settings.authentication in (
            Authentication.HIGH_SHA256,
            Authentication.HIGH_ECDSA,
        ):
            challenge.set(secret)
        else:
            challenge.set(data)
            challenge.set(secret)
        d = challenge.array()
        if settings.authentication == Authentication.HIGH_MD5:
            md = hashlib.md5()
            md.update(d)
            d = md.digest()
        elif settings.authentication == Authentication.HIGH_SHA1:
            md = hashlib.sha1()
            md.update(d)
            d = md.digest()
        elif settings.authentication == Authentication.HIGH_SHA256:
            md = hashlib.sha256()
            md.update(d)
            d = md.digest()
        elif settings.authentication == Authentication.HIGH_GMAC:
            #  SC is always Security.Authentication.
            p = AesGcmParameter(
                0,
                secret,
                _api_value(cipher, "block_cipher_key", "blockCipherKey"),
                _api_value(cipher, "authentication_key", "authenticationKey"),
            )
            p.security = Security.AUTHENTICATION
            _api_slot(p, "security_suite", "securitySuite").value = _api_value(
                cipher, "security_suite", "securitySuite"
            )
            _api_slot(p, "invocation_counter", "invocationCounter").value = ic
            p.type_ = CountType.TAG
            challenge.clear()
            _api_value(challenge, "set_uint8", "setUInt8")(
                Security.AUTHENTICATION
                | _api_value(cipher, "security_suite", "securitySuite")
            )
            _api_value(challenge, "set_uint32", "setUInt32")(
                _api_value(p, "invocation_counter", "invocationCounter")
            )
            challenge.set(GXDLMSChippering.encrypt_aes_gcm(p, d))
            d = challenge.array()
        elif settings.authentication == Authentication.HIGH_ECDSA:
            key = _api_value(settings.cipher, "signing_key_pair", "signingKeyPair")
            if key:
                key = key[1]

            pub = _api_value(settings.cipher, "signing_key_pair", "signingKeyPair")
            if pub:
                pub = pub[0]
            if not key:
                key = _api_value(settings, "get_key", "getKey")(
                    CertificateType.DIGITAL_SIGNATURE,
                    _api_value(settings.cipher, "system_title", "systemTitle"),
                    True,
                )
                _api_slot(
                    settings.cipher, "signing_key_pair", "signingKeyPair"
                ).value = (pub, key)
            if not pub:
                pub = _api_value(settings, "get_key", "getKey")(
                    CertificateType.DIGITAL_SIGNATURE,
                    _api_value(settings, "source_system_title", "sourceSystemTitle"),
                    False,
                )
                _api_slot(
                    settings.cipher, "signing_key_pair", "signingKeyPair"
                ).value = (pub, key)
            if not key:
                raise ValueError("Signing key is not set.")
            print("Private signed key: " + _api_value(key, "to_hex", "toHex")())
            print(
                "Public signed key: "
                + _api_value(
                    _api_value(key, "get_public_key", "getPublicKey")(),
                    "to_hex",
                    "toHex",
                )()
            )
            sig = GXEcdsa(key)
            d = sig.sign(secret)
        return d

    #
    #      * Generates challenge.
    #      *
    #      * @param authentication
    #      * Used authentication.
    #      * @return Generated challenge.
    #
    @classmethod
    @_canonical_api("generateChallenge", "generate_challenge", "class", {}, "method")
    def generate_challenge(cls):
        #  Random challenge is 8 to 64 bytes.
        #  Texas Instruments accepts only 16 byte long challenge.
        #  For this reason challenge size is 16 bytes at the moment.
        """* Generates challenge. * * @param authentication * Used authentication. * @return Generated challenge."""
        len_ = 16
        result = [None] * len_
        pos = 0
        while pos != len_:
            result[pos] = random.randint(0, 255)
            pos += 1
        return result

    generateChallenge = _deprecated_method(
        generate_challenge, "generateChallenge", "generate_challenge"
    )
