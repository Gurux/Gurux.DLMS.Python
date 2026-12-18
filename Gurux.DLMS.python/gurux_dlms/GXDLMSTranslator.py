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

"""Public protocol APIs for GXDLMSTranslator; obsolete spellings remain compatible."""

from __future__ import print_function

import xml.etree.ElementTree as ET
import hashlib

from ._api_migration import (
    _api_slot,
    _api_value,
    _canonical_api,
    _deprecated_method,
    _migrated_attribute,
)

from .internal._GXCommon import _GXCommon
from .GXByteBuffer import GXByteBuffer
from .ActionRequestType import ActionRequestType
from .enums.TranslatorOutputType import TranslatorOutputType
from .TranslatorSimpleTags import TranslatorSimpleTags
from .TranslatorStandardTags import TranslatorStandardTags
from .GXDLMSTranslatorStructure import GXDLMSTranslatorStructure
from .GXDLMSSettings import GXDLMSSettings
from .enums import Command, Security
from .GXCiphering import GXCiphering
from .GXReplyData import GXReplyData
from .GXDLMSLNCommandHandler import GXDLMSLNCommandHandler
from .GXDLMSSNCommandHandler import GXDLMSSNCommandHandler
from ._GXAPDU import _GXAPDU
from .GXDLMS import GXDLMS
from .TranslatorTags import TranslatorTags
from .internal._GXDataInfo import _GXDataInfo
from .GXDLMSXmlSettings import GXDLMSXmlSettings
from .enums.InterfaceType import InterfaceType
from .enums.DataType import DataType
from .GXDLMSLNParameters import GXDLMSLNParameters
from .enums.HdlcFrameType import HdlcFrameType
from .GXDLMSSNParameters import GXDLMSSNParameters
from .enums.BerType import BerType
from .enums.RequestTypes import RequestTypes
from .GXDLMSConverter import GXDLMSConverter
from ._HDLCInfo import _HDLCInfo
from .TranslatorGeneralTags import TranslatorGeneralTags
from .SingleReadResponse import SingleReadResponse
from .VariableAccessSpecification import VariableAccessSpecification
from .enums.AccessServiceCommandType import AccessServiceCommandType
from .enums.Service import Service
from .ServiceError import ServiceError
from .enums.Priority import Priority
from .enums.ServiceClass import ServiceClass
from .GXDateTime import GXDateTime
from .SetResponseType import SetResponseType
from .GetCommandType import GetCommandType
from .SetRequestType import SetRequestType
from .enums.ErrorCode import ErrorCode
from .ActionResponseType import ActionResponseType
from .enums.Authentication import Authentication
from .enums.AssociationResult import AssociationResult
from .enums.SourceDiagnostic import SourceDiagnostic
from .AesGcmParameter import AesGcmParameter
from .GXDLMSException import GXDLMSException
from .enums.Standard import Standard
from .enums.Conformance import Conformance
from .objects.enums.SecuritySuite import SecuritySuite
from .IGXCryptoNotifier import IGXCryptoNotifier
from .GXDLMSTranslatorMessage import GXDLMSTranslatorMessage
from .plc.enums import PlcSourceAddress, PlcDestinationAddress
from ._translator_transport import (
    clear_transport,
    extract_frame,
    hdlc_sequence_comment,
    identify,
    translate_transport,
)
from ._translator_pdu import pdu_to_xml, xml_to_pdu
from .ecdsa.GXEcdsa import GXEcdsa
from .GXCryptoKeyParameter import GXCryptoKeyParameter
from .ecdsa.GXPublicKey import GXPublicKey
from .GXDLMSChipperingStream import GXDLMSChipperingStream
from .objects.enums.CertificateType import CertificateType
from .asn.enums.KeyUsage import KeyUsage
from .internal._GXCompactArray import encode_compact_array


