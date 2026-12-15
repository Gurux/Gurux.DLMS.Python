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
"""Public protocol APIs for _GXAPDU; obsolete spellings remain compatible."""

from __future__ import print_function

from ._api_migration import (
    _api_slot,
    _api_value,
    _canonical_api,
    _deprecated_method,
    _keyword_aliases,
)


from .GXDLMSInsufficientDataException import GXDLMSInsufficientDataException
from .enums import (
    BerType,
    PduType,
    Authentication,
    Command,
    AssociationResult,
    SourceDiagnostic,
    Service,
    AcseServiceProvider,
)
from .ConfirmedServiceError import ConfirmedServiceError
from .GXDLMSConfirmedServiceError import GXDLMSConfirmedServiceError
from .internal._GXCommon import _GXCommon
from .GXByteBuffer import GXByteBuffer
from .GXDLMSException import GXDLMSException
from .TranslatorTags import TranslatorTags
from .enums.TranslatorOutputType import TranslatorOutputType
from .TranslatorSimpleTags import TranslatorSimpleTags
from .TranslatorGeneralTags import TranslatorGeneralTags
from .ServiceError import ServiceError
from .TranslatorStandardTags import TranslatorStandardTags
from .enums.Security import Security
from .AesGcmParameter import AesGcmParameter
from .GXCiphering import GXCiphering


