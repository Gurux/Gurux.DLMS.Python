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

"""Public protocol APIs for GXDLMSChippering; obsolete spellings remain compatible."""

from ._api_migration import _canonical_api, _deprecated_method

from .enums.Security import Security
from .GXByteBuffer import GXByteBuffer
from .CountType import CountType
from .objects.enums.SecuritySuite import SecuritySuite
from .GXDLMSChipperingStream import GXDLMSChipperingStream
from .internal._GXCommon import _GXCommon
from .enums.Command import Command
from .enums.CryptoKeyType import CryptoKeyType
from .enums.Standard import Standard
from .GXDLMSExceptionResponse import GXDLMSExceptionResponse
from .enums import StateError, ExceptionServiceError
from .GXCryptoKeyParameter import GXCryptoKeyParameter


# pylint: disable=too-many-instance-attributes,too-many-public-methods
class GXDLMSChippering:
    #
    #      * Get nonse from frame counter and system title.
    #      * @param invocationCounter Invocation counter.
    #      * @param systemTitle System title.
    #      * @return Generated nonse.
    #
    """Protocol state and operations for GXDLMSChippering."""

    @classmethod
    @_canonical_api(
        "getNonse",
        "get_nonse",
        "class",
        {"invocationCounter": "invocation_counter", "systemTitle": "system_title"},
        "method",
    )
    def get_nonse(cls, invocation_counter, system_title):
        """* Get nonse from frame counter and system title. * @param invocationCounter Invocation counter. * @param systemTitle System title. * @return Generated nonse."""
        nonce = bytearray(12)
        nonce[0:8] = system_title
        nonce[8] = (invocation_counter >> 24) & 0xFF
        nonce[9] = (invocation_counter >> 16) & 0xFF
        nonce[10] = (invocation_counter >> 8) & 0xFF
        nonce[11] = invocation_counter & 0xFF
        return nonce

    getNonse = _deprecated_method(get_nonse, "getNonse", "get_nonse")

    @classmethod
    @_canonical_api(
        "encryptAesGcm",
        "encrypt_aes_gcm",
        "class",
        {"plainText": "plain_text"},
        "method",
    )
    def encrypt_aes_gcm(cls, p, plain_text):
        """Execute the encrypt aes gcm operation using the supplied protocol state."""
        if isinstance(plain_text, GXByteBuffer):
            plain_text = plain_text.array()
        p.count_tag = None
        data = GXByteBuffer()
        tag = p.security | p.security_suite
        if p.broadcast:
            tag |= 0x40
        if p.compression:
            tag |= 0x80
        if p.type_ == CountType.PACKET:
            data.set_uint8(tag)
        tmp = bytearray(4)
        invocationCounter = p.invocation_counter
        tmp[0] = (invocationCounter >> 24) & 0xFF
        tmp[1] = (invocationCounter >> 16) & 0xFF
        tmp[2] = (invocationCounter >> 8) & 0xFF
        tmp[3] = invocationCounter & 0xFF
        aad = cls.get_authenticated_data(p, tag, plain_text)
        iv = cls.get_nonse(invocationCounter, p.system_title)
        gcm = GXDLMSChipperingStream(
            p.security,
            True,
            p.block_cipher_key,
            aad,
            iv,
            None,
        )
        #  Encrypt the secret message
        if p.security != Security.AUTHENTICATION:
            gcm.write(plain_text)
        ciphertext = gcm.flush_final_block()
        if p.security == Security.AUTHENTICATION:
            if p.type_ == CountType.PACKET:
                data.set(tmp)
            if (p.type_ & CountType.DATA) != 0:
                data.set(plain_text)
            if (p.type_ & CountType.TAG) != 0:
                p.count_tag = gcm.tag
                data.set(p.count_tag)
        elif p.security == Security.ENCRYPTION:
            if p.type_ == CountType.PACKET:
                data.set(tmp)
            data.set(ciphertext)
        elif p.security == Security.AUTHENTICATION_ENCRYPTION:
            if p.type_ == CountType.PACKET:
                data.set(tmp)
            if (p.type_ & CountType.DATA) != 0:
                data.set(ciphertext)
            if (p.type_ & CountType.TAG) != 0:
                p.count_tag = gcm.tag
                data.set(p.count_tag)
        else:
            raise ValueError("security")
        if p.type_ == CountType.PACKET:
            tmp2 = GXByteBuffer(10 + len(data))
            tmp2.set_uint8(p.tag)
            if p.tag in (
                Command.GENERAL_GLO_CIPHERING,
                Command.GENERAL_DED_CIPHERING,
                Command.DATA_NOTIFICATION,
            ):
                if not p.ignore_system_title:
                    _GXCommon.set_object_count(len(p.system_title), tmp2)
                    tmp2.set(p.system_title)
                else:
                    tmp2.set_uint8(0)
            _GXCommon.set_object_count(len(data), tmp2)
            tmp2.set(data, 0, len(data))
            data = tmp2
        crypted = data.array()
        return crypted

    encryptAesGcm = _deprecated_method(
        encrypt_aes_gcm, "encryptAesGcm", "encrypt_aes_gcm"
    )

    @classmethod
    @_canonical_api(
        "getAuthenticatedData",
        "get_authenticated_data",
        "class",
        {"plainText": "plain_text"},
        "method",
    )
    def get_authenticated_data(cls, p, sc, plain_text):
        """Return the current authenticated data value."""
        data = GXByteBuffer()
        if p.security == Security.AUTHENTICATION:
            data.set_uint8(sc)
            data.set(p.authentication_key)
            data.set(plain_text)
        elif p.security == Security.AUTHENTICATION_ENCRYPTION:
            data.set_uint8(sc)
            data.set(p.authentication_key)
            if p.security_suite != SecuritySuite.SUITE_0 and p.recipient_system_title:
                #  transaction-id
                transactionId = GXByteBuffer()
                transactionId.set_uint64(p.invocation_counter)
                data.set_uint8(8)
                data.set(transactionId)
                #  originator-system-title
                _GXCommon.set_object_count(len(p.system_title), data)
                data.set(p.system_title)
                #  recipient-system-title
                _GXCommon.set_object_count(
                    len(p.recipient_system_title),
                    data,
                )
                data.set(p.recipient_system_title)
                #  date-time not present
                data.set_uint8(0)
                #  other-information not present
                data.set_uint8(0)
        elif p.security == Security.ENCRYPTION:
            data.set(p.authentication_key)
        return data.array()

    getAuthenticatedData = _deprecated_method(
        get_authenticated_data, "getAuthenticatedData", "get_authenticated_data"
    )

    #
    #      * Decrypt data.
    #      *
    #      * @param c
    #      * Cipher settings.
    #      * @param p
    #      * GMAC Parameter.
    #      * @return Encrypted data.
    #
    @classmethod
    @_canonical_api("decryptAesGcm", "decrypt_aes_gcm", "class", {}, "method")
    def decrypt_aes_gcm(cls, settings, p, data):
        """* Decrypt data. * * @param c * Cipher settings. * @param p * GMAC Parameter. * @return Encrypted data."""
        # pylint: disable=too-many-locals
        if not data or len(data) - data.position < 2:
            raise ValueError("cryptedData")
        tmp = []
        len_ = 0
        cmd = data.get_uint8()
        if cmd in (Command.GENERAL_GLO_CIPHERING, Command.GENERAL_DED_CIPHERING):
            len_ = _GXCommon.get_object_count(data)
            if len_ != 0:
                title = bytearray(len_)
                data.get(title)
                p.system_title = title
                if p.xml and p.xml.comments:
                    p.xml.append_comment(
                        _GXCommon.system_title_to_string(
                            Standard.DLMS,
                            p.system_title,
                            True,
                        )
                    )
        elif cmd in (
            Command.GENERAL_CIPHERING,
            Command.GLO_INITIATE_REQUEST,
            Command.GLO_INITIATE_RESPONSE,
            Command.GLO_READ_REQUEST,
            Command.GLO_READ_RESPONSE,
            Command.GLO_WRITE_REQUEST,
            Command.GLO_WRITE_RESPONSE,
            Command.GLO_GET_REQUEST,
            Command.GLO_GET_RESPONSE,
            Command.GLO_SET_REQUEST,
            Command.GLO_SET_RESPONSE,
            Command.GLO_METHOD_REQUEST,
            Command.GLO_METHOD_RESPONSE,
            Command.GLO_EVENT_NOTIFICATION,
            Command.DED_GET_REQUEST,
            Command.DED_GET_RESPONSE,
            Command.DED_SET_REQUEST,
            Command.DED_SET_RESPONSE,
            Command.DED_METHOD_REQUEST,
            Command.DED_METHOD_RESPONSE,
            Command.DED_EVENT_NOTIFICATION,
            Command.DED_READ_REQUEST,
            Command.DED_READ_RESPONSE,
            Command.DED_WRITE_REQUEST,
            Command.DED_WRITE_RESPONSE,
            Command.GLO_CONFIRMED_SERVICE_ERROR,
            Command.DED_CONFIRMED_SERVICE_ERROR,
        ):
            pass
        else:
            raise ValueError("cryptedData")
        value = 0
        transactionId = 0
        if cmd == Command.GENERAL_CIPHERING:
            len_ = _GXCommon.get_object_count(data)
            tmp = bytearray(len_)
            data.get(tmp)
            t = GXByteBuffer(tmp)
            transactionId = t.get_int64()
            len_ = _GXCommon.get_object_count(data)
            tmp = bytearray(len_)
            data.get(tmp)
            p.setSystemTitle(tmp)
            len_ = _GXCommon.get_object_count(data)
            tmp = bytearray(len_)
            data.get(tmp)
            p.setRecipientSystemTitle(tmp)
            #  Get date time.
            len_ = _GXCommon.get_object_count(data)
            if len_ != 0:
                tmp = bytearray(len_)
                data.get(tmp)
                p.date_time = tmp
            #  other-information
            len_ = data.get_uint8()
            if len_ != 0:
                tmp = bytearray(len_)
                data.get(tmp)
                p.other_information = tmp
            #  KeyInfo OPTIONAL
            len_ = data.get_uint8()
            #  AgreedKey CHOICE tag.
            data.get_uint8()
            #  key-parameters
            len_ = data.get_uint8()
            value = data.get_uint8()
            p.setKeyParameters(value)
            if value == 1:
                #  KeyAgreement.ONE_PASS_DIFFIE_HELLMAN
                #  key-ciphered-data
                len_ = _GXCommon.get_object_count(data)
                tmp = bytearray(len_)
                data.get(tmp)
                p.key_ciphered_data = tmp
            elif value == 2:
                #  KeyAgreement.STATIC_UNIFIED_MODEL
                len_ = _GXCommon.get_object_count(data)
                if len_ != 0:
                    raise ValueError("Invalid key parameters")
            else:
                raise ValueError("key-parameters")
        len_ = _GXCommon.get_object_count(data)
        p.ciphered_content = data.remaining()
        sc = data.get_uint8()
        security = (Security)(sc & 0x30)
        p.security_suite = (SecuritySuite)(sc & 0x3)
        p.security = security
        p.compression = bool(sc & 0x80)
        if sc & 0x40 != 0:
            key = getattr(settings.cipher, "broadcast_block_cipher_key", None)
            if not key:
                raise GXDLMSExceptionResponse(
                    StateError.SERVICE_NOT_ALLOWED,
                    ExceptionServiceError.DECIPHERING_ERROR,
                    0,
                )
            p.broadcast = True
            p.block_cipher_key = key
        invocationCounter = data.get_uint32()
        p.invocation_counter = invocationCounter
        if not p.authentication_key or not p.block_cipher_key:
            args = GXCryptoKeyParameter()
            args.invocation_counter = invocationCounter
            args.system_title = p.system_title
            args.security_suite = p.security_suite
            if not p.block_cipher_key:
                args.key_type |= CryptoKeyType.BLOCK_CIPHER
            if not p.authentication_key:
                args.key_type |= CryptoKeyType.AUTHENTICATION
            settings.get_key2(args)
            if len(args.block_cipher_key) != 16 and len(args.block_cipher_key) != 32:
                raise ValueError("Invalid Block cipher key.")
            p.block_cipher_key = args.block_cipher_key
            if (
                len(args.authentication_key) != 16
                and len(args.authentication_key) != 32
            ):
                raise ValueError("Invalid authentication key.")
            p.authentication_key = args.authentication_key

        tag = bytearray(12)
        encryptedData = None
        if security == Security.AUTHENTICATION:
            len_ = len(data) - data.position - 12
            encryptedData = bytearray(len_)
            data.get(encryptedData)
            data.get(tag)
            #  Check tag.
            cls.encrypt_aes_gcm(p, encryptedData)
            if not GXDLMSChipperingStream.tags_equals(tag, p.count_tag):
                if transactionId != 0:
                    p.setInvocationCounter(transactionId)
                if not p.xml:
                    raise ValueError("Decrypt failed. Invalid tag.")
                p.xml.append_comment("Decrypt failed. Invalid tag.")
                raise ValueError("Decrypt failed. Invalid tag.")
            return encryptedData
        ciphertext = None
        if security == Security.ENCRYPTION:
            len_ = len(data) - data.position
            ciphertext = bytearray(len_)
            data.get(ciphertext)
        elif security == Security.AUTHENTICATION_ENCRYPTION:
            len_ = len(data) - data.position - 12
            ciphertext = bytearray(len_)
            data.get(ciphertext)
            data.get(tag)
        sc = p.security | p.security_suite
        if p.broadcast:
            sc |= 0x40
        if p.compression:
            sc |= 0x80
        aad = cls.get_authenticated_data(p, sc, ciphertext)
        iv = cls.get_nonse(invocationCounter, p.system_title)
        gcm = GXDLMSChipperingStream(
            security,
            False,
            p.block_cipher_key,
            aad,
            iv,
            tag,
        )
        gcm.write(ciphertext)
        if transactionId != 0:
            p.setInvocationCounter(transactionId)
        return gcm.flush_final_block()

    decryptAesGcm = _deprecated_method(
        decrypt_aes_gcm, "decryptAesGcm", "decrypt_aes_gcm"
    )
