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

import os
import hashlib

from ._api_migration import _canonical_api, _deprecated_method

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
            d = hashlib.md5(bytes(d)).digest()
        elif settings.authentication == Authentication.HIGH_SHA1:
            d = hashlib.sha1(bytes(d)).digest()
        elif settings.authentication == Authentication.HIGH_SHA256:
            d = hashlib.sha256(bytes(d)).digest()
        elif settings.authentication == Authentication.HIGH_GMAC:
            #  SC is always Security.Authentication.
            p = AesGcmParameter(
                0,
                secret,
                cipher.block_cipher_key,
                cipher.authentication_key,
            )
            p.security = Security.AUTHENTICATION
            p.security_suite = cipher.security_suite
            p.invocation_counter = ic
            p.type_ = CountType.TAG
            challenge.clear()
            challenge.set_uint8(Security.AUTHENTICATION | cipher.security_suite)
            challenge.set_uint32(p.invocation_counter)
            challenge.set(GXDLMSChippering.encrypt_aes_gcm(p, d))
            d = challenge.array()
        elif settings.authentication == Authentication.HIGH_ECDSA:
            key = settings.cipher.signing_key_pair
            if key:
                key = key[1]

            pub = settings.cipher.signing_key_pair
            if pub:
                pub = pub[0]
            if not key:
                key = settings.get_key(
                    CertificateType.DIGITAL_SIGNATURE,
                    settings.cipher.system_title,
                    True,
                )
                settings.cipher.signing_key_pair = (pub, key)
            if not pub:
                pub = settings.get_key(
                    CertificateType.DIGITAL_SIGNATURE,
                    settings.source_system_title,
                    False,
                )
                settings.cipher.signing_key_pair = (pub, key)
            if not key:
                raise ValueError("Signing key is not set.")
            print("Private signed key: " + key.to_hex())
            print("Public signed key: " + key.get_public_key().to_hex())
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
        result = list(os.urandom(len_))
        return result

    generateChallenge = _deprecated_method(
        generate_challenge, "generateChallenge", "generate_challenge"
    )
