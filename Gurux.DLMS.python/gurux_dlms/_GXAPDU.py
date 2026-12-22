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
            data.set_uint8(BerType.CONTEXT | PduType.SENDER_ACSE_REQUIREMENTS)
            data.set_uint8(2)
            data.set_uint8(BerType.BIT_STRING | BerType.OCTET_STRING)
            data.set_uint8(0x80)
            data.set_uint8(BerType.CONTEXT | PduType.MECHANISM_NAME)
            #  Len
            data.set_uint8(7)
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
                callingAuthenticationValue = settings.client_to_server_challenge
            #  0xAC
            data.set_uint8(
                BerType.CONTEXT
                | BerType.CONSTRUCTED
                | PduType.CALLING_AUTHENTICATION_VALUE
            )
            #  Len
            if callingAuthenticationValue:
                len_ = len(callingAuthenticationValue)
            data.set_uint8((2 + len_))
            #  Add authentication information.
            data.set_uint8(BerType.CONTEXT)
            #  Len.
            data.set_uint8(len_)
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
        if settings.protocol_version:
            len_ = len(settings.protocol_version)
            data.set_uint8(BerType.CONTEXT | PduType.PROTOCOL_VERSION)
            data.set_uint8(2)
            data.set_uint8(8 - len_)
            _GXCommon.set_bit_string(data, settings.protocol_version, False)
        #  Application context name tag
        data.set_uint8(
            (BerType.CONTEXT | BerType.CONSTRUCTED | PduType.APPLICATION_CONTEXT_NAME)
        )
        #  Len
        data.set_uint8(0x09)
        data.set_uint8(BerType.OBJECT_IDENTIFIER)
        #  Len
        data.set_uint8(0x07)
        ciphered = cipher and cipher.is_ciphered()
        data.set_uint8(0x60)
        data.set_uint8(0x85)
        data.set_uint8(0x74)
        data.set_uint8(0x5)
        data.set_uint8(0x8)
        data.set_uint8(0x1)
        if settings.get_use_logical_name_referencing():
            if ciphered:
                data.set_uint8(3)
            else:
                data.set_uint8(1)
        else:
            if ciphered:
                data.set_uint8(4)
            else:
                data.set_uint8(2)

        #  Add system title.
        if not settings.is_server and (
            ciphered
            or settings.authentication
            in (
                Authentication.HIGH_GMAC,
                Authentication.HIGH_SHA256,
                Authentication.HIGH_ECDSA,
            )
        ):
            if len(cipher.system_title) != 8:
                raise ValueError("SystemTitle")
            #  Add calling-AP-title
            data.set_uint8(
                (BerType.CONTEXT | BerType.CONSTRUCTED | PduType.CALLING_AP_TITLE)
            )
            #  LEN
            data.set_uint8(2 + len(cipher.system_title))
            data.set_uint8(BerType.OCTET_STRING)
            #  LEN
            data.set_uint8(len(cipher.system_title))
            data.set(cipher.system_title)
        #  Add CallingAEInvocationId.
        if not settings.is_server and settings.user_id != -1:
            data.set_uint8(
                BerType.CONTEXT | BerType.CONSTRUCTED | PduType.CALLING_AE_INVOCATION_ID
            )
            #  LEN
            data.set_uint8(3)
            data.set_uint8(BerType.INTEGER)
            #  LEN
            data.set_uint8(1)
            data.set_uint8(settings.user_id)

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
        ret = _GXCommon.swap_bits(data.get_uint8())
        ret |= _GXCommon.swap_bits(data.get_uint8()) << 8
        ret |= _GXCommon.swap_bits(data.get_uint8()) << 16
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
        data.set_uint8(_GXCommon.swap_bits(int(value) & 0xFF))
        data.set_uint8(_GXCommon.swap_bits((int(value) >> 8) & 0xFF))
        data.set_uint8(_GXCommon.swap_bits((int(value) >> 16) & 0xFF))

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
        data.set_uint8(Command.INITIATE_REQUEST)
        #  Usage field for the response allowed component.
        #  Usage field for dedicated-key component.
        if (
            not settings.cipher
            or settings.cipher.security == Security.NONE
            or not settings.cipher.dedicated_key
        ):
            #  Not used
            data.set_uint8(0x00)
        else:
            data.set_uint8(1)
            _GXCommon.set_object_count(len(settings.cipher.dedicated_key), data)
            data.set(settings.cipher.dedicated_key)
        #  encoding of the response-allowed component (BOOLEAN DEFAULT TRUE)
        #  usage flag (FALSE, default value TRUE conveyed)
        data.set_uint8(0)
        #  Usage field of the proposed-quality-of-service component.  Not used
        if settings.quality_of_service == 0:
            data.set_uint8(0x00)
        else:
            data.set_uint8(0x01)
            data.set_uint8(settings.quality_of_service)

        data.set_uint8(settings.dlms_version)
        #  Tag for conformance block
        data.set_uint8(0x5F)
        data.set_uint8(0x1F)
        #  length of the conformance block
        data.set_uint8(0x04)
        #  encoding the number of unused bits in the bit string
        data.set_uint8(0x00)
        cls.set_conformance_to_array(settings.proposed_conformance, data)
        data.set_uint16(settings.max_pdu_size)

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
        data.set_uint8(BerType.CONTEXT | BerType.CONSTRUCTED | PduType.USER_INFORMATION)
        if not cipher or not cipher.is_ciphered():
            #  Length for AARQ user field
            data.set_uint8(0x10)
            #  Coding the choice for user-information (Octet STRING, universal)
            data.set_uint8(BerType.OCTET_STRING)
            #  Length
            data.set_uint8(0)
            offset = len(data)
            cls.get_initiate_request(settings, data)
            data.set_uint8(len(data) - offset, offset - 1)
        else:
            if encrypted_data:
                #  Length for AARQ user field
                data.set_uint8(int((4 + len(encrypted_data))))
                #  Tag
                data.set_uint8(BerType.OCTET_STRING)
                data.set_uint8(int((2 + len(encrypted_data))))
                #  Coding the choice for user-information (Octet STRING,
                #  universal)
                data.set_uint8(int(Command.GLO_INITIATE_REQUEST))
                data.set_uint8(len(encrypted_data))
                data.set(encrypted_data)
            else:
                tmp = GXByteBuffer()
                cls.get_initiate_request(settings, tmp)
                p = AesGcmParameter(
                    Command.GLO_INITIATE_REQUEST,
                    cipher.system_title,
                    cipher.block_cipher_key,
                    cipher.authentication_key,
                )
                p.security = cipher.security
                p.security_suite = cipher.security_suite
                p.invocation_counter = cipher.invocation_counter
                crypted = GXCiphering.encrypt(p, tmp.array())
                cipher.invocation_counter = 1 + cipher.invocation_counter
                #  Length for AARQ user field
                data.set_uint8(2 + len(crypted))
                #  Coding the choice for user-information (Octet string,
                #  universal)
                data.set_uint8(BerType.OCTET_STRING)
                data.set_uint8(len(crypted))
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
        data.set_uint8(BerType.APPLICATION | BerType.CONSTRUCTED)
        #  Length is updated later.
        offset = len(data)
        data.set_uint8(0)
        # /////////////////////////////////////////
        #  Add Application context name.
        cls.generate_application_context_name(settings, data, cipher)
        cls.get_authentication_string(settings, data, encrypted_data)
        cls.generate_user_information(settings, cipher, encrypted_data, data)
        data.set_uint8((len(data) - offset - 1), offset)

    generateAarq = _deprecated_method(generate_aarq, "generateAarq", "generate_aarq")

    # pylint: disable=unused-variable
    @classmethod
    @_canonical_api("getConformance", "get_conformance", "class", {}, "method")
    def get_conformance(cls, value, xml):
        """Return the current conformance value."""
        tmp = 1
        if xml.output_type == TranslatorOutputType.SIMPLE_XML:
            for it in range(0, 24):
                if (tmp & value) != 0:
                    xml.append_line(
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
        len_ = data.get_uint8()
        if len(data) - data.position < len_:
            if xml is None:
                raise GXDLMSInsufficientDataException(len_, data.available())
            xml.append_comment("Error: Invalid data size.")
        #  Encoding the choice for user information
        tag = data.get_uint8()
        if tag != 0x4:
            raise ValueError("Invalid tag.")
        len_ = data.get_uint8()
        if len(data) - data.position < len_:
            if not xml:
                raise GXDLMSInsufficientDataException(len_, data.available())
            xml.append_comment("Error: Invalid data size.")
        if xml and xml.output_type == TranslatorOutputType.STANDARD_XML:
            xml.append_line(
                TranslatorGeneralTags.USER_INFORMATION,
                None,
                data.to_hex(False, data.position, len_),
            )
            data.position = data.position + len_
            return
        _GXAPDU.parse_initiate(False, settings, cipher, data, xml)

    parseUserInformation = _deprecated_method(
        parse_user_information, "parseUserInformation", "parse_user_information"
    )

    # pylint: disable=too-many-arguments,too-many-locals,unused-argument,too-many-positional-arguments
    @classmethod
    @_keyword_aliases({"initiateRequest": "initiate_request"})
    def parse(cls, initiate_request, settings, cipher, data, xml, tag2):
        """Execute the parse operation using the supplied protocol state."""
        len_ = 0
        tmp2 = GXByteBuffer()
        tmp2.set_uint8(0)
        response = tag2 == Command.INITIATE_RESPONSE
        if response:
            if xml:
                #  <InitiateResponse>
                xml.append_start_tag(Command.INITIATE_RESPONSE)
            #  Optional usage field of the negotiated quality of service
            #  component
            tag = data.get_uint8()
            if tag != 0:
                len_ = data.get_uint8()
                data.position = data.position + len_
                if (
                    len_ == 0
                    and xml
                    and xml.output_type == TranslatorOutputType.SIMPLE_XML
                ):
                    #  NegotiatedQualityOfService
                    xml.append_line(
                        TranslatorGeneralTags.NEGOTIATED_QUALITY_OF_SERVICE,
                        "Value",
                        "00",
                    )
        elif tag2 == Command.INITIATE_REQUEST:
            if xml:
                xml.append_start_tag(Command.INITIATE_REQUEST)
            #  Optional usage field of the negotiated quality of service
            #  component
            tag = data.get_uint8()
            if tag != 0:
                len_ = data.get_uint8()
                tmp = bytearray(len_)
                data.get(tmp)
                if settings.is_server and (
                    cipher is None
                    or cipher.security == Security.NONE
                    or len_ not in (16, 32)
                ):
                    raise GXDLMSConfirmedServiceError(
                        ConfirmedServiceError.INITIATE_ERROR, ServiceError.INITIATE, 0
                    )
                if settings.cipher:
                    settings.cipher.set_dedicated_key(tmp)
                if xml:
                    xml.append_line(
                        TranslatorGeneralTags.DEDICATED_KEY,
                        None,
                        GXByteBuffer.hex(tmp, False),
                    )
            elif settings.cipher:
                settings.cipher.dedicated_key = None
            #  Optional usage field of the negotiated quality of service
            #  component
            tag = data.get_uint8()
            if tag != 0:
                len_ = data.get_uint8()
                if xml and (
                    initiate_request
                    or xml.output_type == TranslatorOutputType.SIMPLE_XML
                ):
                    xml.append_line(
                        TranslatorGeneralTags.PROPOSED_QUALITY_OF_SERVICE,
                        None,
                        str(len_),
                    )
            else:
                if xml and xml.output_type == TranslatorOutputType.STANDARD_XML:
                    xml.append_line(TranslatorTags.RESPONSE_ALLOWED, None, "true")
            #  Optional usage field of the proposed quality of service
            #  component
            tag = data.get_uint8()
            #  Skip if used.
            settings.quality_of_service = data.get_int8() if tag else 0
        elif tag2 == Command.CONFIRMED_SERVICE_ERROR:
            if xml:
                xml.append_start_tag(Command.CONFIRMED_SERVICE_ERROR)
                if xml.output_type == TranslatorOutputType.STANDARD_XML:
                    data.get_uint8()
                    xml.append_start_tag(TranslatorTags.INITIATE_ERROR)
                    type_ = ServiceError(data.get_uint8())
                    str_ = TranslatorStandardTags.service_error_to_string(type_)
                    value = TranslatorStandardTags.get_service_error_value(
                        type_, int(data.get_uint8())
                    )
                    xml.append_line("x:" + str_, None, value)
                    xml.append_end_tag(TranslatorTags.INITIATE_ERROR)
                else:
                    xml.append_line(
                        TranslatorTags.SERVICE,
                        "Value",
                        xml.integer_to_hex(data.get_uint8(), 2),
                    )
                    type_ = ServiceError(data.get_uint8())
                    xml.append_start_tag(TranslatorTags.SERVICE_ERROR)
                    xml.append_line(
                        TranslatorSimpleTags.service_error_to_string(type_),
                        "Value",
                        TranslatorSimpleTags.get_service_error_value(
                            type_, int(data.get_uint8())
                        ),
                    )
                    xml.append_end_tag(TranslatorTags.SERVICE_ERROR)
                xml.append_end_tag(Command.CONFIRMED_SERVICE_ERROR)
                return
            raise GXDLMSConfirmedServiceError(
                ConfirmedServiceError(data.get_uint8()),
                ServiceError(data.get_uint8()),
                data.get_uint8(),
            )
        else:
            if xml:
                xml.append_comment("Error: Failed to descypt data.")
                data.position = len(data)
                return
            raise ValueError("Invalid tag.")
        #  Get DLMS version number.
        if not response:
            settings.dlms_version = data.get_uint8()
            if settings.dlms_version != 6:
                if not settings.is_server:
                    raise ValueError("Invalid DLMS version number.")
            #  ProposedDlmsVersionNumber
            if xml and (
                initiate_request or xml.output_type == TranslatorOutputType.SIMPLE_XML
            ):
                xml.append_line(
                    TranslatorGeneralTags.PROPOSED_DLMS_VERSION_NUMBER,
                    "Value",
                    xml.integer_to_hex(settings.dlms_version, 2),
                )
        else:
            if data.get_uint8() != 6:
                raise ValueError("Invalid DLMS version number.")
            if xml and (
                initiate_request or xml.output_type == TranslatorOutputType.SIMPLE_XML
            ):
                xml.append_line(
                    TranslatorGeneralTags.NEGOTIATED_DLMS_VERSION_NUMBER,
                    "Value",
                    xml.integer_to_hex(settings.dlms_version, 2),
                )
        #  Tag for conformance block
        tag = data.get_uint8()
        if tag != 0x5F:
            raise ValueError("Invalid tag.")
        #  Old Way...
        if data.get_uint8(data.position) == 0x1F:
            data.get_uint8()
        len_ = data.get_uint8()
        #  The number of unused bits in the bit string.
        tag = data.get_uint8()
        v = cls.get_conformance_to_array(data)
        if settings.is_server:
            settings.negotiated_conformance = v & settings.proposed_conformance
            if xml:
                xml.append_start_tag(TranslatorGeneralTags.PROPOSED_CONFORMANCE)
                cls.get_conformance(v, xml)
        else:
            if xml:
                xml.append_start_tag(TranslatorGeneralTags.NEGOTIATED_CONFORMANCE)
                cls.get_conformance(v, xml)
            settings.negotiated_conformance = v
        if not response:
            #  Proposed max PDU size.
            pdu = data.get_uint16()
            settings.max_pdu_size = pdu
            if xml:
                #  ProposedConformance closing
                if xml.output_type == TranslatorOutputType.SIMPLE_XML:
                    xml.append_end_tag(TranslatorGeneralTags.PROPOSED_CONFORMANCE)
                elif initiate_request:
                    xml.append(TranslatorGeneralTags.PROPOSED_CONFORMANCE, False)
                #  ProposedMaxPduSize
                xml.append_line(
                    TranslatorGeneralTags.PROPOSED_MAX_PDU_SIZE,
                    "Value",
                    xml.integer_to_hex(pdu, 4),
                )
            #  If client asks too high PDU.
            if pdu > settings.max_server_pdu_size:
                settings.setMaxPduSize = settings.max_server_pdu_size
        else:
            pdu = data.get_uint16()
            if xml is None and pdu < 64:
                raise GXDLMSConfirmedServiceError(
                    ConfirmedServiceError.INITIATE_ERROR,
                    ServiceError.SERVICE,
                    Service.PDU_SIZE,
                )
            #  Max PDU size.
            settings.max_pdu_size = pdu
            if xml:
                #  NegotiatedConformance closing
                if xml.output_type == TranslatorOutputType.SIMPLE_XML:
                    xml.append_end_tag(TranslatorGeneralTags.NEGOTIATED_CONFORMANCE)
                elif initiate_request:
                    xml.append(TranslatorGeneralTags.NEGOTIATED_CONFORMANCE, False)
                #  NegotiatedMaxPduSize
                xml.append_line(
                    TranslatorGeneralTags.NEGOTIATED_MAX_PDU_SIZE,
                    "Value",
                    xml.integer_to_hex(settings.max_pdu_size, 4),
                )
        if response:
            #  VAA Name
            tag = data.get_uint16()
            if xml:
                if (
                    initiate_request
                    or xml.output_type == TranslatorOutputType.SIMPLE_XML
                ):
                    xml.append_line(
                        TranslatorGeneralTags.VAA_NAME,
                        "Value",
                        xml.integer_to_hex(tag, 4),
                    )
            if tag == 0x0007:
                if initiate_request:
                    settings.set_use_logical_name_referencing(True)
                else:
                    #  If LN
                    if not settings.get_use_logical_name_referencing() and xml is None:
                        raise ValueError("Invalid VAA.")
            elif tag == 0xFA00:
                #  If SN
                if initiate_request:
                    settings.set_use_logical_name_referencing(False)
                else:
                    if settings.get_use_logical_name_referencing():
                        raise ValueError("Invalid VAA.")
            else:
                #  Unknown VAA.
                raise ValueError("Invalid VAA.")
            if xml:
                #  <InitiateResponse>
                xml.append_end_tag(Command.INITIATE_RESPONSE)
        elif xml:
            xml.append_end_tag(Command.INITIATE_REQUEST)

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
        tag = data.get_uint8()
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
                        st = settings.cipher.system_title
                    else:
                        st = settings.source_system_title
                cnt = _GXCommon.get_object_count(data)
                encrypted = bytearray(cnt)
                data.get(encrypted)
                if (
                    st
                    and cipher
                    and cipher.block_cipher_key
                    and cipher.authentication_key
                    and xml.comments
                ):
                    pos = xml.get_xml_length()
                    try:
                        data.position = originalPos - 1
                        p = AesGcmParameter(
                            0,
                            st,
                            settings.cipher.block_cipher_key,
                            settings.cipher.authentication_key,
                        )
                        p.xml = xml
                        tmp = GXCiphering.decrypt(settings, p, data)
                        data.clear()
                        data.set(tmp)
                        cipher.set_security(p.security)
                        tag1 = data.get_uint8()
                        xml.start_comment("Decrypted data:")
                        xml.append_line("Security: " + str(Security(p.security)))
                        xml.append_line(
                            "Invocation Counter: " + str(p.invocation_counter)
                        )
                        cls.parse(initiate_request, settings, cipher, data, xml, tag1)
                        xml.end_comment()
                    except Exception:
                        #  It's OK if this fails.
                        xml.set_xml_length(pos)
                xml.append_line(tag, None, GXByteBuffer.hex(encrypted, False))
                return
            data.position = data.position - 1
            p = AesGcmParameter(
                0,
                settings.source_system_title,
                settings.cipher.block_cipher_key,
                settings.cipher.authentication_key,
            )
            tmp = GXCiphering.decrypt(settings, p, data)
            data.size = 0
            data.set(tmp)
            cipher.security = p.security
            cipher.security_suite = p.security_suite
            tag = data.get_uint8()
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
        len_ = buff.get_uint8()
        if len(buff) - buff.position < len_:
            raise GXDLMSInsufficientDataException(len_, buff.available())
        if buff.get_uint8() != 0x6:
            raise ValueError("Encoding failed. Not an Object ID.")
        if settings.is_server and settings.cipher:
            settings.cipher.set_security(Security.NONE)
        #  Object ID length.
        len_ = buff.get_uint8()
        tmp = bytearray(len_)
        buff.get(tmp)
        if len(tmp) != 7 or bytes(tmp[:6]) != bytes.fromhex('608574050801'):
            if xml:
                return False
            raise GXDLMSException(
                AssociationResult.PERMANENT_REJECTED, SourceDiagnostic.NOT_SUPPORTED
            )
        name = tmp[6]
        if xml:
            if name == 1:
                if xml.output_type == TranslatorOutputType.SIMPLE_XML:
                    xml.append_line(
                        TranslatorGeneralTags.APPLICATION_CONTEXT_NAME, "Value", "LN"
                    )
                else:
                    xml.append_line(
                        TranslatorGeneralTags.APPLICATION_CONTEXT_NAME, None, "1"
                    )
                settings.set_use_logical_name_referencing(True)
            elif name == 3:
                if xml.output_type == TranslatorOutputType.SIMPLE_XML:
                    xml.append_line(
                        TranslatorGeneralTags.APPLICATION_CONTEXT_NAME,
                        "Value",
                        "LN_WITH_CIPHERING",
                    )
                else:
                    xml.append_line(
                        TranslatorGeneralTags.APPLICATION_CONTEXT_NAME, None, "3"
                    )
                settings.set_use_logical_name_referencing(True)
            elif name == 2:
                if xml.output_type == TranslatorOutputType.SIMPLE_XML:
                    xml.append_line(
                        TranslatorGeneralTags.APPLICATION_CONTEXT_NAME, "Value", "SN"
                    )
                else:
                    xml.append_line(
                        TranslatorGeneralTags.APPLICATION_CONTEXT_NAME, None, "2"
                    )
                settings.set_use_logical_name_referencing(False)
            elif name == 4:
                if xml.output_type == TranslatorOutputType.SIMPLE_XML:
                    xml.append_line(
                        TranslatorGeneralTags.APPLICATION_CONTEXT_NAME,
                        "Value",
                        "SN_WITH_CIPHERING",
                    )
                else:
                    xml.append_line(
                        TranslatorGeneralTags.APPLICATION_CONTEXT_NAME, None, "4"
                    )
                settings.set_use_logical_name_referencing(False)
            else:
                return False
            return True
        if settings.get_use_logical_name_referencing():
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
        tag = buff.get_uint8()
        if settings.is_server:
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
            xml.append_comment("Error: Invalid data size.")
        #  Opening tags
        if xml:
            if settings.is_server:
                xml.append_start_tag(Command.AARQ)
            else:
                xml.append_start_tag(Command.AARE)
        ret = _GXAPDU.parse_pdu2(settings, cipher, buff, xml)
        #  Closing tags
        if xml:
            if settings.is_server:
                xml.append_end_tag(Command.AARQ)
            else:
                xml.append_end_tag(Command.AARE)
        return ret

    parsePDU = _deprecated_method(parse_pdu, "parsePDU", "parse_pdu")

    @classmethod
    @_canonical_api(
        "parseProtocolVersion", "parse_protocol_version", "class", {}, "method"
    )
    def parse_protocol_version(cls, settings, buff, xml):
        #  Get count.
        """Execute the parse protocol version operation using the supplied protocol state."""
        buff.get_uint8()
        unusedBits = buff.get_uint8()
        value = buff.get_uint8()
        sb = _GXCommon.to_bit_string(value, 8 - unusedBits)
        if settings.is_server and xml is None:
            if not value & 0x80:
                raise GXDLMSException(
                    AssociationResult.PERMANENT_REJECTED,
                    AcseServiceProvider.NO_COMMON_ACSE_VERSION,
                )
            sb = '1'
        settings.protocol_version = sb
        if xml:
            xml.append_line(
                TranslatorTags.PROTOCOL_VERSION,
                "Value",
                settings.protocol_version,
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
            tag = buff.get_uint8()
            if settings.is_server and tag in (0xA2, 0xA3, 0xA4, 0xA5, 0xA8, 0xA9):
                field_length = _GXCommon.get_object_count(buff)
                buff.position += field_length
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
                if buff.get_uint8() != 3:
                    raise ValueError("Invalid tag.")
                if settings.is_server:
                    #  Choice for result (INTEGER, universal)
                    if buff.get_uint8() != BerType.OCTET_STRING:
                        raise ValueError("Invalid tag.")
                    len_ = buff.get_uint8()
                    tmp = bytearray(len_)
                    buff.get(tmp)
                    try:
                        settings.source_system_title = tmp
                    except Exception as ex:
                        if xml is None:
                            raise ex
                    if xml:
                        #  RespondingAPTitle
                        if xml.comments:
                            xml.append_comment(
                                _GXCommon.system_title_to_string(
                                    settings.standard,
                                    settings.source_system_title,
                                    True,
                                )
                            )
                        xml.append_line(
                            TranslatorTags.CALLED_AP_TITLE,
                            "Value",
                            GXByteBuffer.hex(tmp, False),
                        )
                else:
                    #  Choice for result (INTEGER, universal)
                    if buff.get_uint8() != BerType.INTEGER:
                        raise ValueError("Invalid tag.")
                    #  Get length.
                    if buff.get_uint8() != 1:
                        raise ValueError("Invalid tag.")
                    resultComponent = AssociationResult(buff.get_uint8())
                    if xml:
                        if resultComponent != AssociationResult.ACCEPTED:
                            xml.append_comment(str(resultComponent))
                        xml.append_line(
                            TranslatorGeneralTags.ASSOCIATION_RESULT,
                            "Value",
                            xml.integer_to_hex(resultComponent, 2),
                        )
                        xml.append_start_tag(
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
                len_ = buff.get_uint8()
                tag = buff.get_uint8()
                len_ = buff.get_uint8()
                tmp = bytearray(len_)
                buff.get(tmp)
                try:
                    settings.set_source_system_title(tmp)
                except Exception as ex:
                    if xml is None:
                        raise ex
                expected = getattr(settings, 'expected_client_system_title', None)
                if (
                    settings.is_server
                    and xml is None
                    and expected
                    and bytes(tmp) != bytes(expected)
                ):
                    raise GXDLMSException(
                        AssociationResult.PERMANENT_REJECTED,
                        SourceDiagnostic.AUTHENTICATION_FAILURE,
                    )
                _GXAPDU.append_client_system_title_to_xml(settings, xml)
            elif (
                tag
                == BerType.CONTEXT
                | BerType.CONSTRUCTED
                | PduType.SENDER_ACSE_REQUIREMENTS
            ):
                #  0xAA
                len_ = buff.get_uint8()
                tag = buff.get_uint8()
                len_ = buff.get_uint8()
                tmp = bytearray(len_)
                buff.get(tmp)
                settings.set_server_to_client_challenge(tmp)
                _GXAPDU.append_server_system_title_to_xml(settings, xml, tag)
            elif (
                tag
                == BerType.CONTEXT
                | BerType.CONSTRUCTED
                | PduType.CALLING_AE_INVOCATION_ID
            ):
                #  0xA9
                len_ = buff.get_uint8()
                tag = buff.get_uint8()
                len_ = buff.get_uint8()
                settings.user_id = buff.get_uint8()
                if xml:
                    #  CallingAPTitle
                    xml.append_line(
                        TranslatorGeneralTags.CALLING_AE_INVOCATION_ID,
                        "Value",
                        xml.integer_to_hex(settings.user_id, 2),
                    )
            elif (
                tag
                == BerType.CONTEXT
                | BerType.CONSTRUCTED
                | PduType.CALLED_AE_INVOCATION_ID
            ):
                #  0xA5
                len_ = buff.get_uint8()
                tag = buff.get_uint8()
                len_ = buff.get_uint8()
                settings.user_id = buff.get_uint8()
                if xml:
                    #  CallingAPTitle
                    xml.append_line(
                        TranslatorGeneralTags.CALLED_AE_INVOCATION_ID,
                        "Value",
                        xml.integer_to_hex(settings.get_user_id(), 2),
                    )
            elif tag == BerType.CONTEXT | BerType.CONSTRUCTED | 7:
                #  0xA7
                len_ = buff.get_uint8()
                tag = buff.get_uint8()
                len_ = buff.get_uint8()
                settings.user_id = buff.get_uint8()
                if xml:
                    #  CallingAPTitle
                    xml.append_line(
                        TranslatorGeneralTags.RESPONDING_AE_INVOCATION_ID,
                        "Value",
                        xml.integer_to_hex(settings.user_id, 2),
                    )
            elif (
                tag
                == BerType.CONTEXT
                | BerType.CONSTRUCTED
                | PduType.CALLING_AP_INVOCATION_ID
            ):
                #  0xA8
                if buff.get_uint8() != 3:
                    raise ValueError("Invalid tag.")
                if buff.get_uint8() != 2:
                    raise ValueError("Invalid length.")
                if buff.get_uint8() != 1:
                    raise ValueError("Invalid tag length.")
                #  Get value.
                len_ = buff.get_uint8()
                if xml:
                    #  CallingApInvocationId
                    xml.append_line(
                        TranslatorTags.CALLING_AP_INVOCATION_ID,
                        "Value",
                        xml.integer_to_hex(len_, 2),
                    )
            elif tag in (
                BerType.CONTEXT | PduType.SENDER_ACSE_REQUIREMENTS,
                BerType.CONTEXT | PduType.CALLING_AP_INVOCATION_ID,
            ):
                #  0x88
                #  Get sender ACSE-requirements field component.
                if buff.get_uint8() != 2:
                    raise ValueError("Invalid tag.")
                if buff.get_uint8() != BerType.OBJECT_DESCRIPTOR:
                    raise ValueError("Invalid tag.")
                #  Get only value because client application is
                #  sending system title with LOW authentication.
                buff.get_uint8()
                if xml:
                    xml.append_line(tag, "Value", "1")
            elif tag in (
                BerType.CONTEXT | PduType.MECHANISM_NAME,
                BerType.CONTEXT | PduType.CALLING_AE_INVOCATION_ID,
            ):
                #  0x89
                _GXAPDU.update_authentication(settings, buff)
                if xml:
                    if xml.output_type == TranslatorOutputType.SIMPLE_XML:
                        str_ = Authentication.to_string(settings.authentication)
                        xml.append_line(tag, "Value", str_)
                    else:
                        xml.append_line(tag, "Value", str(settings.authentication))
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
                    len_ = buff.get_uint8()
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
        if settings.is_server:
            #  Get len.
            if buff.get_uint8() != 3:
                raise ValueError("Invalid tag.")
            #  Choice for result (Universal, Octetstring type)
            if buff.get_uint8() != BerType.INTEGER:
                raise ValueError("Invalid tag.")
            if buff.get_uint8() != 1:
                raise ValueError("Invalid tag length.")
            #  Get value.
            len_ = buff.get_uint8()
            if xml:
                #  RespondingAPTitle
                xml.append_line(
                    TranslatorTags.CALLED_AP_INVOCATION_ID,
                    "Value",
                    xml.integer_to_hex(len_, 2),
                )
        else:
            #  Get length.
            if buff.get_uint8() != 0xA:
                raise ValueError("Invalid tag.")
            #  Choice for result (Universal, Octet string type)
            if buff.get_uint8() != BerType.OCTET_STRING:
                raise ValueError("Invalid tag.")
            #  responding-AP-title-field
            #  Get length.
            len_ = buff.get_uint8()
            tmp = bytearray(len_)
            buff.get(tmp)
            settings.set_source_system_title(tmp)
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
        len_ = buff.get_uint8()
        #  ACSE service user tag.
        tag = buff.get_uint8()
        len_ = buff.get_uint8()
        if settings.is_server:
            calledAEQualifier = bytearray(len_)
            buff.get(calledAEQualifier)
            if xml:
                xml.append_line(
                    TranslatorTags.CALLED_AE_QUALIFIER,
                    "Value",
                    GXByteBuffer.hex(calledAEQualifier, False),
                )
        else:
            #  Result source diagnostic component.
            tag = buff.get_uint8()
            if tag != BerType.INTEGER:
                raise ValueError("Invalid tag.")
            len_ = buff.get_uint8()
            if len_ != 1:
                raise ValueError("Invalid tag.")
            resultDiagnosticValue = SourceDiagnostic(buff.get_uint8())
            if xml:
                if resultDiagnosticValue != SourceDiagnostic.NONE:
                    xml.append_comment(str(resultDiagnosticValue))
                xml.append_line(
                    TranslatorGeneralTags.ACSE_SERVICE_USER,
                    "Value",
                    xml.integer_to_hex(resultDiagnosticValue, 2),
                )
                xml.append_end_tag(TranslatorGeneralTags.RESULT_SOURCE_DIAGNOSTIC)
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
            if xml.output_type == TranslatorOutputType.SIMPLE_XML:
                xml.append_line(
                    tag,
                    None,
                    GXByteBuffer.hex(
                        settings.get_server_to_client_challenge(),
                        False,
                    ),
                )
            else:
                xml.append(tag, True)
                xml.append(TranslatorGeneralTags.CHAR_STRING, True)
                xml.append(
                    GXByteBuffer.hex(
                        settings.get_server_to_client_challenge(),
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
            xml.append_line(
                TranslatorGeneralTags.CALLING_AP_TITLE,
                "Value",
                GXByteBuffer.hex(
                    settings.source_system_title,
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
            xml.append_line(
                TranslatorGeneralTags.RESPONDING_AP_TITLE,
                "Value",
                GXByteBuffer.hex(
                    settings.source_system_title,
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
        len_ = buff.get_uint8()
        #  Get authentication information.
        if buff.get_uint8() != 0x80:
            raise ValueError("Invalid tag.")
        len_ = buff.get_uint8()
        tmp = bytearray(len_)
        buff.get(tmp)
        if settings.authentication == Authentication.LOW:
            settings.password = tmp
        else:
            settings.client_to_server_challenge = tmp
        if xml:
            if xml.output_type == TranslatorOutputType.SIMPLE_XML:
                if GXByteBuffer.is_ascii_string(tmp):
                    xml.append_comment(tmp.decode("utf-8"))
                xml.append_line(
                    TranslatorGeneralTags.CALLING_AUTHENTICATION,
                    "Value",
                    GXByteBuffer.hex(tmp, False),
                )
            else:
                xml.append_start_tag(TranslatorGeneralTags.CALLING_AUTHENTICATION)
                xml.append_start_tag(TranslatorGeneralTags.CHAR_STRING)
                if settings.authentication == Authentication.LOW:
                    xml.append(GXByteBuffer.hex(settings.password, False))
                else:
                    xml.append(
                        GXByteBuffer.hex(
                            settings.client_to_server_challenge,
                            False,
                        )
                    )
                xml.append_end_tag(TranslatorGeneralTags.CHAR_STRING)
                xml.append_end_tag(TranslatorGeneralTags.CALLING_AUTHENTICATION)

    updatePassword = _deprecated_method(
        update_password, "updatePassword", "update_password"
    )

    @classmethod
    @_canonical_api(
        "updateAuthentication", "update_authentication", "class", {}, "method"
    )
    def update_authentication(cls, settings, buff):
        """Execute the update authentication operation using the supplied protocol state."""
        ch = buff.get_uint8()
        if buff.get_uint8() != 0x60:
            raise ValueError("Invalid tag.")
        if buff.get_uint8() != 0x85:
            raise ValueError("Invalid tag.")
        if buff.get_uint8() != 0x74:
            raise ValueError("Invalid tag.")
        if buff.get_uint8() != 0x05:
            raise ValueError("Invalid tag.")
        if buff.get_uint8() != 0x08:
            raise ValueError("Invalid tag.")
        if buff.get_uint8() != 0x02:
            raise ValueError("Invalid tag.")
        ch = buff.get_uint8()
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
        data.set_uint8(Command.INITIATE_RESPONSE)
        #  Usage field for the response allowed component (not used)
        data.set_uint8(1 if settings.quality_of_service else 0)
        if settings.quality_of_service:
            data.set_int8(settings.quality_of_service)
        #  DLMS Version Number
        data.set_uint8(6)
        data.set_uint8(0x5F)
        data.set_uint8(0x1F)
        #  length of the conformance block
        data.set_uint8(0x04)
        #  encoding the number of unused bits in the bit string
        data.set_uint8(0x00)
        cls.set_conformance_to_array(
            settings.negotiated_conformance,
            data,
        )
        data.set_uint16(
            settings.max_server_pdu_size
            if settings.is_server
            else settings.max_pdu_size
        )
        #  VAA Name VAA name (0x0007 for LN referencing and 0xFA00 for SN)
        if settings.get_use_logical_name_referencing():
            data.set_uint16(0x0007)
        else:
            data.set_uint16(0xFA00)
        if cipher and cipher.is_ciphered():
            p = AesGcmParameter(
                Command.GLO_INITIATE_RESPONSE,
                cipher.system_title,
                cipher.block_cipher_key,
                cipher.authentication_key,
            )
            p.security = cipher.security
            p.invocation_counter = cipher.invocation_counter
            cipher.invocation_counter += 1
            return GXCiphering.encrypt(p, data.array())

        if settings.increase_invocation_counter_for_g_mac_authentication:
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

    # pylint: disable=too-many-positional-arguments
    def generate_aare(
        cls, settings, data, result, diagnostic, cipher, error_data, encrypted_data
    ):
        """Server generates AARE message."""
        offset = len(data)
        #  Set AARE tag and length 0x61
        data.set_uint8(
            BerType.APPLICATION | BerType.CONSTRUCTED | PduType.APPLICATION_CONTEXT_NAME
        )
        #  Length is updated later.
        data.set_uint8(0)
        cls.generate_application_context_name(settings, data, cipher)
        #  Result 0xA2
        data.set_uint8(BerType.CONTEXT | BerType.CONSTRUCTED | BerType.INTEGER)
        data.set_uint8(3)
        #  len
        data.set_uint8(BerType.INTEGER)
        #  Tag
        #  Choice for result (INTEGER, universal)
        data.set_uint8(1)
        #  Len
        data.set_uint8(result)
        #  ResultValue
        #  SourceDiagnostic
        data.set_uint8(0xA3)
        data.set_uint8(5)
        #  len
        data.set_uint8(0xA2 if isinstance(diagnostic, AcseServiceProvider) else 0xA1)
        #  Tag
        data.set_uint8(3)
        #  len
        data.set_uint8(2)
        #  Tag
        #  Choice for result (INTEGER, universal)
        data.set_uint8(1)
        #  Len
        #  diagnostic
        data.set_uint8(diagnostic)
        #  SystemTitle
        if cipher and (
            settings.authentication == Authentication.HIGH_GMAC or cipher.is_ciphered()
        ):
            data.set_uint8(
                BerType.CONTEXT | BerType.CONSTRUCTED | PduType.CALLED_AP_INVOCATION_ID
            )
            data.set_uint8((2 + len(cipher.system_title)))
            data.set_uint8(BerType.OCTET_STRING)
            data.set_uint8(len(cipher.system_title))
            data.set(cipher.system_title)
        #  Add CalledAEInvocationId.
        if settings.user_id != -1:
            data.set_uint8(
                BerType.CONTEXT | BerType.CONSTRUCTED | PduType.CALLED_AE_INVOCATION_ID
            )
            #  LEN
            data.set_uint8(3)
            data.set_uint8(BerType.INTEGER)
            #  LEN
            data.set_uint8(1)
            data.set_uint8(settings.user_id)
        if settings.authentication > Authentication.LOW:
            #  Add server ACSE-requirenents field component.
            data.set_uint8(0x88)
            data.set_uint8(0x02)
            #  Len.
            data.set_uint16(0x0780)
            #  Add tag.
            data.set_uint8(0x89)
            data.set_uint8(0x07)
            #  Len
            data.set_uint8(0x60)
            data.set_uint8(0x85)
            data.set_uint8(0x74)
            data.set_uint8(0x05)
            data.set_uint8(0x08)
            data.set_uint8(0x02)
            data.set_uint8(settings.authentication)
            #  Add tag.
            data.set_uint8(0xAA)
            data.set_uint8((2 + len(settings.server_to_client_challenge)))
            #  Len
            data.set_uint8(BerType.CONTEXT)
            data.set_uint8(len(settings.server_to_client_challenge))
            data.set(settings.server_to_client_challenge)
        if (
            result == AssociationResult.ACCEPTED
            or not cipher
            or cipher.security == Security.NONE
        ):
            #  Add User Information
            #  Tag 0xBE
            data.set_uint8(
                BerType.CONTEXT | BerType.CONSTRUCTED | PduType.USER_INFORMATION
            )
            if encrypted_data:
                tmp2 = GXByteBuffer(2 + len(encrypted_data))
                tmp2.set_uint8(Command.GLO_INITIATE_RESPONSE)
                _GXCommon.set_object_count(len(encrypted_data), tmp2)
                tmp2.set(encrypted_data)
                tmp = tmp2.array()
            else:
                if error_data:
                    tmp = error_data
                else:
                    tmp = cls.get_user_information(settings, cipher)
            data.set_uint8(2 + (len(tmp)))
            #  Coding the choice for user-information (Octet STRING, universal)
            data.set_uint8(BerType.OCTET_STRING)
            #  Length
            data.set_uint8(len(tmp))
            data.set(tmp)
        data.set_uint8((len(data) - offset - 2), (offset + 1))

    generateAARE = _deprecated_method(generate_aare, "generateAARE", "generate_aare")