# pylint:disable=bad-option-value,too-many-instance-attributes,too-many-function-args,too-many-public-methods,too-many-public-methods,too-many-function-args,too-many-instance-attributes,old-style-class,raise-missing-from
class GXDLMSTranslator(IGXCryptoNotifier):
    """
    This class is used to translate DLMS frame or PDU to xml.
    """

    @classmethod
    def hex_to_bytes(cls, value):
        """Decode the hexadecimal format accepted by the native byte buffer."""
        return GXByteBuffer.hex_to_bytes(value)

    @classmethod
    def to_hex(cls, value, add_space=True, index=0, count=None):
        """Format the selected byte range without changing a buffer's position."""
        if isinstance(value, GXByteBuffer):
            value = value.array()
        return GXByteBuffer.hex(value, add_space, index, count)

    hexToBytes = _deprecated_method(hex_to_bytes, "hexToBytes", "hex_to_bytes")
    toHex = _deprecated_method(to_hex, "toHex", "to_hex")

    def __init__(self, type_=TranslatorOutputType.SIMPLE_XML):
        """
        Constructor.
        type_: Translator output type.
        """
        self.tags = dict()
        self.tags_by_name = dict()
        # Are numeric values shows as hex.
        self.hex = type_ == TranslatorOutputType.SIMPLE_XML
        # Is string serialized as hex.  {@link messageToXml} {@link PduOnly}
        self.show_string_as_hex = False
        # Sending data in multiple frames.
        self._hdlc_last_information = {}
        self._hdlc_next_frame = False
        self.multiple_frames = False
        # If only PDUs are shown and PDU is received on parts.
        self.pdu_frames = GXByteBuffer()
        # Is only PDU shown when data is parsed with messageToXml.
        # {@link messageToXml} {@link CompleatePdu}
        self.pdu_only = False
        self.output_type = None
        # Is XML declaration skipped.
        self.omit_xml_declaration = False
        # Is XML name space skipped.
        self.omit_xml_name_space = False
        # Add comments.
        self.comments = False
        # Used security.
        self.security = Security.NONE
        # System title.
        self.system_title = "ABCDEFGH".encode()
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
        # Authentication key.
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
        # Invocation Counter.
        self.invocation_counter = 0
        # Dedicated key.
        self.dedicated_key = None
        # Server system title.
        self.server_system_title = None
        self.output_type = type_
        # Is only complete PDU parsed and shown.
        self.complete_pdu = False
        self.__getTags(self.output_type, self.tags, self.tags_by_name)
        self.standard = Standard.DLMS
        # Cipher suite and native key pairs used by offline secure translation.
        self.security_suite = SecuritySuite.SUITE_0
        self.use_general_protection = False
        self.keys = []
        self.signing_key_pair = None
        self.tls_key_pair = None
        self.ephemeral_key_pair = None
        self.key_agreement_key_pair = None
        # Optional synchronous callbacks; exceptions propagate to the caller.
        self.keys_handler = None
        self.crypto_handler = None
        self.pdu_handler = None

    #
    # Find next frame from the string.  Position of data is set to the begin of
    # new frame.  If PDU is None it is not updated.
    #
    # @param data
    #            Data where frame is search.
    # @param pdu
    #            PDU of received frame is set here.
    # Is new frame found.
    @_canonical_api("findNextFrame", "find_next_frame", "instance", {}, "method")
    def find_next_frame(self, msg, pdu=None, client_address=0, server_address=0):
        """Find a complete frame, optionally matching either address direction.

        The input position points to the frame start on success and is restored
        on failure. ``pdu`` is filled only when supplied. Physical CRCs are
        checked without interpreting or accepting application authentication.
        """
        if not isinstance(msg, GXDLMSTranslatorMessage):
            message = GXDLMSTranslatorMessage()
            message.message = (
                msg if isinstance(msg, GXByteBuffer) else GXByteBuffer(msg)
            )
            msg = message
        buffer = msg.message
        original = buffer.position
        requested = msg.interface_type
        msg.exception = None
        msg.source_address = msg.target_address = 0
        for position in range(original, buffer.size):
            buffer.position = position
            try:
                framing = requested if requested is not None else identify(buffer)
                _, payload, metadata = extract_frame(buffer, framing)
                addresses = metadata["source_address"], metadata["target_address"]
                if client_address and client_address not in addresses:
                    continue
                if server_address and server_address not in addresses:
                    continue
                msg.interface_type = framing
                msg.source_address, msg.target_address = addresses
                msg.more_data = (
                    RequestTypes.FRAME if metadata["more_data"] else RequestTypes.NONE
                )
                if pdu is not None:
                    pdu.clear()
                    pdu.set(payload)
                buffer.position = position
                return True
            except (ValueError, IndexError, EOFError) as error:
                msg.exception = error
        buffer.position = original
        return False

    def _find_next_frame_legacy(self, msg, pdu):
        """Preserve the historical positional signature for the deprecated alias."""
        return self.find_next_frame(msg, pdu)

    findNextFrame = _deprecated_method(
        _find_next_frame_legacy, "findNextFrame", "find_next_frame"
    )

    #
    # Find next frame from the string.  Position of data is set to the begin of
    # new frame.  If PDU is None it is not updated.
    #
    # @param data
    #            Data where frame is search.
    # @param pdu
    #            PDU of received frame is set here.
    # @param type
    #            Interface type.
    # Is new frame found.
    #
    @_canonical_api("findNextFrame_0", "find_next_frame_0", "instance", {}, "method")
    def find_next_frame_0(self, data, pdu, type_):
        """Find a complete frame of the requested interface using the common search."""
        msg = GXDLMSTranslatorMessage()
        msg.message = data if isinstance(data, GXByteBuffer) else GXByteBuffer(data)
        msg.interface_type = type_
        return self.find_next_frame(msg, pdu)

    findNextFrame_0 = _deprecated_method(
        find_next_frame_0, "findNextFrame_0", "find_next_frame_0"
    )

    #
    # Get all tags.
    #
    # @param type
    #            Output type.
    # @param list
    #            List of tags by ID.
    # @param tagsByName
    #            List of tags by name.
    #
    @classmethod
    def __getTags(cls, type_, list_, tagsByName):
        """Get all tags. Output type. List of tags by ID. List of tags by name."""
        if type_ == TranslatorOutputType.SIMPLE_XML:
            TranslatorSimpleTags.get_general_tags(list_)
            TranslatorSimpleTags.get_sn_tags(list_)
            TranslatorSimpleTags.get_ln_tags(list_)
            TranslatorSimpleTags.get_glo_tags(list_)
            TranslatorSimpleTags.get_ded_tags(list_)
            TranslatorSimpleTags.get_translator_tags(list_)
            TranslatorSimpleTags.get_data_type_tags(list_)
        else:
            TranslatorStandardTags.get_general_tags(list_)
            TranslatorStandardTags.get_sn_tags(list_)
            TranslatorStandardTags.get_ln_tags(list_)
            TranslatorStandardTags.get_glo_tags(list_)
            TranslatorStandardTags.get_ded_tags(list_)
            TranslatorStandardTags.get_translator_tags(list_)
            TranslatorStandardTags.get_data_type_tags(list_)
        list_[Command.GENERAL_SIGNING] = (
            "GeneralSigning"
            if type_ == TranslatorOutputType.SIMPLE_XML
            else "general-signing"
        )
        list_[Command.DATA_NOTIFICATION_CONFIRM] = (
            "DataNotificationConfirm"
            if type_ == TranslatorOutputType.SIMPLE_XML
            else "data-notification-confirm"
        )
        list_[TranslatorTags.CONTENT] = (
            "Content" if type_ == TranslatorOutputType.SIMPLE_XML else "content"
        )
        list_[TranslatorTags.SIGNATURE] = (
            "Signature" if type_ == TranslatorOutputType.SIMPLE_XML else "signature"
        )
        #  Simple is not case sensitive.
        lowercase = type_ == TranslatorOutputType.SIMPLE_XML
        for it in list_:
            str_ = list_[it]
            if lowercase:
                str_ = str_.lower()
            if str_ not in tagsByName:
                tagsByName[str_] = it

    @_canonical_api("getPdu", "get_pdu", "instance", {}, "method")
    def get_pdu(self, value, interface_type=None):
        """Extract one transport payload from bytes or a caller-owned buffer.

        ``interface_type`` selects transports without an identifying marker,
        such as SMS. A supplied buffer advances only after successful parsing.
        """
        return self.get_pdu_0(value, interface_type)

    def _get_pdu_legacy(self, value):
        """Preserve the historical signature while forwarding to native extraction."""
        return self.get_pdu(value)

    getPdu = _deprecated_method(_get_pdu_legacy, "getPdu", "get_pdu")

    #
    # Identify used DLMS framing type.
    #
    # @param value
    #            Input data.
    # Interface type.
    #
    @classmethod
    @_canonical_api("getDlmsFraming", "get_dlms_framing", "class", {}, "method")
    def get_dlms_framing(cls, value):
        """Identify a transport header while preserving a supplied buffer position.

        Hexadecimal text, bytes and GXByteBuffer inputs are accepted. A buffer
        containing no recognized header raises ValueError.
        """
        if not isinstance(value, GXByteBuffer):
            value = GXByteBuffer(value)
        original = value.position
        try:
            for position in range(original, value.size):
                value.position = position
                try:
                    return cls._framing_at(value)
                except (ValueError, IndexError, EOFError):
                    continue
            raise ValueError("Invalid DLMS framing.")
        finally:
            value.position = original

    getDlmsFraming = _deprecated_method(
        get_dlms_framing, "getDlmsFraming", "get_dlms_framing"
    )

    @classmethod
    def _framing_at(cls, value):
        """Identify a transport header at the current position without consuming it."""
        return identify(value)

    @classmethod
    def get_hdlc_address_info(cls, reply):
        """Return (target, source, control) while preserving the buffer position.

        Each HDLC address is limited to four octets. Truncated or unterminated
        address fields raise ValueError or IndexError.
        """
        if not isinstance(reply, GXByteBuffer):
            reply = GXByteBuffer(reply)
        position = reply.position
        try:
            if reply.get_uint8() != 0x7E or reply.available() < 5:
                raise ValueError("Invalid HDLC header")
            reply.get_uint16()
            addresses = []
            for _ in range(2):
                address = 0
                for count in range(4):
                    value = reply.get_uint8()
                    address = (address << 7) | (value >> 1)
                    if value & 1:
                        break
                    if count == 3:
                        raise ValueError("Invalid HDLC address")
                addresses.append(address)
            return addresses[0], addresses[1], reply.get_uint8()
        finally:
            reply.position = position

    @classmethod
    def get_wrapper_address_info(cls, reply):
        """Return (target, source) from a wrapper header without consuming it."""
        if not isinstance(reply, GXByteBuffer):
            reply = GXByteBuffer(reply)
        position = reply.position
        try:
            if reply.available() < 8 or reply.get_uint16() != 1:
                raise ValueError("Invalid wrapper header")
            source, target = reply.get_uint16(), reply.get_uint16()
            return target, source
        finally:
            reply.position = position

    @classmethod
    def get_address_info(cls, type_, reply):
        """Return (target, source) for HDLC or wrapper framing; reject other types."""
        if type_ in (InterfaceType.HDLC, InterfaceType.HDLC_WITH_MODE_E):
            return cls.get_hdlc_address_info(reply)[:2]
        if type_ == InterfaceType.WRAPPER:
            return cls.get_wrapper_address_info(reply)
        raise ValueError("Invalid interface type")

    @classmethod
    def get_logical_and_physical_address(cls, value):
        """Split the combined HDLC server address into logical and physical parts."""
        shift = 14 if value > 0x3FFF else 7
        return value >> shift, value & ((1 << shift) - 1)

    @_canonical_api("getPdu_0", "get_pdu_0", "instance", {}, "method")
    def get_pdu_0(self, value, interface_type=None):
        """Extract a validated physical frame payload and advance past that frame."""
        buffer = value if isinstance(value, GXByteBuffer) else GXByteBuffer(value)
        end, payload, _ = extract_frame(buffer, interface_type)
        buffer.position = end
        return bytearray(payload)

    def _get_pdu_buffer_legacy(self, value):
        """Preserve the historical buffer overload's deprecated signature."""
        return self.get_pdu_0(value)

    getPdu_0 = _deprecated_method(_get_pdu_buffer_legacy, "getPdu_0", "get_pdu_0")

    @_canonical_api("getCiphering", "get_ciphering", "instance", {}, "method")
    def get_ciphering(self, settings, force):
        """Configure independent cipher state for one translation operation.

        Key material is borrowed for this operation. National conventions and
        the selected suite are forwarded even when no APDU security is used.
        """
        settings.standard = self.standard
        if force or self.security != Security.NONE:
            c = GXCiphering(self.system_title)
            c.security_suite = self.security_suite
            c.signing_key_pair = self.signing_key_pair
            c.tls_key_pair = self.tls_key_pair
            c.ephemeral_key_pair = self.ephemeral_key_pair
            c.key_agreement_key_pair = self.key_agreement_key_pair
            c.security = self.security
            _api_slot(c, "system_title", "systemTitle").value = self.system_title
            _api_slot(c, "block_cipher_key", "blockCipherKey").value = (
                self.block_cipher_key
            )
            _api_slot(c, "authentication_key", "authenticationKey").value = (
                self.authentication_key
            )
            _api_slot(c, "invocation_counter", "invocationCounter").value = (
                self.invocation_counter
            )
            _api_slot(c, "dedicated_key", "dedicatedKey").value = self.dedicated_key
            _api_slot(settings, "source_system_title", "sourceSystemTitle").value = (
                self.server_system_title
            )
            settings.cipher = c
            if self.use_general_protection:
                settings.proposed_conformance |= Conformance.GENERAL_PROTECTION
                settings.negotiated_conformance |= Conformance.GENERAL_PROTECTION
            else:
                settings.proposed_conformance &= ~Conformance.GENERAL_PROTECTION
                settings.negotiated_conformance &= ~Conformance.GENERAL_PROTECTION
        else:
            settings.cipher = None

    getCiphering = _deprecated_method(get_ciphering, "getCiphering", "get_ciphering")

    #
    # Clear {@link messageToXml} internal settings.
    #
    def clear(self):
        """Reset the mutable protocol state to its existing initial values."""
        clear_transport(self)
        self.multiple_frames = False
        self.pdu_frames.clear()

    @classmethod
    @_canonical_api("checkFrame", "check_frame", "class", {}, "method")
    def check_frame(cls, frame_, xml):
        """Execute the check frame operation using the supplied protocol state."""
        if frame_ == 0x93:
            _api_value(xml, "append_comment", "appendComment")("SNRM frame.")
        elif frame_ == 0x73:
            _api_value(xml, "append_comment", "appendComment")("UA frame.")
        elif (frame_ & 3) == HdlcFrameType.U_FRAME:
            #  Handle U-frame.
            _api_value(xml, "append_comment", "appendComment")("U frame.")
        elif not frame_ & 1:
            #  I-frame.
            if frame_ == 0x10:
                _api_value(xml, "append_comment", "appendComment")("AARQ frame.")
            elif frame_ == 0x30:
                _api_value(xml, "append_comment", "appendComment")("AARE frame.")
            else:
                _api_value(xml, "append_comment", "appendComment")("I frame.")
        comment = hdlc_sequence_comment(frame_)
        if comment:
            _api_value(xml, "append_comment", "appendComment")(comment)

    checkFrame = _deprecated_method(check_frame, "checkFrame", "check_frame")

    #
    # Get logical and physical address from the server address.
    #
    @classmethod
    def __getLogicalAndPhysicalAddress(cls, value):
        """Split the encoded server address into logical and physical components."""
        if value > 0x3FFF:
            logical = int(value >> 14)
            physical = int(value & 0x3FFF)
        else:
            logical = int(value >> 7)
            physical = int(value & 0x7F)
        return (logical, physical)

    @classmethod
    def __updateAddress(cls, settings, msg):
        """Apply the frame addressing information to the connection settings."""
        reply = True
        if msg.command in (
            Command.READ_REQUEST,
            Command.WRITE_REQUEST,
            Command.GET_REQUEST,
            Command.SET_REQUEST,
            Command.METHOD_REQUEST,
            Command.SNRM,
            Command.AARQ,
            Command.DISCONNECT_REQUEST,
            Command.RELEASE_REQUEST,
            Command.ACCESS_REQUEST,
            Command.GLO_GET_REQUEST,
            Command.GLO_SET_REQUEST,
            Command.GLO_METHOD_REQUEST,
            Command.GLO_INITIATE_REQUEST,
            Command.GLO_READ_REQUEST,
            Command.GLO_WRITE_REQUEST,
            Command.DED_INITIATE_REQUEST,
            Command.DED_READ_REQUEST,
            Command.DED_WRITE_REQUEST,
            Command.DED_GET_REQUEST,
            Command.DED_SET_REQUEST,
            Command.DED_METHOD_REQUEST,
            Command.GATEWAY_REQUEST,
            Command.DISCOVER_REQUEST,
            Command.REGISTER_REQUEST,
            Command.PING_REQUEST,
        ):
            reply = False
        if reply:
            _api_slot(msg, "target_address", "targetAddress").value = _api_value(
                settings, "client_address", "clientAddress"
            )
            _api_slot(msg, "source_address", "sourceAddress").value = _api_value(
                settings, "server_address", "serverAddress"
            )
        else:
            _api_slot(msg, "source_address", "sourceAddress").value = _api_value(
                settings, "client_address", "clientAddress"
            )
            _api_slot(msg, "target_address", "targetAddress").value = _api_value(
                settings, "server_address", "serverAddress"
            )

    #
    #
    #
    # pylint:disable=broad-except
    @_canonical_api("messageToXml", "message_to_xml", "instance", {}, "method")
    def message_to_xml(self, msg):
        """Convert message to XML.
        msg : Translator message data.
        Returns Converted xml."""
        # pylint: disable=too-many-nested-blocks
        if not isinstance(msg, (GXDLMSTranslatorMessage)):
            if not isinstance(msg, GXByteBuffer):
                data = GXByteBuffer(msg)
            else:
                data = msg
            msg = GXDLMSTranslatorMessage()
            msg.message = data
            if not msg:
                raise ValueError("msg")
        msg.exception = None
        translated = translate_transport(self, msg)
        if translated is not None:
            return translated
        xml = GXDLMSTranslatorStructure(
            self.output_type,
            self.omit_xml_name_space,
            self.hex,
            self.show_string_as_hex,
            self.comments,
            self.tags,
        )
        data = GXReplyData()
        settings = GXDLMSSettings(True, self)
        self.get_ciphering(settings, True)
        data.xml = xml
        try:
            offset = msg.message.position
            #  If HDLC framing.
            if (
                _api_value(msg, "interface_type", "interfaceType")
                in (None, InterfaceType.HDLC, InterfaceType.HDLC_WITH_MODE_E)
                and _api_value(msg.message, "get_uint8", "getUInt8")(
                    msg.message.position
                )
                == 0x7E
            ):
                _api_slot(msg, "interface_type", "interfaceType").value = _api_slot(
                    settings, "interface_type", "interfaceType"
                ).value = InterfaceType.HDLC
                if GXDLMS.get_data(settings, msg.message, data, None):
                    _api_slot(msg, "more_data", "moreData").value = _api_value(
                        data, "more_data", "moreData"
                    )
                    _api_slot(msg, "source_address", "sourceAddress").value = (
                        _api_value(data, "source_address", "sourceAddress")
                    )
                    _api_slot(msg, "target_address", "targetAddress").value = (
                        _api_value(data, "target_address", "targetAddress")
                    )
                    if not self.pdu_only:
                        _api_value(xml, "append_line", "appendLine")(
                            '<HDLC len="'
                            + _api_value(xml, "integer_to_hex", "integerToHex")(
                                _api_value(data, "packet_length", "packetLength")
                                - offset,
                                0,
                            )
                            + '" >'
                        )
                        (
                            logical,
                            physical,
                        ) = GXDLMSTranslator.__getLogicalAndPhysicalAddress(
                            _api_value(settings, "server_address", "serverAddress")
                        )
                        if logical != 0:
                            _api_value(xml, "append_comment", "appendComment")(
                                "Logical address:"
                                + str(logical)
                                + ", Physical address:"
                                + str(physical)
                            )
                        _api_value(xml, "append_line", "appendLine")(
                            '<TargetAddress Value="'
                            + _api_value(xml, "integer_to_hex", "integerToHex")(
                                _api_value(settings, "server_address", "serverAddress"),
                                0,
                            )
                            + '" />'
                        )
                        _api_value(xml, "append_line", "appendLine")(
                            '<SourceAddress Value="'
                            + _api_value(xml, "integer_to_hex", "integerToHex")(
                                _api_value(settings, "client_address", "clientAddress"),
                                0,
                            )
                            + '" />'
                        )
                        #  Check frame.
                        if self.comments:
                            self.check_frame(
                                _api_value(data, "frame_id", "frameId"), xml
                            )
                        _api_value(xml, "append_line", "appendLine")(
                            '<FrameType Value="'
                            + _api_value(xml, "integer_to_hex", "integerToHex")(
                                _api_value(data, "frame_id", "frameId"), 2, True
                            )
                            + '" />'
                        )
                    if not data.data:
                        if (
                            _api_value(data, "frame_id", "frameId") & 1
                        ) != 0 and data.command == Command.NONE:
                            if not self.complete_pdu:
                                _api_value(xml, "append_line", "appendLine")(
                                    '<Command Value="NextFrame" />'
                                )
                            self.multiple_frames = True
                        else:
                            _api_value(xml, "append_start_tag", "appendStartTag")(
                                data.command
                            )
                            _api_value(xml, "append_end_tag", "appendEndTag")(
                                data.command
                            )
                    else:
                        if (
                            self.multiple_frames
                            or _api_value(data, "is_more_data", "isMoreData")()
                        ):
                            if self.complete_pdu:
                                self.pdu_frames.set(data.data)
                                if (
                                    _api_value(data, "more_data", "moreData")
                                    == RequestTypes.NONE
                                ):
                                    _api_value(xml, "append_line", "appendLine")(
                                        self.__pduToXml(self.pdu_frames, True, True)
                                    )
                                    self.pdu_frames.clear()
                            else:
                                _api_value(xml, "append_line", "appendLine")(
                                    '<NextFrame Value="'
                                    + _api_value(data.data, "to_hex", "toHex")(
                                        False,
                                        data.data.position,
                                        data.data.size - data.data.position,
                                    )
                                    + '" />'
                                )
                            if (
                                _api_value(data, "more_data", "moreData")
                                != RequestTypes.DATABLOCK
                            ):
                                self.multiple_frames = False
                        else:
                            if not self.pdu_only:
                                _api_value(xml, "append_line", "appendLine")("<PDU>")
                            if self.pdu_frames:
                                self.pdu_frames.set(data.data.data)
                                _api_value(xml, "append_line", "appendLine")(
                                    self.__pduToXml(self.pdu_frames, True, True)
                                )
                                self.pdu_frames.clear()
                            else:
                                if data.command in (Command.SNRM, Command.UA):
                                    _api_value(
                                        xml, "append_start_tag", "appendStartTag"
                                    )(data.command)
                                    self._pduToXml2(xml, data.data, True, True, True)
                                    _api_value(xml, "append_end_tag", "appendEndTag")(
                                        data.command
                                    )
                                    _api_value(xml, "set_xml_length", "setXmlLength")(
                                        _api_value(
                                            xml, "get_xml_length", "getXmlLength"
                                        )()
                                        + 2
                                    )
                                else:
                                    _api_value(xml, "append_line", "appendLine")(
                                        self.__pduToXml(data.data, True, True)
                                    )
                            #  Remove \r\n.
                            xml.trim()
                            if not self.pdu_only:
                                _api_value(xml, "append_line", "appendLine")("</PDU>")
                    if not self.pdu_only:
                        _api_value(xml, "append_line", "appendLine")("</HDLC>")
                self.__updateAddress(settings, msg)
                msg.xml = str(xml)
                return msg.xml
            #  If wrapper.
            if (
                _api_value(msg, "interface_type", "interfaceType")
                in (None, InterfaceType.WRAPPER)
                and (msg.message.available() > 1)
                and _api_value(msg.message, "get_uint16", "getUInt16")(
                    msg.message.position
                )
                == 1
            ):
                _api_slot(msg, "interface_type", "interfaceType").value = _api_slot(
                    settings, "interface_type", "interfaceType"
                ).value = InterfaceType.WRAPPER
                GXDLMS.get_data(settings, msg.message, data, None)
                _api_slot(msg, "more_data", "moreData").value = _api_value(
                    data, "more_data", "moreData"
                )
                _api_slot(msg, "source_address", "sourceAddress").value = _api_value(
                    data, "source_address", "sourceAddress"
                )
                _api_slot(msg, "target_address", "targetAddress").value = _api_value(
                    data, "target_address", "targetAddress"
                )
                pdu = self.__pduToXml(data.data, True, self.omit_xml_name_space)
                if not self.pdu_only:
                    _api_value(xml, "append_line", "appendLine")(
                        '<WRAPPER len="'
                        + _api_value(xml, "integer_to_hex", "integerToHex")(
                            _api_value(data, "packet_length", "packetLength")
                            - offset
                            - 8,
                            0,
                        )
                        + '" >'
                    )
                    _api_value(xml, "append_line", "appendLine")(
                        '<SourceAddress Value="'
                        + _api_value(xml, "integer_to_hex", "integerToHex")(
                            _api_value(settings, "client_address", "clientAddress"), 0
                        )
                        + '" />'
                    )
                    _api_value(xml, "append_line", "appendLine")(
                        '<TargetAddress Value="'
                        + _api_value(xml, "integer_to_hex", "integerToHex")(
                            _api_value(settings, "server_address", "serverAddress"), 0
                        )
                        + '" />'
                    )
                if not self.pdu_only:
                    _api_value(xml, "append_line", "appendLine")("<PDU>")
                _api_value(xml, "append_line", "appendLine")(pdu)
                #  Remove \r\n.
                xml.trim()
                if not self.pdu_only:
                    _api_value(xml, "append_line", "appendLine")("</PDU>")
                if not self.pdu_only:
                    _api_value(xml, "append_line", "appendLine")("</WRAPPER>")
                self.__updateAddress(settings, msg)
                msg.xml = str(xml)
                return msg.xml
            # If PLC.
            if (
                _api_value(msg, "interface_type", "interfaceType")
                in (None, InterfaceType.PLC)
                and _api_value(msg.message, "get_uint8", "getUInt8")(
                    msg.message.position
                )
                == 2
            ):
                _api_slot(msg, "interface_type", "interfaceType").value = _api_slot(
                    settings, "interface_type", "interfaceType"
                ).value = InterfaceType.PLC
                GXDLMS.get_data(settings, msg.message, data, None)
                _api_slot(msg, "more_data", "moreData").value = _api_value(
                    data, "more_data", "moreData"
                )
                _api_slot(msg, "source_address", "sourceAddress").value = _api_value(
                    data, "source_address", "sourceAddress"
                )
                _api_slot(msg, "target_address", "targetAddress").value = _api_value(
                    data, "target_address", "targetAddress"
                )
                if not self.pdu_only:
                    _api_value(xml, "append_line", "appendLine")(
                        '<Plc len="'
                        + _api_value(xml, "integer_to_hex", "integerToHex")(
                            _api_value(data, "packet_length", "packetLength") - offset,
                            0,
                        )
                        + '" >'
                    )
                    if self.comments:
                        if (
                            _api_value(data, "target_address", "targetAddress")
                            == PlcSourceAddress.INITIATOR
                        ):
                            _api_value(xml, "append_comment", "appendComment")(
                                "Initiator"
                            )
                        elif (
                            _api_value(data, "target_address", "targetAddress")
                            == PlcSourceAddress.NEW
                        ):
                            _api_value(xml, "append_comment", "appendComment")("New")
                    _api_value(xml, "append_line", "appendLine")(
                        '<SourceAddress Value="'
                        + _api_value(xml, "integer_to_hex", "integerToHex")(
                            _api_value(data, "target_address", "targetAddress"), 0
                        )
                        + '" />'
                    )
                    if (
                        self.comments
                        and _api_value(data, "source_address", "sourceAddress")
                        == PlcDestinationAddress.ALL_PHYSICAL
                    ):
                        _api_value(xml, "append_comment", "appendComment")(
                            "AllPhysical"
                        )
                    _api_value(xml, "append_line", "appendLine")(
                        '<DestinationAddress Value="'
                        + _api_value(xml, "integer_to_hex", "integerToHex")(
                            _api_value(data, "source_address", "sourceAddress"), 0
                        )
                        + '" />'
                    )
                if data.data.size == 0:
                    _api_value(xml, "append_line", "appendLine")(
                        '<Command Value="' + Command.to_string(data.command) + '" />'
                    )
                else:
                    if not self.pdu_only:
                        _api_value(xml, "append_line", "appendLine")("<PDU>")
                    _api_value(xml, "append_line", "appendLine")(
                        self.__pduToXml(
                            data.data,
                            self.omit_xml_declaration,
                            self.omit_xml_name_space,
                            msg,
                        )
                    )
                    # Remove \r\n.
                    xml.trim()
                    if not self.pdu_only:
                        _api_value(xml, "append_line", "appendLine")("</PDU>")
                if not self.pdu_only:
                    _api_value(xml, "append_line", "appendLine")("</Plc>")
                self.__updateAddress(settings, msg)
                msg.xml = str(xml)
                return msg.xml
            # If Wired M-Bus.
            if _api_value(msg, "interface_type", "interfaceType") in (
                None,
                InterfaceType.WIRED_MBUS,
            ) and GXDLMS.is_wired_m_bus_data(msg.message):
                _api_slot(msg, "interface_type", "interfaceType").value = _api_slot(
                    settings, "interface_type", "interfaceType"
                ).value = InterfaceType.WIRED_MBUS
                len_ = _api_value(xml, "get_xml_length", "getXmlLength")()
                GXDLMS.get_data(settings, msg.message, data, None)
                _api_slot(msg, "more_data", "moreData").value = _api_value(
                    data, "more_data", "moreData"
                )
                _api_slot(msg, "source_address", "sourceAddress").value = _api_value(
                    data, "source_address", "sourceAddress"
                )
                _api_slot(msg, "target_address", "targetAddress").value = _api_value(
                    data, "target_address", "targetAddress"
                )
                tmp = str(xml)[0:len_]
                _api_value(xml, "set_xml_length", "setXmlLength")(len_)
                if not self.pdu_only:
                    _api_value(xml, "append_line", "appendLine")(
                        '<WiredMBus len="'
                        + _api_value(xml, "integer_to_hex", "integerToHex")(
                            _api_value(data, "packet_length", "packetLength") - offset,
                            0,
                        )
                        + '" >'
                    )
                    _api_value(xml, "append_line", "appendLine")(
                        '<TargetAddress Value="'
                        + _api_value(xml, "integer_to_hex", "integerToHex")(
                            _api_value(settings, "server_address", "serverAddress"), 0
                        )
                        + '" />'
                    )
                    _api_value(xml, "append_line", "appendLine")(
                        '<SourceAddress Value="'
                        + _api_value(xml, "integer_to_hex", "integerToHex")(
                            _api_value(settings, "client_address", "clientAddress"), 0
                        )
                        + '" />'
                    )
                    xml.append(tmp)
                if data.data.size == 0:
                    _api_value(xml, "append_line", "appendLine")(
                        '<Command Value="' + Command.to_string(data.command) + '" />'
                    )
                else:
                    if (
                        self.multiple_frames
                        or (
                            _api_value(data, "more_data", "moreData")
                            & RequestTypes.FRAME
                        )
                        != 0
                    ):
                        if self.complete_pdu:
                            self.pdu_frames.set(data.data)
                            if (
                                _api_value(data, "more_data", "moreData")
                                == RequestTypes.NONE
                            ):
                                _api_value(xml, "append_line", "appendLine")(
                                    self.__pduToXml(self.pdu_frames, True, True)
                                )
                                self.pdu_frames.clear()
                        else:
                            _api_value(xml, "append_line", "appendLine")(
                                '<NextFrame Value="'
                                + _api_value(data.data, "to_hex", "toHex")(
                                    False, data.data.position, data.data.available()
                                )
                                + '" />'
                            )
                        if (
                            _api_value(data, "more_data", "moreData")
                            & RequestTypes.FRAME
                            != 0
                        ):
                            self.multiple_frames = True
                        if (
                            _api_value(data, "more_data", "moreData")
                            == RequestTypes.DATABLOCK
                        ):
                            self.multiple_frames = False
                    else:
                        if not self.pdu_only:
                            _api_value(xml, "append_line", "appendLine")("<PDU>")
                        if self.pdu_frames.size != 0:
                            self.pdu_frames.set(data.data)
                            data.data.clear()
                            data.data.set(self.pdu_frames)
                        _api_value(xml, "append_line", "appendLine")(
                            self.__pduToXml(
                                data.data,
                                self.omit_xml_declaration,
                                self.omit_xml_name_space,
                            )
                        )
                        # Remove \r\n.
                        xml.trim()
                        if not self.pdu_only:
                            _api_value(xml, "append_line", "appendLine")("</PDU>")
                if not self.pdu_only:
                    _api_value(xml, "append_line", "appendLine")("</WiredMBus>")
                self.__updateAddress(settings, msg)
                msg.xml = str(xml)
                return msg.xml
            # If Wireless M-Bus.
            if _api_value(msg, "interface_type", "interfaceType") in (
                None,
                InterfaceType.WIRELESS_MBUS,
            ) and GXDLMS.is_wireless_m_bus_data(msg.message):
                _api_slot(msg, "interface_type", "interfaceType").value = _api_slot(
                    settings, "interface_type", "interfaceType"
                ).value = InterfaceType.WIRELESS_MBUS
                len_ = _api_value(xml, "get_xml_length", "getXmlLength")()
                GXDLMS.get_data(settings, msg.message, data, None)
                _api_slot(msg, "more_data", "moreData").value = _api_value(
                    data, "more_data", "moreData"
                )
                _api_slot(msg, "source_address", "sourceAddress").value = _api_value(
                    data, "source_address", "sourceAddress"
                )
                _api_slot(msg, "target_address", "targetAddress").value = _api_value(
                    data, "target_address", "targetAddress"
                )
                tmp = str(xml)[0:len_]
                _api_value(xml, "set_xml_length", "setXmlLength")(len_)
                if not self.pdu_only:
                    _api_value(xml, "append_line", "appendLine")(
                        '<WirelessMBus len="'
                        + _api_value(xml, "integer_to_hex", "integerToHex")(
                            _api_value(data, "packet_length", "packetLength") - offset,
                            0,
                        )
                        + '" >'
                    )
                    _api_value(xml, "append_line", "appendLine")(
                        '<TargetAddress Value="'
                        + _api_value(xml, "integer_to_hex", "integerToHex")(
                            _api_value(settings, "server_address", "serverAddress"), 0
                        )
                        + '" />'
                    )
                    _api_value(xml, "append_line", "appendLine")(
                        '<SourceAddress Value="'
                        + _api_value(xml, "integer_to_hex", "integerToHex")(
                            _api_value(settings, "client_address", "clientAddress"), 0
                        )
                        + '" />'
                    )
                    xml.append(tmp)
                if data.data.size == 0:
                    _api_value(xml, "append_line", "appendLine")(
                        '<Command Value="' + Command.to_string(data.command) + '" />'
                    )
                else:
                    if not self.pdu_only:
                        _api_value(xml, "append_line", "appendLine")("<PDU>")
                    _api_value(xml, "append_line", "appendLine")(
                        self.__pduToXml(
                            data.data,
                            self.omit_xml_declaration,
                            self.omit_xml_name_space,
                            msg,
                        )
                    )
                    # Remove \r\n.
                    xml.trim()
                    if not self.pdu_only:
                        _api_value(xml, "append_line", "appendLine")("</PDU>")
                if not self.pdu_only:
                    _api_value(xml, "append_line", "appendLine")("</WirelessMBus>")
                self.__updateAddress(settings, msg)
                msg.xml = str(xml)
                return msg.xml
        except Exception as ex:
            print(ex)
        raise ValueError("Invalid DLMS framing.")

    messageToXml = _deprecated_method(message_to_xml, "messageToXml", "message_to_xml")

    #
    # Convert PDU in hex string to XML.
    #
    # @param pdu
    #            Converted hex string or GXByteBuffer.
    # Converted XML.
    #
    @_canonical_api("pduToXml", "pdu_to_xml", "instance", {}, "method")
    def pdu_to_xml(self, pdu):
        """Convert PDU in hex string to XML. Converted hex string or GXByteBuffer. Converted XML."""
        if not isinstance(pdu, GXByteBuffer):
            pdu = GXByteBuffer(pdu)
        translated = pdu_to_xml(self, pdu)
        if translated is not None:
            return translated
        return self.__pduToXml(pdu, self.omit_xml_declaration, self.omit_xml_name_space)

    pduToXml = _deprecated_method(pdu_to_xml, "pduToXml", "pdu_to_xml")

    @classmethod
    @_canonical_api("getUa", "get_ua", "class", {}, "method")
    def get_ua(cls, data, xml):
        """Return the current ua value."""
        _api_value(data, "get_uint8", "getUInt8")()
        #  Skip FromatID
        _api_value(data, "get_uint8", "getUInt8")()
        #  Skip Group ID.
        _api_value(data, "get_uint8", "getUInt8")()
        #  Skip Group length.
        val = None
        while data.position < len(data):
            id_ = _api_value(data, "get_uint8", "getUInt8")()
            len_ = _api_value(data, "get_uint8", "getUInt8")()
            if len_ == 1:
                val = _api_value(data, "get_uint8", "getUInt8")()
            elif len_ == 2:
                val = _api_value(data, "get_uint16", "getUInt16")()
            elif len_ == 4:
                val = _api_value(data, "get_uint32", "getUInt32")()
            else:
                raise GXDLMSException("Invalid Exception.")
            if id_ == _HDLCInfo.MAX_INFO_TX:
                _api_value(xml, "append_line", "appendLine")(
                    '<MaxInfoTX Value="' + str(val) + '" />'
                )
            elif id_ == _HDLCInfo.MAX_INFO_RX:
                _api_value(xml, "append_line", "appendLine")(
                    '<MaxInfoRX Value="' + str(val) + '" />'
                )
            elif id_ == _HDLCInfo.WINDOW_SIZE_TX:
                _api_value(xml, "append_line", "appendLine")(
                    '<WindowSizeTX Value="' + str(val) + '" />'
                )
            elif id_ == _HDLCInfo.WINDOW_SIZE_RX:
                _api_value(xml, "append_line", "appendLine")(
                    '<WindowSizeRX Value="' + str(val) + '" />'
                )
            else:
                raise GXDLMSException("Invalid UA response.")

    getUa = _deprecated_method(get_ua, "getUa", "get_ua")

    def _hdlc_write_request_xml(self, payload):
        """Render a partial short-name write using the native command handler."""
        data = GXByteBuffer(payload)
        data.get_uint8()  # Command.
        xml = GXDLMSTranslatorStructure(
            self.output_type, self.omit_xml_name_space, self.hex,
            self.show_string_as_hex, self.comments, self.tags,
        )
        settings = GXDLMSSettings(True, self)
        settings.standard = self.standard
        GXDLMSSNCommandHandler.handle_write_request(settings, None, data, None, xml)
        return str(xml)

    #
    # Convert bytes to XML.
    #
    # @param value
    #            Bytes to convert.
    # Converted XML.
    #
    def __pduToXml(self, value, omitDeclaration, omitNameSpace):
        """Convert bytes to XML. Bytes to convert. Converted XML."""
        xml = GXDLMSTranslatorStructure(
            self.output_type,
            self.omit_xml_name_space,
            self.hex,
            self.show_string_as_hex,
            self.comments,
            self.tags,
        )
        return self._pduToXml2(xml, value, omitDeclaration, omitNameSpace, True)

    @classmethod
    @_canonical_api("isCiphered", "is_ciphered", "class", {}, "method")
    def is_ciphered(cls, cmd):
        """Report whether ciphered."""
        return cmd in (
            Command.GLO_READ_REQUEST,
            Command.GLO_WRITE_REQUEST,
            Command.GLO_GET_REQUEST,
            Command.GLO_SET_REQUEST,
            Command.GLO_READ_RESPONSE,
            Command.GLO_WRITE_RESPONSE,
            Command.GLO_GET_RESPONSE,
            Command.GLO_SET_RESPONSE,
            Command.GLO_METHOD_REQUEST,
            Command.GLO_METHOD_RESPONSE,
            Command.DED_GET_REQUEST,
            Command.DED_SET_REQUEST,
            Command.DED_READ_RESPONSE,
            Command.DED_GET_RESPONSE,
            Command.DED_SET_RESPONSE,
            Command.DED_METHOD_REQUEST,
            Command.DED_METHOD_RESPONSE,
            Command.GENERAL_GLO_CIPHERING,
            Command.GENERAL_DED_CIPHERING,
            Command.AARQ,
            Command.AARE,
            Command.GLO_CONFIRMED_SERVICE_ERROR,
            Command.DED_CONFIRMED_SERVICE_ERROR,
            Command.GENERAL_CIPHERING,
            Command.GENERAL_SIGNING,
            Command.RELEASE_REQUEST,
        )

    isCiphered = _deprecated_method(is_ciphered, "isCiphered", "is_ciphered")

    #
    # Convert bytes to XML.
    #
    # @param value
    #            Bytes to convert.
    # Converted XML.
    #
    def _pduToXml2(
        self, xml, value, omitDeclaration, omitNameSpace, allowUnknownCommand=True
    ):
        # pylint: disable=bad-option-value,too-many-arguments,too-many-locals,
        # too-many-nested-blocks,redefined-variable-type
        """Convert bytes to XML. Bytes to convert. Converted XML."""
        if not value:
            raise ValueError("value")
        command = value.get_uint8(value.position)
        translated = pdu_to_xml(self, value, fragment=True)
        if translated is not None:
            xml.append(translated)
            return self._format_pdu_document(
                xml, command, omitDeclaration, omitNameSpace
            )
        settings = GXDLMSSettings(True, self)
        settings.standard = self.standard
        cmd = _api_value(value, "get_uint8", "getUInt8")()
        self.get_ciphering(settings, self.is_ciphered(cmd))
        data = GXReplyData()
        str_ = None
        if cmd == Command.DATA_NOTIFICATION_CONFIRM:
            invoke = value.get_uint32()
            count = _GXCommon.get_object_count(value)
            if count not in (0, 12) or count > value.available():
                raise ValueError("Invalid notification-confirm timestamp")
            timestamp = value.sub_array(value.position, count)
            value.position += count
            if value.available() != 0:
                raise ValueError("Trailing notification-confirm data")
            xml.append_start_tag(cmd)
            xml.append_line(
                TranslatorTags.LONG_INVOKE_ID, None, xml.integer_to_hex(invoke, 8)
            )
            xml.append_line(
                TranslatorTags.DATE_TIME, None, GXByteBuffer.hex(timestamp, False)
            )
            xml.append_end_tag(cmd)
        elif cmd == Command.AARQ:
            value.position = 0
            _GXAPDU.parse_pdu(settings, settings.cipher, value, xml)
        elif cmd == Command.INITIATE_REQUEST:
            value.position = 0
            settings = GXDLMSSettings(True, self)
            _GXAPDU.parse_initiate(True, settings, settings.cipher, value, xml)
        elif cmd == Command.INITIATE_RESPONSE:
            value.position = 0
            settings = GXDLMSSettings(False, self)
            self.get_ciphering(settings, True)
            _GXAPDU.parse_initiate(True, settings, settings.cipher, value, xml)
        elif cmd == 0x81:
            #  Ua
            value.position = 0
            self.get_ua(value, xml)
        elif cmd == Command.AARE:
            value.position = 0
            settings = GXDLMSSettings(False, self)
            self.get_ciphering(settings, True)
            _GXAPDU.parse_pdu(settings, settings.cipher, value, xml)
        elif cmd == Command.GET_REQUEST:
            GXDLMSLNCommandHandler.handle_get_request(settings, None, value, None, xml)
        elif cmd == Command.SET_REQUEST:
            GXDLMSLNCommandHandler.handle_set_request(settings, None, value, None, xml)
        elif cmd == Command.READ_REQUEST:
            GXDLMSSNCommandHandler.handle_read_request(settings, None, value, None, xml)
        elif cmd == Command.METHOD_REQUEST:
            GXDLMSLNCommandHandler.handle_method_request(
                settings, None, value, None, None, xml
            )
        elif cmd == Command.WRITE_REQUEST:
            GXDLMSSNCommandHandler.handle_write_request(
                settings, None, value, None, xml
            )
        elif cmd == Command.ACCESS_REQUEST:
            GXDLMSLNCommandHandler.handle_access_request(
                settings, None, value, None, xml
            )
        elif cmd == Command.DATA_NOTIFICATION:
            data.xml = xml
            data.data = value
            value.position = 0
            GXDLMS.get_pdu(settings, data)
        elif cmd == Command.INFORMATION_REPORT:
            data.xml = xml
            data.data = value
            GXDLMSSNCommandHandler.handle_information_report(settings, data, None)
        elif cmd == Command.EVENT_NOTIFICATION:
            data.xml = xml
            data.data = value
            GXDLMSLNCommandHandler.handle_event_notification(settings, data, None)
        elif cmd in (
            Command.READ_RESPONSE,
            Command.WRITE_RESPONSE,
            Command.GET_RESPONSE,
            Command.SET_RESPONSE,
            Command.METHOD_RESPONSE,
            Command.ACCESS_RESPONSE,
            Command.GENERAL_BLOCK_TRANSFER,
        ):
            data.xml = xml
            data.data = value
            value.position = 0
            GXDLMS.get_pdu(settings, data)
        elif cmd == Command.GENERAL_SIGNING:
            self._translate_general_signing(
                value, xml, settings, omitDeclaration, omitNameSpace
            )
        elif cmd == Command.GENERAL_CIPHERING:
            self._translate_general_ciphering(
                value, xml, settings, omitDeclaration, omitNameSpace
            )
        elif cmd == Command.RELEASE_REQUEST:
            _api_value(xml, "append_start_tag", "appendStartTag")(cmd)
            _api_value(value, "get_uint8", "getUInt8")()
            #  Len.
            if value.available() != 0:
                #  BerType
                _api_value(value, "get_uint8", "getUInt8")()
                #  Len.
                _api_value(value, "get_uint8", "getUInt8")()
                if (
                    _api_value(xml, "output_type", "outputType")
                    == TranslatorOutputType.SIMPLE_XML
                ):
                    str_ = TranslatorSimpleTags.release_request_reason_to_string(
                        _api_value(value, "get_uint8", "getUInt8")()
                    )
                else:
                    str_ = TranslatorStandardTags.release_request_reason_to_string(
                        _api_value(value, "get_uint8", "getUInt8")()
                    )
                _api_value(xml, "append_line", "appendLine")(
                    TranslatorTags.REASON, "Value", str_
                )
                if value.available() != 0:
                    _GXAPDU.parse_pdu2(settings, settings.cipher, value, xml)
            _api_value(xml, "append_end_tag", "appendEndTag")(cmd)
        elif cmd == Command.RELEASE_RESPONSE:
            _api_value(xml, "append_start_tag", "appendStartTag")(cmd)
            _api_value(value, "get_uint8", "getUInt8")()
            #  Len.
            if value.available() != 0:
                #  BerType
                _api_value(value, "get_uint8", "getUInt8")()
                #  Len.
                _api_value(value, "get_uint8", "getUInt8")()
                if (
                    _api_value(xml, "output_type", "outputType")
                    == TranslatorOutputType.SIMPLE_XML
                ):
                    str_ = TranslatorSimpleTags.release_response_reason_to_string(
                        _api_value(value, "get_uint8", "getUInt8")()
                    )
                else:
                    str_ = TranslatorStandardTags.release_response_reason_to_string(
                        _api_value(value, "get_uint8", "getUInt8")()
                    )
                _api_value(xml, "append_line", "appendLine")(
                    TranslatorTags.REASON, "Value", str_
                )
                if value.available() != 0:
                    _GXAPDU.parse_pdu2(settings, settings.cipher, value, xml)
            _api_value(xml, "append_end_tag", "appendEndTag")(cmd)
        elif cmd in (
            Command.GLO_READ_REQUEST,
            Command.GLO_WRITE_REQUEST,
            Command.GLO_GET_REQUEST,
            Command.GLO_SET_REQUEST,
            Command.GLO_READ_RESPONSE,
            Command.GLO_WRITE_RESPONSE,
            Command.GLO_GET_RESPONSE,
            Command.GLO_SET_RESPONSE,
            Command.GLO_METHOD_REQUEST,
            Command.GLO_METHOD_RESPONSE,
            Command.DED_GET_REQUEST,
            Command.DED_SET_REQUEST,
            Command.DED_READ_RESPONSE,
            Command.DED_GET_RESPONSE,
            Command.DED_SET_RESPONSE,
            Command.DED_METHOD_REQUEST,
            Command.DED_METHOD_RESPONSE,
            Command.GLO_CONFIRMED_SERVICE_ERROR,
            Command.DED_CONFIRMED_SERVICE_ERROR,
        ):
            if settings.cipher and self.comments:
                originalPosition = value.position
                len_ = _api_value(xml, "get_xml_length", "getXmlLength")()
                try:
                    value.position = value.position - 1
                    if cmd in (
                        Command.GLO_READ_REQUEST,
                        Command.GLO_WRITE_REQUEST,
                        Command.GLO_GET_REQUEST,
                        Command.GLO_SET_REQUEST,
                        Command.GLO_METHOD_REQUEST,
                        Command.DED_GET_REQUEST,
                        Command.DED_SET_REQUEST,
                        Command.DED_METHOD_REQUEST,
                    ):
                        st = _api_value(
                            settings.cipher, "get_system_title", "getSystemTitle"
                        )()
                    else:
                        st = _api_value(
                            settings, "source_system_title", "sourceSystemTitle"
                        )
                    if st or cmd in (
                        Command.GENERAL_GLO_CIPHERING,
                        Command.GENERAL_DED_CIPHERING,
                    ):
                        p = None
                        if cmd in (
                            Command.DED_GET_REQUEST,
                            Command.DED_SET_REQUEST,
                            Command.DED_METHOD_REQUEST,
                        ):
                            p = AesGcmParameter(
                                0,
                                st,
                                _api_value(
                                    settings.cipher, "dedicated_key", "dedicatedKey"
                                ),
                                _api_value(
                                    settings.cipher,
                                    "authentication_key",
                                    "authenticationKey",
                                ),
                            )
                        else:
                            p = AesGcmParameter(
                                0,
                                st,
                                _api_value(
                                    settings.cipher,
                                    "block_cipher_key",
                                    "blockCipherKey",
                                ),
                                _api_value(
                                    settings.cipher,
                                    "authentication_key",
                                    "authenticationKey",
                                ),
                            )
                        if (
                            _api_value(p, "block_cipher_key", "blockCipherKey")
                            or self.crypto_handler is not None
                        ):
                            data2 = GXByteBuffer(self.decrypt_pdu(value.remaining()))
                            _api_value(xml, "start_comment", "startComment")(
                                "Decrypt data: " + str(data2)
                            )
                            self._pduToXml2(
                                xml, data2, omitDeclaration, omitNameSpace, False
                            )
                            _api_value(xml, "end_comment", "endComment")()
                except Exception:
                    #  It's OK if this fails. Ciphering settings are not correct.
                    _api_value(xml, "set_xml_length", "setXmlLength")(len_)
                value.position = originalPosition
            cnt = _GXCommon.get_object_count(value)
            if cnt != len(value) - value.position:
                _api_value(xml, "append_comment", "appendComment")(
                    "Invalid length: "
                    + str(cnt)
                    + ". It should be: "
                    + str(len(value) - value.position)
                )
            _api_value(xml, "append_line", "appendLine")(
                cmd,
                "Value",
                _api_value(value, "to_hex", "toHex")(
                    False, value.position, len(value) - value.position
                ),
            )
        elif cmd in (Command.GENERAL_GLO_CIPHERING, Command.GENERAL_DED_CIPHERING):
            if settings.cipher and self.comments:
                len_ = _api_value(xml, "get_xml_length", "getXmlLength")()
                originalPosition = value.position
                try:
                    tmp = GXByteBuffer()
                    tmp.set(value, value.position - 1, len(value) - value.position + 1)
                    p = AesGcmParameter(
                        0,
                        _api_value(settings.cipher, "system_title", "systemTitle"),
                        _api_value(
                            settings.cipher, "block_cipher_key", "blockCipherKey"
                        ),
                        _api_value(
                            settings.cipher, "authentication_key", "authenticationKey"
                        ),
                    )
                    p.xml = xml
                    tmp = GXByteBuffer(self.decrypt_pdu(tmp))
                    len_ = _api_value(xml, "get_xml_length", "getXmlLength")()
                    _api_value(xml, "start_comment", "startComment")(
                        "Decrypt data: " + str(tmp)
                    )
                    self._pduToXml2(xml, tmp, omitDeclaration, omitNameSpace, False)
                    _api_value(xml, "end_comment", "endComment")()
                except Exception:
                    #  It's OK if this fails.  Ciphering settings are not
                    #  correct.
                    _api_value(xml, "set_xml_length", "setXmlLength")(len_)
                value.position = originalPosition
            len_ = _GXCommon.get_object_count(value)
            tmp = bytearray(len_)
            value.get(tmp)
            _api_value(xml, "append_start_tag", "appendStartTag")(cmd)
            _api_value(xml, "append_line", "appendLine")(
                TranslatorTags.SYSTEM_TITLE, None, GXByteBuffer.hex(tmp, False, 0, len_)
            )
            len_ = _GXCommon.get_object_count(value)
            tmp = bytearray(len_)
            value.get(tmp)
            _api_value(xml, "append_line", "appendLine")(
                TranslatorTags.CIPHERED_SERVICE,
                None,
                GXByteBuffer.hex(tmp, False, 0, len_),
            )
            _api_value(xml, "append_end_tag", "appendEndTag")(cmd)
        elif cmd == Command.CONFIRMED_SERVICE_ERROR:
            data.xml = xml
            data.data = value
            GXDLMS.handle_confirmed_service_error(data)
        elif cmd in (Command.GATEWAY_REQUEST, Command.GATEWAY_RESPONSE):
            data.xml = xml
            data.data = value
            #  Get Network ID.
            id_ = _api_value(value, "get_uint8", "getUInt8")()
            #  Get Physical device address.
            len_ = _GXCommon.get_object_count(value)
            if len_ > value.available():
                raise ValueError("Invalid gateway address length")
            tmp = bytearray(len_)
            value.get(tmp)
            _api_value(xml, "append_start_tag", "appendStartTag")(cmd)
            _api_value(xml, "append_line", "appendLine")(
                TranslatorTags.NETWORK_ID, None, xml.integer_to_hex(id_, 2)
            )
            _api_value(xml, "append_line", "appendLine")(
                TranslatorTags.PHYSICAL_DEVICE_ADDRESS,
                None,
                GXByteBuffer.hex(tmp, False, 0, len_),
            )
            self._pduToXml2(
                xml,
                GXByteBuffer(value.remaining()),
                omitDeclaration,
                omitNameSpace,
                allowUnknownCommand,
            )
            value.position = value.size
            _api_value(xml, "append_end_tag", "appendEndTag")(cmd)
        elif cmd == Command.EXCEPTION_RESPONSE:
            data.xml = xml
            data.data = value
            GXDLMS.handle_exception_response(data)
        else:
            if not allowUnknownCommand:
                raise Exception("Invalid command.")
            value.position -= 1
            _api_value(xml, "append_line", "appendLine")(
                '<Data="'
                + _api_value(value, "to_hex", "toHex")(
                    False, value.position, len(value) - value.position
                )
                + '" />'
            )
        return self._format_pdu_document(xml, cmd, omitDeclaration, omitNameSpace)

    def _format_pdu_document(self, xml, cmd, omitDeclaration, omitNameSpace):
        """Wrap one native XML tree according to the caller's document policy."""
        if self.output_type == TranslatorOutputType.STANDARD_XML:
            sb = ""
            if not omitDeclaration:
                sb += '<?xml version="1.0" encoding="utf-8"?>\r\n'
            if not omitNameSpace:
                if not cmd in (
                    Command.AARE,
                    Command.AARQ,
                    Command.RELEASE_REQUEST,
                    Command.RELEASE_RESPONSE,
                ):
                    sb += '<x:xDLMS-APDU xmlns:x="http://www.dlms.com/COSEMpdu">\r\n'
                else:
                    sb += '<x:aCSE-APDU xmlns:x="http://www.dlms.com/COSEMpdu">\r\n'

            sb += str(xml)
            if not omitNameSpace:
                if not cmd in (
                    Command.AARE,
                    Command.AARQ,
                    Command.RELEASE_REQUEST,
                    Command.RELEASE_RESPONSE,
                ):
                    sb += "</x:xDLMS-APDU>\r\n"
                else:
                    sb += "</x:aCSE-APDU>\r\n"
            return sb
        return str(xml)

    @staticmethod
    def _read_envelope_field(value, kind):
        """Read a bounded length-prefixed field from a security envelope."""
        length = _GXCommon.get_object_count(value)
        if length > value.available():
            raise ValueError(f"Invalid {kind} field length")
        raw = value.sub_array(value.position, length)
        value.position += length
        return raw

    @classmethod
    def _read_envelope_fields(cls, value, kind):
        """Read transaction ID, both system titles, date-time and other information."""
        return [cls._read_envelope_field(value, kind) for _ in range(5)]

    @staticmethod
    def _write_envelope_fields(xml, fields):
        """Emit the five shared GeneralSigning and GeneralCiphering fields."""
        for tag, raw in zip(
            (
                TranslatorTags.TRANSACTION_ID,
                TranslatorTags.ORIGINATOR_SYSTEM_TITLE,
                TranslatorTags.RECIPIENT_SYSTEM_TITLE,
                TranslatorTags.DATE_TIME,
                TranslatorTags.OTHER_INFORMATION,
            ),
            fields,
        ):
            xml.append_line(tag, None, GXByteBuffer.hex(raw, False))

    def _verify_signature(self, originator, signature, preimage):
        """Verify the original encoded header and content before any decryption."""
        public_key = self.signing_key_pair[0] if self.signing_key_pair else None
        if public_key is None:
            args = GXCryptoKeyParameter()
            args.system_title = originator
            self.on_key(self, args)
            public_key = args.public_key
        if public_key is None or not GXEcdsa(public_key).verify(signature, preimage):
            raise ValueError("Invalid general-signing signature")

    def _decode_verified_content(self, settings, originator, content):
        """Decode a signed APDU after its signature has been checked."""
        plain = GXByteBuffer(content)
        if plain.available() == 0:
            raise ValueError("Empty signed content")
        if self.is_ciphered(plain.get_uint8(0)):
            parameters = AesGcmParameter(
                0, originator, self.block_cipher_key, self.authentication_key
            )
            plain = GXByteBuffer(GXCiphering.decrypt(settings, parameters, plain))
        return plain

    def _read_agreed_key(self, value):
        """Read the optional agreed-key parameters and validate the scheme."""
        present = value.get_uint8()
        scheme, key_data = 0, bytearray()
        if present:
            if present != 1 or value.get_uint8() != 2 or value.get_uint8() != 1:
                raise ValueError("Unsupported general-ciphering key information")
            scheme = value.get_uint8()
            key_data = self._read_envelope_field(value, "general-ciphering")
            if scheme not in (1, 2):
                raise ValueError("Unsupported key-agreement scheme")
        return scheme, key_data

    @staticmethod
    def _write_agreed_key(xml, agreement):
        """Emit the agreed-key fields only when present in the envelope."""
        scheme, key_data = agreement
        if scheme:
            xml.append_start_tag(TranslatorTags.KEY_INFO)
            xml.append_start_tag(TranslatorTags.AGREED_KEY)
            xml.append_line(TranslatorTags.KEY_PARAMETERS, None, format(scheme, "02X"))
            xml.append_line(
                TranslatorTags.KEY_CIPHERED_DATA,
                None,
                GXByteBuffer.hex(key_data, False),
            )
            xml.append_end_tag(TranslatorTags.AGREED_KEY)
            xml.append_end_tag(TranslatorTags.KEY_INFO)

    def _derive_agreed_key(self, suite, fields, scheme, key_data):
        """Resolve the key pair and derive the key for the selected agreement scheme."""
        size = 32 if suite == 1 else 48
        public_key, private_key = self.key_agreement_key_pair or (
            None,
            None,
        )
        if private_key is None:
            private_key = self._request_key(fields[2], True, True)
        if private_key is None:
            raise ValueError("Missing local key-agreement private key")
        if scheme == 1:
            signing_key = self.signing_key_pair[0] if self.signing_key_pair else None
            if signing_key is None:
                signing_key = self._request_key(fields[1], False, False)
            if len(key_data) != 4 * size or signing_key is None:
                raise ValueError(
                    "Missing one-pass signing key or invalid ephemeral data"
                )
            signed = bytes([scheme]) + bytes(key_data[: 2 * size])
            if not GXEcdsa(signing_key).verify(key_data[2 * size :], signed):
                raise ValueError("Invalid ephemeral-key signature")
            public_key = GXPublicKey.from_raw_bytes(bytes([4]) + key_data[: 2 * size])
        elif key_data:
            raise ValueError("Static key agreement cannot contain ephemeral data")
        elif public_key is None:
            public_key = self._request_key(fields[1], False, True)
        if public_key is None:
            raise ValueError("Missing peer key-agreement public key")
        secret = GXEcdsa(private_key).generate_secret(public_key)
        context = bytes.fromhex("608574050803") + bytes([suite - 1]) + bytes(fields[1])
        if scheme == 2:
            transaction = GXByteBuffer()
            _GXCommon.set_object_count(len(fields[0]), transaction)
            transaction.set(fields[0])
            context += bytes(transaction.array())
        context += bytes(fields[2])
        digest = hashlib.sha256 if suite == 1 else hashlib.sha384
        return digest(bytes.fromhex("00000001") + bytes(secret) + context).digest()[
            : 16 if suite == 1 else 32
        ]

    def _decrypt_agreed_content(self, ciphered, fields, header, agreement):
        """Authenticate and decrypt the received general-ciphering content."""
        suite = ciphered[0] & 3
        if suite not in (1, 2) or len(fields[1]) != 8 or len(fields[2]) != 8:
            raise ValueError("Invalid agreed-key security suite or system title")
        key = (
            self._derive_agreed_key(suite, fields, *agreement)
            if agreement[0]
            else self.block_cipher_key
        )
        security = Security(ciphered[0] & 0x30)
        nonce = bytes(fields[1]) + bytes(ciphered[1:5])
        aad = bytes([ciphered[0]]) + bytes(self.authentication_key) + header
        body = ciphered[5:]
        if security in (
            Security.AUTHENTICATION,
            Security.AUTHENTICATION_ENCRYPTION,
        ):
            if len(body) < 12:
                raise ValueError("Truncated GCM tag")
            body, tag = body[:-12], body[-12:]
        else:
            tag = bytearray(12)
        if security == Security.AUTHENTICATION:
            stream = GXDLMSChipperingStream(
                security, False, key, aad + bytes(body), nonce, tag
            )
            stream.flush_final_block()
            plain = GXByteBuffer(body)
        elif security in (
            Security.ENCRYPTION,
            Security.AUTHENTICATION_ENCRYPTION,
        ):
            stream = GXDLMSChipperingStream(security, False, key, aad, nonce, tag)
            stream.write(body)
            plain = GXByteBuffer(stream.flush_final_block())
        else:
            raise ValueError("Unprotected general-ciphering content")
        return plain

    def _translate_general_signing(
        self, value, xml, settings, omit_declaration, omit_namespace, strict=False
    ):
        """Render a signing envelope and expose plaintext only after verification.

        The ECDSA signature covers the encoded header followed by the content,
        excluding its length. Malformed lengths raise ValueError. Missing keys,
        invalid signatures or failed GCM authentication retain only opaque XML.
        """

        start = value.position
        fields = self._read_envelope_fields(value, "signed")
        header_end = value.position
        content = self._read_envelope_field(value, "signed")
        signature = self._read_envelope_field(value, "signed")
        if value.available() != 0:
            raise ValueError("Trailing signed envelope bytes")
        if len(fields[1]) != 8 or len(fields[2]) != 8:
            raise ValueError("Invalid signed system title")
        xml.append_start_tag(Command.GENERAL_SIGNING)
        self._write_envelope_fields(xml, fields)
        decoded = None
        if self.comments or strict:
            decoded = self._external_plaintext(
                value.sub_array(start - 1, value.size - start + 1)
            )
            if decoded is not None:
                if not strict:
                    plain = GXByteBuffer(decoded)
                    xml.start_comment("Decrypt data: " + plain.to_hex(True))
                    self._pduToXml2(xml, plain, omit_declaration, omit_namespace, False)
                    xml.end_comment()
            else:
                try:
                    self._verify_signature(
                        fields[1],
                        signature,
                        bytes(value.sub_array(start, header_end - start)) + bytes(content),
                    )
                    plain = self._decode_verified_content(settings, fields[1], content)
                    decoded = plain.array()
                    xml.start_comment("Decrypt data: " + plain.to_hex(True))
                    self._pduToXml2(xml, plain, omit_declaration, omit_namespace, False)
                    xml.end_comment()
                except (ValueError, TypeError, IndexError, AttributeError) as error:
                    if strict:
                        raise ValueError("Invalid signed content") from error
                    xml.append_comment("Signed content unavailable: " + str(error))
        xml.append_line(TranslatorTags.CONTENT, None, GXByteBuffer.hex(content, False))
        xml.append_line(
            TranslatorTags.SIGNATURE, None, GXByteBuffer.hex(signature, False)
        )
        xml.append_end_tag(Command.GENERAL_SIGNING)
        return decoded

    def _translate_general_ciphering(
        self, value, xml, _settings, omit_declaration, omit_namespace, strict=False
    ):
        """Decode an agreed-key envelope and authenticate before exposing plaintext.

        Supports static unified and signed one-pass ECDH on P-256/P-384. Header
        fields are included in GCM authentication; private keys remain borrowed.
        Unsupported key-info choices are rejected rather than guessed.
        """

        start = value.position
        fields = self._read_envelope_fields(value, "general-ciphering")
        header = bytes(value.sub_array(start, value.position - start))
        agreement = self._read_agreed_key(value)
        ciphered = self._read_envelope_field(value, "general-ciphering")
        if value.available() != 0 or len(ciphered) < 5:
            raise ValueError("Invalid general-ciphering content length")
        xml.append_start_tag(Command.GENERAL_CIPHERING)
        self._write_envelope_fields(xml, fields)
        self._write_agreed_key(xml, agreement)
        if self.comments or strict:
            external = self._external_plaintext(
                value.sub_array(start - 1, value.size - start + 1)
            )
            if external is not None:
                if not strict:
                    plain = GXByteBuffer(external)
                    xml.start_comment("Decrypt data: " + plain.to_hex(True))
                    self._pduToXml2(xml, plain, omit_declaration, omit_namespace, False)
                    xml.end_comment()
                xml.append_line(
                    TranslatorTags.CIPHERED_CONTENT,
                    None,
                    GXByteBuffer.hex(ciphered, False),
                )
                xml.append_end_tag(Command.GENERAL_CIPHERING)
                return external
        decoded = None
        if self.comments or strict:
            try:
                plain = self._decrypt_agreed_content(
                    ciphered, fields, header, agreement
                )
                decoded = plain.array()
                xml.start_comment("Decrypt data: " + plain.to_hex(True))
                self._pduToXml2(xml, plain, omit_declaration, omit_namespace, False)
                xml.end_comment()
            except (ValueError, TypeError, IndexError, AttributeError) as error:
                if strict:
                    raise ValueError("Invalid agreed-key content") from error
                xml.append_comment("Agreed-key content unavailable: " + str(error))
        xml.append_line(
            TranslatorTags.CIPHERED_CONTENT, None, GXByteBuffer.hex(ciphered, False)
        )
        xml.append_end_tag(Command.GENERAL_CIPHERING)
        return decoded

    def _xml_to_protected_envelope(self, node):
        """Serialize the exact counted fields of a signing or agreed-key envelope.

        This encodes supplied signatures and ciphertext without treating them
        as verified. Decode with matching keys to verify their authenticity.
        """

        def name(element):
            """Normalize a protocol element name independently of XML prefixes."""
            return element.tag.rsplit("}", 1)[-1].replace("-", "").lower()

        def raw(element):
            """Read a hexadecimal field using the selected XML dialect."""
            return GXByteBuffer.hex_to_bytes(
                element.attrib.get("Value", (element.text or "").strip())
            )

        children = {name(child): child for child in node}
        signed = name(node) == "generalsigning"
        data = GXByteBuffer()
        data.set_uint8(Command.GENERAL_SIGNING if signed else Command.GENERAL_CIPHERING)
        for field_name in (
            "transactionid",
            "originatorsystemtitle",
            "recipientsystemtitle",
            "datetime",
            "otherinformation",
        ):
            value = raw(children[field_name]) if field_name in children else bytearray()
            _GXCommon.set_object_count(len(value), data)
            data.set(value)
        if not signed:
            key = children.get("keyinfo")
            data.set_uint8(1 if key is not None else 0)
            if key is not None:
                agreed = next(
                    (child for child in key if name(child) == "agreedkey"), None
                )
                if agreed is None:
                    raise ValueError("Unsupported key information")
                values = {name(child): child for child in agreed}
                parameter = values["keyparameters"]
                text = parameter.attrib.get("Value", (parameter.text or "").strip())
                scheme = int(
                    text,
                    16 if self.output_type == TranslatorOutputType.SIMPLE_XML else 10,
                )
                data.set_uint8(2)
                data.set_uint8(1)
                data.set_uint8(scheme)
                value = raw(values["keyciphereddata"])
                _GXCommon.set_object_count(len(value), data)
                data.set(value)
        for field_name in (
            ("content", "signature") if signed else ("cipheredcontent",)
        ):
            value = raw(children[field_name])
            _GXCommon.set_object_count(len(value), data)
            data.set(value)
        return data

    def _xml_to_notification_confirm(self, node):
        """Encode a strict confirmation schema without altering timestamp octets.

        The two required children are the long invoke ID and optional timestamp
        value in that order. Duplicate, nested or out-of-range values fail.
        """
        children = list(node)
        names = [
            child.tag.rsplit("}", 1)[-1].replace("-", "").lower() for child in children
        ]
        if names != ["longinvokeidandpriority", "datetime"] or any(
            len(child) for child in children
        ):
            raise ValueError("Invalid notification-confirm XML fields")
        values = [
            child.attrib.get("Value", (child.text or "").strip()) for child in children
        ]
        base = (
            16
            if self.hex and self.output_type == TranslatorOutputType.SIMPLE_XML
            else 10
        )
        invoke = int(values[0], base)
        timestamp = bytes.fromhex(values[1])
        if not 0 <= invoke <= 0xFFFFFFFF or len(timestamp) not in (0, 12):
            raise ValueError("Invalid notification-confirm value")
        data = GXByteBuffer()
        data.set_uint8(Command.DATA_NOTIFICATION_CONFIRM)
        data.set_uint32(invoke)
        data.set_uint8(len(timestamp))
        data.set(timestamp)
        return data

    def decrypt_pdu(self, value) -> bytearray:
        """Return verified plaintext from a protected APDU without mutating input.

        Supports GLO/DED AES-GCM suites 0/1/2, GeneralSigning and agreed-key
        GeneralCiphering. Keys and callbacks use this translator's settings.
        Invalid authentication, signatures, key information or missing keys
        raise ValueError; unauthenticated encryption retains its wire semantics.
        """
        raw = GXByteBuffer(
            value.remaining() if isinstance(value, GXByteBuffer) else value
        )
        command = raw.get_uint8(0)
        settings = GXDLMSSettings(True, self)
        self.get_ciphering(settings, True)
        if command in (Command.GENERAL_SIGNING, Command.GENERAL_CIPHERING):
            xml = GXDLMSTranslatorStructure(
                self.output_type,
                True,
                self.hex,
                self.show_string_as_hex,
                False,
                self.tags,
            )
            raw.position = 1
            if command == Command.GENERAL_SIGNING:
                return self._translate_general_signing(
                    raw, xml, settings, True, True, True
                )
            return self._translate_general_ciphering(
                raw, xml, settings, True, True, True
            )
        if not self.is_ciphered(command):
            raise ValueError("The APDU is not protected")
        external = self._external_plaintext(raw.array())
        if external is not None:
            return external
        key = self.block_cipher_key
        if (
            command
            in (
                Command.DED_GET_REQUEST,
                Command.DED_SET_REQUEST,
                Command.DED_METHOD_REQUEST,
                Command.DED_GET_RESPONSE,
                Command.DED_SET_RESPONSE,
                Command.DED_METHOD_RESPONSE,
                Command.GENERAL_DED_CIPHERING,
            )
            and self.dedicated_key is not None
        ):
            key = self.dedicated_key
        parameters = AesGcmParameter(
            command, self.system_title, key, self.authentication_key
        )
        parameters.security_suite = self.security_suite
        return GXCiphering.decrypt(settings, parameters, raw)

    def _request_key(self, system_title, private, agreement):
        """Resolve one missing asymmetric key through the existing notifier contract."""

        args = GXCryptoKeyParameter()
        args.system_title = system_title
        args.encrypt = private
        args.security_suite = self.security_suite
        args.certificate_type = (
            CertificateType.KEY_AGREEMENT
            if agreement
            else CertificateType.DIGITAL_SIGNATURE
        )
        self.on_key(self, args)
        return args.private_key if private else args.public_key

    @staticmethod
    def _call_handler(handler, sender, args):
        """Dispatch a configured synchronous callback with the original sender."""
        if not callable(handler):
            raise TypeError("Translator handler must be callable.")
        handler(sender, args)

    def _external_plaintext(self, encrypted):
        """Ask a trusted external crypto handler for plaintext, or retain native fallback.

        The callback receives owned packet bytes and fills ``args.plain_text``.
        Its output is trusted in the same way as the library's HSM notifier.
        """
        handler = self.crypto_handler
        if handler is None:
            return None
        args = GXCryptoKeyParameter()
        args.command = encrypted[0]
        args.encrypt = False
        args.encrypted = bytearray(encrypted)
        args.system_title = self.system_title
        args.recipient_system_title = self.server_system_title
        args.security_suite = self.security_suite
        args.authentication_key = self.authentication_key
        args.block_cipher_key = self.block_cipher_key
        args.invocation_counter = self.invocation_counter
        self._call_handler(handler, self, args)
        if args.plain_text is None:
            return None
        if isinstance(args.plain_text, GXByteBuffer):
            return args.plain_text.array()
        if not isinstance(args.plain_text, (bytes, bytearray)):
            raise TypeError("Crypto handler plaintext must be bytes")
        return bytearray(args.plain_text)

    # Get command from XML.
    #
    # @param node
    #            XML node.
    # @param s
    #            XML settings.
    # @param tag
    #            Tag.
    #
    @classmethod
    @_canonical_api("getCommand", "get_command", "class", {}, "method")
    def get_command(cls, node, s, tag):
        """Get command from XML. XML node. XML settings. Tag."""
        s.command = tag
        if tag in (
            Command.SNRM,
            Command.AARQ,
            Command.READ_REQUEST,
            Command.WRITE_REQUEST,
            Command.GET_REQUEST,
            Command.SET_REQUEST,
            Command.RELEASE_REQUEST,
            Command.METHOD_REQUEST,
            Command.ACCESS_REQUEST,
            Command.INITIATE_REQUEST,
            Command.CONFIRMED_SERVICE_ERROR,
            Command.EXCEPTION_RESPONSE,
        ):
            s.settings.server = False
        elif tag in (
            Command.GLO_INITIATE_REQUEST,
            Command.GLO_GET_REQUEST,
            Command.GLO_SET_REQUEST,
            Command.GLO_METHOD_REQUEST,
            Command.GLO_READ_REQUEST,
            Command.GLO_WRITE_REQUEST,
            Command.DED_GET_REQUEST,
            Command.DED_SET_REQUEST,
            Command.DED_METHOD_REQUEST,
        ):
            s.settings.server = False
            tmp = GXByteBuffer.hex_to_bytes(cls.get_value(node, s))
            _api_value(s.settings.cipher, "set_security", "setSecurity")(
                Security(tmp[0] & 0x30)
            )
            s.data.set(tmp)
        elif tag in (
            Command.UA,
            Command.AARE,
            Command.GET_RESPONSE,
            Command.SET_RESPONSE,
            Command.READ_RESPONSE,
            Command.WRITE_RESPONSE,
            Command.METHOD_RESPONSE,
            Command.RELEASE_RESPONSE,
            Command.DATA_NOTIFICATION,
            Command.ACCESS_RESPONSE,
            Command.INITIATE_RESPONSE,
            Command.INFORMATION_REPORT,
            Command.EVENT_NOTIFICATION,
            Command.DISCONNECT_REQUEST,
        ):
            pass
        elif tag in (
            Command.GLO_INITIATE_RESPONSE,
            Command.GLO_GET_RESPONSE,
            Command.GLO_SET_RESPONSE,
            Command.GLO_METHOD_RESPONSE,
            Command.GLO_READ_RESPONSE,
            Command.GLO_WRITE_RESPONSE,
            Command.GLO_EVENT_NOTIFICATION,
            Command.DED_GET_RESPONSE,
            Command.DED_SET_RESPONSE,
            Command.DED_METHOD_RESPONSE,
            Command.DED_EVENT_NOTIFICATION,
        ):
            tmp = GXByteBuffer.hex_to_bytes(cls.get_value(node, s))
            _api_value(s.settings.cipher, "set_security", "setSecurity")(
                Security(tmp[0] & 0x30)
            )
            s.data.set(tmp)
        elif tag in (
            Command.GENERAL_GLO_CIPHERING,
            Command.GENERAL_DED_CIPHERING,
            Command.GENERAL_CIPHERING,
            Command.GENERAL_SIGNING,
            Command.GENERAL_BLOCK_TRANSFER,
        ):
            pass
        elif tag == TranslatorTags.FRAME_TYPE:
            s.command = 0
        elif tag == Command.GATEWAY_REQUEST:
            _api_slot(s, "gw_command", "gwCommand").value = Command.GATEWAY_REQUEST
            s.settings.server = False
        elif tag == Command.GATEWAY_RESPONSE:
            _api_slot(s, "gw_command", "gwCommand").value = Command.GATEWAY_RESPONSE
        else:
            raise ValueError("Invalid Command: " + node.tag)

    getCommand = _deprecated_method(get_command, "getCommand", "get_command")

    @classmethod
    @_canonical_api("getFrame", "get_frame", "class", {}, "method")
    def get_frame(cls, node, s, tag):
        """Return the current frame value."""
        found = True
        if tag == TranslatorTags.WRAPPER:
            _api_slot(s.settings, "interface_type", "interfaceType").value = (
                InterfaceType.WRAPPER
            )
        elif tag == TranslatorTags.HDLC:
            _api_slot(s.settings, "interface_type", "interfaceType").value = (
                InterfaceType.HDLC
            )
        elif tag == TranslatorTags.TARGET_ADDRESS:
            _api_slot(s.settings, "server_address", "serverAddress").value = _api_value(
                s, "parse_int", "parseInt"
            )(cls.get_value(node, s))
        elif tag == TranslatorTags.SOURCE_ADDRESS:
            _api_slot(s.settings, "client_address", "clientAddress").value = _api_value(
                s, "parse_int", "parseInt"
            )(cls.get_value(node, s))
        else:
            found = False
        return found

    getFrame = _deprecated_method(get_frame, "getFrame", "get_frame")

    @classmethod
    @_canonical_api("getNodeCount", "get_node_count", "class", {}, "method")
    def get_node_count(cls, node):
        """Return the current node count value."""
        cnt = 0
        for _ in node:
            cnt += 1
        return cnt

    getNodeCount = _deprecated_method(get_node_count, "getNodeCount", "get_node_count")

    @classmethod
    @_canonical_api("handleAarqAare", "handle_aarq_aare", "class", {}, "method")
    def handle_aarq_aare(cls, node, s, tag):
        # pylint: disable=bad-option-value,redefined-variable-type
        """Execute the handle aarq aare operation using the supplied protocol state."""
        tmp = []
        list_ = None
        value = int()
        if tag == TranslatorGeneralTags.APPLICATION_CONTEXT_NAME:
            if (
                _api_value(s, "output_type", "outputType")
                == TranslatorOutputType.STANDARD_XML
            ):
                value = int((node.text or ""))
                if value == 1:
                    _api_value(
                        s.settings,
                        "set_use_logical_name_referencing",
                        "setUseLogicalNameReferencing",
                    )(True)
                elif value == 2:
                    _api_value(
                        s.settings,
                        "set_use_logical_name_referencing",
                        "setUseLogicalNameReferencing",
                    )(False)
                elif value == 3:
                    _api_value(
                        s.settings,
                        "set_use_logical_name_referencing",
                        "setUseLogicalNameReferencing",
                    )(True)
                elif value == 4:
                    _api_value(
                        s.settings,
                        "set_use_logical_name_referencing",
                        "setUseLogicalNameReferencing",
                    )(False)
                else:
                    raise ValueError("Invalid application context name.")
            else:
                if (
                    node.attrib["Value"] == "SN"
                    or node.attrib["Value"] == "SN_WITH_CIPHERING"
                ):
                    _api_value(
                        s.settings,
                        "set_use_logical_name_referencing",
                        "setUseLogicalNameReferencing",
                    )(False)
                elif (
                    node.attrib["Value"] == "LN"
                    or node.attrib["Value"] == "LN_WITH_CIPHERING"
                ):
                    _api_value(
                        s.settings,
                        "set_use_logical_name_referencing",
                        "setUseLogicalNameReferencing",
                    )(True)
                else:
                    raise ValueError("Invalid Reference type name.")
        elif tag == Command.GLO_INITIATE_REQUEST:
            s.settings.server = False
            s.command = tag
            tmp = GXByteBuffer.hex_to_bytes(cls.get_value(node, s))
            _api_value(s.settings.cipher, "set_security", "setSecurity")(
                Security(tmp[0] & 0x30)
            )
            s.data.set(tmp)
        elif tag == Command.GLO_INITIATE_RESPONSE:
            s.command = tag
            tmp = GXByteBuffer.hex_to_bytes(cls.get_value(node, s))
            _api_value(s.settings.cipher, "set_security", "setSecurity")(
                Security(tmp[0] & 0x30)
            )
            s.data.set(tmp)
        elif tag == Command.INITIATE_REQUEST:
            pass
        elif tag == Command.INITIATE_RESPONSE:
            pass
        elif tag == TranslatorGeneralTags.USER_INFORMATION:
            if (
                _api_value(s, "output_type", "outputType")
                == TranslatorOutputType.STANDARD_XML
            ):
                bb = GXByteBuffer()
                tmp = GXByteBuffer.hex_to_bytes(cls.get_value(node, s))
                bb.set(tmp)
                if _api_value(s.settings, "is_server", "isServer"):
                    s.settings.proposed_conformance = Conformance(0xFFFFFF)
                _GXAPDU.parse_initiate(False, s.settings, s.settings.cipher, bb, None)
                if not _api_value(s.settings, "is_server", "isServer"):
                    _api_slot(
                        s.settings, "proposed_conformance", "proposedConformance"
                    ).value = _api_value(
                        s.settings, "negotiated_conformance", "negotiatedConformance"
                    )
        elif tag == 0xBE00:
            pass
        elif tag == 0xBE06:
            pass
        elif tag == 0xBE01:
            pass
        elif tag == 0x8A:
            pass
        elif tag == 0xBE04:
            str_ = cls.get_value(node, s)
            if int(str_, 16) == 7:
                _api_value(
                    s.settings,
                    "set_use_logical_name_referencing",
                    "setUseLogicalNameReferencing",
                )(True)
            else:
                _api_value(
                    s.settings,
                    "set_use_logical_name_referencing",
                    "setUseLogicalNameReferencing",
                )(False)
        elif tag == 0x8B:
            pass
        elif tag == 0x89:
            if (
                _api_value(s, "output_type", "outputType")
                == TranslatorOutputType.SIMPLE_XML
            ):
                s.settings.authentication = Authentication.valueof_string(
                    cls.get_value(node, s)
                )
            else:
                s.settings.authentication = Authentication(int(cls.get_value(node, s)))
        elif tag == 0xAC:
            if s.settings.authentication == Authentication.LOW:
                s.settings.password = GXByteBuffer.hex_to_bytes(cls.get_value(node, s))
            else:
                _api_value(s.settings, "set_client_to_server_challenge", "setCtoSChallenge")(
                    GXByteBuffer.hex_to_bytes(cls.get_value(node, s))
                )
        elif tag == TranslatorGeneralTags.DEDICATED_KEY:
            tmp = GXByteBuffer.hex_to_bytes(cls.get_value(node, s))
            _api_value(s.settings.cipher, "set_dedicated_key", "setDedicatedKey")(tmp)
        elif tag == TranslatorGeneralTags.CALLING_AP_TITLE:
            _api_value(s.settings, "set_client_to_server_challenge", "setCtoSChallenge")(
                GXByteBuffer.hex_to_bytes(cls.get_value(node, s))
            )
        elif tag == int(TranslatorGeneralTags.CALLING_AE_INVOCATION_ID):
            _api_value(s.settings, "set_user_id", "setUserId")(
                _api_value(s, "parse_int", "parseInt")(cls.get_value(node, s))
            )
        elif tag == int(TranslatorGeneralTags.CALLED_AE_INVOCATION_ID):
            _api_value(s.settings, "set_user_id", "setUserId")(
                _api_value(s, "parse_int", "parseInt")(cls.get_value(node, s))
            )
        elif tag == TranslatorGeneralTags.RESPONDING_AE_INVOCATION_ID:
            _api_value(s.settings, "set_user_id", "setUserId")(
                _api_value(s, "parse_int", "parseInt")(cls.get_value(node, s))
            )
        elif tag == 0xA4:
            _api_value(s.settings, "set_server_to_client_challenge", "setStoCChallenge")(
                GXByteBuffer.hex_to_bytes(cls.get_value(node, s))
            )
        elif tag in (0xBE03, 0xBE05):
            flags = Conformance(0)
            if s.output_type == TranslatorOutputType.STANDARD_XML:
                for name in (node.text or "").split():
                    flags |= TranslatorStandardTags.value_of_conformance(name)
            if s.settings.is_server:
                s.settings.negotiated_conformance = flags
            else:
                s.settings.proposed_conformance = flags
        elif tag == 0xBE08:
            if _api_value(s.settings, "is_server", "isServer"):
                list_ = _api_value(
                    s.settings, "negotiated_conformance", "negotiatedConformance"
                )
            else:
                list_ = _api_value(
                    s.settings, "proposed_conformance", "proposedConformance"
                )
            list_ |= TranslatorSimpleTags.value_of_conformance(node.attrib["Name"])
            if s.settings.is_server:
                s.settings.negotiated_conformance = list_
            else:
                s.settings.proposed_conformance = list_
        elif tag == 0xA2:
            s.result = AssociationResult(
                _api_value(s, "parse_int", "parseInt")(cls.get_value(node, s))
            )
        elif tag in (0xBE02, 0xBE07):
            _api_slot(s.settings, "max_pdu_size", "maxPduSize").value = _api_value(
                s, "parse_int", "parseInt"
            )(cls.get_value(node, s))
        elif tag == 0xA3:
            s.diagnostic = SourceDiagnostic.NONE
        elif tag == 0xA301:
            s.diagnostic = SourceDiagnostic(
                _api_value(s, "parse_int", "parseInt")(cls.get_value(node, s))
            )
        elif tag == 0xBE09:
            pass
        elif tag == TranslatorGeneralTags.CHAR_STRING:
            if s.settings.authentication == Authentication.LOW:
                s.settings.password = GXByteBuffer.hex_to_bytes(cls.get_value(node, s))
            else:
                if s.command == Command.AARQ:
                    _api_value(s.settings, "set_client_to_server_challenge", "setCtoSChallenge")(
                        GXByteBuffer.hex_to_bytes(cls.get_value(node, s))
                    )
                else:
                    _api_value(s.settings, "set_server_to_client_challenge", "setStoCChallenge")(
                        GXByteBuffer.hex_to_bytes(cls.get_value(node, s))
                    )
        elif tag == TranslatorGeneralTags.RESPONDER_ACSE_REQUIREMENT:
            pass
        elif tag == TranslatorGeneralTags.RESPONDING_AUTHENTICATION:
            _api_value(s.settings, "set_server_to_client_challenge", "setStoCChallenge")(
                GXByteBuffer.hex_to_bytes(cls.get_value(node, s))
            )
        elif tag == TranslatorTags.RESULT:
            s.setResult(AssociationResult(int(cls.get_value(node, s))))
        elif tag == Command.CONFIRMED_SERVICE_ERROR:
            if s.command == Command.NONE:
                s.settings.server = False
                s.command = tag
        elif tag == TranslatorTags.REASON:
            if s.command == Command.RELEASE_REQUEST:
                if s.output_type == TranslatorOutputType.SIMPLE_XML:
                    s.reason = TranslatorSimpleTags.value_of_release_request_reason(
                        cls.get_value(node, s)
                    )
                else:
                    s.reason = TranslatorStandardTags.value_of_release_request_reason(
                        cls.get_value(node, s)
                    )
            else:
                if s.output_type == TranslatorOutputType.SIMPLE_XML:
                    s.reason = TranslatorSimpleTags.value_of_release_response_reason(
                        cls.get_value(node, s)
                    )
                else:
                    s.reason = TranslatorStandardTags.value_of_release_response_reason(
                        cls.get_value(node, s)
                    )
        elif tag == TranslatorTags.SERVICE:
            _api_value(
                _api_value(s, "attribute_descriptor", "attributeDescriptor"),
                "set_uint8",
                "setUInt8",
            )(0xE)
            _api_value(
                _api_value(s, "attribute_descriptor", "attributeDescriptor"),
                "set_uint8",
                "setUInt8",
            )(_api_value(s, "parse_int", "parseInt")(cls.get_value(node, s)))
        elif tag == TranslatorTags.SERVICE_ERROR:
            if s.command == Command.AARE:
                _api_value(
                    _api_value(s, "attribute_descriptor", "attributeDescriptor"),
                    "set_uint8",
                    "setUInt8",
                )(6)
                for childNode in node:
                    _api_value(
                        _api_value(s, "attribute_descriptor", "attributeDescriptor"),
                        "set_uint8",
                        "setUInt8",
                    )(
                        TranslatorSimpleTags.get_initiate_by_value(
                            cls.get_value(childNode, s)
                        )
                    )
                return False
        elif tag == TranslatorTags.PROTOCOL_VERSION:
            str_ = cls.get_value(node, s)
            pv = GXByteBuffer()
            _api_value(pv, "set_uint8", "setUInt8")(int((8 - len(str_))))
            _GXCommon.set_bit_string(pv, str_, False)
            _api_value(s.settings, "set_protocol_version", "setProtocolVersion")(str_)
        elif tag == TranslatorTags.CALLED_AP_TITLE:
            pass
        elif tag == TranslatorTags.CALLED_AE_QUALIFIER:
            tmp = GXByteBuffer.hex_to_bytes(cls.get_value(node, s))
            _api_value(
                _api_value(s, "attribute_descriptor", "attributeDescriptor"),
                "set_uint8",
                "setUInt8",
            )(int((0xA2 if tag == int(TranslatorTags.CALLED_AP_TITLE) else 0xA3)))
            _api_value(
                _api_value(s, "attribute_descriptor", "attributeDescriptor"),
                "set_uint8",
                "setUInt8",
            )(3)
            _api_value(
                _api_value(s, "attribute_descriptor", "attributeDescriptor"),
                "set_uint8",
                "setUInt8",
            )(BerType.OCTET_STRING)
            _api_value(
                _api_value(s, "attribute_descriptor", "attributeDescriptor"),
                "set_uint8",
                "setUInt8",
            )(len(tmp))
            _api_value(s, "attribute_descriptor", "attributeDescriptor").set(tmp)
        elif tag == int(TranslatorTags.CALLED_AP_INVOCATION_ID):
            _api_value(
                _api_value(s, "attribute_descriptor", "attributeDescriptor"),
                "set_uint8",
                "setUInt8",
            )(0xA6)
            _api_value(
                _api_value(s, "attribute_descriptor", "attributeDescriptor"),
                "set_uint8",
                "setUInt8",
            )(3)
            _api_value(
                _api_value(s, "attribute_descriptor", "attributeDescriptor"),
                "set_uint8",
                "setUInt8",
            )(BerType.INTEGER)
            _api_value(
                _api_value(s, "attribute_descriptor", "attributeDescriptor"),
                "set_uint8",
                "setUInt8",
            )(1)
            _api_value(
                _api_value(s, "attribute_descriptor", "attributeDescriptor"),
                "set_uint8",
                "setUInt8",
            )(int(_api_value(s, "parse_int", "parseInt")(cls.get_value(node, s))))
        elif tag == int(TranslatorTags.CALLED_AE_INVOCATION_ID):
            _api_value(
                _api_value(s, "attribute_descriptor", "attributeDescriptor"),
                "set_uint8",
                "setUInt8",
            )(0xA5)
            _api_value(
                _api_value(s, "attribute_descriptor", "attributeDescriptor"),
                "set_uint8",
                "setUInt8",
            )(3)
            _api_value(
                _api_value(s, "attribute_descriptor", "attributeDescriptor"),
                "set_uint8",
                "setUInt8",
            )(BerType.INTEGER)
            _api_value(
                _api_value(s, "attribute_descriptor", "attributeDescriptor"),
                "set_uint8",
                "setUInt8",
            )(1)
            _api_value(
                _api_value(s, "attribute_descriptor", "attributeDescriptor"),
                "set_uint8",
                "setUInt8",
            )(int(_api_value(s, "parse_int", "parseInt")(cls.get_value(node, s))))
        elif tag == int(TranslatorTags.CALLING_AP_INVOCATION_ID):
            _api_value(
                _api_value(s, "attribute_descriptor", "attributeDescriptor"),
                "set_uint8",
                "setUInt8",
            )(0xA4)
            _api_value(
                _api_value(s, "attribute_descriptor", "attributeDescriptor"),
                "set_uint8",
                "setUInt8",
            )(3)
            _api_value(
                _api_value(s, "attribute_descriptor", "attributeDescriptor"),
                "set_uint8",
                "setUInt8",
            )(BerType.INTEGER)
            _api_value(
                _api_value(s, "attribute_descriptor", "attributeDescriptor"),
                "set_uint8",
                "setUInt8",
            )(1)
            _api_value(
                _api_value(s, "attribute_descriptor", "attributeDescriptor"),
                "set_uint8",
                "setUInt8",
            )(int(_api_value(s, "parse_int", "parseInt")(cls.get_value(node, s))))
        else:
            raise ValueError("Invalid AARQ node: " + node.tag)
        return True

    handleAarqAare = _deprecated_method(
        handle_aarq_aare, "handleAarqAare", "handle_aarq_aare"
    )

    @classmethod
    @_canonical_api("getValue", "get_value", "class", {}, "method")
    def get_value(cls, node, s):
        """Read the requested COSEM attribute and report invalid access in the event."""
        str_ = ""
        if (
            _api_value(s, "output_type", "outputType")
            == TranslatorOutputType.STANDARD_XML
        ):
            if node.text:
                str_ = node.text.strip()
        else:
            # Get first element.
            for it in node.attrib:
                str_ = node.attrib[it]
                break
        return str_

    getValue = _deprecated_method(get_value, "getValue", "get_value")

    @classmethod
    @_canonical_api("value_ofErrorCode", "value_of_error_code", "class", {}, "method")
    def value_of_error_code(cls, type_, value):
        """Execute the value of error code operation using the supplied protocol state."""
        if type_ == TranslatorOutputType.STANDARD_XML:
            return TranslatorStandardTags.value_of_error_code(value)
        return TranslatorSimpleTags.value_of_error_code(value)

    value_ofErrorCode = _deprecated_method(
        value_of_error_code, "value_ofErrorCode", "value_of_error_code"
    )

    @classmethod
    @_canonical_api("errorCodeToString", "error_code_to_string", "class", {}, "method")
    def error_code_to_string(cls, type_, value):
        """Execute the error code to string operation using the supplied protocol state."""
        if type_ == TranslatorOutputType.STANDARD_XML:
            return TranslatorStandardTags.error_code_to_string(value)
        return TranslatorSimpleTags.error_code_to_string(value)

    errorCodeToString = _deprecated_method(
        error_code_to_string, "errorCodeToString", "error_code_to_string"
    )

    @classmethod
    @_canonical_api("readNode", "read_node", "class", {}, "method")
    def read_node(cls, node, s):
        # pylint: disable=bad-option-value,redefined-variable-type
        """Execute the read node operation using the supplied protocol state."""
        value = 0
        tmp = []
        preData = None
        str_ = None
        if (
            _api_value(s, "output_type", "outputType")
            == TranslatorOutputType.SIMPLE_XML
        ):
            str_ = node.tag.lower()
        else:
            pos = node.tag.find("}")
            if pos != -1:
                str_ = node.tag[1 + pos :]
            else:
                str_ = node.tag
        tag = 0
        if s.command != Command.CONFIRMED_SERVICE_ERROR or str_ in s.tags:
            tag = s.tags.get(str_)
        if s.command == Command.NONE:
            if not (
                (
                    _api_value(s.settings, "client_address", "clientAddress") == 0
                    or _api_value(s.settings, "server_address", "serverAddress") == 0
                )
                and cls.get_frame(node, s, tag)
                or tag in (TranslatorTags.PDU_DLMS, TranslatorTags.PDU_CSE)
            ):
                cls.get_command(node, s, tag)
        elif s.command in (
            Command.AARQ,
            Command.AARE,
            Command.INITIATE_REQUEST,
            Command.INITIATE_RESPONSE,
            Command.RELEASE_REQUEST,
            Command.RELEASE_RESPONSE,
        ):
            if not cls.handle_aarq_aare(node, s, tag):
                return
        elif tag >= _GXCommon.DATA_TYPE_OFFSET:
            if tag == DataType.DATETIME + _GXCommon.DATA_TYPE_OFFSET or (
                s.command == Command.EVENT_NOTIFICATION
                and not _api_value(s, "attribute_descriptor", "attributeDescriptor")
            ):
                preData = cls.update_date_time(node, s, preData)
                if preData is None and s.command == Command.GENERAL_CIPHERING:
                    _api_value(s.data, "set_uint8", "setUInt8")(0)
            else:
                preData = cls.update_data_type(node, s, tag)
        elif s.command == Command.CONFIRMED_SERVICE_ERROR:
            if (
                _api_value(s, "output_type", "outputType")
                == TranslatorOutputType.STANDARD_XML
            ):
                if tag == TranslatorTags.INITIATE_ERROR:
                    _api_value(
                        _api_value(s, "attribute_descriptor", "attributeDescriptor"),
                        "set_uint8",
                        "setUInt8",
                    )(1)
                else:
                    se = TranslatorStandardTags.get_service_error(str_[2:])
                    _api_value(
                        _api_value(s, "attribute_descriptor", "attributeDescriptor"),
                        "set_uint8",
                        "setUInt8",
                    )(se)
                    _api_value(
                        _api_value(s, "attribute_descriptor", "attributeDescriptor"),
                        "set_uint8",
                        "setUInt8",
                    )(TranslatorStandardTags.get_error(se, cls.get_value(node, s)))
            else:
                if tag != TranslatorTags.SERVICE_ERROR:
                    if (
                        _api_value(
                            s, "attribute_descriptor", "attributeDescriptor"
                        ).size
                        == 0
                    ):
                        _api_value(
                            _api_value(
                                s, "attribute_descriptor", "attributeDescriptor"
                            ),
                            "set_uint8",
                            "setUInt8",
                        )(
                            _api_value(s, "parse_short", "parseShort")(
                                cls.get_value(node, s)
                            )
                        )
                    else:
                        se = TranslatorSimpleTags.get_service_error(str_)
                        _api_value(
                            _api_value(
                                s, "attribute_descriptor", "attributeDescriptor"
                            ),
                            "set_uint8",
                            "setUInt8",
                        )(se)
                        _api_value(
                            _api_value(
                                s, "attribute_descriptor", "attributeDescriptor"
                            ),
                            "set_uint8",
                            "setUInt8",
                        )(TranslatorSimpleTags.get_error(se, cls.get_value(node, s)))
        else:
            if tag in (
                Command.GET_REQUEST << 8 | GetCommandType.NORMAL,
                Command.GET_REQUEST << 8 | GetCommandType.NEXT_DATA_BLOCK,
                Command.GET_REQUEST << 8 | GetCommandType.WITH_LIST,
                Command.SET_REQUEST << 8 | SetRequestType.NORMAL,
                Command.SET_REQUEST << 8 | SetRequestType.FIRST_DATA_BLOCK,
                Command.SET_REQUEST << 8 | SetRequestType.WITH_DATA_BLOCK,
                Command.SET_REQUEST << 8 | SetRequestType.WITH_LIST,
            ):
                _api_slot(s, "request_type", "requestType").value = tag & 0xF
            elif tag in (
                Command.GET_RESPONSE << 8 | GetCommandType.NORMAL,
                Command.GET_RESPONSE << 8 | GetCommandType.NEXT_DATA_BLOCK,
                Command.GET_RESPONSE << 8 | GetCommandType.WITH_LIST,
                Command.SET_RESPONSE << 8 | SetResponseType.NORMAL,
                Command.SET_RESPONSE << 8 | SetResponseType.DATA_BLOCK,
                Command.SET_RESPONSE << 8 | SetResponseType.LAST_DATA_BLOCK,
                Command.SET_RESPONSE << 8 | SetResponseType.WITH_LIST,
                Command.SET_RESPONSE << 8 | SetResponseType.LAST_DATA_BLOCK_WITH_LIST,
            ):
                _api_slot(s, "request_type", "requestType").value = tag & 0xF
            elif (
                tag == Command.READ_RESPONSE << 8 | SingleReadResponse.DATA_BLOCK_RESULT
            ):
                s.count = s.count + 1
                _api_slot(s, "request_type", "requestType").value = tag & 0xF
            elif (
                tag
                == Command.READ_REQUEST << 8
                | VariableAccessSpecification.PARAMETERISED_ACCESS
            ):
                _api_slot(s, "request_type", "requestType").value = (
                    VariableAccessSpecification.PARAMETERISED_ACCESS
                )
            elif (
                tag
                == Command.READ_REQUEST << 8
                | VariableAccessSpecification.BLOCK_NUMBER_ACCESS
            ):
                _api_slot(s, "request_type", "requestType").value = (
                    VariableAccessSpecification.BLOCK_NUMBER_ACCESS
                )
                s.count = s.count + 1
            elif tag == Command.METHOD_REQUEST << 8 | ActionRequestType.NORMAL:
                _api_slot(s, "request_type", "requestType").value = tag & 0xF
            elif tag == Command.METHOD_REQUEST << 8 | ActionRequestType.NEXT_BLOCK:
                _api_slot(s, "request_type", "requestType").value = tag & 0xF
            elif tag == Command.METHOD_REQUEST << 8 | ActionRequestType.WITH_LIST:
                _api_slot(s, "request_type", "requestType").value = tag & 0xF
            elif tag == Command.METHOD_RESPONSE << 8 | ActionResponseType.NORMAL:
                _api_slot(s, "request_type", "requestType").value = tag & 0xF
            elif tag in (
                Command.READ_RESPONSE << 8 | SingleReadResponse.DATA,
                TranslatorTags.DATA,
            ):
                if s.command in (
                    Command.READ_REQUEST,
                    Command.READ_RESPONSE,
                    Command.GET_REQUEST,
                ):
                    s.count = s.count + 1
                    _api_slot(s, "request_type", "requestType").value = 0
                elif s.command in (Command.GET_RESPONSE, Command.METHOD_RESPONSE):
                    _api_value(s.data, "set_uint8", "setUInt8")(0)
            elif tag == TranslatorTags.SUCCESS:
                s.count = s.count + 1
                _api_value(
                    _api_value(s, "attribute_descriptor", "attributeDescriptor"),
                    "set_uint8",
                    "setUInt8",
                )(ErrorCode.OK)
            elif tag == TranslatorTags.DATA_ACCESS_ERROR:
                s.count = s.count + 1
                _api_value(
                    _api_value(s, "attribute_descriptor", "attributeDescriptor"),
                    "set_uint8",
                    "setUInt8",
                )(1)
                _api_value(
                    _api_value(s, "attribute_descriptor", "attributeDescriptor"),
                    "set_uint8",
                    "setUInt8",
                )(
                    cls.value_of_error_code(
                        _api_value(s, "output_type", "outputType"),
                        cls.get_value(node, s),
                    )
                )
            elif tag == TranslatorTags.LIST_OF_VARIABLE_ACCESS_SPECIFICATION:
                if s.command == Command.WRITE_REQUEST:
                    _GXCommon.set_object_count(cls.get_node_count(node), s.data)
            elif tag == TranslatorTags.VARIABLE_ACCESS_SPECIFICATION:
                pass
            elif tag == TranslatorTags.LIST_OF_DATA:
                if s.command == Command.ACCESS_RESPONSE and not s.data:
                    _api_value(s.data, "set_uint8", "setUInt8")(0)
                if (
                    _api_value(s, "output_type", "outputType")
                    == TranslatorOutputType.SIMPLE_XML
                    or s.command != Command.WRITE_REQUEST
                ):
                    _GXCommon.set_object_count(cls.get_node_count(node), s.data)
            elif tag in (
                Command.ACCESS_RESPONSE << 8 | AccessServiceCommandType.GET,
                Command.ACCESS_RESPONSE << 8 | AccessServiceCommandType.SET,
                Command.ACCESS_RESPONSE << 8 | AccessServiceCommandType.ACTION,
            ):
                _api_slot(s, "request_type", "requestType").value = tag & 0xF
            elif tag == TranslatorTags.DATE_TIME:
                preData = cls.update_date_time(node, s, preData)
                if preData is None and s.command == Command.GENERAL_CIPHERING:
                    _api_value(s.data, "set_uint8", "setUInt8")(0)
            elif tag == TranslatorTags.CURRENT_TIME:
                if (
                    _api_value(s, "output_type", "outputType")
                    == TranslatorOutputType.SIMPLE_XML
                ):
                    cls.update_date_time(node, s, preData)
                else:
                    str_ = cls.get_value(node, s)
                    _api_value(s, "set_time", "setTime")(
                        GXDateTime(_GXCommon.get_generalized_time(str_))
                    )
            elif tag == TranslatorTags.TIME:
                preData = cls.update_date_time(node, s, preData)
            elif tag == TranslatorTags.INVOKE_ID:
                value = _api_value(s, "parse_short", "parseShort")(
                    cls.get_value(node, s)
                )
                _api_value(s.settings, "update_invoke_id", "updateInvokeId")(value)
            elif tag == TranslatorTags.LONG_INVOKE_ID:
                value = _api_value(s, "parse_long", "parseLong")(cls.get_value(node, s))
                if (value & 0x80000000) != 0:
                    s.settings.priority = Priority.HIGH
                else:
                    s.settings.priority = Priority.NORMAL
                if (value & 0x40000000) != 0:
                    _api_slot(s.settings, "service_class", "serviceClass").value = (
                        ServiceClass.CONFIRMED
                    )
                else:
                    _api_slot(s.settings, "service_class", "serviceClass").value = (
                        ServiceClass.UN_CONFIRMED
                    )
                _api_slot(s.settings, "long_invoke_id", "longInvokeID").value = (
                    value & 0xFFFFFFF
                )
            elif tag == 0x88:
                # ResponderACSERequirement
                pass
            elif tag == 0x80:
                _api_slot(s.settings, "server_to_client_challenge", "stoCChallenge").value = (
                    GXByteBuffer.hex_to_bytes(cls.get_value(node, s))
                )
            elif tag == TranslatorTags.ATTRIBUTE_DESCRIPTOR:
                pass
            elif tag == TranslatorTags.CLASS_ID:
                _api_value(
                    _api_value(s, "attribute_descriptor", "attributeDescriptor"),
                    "set_uint16",
                    "setUInt16",
                )(_api_value(s, "parse_int", "parseInt")(cls.get_value(node, s)))
            elif tag == TranslatorTags.INSTANCE_ID:
                _api_value(s, "attribute_descriptor", "attributeDescriptor").set(
                    GXByteBuffer.hex_to_bytes(cls.get_value(node, s))
                )
            elif tag == TranslatorTags.ATTRIBUTE_ID:
                _api_value(
                    _api_value(s, "attribute_descriptor", "attributeDescriptor"),
                    "set_uint8",
                    "setUInt8",
                )(_api_value(s, "parse_short", "parseShort")(cls.get_value(node, s)))
                if s.command not in (
                    Command.ACCESS_REQUEST,
                    Command.EVENT_NOTIFICATION,
                ):
                    _api_value(
                        _api_value(s, "attribute_descriptor", "attributeDescriptor"),
                        "set_uint8",
                        "setUInt8",
                    )(0)
            elif tag == TranslatorTags.METHOD_INVOCATION_PARAMETERS:
                _api_value(
                    _api_value(s, "attribute_descriptor", "attributeDescriptor"),
                    "set_uint8",
                    "setUInt8",
                )(
                    1,
                    len(_api_value(s, "attribute_descriptor", "attributeDescriptor"))
                    - 1,
                )
            elif tag == TranslatorTags.SELECTOR:
                _api_value(s, "attribute_descriptor", "attributeDescriptor").set(
                    GXByteBuffer.hex_to_bytes(cls.get_value(node, s))
                )
            elif tag == TranslatorTags.PARAMETER:
                pass
            elif tag == TranslatorTags.LAST_BLOCK:
                _api_value(s.data, "set_uint8", "setUInt8")(
                    _api_value(s, "parse_short", "parseShort")(cls.get_value(node, s))
                )
            elif tag == TranslatorTags.BLOCK_NUMBER:
                if s.command in (
                    Command.GET_REQUEST,
                    Command.GET_RESPONSE,
                    Command.SET_REQUEST,
                    Command.SET_RESPONSE,
                    Command.METHOD_REQUEST,
                    Command.METHOD_RESPONSE,
                ):
                    _api_value(s.data, "set_uint32", "setUInt32")(
                        _api_value(s, "parse_long", "parseLong")(cls.get_value(node, s))
                    )
                else:
                    _api_value(s.data, "set_uint16", "setUInt16")(
                        _api_value(s, "parse_int", "parseInt")(cls.get_value(node, s))
                    )
            elif tag == TranslatorTags.RAW_DATA:
                if s.command == Command.GET_RESPONSE:
                    _api_value(s.data, "set_uint8", "setUInt8")(0)
                tmp = GXByteBuffer.hex_to_bytes(cls.get_value(node, s))
                _GXCommon.set_object_count(len(tmp), s.data)
                s.data.set(tmp)
            elif tag == TranslatorTags.METHOD_DESCRIPTOR:
                pass
            elif tag == TranslatorTags.METHOD_ID:
                _api_value(
                    _api_value(s, "attribute_descriptor", "attributeDescriptor"),
                    "set_uint8",
                    "setUInt8",
                )(_api_value(s, "parse_short", "parseShort")(cls.get_value(node, s)))
                _api_value(
                    _api_value(s, "attribute_descriptor", "attributeDescriptor"),
                    "set_uint8",
                    "setUInt8",
                )(0)
            elif tag in (
                TranslatorTags.RESULT,
                TranslatorGeneralTags.ASSOCIATION_RESULT,
            ):
                if (
                    s.command == Command.GET_REQUEST
                    or _api_value(s, "request_type", "requestType") == 3
                ):
                    _GXCommon.set_object_count(
                        len(node),
                        _api_value(s, "attribute_descriptor", "attributeDescriptor"),
                    )
                elif s.command in (Command.METHOD_RESPONSE, Command.SET_RESPONSE):
                    str_ = cls.get_value(node, s)
                    if str_:
                        _api_value(
                            _api_value(
                                s, "attribute_descriptor", "attributeDescriptor"
                            ),
                            "set_uint8",
                            "setUInt8",
                        )(
                            cls.value_of_error_code(
                                _api_value(s, "output_type", "outputType"), str_
                            )
                        )
                elif s.command == Command.ACCESS_RESPONSE:
                    str_ = cls.get_value(node, s)
                    if str_:
                        _api_value(s.data, "set_uint8", "setUInt8")(
                            cls.value_of_error_code(
                                _api_value(s, "output_type", "outputType"), str_
                            )
                        )
            elif tag == TranslatorTags.REASON:
                if s.command == Command.RELEASE_REQUEST:
                    if (
                        _api_value(s, "output_type", "outputType")
                        == TranslatorOutputType.SIMPLE_XML
                    ):
                        s.reason = int(
                            TranslatorSimpleTags.value_of_release_request_reason(
                                cls.get_value(node, s)
                            )
                        )
                    else:
                        s.reason = int(
                            TranslatorStandardTags.value_of_release_request_reason(
                                cls.get_value(node, s)
                            )
                        )
                else:
                    if (
                        _api_value(s, "output_type", "outputType")
                        == TranslatorOutputType.SIMPLE_XML
                    ):
                        s.reason = int(
                            TranslatorSimpleTags.value_of_release_response_reason(
                                cls.get_value(node, s)
                            )
                        )
                    else:
                        s.reason = int(
                            TranslatorStandardTags.value_of_release_response_reason(
                                cls.get_value(node, s)
                            )
                        )
            elif tag == TranslatorTags.RETURN_PARAMETERS:
                _api_value(
                    _api_value(s, "attribute_descriptor", "attributeDescriptor"),
                    "set_uint8",
                    "setUInt8",
                )(1)
            elif tag == TranslatorTags.ACCESS_SELECTION:
                _api_value(
                    _api_value(s, "attribute_descriptor", "attributeDescriptor"),
                    "set_uint8",
                    "setUInt8",
                )(
                    1,
                    _api_value(s, "attribute_descriptor", "attributeDescriptor").size
                    - 1,
                )
            elif tag == TranslatorTags.VALUE:
                pass
            elif tag == TranslatorTags.SERVICE:
                if (
                    _api_value(s, "attribute_descriptor", "attributeDescriptor").size
                    == 0
                ):
                    _api_value(
                        _api_value(s, "attribute_descriptor", "attributeDescriptor"),
                        "set_uint8",
                        "setUInt8",
                    )(
                        _api_value(s, "parse_short", "parseShort")(
                            cls.get_value(node, s)
                        )
                    )
                else:
                    _api_value(
                        _api_value(s, "attribute_descriptor", "attributeDescriptor"),
                        "set_uint8",
                        "setUInt8",
                    )(ServiceError.SERVICE)
                    _api_value(
                        _api_value(s, "attribute_descriptor", "attributeDescriptor"),
                        "set_uint8",
                        "setUInt8",
                    )(Service.valueof_string(cls.get_value(node, s)).value)
            elif tag == TranslatorTags.ACCESS_SELECTOR:
                _api_value(s.data, "set_uint8", "setUInt8")(
                    _api_value(s, "parse_short", "parseShort")(cls.get_value(node, s))
                )
            elif tag == TranslatorTags.ACCESS_PARAMETERS:
                pass
            elif tag == TranslatorTags.ATTRIBUTE_DESCRIPTOR_LIST:
                _GXCommon.set_object_count(
                    cls.get_node_count(node),
                    _api_value(s, "attribute_descriptor", "attributeDescriptor"),
                )
            elif tag in (
                TranslatorTags.ATTRIBUTE_DESCRIPTOR_WITH_SELECTION,
                Command.ACCESS_REQUEST << 8 | AccessServiceCommandType.GET,
                Command.ACCESS_REQUEST << 8 | AccessServiceCommandType.SET,
                Command.ACCESS_REQUEST << 8 | AccessServiceCommandType.ACTION,
            ):
                if s.command != Command.SET_REQUEST:
                    _api_value(
                        _api_value(s, "attribute_descriptor", "attributeDescriptor"),
                        "set_uint8",
                        "setUInt8",
                    )(tag & 0xFF)
            elif tag in (
                Command.READ_REQUEST << 8 | VariableAccessSpecification.VARIABLE_NAME,
                Command.WRITE_REQUEST << 8 | VariableAccessSpecification.VARIABLE_NAME,
                Command.WRITE_REQUEST << 8 | SingleReadResponse.DATA,
            ):
                if s.command not in (Command.ACCESS_REQUEST, Command.ACCESS_RESPONSE):
                    if not (
                        _api_value(s, "output_type", "outputType")
                        == TranslatorOutputType.STANDARD_XML
                        and tag
                        == (Command.WRITE_REQUEST << 8 | SingleReadResponse.DATA)
                    ):
                        if _api_value(s, "request_type", "requestType") == 0xFF:
                            _api_value(
                                _api_value(
                                    s, "attribute_descriptor", "attributeDescriptor"
                                ),
                                "set_uint8",
                                "setUInt8",
                            )(VariableAccessSpecification.VARIABLE_NAME)
                        else:
                            _api_value(
                                _api_value(
                                    s, "attribute_descriptor", "attributeDescriptor"
                                ),
                                "set_uint8",
                                "setUInt8",
                            )(_api_value(s, "request_type", "requestType"))
                            _api_slot(s, "request_type", "requestType").value = 0xFF
                        s.count = s.count + 1
                    elif s.command != Command.INFORMATION_REPORT:
                        _api_value(
                            _api_value(
                                s, "attribute_descriptor", "attributeDescriptor"
                            ),
                            "set_uint8",
                            "setUInt8",
                        )(s.count)
                    if (
                        _api_value(s, "output_type", "outputType")
                        == TranslatorOutputType.SIMPLE_XML
                    ):
                        _api_value(
                            _api_value(
                                s, "attribute_descriptor", "attributeDescriptor"
                            ),
                            "set_uint16",
                            "setUInt16",
                        )(int(cls.get_value(node, s), 16))
                    else:
                        str_ = cls.get_value(node, s)
                        if str_:
                            _api_value(
                                _api_value(
                                    s, "attribute_descriptor", "attributeDescriptor"
                                ),
                                "set_uint16",
                                "setUInt16",
                            )(int(str_))
            elif tag == TranslatorTags.CHOICE:
                pass
            elif (
                tag == Command.READ_RESPONSE << 8 | SingleReadResponse.DATA_ACCESS_ERROR
            ):
                err = cls.value_of_error_code(
                    _api_value(s, "output_type", "outputType"), cls.get_value(node, s)
                )
                s.count = s.count + 1
                _api_value(s.data, "set_uint8", "setUInt8")(1)
                _api_value(s.data, "set_uint8", "setUInt8")(err)
            elif tag == TranslatorTags.NOTIFICATION_BODY:
                pass
            elif tag == TranslatorTags.DATA_VALUE:
                pass
            elif tag == TranslatorTags.ACCESS_REQUEST_BODY:
                pass
            elif tag == TranslatorTags.LIST_OF_ACCESS_REQUEST_SPECIFICATION:
                _api_value(
                    _api_value(s, "attribute_descriptor", "attributeDescriptor"),
                    "set_uint8",
                    "setUInt8",
                )(cls.get_node_count(node))
            elif tag == TranslatorTags.ACCESS_REQUEST_SPECIFICATION:
                pass
            elif tag == TranslatorTags.ACCESS_REQUEST_LIST_OF_DATA:
                _api_value(
                    _api_value(s, "attribute_descriptor", "attributeDescriptor"),
                    "set_uint8",
                    "setUInt8",
                )(cls.get_node_count(node))
            elif tag == TranslatorTags.ACCESS_RESPONSE_BODY:
                pass
            elif tag == TranslatorTags.LIST_OF_ACCESS_RESPONSE_SPECIFICATION:
                _api_value(s.data, "set_uint8", "setUInt8")(cls.get_node_count(node))
            elif tag == TranslatorTags.ACCESS_RESPONSE_SPECIFICATION:
                pass
            elif tag == TranslatorTags.ACCESS_RESPONSE_LIST_OF_DATA:
                _api_value(s.data, "set_uint8", "setUInt8")(0)
                _api_value(s.data, "set_uint8", "setUInt8")(cls.get_node_count(node))
            elif tag == TranslatorTags.SINGLE_RESPONSE:
                pass
            elif tag == TranslatorTags.SYSTEM_TITLE:
                tmp = GXByteBuffer.hex_to_bytes(cls.get_value(node, s))
                _api_slot(
                    s.settings, "source_system_title", "sourceSystemTitle"
                ).value = tmp
            elif tag == TranslatorTags.CIPHERED_SERVICE:
                if len(node) == 0:
                    s.data.set_hex_string(cls.get_value(node, s))
            elif tag == Command.GLO_INITIATE_REQUEST:
                tmp = GXByteBuffer.hex_to_bytes(cls.get_value(node, s))
                if s.command == Command.GENERAL_CIPHERING:
                    _GXCommon.set_object_count(len(tmp), s.data)
                elif s.command == Command.RELEASE_REQUEST:
                    _api_value(s.data, "set_uint8", "setUInt8")(0xBE)
                    _GXCommon.set_object_count(4 + len(tmp), s.data)
                    _api_value(s.data, "set_uint8", "setUInt8")(4)
                    _GXCommon.set_object_count(2 + len(tmp), s.data)
                    _api_value(s.data, "set_uint8", "setUInt8")(0x21)
                    _GXCommon.set_object_count(len(tmp), s.data)
                s.data.set(tmp)
            elif tag == TranslatorTags.DATA_BLOCK:
                pass
            elif tag == TranslatorGeneralTags.USER_INFORMATION:
                tmp = GXByteBuffer.hex_to_bytes(cls.get_value(node, s))
                _api_value(s.data, "set_uint8", "setUInt8")(0xBE)
                _api_value(s.data, "set_uint8", "setUInt8")(len(tmp))
                _api_value(s.data, "set_uint8", "setUInt8")(0x4)
                _api_value(s.data, "set_uint8", "setUInt8")()
                s.data.set(tmp)
            elif tag == TranslatorTags.TRANSACTION_ID:
                tmp = GXByteBuffer.hex_to_bytes(cls.get_value(node, s))
                _GXCommon.set_object_count(len(tmp), s.data)
                s.data.set(tmp)
            elif tag == TranslatorTags.ORIGINATOR_SYSTEM_TITLE:
                pass
            elif tag == TranslatorTags.RECIPIENT_SYSTEM_TITLE:
                pass
            elif tag == TranslatorTags.OTHER_INFORMATION:
                pass
            elif tag == TranslatorTags.KEY_CIPHERED_DATA:
                tmp = GXByteBuffer.hex_to_bytes(cls.get_value(node, s))
                _GXCommon.set_object_count(len(tmp), s.data)
                s.data.set(tmp)
            elif tag == TranslatorTags.CIPHERED_CONTENT:
                tmp = GXByteBuffer.hex_to_bytes(cls.get_value(node, s))
                _GXCommon.set_object_count(len(tmp), s.data)
                s.data.set(tmp)
            elif tag == TranslatorTags.KEY_INFO:
                _api_value(s.data, "set_uint8", "setUInt8")(1)
            elif tag == TranslatorTags.AGREED_KEY:
                _api_value(s.data, "set_uint8", "setUInt8")(2)
            elif tag == TranslatorTags.KEY_PARAMETERS:
                _api_value(s.data, "set_uint8", "setUInt8")(1)
                _api_value(s.data, "set_uint8", "setUInt8")(int(cls.get_value(node, s)))
            elif tag == TranslatorTags.ATTRIBUTE_VALUE:
                pass
            elif tag == TranslatorTags.MAX_INFO_TX:
                value = int(cls.get_value(node, s))
                if (
                    s.command == Command.SNRM
                    and not _api_value(s.settings, "is_server", "isServer")
                ) or (
                    s.command == Command.UA
                    and _api_value(s.settings, "is_server", "isServer")
                ):
                    s.settings.hdlc.setMaxInfoRX(int(value))
                _api_value(s.data, "set_uint8", "setUInt8")(_HDLCInfo.MAX_INFO_RX)
                _api_value(s.data, "set_uint8", "setUInt8")(1)
                _api_value(s.data, "set_uint8", "setUInt8")(int(value))
            elif tag == TranslatorTags.MAX_INFO_RX:
                value = int(cls.get_value(node, s))
                if (
                    s.command == Command.SNRM
                    and not _api_value(s.settings, "is_server", "isServer")
                ) or (
                    s.command == Command.UA
                    and _api_value(s.settings, "is_server", "isServer")
                ):
                    s.settings.hdlc.setMaxInfoTX(int(value))
                _api_value(s.data, "set_uint8", "setUInt8")(_HDLCInfo.MAX_INFO_TX)
                _api_value(s.data, "set_uint8", "setUInt8")(1)
                _api_value(s.data, "set_uint8", "setUInt8")(int(value))
            elif tag == TranslatorTags.WINDOW_SIZE_TX:
                value = int(cls.get_value(node, s))
                if (
                    s.command == Command.SNRM
                    and not _api_value(s.settings, "is_server", "isServer")
                ) or (
                    s.command == Command.UA
                    and _api_value(s.settings, "is_server", "isServer")
                ):
                    s.settings.hdlc.setWindowSizeRX(int(value))
                _api_value(s.data, "set_uint8", "setUInt8")(
                    int(_HDLCInfo.WINDOW_SIZE_RX)
                )
                _api_value(s.data, "set_uint8", "setUInt8")(4)
                _api_value(s.data, "set_uint32", "setUInt32")(value)
            elif tag == TranslatorTags.WINDOW_SIZE_RX:
                value = int(cls.get_value(node, s))
                if (
                    s.command == Command.SNRM
                    and not _api_value(s.settings, "is_server", "isServer")
                ) or (
                    s.command == Command.UA
                    and _api_value(s.settings, "is_server", "isServer")
                ):
                    s.settings.hdlc.setWindowSizeTX(int(value))
                _api_value(s.data, "set_uint8", "setUInt8")(_HDLCInfo.WINDOW_SIZE_TX)
                _api_value(s.data, "set_uint8", "setUInt8")(4)
                _api_value(s.data, "set_uint32", "setUInt32")(value)
            elif tag == Command.INITIATE_REQUEST:
                pass
            elif tag == TranslatorTags.VALUE_LIST:
                _GXCommon.set_object_count(cls.get_node_count(node), s.data)
            elif tag == TranslatorTags.DATA_ACCESS_RESULT:
                _api_value(s.data, "set_uint8", "setUInt8")(
                    cls.value_of_error_code(
                        _api_value(s, "output_type", "outputType"),
                        cls.get_value(node, s),
                    )
                )
            elif tag == TranslatorTags.WRITE_DATA_BLOCK_ACCESS:
                pass
            elif tag == TranslatorTags.FRAME_TYPE:
                pass
            elif tag == TranslatorTags.BLOCK_CONTROL:
                _api_value(
                    _api_value(s, "attribute_descriptor", "attributeDescriptor"),
                    "set_uint8",
                    "setUInt8",
                )(_api_value(s, "parse_short", "parseShort")(cls.get_value(node, s)))
            elif tag == TranslatorTags.BLOCK_NUMBER_ACK:
                _api_value(
                    _api_value(s, "attribute_descriptor", "attributeDescriptor"),
                    "set_uint16",
                    "setUInt16",
                )(_api_value(s, "parse_short", "parseShort")(cls.get_value(node, s)))
            elif tag == TranslatorTags.BLOCK_DATA:
                s.data.set(GXByteBuffer.hex_to_bytes(cls.get_value(node, s)))
            elif tag == TranslatorTags.CONTENTS_DESCRIPTION:
                cls.get_node_types(s, node)
                return
            elif tag == TranslatorTags.ARRAY_CONTENTS:
                if (
                    _api_value(s, "output_type", "outputType")
                    == TranslatorOutputType.SIMPLE_XML
                ):
                    cls.get_node_values(s, node)
                else:
                    tmp = GXByteBuffer.hex_to_bytes(cls.get_value(node, s))
                    _GXCommon.set_object_count(len(tmp), s.data)
                    s.data.set(tmp)
            elif tag == TranslatorTags.NETWORK_ID:
                _api_value(s, "set_network_id", "setNetworkId")(
                    _api_value(s, "parse_short", "parseShort")(cls.get_value(node, s))
                )
            elif tag == TranslatorTags.PHYSICAL_DEVICE_ADDRESS:
                _api_value(
                    s, "set_physical_device_address", "setPhysicalDeviceAddress"
                )(GXByteBuffer.hex_to_bytes(cls.get_value(node, s)))
                s.command = Command.NONE
            elif tag == TranslatorTags.STATE_ERROR:
                if (
                    _api_value(s, "output_type", "outputType")
                    == TranslatorOutputType.SIMPLE_XML
                ):
                    _api_value(
                        _api_value(s, "attribute_descriptor", "attributeDescriptor"),
                        "set_uint8",
                        "setUInt8",
                    )(TranslatorSimpleTags.valueof_state_error(cls.get_value(node, s)))
                else:
                    _api_value(
                        _api_value(s, "attribute_descriptor", "attributeDescriptor"),
                        "set_uint8",
                        "setUInt8",
                    )(
                        TranslatorStandardTags.valueof_state_error(
                            cls.get_value(node, s)
                        )
                    )
            elif tag == TranslatorTags.SERVICE_ERROR:
                if (
                    _api_value(s, "output_type", "outputType")
                    == TranslatorOutputType.SIMPLE_XML
                ):
                    _api_value(
                        _api_value(s, "attribute_descriptor", "attributeDescriptor"),
                        "set_uint8",
                        "setUInt8",
                    )(
                        TranslatorSimpleTags.value_of_exception_service_error(
                            cls.get_value(node, s)
                        )
                    )
                else:
                    _api_value(
                        _api_value(s, "attribute_descriptor", "attributeDescriptor"),
                        "set_uint8",
                        "setUInt8",
                    )(
                        TranslatorStandardTags.value_of_exception_service_error(
                            cls.get_value(node, s)
                        )
                    )
            else:
                raise ValueError("Invalid node: " + node.tag)
        cnt = 0
        for node2 in node:
            cls.read_node(node2, s)
            cnt += 1
        if preData:
            _GXCommon.set_object_count(cnt, preData)
            preData.set(s.data)
            s.data.size = 0
            s.data.set(preData)

    readNode = _deprecated_method(read_node, "readNode", "read_node")

    @classmethod
    @_canonical_api("getNodeValues", "get_node_values", "class", {}, "method")
    def get_node_values(cls, s, node):
        """Return the current node values value."""
        cnt = 1
        offset = 2
        if (
            DataType(_api_value(s.data, "get_uint8", "getUInt8")(2))
            == DataType.STRUCTURE
        ):
            cnt = _api_value(s.data, "get_uint8", "getUInt8")(3)
            offset = 4
        types = bytearray(cnt)
        pos = 0
        while pos != cnt:
            types[pos] = DataType(
                _api_value(s.data, "get_uint8", "getUInt8")(offset + pos)
            )
            pos += 1
        tmp = GXByteBuffer()
        tmp2 = GXByteBuffer()
        row = 0
        while row != node.getChildNodes().getLength():
            str_ = node.getChildNodes().item(row).getNodeValue()
            for r in str_.split("\n"):
                if r.strip() and not r == "\r":
                    col = 0
                    for it in r.strip().split(";"):
                        tmp.clear()
                        _GXCommon.set_data(
                            None,
                            tmp,
                            types[len(types)],
                            GXDLMSConverter.change_type(it, types[len(types)]),
                        )
                        if len(tmp) == 1:
                            _api_value(s.data, "set_uint8", "setUInt8")(0)
                        else:
                            tmp2.set(
                                _api_value(tmp, "sub_array", "subArray")(
                                    1, len(tmp) - 1
                                )
                            )
                        col += 1
            row += 1
        _GXCommon.set_object_count(len(tmp2), s.data)
        s.data.set(tmp2)

    getNodeValues = _deprecated_method(
        get_node_values, "getNodeValues", "get_node_values"
    )

    @classmethod
    @_canonical_api("getNodeTypes", "get_node_types", "class", {}, "method")
    def get_node_types(cls, s, node):
        """Return the current node types value."""
        len1 = cls.get_node_count(node)
        if len1 > 1:
            _api_value(s.data, "set_uint8", "setUInt8")(DataType.STRUCTURE)
            _GXCommon.set_object_count(len, s.data)
        for node2 in node:
            if (
                _api_value(s, "output_type", "outputType")
                == TranslatorOutputType.SIMPLE_XML
            ):
                str_ = node2.tag.lower()
            else:
                str_ = node2.tag
            tag = s.tags.get(str_)
            _api_value(s.data, "set_uint8", "setUInt8")(
                tag - _GXCommon.DATA_TYPE_OFFSET
            )

    getNodeTypes = _deprecated_method(get_node_types, "getNodeTypes", "get_node_types")

    @classmethod
    @_canonical_api(
        "updateDateTime", "update_date_time", "class", {"preData": "pre_data"}, "method"
    )
    def update_date_time(cls, node, s, pre_data):
        """Execute the update date time operation using the supplied protocol state."""
        bb = pre_data
        if _api_value(s, "request_type", "requestType") != 0xFF:
            bb = cls.update_data_type(
                node, s, DataType.DATETIME + _GXCommon.DATA_TYPE_OFFSET
            )
        else:
            dt = DataType.DATETIME
            tmp = GXByteBuffer.hex_to_bytes(cls.get_value(node, s))
            if tmp:
                if len(tmp) == 5:
                    dt = DataType.DATE
                elif len(tmp) == 4:
                    dt = DataType.TIME
                _api_value(s, "set_time", "setTime")(
                    _GXCommon.change_type(None, tmp, dt)
                )
        return bb

    updateDateTime = _deprecated_method(
        update_date_time, "updateDateTime", "update_date_time"
    )

    _INTEGER_TYPES = {
        DataType.INT8: (8, True),
        DataType.INT16: (16, True),
        DataType.INT32: (32, True),
        DataType.INT64: (64, True),
        DataType.UINT8: (8, False),
        DataType.UINT16: (16, False),
        DataType.UINT32: (32, False),
        DataType.UINT64: (64, False),
        DataType.ENUM: (8, False),
        DataType.BCD: (8, False),
    }

    @classmethod
    @_canonical_api("updateDataType", "update_data_type", "class", {}, "method")
    def update_data_type(cls, node, s, tag):
        # pylint: disable=bad-option-value,redefined-variable-type
        """Execute the update data type operation using the supplied protocol state."""
        preData = None
        v = cls.get_value(node, s)
        if s.template or v == "*":
            s.template = True
            return preData
        dt = DataType(tag - _GXCommon.DATA_TYPE_OFFSET)
        if dt in cls._INTEGER_TYPES:
            width, signed = cls._INTEGER_TYPES[dt]
            number = s.parse_long(v)
            if (
                signed
                and s.show_numerics_as_hex
                and 1 << (width - 1) <= number < 1 << width
            ):
                number -= 1 << width
            lower = -(1 << (width - 1)) if signed else 0
            upper = (1 << (width - (1 if signed else 0))) - 1
            if not lower <= number <= upper:
                raise ValueError("Numeric XML value exceeds its DLMS type")
            _GXCommon.set_data(None, s.data, dt, number)
            return None
        if DataType.DELTA_INT8 <= dt <= DataType.DELTA_UINT32:
            width = (1, 2, 4)[(int(dt) - 28) % 3]
            signed = dt <= DataType.DELTA_INT32
            number = s.parse_long(v)
            if signed and s.show_numerics_as_hex and number >= 1 << (8 * width - 1):
                number -= 1 << (8 * width)
            raw = number.to_bytes(width, "big", signed=signed)
            s.data.set_uint8(dt)
            s.data.set(raw)
        elif dt == DataType.ARRAY:
            _api_value(s.data, "set_uint8", "setUInt8")(DataType.ARRAY)
            preData = GXByteBuffer(s.data)
            s.data.size = 0
        elif dt == DataType.BCD:
            _GXCommon.set_data(
                None,
                s.data,
                DataType.BCD,
                _api_value(s, "parse_short", "parseShort")(cls.get_value(node, s)),
            )
        elif dt == DataType.BITSTRING:
            _GXCommon.set_data(None, s.data, DataType.BITSTRING, cls.get_value(node, s))
        elif dt == DataType.BOOLEAN:
            value = cls.get_value(node, s)
            if value.lower() in ("true", "false"):
                value = value.lower() == "true"
            else:
                value = s.parse_short(value) != 0
            _GXCommon.set_data(
                None,
                s.data,
                DataType.BOOLEAN,
                value,
            )
        elif dt == DataType.DATE:
            raw = GXByteBuffer.hex_to_bytes(cls.get_value(node, s))
            if len(raw) != 5:
                raise ValueError("Invalid date length")
            s.data.set_uint8(DataType.DATE)
            s.data.set(raw)
        elif dt == DataType.DATETIME:
            tmp = GXByteBuffer.hex_to_bytes(cls.get_value(node, s))
            if len(tmp) == 5:
                dt = DataType.DATE
            elif len(tmp) == 4:
                dt = DataType.TIME
            if len(tmp) not in (4, 5, 12):
                raise ValueError("Invalid date-time length")
            s.data.set_uint8(dt)
            s.data.set(tmp)
        elif dt == DataType.ENUM:
            _GXCommon.set_data(
                None,
                s.data,
                DataType.ENUM,
                _api_value(s, "parse_short", "parseShort")(cls.get_value(node, s)),
            )
        elif dt == DataType.FLOAT32:
            cls.get_float32(node, s)
        elif dt == DataType.FLOAT64:
            cls.get_float64(node, s)
        elif dt == DataType.INT16:
            _GXCommon.set_data(
                None,
                s.data,
                DataType.INT16,
                _api_value(s, "parse_short", "parseShort")(cls.get_value(node, s)),
            )
        elif dt == DataType.INT32:
            _GXCommon.set_data(
                None,
                s.data,
                DataType.INT32,
                _api_value(s, "parse_int", "parseInt")(cls.get_value(node, s)),
            )
        elif dt == DataType.INT64:
            _GXCommon.set_data(
                None,
                s.data,
                DataType.INT64,
                _api_value(s, "parse_long", "parseLong")(cls.get_value(node, s)),
            )
        elif dt == DataType.INT8:
            _GXCommon.set_data(
                None,
                s.data,
                DataType.INT8,
                _api_value(s, "parse_short", "parseShort")(cls.get_value(node, s)),
            )
        elif dt == DataType.NONE:
            _GXCommon.set_data(None, s.data, DataType.NONE, None)
        elif dt == DataType.OCTET_STRING:
            cls.get_octet_string(node, s)
        elif dt == DataType.STRING:
            if _api_value(s, "show_string_as_hex", "showStringAsHex"):
                _GXCommon.set_data(
                    None,
                    s.data,
                    DataType.STRING,
                    GXByteBuffer.hex_to_bytes(cls.get_value(node, s)),
                )
            else:
                _GXCommon.set_data(
                    None, s.data, DataType.STRING, cls.get_value(node, s)
                )
        elif dt == DataType.STRING_UTF8:
            if _api_value(s, "show_string_as_hex", "showStringAsHex"):
                _GXCommon.set_data(
                    None,
                    s.data,
                    DataType.STRING_UTF8,
                    GXByteBuffer.hex_to_bytes(cls.get_value(node, s)),
                )
            else:
                _GXCommon.set_data(
                    None, s.data, DataType.STRING_UTF8, cls.get_value(node, s)
                )
        elif dt == DataType.STRUCTURE:
            _api_value(s.data, "set_uint8", "setUInt8")(DataType.STRUCTURE)
            preData = GXByteBuffer(s.data)
            s.data.size = 0
        elif dt == DataType.TIME:
            raw = GXByteBuffer.hex_to_bytes(cls.get_value(node, s))
            if len(raw) != 4:
                raise ValueError("Invalid time length")
            s.data.set_uint8(DataType.TIME)
            s.data.set(raw)
        elif dt == DataType.UINT16:
            _GXCommon.set_data(
                None,
                s.data,
                DataType.UINT16,
                _api_value(s, "parse_short", "parseShort")(cls.get_value(node, s)),
            )
        elif dt == DataType.UINT32:
            _GXCommon.set_data(
                None,
                s.data,
                DataType.UINT32,
                _api_value(s, "parse_long", "parseLong")(cls.get_value(node, s)),
            )
        elif dt == DataType.UINT64:
            _GXCommon.set_data(
                None,
                s.data,
                DataType.UINT64,
                _api_value(s, "parse_long", "parseLong")(cls.get_value(node, s)),
            )
        elif dt == DataType.UINT8:
            _GXCommon.set_data(
                None,
                s.data,
                DataType.UINT8,
                _api_value(s, "parse_short", "parseShort")(cls.get_value(node, s)),
            )
        elif dt == DataType.COMPACT_ARRAY:
            _api_value(s.data, "set_uint8", "setUInt8")(dt.value)
        else:
            raise ValueError("Invalid node: " + node.tag)
        return preData

    updateDataType = _deprecated_method(
        update_data_type, "updateDataType", "update_data_type"
    )

    @classmethod
    @_canonical_api("getOctetString", "get_octet_string", "class", {}, "method")
    def get_octet_string(cls, node, s):
        """Return the current octet string value."""
        bb = GXByteBuffer()
        _api_value(bb, "set_hex_string", "setHexString")(cls.get_value(node, s))
        _GXCommon.set_data(None, s.data, DataType.OCTET_STRING, bb.array())

    getOctetString = _deprecated_method(
        get_octet_string, "getOctetString", "get_octet_string"
    )

    @classmethod
    @_canonical_api("getFloat32", "get_float32", "class", {}, "method")
    def get_float32(cls, node, s):
        """Return the current float32 value."""
        bb = GXByteBuffer()
        _api_value(bb, "set_hex_string", "setHexString")(cls.get_value(node, s))
        _GXCommon.set_data(
            None, s.data, DataType.FLOAT32, _api_value(bb, "get_float", "getFloat")()
        )

    getFloat32 = _deprecated_method(get_float32, "getFloat32", "get_float32")

    @classmethod
    @_canonical_api("getFloat64", "get_float64", "class", {}, "method")
    def get_float64(cls, node, s):
        """Return the current float64 value."""
        bb = GXByteBuffer()
        _api_value(bb, "set_hex_string", "setHexString")(cls.get_value(node, s))
        _GXCommon.set_data(
            None, s.data, DataType.FLOAT64, _api_value(bb, "get_double", "getDouble")()
        )

    getFloat64 = _deprecated_method(get_float64, "getFloat64", "get_float64")

    @_canonical_api(
        "xmlToHexPdu", "xml_to_hex_pdu", "instance", {"addSpace": "add_space"}, "method"
    )
    def xml_to_hex_pdu(self, xml, add_space=False):
        """Execute the xml to hex pdu operation using the supplied protocol state."""
        return GXByteBuffer.hex(self.xml_to_pdu(xml, None), add_space)

    xmlToHexPdu = _deprecated_method(xml_to_hex_pdu, "xmlToHexPdu", "xml_to_hex_pdu")

    @_canonical_api("xmlToPdu", "xml_to_pdu", "instance", {}, "method")
    def xml_to_pdu(self, xml, settings=None):
        """Execute the xml to pdu operation using the supplied protocol state."""
        s = settings
        if s is None:
            s = GXDLMSXmlSettings(
                self.output_type, self.hex, self.show_string_as_hex, self.tags_by_name
            )

        tmp = self._parse_xml_fragment(xml)
        if tmp.tag == "{http://www.dlms.com/COSEMpdu}xDLMS-APDU":
            for it in tmp:
                tmp = it
                break
        if (
            tmp.tag.rsplit("}", 1)[-1].replace("-", "").lower()
            == "datanotificationconfirm"
        ):
            return self._xml_to_notification_confirm(tmp)
        gateway = tmp.tag.rsplit("}", 1)[-1].replace("-", "").lower()
        if gateway in ("gatewayrequest", "gatewayresponse"):
            if len(tmp) != 3:
                raise ValueError(
                    "A gateway requires network, address and application PDU"
                )
            names = [
                item.tag.rsplit("}", 1)[-1].replace("-", "").lower() for item in tmp
            ]
            if names[:2] != ["networkid", "physicaldeviceaddress"]:
                raise ValueError("Invalid gateway field order")
            network = int(self.get_value(tmp[0], s), 16 if self.hex else 10)
            if not 0 <= network <= 255:
                raise ValueError("Gateway network ID is outside the byte range")
            address = GXByteBuffer.hex_to_bytes(self.get_value(tmp[1], s))
            encoded = GXByteBuffer()
            encoded.set_uint8(
                Command.GATEWAY_REQUEST
                if gateway == "gatewayrequest"
                else Command.GATEWAY_RESPONSE
            )
            encoded.set_uint8(network)
            _GXCommon.set_object_count(len(address), encoded)
            encoded.set(address)
            encoded.set(self.xml_to_pdu(ET.tostring(tmp[2], encoding="unicode")))
            s.command = Command(encoded.get_uint8(0))
            return encoded
        if tmp.tag.rsplit("}", 1)[-1].replace("-", "").lower() in (
            "generalsigning",
            "generalciphering",
        ):
            return self._xml_to_protected_envelope(tmp)
        encoded = xml_to_pdu(self, tmp)
        if encoded is not None:
            s.command = Command(encoded.get_uint8(0))
            return encoded
        self.read_node(tmp, s)
        bb = GXByteBuffer()
        ln = None
        sn = None
        if s.command == Command.INITIATE_REQUEST:
            _GXAPDU.get_initiate_request(s.settings, bb)
        elif s.command == Command.INITIATE_RESPONSE:
            bb.set(_GXAPDU.get_user_information(s.settings, s.settings.cipher))
        elif s.command in (
            Command.READ_REQUEST,
            Command.WRITE_REQUEST,
            Command.READ_RESPONSE,
            Command.WRITE_RESPONSE,
        ):
            sn = GXDLMSSNParameters(
                s.settings,
                s.command,
                s.count,
                _api_value(s, "request_type", "requestType"),
                _api_value(s, "attribute_descriptor", "attributeDescriptor"),
                s.data,
            )
            GXDLMS.get_sn_pdu(sn, bb)
        elif s.command in (
            Command.GET_REQUEST,
            Command.GET_RESPONSE,
            Command.SET_REQUEST,
            Command.SET_RESPONSE,
            Command.METHOD_REQUEST,
            Command.METHOD_RESPONSE,
        ):
            if (
                s.command == Command.METHOD_RESPONSE
                and s.request_type == 1
                and s.attribute_descriptor.size == 1
            ):
                s.attribute_descriptor.set_uint8(0)
            ln = GXDLMSLNParameters(
                s.settings,
                0,
                s.command,
                _api_value(s, "request_type", "requestType"),
                _api_value(s, "attribute_descriptor", "attributeDescriptor"),
                s.data,
                0xFF,
            )
            GXDLMS.get_ln_pdu(ln, bb)
        elif s.command in (
            Command.GLO_GET_REQUEST,
            Command.GLO_GET_RESPONSE,
            Command.GLO_SET_REQUEST,
            Command.GLO_SET_RESPONSE,
            Command.GLO_METHOD_REQUEST,
            Command.GLO_METHOD_RESPONSE,
            Command.GLO_READ_REQUEST,
            Command.GLO_WRITE_REQUEST,
            Command.GLO_READ_RESPONSE,
            Command.GLO_WRITE_RESPONSE,
            Command.DED_GET_REQUEST,
            Command.DED_GET_RESPONSE,
            Command.DED_SET_REQUEST,
            Command.DED_SET_RESPONSE,
            Command.DED_METHOD_REQUEST,
            Command.DED_METHOD_RESPONSE,
        ):
            _api_value(bb, "set_uint8", "setUInt8")(s.command)
            _GXCommon.set_object_count(len(s.data), bb)
            bb.set(s.data)
        elif s.command == Command.UNACCEPTABLE_FRAME:
            pass
        elif s.command == Command.SNRM:
            s.settings.server = False
            if s.data:
                _api_value(bb, "set_uint8", "setUInt8")(0x81)
                _api_value(bb, "set_uint8", "setUInt8")(0x80)
                _api_value(bb, "set_uint8", "setUInt8")(len(s.data))
                bb.set(s.data)
                s.data.clear()
                s.data.set(bb)
                bb.clear()
            bb.set(GXDLMS.get_hdlc_frame(s.settings, int(Command.SNRM), s.data))
        elif s.command == Command.UA:
            if s.data:
                _api_value(bb, "set_uint8", "setUInt8")(0x81)
                _api_value(bb, "set_uint8", "setUInt8")(0x80)
                _api_value(bb, "set_uint8", "setUInt8")(len(s.data))
                bb.set(s.data)
                s.data.clear()
                s.data.set(bb)
                bb.clear()
            bb.set(GXDLMS.get_hdlc_frame(s.settings, s.command, s.data))
        elif s.command in (Command.AARQ, Command.GLO_INITIATE_REQUEST):
            _GXAPDU.generate_aarq(s.settings, s.settings.cipher, s.data, bb)
        elif s.command in (Command.AARE, Command.GLO_INITIATE_RESPONSE):
            _GXAPDU.generate_aare(
                s.settings,
                bb,
                s.result,
                s.diagnostic,
                s.settings.cipher,
                _api_value(s, "attribute_descriptor", "attributeDescriptor"),
                s.data,
            )
        elif s.command == Command.DISCONNECT_REQUEST:
            pass
        elif s.command == Command.RELEASE_REQUEST:
            _api_value(bb, "set_uint8", "setUInt8")(s.command)
            _api_value(bb, "set_uint8", "setUInt8")(3 + len(s.data))
            _api_value(bb, "set_uint8", "setUInt8")(BerType.CONTEXT)
            _api_value(bb, "set_uint8", "setUInt8")(1)
            _api_value(bb, "set_uint8", "setUInt8")(s.reason)
            if s.data.size == 0:
                _api_value(bb, "set_uint8", "setUInt8")(0)
            else:
                bb.set(s.data)
        elif s.command == Command.RELEASE_RESPONSE:
            _api_value(bb, "set_uint8", "setUInt8")(s.command)
            _api_value(bb, "set_uint8", "setUInt8")(3)
            _api_value(bb, "set_uint8", "setUInt8")(BerType.CONTEXT)
            _api_value(bb, "set_uint8", "setUInt8")(1)
            _api_value(bb, "set_uint8", "setUInt8")(s.reason)
        elif s.command in (Command.CONFIRMED_SERVICE_ERROR, Command.EXCEPTION_RESPONSE):
            _api_value(bb, "set_uint8", "setUInt8")(s.command)
            bb.set(_api_value(s, "attribute_descriptor", "attributeDescriptor"))
        elif s.command == Command.EXCEPTION_RESPONSE:
            pass
        elif s.command == Command.GENERAL_BLOCK_TRANSFER:
            ln = GXDLMSLNParameters(
                s.settings,
                0,
                s.command,
                _api_value(s, "request_type", "requestType"),
                _api_value(s, "attribute_descriptor", "attributeDescriptor"),
                s.data,
                0xFF,
                Command.NONE,
            )
            GXDLMS.get_ln_pdu(ln, bb)
        elif s.command == Command.ACCESS_REQUEST:
            ln = GXDLMSLNParameters(
                s.settings,
                0,
                s.command,
                _api_value(s, "request_type", "requestType"),
                _api_value(s, "attribute_descriptor", "attributeDescriptor"),
                s.data,
                0xFF,
            )
            GXDLMS.get_ln_pdu(ln, bb)
        elif s.command == Command.ACCESS_RESPONSE:
            ln = GXDLMSLNParameters(
                s.settings,
                0,
                s.command,
                _api_value(s, "request_type", "requestType"),
                _api_value(s, "attribute_descriptor", "attributeDescriptor"),
                s.data,
                0xFF,
            )
            GXDLMS.get_ln_pdu(ln, bb)
        elif s.command == Command.DATA_NOTIFICATION:
            ln = GXDLMSLNParameters(
                s.settings,
                0,
                s.command,
                _api_value(s, "request_type", "requestType"),
                _api_value(s, "attribute_descriptor", "attributeDescriptor"),
                s.data,
                0xFF,
            )
            ln.time = s.time
            GXDLMS.get_ln_pdu(ln, bb)
        elif s.command == Command.INFORMATION_REPORT:
            sn = GXDLMSSNParameters(
                s.settings,
                s.command,
                s.count,
                _api_value(s, "request_type", "requestType"),
                _api_value(s, "attribute_descriptor", "attributeDescriptor"),
                s.data,
            )
            sn.time = s.time
            GXDLMS.get_sn_pdu(sn, bb)
        elif s.command == Command.EVENT_NOTIFICATION:
            ln = GXDLMSLNParameters(
                s.settings,
                0,
                s.command,
                _api_value(s, "request_type", "requestType"),
                _api_value(s, "attribute_descriptor", "attributeDescriptor"),
                s.data,
                0xFF,
            )
            ln.time = s.time
            GXDLMS.get_ln_pdu(ln, bb)
        elif s.command in (
            Command.GENERAL_GLO_CIPHERING,
            Command.GENERAL_DED_CIPHERING,
        ):
            _api_value(bb, "set_uint8", "setUInt8")(s.command)
            _GXCommon.set_object_count(
                len(_api_value(s.settings, "source_system_title", "sourceSystemTitle")),
                bb,
            )
            bb.set(_api_value(s.settings, "source_system_title", "sourceSystemTitle"))
            _GXCommon.set_object_count(len(s.data), bb)
            bb.set(s.data)
        elif s.command == Command.GENERAL_CIPHERING:
            _api_value(bb, "set_uint8", "setUInt8")(s.command)
            bb.set(s.data)
        elif s.command == Command.GLO_EVENT_NOTIFICATION:
            pass
        else:
            raise ValueError("Invalid command.")
        if _api_value(s, "physical_device_address", "physicalDeviceAddress"):
            bb2 = GXByteBuffer()
            _api_value(bb2, "set_uint8", "setUInt8")(
                _api_value(s, "gw_command", "gwCommand")
            )
            _api_value(bb2, "set_uint8", "setUInt8")(
                _api_value(s, "network_id", "networkId")
            )
            _GXCommon.set_object_count(
                len(_api_value(s, "physical_device_address", "physicalDeviceAddress")),
                bb2,
            )
            bb2.set(_api_value(s, "physical_device_address", "physicalDeviceAddress"))
            bb2.set(bb)
            return bb2
        return bb

    xmlToPdu = _deprecated_method(xml_to_pdu, "xmlToPdu", "xml_to_pdu")

    @_canonical_api("dataToXml", "data_to_xml", "instance", {}, "method")
    def data_to_xml(self, data):
        """Decode one DLMS value from bytes, hexadecimal text or a byte buffer.

        A supplied buffer is advanced past the value. Remaining bytes are
        reported in an XML comment, matching the C# translator.
        """
        if not isinstance(data, GXByteBuffer):
            data = GXByteBuffer(data)
        di = _GXDataInfo()
        xml = GXDLMSTranslatorStructure(
            self.output_type,
            self.omit_xml_name_space,
            self.hex,
            self.show_string_as_hex,
            self.comments,
            self.tags,
        )
        di.xml = xml
        _GXCommon.get_data(None, data, di)
        result = str(di.xml)
        if data.position != data.size:
            result += "<!--\r\nExtra data:\r\n" + data.remaining_hex_string(True)
            result += "\r\n-->"
        return result

    dataToXml = _deprecated_method(data_to_xml, "dataToXml", "data_to_xml")

    def __getAllDataNodes(self, nodes, s):
        """Append each element once, preserving container and sibling order."""
        for node in nodes:
            name = node.tag.rsplit("}", 1)[-1]
            if s.output_type == TranslatorOutputType.SIMPLE_XML:
                name = name.lower()
            tag = next(
                (
                    key
                    for key, text in self.tags.items()
                    if key >= _GXCommon.DATA_TYPE_OFFSET
                    and (
                        text.lower()
                        if s.output_type == TranslatorOutputType.SIMPLE_XML
                        else text
                    )
                    == name
                ),
                s.tags.get(name),
            )
            if tag == TranslatorTags.RAW_DATA:
                s.data.set_hex_string(self.get_value(node, s))
            elif tag is not None and tag >= _GXCommon.DATA_TYPE_OFFSET:
                data_type = DataType(tag - _GXCommon.DATA_TYPE_OFFSET)
                if data_type in (DataType.ARRAY, DataType.STRUCTURE):
                    s.data.set_uint8(data_type)
                    _GXCommon.set_object_count(len(node), s.data)
                    self.__getAllDataNodes(node, s)
                elif data_type == DataType.COMPACT_ARRAY:
                    encode_compact_array(node, self, s)
                else:
                    self.update_data_type(node, s, tag)
            else:
                raise ValueError("Invalid data node: " + node.tag)

    @classmethod
    def _parse_xml_fragment(cls, xml):
        """Accept a complete XML document or the library's standalone x: data fragment.

        Only the standard DLMS ``x`` namespace is supplied for an unbound
        prefix. Other syntax errors retain ElementTree's ParseError.
        """
        try:
            return ET.fromstring(xml)
        except ET.ParseError as error:
            if "unbound prefix" not in str(error) or "<x:" not in xml:
                raise
            root = ET.fromstring(
                '<root xmlns:x="http://www.dlms.com/COSEMpdu">' + xml + "</root>"
            )
            if len(root) != 1:
                raise ValueError("Expected one XML data element")
            return root[0]

    @_canonical_api("XmlToData", "xml_to_data", "instance", {}, "method")
    def xml_to_data(self, xml):
        """Encode a Simple XML or Standard XML data element into a byte buffer.

        Array and structure counts are derived from their immediate children.
        Unknown tags and invalid scalar values raise ValueError.
        """
        s = GXDLMSXmlSettings(
            self.output_type, self.hex, self.show_string_as_hex, self.tags_by_name
        )
        self.__getAllDataNodes([self._parse_xml_fragment(xml)], s)
        return s.data

    XmlToData = _deprecated_method(xml_to_data, "XmlToData", "xml_to_data")

    @classmethod
    def value_to_xml(cls, value) -> str:
        """Serialize a native value to Simple XML using decimal numeric values.

        Typed Gurux numeric, array and structure classes preserve their DLMS
        types. Unsupported values raise ValueError in the native data codec.
        """
        data = GXByteBuffer()
        _GXCommon.set_data(None, data, _GXCommon.get_dlms_data_type(value), value)
        translator = cls()
        translator.hex = False
        return translator.data_to_xml(data)

    @classmethod
    def xml_to_value(cls, xml: str):
        """Decode one Simple XML value using decimal numbers into native types.

        The result preserves Gurux array, structure and numeric wrappers.
        Unknown XML elements or invalid values raise ValueError.
        """
        translator = cls()
        translator.hex = False
        data = translator.xml_to_data(xml)
        return _GXCommon.get_data(None, data, _GXDataInfo())

    def on_key(self, sender, args):
        """Resolve an offline key, then invoke the optional missing-key callback.

        ``keys`` contains (PKCS8 private key, X.509 certificate) pairs. The
        callback may fill ``args.private_key`` or ``args.public_key`` in place.
        """

        usage = (
            KeyUsage.DIGITAL_SIGNATURE
            if args.certificate_type == CertificateType.DIGITAL_SIGNATURE
            else KeyUsage.KEY_AGREEMENT
        )
        for private_key, certificate in self.keys:
            if (
                certificate is not None
                and certificate.key_usage & usage
                and certificate.get_system_title() == args.system_title
            ):
                if args.encrypt and private_key is not None:
                    args.private_key = private_key.private_key
                elif not args.encrypt:
                    args.public_key = certificate.public_key
                if (args.private_key if args.encrypt else args.public_key) is not None:
                    break
        handler = self.keys_handler
        if (
            handler is not None
            and (args.private_key if args.encrypt else args.public_key) is None
        ):
            self._call_handler(handler, sender, args)

    def on_crypto(self, sender, args):
        """Delegate an external cryptographic operation to ``crypto_handler``.

        The callback fills encrypted/plain data on the supplied mutable args.
        No callback leaves the native library's fallback behavior available.
        """
        handler = self.crypto_handler
        if handler is not None:
            self._call_handler(handler, sender, args)

    def crypto(self, sender, args):
        """Bridge the existing settings crypto callback to :meth:`on_crypto`."""
        self.on_crypto(sender, args)

    def on_pdu_event_handler(self, sender, complete, data):
        """Notify ``pdu_handler`` of plaintext bytes without taking ownership."""
        if self.pdu_handler is not None:
            self.pdu_handler(sender, complete, data)

    valueToXml = _deprecated_method(value_to_xml, "valueToXml", "value_to_xml")
    xmlToValue = _deprecated_method(xml_to_value, "xmlToValue", "xml_to_value")

    authentication_key, authenticationKey = _migrated_attribute(
        "authenticationKey", "authentication_key"
    )
    block_cipher_key, blockCipherKey = _migrated_attribute(
        "blockCipherKey", "block_cipher_key"
    )
    complete_pdu, completePdu = _migrated_attribute("completePdu", "complete_pdu")
    dedicated_key, dedicatedKey = _migrated_attribute("dedicatedKey", "dedicated_key")
    invocation_counter, invocationCounter = _migrated_attribute(
        "invocationCounter", "invocation_counter"
    )
    multiple_frames, multipleFrames = _migrated_attribute(
        "multipleFrames", "multiple_frames"
    )
    omit_xml_declaration, omitXmlDeclaration = _migrated_attribute(
        "omitXmlDeclaration", "omit_xml_declaration"
    )
    omit_xml_name_space, omitXmlNameSpace = _migrated_attribute(
        "omitXmlNameSpace", "omit_xml_name_space"
    )
    output_type, outputType = _migrated_attribute("outputType", "output_type")
    pdu_frames, pduFrames = _migrated_attribute("pduFrames", "pdu_frames")
    pdu_only, pduOnly = _migrated_attribute("pduOnly", "pdu_only")
    server_system_title, serverSystemTitle = _migrated_attribute(
        "serverSystemTitle", "server_system_title"
    )
    show_string_as_hex, showStringAsHex = _migrated_attribute(
        "showStringAsHex", "show_string_as_hex"
    )
    system_title, systemTitle = _migrated_attribute("systemTitle", "system_title")
    tags_by_name, tagsByName = _migrated_attribute("tagsByName", "tags_by_name")