#
# The services to access the attributes and methods of COSEM objects are
# determined on DLMS/COSEM Application layer.  The services are carried by
# Application Protocol Data Units (APDUs).
# <p />
# In DLMS/COSEM the meter is primarily a server, and the controlling system
# is
# a client.  Also unsolicited (received without a request) messages are
# available.
# pylint: disable=too-many-public-methods
class _GXAPDU:
    #
    # Retrieves the string that indicates the level of authentication, if any.
    #
    """Protocol state and operations for _GXAPDU."""

    @classmethod
    @_canonical_api(
        "getAuthenticationString",
        "get_authentication_string",
        "class",
        {"ignoreAcse": "ignore_acse"},
        "method",
    )
    def get_authentication_string(cls, settings, data, ignore_acse):
        """Retrieves the string that indicates the level of authentication, if any."""
        if settings.authentication != Authentication.NONE or (
            not ignore_acse
            and settings.cipher
            and settings.cipher.security != Security.NONE
        ):
            #  Add sender ACSE-requirements field component.
            _api_value(data, "set_uint8", "setUInt8")(
                BerType.CONTEXT | PduType.SENDER_ACSE_REQUIREMENTS
            )
            _api_value(data, "set_uint8", "setUInt8")(2)
            _api_value(data, "set_uint8", "setUInt8")(
                BerType.BIT_STRING | BerType.OCTET_STRING
            )
            _api_value(data, "set_uint8", "setUInt8")(0x80)
            _api_value(data, "set_uint8", "setUInt8")(
                BerType.CONTEXT | PduType.MECHANISM_NAME
            )
            #  Len
            _api_value(data, "set_uint8", "setUInt8")(7)
            #  OBJECT IDENTIFIER
            p = [
                int(0x60),
                int(0x85),
                int(0x74),
                0x05,
                0x08,
                0x02,
                settings.authentication,
            ]
            data.set(p)
        #  If authentication is used.
        if settings.authentication != Authentication.NONE:
            #  Add Calling authentication information.
            len_ = 0
            callingAuthenticationValue = None
            if settings.authentication == Authentication.LOW:
                if settings.password:
                    callingAuthenticationValue = settings.password
            else:
                callingAuthenticationValue = _api_value(
                    settings, "client_to_server_challenge", "ctoSChallenge"
                )
            #  0xAC
            _api_value(data, "set_uint8", "setUInt8")(
                BerType.CONTEXT
                | BerType.CONSTRUCTED
                | PduType.CALLING_AUTHENTICATION_VALUE
            )
            #  Len
            if callingAuthenticationValue:
                len_ = len(callingAuthenticationValue)
            _api_value(data, "set_uint8", "setUInt8")((2 + len_))
            #  Add authentication information.
            _api_value(data, "set_uint8", "setUInt8")(BerType.CONTEXT)
            #  Len.
            _api_value(data, "set_uint8", "setUInt8")(len_)
            if len_ != 0:
                data.set(callingAuthenticationValue)

    getAuthenticationString = _deprecated_method(
        get_authentication_string,
        "getAuthenticationString",
        "get_authentication_string",
    )

    #
    # Code application context name.
    #
    # @param settings
    #            DLMS settings.
    # @param data
    #            Byte buffer where data is saved.
    # @param cipher
    #            Is ciphering settings.
    #
    @classmethod
    @_canonical_api(
        "generateApplicationContextName",
        "generate_application_context_name",
        "class",
        {},
        "method",
    )
    def generate_application_context_name(cls, settings, data, cipher):
        #  ProtocolVersion
        """Code application context name. DLMS settings. Byte buffer where data is saved. Is ciphering settings."""
        if _api_value(settings, "protocol_version", "protocolVersion"):
            len_ = len(_api_value(settings, "protocol_version", "protocolVersion"))
            _api_value(data, "set_uint8", "setUInt8")(
                BerType.CONTEXT | PduType.PROTOCOL_VERSION
            )
            _api_value(data, "set_uint8", "setUInt8")(2)
            _api_value(data, "set_uint8", "setUInt8")(8 - len_)
            _GXCommon.set_bit_string(
                data, _api_value(settings, "protocol_version", "protocolVersion"), False
            )
        #  Application context name tag
        _api_value(data, "set_uint8", "setUInt8")(
            (BerType.CONTEXT | BerType.CONSTRUCTED | PduType.APPLICATION_CONTEXT_NAME)
        )
        #  Len
        _api_value(data, "set_uint8", "setUInt8")(0x09)
        _api_value(data, "set_uint8", "setUInt8")(BerType.OBJECT_IDENTIFIER)
        #  Len
        _api_value(data, "set_uint8", "setUInt8")(0x07)
        ciphered = cipher and _api_value(cipher, "is_ciphered", "isCiphered")()
        _api_value(data, "set_uint8", "setUInt8")(0x60)
        _api_value(data, "set_uint8", "setUInt8")(0x85)
        _api_value(data, "set_uint8", "setUInt8")(0x74)
        _api_value(data, "set_uint8", "setUInt8")(0x5)
        _api_value(data, "set_uint8", "setUInt8")(0x8)
        _api_value(data, "set_uint8", "setUInt8")(0x1)
        if _api_value(
            settings, "get_use_logical_name_referencing", "getUseLogicalNameReferencing"
        )():
            if ciphered:
                _api_value(data, "set_uint8", "setUInt8")(3)
            else:
                _api_value(data, "set_uint8", "setUInt8")(1)
        else:
            if ciphered:
                _api_value(data, "set_uint8", "setUInt8")(4)
            else:
                _api_value(data, "set_uint8", "setUInt8")(2)

        #  Add system title.
        if not _api_value(settings, "is_server", "isServer") and (
            ciphered
            or settings.authentication
            in (
                Authentication.HIGH_GMAC,
                Authentication.HIGH_SHA256,
                Authentication.HIGH_ECDSA,
            )
        ):
            if len(_api_value(cipher, "system_title", "systemTitle")) != 8:
                raise ValueError("SystemTitle")
            #  Add calling-AP-title
            _api_value(data, "set_uint8", "setUInt8")(
                (BerType.CONTEXT | BerType.CONSTRUCTED | PduType.CALLING_AP_TITLE)
            )
            #  LEN
            _api_value(data, "set_uint8", "setUInt8")(
                2 + len(_api_value(cipher, "system_title", "systemTitle"))
            )
            _api_value(data, "set_uint8", "setUInt8")(BerType.OCTET_STRING)
            #  LEN
            _api_value(data, "set_uint8", "setUInt8")(
                len(_api_value(cipher, "system_title", "systemTitle"))
            )
            data.set(_api_value(cipher, "system_title", "systemTitle"))
        #  Add CallingAEInvocationId.
        if (
            not _api_value(settings, "is_server", "isServer")
            and _api_value(settings, "user_id", "userId") != -1
        ):
            _api_value(data, "set_uint8", "setUInt8")(
                BerType.CONTEXT | BerType.CONSTRUCTED | PduType.CALLING_AE_INVOCATION_ID
            )
            #  LEN
            _api_value(data, "set_uint8", "setUInt8")(3)
            _api_value(data, "set_uint8", "setUInt8")(BerType.INTEGER)
            #  LEN
            _api_value(data, "set_uint8", "setUInt8")(1)
            _api_value(data, "set_uint8", "setUInt8")(
                _api_value(settings, "user_id", "userId")
            )

    generateApplicationContextName = _deprecated_method(
        generate_application_context_name,
        "generateApplicationContextName",
        "generate_application_context_name",
    )

    # Reserved for internal use.
    @classmethod
    @_canonical_api(
        "getConformanceToArray", "get_conformance_to_array", "class", {}, "method"
    )
    def get_conformance_to_array(cls, data):
        """Reserved for internal use."""
        ret = _GXCommon.swap_bits(_api_value(data, "get_uint8", "getUInt8")())
        ret |= _GXCommon.swap_bits(_api_value(data, "get_uint8", "getUInt8")()) << 8
        ret |= _GXCommon.swap_bits(_api_value(data, "get_uint8", "getUInt8")()) << 16
        return ret

    getConformanceToArray = _deprecated_method(
        get_conformance_to_array, "getConformanceToArray", "get_conformance_to_array"
    )

    # Reserved for internal use.
    @classmethod
    @_canonical_api(
        "setConformanceToArray", "set_conformance_to_array", "class", {}, "method"
    )
    def set_conformance_to_array(cls, value, data):
        """Reserved for internal use."""
        _api_value(data, "set_uint8", "setUInt8")(
            _GXCommon.swap_bits(int(value) & 0xFF)
        )
        _api_value(data, "set_uint8", "setUInt8")(
            _GXCommon.swap_bits((int(value) >> 8) & 0xFF)
        )
        _api_value(data, "set_uint8", "setUInt8")(
            _GXCommon.swap_bits((int(value) >> 16) & 0xFF)
        )

    setConformanceToArray = _deprecated_method(
        set_conformance_to_array, "setConformanceToArray", "set_conformance_to_array"
    )

    #
    # Generate User information initiate request.
    #
    # @param settings
    #            DLMS settings.
    # @param cipher
    # @param data
    #
    @classmethod
    @_canonical_api("getInitiateRequest", "get_initiate_request", "class", {}, "method")
    def get_initiate_request(cls, settings, data):
        #  Tag for xDLMS-Initiate request
        """Generate User information initiate request. DLMS settings."""
        _api_value(data, "set_uint8", "setUInt8")(Command.INITIATE_REQUEST)
        #  Usage field for the response allowed component.
        #  Usage field for dedicated-key component.
        if (
            not settings.cipher
            or settings.cipher.security == Security.NONE
            or not _api_value(settings.cipher, "dedicated_key", "dedicatedKey")
        ):
            #  Not used
            _api_value(data, "set_uint8", "setUInt8")(0x00)
        else:
            _api_value(data, "set_uint8", "setUInt8")(1)
            _GXCommon.set_object_count(
                len(_api_value(settings.cipher, "dedicated_key", "dedicatedKey")), data
            )
            data.set(_api_value(settings.cipher, "dedicated_key", "dedicatedKey"))
        #  encoding of the response-allowed component (BOOLEAN DEFAULT TRUE)
        #  usage flag (FALSE, default value TRUE conveyed)
        _api_value(data, "set_uint8", "setUInt8")(0)
        #  Usage field of the proposed-quality-of-service component.  Not used
        if _api_value(settings, "quality_of_service", "qualityOfService") == 0:
            _api_value(data, "set_uint8", "setUInt8")(0x00)
        else:
            _api_value(data, "set_uint8", "setUInt8")(0x01)
            _api_value(data, "set_uint8", "setUInt8")(
                _api_value(settings, "quality_of_service", "qualityOfService")
            )

        _api_value(data, "set_uint8", "setUInt8")(
            _api_value(settings, "dlms_version", "dlmsVersion")
        )
        #  Tag for conformance block
        _api_value(data, "set_uint8", "setUInt8")(0x5F)
        _api_value(data, "set_uint8", "setUInt8")(0x1F)
        #  length of the conformance block
        _api_value(data, "set_uint8", "setUInt8")(0x04)
        #  encoding the number of unused bits in the bit string
        _api_value(data, "set_uint8", "setUInt8")(0x00)
        cls.set_conformance_to_array(
            _api_value(settings, "proposed_conformance", "proposedConformance"), data
        )
        _api_value(data, "set_uint16", "setUInt16")(
            _api_value(settings, "max_pdu_size", "maxPduSize")
        )

    getInitiateRequest = _deprecated_method(
        get_initiate_request, "getInitiateRequest", "get_initiate_request"
    )

    #
    # Generate user information.
    #
    # @param settings
    #            DLMS settings.
    # @param cipher
    # @param data
    #            Generated user information.
    #
    @classmethod
    @_canonical_api(
        "generateUserInformation",
        "generate_user_information",
        "class",
        {"encryptedData": "encrypted_data"},
        "method",
    )
    def generate_user_information(cls, settings, cipher, encrypted_data, data):
        """Generate user information. DLMS settings. Generated user information."""
        _api_value(data, "set_uint8", "setUInt8")(
            BerType.CONTEXT | BerType.CONSTRUCTED | PduType.USER_INFORMATION
        )
        if not cipher or not _api_value(cipher, "is_ciphered", "isCiphered")():
            #  Length for AARQ user field
            _api_value(data, "set_uint8", "setUInt8")(0x10)
            #  Coding the choice for user-information (Octet STRING, universal)
            _api_value(data, "set_uint8", "setUInt8")(BerType.OCTET_STRING)
            #  Length
            _api_value(data, "set_uint8", "setUInt8")(0)
            offset = len(data)
            cls.get_initiate_request(settings, data)
            _api_value(data, "set_uint8", "setUInt8")(len(data) - offset, offset - 1)
        else:
            if encrypted_data:
                #  Length for AARQ user field
                _api_value(data, "set_uint8", "setUInt8")(
                    int((4 + len(encrypted_data)))
                )
                #  Tag
                _api_value(data, "set_uint8", "setUInt8")(BerType.OCTET_STRING)
                _api_value(data, "set_uint8", "setUInt8")(
                    int((2 + len(encrypted_data)))
                )
                #  Coding the choice for user-information (Octet STRING,
                #  universal)
                _api_value(data, "set_uint8", "setUInt8")(
                    int(Command.GLO_INITIATE_REQUEST)
                )
                _api_value(data, "set_uint8", "setUInt8")(len(encrypted_data))
                data.set(encrypted_data)
            else:
                tmp = GXByteBuffer()
                cls.get_initiate_request(settings, tmp)
                p = AesGcmParameter(
                    Command.GLO_INITIATE_REQUEST,
                    _api_value(cipher, "system_title", "systemTitle"),
                    _api_value(cipher, "block_cipher_key", "blockCipherKey"),
                    _api_value(cipher, "authentication_key", "authenticationKey"),
                )
                p.security = cipher.security
                _api_slot(p, "security_suite", "securitySuite").value = _api_value(
                    cipher, "security_suite", "securitySuite"
                )
                _api_slot(p, "invocation_counter", "invocationCounter").value = (
                    _api_value(cipher, "invocation_counter", "invocationCounter")
                )
                crypted = GXCiphering.encrypt(p, tmp.array())
                _api_slot(cipher, "invocation_counter", "invocationCounter").value = (
                    1 + _api_value(cipher, "invocation_counter", "invocationCounter")
                )
                #  Length for AARQ user field
                _api_value(data, "set_uint8", "setUInt8")(2 + len(crypted))
                #  Coding the choice for user-information (Octet string,
                #  universal)
                _api_value(data, "set_uint8", "setUInt8")(BerType.OCTET_STRING)
                _api_value(data, "set_uint8", "setUInt8")(len(crypted))
                data.set(crypted)

    generateUserInformation = _deprecated_method(
        generate_user_information,
        "generateUserInformation",
        "generate_user_information",
    )

    #
    # Generates Aarq.
    #
    @classmethod
    @_canonical_api(
        "generateAarq",
        "generate_aarq",
        "class",
        {"encryptedData": "encrypted_data"},
        "method",
    )
    def generate_aarq(cls, settings, cipher, encrypted_data, data):
        #  AARQ APDU Tag
        """Execute the generate aarq operation using the supplied protocol state."""
        _api_value(data, "set_uint8", "setUInt8")(
            BerType.APPLICATION | BerType.CONSTRUCTED
        )
        #  Length is updated later.
        offset = len(data)
        _api_value(data, "set_uint8", "setUInt8")(0)
        # /////////////////////////////////////////
        #  Add Application context name.
        cls.generate_application_context_name(settings, data, cipher)
        cls.get_authentication_string(settings, data, encrypted_data)
        cls.generate_user_information(settings, cipher, encrypted_data, data)
        _api_value(data, "set_uint8", "setUInt8")((len(data) - offset - 1), offset)

    generateAarq = _deprecated_method(generate_aarq, "generateAarq", "generate_aarq")

    # pylint: disable=unused-variable
    @classmethod
    @_canonical_api("getConformance", "get_conformance", "class", {}, "method")
    def get_conformance(cls, value, xml):
        """Return the current conformance value."""
        tmp = 1
        if (
            _api_value(xml, "output_type", "outputType")
            == TranslatorOutputType.SIMPLE_XML
        ):
            for it in range(0, 24):
                if (tmp & value) != 0:
                    _api_value(xml, "append_line", "appendLine")(
                        TranslatorGeneralTags.CONFORMANCE_BIT,
                        "Name",
                        TranslatorSimpleTags.conformanceto_string(tmp),
                    )
                tmp = tmp << 1
        else:
            for it in range(0, 24):
                if (tmp & value) != 0:
                    xml.append(TranslatorStandardTags.conformanceto_string(tmp) + " ")
                tmp = tmp << 1

    getConformance = _deprecated_method(
        get_conformance, "getConformance", "get_conformance"
    )

    #
    # Parse User Information from PDU.
    #
    @classmethod
    @_canonical_api(
        "parseUserInformation", "parse_user_information", "class", {}, "method"
    )
    def parse_user_information(cls, settings, cipher, data, xml):
        """Parse User Information from PDU."""
        len_ = _api_value(data, "get_uint8", "getUInt8")()
        if len(data) - data.position < len_:
            if xml is None:
                raise GXDLMSInsufficientDataException(len_, data.available())
            _api_value(xml, "append_comment", "appendComment")(
                "Error: Invalid data size."
            )
        #  Encoding the choice for user information
        tag = _api_value(data, "get_uint8", "getUInt8")()
        if tag != 0x4:
            raise ValueError("Invalid tag.")
        len_ = _api_value(data, "get_uint8", "getUInt8")()
        if len(data) - data.position < len_:
            if not xml:
                raise GXDLMSInsufficientDataException(len_, data.available())
            _api_value(xml, "append_comment", "appendComment")(
                "Error: Invalid data size."
            )
        if (
            xml
            and _api_value(xml, "output_type", "outputType")
            == TranslatorOutputType.STANDARD_XML
        ):
            _api_value(xml, "append_line", "appendLine")(
                TranslatorGeneralTags.USER_INFORMATION,
                None,
                _api_value(data, "to_hex", "toHex")(False, data.position, len_),
            )
            data.position = data.position + len_
            return
        _GXAPDU.parse_initiate(False, settings, cipher, data, xml)

    parseUserInformation = _deprecated_method(
        parse_user_information, "parseUserInformation", "parse_user_information"
    )

    # pylint: disable=too-many-arguments,too-many-locals,unused-argument
    @classmethod
    @_keyword_aliases({"initiateRequest": "initiate_request"})
    def parse(cls, initiate_request, settings, cipher, data, xml, tag2):
        """Execute the parse operation using the supplied protocol state."""
        len_ = 0
        tmp2 = GXByteBuffer()
        _api_value(tmp2, "set_uint8", "setUInt8")(0)
        response = tag2 == Command.INITIATE_RESPONSE
        if response:
            if xml:
                #  <InitiateResponse>
                _api_value(xml, "append_start_tag", "appendStartTag")(
                    Command.INITIATE_RESPONSE
                )
            #  Optional usage field of the negotiated quality of service
            #  component
            tag = _api_value(data, "get_uint8", "getUInt8")()
            if tag != 0:
                len_ = _api_value(data, "get_uint8", "getUInt8")()
                data.position = data.position + len_
                if (
                    len_ == 0
                    and xml
                    and _api_value(xml, "output_type", "outputType")
                    == TranslatorOutputType.SIMPLE_XML
                ):
                    #  NegotiatedQualityOfService
                    _api_value(xml, "append_line", "appendLine")(
                        TranslatorGeneralTags.NEGOTIATED_QUALITY_OF_SERVICE,
                        "Value",
                        "00",
                    )
        elif tag2 == Command.INITIATE_REQUEST:
            if xml:
                _api_value(xml, "append_start_tag", "appendStartTag")(
                    Command.INITIATE_REQUEST
                )
            #  Optional usage field of the negotiated quality of service
            #  component
            tag = _api_value(data, "get_uint8", "getUInt8")()
            if tag != 0:
                len_ = _api_value(data, "get_uint8", "getUInt8")()
                tmp = bytearray(len_)
                data.get(tmp)
                if settings.is_server and (cipher is None or cipher.security==Security.NONE or len_ not in (16,32)):
                    raise GXDLMSConfirmedServiceError(ConfirmedServiceError.INITIATE_ERROR,ServiceError.INITIATE,0)
                if settings.cipher:
                    _api_value(settings.cipher, "set_dedicated_key", "setDedicatedKey")(
                        tmp
                    )
                if xml:
                    _api_value(xml, "append_line", "appendLine")(
                        TranslatorGeneralTags.DEDICATED_KEY,
                        None,
                        GXByteBuffer.hex(tmp, False),
                    )
            elif settings.cipher:
                _api_slot(settings.cipher, "dedicated_key", "dedicatedKey").value = None
            #  Optional usage field of the negotiated quality of service
            #  component
            tag = _api_value(data, "get_uint8", "getUInt8")()
            if tag != 0:
                len_ = _api_value(data, "get_uint8", "getUInt8")()
                if xml and (
                    initiate_request
                    or _api_value(xml, "output_type", "outputType")
                    == TranslatorOutputType.SIMPLE_XML
                ):
                    _api_value(xml, "append_line", "appendLine")(
                        TranslatorGeneralTags.PROPOSED_QUALITY_OF_SERVICE,
                        None,
                        str(len_),
                    )
            else:
                if (
                    xml
                    and _api_value(xml, "output_type", "outputType")
                    == TranslatorOutputType.STANDARD_XML
                ):
                    _api_value(xml, "append_line", "appendLine")(
                        TranslatorTags.RESPONSE_ALLOWED, None, "true"
                    )
            #  Optional usage field of the proposed quality of service
            #  component
            tag = _api_value(data, "get_uint8", "getUInt8")()
            #  Skip if used.
            settings.quality_of_service=data.get_int8() if tag else 0
        elif tag2 == Command.CONFIRMED_SERVICE_ERROR:
            if xml:
                _api_value(xml, "append_start_tag", "appendStartTag")(
                    Command.CONFIRMED_SERVICE_ERROR
                )
                if (
                    _api_value(xml, "output_type", "outputType")
                    == TranslatorOutputType.STANDARD_XML
                ):
                    _api_value(data, "get_uint8", "getUInt8")()
                    _api_value(xml, "append_start_tag", "appendStartTag")(
                        TranslatorTags.INITIATE_ERROR
                    )
                    type_ = ServiceError(_api_value(data, "get_uint8", "getUInt8")())
                    str_ = TranslatorStandardTags.service_error_to_string(type_)
                    value = TranslatorStandardTags.get_service_error_value(
                        type_, int(_api_value(data, "get_uint8", "getUInt8")())
                    )
                    _api_value(xml, "append_line", "appendLine")(
                        "x:" + str_, None, value
                    )
                    _api_value(xml, "append_end_tag", "appendEndTag")(
                        TranslatorTags.INITIATE_ERROR
                    )
                else:
                    _api_value(xml, "append_line", "appendLine")(
                        TranslatorTags.SERVICE,
                        "Value",
                        _api_value(xml, "integer_to_hex", "integerToHex")(
                            _api_value(data, "get_uint8", "getUInt8")(), 2
                        ),
                    )
                    type_ = ServiceError(_api_value(data, "get_uint8", "getUInt8")())
                    _api_value(xml, "append_start_tag", "appendStartTag")(
                        TranslatorTags.SERVICE_ERROR
                    )
                    _api_value(xml, "append_line", "appendLine")(
                        TranslatorSimpleTags.service_error_to_string(type_),
                        "Value",
                        TranslatorSimpleTags.get_service_error_value(
                            type_, int(_api_value(data, "get_uint8", "getUInt8")())
                        ),
                    )
                    _api_value(xml, "append_end_tag", "appendEndTag")(
                        TranslatorTags.SERVICE_ERROR
                    )
                _api_value(xml, "append_end_tag", "appendEndTag")(
                    Command.CONFIRMED_SERVICE_ERROR
                )
                return
            raise GXDLMSConfirmedServiceError(
                ConfirmedServiceError(_api_value(data, "get_uint8", "getUInt8")()),
                ServiceError(_api_value(data, "get_uint8", "getUInt8")()),
                _api_value(data, "get_uint8", "getUInt8")(),
            )
        else:
            if xml:
                _api_value(xml, "append_comment", "appendComment")(
                    "Error: Failed to descypt data."
                )
                data.position = len(data)
                return
            raise ValueError("Invalid tag.")
        #  Get DLMS version number.
        if not response:
            _api_slot(settings, "dlms_version", "dlmsVersion").value = _api_value(
                data, "get_uint8", "getUInt8"
            )()
            if _api_value(settings, "dlms_version", "dlmsVersion") != 6:
                if not _api_value(settings, "is_server", "isServer"):
                    raise ValueError("Invalid DLMS version number.")
            #  ProposedDlmsVersionNumber
            if xml and (
                initiate_request
                or _api_value(xml, "output_type", "outputType")
                == TranslatorOutputType.SIMPLE_XML
            ):
                _api_value(xml, "append_line", "appendLine")(
                    TranslatorGeneralTags.PROPOSED_DLMS_VERSION_NUMBER,
                    "Value",
                    _api_value(xml, "integer_to_hex", "integerToHex")(
                        _api_value(settings, "dlms_version", "dlmsVersion"), 2
                    ),
                )
        else:
            if _api_value(data, "get_uint8", "getUInt8")() != 6:
                raise ValueError("Invalid DLMS version number.")
            if xml and (
                initiate_request
                or _api_value(xml, "output_type", "outputType")
                == TranslatorOutputType.SIMPLE_XML
            ):
                _api_value(xml, "append_line", "appendLine")(
                    TranslatorGeneralTags.NEGOTIATED_DLMS_VERSION_NUMBER,
                    "Value",
                    _api_value(xml, "integer_to_hex", "integerToHex")(
                        _api_value(settings, "dlms_version", "dlmsVersion"), 2
                    ),
                )
        #  Tag for conformance block
        tag = _api_value(data, "get_uint8", "getUInt8")()
        if tag != 0x5F:
            raise ValueError("Invalid tag.")
        #  Old Way...
        if _api_value(data, "get_uint8", "getUInt8")(data.position) == 0x1F:
            _api_value(data, "get_uint8", "getUInt8")()
        len_ = _api_value(data, "get_uint8", "getUInt8")()
        #  The number of unused bits in the bit string.
        tag = _api_value(data, "get_uint8", "getUInt8")()
        v = cls.get_conformance_to_array(data)
        if _api_value(settings, "is_server", "isServer"):
            _api_slot(
                settings, "negotiated_conformance", "negotiatedConformance"
            ).value = v & _api_value(
                settings, "proposed_conformance", "proposedConformance"
            )
            if xml:
                _api_value(xml, "append_start_tag", "appendStartTag")(
                    TranslatorGeneralTags.PROPOSED_CONFORMANCE
                )
                cls.get_conformance(v, xml)
        else:
            if xml:
                _api_value(xml, "append_start_tag", "appendStartTag")(
                    TranslatorGeneralTags.NEGOTIATED_CONFORMANCE
                )
                cls.get_conformance(v, xml)
            _api_slot(
                settings, "negotiated_conformance", "negotiatedConformance"
            ).value = v
        if not response:
            #  Proposed max PDU size.
            pdu = _api_value(data, "get_uint16", "getUInt16")()
            _api_slot(settings, "max_pdu_size", "maxPduSize").value = pdu
            if xml:
                #  ProposedConformance closing
                if (
                    _api_value(xml, "output_type", "outputType")
                    == TranslatorOutputType.SIMPLE_XML
                ):
                    _api_value(xml, "append_end_tag", "appendEndTag")(
                        TranslatorGeneralTags.PROPOSED_CONFORMANCE
                    )
                elif initiate_request:
                    xml.append(TranslatorGeneralTags.PROPOSED_CONFORMANCE, False)
                #  ProposedMaxPduSize
                _api_value(xml, "append_line", "appendLine")(
                    TranslatorGeneralTags.PROPOSED_MAX_PDU_SIZE,
                    "Value",
                    _api_value(xml, "integer_to_hex", "integerToHex")(pdu, 4),
                )
            #  If client asks too high PDU.
            if pdu > _api_value(settings, "max_server_pdu_size", "maxServerPDUSize"):
                settings.setMaxPduSize = _api_value(
                    settings, "max_server_pdu_size", "maxServerPDUSize"
                )
        else:
            pdu = _api_value(data, "get_uint16", "getUInt16")()
            if xml is None and pdu < 64:
                raise GXDLMSConfirmedServiceError(
                    ConfirmedServiceError.INITIATE_ERROR,
                    ServiceError.SERVICE,
                    Service.PDU_SIZE,
                )
            #  Max PDU size.
            _api_slot(settings, "max_pdu_size", "maxPduSize").value = pdu
            if xml:
                #  NegotiatedConformance closing
                if (
                    _api_value(xml, "output_type", "outputType")
                    == TranslatorOutputType.SIMPLE_XML
                ):
                    _api_value(xml, "append_end_tag", "appendEndTag")(
                        TranslatorGeneralTags.NEGOTIATED_CONFORMANCE
                    )
                elif initiate_request:
                    xml.append(TranslatorGeneralTags.NEGOTIATED_CONFORMANCE, False)
                #  NegotiatedMaxPduSize
                _api_value(xml, "append_line", "appendLine")(
                    TranslatorGeneralTags.NEGOTIATED_MAX_PDU_SIZE,
                    "Value",
                    _api_value(xml, "integer_to_hex", "integerToHex")(
                        _api_value(settings, "max_pdu_size", "maxPduSize"), 4
                    ),
                )
        if response:
            #  VAA Name
            tag = _api_value(data, "get_uint16", "getUInt16")()
            if xml:
                if (
                    initiate_request
                    or _api_value(xml, "output_type", "outputType")
                    == TranslatorOutputType.SIMPLE_XML
                ):
                    _api_value(xml, "append_line", "appendLine")(
                        TranslatorGeneralTags.VAA_NAME,
                        "Value",
                        _api_value(xml, "integer_to_hex", "integerToHex")(tag, 4),
                    )
            if tag == 0x0007:
                if initiate_request:
                    _api_value(
                        settings,
                        "set_use_logical_name_referencing",
                        "setUseLogicalNameReferencing",
                    )(True)
                else:
                    #  If LN
                    if (
                        not _api_value(
                            settings,
                            "get_use_logical_name_referencing",
                            "getUseLogicalNameReferencing",
                        )()
                        and xml is None
                    ):
                        raise ValueError("Invalid VAA.")
            elif tag == 0xFA00:
                #  If SN
                if initiate_request:
                    _api_value(
                        settings,
                        "set_use_logical_name_referencing",
                        "setUseLogicalNameReferencing",
                    )(False)
                else:
                    if _api_value(
                        settings,
                        "get_use_logical_name_referencing",
                        "getUseLogicalNameReferencing",
                    )():
                        raise ValueError("Invalid VAA.")
            else:
                #  Unknown VAA.
                raise ValueError("Invalid VAA.")
            if xml:
                #  <InitiateResponse>
                _api_value(xml, "append_end_tag", "appendEndTag")(
                    Command.INITIATE_RESPONSE
                )
        elif xml:
            _api_value(xml, "append_end_tag", "appendEndTag")(Command.INITIATE_REQUEST)

    # pylint: disable=too-many-function-args, broad-except, too-many-arguments,
    # too-many-locals
    @classmethod
    @_canonical_api(
        "parseInitiate",
        "parse_initiate",
        "class",
        {"initiateRequest": "initiate_request"},
        "method",
    )
    def parse_initiate(cls, initiate_request, settings, cipher, data, xml):
        #  Tag for xDLMS-Initate.response
        """Execute the parse initiate operation using the supplied protocol state."""
        tag = _api_value(data, "get_uint8", "getUInt8")()
        originalPos = 0
        if tag in (
            Command.GLO_INITIATE_RESPONSE,
            Command.GLO_INITIATE_REQUEST,
            Command.DED_INITIATE_RESPONSE,
            Command.DED_INITIATE_REQUEST,
            Command.GENERAL_GLO_CIPHERING,
            Command.GENERAL_DED_CIPHERING,
        ):
            if xml:
                originalPos = data.position
                if tag in (
                    Command.GENERAL_GLO_CIPHERING,
                    Command.GENERAL_DED_CIPHERING,
                ):
                    cnt = _GXCommon.get_object_count(data)
                    st = bytearray(cnt)
                    data.get(st)
                else:
                    if tag in (
                        Command.GLO_INITIATE_REQUEST,
                        Command.DED_INITIATE_REQUEST,
                    ):
                        st = _api_value(settings.cipher, "system_title", "systemTitle")
                    else:
                        st = _api_value(
                            settings, "source_system_title", "sourceSystemTitle"
                        )
                cnt = _GXCommon.get_object_count(data)
                encrypted = bytearray(cnt)
                data.get(encrypted)
                if (
                    st
                    and cipher
                    and _api_value(cipher, "block_cipher_key", "blockCipherKey")
                    and _api_value(cipher, "authentication_key", "authenticationKey")
                    and xml.comments
                ):
                    pos = _api_value(xml, "get_xml_length", "getXmlLength")()
                    try:
                        data.position = originalPos - 1
                        p = AesGcmParameter(
                            0,
                            st,
                            _api_value(
                                settings.cipher, "block_cipher_key", "blockCipherKey"
                            ),
                            _api_value(
                                settings.cipher,
                                "authentication_key",
                                "authenticationKey",
                            ),
                        )
                        p.xml = xml
                        tmp = GXCiphering.decrypt(settings, p, data)
                        data.clear()
                        data.set(tmp)
                        _api_value(cipher, "set_security", "setSecurity")(p.security)
                        tag1 = _api_value(data, "get_uint8", "getUInt8")()
                        _api_value(xml, "start_comment", "startComment")(
                            "Decrypted data:"
                        )
                        _api_value(xml, "append_line", "appendLine")(
                            "Security: " + str(Security(p.security))
                        )
                        _api_value(xml, "append_line", "appendLine")(
                            "Invocation Counter: "
                            + str(
                                _api_value(p, "invocation_counter", "invocationCounter")
                            )
                        )
                        cls.parse(initiate_request, settings, cipher, data, xml, tag1)
                        _api_value(xml, "end_comment", "endComment")()
                    except Exception:
                        #  It's OK if this fails.
                        _api_value(xml, "set_xml_length", "setXmlLength")(pos)
                _api_value(xml, "append_line", "appendLine")(
                    tag, None, GXByteBuffer.hex(encrypted, False)
                )
                return
            data.position = data.position - 1
            p = AesGcmParameter(
                0,
                _api_value(settings, "source_system_title", "sourceSystemTitle"),
                _api_value(settings.cipher, "block_cipher_key", "blockCipherKey"),
                _api_value(settings.cipher, "authentication_key", "authenticationKey"),
            )
            tmp = GXCiphering.decrypt(settings, p, data)
            data.size = 0
            data.set(tmp)
            cipher.security = p.security
            _api_slot(cipher, "security_suite", "securitySuite").value = _api_value(
                p, "security_suite", "securitySuite"
            )
            tag = _api_value(data, "get_uint8", "getUInt8")()
        _GXAPDU.parse(initiate_request, settings, cipher, data, xml, tag)

    parseInitiate = _deprecated_method(
        parse_initiate, "parseInitiate", "parse_initiate"
    )

    #
    # Parse application context name.
    #
    # @param settings
    #            DLMS settings.
    # @param buff
    #            Received data.
    #
    # pylint: disable=too-many-boolean-expressions, too-many-return-statements
    @classmethod
    @_canonical_api(
        "parseApplicationContextName",
        "parse_application_context_name",
        "class",
        {},
        "method",
    )
    def parse_application_context_name(cls, settings, buff, xml):
        # Get length.
        """Parse application context name. DLMS settings. Received data."""
        len_ = _api_value(buff, "get_uint8", "getUInt8")()
        if len(buff) - buff.position < len_:
            raise GXDLMSInsufficientDataException(len_, buff.available())
        if _api_value(buff, "get_uint8", "getUInt8")() != 0x6:
            raise ValueError("Encoding failed. Not an Object ID.")
        if _api_value(settings, "is_server", "isServer") and settings.cipher:
            _api_value(settings.cipher, "set_security", "setSecurity")(Security.NONE)
        #  Object ID length.
        len_ = _api_value(buff, "get_uint8", "getUInt8")()
        tmp = bytearray(len_)
        buff.get(tmp)
        if len(tmp)!=7 or bytes(tmp[:6])!=bytes.fromhex('608574050801'):
            if xml:
                return False
            raise GXDLMSException(AssociationResult.PERMANENT_REJECTED,SourceDiagnostic.NOT_SUPPORTED)
        name = tmp[6]
        if xml:
            if name == 1:
                if (
                    _api_value(xml, "output_type", "outputType")
                    == TranslatorOutputType.SIMPLE_XML
                ):
                    _api_value(xml, "append_line", "appendLine")(
                        TranslatorGeneralTags.APPLICATION_CONTEXT_NAME, "Value", "LN"
                    )
                else:
                    _api_value(xml, "append_line", "appendLine")(
                        TranslatorGeneralTags.APPLICATION_CONTEXT_NAME, None, "1"
                    )
                _api_value(
                    settings,
                    "set_use_logical_name_referencing",
                    "setUseLogicalNameReferencing",
                )(True)
            elif name == 3:
                if (
                    _api_value(xml, "output_type", "outputType")
                    == TranslatorOutputType.SIMPLE_XML
                ):
                    _api_value(xml, "append_line", "appendLine")(
                        TranslatorGeneralTags.APPLICATION_CONTEXT_NAME,
                        "Value",
                        "LN_WITH_CIPHERING",
                    )
                else:
                    _api_value(xml, "append_line", "appendLine")(
                        TranslatorGeneralTags.APPLICATION_CONTEXT_NAME, None, "3"
                    )
                _api_value(
                    settings,
                    "set_use_logical_name_referencing",
                    "setUseLogicalNameReferencing",
                )(True)
            elif name == 2:
                if (
                    _api_value(xml, "output_type", "outputType")
                    == TranslatorOutputType.SIMPLE_XML
                ):
                    _api_value(xml, "append_line", "appendLine")(
                        TranslatorGeneralTags.APPLICATION_CONTEXT_NAME, "Value", "SN"
                    )
                else:
                    _api_value(xml, "append_line", "appendLine")(
                        TranslatorGeneralTags.APPLICATION_CONTEXT_NAME, None, "2"
                    )
                _api_value(
                    settings,
                    "set_use_logical_name_referencing",
                    "setUseLogicalNameReferencing",
                )(False)
            elif name == 4:
                if (
                    _api_value(xml, "output_type", "outputType")
                    == TranslatorOutputType.SIMPLE_XML
                ):
                    _api_value(xml, "append_line", "appendLine")(
                        TranslatorGeneralTags.APPLICATION_CONTEXT_NAME,
                        "Value",
                        "SN_WITH_CIPHERING",
                    )
                else:
                    _api_value(xml, "append_line", "appendLine")(
                        TranslatorGeneralTags.APPLICATION_CONTEXT_NAME, None, "4"
                    )
                _api_value(
                    settings,
                    "set_use_logical_name_referencing",
                    "setUseLogicalNameReferencing",
                )(False)
            else:
                return False
            return True
        if _api_value(
            settings, "get_use_logical_name_referencing", "getUseLogicalNameReferencing"
        )():
            if name == 1:
                return True
            #  If ciphering is used.
            return name == 3
        if name == 2:
            return True
        #  If ciphering is used.
        return name == 4

    parseApplicationContextName = _deprecated_method(
        parse_application_context_name,
        "parseApplicationContextName",
        "parse_application_context_name",
    )

    @classmethod
    @_canonical_api("validateAare", "validate_aare", "class", {}, "method")
    def validate_aare(cls, settings, buff):
        """Execute the validate aare operation using the supplied protocol state."""
        tag = _api_value(buff, "get_uint8", "getUInt8")()
        if _api_value(settings, "is_server", "isServer"):
            if tag != (
                BerType.APPLICATION | BerType.CONSTRUCTED | PduType.PROTOCOL_VERSION
            ):
                raise ValueError("Invalid tag.")
        else:
            if tag != (
                BerType.APPLICATION
                | BerType.CONSTRUCTED
                | PduType.APPLICATION_CONTEXT_NAME
            ):
                raise ValueError("Invalid tag.")

    validateAare = _deprecated_method(validate_aare, "validateAare", "validate_aare")

    #
    # Parse APDU.
    #
    @classmethod
    @_canonical_api("parsePDU", "parse_pdu", "class", {}, "method")
    def parse_pdu(cls, settings, cipher, buff, xml):
        #  Get AARE tag and length
        """Execute the parse pdu operation using the supplied protocol state."""
        cls.validate_aare(settings, buff)
        len_ = _GXCommon.get_object_count(buff)
        size = len(buff) - buff.position
        if len_ > size:
            if xml is None:
                raise GXDLMSInsufficientDataException(len_, buff.available())
            _api_value(xml, "append_comment", "appendComment")(
                "Error: Invalid data size."
            )
        #  Opening tags
        if xml:
            if _api_value(settings, "is_server", "isServer"):
                _api_value(xml, "append_start_tag", "appendStartTag")(Command.AARQ)
            else:
                _api_value(xml, "append_start_tag", "appendStartTag")(Command.AARE)
        ret = _GXAPDU.parse_pdu2(settings, cipher, buff, xml)
        #  Closing tags
        if xml:
            if _api_value(settings, "is_server", "isServer"):
                _api_value(xml, "append_end_tag", "appendEndTag")(Command.AARQ)
            else:
                _api_value(xml, "append_end_tag", "appendEndTag")(Command.AARE)
        return ret

    parsePDU = _deprecated_method(parse_pdu, "parsePDU", "parse_pdu")

    @classmethod
    @_canonical_api(
        "parseProtocolVersion", "parse_protocol_version", "class", {}, "method"
    )
    def parse_protocol_version(cls, settings, buff, xml):
        #  Get count.
        """Execute the parse protocol version operation using the supplied protocol state."""
        _api_value(buff, "get_uint8", "getUInt8")()
        unusedBits = _api_value(buff, "get_uint8", "getUInt8")()
        value = _api_value(buff, "get_uint8", "getUInt8")()
        sb = _GXCommon.to_bit_string(value, 8 - unusedBits)
        if settings.is_server and xml is None:
            if not value & 0x80:
                raise GXDLMSException(
                    AssociationResult.PERMANENT_REJECTED,
                    AcseServiceProvider.NO_COMMON_ACSE_VERSION,
                )
            sb='1'
        _api_slot(settings, "protocol_version", "protocolVersion").value = sb
        if xml:
            _api_value(xml, "append_line", "appendLine")(
                TranslatorTags.PROTOCOL_VERSION,
                "Value",
                _api_value(settings, "protocol_version", "protocolVersion"),
            )

    parseProtocolVersion = _deprecated_method(
        parse_protocol_version, "parseProtocolVersion", "parse_protocol_version"
    )

    #
    # Parse APDU.
    # pylint: disable=broad-except
    @classmethod
    @_canonical_api("parsePDU2", "parse_pdu2", "class", {}, "method")
    def parse_pdu2(cls, settings, cipher, buff, xml):
        """Execute the parse pdu2 operation using the supplied protocol state."""
        resultComponent = AssociationResult.ACCEPTED
        resultDiagnosticValue = SourceDiagnostic.NONE
        len_ = 0
        tag = 0
        while buff.position < len(buff):
            tag = _api_value(buff, "get_uint8", "getUInt8")()
            if settings.is_server and tag in (0xA2,0xA3,0xA4,0xA5,0xA8,0xA9):
                field_length=_GXCommon.get_object_count(buff)
                buff.position+=field_length
                continue
            if (
                tag
                == BerType.CONTEXT
                | BerType.CONSTRUCTED
                | PduType.APPLICATION_CONTEXT_NAME
            ):
                if not cls.parse_application_context_name(settings, buff, xml):
                    raise GXDLMSException(
                        AssociationResult.PERMANENT_REJECTED,
                        SourceDiagnostic.NOT_SUPPORTED,
                    )
            elif tag == BerType.CONTEXT | BerType.CONSTRUCTED | PduType.CALLED_AP_TITLE:
                #  0xA2
                #  Get length.
                if _api_value(buff, "get_uint8", "getUInt8")() != 3:
                    raise ValueError("Invalid tag.")
                if _api_value(settings, "is_server", "isServer"):
                    #  Choice for result (INTEGER, universal)
                    if (
                        _api_value(buff, "get_uint8", "getUInt8")()
                        != BerType.OCTET_STRING
                    ):
                        raise ValueError("Invalid tag.")
                    len_ = _api_value(buff, "get_uint8", "getUInt8")()
                    tmp = bytearray(len_)
                    buff.get(tmp)
                    try:
                        _api_slot(
                            settings, "source_system_title", "sourceSystemTitle"
                        ).value = tmp
                    except Exception as ex:
                        if xml is None:
                            raise ex
                    if xml:
                        #  RespondingAPTitle
                        if xml.comments:
                            _api_value(xml, "append_comment", "appendComment")(
                                _GXCommon.system_title_to_string(
                                    settings.standard,
                                    _api_value(
                                        settings,
                                        "source_system_title",
                                        "sourceSystemTitle",
                                    ),
                                    True,
                                )
                            )
                        _api_value(xml, "append_line", "appendLine")(
                            TranslatorTags.CALLED_AP_TITLE,
                            "Value",
                            GXByteBuffer.hex(tmp, False),
                        )
                else:
                    #  Choice for result (INTEGER, universal)
                    if _api_value(buff, "get_uint8", "getUInt8")() != BerType.INTEGER:
                        raise ValueError("Invalid tag.")
                    #  Get length.
                    if _api_value(buff, "get_uint8", "getUInt8")() != 1:
                        raise ValueError("Invalid tag.")
                    resultComponent = AssociationResult(
                        _api_value(buff, "get_uint8", "getUInt8")()
                    )
                    if xml:
                        if resultComponent != AssociationResult.ACCEPTED:
                            _api_value(xml, "append_comment", "appendComment")(
                                str(resultComponent)
                            )
                        _api_value(xml, "append_line", "appendLine")(
                            TranslatorGeneralTags.ASSOCIATION_RESULT,
                            "Value",
                            _api_value(xml, "integer_to_hex", "integerToHex")(
                                resultComponent, 2
                            ),
                        )
                        _api_value(xml, "append_start_tag", "appendStartTag")(
                            TranslatorGeneralTags.RESULT_SOURCE_DIAGNOSTIC
                        )
            elif (
                tag
                == BerType.CONTEXT | BerType.CONSTRUCTED | PduType.CALLED_AE_QUALIFIER
            ):
                #  0xA3
                resultDiagnosticValue = _GXAPDU.parse_source_diagnostic(
                    settings, buff, xml
                )
            elif (
                tag
                == BerType.CONTEXT
                | BerType.CONSTRUCTED
                | PduType.CALLED_AP_INVOCATION_ID
            ):
                #  0xA4
                _GXAPDU.parse_result(settings, buff, xml)
            elif (
                tag == BerType.CONTEXT | BerType.CONSTRUCTED | PduType.CALLING_AP_TITLE
            ):
                #  0xA6
                len_ = _api_value(buff, "get_uint8", "getUInt8")()
                tag = _api_value(buff, "get_uint8", "getUInt8")()
                len_ = _api_value(buff, "get_uint8", "getUInt8")()
                tmp = bytearray(len_)
                buff.get(tmp)
                try:
                    _api_value(
                        settings, "set_source_system_title", "setSourceSystemTitle"
                    )(tmp)
                except Exception as ex:
                    if xml is None:
                        raise ex
                expected=getattr(settings,'expected_client_system_title',None)
                if settings.is_server and xml is None and expected and bytes(tmp)!=bytes(expected):
                    raise GXDLMSException(AssociationResult.PERMANENT_REJECTED,SourceDiagnostic.AUTHENTICATION_FAILURE)
                _GXAPDU.append_client_system_title_to_xml(settings, xml)
            elif (
                tag
                == BerType.CONTEXT
                | BerType.CONSTRUCTED
                | PduType.SENDER_ACSE_REQUIREMENTS
            ):
                #  0xAA
                len_ = _api_value(buff, "get_uint8", "getUInt8")()
                tag = _api_value(buff, "get_uint8", "getUInt8")()
                len_ = _api_value(buff, "get_uint8", "getUInt8")()
                tmp = bytearray(len_)
                buff.get(tmp)
                _api_value(settings, "set_server_to_client_challenge", "setStoCChallenge")(tmp)
                _GXAPDU.append_server_system_title_to_xml(settings, xml, tag)
            elif (
                tag
                == BerType.CONTEXT
                | BerType.CONSTRUCTED
                | PduType.CALLING_AE_INVOCATION_ID
            ):
                #  0xA9
                len_ = _api_value(buff, "get_uint8", "getUInt8")()
                tag = _api_value(buff, "get_uint8", "getUInt8")()
                len_ = _api_value(buff, "get_uint8", "getUInt8")()
                _api_slot(settings, "user_id", "userId").value = _api_value(
                    buff, "get_uint8", "getUInt8"
                )()
                if xml:
                    #  CallingAPTitle
                    _api_value(xml, "append_line", "appendLine")(
                        TranslatorGeneralTags.CALLING_AE_INVOCATION_ID,
                        "Value",
                        _api_value(xml, "integer_to_hex", "integerToHex")(
                            _api_value(settings, "user_id", "userId"), 2
                        ),
                    )
            elif (
                tag
                == BerType.CONTEXT
                | BerType.CONSTRUCTED
                | PduType.CALLED_AE_INVOCATION_ID
            ):
                #  0xA5
                len_ = _api_value(buff, "get_uint8", "getUInt8")()
                tag = _api_value(buff, "get_uint8", "getUInt8")()
                len_ = _api_value(buff, "get_uint8", "getUInt8")()
                _api_slot(settings, "user_id", "userId").value = _api_value(
                    buff, "get_uint8", "getUInt8"
                )()
                if xml:
                    #  CallingAPTitle
                    _api_value(xml, "append_line", "appendLine")(
                        TranslatorGeneralTags.CALLED_AE_INVOCATION_ID,
                        "Value",
                        _api_value(xml, "integer_to_hex", "integerToHex")(
                            _api_value(settings, "get_user_id", "getUserId")(), 2
                        ),
                    )
            elif tag == BerType.CONTEXT | BerType.CONSTRUCTED | 7:
                #  0xA7
                len_ = _api_value(buff, "get_uint8", "getUInt8")()
                tag = _api_value(buff, "get_uint8", "getUInt8")()
                len_ = _api_value(buff, "get_uint8", "getUInt8")()
                _api_slot(settings, "user_id", "userId").value = _api_value(
                    buff, "get_uint8", "getUInt8"
                )()
                if xml:
                    #  CallingAPTitle
                    _api_value(xml, "append_line", "appendLine")(
                        TranslatorGeneralTags.RESPONDING_AE_INVOCATION_ID,
                        "Value",
                        _api_value(xml, "integer_to_hex", "integerToHex")(
                            _api_value(settings, "user_id", "userId"), 2
                        ),
                    )
            elif (
                tag
                == BerType.CONTEXT
                | BerType.CONSTRUCTED
                | PduType.CALLING_AP_INVOCATION_ID
            ):
                #  0xA8
                if _api_value(buff, "get_uint8", "getUInt8")() != 3:
                    raise ValueError("Invalid tag.")
                if _api_value(buff, "get_uint8", "getUInt8")() != 2:
                    raise ValueError("Invalid length.")
                if _api_value(buff, "get_uint8", "getUInt8")() != 1:
                    raise ValueError("Invalid tag length.")
                #  Get value.
                len_ = _api_value(buff, "get_uint8", "getUInt8")()
                if xml:
                    #  CallingApInvocationId
                    _api_value(xml, "append_line", "appendLine")(
                        TranslatorTags.CALLING_AP_INVOCATION_ID,
                        "Value",
                        _api_value(xml, "integer_to_hex", "integerToHex")(len_, 2),
                    )
            elif tag in (
                BerType.CONTEXT | PduType.SENDER_ACSE_REQUIREMENTS,
                BerType.CONTEXT | PduType.CALLING_AP_INVOCATION_ID,
            ):
                #  0x88
                #  Get sender ACSE-requirements field component.
                if _api_value(buff, "get_uint8", "getUInt8")() != 2:
                    raise ValueError("Invalid tag.")
                if (
                    _api_value(buff, "get_uint8", "getUInt8")()
                    != BerType.OBJECT_DESCRIPTOR
                ):
                    raise ValueError("Invalid tag.")
                #  Get only value because client application is
                #  sending system title with LOW authentication.
                _api_value(buff, "get_uint8", "getUInt8")()
                if xml:
                    _api_value(xml, "append_line", "appendLine")(tag, "Value", "1")
            elif tag in (
                BerType.CONTEXT | PduType.MECHANISM_NAME,
                BerType.CONTEXT | PduType.CALLING_AE_INVOCATION_ID,
            ):
                #  0x89
                _GXAPDU.update_authentication(settings, buff)
                if xml:
                    if (
                        _api_value(xml, "output_type", "outputType")
                        == TranslatorOutputType.SIMPLE_XML
                    ):
                        str_ = Authentication.to_string(settings.authentication)
                        _api_value(xml, "append_line", "appendLine")(tag, "Value", str_)
                    else:
                        _api_value(xml, "append_line", "appendLine")(
                            tag, "Value", str(settings.authentication)
                        )
            elif (
                tag
                == BerType.CONTEXT
                | BerType.CONSTRUCTED
                | PduType.CALLING_AUTHENTICATION_VALUE
            ):
                #  0xAC
                _GXAPDU.update_password(settings, buff, xml)
            elif (
                tag == BerType.CONTEXT | BerType.CONSTRUCTED | PduType.USER_INFORMATION
            ):
                #  0xBE
                try:
                    _GXAPDU.parse_user_information(settings, cipher, buff, xml)
                except GXDLMSConfirmedServiceError:
                    raise
                except Exception:
                    if xml is None:
                        # pylint: disable=raise-missing-from
                        #  Check result component.  Some meters are returning invalid
                        #  user-information if connection failed.
                        if (
                            xml is None
                            and resultComponent != AssociationResult.ACCEPTED
                            and resultDiagnosticValue != SourceDiagnostic.NONE
                        ):
                            raise GXDLMSException(
                                resultComponent, resultDiagnosticValue
                            )
                        if (
                            xml is None
                            and resultComponent != AssociationResult.ACCEPTED
                            and resultDiagnosticValue != AcseServiceProvider.NONE
                        ):
                            raise GXDLMSException(
                                resultComponent, resultDiagnosticValue
                            )
                        raise GXDLMSException(
                            AssociationResult.PERMANENT_REJECTED,
                            SourceDiagnostic.NO_REASON_GIVEN,
                        )
            elif tag == BerType.CONTEXT:
                #  0x80
                cls.parse_protocol_version(settings, buff, xml)
            else:
                #  Unknown tags.
                print("Unknown tag: " + str(tag) + ".")
                if buff.position < len(buff):
                    len_ = _api_value(buff, "get_uint8", "getUInt8")()
                    buff.position = buff.position + len_
        #  All meters don't send user-information if connection is failed.
        #  For this reason result component is check again.
        if (
            xml is None
            and resultComponent != AssociationResult.ACCEPTED
            and isinstance(resultDiagnosticValue, (SourceDiagnostic))
            and resultDiagnosticValue != SourceDiagnostic.NONE
        ):
            raise GXDLMSException(resultComponent, resultDiagnosticValue)
        return resultDiagnosticValue

    parsePDU2 = _deprecated_method(parse_pdu2, "parsePDU2", "parse_pdu2")

    @classmethod
    @_canonical_api("parseResult", "parse_result", "class", {}, "method")
    def parse_result(cls, settings, buff, xml):
        """Execute the parse result operation using the supplied protocol state."""
        if _api_value(settings, "is_server", "isServer"):
            #  Get len.
            if _api_value(buff, "get_uint8", "getUInt8")() != 3:
                raise ValueError("Invalid tag.")
            #  Choice for result (Universal, Octetstring type)
            if _api_value(buff, "get_uint8", "getUInt8")() != BerType.INTEGER:
                raise ValueError("Invalid tag.")
            if _api_value(buff, "get_uint8", "getUInt8")() != 1:
                raise ValueError("Invalid tag length.")
            #  Get value.
            len_ = _api_value(buff, "get_uint8", "getUInt8")()
            if xml:
                #  RespondingAPTitle
                _api_value(xml, "append_line", "appendLine")(
                    TranslatorTags.CALLED_AP_INVOCATION_ID,
                    "Value",
                    _api_value(xml, "integer_to_hex", "integerToHex")(len_, 2),
                )
        else:
            #  Get length.
            if _api_value(buff, "get_uint8", "getUInt8")() != 0xA:
                raise ValueError("Invalid tag.")
            #  Choice for result (Universal, Octet string type)
            if _api_value(buff, "get_uint8", "getUInt8")() != BerType.OCTET_STRING:
                raise ValueError("Invalid tag.")
            #  responding-AP-title-field
            #  Get length.
            len_ = _api_value(buff, "get_uint8", "getUInt8")()
            tmp = bytearray(len_)
            buff.get(tmp)
            _api_value(settings, "set_source_system_title", "setSourceSystemTitle")(tmp)
            cls.append_result_to_xml(settings, xml)

    parseResult = _deprecated_method(parse_result, "parseResult", "parse_result")

    @classmethod
    @_canonical_api(
        "parseSourceDiagnostic", "parse_source_diagnostic", "class", {}, "method"
    )
    def parse_source_diagnostic(cls, settings, buff, xml):
        """Execute the parse source diagnostic operation using the supplied protocol state."""
        tag = int()
        resultDiagnosticValue = SourceDiagnostic.NONE
        len_ = _api_value(buff, "get_uint8", "getUInt8")()
        #  ACSE service user tag.
        tag = _api_value(buff, "get_uint8", "getUInt8")()
        len_ = _api_value(buff, "get_uint8", "getUInt8")()
        if _api_value(settings, "is_server", "isServer"):
            calledAEQualifier = bytearray(len_)
            buff.get(calledAEQualifier)
            if xml:
                _api_value(xml, "append_line", "appendLine")(
                    TranslatorTags.CALLED_AE_QUALIFIER,
                    "Value",
                    GXByteBuffer.hex(calledAEQualifier, False),
                )
        else:
            #  Result source diagnostic component.
            tag = _api_value(buff, "get_uint8", "getUInt8")()
            if tag != BerType.INTEGER:
                raise ValueError("Invalid tag.")
            len_ = _api_value(buff, "get_uint8", "getUInt8")()
            if len_ != 1:
                raise ValueError("Invalid tag.")
            resultDiagnosticValue = SourceDiagnostic(
                _api_value(buff, "get_uint8", "getUInt8")()
            )
            if xml:
                if resultDiagnosticValue != SourceDiagnostic.NONE:
                    _api_value(xml, "append_comment", "appendComment")(
                        str(resultDiagnosticValue)
                    )
                _api_value(xml, "append_line", "appendLine")(
                    TranslatorGeneralTags.ACSE_SERVICE_USER,
                    "Value",
                    _api_value(xml, "integer_to_hex", "integerToHex")(
                        resultDiagnosticValue, 2
                    ),
                )
                _api_value(xml, "append_end_tag", "appendEndTag")(
                    TranslatorGeneralTags.RESULT_SOURCE_DIAGNOSTIC
                )
        return resultDiagnosticValue

    parseSourceDiagnostic = _deprecated_method(
        parse_source_diagnostic, "parseSourceDiagnostic", "parse_source_diagnostic"
    )

    @classmethod
    @_canonical_api(
        "appendServerSystemTitleToXml",
        "append_server_system_title_to_xml",
        "class",
        {},
        "method",
    )
    def append_server_system_title_to_xml(cls, settings, xml, tag):
        """Execute the append server system title to xml operation using the supplied protocol state."""
        if xml:
            #  RespondingAuthentication
            if (
                _api_value(xml, "output_type", "outputType")
                == TranslatorOutputType.SIMPLE_XML
            ):
                _api_value(xml, "append_line", "appendLine")(
                    tag,
                    None,
                    GXByteBuffer.hex(
                        _api_value(
                            settings, "get_server_to_client_challenge", "getStoCChallenge"
                        )(),
                        False,
                    ),
                )
            else:
                xml.append(tag, True)
                xml.append(TranslatorGeneralTags.CHAR_STRING, True)
                xml.append(
                    GXByteBuffer.hex(
                        _api_value(
                            settings, "get_server_to_client_challenge", "getStoCChallenge"
                        )(),
                        False,
                    )
                )
                xml.append(TranslatorGeneralTags.CHAR_STRING, False)
                xml.append(tag, False)
                xml.append("\n")

    appendServerSystemTitleToXml = _deprecated_method(
        append_server_system_title_to_xml,
        "appendServerSystemTitleToXml",
        "append_server_system_title_to_xml",
    )

    @classmethod
    @_canonical_api(
        "appendClientSystemTitleToXml",
        "append_client_system_title_to_xml",
        "class",
        {},
        "method",
    )
    def append_client_system_title_to_xml(cls, settings, xml):
        """Execute the append client system title to xml operation using the supplied protocol state."""
        if xml:
            #  CallingAPTitle
            _api_value(xml, "append_line", "appendLine")(
                TranslatorGeneralTags.CALLING_AP_TITLE,
                "Value",
                GXByteBuffer.hex(
                    _api_value(settings, "source_system_title", "sourceSystemTitle"),
                    False,
                ),
            )

    appendClientSystemTitleToXml = _deprecated_method(
        append_client_system_title_to_xml,
        "appendClientSystemTitleToXml",
        "append_client_system_title_to_xml",
    )

    @classmethod
    @_canonical_api("appendResultToXml", "append_result_to_xml", "class", {}, "method")
    def append_result_to_xml(cls, settings, xml):
        """Execute the append result to xml operation using the supplied protocol state."""
        if xml:
            #  RespondingAPTitle
            _api_value(xml, "append_line", "appendLine")(
                TranslatorGeneralTags.RESPONDING_AP_TITLE,
                "Value",
                GXByteBuffer.hex(
                    _api_value(settings, "source_system_title", "sourceSystemTitle"),
                    False,
                ),
            )

    appendResultToXml = _deprecated_method(
        append_result_to_xml, "appendResultToXml", "append_result_to_xml"
    )

    @classmethod
    @_canonical_api("updatePassword", "update_password", "class", {}, "method")
    def update_password(cls, settings, buff, xml):
        """Execute the update password operation using the supplied protocol state."""
        tmp = []
        len_ = _api_value(buff, "get_uint8", "getUInt8")()
        #  Get authentication information.
        if _api_value(buff, "get_uint8", "getUInt8")() != 0x80:
            raise ValueError("Invalid tag.")
        len_ = _api_value(buff, "get_uint8", "getUInt8")()
        tmp = bytearray(len_)
        buff.get(tmp)
        if settings.authentication == Authentication.LOW:
            settings.password = tmp
        else:
            _api_slot(settings, "client_to_server_challenge", "ctoSChallenge").value = tmp
        if xml:
            if (
                _api_value(xml, "output_type", "outputType")
                == TranslatorOutputType.SIMPLE_XML
            ):
                if GXByteBuffer.is_ascii_string(tmp):
                    _api_value(xml, "append_comment", "appendComment")(
                        tmp.decode("utf-8")
                    )
                _api_value(xml, "append_line", "appendLine")(
                    TranslatorGeneralTags.CALLING_AUTHENTICATION,
                    "Value",
                    GXByteBuffer.hex(tmp, False),
                )
            else:
                _api_value(xml, "append_start_tag", "appendStartTag")(
                    TranslatorGeneralTags.CALLING_AUTHENTICATION
                )
                _api_value(xml, "append_start_tag", "appendStartTag")(
                    TranslatorGeneralTags.CHAR_STRING
                )
                if settings.authentication == Authentication.LOW:
                    xml.append(GXByteBuffer.hex(settings.password, False))
                else:
                    xml.append(
                        GXByteBuffer.hex(
                            _api_value(settings, "client_to_server_challenge", "ctoSChallenge"),
                            False,
                        )
                    )
                _api_value(xml, "append_end_tag", "appendEndTag")(
                    TranslatorGeneralTags.CHAR_STRING
                )
                _api_value(xml, "append_end_tag", "appendEndTag")(
                    TranslatorGeneralTags.CALLING_AUTHENTICATION
                )

    updatePassword = _deprecated_method(
        update_password, "updatePassword", "update_password"
    )

    @classmethod
    @_canonical_api(
        "updateAuthentication", "update_authentication", "class", {}, "method"
    )
    def update_authentication(cls, settings, buff):
        """Execute the update authentication operation using the supplied protocol state."""
        ch = _api_value(buff, "get_uint8", "getUInt8")()
        if _api_value(buff, "get_uint8", "getUInt8")() != 0x60:
            raise ValueError("Invalid tag.")
        if _api_value(buff, "get_uint8", "getUInt8")() != 0x85:
            raise ValueError("Invalid tag.")
        if _api_value(buff, "get_uint8", "getUInt8")() != 0x74:
            raise ValueError("Invalid tag.")
        if _api_value(buff, "get_uint8", "getUInt8")() != 0x05:
            raise ValueError("Invalid tag.")
        if _api_value(buff, "get_uint8", "getUInt8")() != 0x08:
            raise ValueError("Invalid tag.")
        if _api_value(buff, "get_uint8", "getUInt8")() != 0x02:
            raise ValueError("Invalid tag.")
        ch = _api_value(buff, "get_uint8", "getUInt8")()
        if ch < 0 or ch > 7:
            raise ValueError("Invalid tag.")
        settings.authentication = ch

    updateAuthentication = _deprecated_method(
        update_authentication, "updateAuthentication", "update_authentication"
    )

    # pylint: disable=too-many-function-args
    @classmethod
    @_canonical_api("getUserInformation", "get_user_information", "class", {}, "method")
    def get_user_information(cls, settings, cipher):
        """Return the current user information value."""
        data = GXByteBuffer()
        #  Tag for xDLMS-Initiate response
        _api_value(data, "set_uint8", "setUInt8")(Command.INITIATE_RESPONSE)
        #  Usage field for the response allowed component (not used)
        data.set_uint8(1 if settings.quality_of_service else 0)
        if settings.quality_of_service:
            data.set_int8(settings.quality_of_service)
        #  DLMS Version Number
        _api_value(data, "set_uint8", "setUInt8")(6)
        _api_value(data, "set_uint8", "setUInt8")(0x5F)
        _api_value(data, "set_uint8", "setUInt8")(0x1F)
        #  length of the conformance block
        _api_value(data, "set_uint8", "setUInt8")(0x04)
        #  encoding the number of unused bits in the bit string
        _api_value(data, "set_uint8", "setUInt8")(0x00)
        cls.set_conformance_to_array(
            _api_value(settings, "negotiated_conformance", "negotiatedConformance"),
            data,
        )
        _api_value(data, "set_uint16", "setUInt16")(
            settings.max_server_pdu_size if settings.is_server else settings.max_pdu_size
        )
        #  VAA Name VAA name (0x0007 for LN referencing and 0xFA00 for SN)
        if _api_value(
            settings, "get_use_logical_name_referencing", "getUseLogicalNameReferencing"
        )():
            _api_value(data, "set_uint16", "setUInt16")(0x0007)
        else:
            _api_value(data, "set_uint16", "setUInt16")(0xFA00)
        if cipher and _api_value(cipher, "is_ciphered", "isCiphered")():
            p = AesGcmParameter(
                Command.GLO_INITIATE_RESPONSE,
                _api_value(cipher, "system_title", "systemTitle"),
                _api_value(cipher, "block_cipher_key", "blockCipherKey"),
                _api_value(cipher, "authentication_key", "authenticationKey"),
            )
            p.security = cipher.security
            _api_slot(p, "invocation_counter", "invocationCounter").value = _api_value(
                cipher, "invocation_counter", "invocationCounter"
            )
            cipher.invocation_counter += 1
            return GXCiphering.encrypt(p, data.array())

        if _api_value(
            settings,
            "increase_invocation_counter_for_g_mac_authentication",
            "increaseInvocationCounterForGMacAuthentication",
        ):
            cipher.InvocationCounter += 1
        return data.array()

    getUserInformation = _deprecated_method(
        get_user_information, "getUserInformation", "get_user_information"
    )

    #
    # Server generates AARE message.
    # pylint: disable=too-many-arguments
    @classmethod
    @_canonical_api(
        "generateAARE",
        "generate_aare",
        "class",
        {"errorData": "error_data", "encryptedData": "encrypted_data"},
        "method",
    )
    def generate_aare(
        cls, settings, data, result, diagnostic, cipher, error_data, encrypted_data
    ):
        """Server generates AARE message."""
        offset = len(data)
        #  Set AARE tag and length 0x61
        _api_value(data, "set_uint8", "setUInt8")(
            BerType.APPLICATION | BerType.CONSTRUCTED | PduType.APPLICATION_CONTEXT_NAME
        )
        #  Length is updated later.
        _api_value(data, "set_uint8", "setUInt8")(0)
        cls.generate_application_context_name(settings, data, cipher)
        #  Result 0xA2
        _api_value(data, "set_uint8", "setUInt8")(
            BerType.CONTEXT | BerType.CONSTRUCTED | BerType.INTEGER
        )
        _api_value(data, "set_uint8", "setUInt8")(3)
        #  len
        _api_value(data, "set_uint8", "setUInt8")(BerType.INTEGER)
        #  Tag
        #  Choice for result (INTEGER, universal)
        _api_value(data, "set_uint8", "setUInt8")(1)
        #  Len
        _api_value(data, "set_uint8", "setUInt8")(result)
        #  ResultValue
        #  SourceDiagnostic
        _api_value(data, "set_uint8", "setUInt8")(0xA3)
        _api_value(data, "set_uint8", "setUInt8")(5)
        #  len
        _api_value(data, "set_uint8", "setUInt8")(0xA2 if isinstance(diagnostic,AcseServiceProvider) else 0xA1)
        #  Tag
        _api_value(data, "set_uint8", "setUInt8")(3)
        #  len
        _api_value(data, "set_uint8", "setUInt8")(2)
        #  Tag
        #  Choice for result (INTEGER, universal)
        _api_value(data, "set_uint8", "setUInt8")(1)
        #  Len
        #  diagnostic
        _api_value(data, "set_uint8", "setUInt8")(diagnostic)
        #  SystemTitle
        if cipher and (
            settings.authentication == Authentication.HIGH_GMAC
            or _api_value(cipher, "is_ciphered", "isCiphered")()
        ):
            _api_value(data, "set_uint8", "setUInt8")(
                BerType.CONTEXT | BerType.CONSTRUCTED | PduType.CALLED_AP_INVOCATION_ID
            )
            _api_value(data, "set_uint8", "setUInt8")(
                (2 + len(_api_value(cipher, "system_title", "systemTitle")))
            )
            _api_value(data, "set_uint8", "setUInt8")(BerType.OCTET_STRING)
            _api_value(data, "set_uint8", "setUInt8")(len(cipher.system_title))
            data.set(_api_value(cipher, "system_title", "systemTitle"))
        #  Add CalledAEInvocationId.
        if _api_value(settings, "user_id", "userId") != -1:
            _api_value(data, "set_uint8", "setUInt8")(
                BerType.CONTEXT | BerType.CONSTRUCTED | PduType.CALLED_AE_INVOCATION_ID
            )
            #  LEN
            _api_value(data, "set_uint8", "setUInt8")(3)
            _api_value(data, "set_uint8", "setUInt8")(BerType.INTEGER)
            #  LEN
            _api_value(data, "set_uint8", "setUInt8")(1)
            _api_value(data, "set_uint8", "setUInt8")(
                _api_value(settings, "user_id", "userId")
            )
        if settings.authentication > Authentication.LOW:
            #  Add server ACSE-requirenents field component.
            _api_value(data, "set_uint8", "setUInt8")(0x88)
            _api_value(data, "set_uint8", "setUInt8")(0x02)
            #  Len.
            _api_value(data, "set_uint16", "setUInt16")(0x0780)
            #  Add tag.
            _api_value(data, "set_uint8", "setUInt8")(0x89)
            _api_value(data, "set_uint8", "setUInt8")(0x07)
            #  Len
            _api_value(data, "set_uint8", "setUInt8")(0x60)
            _api_value(data, "set_uint8", "setUInt8")(0x85)
            _api_value(data, "set_uint8", "setUInt8")(0x74)
            _api_value(data, "set_uint8", "setUInt8")(0x05)
            _api_value(data, "set_uint8", "setUInt8")(0x08)
            _api_value(data, "set_uint8", "setUInt8")(0x02)
            _api_value(data, "set_uint8", "setUInt8")(settings.authentication)
            #  Add tag.
            _api_value(data, "set_uint8", "setUInt8")(0xAA)
            _api_value(data, "set_uint8", "setUInt8")(
                (2 + len(_api_value(settings, "server_to_client_challenge", "stoCChallenge")))
            )
            #  Len
            _api_value(data, "set_uint8", "setUInt8")(BerType.CONTEXT)
            _api_value(data, "set_uint8", "setUInt8")(
                len(_api_value(settings, "server_to_client_challenge", "stoCChallenge"))
            )
            data.set(_api_value(settings, "server_to_client_challenge", "stoCChallenge"))
        if (
            result == AssociationResult.ACCEPTED
            or not cipher
            or cipher.security == Security.NONE
        ):
            #  Add User Information
            #  Tag 0xBE
            _api_value(data, "set_uint8", "setUInt8")(
                BerType.CONTEXT | BerType.CONSTRUCTED | PduType.USER_INFORMATION
            )
            if encrypted_data:
                tmp2 = GXByteBuffer(2 + len(encrypted_data))
                _api_value(tmp2, "set_uint8", "setUInt8")(Command.GLO_INITIATE_RESPONSE)
                _GXCommon.set_object_count(len(encrypted_data), tmp2)
                tmp2.set(encrypted_data)
                tmp = tmp2.array()
            else:
                if error_data:
                    tmp = error_data
                else:
                    tmp = cls.get_user_information(settings, cipher)
            _api_value(data, "set_uint8", "setUInt8")(2 + (len(tmp)))
            #  Coding the choice for user-information (Octet STRING, universal)
            _api_value(data, "set_uint8", "setUInt8")(BerType.OCTET_STRING)
            #  Length
            _api_value(data, "set_uint8", "setUInt8")(len(tmp))
            data.set(tmp)
        _api_value(data, "set_uint8", "setUInt8")(
            (len(data) - offset - 2), (offset + 1)
        )

    generateAARE = _deprecated_method(generate_aare, "generateAARE", "generate_aare")
