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
"""Public protocol APIs for GXDLMS; obsolete spellings remain compatible."""

from __future__ import print_function

from ._api_migration import _api_slot, _api_value, _canonical_api, _deprecated_method


from .GXDLMSInsufficientDataException import GXDLMSInsufficientDataException
from .GXByteBuffer import GXByteBuffer
from .internal._GXCommon import _GXCommon
from .internal._GXDataInfo import _GXDataInfo
from ._GXFCS16 import _GXFCS16
from ._HDLCInfo import _HDLCInfo
from .enums import (
    Conformance,
    InterfaceType,
    RequestTypes,
    HdlcFrameType,
    Command,
    ErrorCode,
    Priority,
    ServiceClass,
    ObjectType,
)
from .enums import ExceptionServiceError, Security
from .TranslatorSimpleTags import TranslatorSimpleTags
from .GetCommandType import GetCommandType
from .GXDLMSLNParameters import GXDLMSLNParameters
from .GXDLMSSNParameters import GXDLMSSNParameters
from .GXReplyData import GXReplyData
from .ConfirmedServiceError import ConfirmedServiceError
from .SetResponseType import SetResponseType
from .HdlcControlFrame import HdlcControlFrame
from .enums.TranslatorOutputType import TranslatorOutputType
from .TranslatorTags import TranslatorTags
from .TranslatorStandardTags import TranslatorStandardTags
from .SingleReadResponse import SingleReadResponse
from .ConnectionState import ConnectionState
from .GXCiphering import GXCiphering
from . import _general_signing
from .enums.DataType import DataType
from .VariableAccessSpecification import VariableAccessSpecification
from .AesGcmParameter import AesGcmParameter
from .GXDLMSConfirmedServiceError import GXDLMSConfirmedServiceError
from .MBusEncryptionMode import MBusEncryptionMode
from .MBusCommand import MBusCommand
from .enums.Standard import Standard
from .GXDLMSExceptionResponse import GXDLMSExceptionResponse
from .ActionRequestType import ActionRequestType
from .ActionResponseType import ActionResponseType
from .SetRequestType import SetRequestType
from .plc.enums import (
    PlcDataLinkData,
    PlcHdlcSourceAddress,
    PlcMacSubframes,
    PlcSourceAddress,
    PlcDestinationAddress,
)
from .enums.Compression import Compression
from .compression.GXCompressionArgs import GXCompressionArgs
from .compression.enums.CompressionOperation import CompressionOperation


# pylint: disable=too-many-public-methods,too-many-function-args
class GXDLMS:
    """
    GXDLMS implements methods to communicate with DLMS/COSEM metering devices.
    """

    @classmethod
    @_canonical_api("useHdlc", "use_hdlc", "class", {}, "method")
    def use_hdlc(cls, tp):
        """Execute the use hdlc operation using the supplied protocol state."""
        return tp in (
            InterfaceType.HDLC,
            InterfaceType.HDLC_WITH_MODE_E,
            InterfaceType.PLC_HDLC,
        )

    useHdlc = _deprecated_method(use_hdlc, "useHdlc", "use_hdlc")

    @staticmethod
    def _protection_size(cipher):
        overhead = 22 if cipher.security else 0
        if _general_signing.enabled(cipher):
            # Command, header, content length, signature length and signature.
            overhead += 26 + (64 if cipher.security_suite == 1 else 96)
        return overhead
    _data_TYPE_OFFSET = 0xFF0000

    @classmethod
    @_canonical_api(
        "getInvokeIDPriority", "get_invoke_id_priority", "class", {}, "method"
    )
    def get_invoke_id_priority(cls, settings):
        """Return the current invoke idpriority value."""
        value = 0
        if settings.priority == Priority.HIGH:
            value |= 0x80
        if (
            _api_value(settings, "service_class", "serviceClass")
            == ServiceClass.CONFIRMED
        ):
            value |= 0x40
        value |= _api_value(settings, "invoke_id", "invokeId")
        return value

    getInvokeIDPriority = _deprecated_method(
        get_invoke_id_priority, "getInvokeIDPriority", "get_invoke_id_priority"
    )

    @classmethod
    @_canonical_api(
        "getLongInvokeIDPriority", "get_long_invoke_id_priority", "class", {}, "method"
    )
    def get_long_invoke_id_priority(cls, settings):
        """Generates Invoke ID and priority.
        @param settings
        DLMS settings.
        Invoke ID and priority."""

        value = 0
        if settings.priority == Priority.HIGH:
            value = 0x80000000
        if (
            _api_value(settings, "service_class", "serviceClass")
            == ServiceClass.CONFIRMED
        ):
            value |= 0x40000000
        value |= int(
            (_api_value(settings, "get_long_invoke_id", "getLongInvokeID")() & 0xFFFFFF)
        )
        _api_value(settings, "set_long_invoke_id", "setLongInvokeID")(
            _api_value(settings, "get_long_invoke_id", "getLongInvokeID")() + 1
        )
        return value

    getLongInvokeIDPriority = _deprecated_method(
        get_long_invoke_id_priority,
        "getLongInvokeIDPriority",
        "get_long_invoke_id_priority",
    )

    #
    # Generates an acknowledgment message, with which the server is
    #      informed to
    # send next packets.
    #
    # @param type
    # Frame type.
    # Acknowledgment message as byte array.
    #
    @classmethod
    @_canonical_api("receiverReady", "receiver_ready", "class", {}, "method")
    def receiver_ready(cls, settings, reply):
        """Generates an acknowledgment message, with which the server is informed to send next packets. Frame type. Acknowledgment message as byte array."""
        if isinstance(reply, RequestTypes):
            tmp = reply
            reply = GXReplyData()
            _api_slot(reply, "more_data", "moreData").value = tmp
        if _api_value(reply, "more_data", "moreData") == RequestTypes.NONE:
            raise ValueError("Invalid receiverReady RequestTypes parameter.")
        #  Get next frame.
        if (_api_value(reply, "more_data", "moreData") & RequestTypes.FRAME) != 0:
            id_ = _api_value(settings, "get_receiver_ready", "getReceiverReady")()
            return GXDLMS.get_hdlc_frame(settings, id_, None)
        cmd = settings.command
        if _api_value(reply, "more_data", "moreData") == RequestTypes.GBT:
            p = GXDLMSLNParameters(
                settings, 0, Command.GENERAL_BLOCK_TRANSFER, 0, None, None, 0xFF
            )
            _api_slot(p, "gbt_window_size", "gbtWindowSize").value = _api_value(
                reply, "gbt_window_size", "gbtWindowSize"
            )
            _api_slot(p, "block_number_ack", "blockNumberAck").value = _api_value(
                reply, "block_number", "blockNumber"
            )
            _api_slot(p, "block_index", "blockIndex").value = _api_value(
                settings, "block_number", "blockNumber"
            )
            reply = GXDLMS.get_ln_messages(p)
        else:
            #  Get next block.
            bb = GXByteBuffer(4)
            if _api_value(
                settings,
                "get_use_logical_name_referencing",
                "getUseLogicalNameReferencing",
            )():
                _api_value(bb, "set_uint32", "setUInt32")(
                    _api_value(settings, "block_index", "blockIndex")
                )
            else:
                _api_value(bb, "set_uint16", "setUInt16")(
                    _api_value(settings, "block_index", "blockIndex")
                )
            _api_value(settings, "increase_block_index", "increaseBlockIndex")()
            if _api_value(
                settings,
                "get_use_logical_name_referencing",
                "getUseLogicalNameReferencing",
            )():
                p = GXDLMSLNParameters(
                    settings, 0, cmd, GetCommandType.NEXT_DATA_BLOCK, bb, None, 0xFF
                )
                reply = GXDLMS.get_ln_messages(p)
            else:
                p = GXDLMSSNParameters(
                    settings,
                    cmd,
                    1,
                    VariableAccessSpecification.BLOCK_NUMBER_ACCESS,
                    bb,
                    None,
                )
                reply = GXDLMS.get_sn_messages(p)
        return reply[0]

    receiverReady = _deprecated_method(
        receiver_ready, "receiverReady", "receiver_ready"
    )

    #
    # Reserved for internal use.
    #
    @classmethod
    @_canonical_api("checkInit", "check_init", "class", {}, "method")
    def check_init(cls, settings):
        """Reserved for internal use."""
        if _api_value(settings, "client_address", "clientAddress") == 0:
            raise ValueError("Invalid Client Address.")
        if _api_value(settings, "server_address", "serverAddress") == 0:
            raise ValueError("Invalid Server Address.")

    checkInit = _deprecated_method(check_init, "checkInit", "check_init")

    @classmethod
    # pylint: disable=too-many-arguments
    @_canonical_api("appendData", "append_data", "class", {}, "method")
    def append_data(cls, settings, obj, index, bb, value):
        """Execute the append data operation using the supplied protocol state."""
        tp = _api_value(obj, "get_data_type", "getDataType")(index)
        if tp in (DataType.ARRAY, DataType.STRUCTURE) and isinstance(value, (bytes, bytearray, GXByteBuffer)):
            bb.set(value)
            return
        if tp == DataType.ARRAY:
            pass
        else:
            if tp == DataType.NONE and value:
                raise Exception("Invalid parameter. In python value type must give.")
            if isinstance(value, str) and tp == DataType.OCTET_STRING:
                ui = _api_value(obj, "get_ui_data_type", "getUIDataType")(index)
                if ui == DataType.STRING:
                    _GXCommon.set_data(settings, bb, tp, value.encode())
                    return
        _GXCommon.set_data(settings, bb, tp, value)

    appendData = _deprecated_method(append_data, "appendData", "append_data")

    #
    # Get used glo message.
    #
    # @param command
    # Executed command.
    # Integer value of glo message.
    #
    @classmethod
    @_canonical_api("getGloMessage", "get_glo_message", "class", {}, "method")
    def get_glo_message(cls, command):
        """Get used glo message. Executed command. Integer value of glo message."""
        cmd = int()
        if command == Command.READ_REQUEST:
            cmd = Command.GLO_READ_REQUEST
        elif command == Command.GET_REQUEST:
            cmd = Command.GLO_GET_REQUEST
        elif command == Command.WRITE_REQUEST:
            cmd = Command.GLO_WRITE_REQUEST
        elif command == Command.SET_REQUEST:
            cmd = Command.GLO_SET_REQUEST
        elif command == Command.METHOD_REQUEST:
            cmd = Command.GLO_METHOD_REQUEST
        elif command == Command.READ_RESPONSE:
            cmd = Command.GLO_READ_RESPONSE
        elif command == Command.GET_RESPONSE:
            cmd = Command.GLO_GET_RESPONSE
        elif command == Command.WRITE_RESPONSE:
            cmd = Command.GLO_WRITE_RESPONSE
        elif command == Command.SET_RESPONSE:
            cmd = Command.GLO_SET_RESPONSE
        elif command == Command.METHOD_RESPONSE:
            cmd = Command.GLO_METHOD_RESPONSE
        elif command in (Command.DATA_NOTIFICATION, Command.DATA_NOTIFICATION_CONFIRM):
            cmd = Command.GENERAL_GLO_CIPHERING
        elif command == Command.RELEASE_REQUEST:
            cmd = Command.RELEASE_REQUEST
        elif command == Command.RELEASE_RESPONSE:
            cmd = Command.RELEASE_RESPONSE
        else:
            raise Exception("Invalid GLO command.")
        return cmd

    getGloMessage = _deprecated_method(
        get_glo_message, "getGloMessage", "get_glo_message"
    )

    #
    # Get used ded message.
    #
    # @param cmd
    # Executed command.
    # Integer value of ded message.
    #
    @classmethod
    @_canonical_api("getDedMessage", "get_ded_message", "class", {}, "method")
    def get_ded_message(cls, command):
        """Get used ded message. Executed command. Integer value of ded message."""
        cmd = int()
        if command == Command.GET_REQUEST:
            cmd = Command.DED_GET_REQUEST
        elif command == Command.SET_REQUEST:
            cmd = Command.DED_SET_REQUEST
        elif command == Command.METHOD_REQUEST:
            cmd = Command.DED_METHOD_REQUEST
        elif command == Command.GET_RESPONSE:
            cmd = Command.DED_GET_RESPONSE
        elif command == Command.SET_RESPONSE:
            cmd = Command.DED_SET_RESPONSE
        elif command == Command.METHOD_RESPONSE:
            cmd = Command.DED_METHOD_RESPONSE
        elif command in (Command.DATA_NOTIFICATION, Command.DATA_NOTIFICATION_CONFIRM):
            cmd = Command.GENERAL_DED_CIPHERING
        elif command == Command.RELEASE_REQUEST:
            cmd = Command.RELEASE_REQUEST
        elif command == Command.RELEASE_RESPONSE:
            cmd = Command.RELEASE_RESPONSE
        else:
            raise Exception("Invalid DED command.")
        return cmd

    getDedMessage = _deprecated_method(
        get_ded_message, "getDedMessage", "get_ded_message"
    )

    #
    # Add LLC bytes to generated message.
    #
    # @param settings
    # DLMS settings.
    # @param data
    # Data where bytes are added.
    #
    @classmethod
    @_canonical_api("addLLCBytes", "add_llc_bytes", "class", {}, "method")
    def add_llc_bytes(cls, settings, data):
        """Add LLC bytes to generated message. DLMS settings. Data where bytes are added."""
        tmp = data.array()
        data.clear()
        if _api_value(settings, "is_server", "isServer"):
            data.set(_GXCommon.LLC_REPLY_BYTES)
        else:
            data.set(_GXCommon.LLC_SEND_BYTES)
        data.set(tmp)

    addLLCBytes = _deprecated_method(add_llc_bytes, "addLLCBytes", "add_llc_bytes")

    @classmethod
    @_canonical_api("multipleBlocks", "multiple_blocks", "class", {}, "method")
    def multiple_blocks(cls, p, reply, ciphering):
        """Check is all_ data fit to one data block.

        @param p
        LN parameters.
        @param reply
        Generated reply."""

        #  Check is all_ data fit to one message if data is given.
        len_ = 0
        if p.data:
            len_ = len(p.data) - p.data.position
        if _api_value(p, "attribute_descriptor", "attributeDescriptor"):
            len_ += _api_value(
                p, "attribute_descriptor", "attributeDescriptor"
            ).available()
        if ciphering:
            len_ += GXDLMS._protection_size(p.settings.cipher)
        # GET includes a result choice. Block responses also encode the A-XDR data length.
        if (
            p.command == Command.GET_RESPONSE
            and p.status == 0
            and not (_api_value(p.settings, "negotiated_conformance", "negotiatedConformance")
                     & Conformance.GENERAL_BLOCK_TRANSFER)
        ):
            limit = _api_value(p.settings, "max_pdu_size", "maxPduSize")
            if len(reply) + 3 + len_ > limit:
                _api_slot(p, "multiple_blocks", "multipleBlocks").value = True
            if _api_value(p, "multiple_blocks", "multipleBlocks"):
                _api_slot(p, "last_block", "lastBlock").value = (
                    p.settings.index == p.settings.count
                    and len(reply) + 8 + len_ + _GXCommon.get_object_count_size_in_bytes(len_) <= limit
                )
            return
        if not _api_value(p, "multiple_blocks", "multipleBlocks"):
            #  Add command type and invoke and priority.
            _api_slot(p, "multiple_blocks", "multipleBlocks").value = 2 + len(
                reply
            ) + len_ > _api_value(p.settings, "max_pdu_size", "maxPduSize")
        if _api_value(p, "multiple_blocks", "multipleBlocks"):
            #  Add command type and invoke and priority.
            _api_slot(p, "last_block", "lastBlock").value = not 8 + len(
                reply
            ) + len_ > _api_value(p.settings, "max_pdu_size", "maxPduSize")
        if _api_value(p, "last_block", "lastBlock"):
            #  Add command type and invoke and priority.
            _api_slot(p, "last_block", "lastBlock").value = not 8 + len(
                reply
            ) + len_ > _api_value(p.settings, "max_pdu_size", "maxPduSize")

    multipleBlocks = _deprecated_method(
        multiple_blocks, "multipleBlocks", "multiple_blocks"
    )

    #
    # Get next logical name PDU.
    #
    # @param p
    # LN parameters.
    # @param reply
    # Generated message.
    #
    @classmethod
    @_canonical_api("getLNPdu", "get_ln_pdu", "class", {}, "method")
    def get_ln_pdu(cls, p, reply):
        # pylint: disable=too-many-nested-blocks
        """Get next logical name PDU. LN parameters. Generated message."""
        ciphering = (
            p.command != Command.AARQ
            and p.command != Command.AARE
            and p.settings.cipher
            and (p.settings.cipher.security != Security.NONE or _general_signing.enabled(p.settings.cipher))
        )
        len_ = 0
        if p.command == Command.AARQ:
            if p.settings.gateway and _api_value(
                p.settings.gateway, "physical_device_address", "physicalDeviceAddress"
            ):
                _api_value(reply, "set_uint8", "setUInt8")(Command.GATEWAY_REQUEST)
                _api_value(reply, "set_uint8", "setUInt8")(
                    _api_value(p.settings.gateway, "network_id", "networkId")
                )
                _api_value(reply, "set_uint8", "setUInt8")(
                    len(
                        _api_value(
                            p.settings.gateway,
                            "physical_device_address",
                            "physicalDeviceAddress",
                        )
                    )
                )
                reply.set(
                    _api_value(
                        p.settings.gateway,
                        "physical_device_address",
                        "physicalDeviceAddress",
                    )
                )
            reply.set(_api_value(p, "attribute_descriptor", "attributeDescriptor"))
        else:
            if p.command != Command.GENERAL_BLOCK_TRANSFER:
                _api_value(reply, "set_uint8", "setUInt8")(p.command)
            if p.command in (
                Command.EVENT_NOTIFICATION,
                Command.DATA_NOTIFICATION,
                Command.DATA_NOTIFICATION_CONFIRM,
                Command.ACCESS_REQUEST,
                Command.ACCESS_RESPONSE,
            ):
                if p.command != Command.EVENT_NOTIFICATION:
                    if _api_value(p, "invoke_id", "invokeId") != 0:
                        _api_value(reply, "set_uint32", "setUInt32")(
                            _api_value(p, "invoke_id", "invokeId")
                        )
                    else:
                        _api_value(reply, "set_uint32", "setUInt32")(
                            GXDLMS.get_long_invoke_id_priority(p.settings)
                        )
                if p.time is None:
                    _api_value(reply, "set_uint8", "setUInt8")(DataType.NONE)
                else:
                    pos = len(reply)
                    _GXCommon.set_data(p.settings, reply, DataType.OCTET_STRING, p.time)
                    if p.command != Command.EVENT_NOTIFICATION:
                        reply.move(pos + 1, pos, len(reply) - pos - 1)
                GXDLMS.multiple_blocks(p, reply, ciphering)
            elif p.command not in (Command.RELEASE_REQUEST, Command.EXCEPTION_RESPONSE):
                if p.command != Command.GET_REQUEST and p.data:
                    GXDLMS.multiple_blocks(p, reply, ciphering)
                if p.command == Command.SET_REQUEST:
                    if (
                        _api_value(p, "multiple_blocks", "multipleBlocks")
                        and (
                            _api_value(
                                p.settings,
                                "negotiated_conformance",
                                "negotiatedConformance",
                            )
                            & Conformance.GENERAL_BLOCK_TRANSFER
                        )
                        == 0
                    ):
                        if (
                            _api_value(p, "request_type", "requestType")
                            == SetRequestType.NORMAL
                        ):
                            _api_slot(p, "request_type", "requestType").value = (
                                SetRequestType.FIRST_DATA_BLOCK
                            )
                        elif (
                            _api_value(p, "request_type", "requestType")
                            == SetRequestType.FIRST_DATA_BLOCK
                        ):
                            _api_slot(p, "request_type", "requestType").value = (
                                SetRequestType.WITH_DATA_BLOCK
                            )
                            # Change Request type if action request and multiple
                            # blocks is needed.
                elif p.command == Command.METHOD_REQUEST:
                    if (
                        _api_value(p, "multiple_blocks", "multipleBlocks")
                        and (
                            _api_value(
                                p.settings,
                                "negotiated_conformance",
                                "negotiatedConformance",
                            )
                            & Conformance.GENERAL_BLOCK_TRANSFER
                        )
                        == 0
                    ):
                        if (
                            _api_value(p, "request_type", "requestType")
                            == ActionRequestType.NORMAL
                        ):
                            # Remove Method Invocation Parameters tag.
                            _api_value(
                                p, "attribute_descriptor", "attributeDescriptor"
                            ).size = (
                                _api_value(
                                    p, "attribute_descriptor", "attributeDescriptor"
                                ).size
                                - 1
                            )
                            _api_slot(p, "request_type", "requestType").value = (
                                ActionRequestType.WITH_FIRST_BLOCK
                            )
                        elif (
                            _api_value(p, "request_type", "requestType")
                            == ActionRequestType.WITH_FIRST_BLOCK
                        ):
                            _api_slot(p, "request_type", "requestType").value = (
                                ActionRequestType.WITH_BLOCK
                            )
                # Change Request type if action request and multiple blocks is
                # needed.
                elif p.command == Command.METHOD_RESPONSE:
                    if (
                        _api_value(p, "multiple_blocks", "multipleBlocks")
                        and (
                            _api_value(
                                p.settings,
                                "negotiated_conformance",
                                "negotiatedConformance",
                            )
                            & Conformance.GENERAL_BLOCK_TRANSFER
                        )
                        == 0
                    ):
                        # There is no status fiel in action resonse.
                        p.status = 0xFF
                        if p.RequestType == ActionResponseType.NORMAL:
                            # Remove Method Invocation Parameters tag.
                            p.data.position = p.data.position + 2
                            _api_slot(p, "request_type", "requestType").value = (
                                ActionResponseType.WITH_BLOCK
                            )
                        elif (
                            _api_value(p, "request_type", "requestType")
                            == ActionResponseType.WITH_BLOCK
                            and p.data.available() == 0
                        ):
                            # If server asks next part of PDU.
                            _api_slot(p, "request_type", "requestType").value = (
                                ActionResponseType.NEXT_BLOCK
                            )
                elif p.command == Command.GET_RESPONSE:
                    if (
                        _api_value(p, "multiple_blocks", "multipleBlocks")
                        and (
                            _api_value(
                                p.settings,
                                "negotiated_conformance",
                                "negotiatedConformance",
                            )
                            & Conformance.GENERAL_BLOCK_TRANSFER
                        )
                        == 0
                    ):
                        if _api_value(p, "request_type", "requestType") == 1:
                            _api_slot(p, "request_type", "requestType").value = 2
                if p.command != Command.GENERAL_BLOCK_TRANSFER:
                    _api_value(reply, "set_uint8", "setUInt8")(
                        _api_value(p, "request_type", "requestType")
                    )
                    if _api_value(p, "invoke_id", "invokeId") != 0:
                        _api_value(reply, "set_uint8", "setUInt8")(
                            _api_value(p, "invoke_id", "invokeId")
                        )
                    else:
                        _api_value(reply, "set_uint8", "setUInt8")(
                            GXDLMS.get_invoke_id_priority(p.settings)
                        )
            reply.set(_api_value(p, "attribute_descriptor", "attributeDescriptor"))
            if (
                _api_value(p, "multiple_blocks", "multipleBlocks")
                and (
                    _api_value(
                        p.settings, "negotiated_conformance", "negotiatedConformance"
                    )
                    & Conformance.GENERAL_BLOCK_TRANSFER
                )
                == 0
            ):
                if p.command != Command.SET_RESPONSE:
                    if _api_value(p, "last_block", "lastBlock"):
                        _api_value(reply, "set_uint8", "setUInt8")(1)
                        _api_value(p.settings, "set_count", "setCount")(0)
                        _api_value(p.settings, "set_index", "setIndex")(0)
                    else:
                        _api_value(reply, "set_uint8", "setUInt8")(0)
                _api_value(reply, "set_uint32", "setUInt32")(
                    _api_value(p, "block_index", "blockIndex")
                )
                _api_slot(p, "block_index", "blockIndex").value = (
                    _api_value(p, "block_index", "blockIndex") + 1
                )
                if p.status != 0xFF:
                    if p.status != 0 and p.command == Command.GET_RESPONSE:
                        _api_value(reply, "set_uint8", "setUInt8")(1)
                    _api_value(reply, "set_uint8", "setUInt8")(p.status)
                if p.data:
                    len_ = p.data.size - p.data.position
                else:
                    len_ = 0
                totalLength = len_ + len(reply)
                if p.command == Command.GET_RESPONSE and p.status == 0:
                    totalLength += _GXCommon.get_object_count_size_in_bytes(len_)
                if ciphering:
                    totalLength += GXDLMS._protection_size(p.settings.cipher)
                if totalLength > _api_value(p.settings, "max_pdu_size", "maxPduSize"):
                    len_ = _api_value(p.settings, "max_pdu_size", "maxPduSize") - len(
                        reply
                    )
                    if ciphering:
                        len_ -= GXDLMS._protection_size(p.settings.cipher)
                    len_ -= _GXCommon.get_object_count_size_in_bytes(len_)
                _GXCommon.set_object_count(len_, reply)
                reply.set(p.data, p.data.position, len_)
            if len_ == 0:
                if p.status != 0xFF and p.command != Command.GENERAL_BLOCK_TRANSFER:
                    if p.status != 0 and p.command == Command.GET_RESPONSE:
                        _api_value(reply, "set_uint8", "setUInt8")(1)
                    _api_value(reply, "set_uint8", "setUInt8")(p.status)
                if p.data:
                    len_ = p.data.size - p.data.position
                    if p.settings.gateway and _api_value(
                        p.settings.gateway,
                        "physical_device_address",
                        "physicalDeviceAddress",
                    ):
                        if 3 + len_ + len(
                            _api_value(
                                p.settings.gateway,
                                "physical_device_address",
                                "physicalDeviceAddress",
                            )
                        ) > _api_value(p.settings, "max_pdu_size", "maxPduSize"):
                            len_ -= 3 + len(
                                _api_value(
                                    p.settings.gateway,
                                    "physical_device_address",
                                    "physicalDeviceAddress",
                                )
                            )
                        tmp = GXByteBuffer(reply)
                        reply.size = 0
                        _api_value(reply, "set_uint8", "setUInt8")(
                            Command.GATEWAY_REQUEST
                        )
                        _api_value(reply, "set_uint8", "setUInt8")(
                            _api_value(p.settings.gateway, "network_id", "networkId")
                        )
                        _api_value(reply, "set_uint8", "setUInt8")(
                            len(
                                _api_value(
                                    p.settings.gateway,
                                    "physical_device_address",
                                    "physicalDeviceAddress",
                                )
                            )
                        )
                        reply.set(
                            _api_value(
                                p.settings.gateway,
                                "physical_device_address",
                                "physicalDeviceAddress",
                            )
                        )
                        reply.set(tmp)
                    if (
                        _api_value(
                            p.settings,
                            "negotiated_conformance",
                            "negotiatedConformance",
                        )
                        & Conformance.GENERAL_BLOCK_TRANSFER
                        != Conformance.NONE
                    ):
                        if 7 + len_ + len(reply) > _api_value(
                            p.settings, "max_pdu_size", "maxPduSize"
                        ):
                            len_ = (
                                _api_value(p.settings, "max_pdu_size", "maxPduSize")
                                - len(reply)
                                - 7
                            )
                        if ciphering and p.command != Command.GENERAL_BLOCK_TRANSFER:
                            reply.set(p.data)
                            tmp = []
                            if (
                                reply.size != 0
                                and p.command != Command.GENERAL_BLOCK_TRANSFER
                            ):
                                # pylint: disable=W0212
                                p.settings._onPduEventHandler(True, reply.array())
                            tmp = GXDLMS.cipher0(p, reply)
                            p.data.size = 0
                            p.data.set(tmp)
                            reply.size = 0
                            len_ = p.data.size
                            if 7 + len_ > _api_value(
                                p.settings, "max_pdu_size", "maxPduSize"
                            ):
                                len_ = (
                                    _api_value(p.settings, "max_pdu_size", "maxPduSize")
                                    - 7
                                )
                            ciphering = False
                    elif p.command != Command.GET_REQUEST and len_ + len(
                        reply
                    ) > _api_value(p.settings, "max_pdu_size", "maxPduSize"):
                        len_ = _api_value(
                            p.settings, "max_pdu_size", "maxPduSize"
                        ) - len(reply)
                    reply.set(p.data, p.data.position, len_)
                elif (
                    p.settings.gateway
                    and _api_value(
                        p.settings.gateway,
                        "physical_device_address",
                        "physicalDeviceAddress",
                    )
                ) and not (
                    p.command == Command.GENERAL_BLOCK_TRANSFER
                    or (
                        _api_value(p, "multiple_blocks", "multipleBlocks")
                        and (
                            _api_value(
                                p.settings,
                                "negotiated_conformance",
                                "negotiatedConformance",
                            )
                            & Conformance.GENERAL_BLOCK_TRANSFER
                            != Conformance.NONE
                        )
                    )
                ):
                    if 3 + len_ + len(
                        _api_value(
                            p.settings.gateway,
                            "physical_device_address",
                            "physicalDeviceAddress",
                        )
                    ) > _api_value(p.settings, "max_pdu_size", "maxPduSize"):
                        len_ -= 3 + len(
                            _api_value(
                                p.settings.gateway,
                                "physical_device_address",
                                "physicalDeviceAddress",
                            )
                        )
                    tmp = GXByteBuffer(reply)
                    reply.size = 0
                    _api_value(reply, "set_uint8", "setUInt8")(Command.GATEWAY_REQUEST)
                    _api_value(reply, "set_uint8", "setUInt8")(
                        _api_value(p.settings.gateway, "network_id", "networkId")
                    )
                    _api_value(reply, "set_uint8", "setUInt8")(
                        len(
                            _api_value(
                                p.settings.gateway,
                                "physical_device_address",
                                "physicalDeviceAddress",
                            )
                        )
                    )
                    reply.set(
                        _api_value(
                            p.settings.gateway,
                            "physical_device_address",
                            "physicalDeviceAddress",
                        )
                    )
                    reply.set(tmp)
            if (
                ciphering
                and len(reply) != 0
                and p.command != Command.RELEASE_REQUEST
                and (
                    not _api_value(p, "multiple_blocks", "multipleBlocks")
                    or _api_value(
                        p.settings, "negotiated_conformance", "negotiatedConformance"
                    )
                    & Conformance.GENERAL_BLOCK_TRANSFER
                    == Conformance.NONE
                )
            ):
                tmp = []
                # pylint: disable=W0212
                p.settings._onPduEventHandler(True, reply.array())
                tmp = GXDLMS.cipher0(p, reply.array())
                reply.size = 0
                reply.set(tmp)
        if p.command == Command.GENERAL_BLOCK_TRANSFER or (
            _api_value(p, "multiple_blocks", "multipleBlocks")
            and _api_value(
                p.settings, "negotiated_conformance", "negotiatedConformance"
            )
            & Conformance.GENERAL_BLOCK_TRANSFER
            != Conformance.NONE
        ):
            bb = GXByteBuffer()
            bb.set(reply)
            reply.clear()
            _api_value(reply, "set_uint8", "setUInt8")(Command.GENERAL_BLOCK_TRANSFER)
            value = 0
            if _api_value(p, "last_block", "lastBlock"):
                value = 0x80
            elif p.streaming:
                value |= 0x40
            value |= _api_value(p, "gbt_window_size", "gbtWindowSize")
            _api_value(reply, "set_uint8", "setUInt8")(value)
            _api_value(reply, "set_uint16", "setUInt16")(
                _api_value(p, "block_index", "blockIndex")
            )
            _api_slot(p, "block_index", "blockIndex").value += 1
            if (
                p.command != Command.DATA_NOTIFICATION
                and _api_value(p, "block_number_ack", "blockNumberAck") != 0
            ):
                _api_value(reply, "set_uint16", "setUInt16")(
                    _api_value(p, "block_number_ack", "blockNumberAck")
                )
                _api_slot(p, "block_number_ack", "blockNumberAck").value += 1
            else:
                _api_slot(p, "block_number_ack", "blockNumberAck").value = -1
                _api_value(reply, "set_uint16", "setUInt16")(0)
            _GXCommon.set_object_count(len(bb), reply)
            reply.set(bb)
            if p.command != Command.GENERAL_BLOCK_TRANSFER:
                p.command = Command.GENERAL_BLOCK_TRANSFER
                _api_slot(p, "block_number_ack", "blockNumberAck").value += 1
            if p.settings.gateway and _api_value(
                p.settings.gateway, "physical_device_address", "physicalDeviceAddress"
            ):
                if 3 + len_ + len(
                    _api_value(
                        p.settings.gateway,
                        "physical_device_address",
                        "physicalDeviceAddress",
                    )
                ) > _api_value(p.settings, "max_pdu_size", "maxPduSize"):
                    len_ -= 3 + len(
                        _api_value(
                            p.settings.gateway,
                            "physical_device_address",
                            "physicalDeviceAddress",
                        )
                    )
                tmp = GXByteBuffer(reply)
                reply.size = 0
                _api_value(reply, "set_uint8", "setUInt8")(Command.GATEWAY_REQUEST)
                _api_value(reply, "set_uint8", "setUInt8")(
                    _api_value(p.settings.gateway, "network_id", "networkId")
                )
                _api_value(reply, "set_uint8", "setUInt8")(
                    len(
                        _api_value(
                            p.settings.gateway,
                            "physical_device_address",
                            "physicalDeviceAddress",
                        )
                    )
                )
                reply.set(
                    _api_value(
                        p.settings.gateway,
                        "physical_device_address",
                        "physicalDeviceAddress",
                    )
                )
                reply.set(tmp)
        if GXDLMS.use_hdlc(_api_value(p.settings, "interface_type", "interfaceType")):
            GXDLMS.add_llc_bytes(p.settings, reply)

    getLNPdu = _deprecated_method(get_ln_pdu, "getLNPdu", "get_ln_pdu")

    @classmethod
    def __getCipheringParameters(cls, p):
        """Return the protocol representation of ciphering parameters."""
        cmd = 0
        key = None
        cipher = p.settings.cipher
        if (
            (p.settings.connected & ConnectionState.DLMS) == 0
            or (
                _api_value(
                    p.settings, "negotiated_conformance", "negotiatedConformance"
                )
                & Conformance.GENERAL_PROTECTION
            )
            == 0
        ) and (
            not _api_value(
                p.settings, "pre_established_system_title", "preEstablishedSystemTitle"
            )
            or (
                _api_value(p.settings, "proposed_conformance", "proposedConformance")
                & Conformance.GENERAL_PROTECTION
            )
            == Conformance.NONE
        ):
            if (
                _api_value(cipher, "dedicated_key", "dedicatedKey")
                and (p.settings.connected & ConnectionState.DLMS) != 0
            ):
                cmd = GXDLMS.get_ded_message(p.command)
                key = _api_value(cipher, "dedicated_key", "dedicatedKey")
            else:
                cmd = GXDLMS.get_glo_message(p.command)
                key = _api_value(cipher, "block_cipher_key", "blockCipherKey")
        else:
            if _api_value(cipher, "dedicated_key", "dedicatedKey"):
                cmd = Command.GENERAL_DED_CIPHERING
                key = _api_value(cipher, "dedicated_key", "dedicatedKey")
            else:
                cmd = Command.GENERAL_GLO_CIPHERING
                key = _api_value(cipher, "block_cipher_key", "blockCipherKey")
        broadcast = getattr(p.settings, "broadcast", False)
        if broadcast and cipher.security:
            if cipher.dedicated_key:
                raise ValueError("Broadcast cannot use a dedicated key")
            key = cipher.broadcast_block_cipher_key
            if len(key or b"") != (32 if cipher.security_suite == 2 else 16):
                raise ValueError("A broadcast block cipher key is required")
        if _general_signing.enabled(cipher) and cipher.security:
            cmd = (cls.get_ded_message if cipher.dedicated_key else cls.get_glo_message)(p.command)
        s = AesGcmParameter(
            cmd,
            _api_value(cipher, "system_title", "systemTitle"),
            key,
            _api_value(cipher, "authentication_key", "authenticationKey"),
        )
        _api_slot(s, "ignore_system_title", "ignoreSystemTitle").value = (
            p.settings.standard == Standard.ITALY
        )
        s.security = cipher.security
        s.broadcast = broadcast
        _api_slot(s, "security_suite", "securitySuite").value = _api_value(
            cipher, "security_suite", "securitySuite"
        )
        _api_slot(s, "invocation_counter", "invocationCounter").value = _api_value(
            cipher, "invocation_counter", "invocationCounter"
        )
        return s

    @classmethod
    def _decrypt_pdu(cls, settings, parameters, data):
        plain = GXCiphering.decrypt(settings, parameters, data)
        if not parameters.compression:
            return plain
        args = GXCompressionArgs(
            CompressionOperation.DECOMPRESS, settings.compression_options, plain
        )
        if not settings._onCompression(args):
            raise ValueError("Data is compressed but compression handler is not defined.")
        if args.operation != CompressionOperation.DECOMPRESS or not args.output_data:
            raise ValueError("Decompression was not successful.")
        return args.output_data

    @classmethod
    def _encrypt_pdu(cls, settings, parameters, data):
        options = settings.compression_options
        if options.algorithm != Compression.NONE:
            if isinstance(data, GXByteBuffer):
                data = data.array()
            args = GXCompressionArgs(CompressionOperation.COMPRESS, options, data)
            if not settings._onCompression(args):
                raise ValueError("Data compression failed. Compression handler is not defined.")
            # A handler can leave output_data unset to send the original PDU.
            if args.operation == CompressionOperation.COMPRESS and args.output_data:
                data = args.output_data
                parameters.compression = True
        return GXCiphering.encrypt(parameters, data)

    @classmethod
    def cipher0(cls, p, data):
        """Apply compression before ciphering the PDU."""
        cipher = p.settings.cipher
        if cipher.invocation_counter > 0xFFFFFFFF:
            raise OverflowError("Invocation counter exhausted")
        if cipher.security:
            s = cls.__getCipheringParameters(p)
            tmp = cls._encrypt_pdu(p.settings, s, data)
        else:
            tmp = data.array() if isinstance(data, GXByteBuffer) else data
        if _general_signing.enabled(cipher):
            tmp = _general_signing.sign(p.settings, tmp)
        _api_slot(
            p.settings.cipher, "invocation_counter", "invocationCounter"
        ).value = (
            _api_value(p.settings.cipher, "invocation_counter", "invocationCounter") + 1
        )
        return tmp

    @classmethod
    @_canonical_api("getLnMessages", "get_ln_messages", "class", {}, "method")
    def get_ln_messages(cls, p):
        """Return the current ln messages value."""
        reply = GXByteBuffer()
        messages = []
        frame_ = 0
        if p.command in (Command.DATA_NOTIFICATION, Command.EVENT_NOTIFICATION):
            frame_ = 0x13
        while True:
            GXDLMS.get_ln_pdu(p, reply)
            _api_slot(p, "last_block", "lastBlock").value = True
            if _api_value(p, "attribute_descriptor", "attributeDescriptor") is None:
                _api_value(p.settings, "increase_block_index", "increaseBlockIndex")()
            if p.command == Command.AARQ and p.command == Command.GET_REQUEST:
                assert not _api_value(p.settings, "max_pdu_size", "maxPduSize") < len(
                    reply
                )
            while reply.position != len(reply):
                if (
                    _api_value(p.settings, "interface_type", "interfaceType")
                    == InterfaceType.WRAPPER
                ):
                    messages.append(
                        GXDLMS.get_wrapper_frame(p.settings, p.command, reply)
                    )
                elif _api_value(p.settings, "interface_type", "interfaceType") in (
                    InterfaceType.HDLC,
                    InterfaceType.HDLC_WITH_MODE_E,
                ):
                    messages.append(GXDLMS.get_hdlc_frame(p.settings, frame_, reply))
                    if reply.position != len(reply):
                        frame_ = _api_value(p.settings, "get_next_send", "getNextSend")(
                            False
                        )
                elif (
                    _api_value(p.settings, "interface_type", "interfaceType")
                    == InterfaceType.PDU
                ):
                    messages.append(reply.array())
                    break
                else:
                    raise ValueError("InterfaceType")
            reply.clear()
            frame_ = 0
            if not p.data or p.data.position == p.data.size:
                break
        return messages

    getLnMessages = _deprecated_method(
        get_ln_messages, "getLnMessages", "get_ln_messages"
    )

    @classmethod
    @_canonical_api("getSnMessages", "get_sn_messages", "class", {}, "method")
    def get_sn_messages(cls, p):
        """Return the current sn messages value."""
        reply = GXByteBuffer()
        messages = []
        frame_ = 0x0
        if p.command in (Command.INFORMATION_REPORT, Command.DATA_NOTIFICATION):
            frame_ = 0x13
        while True:
            GXDLMS.get_sn_pdu(p, reply)
            if p.command not in (Command.AARQ, Command.AARE):
                assert not _api_value(p.settings, "max_pdu_size", "maxPduSize") < len(
                    reply
                )
            while reply.position != len(reply):
                if (
                    _api_value(p.settings, "interface_type", "interfaceType")
                    == InterfaceType.WRAPPER
                ):
                    messages.append(
                        GXDLMS.get_wrapper_frame(p.settings, p.command, reply)
                    )
                elif _api_value(p.settings, "interface_type", "interfaceType") in (
                    InterfaceType.HDLC,
                    InterfaceType.HDLC_WITH_MODE_E,
                ):
                    messages.append(GXDLMS.get_hdlc_frame(p.settings, frame_, reply))
                    if reply.position != len(reply):
                        frame_ = _api_value(p.settings, "get_next_send", "getNextSend")(
                            False
                        )
                elif (
                    _api_value(p.settings, "interface_type", "interfaceType")
                    == InterfaceType.PDU
                ):
                    messages.append(reply.array())
                    break
                else:
                    raise ValueError("InterfaceType")
            reply.clear()
            frame_ = 0
            if not p.data or p.data.position == p.data.size:
                break
        return messages

    getSnMessages = _deprecated_method(
        get_sn_messages, "getSnMessages", "get_sn_messages"
    )

    @classmethod
    @_canonical_api(
        "appendMultipleSNBlocks", "append_multiple_sn_blocks", "class", {}, "method"
    )
    def append_multiple_sn_blocks(cls, p, reply):
        """Execute the append multiple snblocks operation using the supplied protocol state."""
        ciphering = p.settings.cipher and (p.settings.cipher.security != Security.NONE or _general_signing.enabled(p.settings.cipher))
        hSize = len(reply) + 3
        if p.command in (Command.WRITE_REQUEST, Command.READ_REQUEST):
            hSize += 1 + _GXCommon.get_object_count_size_in_bytes(p.count)
        maxSize = _api_value(p.settings, "max_pdu_size", "maxPduSize") - hSize
        if ciphering:
            maxSize -= GXDLMS._protection_size(p.settings.cipher)
            if _api_value(p.settings, "interface_type", "interfaceType") in (
                InterfaceType.HDLC,
                InterfaceType.HDLC_WITH_MODE_E,
            ):
                maxSize -= 3
        maxSize -= _GXCommon.get_object_count_size_in_bytes(maxSize)
        if reply.available() > maxSize:
            _api_value(reply, "set_uint8", "setUInt8")(0)
        else:
            _api_value(reply, "set_uint8", "setUInt8")(1)
            maxSize = reply.available()
        _api_value(reply, "set_uint16", "setUInt16")(
            _api_value(p, "block_index", "blockIndex")
        )
        if p.command == Command.WRITE_REQUEST:
            _api_slot(p, "block_index", "blockIndex").value = (
                _api_value(p, "block_index", "blockIndex") + 1
            )
            _GXCommon.set_object_count(p.count, reply)
            _api_value(reply, "set_uint8", "setUInt8")(DataType.OCTET_STRING)
        elif p.command == Command.READ_REQUEST:
            _api_slot(p, "block_index", "blockIndex").value = (
                _api_value(p, "block_index", "blockIndex") + 1
            )
        _GXCommon.set_object_count(maxSize, reply)
        return maxSize

    appendMultipleSNBlocks = _deprecated_method(
        append_multiple_sn_blocks, "appendMultipleSNBlocks", "append_multiple_sn_blocks"
    )

    @classmethod
    @_canonical_api("getSNPdu", "get_sn_pdu", "class", {}, "method")
    def get_sn_pdu(cls, p, reply):
        """Return the current snpdu value."""
        ciphering = (
            p.settings.cipher
            and (p.settings.cipher.security != Security.NONE or _general_signing.enabled(p.settings.cipher))
            and p.command != Command.AARQ
            and p.command != Command.AARE
        )
        if not ciphering and (
            _api_value(p.settings, "interface_type", "interfaceType")
            in (InterfaceType.HDLC, InterfaceType.HDLC_WITH_MODE_E)
        ):
            if _api_value(p.settings, "is_server", "isServer"):
                reply.set(_GXCommon.LLC_REPLY_BYTES)
            elif not reply:
                reply.set(_GXCommon.LLC_SEND_BYTES)
        cnt = 0
        cipherSize = 0
        if ciphering:
            cipherSize = GXDLMS._protection_size(p.settings.cipher)
        if p.data:
            cnt = p.data.size - p.data.position
        if p.command == Command.INFORMATION_REPORT:
            _api_value(reply, "set_uint8", "setUInt8")(p.command)
            if not p.time:
                _api_value(reply, "set_uint8", "setUInt8")(DataType.NONE)
            else:
                pos = len(reply)
                _GXCommon.set_data(p.settings, reply, DataType.OCTET_STRING, p.time)
                reply.move(pos + 1, pos, len(reply) - pos - 1)
            _GXCommon.set_object_count(p.count, reply)
            reply.set(_api_value(p, "attribute_descriptor", "attributeDescriptor"))
        elif p.command not in (Command.AARQ, Command.AARE):
            _api_value(reply, "set_uint8", "setUInt8")(p.command)
            if p.count != 0xFF:
                _GXCommon.set_object_count(p.count, reply)
            if _api_value(p, "request_type", "requestType") != 0xFF:
                _api_value(reply, "set_uint8", "setUInt8")(
                    _api_value(p, "request_type", "requestType")
                )
            reply.set(_api_value(p, "attribute_descriptor", "attributeDescriptor"))
            if not _api_value(p, "multiple_blocks", "multipleBlocks"):
                _api_slot(p, "multiple_blocks", "multipleBlocks").value = len(
                    reply
                ) + cipherSize + cnt > _api_value(
                    p.settings, "max_pdu_size", "maxPduSize"
                )
                if _api_value(p, "multiple_blocks", "multipleBlocks"):
                    reply.size = 0
                    if not ciphering and (
                        _api_value(p.settings, "interface_type", "interfaceType")
                        in (InterfaceType.HDLC, InterfaceType.HDLC_WITH_MODE_E)
                    ):
                        if _api_value(p.settings, "is_server", "isServer"):
                            reply.set(_GXCommon.LLC_REPLY_BYTES)
                        elif not reply:
                            reply.set(_GXCommon.LLC_SEND_BYTES)
                    if p.command == Command.WRITE_REQUEST:
                        _api_slot(p, "request_type", "requestType").value = (
                            VariableAccessSpecification.WRITE_DATA_BLOCK_ACCESS
                        )
                    elif p.command == Command.READ_REQUEST:
                        _api_slot(p, "request_type", "requestType").value = (
                            VariableAccessSpecification.READ_DATA_BLOCK_ACCESS
                        )
                    elif p.command == Command.READ_RESPONSE:
                        _api_slot(p, "request_type", "requestType").value = (
                            SingleReadResponse.DATA_BLOCK_RESULT
                        )
                    else:
                        raise ValueError("Invalid command.")
                    _api_value(reply, "set_uint8", "setUInt8")(p.command)
                    _api_value(reply, "set_uint8", "setUInt8")(1)
                    if _api_value(p, "request_type", "requestType") != 0xFF:
                        _api_value(reply, "set_uint8", "setUInt8")(
                            _api_value(p, "request_type", "requestType")
                        )
                    cnt = GXDLMS.append_multiple_sn_blocks(p, reply)
            else:
                cnt = GXDLMS.append_multiple_sn_blocks(p, reply)
        if p.data:
            reply.set(p.data, p.data.position, cnt)
        if p.data and p.data.position == p.data.size:
            p.settings.index = 0
            p.settings.count = 0
        if ciphering and p.command != Command.AARQ and p.command != Command.AARE:
            tmp = cls.cipher0(p, reply.array())
            reply.size = 0
            if _api_value(p.settings, "interface_type", "interfaceType") in (
                InterfaceType.HDLC,
                InterfaceType.HDLC_WITH_MODE_E,
            ):
                if _api_value(p.settings, "is_server", "isServer"):
                    reply.set(_GXCommon.LLC_REPLY_BYTES)
                elif not reply:
                    reply.set(_GXCommon.LLC_SEND_BYTES)
            reply.set(tmp)

    getSNPdu = _deprecated_method(get_sn_pdu, "getSNPdu", "get_sn_pdu")

    @classmethod
    @_canonical_api("getAddress", "get_address", "class", {}, "method")
    def get_address(cls, value, size):
        """Return the current address value."""
        if size < 2 and value < 0x80:
            return int((value << 1 | 1))
        if size < 4 and value < 0x4000:
            return int(((value & 0x3F80) << 2 | (value & 0x7F) << 1 | 1))
        if value < 0x10000000:
            return int(
                (
                    (value & 0xFE00000) << 4
                    | (value & 0x1FC000) << 3
                    | (value & 0x3F80) << 2
                    | (value & 0x7F) << 1
                    | 1
                )
            )
        raise ValueError("Invalid address.")

    getAddress = _deprecated_method(get_address, "getAddress", "get_address")

    @classmethod
    @_canonical_api("getAddressBytes", "get_address_bytes", "class", {}, "method")
    def get_address_bytes(cls, value, size):
        """Return the current address bytes value."""
        tmp = GXDLMS.get_address(value, size)
        bb = GXByteBuffer()
        if size == 1 or tmp < 0x100:
            _api_value(bb, "set_uint8", "setUInt8")(tmp)
        elif size == 2 or tmp < 0x10000:
            _api_value(bb, "set_uint16", "setUInt16")(tmp)
        elif size == 4 or tmp < 0x100000000:
            _api_value(bb, "set_uint32", "setUInt32")(tmp)
        else:
            raise ValueError("Invalid address type.")
        return bb.array()

    getAddressBytes = _deprecated_method(
        get_address_bytes, "getAddressBytes", "get_address_bytes"
    )

    @classmethod
    @_canonical_api("getWrapperFrame", "get_wrapper_frame", "class", {}, "method")
    def get_wrapper_frame(cls, settings, command, data):
        """Return the current wrapper frame value."""
        bb = GXByteBuffer()
        _api_value(bb, "set_uint16", "setUInt16")(1)
        if _api_value(settings, "is_server", "isServer"):
            _api_value(bb, "set_uint16", "setUInt16")(
                _api_value(settings, "server_address", "serverAddress")
            )
            if _api_value(
                settings, "push_client_address", "pushClientAddress"
            ) != 0 and command in (
                Command.DATA_NOTIFICATION,
                Command.EVENT_NOTIFICATION,
            ):
                _api_value(bb, "set_uint16", "setUInt16")(
                    _api_value(settings, "push_client_address", "pushClientAddress")
                )
            else:
                _api_value(bb, "set_uint16", "setUInt16")(
                    _api_value(settings, "client_address", "clientAddress")
                )
        else:
            _api_value(bb, "set_uint16", "setUInt16")(
                _api_value(settings, "client_address", "clientAddress")
            )
            _api_value(bb, "set_uint16", "setUInt16")(
                _api_value(settings, "server_address", "serverAddress")
            )
        if data is None:
            _api_value(bb, "set_uint16", "setUInt16")(0)
        else:
            _api_value(bb, "set_uint16", "setUInt16")(len(data))
            bb.set(data)
        if _api_value(settings, "is_server", "isServer"):
            if len(data) == data.position:
                data.clear()
            else:
                data.move(data.position, 0, len(data) - data.position)
                data.position = 0
        return bb.array()

    getWrapperFrame = _deprecated_method(
        get_wrapper_frame, "getWrapperFrame", "get_wrapper_frame"
    )

    @classmethod
    @_canonical_api("getHdlcFrame", "get_hdlc_frame", "class", {}, "method")
    def get_hdlc_frame(cls, settings, frame_, data):
        # pylint: disable=protected-access
        """Return the current hdlc frame value."""
        bb = GXByteBuffer()
        frameSize = 0
        len1 = 0
        primaryAddress = None
        secondaryAddress = None
        if _api_value(settings, "is_server", "isServer"):
            if (
                frame_ == 0x13
                and _api_value(settings, "push_client_address", "pushClientAddress")
                != 0
            ):
                primaryAddress = GXDLMS.get_address_bytes(
                    _api_value(settings, "push_client_address", "pushClientAddress"), 1
                )
            else:
                primaryAddress = GXDLMS.get_address_bytes(
                    _api_value(settings, "client_address", "clientAddress"), 1
                )
            secondaryAddress = GXDLMS.get_address_bytes(
                _api_value(settings, "server_address", "serverAddress"),
                _api_value(settings, "server_address_size", "serverAddressSize"),
            )
        else:
            primaryAddress = GXDLMS.get_address_bytes(
                _api_value(settings, "server_address", "serverAddress"),
                _api_value(settings, "server_address_size", "serverAddressSize"),
            )
            secondaryAddress = GXDLMS.get_address_bytes(
                _api_value(settings, "client_address", "clientAddress"), 1
            )
        _api_value(bb, "set_uint8", "setUInt8")(_GXCommon.HDLC_FRAME_START_END)
        frameSize = _api_value(settings.hdlc, "max_info_tx", "maxInfoTX")
        if data and data.position == 0:
            frameSize -= 3
        if not data:
            len1 = 0
            _api_value(bb, "set_uint8", "setUInt8")(0xA0)
        elif len(data) - data.position <= frameSize:
            len1 = len(data) - data.position
            _api_value(bb, "set_uint8", "setUInt8")(
                0xA0
                | (((len(secondaryAddress) + len(primaryAddress) + len1) >> 8) & 0x7)
            )
        else:
            len1 = frameSize
            _api_value(bb, "set_uint8", "setUInt8")(
                0xA8
                | (((len(secondaryAddress) + len(primaryAddress) + len1) >> 8) & 0x7)
            )
        if len1 == 0:
            _api_value(bb, "set_uint8", "setUInt8")(
                5 + len(secondaryAddress) + len(primaryAddress) + len1
            )
        else:
            _api_value(bb, "set_uint8", "setUInt8")(
                7 + len(secondaryAddress) + len(primaryAddress) + len1
            )
        bb.set(primaryAddress)
        bb.set(secondaryAddress)
        if frame_ == 0:
            _api_value(bb, "set_uint8", "setUInt8")(
                _api_value(settings, "get_next_send", "getNextSend")(True)
            )
        else:
            _api_value(bb, "set_uint8", "setUInt8")(frame_)
        crc = _GXFCS16.count_fcs16(bb._data, 1, bb.size - 1)
        _api_value(bb, "set_uint16", "setUInt16")(crc)
        if len1 != 0:
            bb.set(data, data.position, len1)
            crc = _GXFCS16.count_fcs16(bb._data, 1, len(bb) - 1)
            _api_value(bb, "set_uint16", "setUInt16")(crc)
        _api_value(bb, "set_uint8", "setUInt8")(_GXCommon.HDLC_FRAME_START_END)
        if _api_value(settings, "is_server", "isServer"):
            if data:
                if len(data) == data.position:
                    data.clear()
                else:
                    data.move(data.position, 0, len(data) - data.position)
                    data.position = 0
        return bb.array()

    getHdlcFrame = _deprecated_method(get_hdlc_frame, "getHdlcFrame", "get_hdlc_frame")

    @classmethod
    @_canonical_api(
        "getMacFrame",
        "get_mac_frame",
        "class",
        {"creditFields": "credit_fields"},
        "method",
    )
    def get_mac_frame(cls, settings, frame_, credit_fields, data):
        """Return the current mac frame value."""
        if _api_value(settings, "interface_type", "interfaceType") == InterfaceType.PLC:
            return cls.get_plc_frame(settings, credit_fields, data)
        return cls.get_mac_hdlc_frame(settings, frame_, credit_fields, data)

    getMacFrame = _deprecated_method(get_mac_frame, "getMacFrame", "get_mac_frame")

    @classmethod
    @_canonical_api(
        "getPlcFrame",
        "get_plc_frame",
        "class",
        {"creditFields": "credit_fields"},
        "method",
    )
    def get_plc_frame(cls, settings, credit_fields, data):
        """Return the current plc frame value."""
        frameSize = data.available()
        # Max frame size is 124 bytes.
        frameSize = min(frameSize, 134)
        # PAD Length.
        padLen = (36 - ((11 + frameSize) % 36)) % 36
        bb = GXByteBuffer()
        bb.capacity = 15 + frameSize + padLen
        # Add STX
        _api_value(bb, "set_uint8", "setUInt8")(2)
        # Length.
        _api_value(bb, "set_uint8", "setUInt8")((11 + frameSize))
        # Length.
        _api_value(bb, "set_uint8", "setUInt8")(0x50)
        # Add Credit fields.
        _api_value(bb, "set_uint8", "setUInt8")(credit_fields)
        # Add source and target MAC addresses.
        _api_value(bb, "set_uint8", "setUInt8")(settings.plc.MacSourceAddress >> 4)
        val = settings.plc.MacSourceAddress << 12
        val |= settings.plc.MacDestinationAddress & 0xFFF
        _api_value(bb, "set_uint16", "setUInt16")(val)
        _api_value(bb, "set_uint8", "setUInt8")(padLen)
        # Control byte.
        _api_value(bb, "set_uint8", "setUInt8")(PlcDataLinkData.REQUEST)
        _api_value(bb, "set_uint8", "setUInt8")(
            _api_value(settings, "server_address", "serverAddress")
        )
        _api_value(bb, "set_uint8", "setUInt8")(
            _api_value(settings, "client_address", "clientAddress")
        )
        bb.set(data, frameSize)
        # Add padding.
        while padLen != 0:
            _api_value(bb, "set_uint8", "setUInt8")(0)
            padLen = padLen - 1
        # Checksum.
        crc = _GXFCS16.count_fcs16(bb.array(), 0, bb.size)
        _api_value(bb, "set_uint16", "setUInt16")(crc)
        # Remove sent data in server side.
        if _api_value(settings, "is_server", "isServer"):
            if data.size == data.position:
                data.clear()
            else:
                data.move(data.position, 0, data.size - data.position)
                data.position = 0
        return bb.array()

    getPlcFrame = _deprecated_method(get_plc_frame, "getPlcFrame", "get_plc_frame")

    @classmethod
    @_canonical_api(
        "getMacHdlcFrame",
        "get_mac_hdlc_frame",
        "class",
        {"creditFields": "credit_fields"},
        "method",
    )
    def get_mac_hdlc_frame(cls, settings, frame_, credit_fields, data):
        """Return the current mac hdlc frame value."""
        if settings.Hdlc.MaxInfoTX > 126:
            settings.Hdlc.MaxInfoTX = 86
        bb = GXByteBuffer()
        # Lenght is updated last.
        _api_value(bb, "set_uint16", "setUInt16")(0)
        # Add  Credit fields.
        _api_value(bb, "set_uint8", "setUInt8")(credit_fields)
        # Add source and target MAC addresses.
        _api_value(bb, "set_uint8", "setUInt8")(settings.plc.macSourceAddress >> 4)
        val = settings.plc.macSourceAddress << 12
        val |= settings.plc.macDestinationAddress & 0xFFF
        _api_value(bb, "set_uint16", "setUInt16")(val)
        tmp = cls.get_hdlc_frame(settings, frame_, data, True)
        padLen = (36 - ((10 + len(tmp)) % 36)) % 36
        _api_value(bb, "set_uint8", "setUInt8")(padLen)
        bb.set(tmp)
        # Add padding.
        while padLen != 0:
            _api_value(bb, "set_uint8", "setUInt8")(0)
            padLen = padLen - 1

        # Checksum.
        crc = _GXFCS16.count_fcs24(bb.array(), 2, bb.size - 2 - padLen)
        _api_value(bb, "set_uint8", "setUInt8")(crc >> 16)
        _api_value(bb, "set_uint16", "setUInt16")(crc)
        # Add NC
        val = bb.size / 36
        if bb.size % 36 != 0:
            val = 1 + val
        if val == 1:
            val = PlcMacSubframes.ONE
        elif val == 2:
            val = PlcMacSubframes.TWO
        elif val == 3:
            val = PlcMacSubframes.THREE
        elif val == 4:
            val = PlcMacSubframes.FOUR
        elif val == 5:
            val = PlcMacSubframes.FIVE
        elif val == 6:
            val = PlcMacSubframes.SIX
        elif val == 7:
            val = PlcMacSubframes.SEVEN
        else:
            raise Exception("Data length is too high.")
        _api_value(bb, "set_uint16", "setUInt16")(0, val)
        return bb.array()

    getMacHdlcFrame = _deprecated_method(
        get_mac_hdlc_frame, "getMacHdlcFrame", "get_mac_hdlc_frame"
    )

    @classmethod
    @_canonical_api("getLLCBytes", "get_llc_bytes", "class", {}, "method")
    def get_llc_bytes(cls, server, data):
        """Return the current llcbytes value."""
        if server:
            return data.compare(_GXCommon.LLC_SEND_BYTES)
        return data.compare(_GXCommon.LLC_REPLY_BYTES)

    getLLCBytes = _deprecated_method(get_llc_bytes, "getLLCBytes", "get_llc_bytes")

    @classmethod
    @_canonical_api("getHdlcData", "get_hdlc_data", "class", {}, "method")
    def get_hdlc_data(cls, server, settings, reply, data, notify):
        # pylint:disable=too-many-arguments,too-many-locals,too-many-return-statements,
        # protected-access,broad-except
        """Return the current hdlc data value."""
        ch = 0
        pos = reply.position
        packetStartID = reply.position
        frameLen = 0
        crc = 0
        crcRead = 0
        if reply.size - reply.position < 9:
            data.complete = False
            if notify:
                notify.complete = False
            return 0
        data.complete = True
        if notify:
            notify.complete = True
        isNotify = False
        while pos < len(reply):
            ch = _api_value(reply, "get_uint8", "getUInt8")()
            if ch == _GXCommon.HDLC_FRAME_START_END:
                packetStartID = pos
                break
            pos += 1
        if reply.position == len(reply):
            data.complete = False
            if notify:
                notify.complete = False
            return 0
        frame_ = _api_value(reply, "get_uint8", "getUInt8")()
        if (frame_ & 0xF0) != 0xA0:
            reply.position = reply.position - 1
            return GXDLMS.get_hdlc_data(server, settings, reply, data, notify)
        if (frame_ & 0x7) != 0:
            frameLen = (frame_ & 0x7) << 8
        ch = _api_value(reply, "get_uint8", "getUInt8")()
        frameLen += ch
        if len(reply) - reply.position + 1 < frameLen:
            data.complete = False
            if notify:
                notify.complete = False
            reply.position = packetStartID
            return 0
        eopPos = frameLen + packetStartID + 1
        ch = _api_value(reply, "get_uint8", "getUInt8")(eopPos)
        if ch != _GXCommon.HDLC_FRAME_START_END:
            reply.position = reply.position - 2
            return GXDLMS.get_hdlc_data(server, settings, reply, data, notify)
        # Validate CRCs and the one-byte client address before changing link state.
        if data.xml is None:

            def discard():
                reply.position = eopPos + 1
                return GXDLMS.get_hdlc_data(server, settings, reply, data, notify)

            if _GXFCS16.count_fcs16(
                reply, packetStartID + 1, frameLen - 2
            ) != reply.get_uint16(packetStartID + frameLen - 1):
                return discard()
            control_index = packetStartID + 3
            lengths = []
            for _ in range(2):
                begin = control_index
                while control_index < eopPos and not reply.get_uint8(control_index) & 1:
                    control_index += 1
                control_index += 1
                lengths.append(control_index - begin)
            if any(length > 4 for length in lengths) or control_index >= eopPos - 2:
                return discard()
            if server and lengths[1] != 1:
                return discard()
            has_information = control_index + 3 < eopPos - 2
            if has_information and _GXFCS16.count_fcs16(
                reply, packetStartID + 1, control_index - packetStartID
            ) != reply.get_uint16(control_index + 1):
                return discard()
        addresses = [0, 0]
        try:
            ret = GXDLMS.check_hdlc_address(server, settings, reply, eopPos, addresses)
        except (ValueError, GXDLMSInsufficientDataException):
            ret = False
        if not ret:
            # If not notify.
            if not (
                reply.position < len(reply)
                and (
                    _api_value(reply, "get_uint8", "getUInt8")(reply.position) == 0x13
                    or _api_value(reply, "get_uint8", "getUInt8")(reply.position) == 0x3
                )
            ):
                reply.position = 1 + eopPos
                return GXDLMS.get_hdlc_data(server, settings, reply, data, notify)
            if notify:
                isNotify = True
                _api_slot(notify, "target_address", "targetAddress").value = addresses[
                    1
                ]
                _api_slot(notify, "source_address", "sourceAddress").value = addresses[
                    0
                ]
        # HDLC control fields
        cf = _api_value(reply, "get_uint8", "getUInt8")()
        if data.xml is None and not _api_value(settings, "check_frame", "checkFrame")(
            cf, data.xml
        ):
            reply.position = eopPos + 1
            return GXDLMS.get_hdlc_data(server, settings, reply, data, notify)
        if server and data.xml is None and (cf&1)==0 and eopPos-reply.position-4>settings.hdlc.max_info_rx:
            settings.hdlc_sequence_error=4
        if not isNotify and notify and cf in (0x13, 0x3):
            isNotify = True
            _api_slot(notify, "client_address", "clientAddress").value = addresses[1]
            _api_slot(notify, "server_address", "serverAddress").value = addresses[0]
        if (frame_ & 0x8) != 0:
            if isNotify:
                _api_slot(notify, "more_data", "moreData").value = (
                    _api_value(notify, "more_data", "moreData") | RequestTypes.FRAME
                )
            else:
                _api_slot(data, "more_data", "moreData").value = (
                    _api_value(data, "more_data", "moreData") | RequestTypes.FRAME
                )
        else:
            if isNotify:
                _api_slot(notify, "more_data", "moreData").value = (
                    _api_value(notify, "more_data", "moreData") & ~RequestTypes.FRAME
                )
            else:
                _api_slot(data, "more_data", "moreData").value = (
                    _api_value(data, "more_data", "moreData") & ~RequestTypes.FRAME
                )
        crc = _GXFCS16.count_fcs16(
            reply, packetStartID + 1, reply.position - packetStartID - 1
        )
        crcRead = _api_value(reply, "get_uint16", "getUInt16")()
        if crc != crcRead:
            if len(reply) - reply.position > 8:
                return GXDLMS.get_hdlc_data(server, settings, reply, data, notify)
            raise Exception("Wrong CRC.")
        if reply.position != packetStartID + frameLen + 1:
            crc = _GXFCS16.count_fcs16(reply, packetStartID + 1, frameLen - 2)
            crcRead = _api_value(reply, "get_uint16", "getUInt16")(
                packetStartID + frameLen - 1
            )
            if crc != crcRead:
                raise Exception("Wrong CRC.")
            if isNotify:
                _api_slot(notify, "packet_length", "packetLength").value = eopPos - 2
            else:
                _api_slot(data, "packet_length", "packetLength").value = eopPos - 2
        else:
            if isNotify:
                _api_slot(notify, "packet_length", "packetLength").value = (
                    reply.position + 1
                )
            else:
                _api_slot(data, "packet_length", "packetLength").value = (
                    reply.position + 1
                )
        if (
            cf != 0x13
            and cf != 0x3
            and (cf & HdlcFrameType.U_FRAME) == HdlcFrameType.U_FRAME
        ):
            if reply.position == packetStartID + frameLen + 1:
                _api_value(reply, "get_uint8", "getUInt8")()
            if cf == 0x97:
                data.error = ErrorCode.UNACCEPTABLE_FRAME
            elif cf == 0x1F:
                data.error = ErrorCode.DISCONNECT_MODE
            elif cf == 0x17:
                data.error = ErrorCode.DISCONNECT_MODE
            data.command = cf
        elif (
            cf != 0x13
            and cf != 0x3
            and (cf & HdlcFrameType.S_FRAME) == HdlcFrameType.S_FRAME
        ):
            tmp = (cf >> 2) & 0x3
            if tmp == HdlcControlFrame.REJECT:
                data.error = ErrorCode.REJECTED
            elif tmp == HdlcControlFrame.RECEIVE_NOT_READY:
                data.error = ErrorCode.RECEIVE_NOT_READY
            elif tmp == HdlcControlFrame.RECEIVE_READY:
                data.error = ErrorCode.OK
            if reply.position == packetStartID + frameLen + 1:
                _api_value(reply, "get_uint8", "getUInt8")()
        else:
            if reply.position == packetStartID + frameLen + 1:
                _api_value(reply, "get_uint8", "getUInt8")()
                if (cf & 0x1) == 0x1:
                    _api_slot(data, "more_data", "moreData").value = RequestTypes.FRAME
            else:
                if not GXDLMS.get_llc_bytes(server, reply):
                    GXDLMS.get_llc_bytes(not server, reply)
        return cf

    getHdlcData = _deprecated_method(get_hdlc_data, "getHdlcData", "get_hdlc_data")

    @classmethod
    @_canonical_api("getServerAddress", "get_server_address", "class", {}, "method")
    def get_server_address(cls, address, logical, physical):
        """Return the current server address value."""
        if address < 0x4000:
            logical[0] = address >> 7
            physical[0] = address & 0x7F
        else:
            logical[0] = address >> 14
            physical[0] = address & 0x3FFF

    getServerAddress = _deprecated_method(
        get_server_address, "getServerAddress", "get_server_address"
    )

    @classmethod
    @_canonical_api("checkHdlcAddress", "check_hdlc_address", "class", {}, "method")
    def check_hdlc_address(cls, server, settings, reply, index, addresses):
        # pylint: disable=too-many-arguments
        """Execute the check hdlc address operation using the supplied protocol state."""
        target = _GXCommon.get_hdlc_address(reply)
        source = _GXCommon.get_hdlc_address(reply)
        addresses[0] = source
        addresses[1] = target
        if server:
            if _api_value(settings, "server_address", "serverAddress") not in (
                0,
                target,
            ):
                if (
                    _api_value(reply, "get_uint8", "getUInt8")(reply.position)
                    == Command.SNRM
                ):
                    _api_slot(settings, "server_address", "serverAddress").value = (
                        target
                    )
                else:
                    raise ValueError(
                        "Server addresses do not match. It is "
                        + str(target)
                        + ". It should be "
                        + str(_api_value(settings, "server_address", "serverAddress"))
                        + "."
                    )
            else:
                _api_slot(settings, "server_address", "serverAddress").value = target
            if _api_value(settings, "client_address", "clientAddress") not in (
                0,
                source,
            ):
                if (
                    _api_value(reply, "get_uint8", "getUInt8")(reply.position)
                    == Command.SNRM
                ):
                    _api_slot(settings, "client_address", "clientAddress").value = (
                        source
                    )
                else:
                    raise ValueError(
                        "Client addresses do not match. It is "
                        + str(source)
                        + ". It should be "
                        + str(_api_value(settings, "client_address", "clientAddress"))
                        + "."
                    )
            else:
                _api_slot(settings, "client_address", "clientAddress").value = source
        else:
            if _api_value(settings, "client_address", "clientAddress") != target:
                if (
                    _api_value(settings, "client_address", "clientAddress") == source
                    and _api_value(settings, "server_address", "serverAddress")
                    == target
                ):
                    reply.position = index + 1
                # If client wants to know used client and server address.
                elif _api_value(settings, "client_address", "clientAddress") == 0 and (
                    _api_value(settings, "server_address", "serverAddress") == 0x7F
                    or _api_value(settings, "server_address", "serverAddress") == 0
                ):
                    return True
                return False
            # If All-station (Broadcast).
            if (
                _api_value(settings, "server_address", "serverAddress") != source
                and (_api_value(settings, "server_address", "serverAddress") and 0x7F)
                != 0x7F
                and (_api_value(settings, "server_address", "serverAddress") and 0x3FFF)
                != 0x3FFF
            ):
                readLogical = [0]
                readPhysical = [0]
                logical = [0]
                physical = [0]
                GXDLMS.get_server_address(source, readLogical, readPhysical)
                GXDLMS.get_server_address(
                    _api_value(settings, "server_address", "serverAddress"),
                    logical,
                    physical,
                )
                if readLogical[0] != logical[0] or readPhysical[0] != physical[0]:
                    return False
        return True

    checkHdlcAddress = _deprecated_method(
        check_hdlc_address, "checkHdlcAddress", "check_hdlc_address"
    )

    @classmethod
    def __getTcpData(cls, settings, buff, data, notify):
        """Extract a complete TCP/UDP wrapper frame from the received data."""
        target = data
        if len(buff) - buff.position < 8:
            target.complete = False
            return True
        isData = True
        pos = buff.position
        value = int()
        while buff.position < len(buff) - 1:
            value = _api_value(buff, "get_uint16", "getUInt16")()
            # pylint: disable=no-else-break
            if value == 1:
                if not GXDLMS.check_wrapper_address(settings, buff, data, notify):
                    target = notify
                    isData = False
                value = _api_value(buff, "get_uint16", "getUInt16")()
                compleate = not (len(buff) - buff.position) < value
                if compleate and (len(buff) - buff.position) != value:
                    print(
                        "Data length is "
                        + str(value)
                        + "and there are "
                        + str(len(buff) - buff.position)
                        + " bytes."
                    )
                target.complete = compleate
                if not compleate:
                    buff.position = pos
                else:
                    _api_slot(target, "packet_length", "packetLength").value = (
                        buff.position + value
                    )
                break
            else:
                buff.position = buff.position - 1
        return isData

    # Validate M-Bus checksum
    @classmethod
    def __validateCheckSum(cls, bb, count):
        """Validate the checksum of the supplied protocol frame."""
        value = 0
        pos = 0
        while pos < count:
            value += _api_value(bb, "get_uint8", "getUInt8")(bb.position + pos)
            pos = pos + 1
        return value & 0xFF == _api_value(bb, "get_uint8", "getUInt8")(
            bb.position + count
        )

    # Get data from wired M-Bus frame.
    @classmethod
    def __getWiredMBusData(cls, settings, buff, data):
        """Extract addressing and payload information from a wired M-Bus frame."""
        packetStartID = buff.position
        if _api_value(buff, "get_uint8", "getUInt8")() != 0x68 or buff.available() < 5:
            data.complete = False
            buff.position = buff.position - 1
        else:
            # L-field.
            len_ = _api_value(buff, "get_uint8", "getUInt8")()
            # L-field.
            if (
                _api_value(buff, "get_uint8", "getUInt8")() != len_
                or buff.available() < 3 + len_
                or _api_value(buff, "get_uint8", "getUInt8")() != 0x68
            ):
                data.complete = False
                buff.position = packetStartID
            else:
                crc = GXDLMS.__validateCheckSum(buff, len_)
                if not crc and not data.xml:
                    data.complete = False
                    buff.position = packetStartID
                else:
                    if not crc:
                        _api_value(data.xml, "append_comment", "appendComment")(
                            "Invalid checksum."
                        )
                    # Check EOP.
                    if (
                        _api_value(buff, "get_uint8", "getUInt8")(
                            buff.position + len_ + 1
                        )
                        != 0x16
                    ):
                        data.complete = False
                        buff.position = packetStartID
                        return
                    _api_slot(data, "packet_length", "packetLength").value = (
                        buff.position + len_
                    )
                    data.complete = True
                    # index = data.data.position
                    # Control field (C-Field)
                    tmp = _api_value(buff, "get_uint8", "getUInt8")()
                    cmd_ = MBusCommand(tmp & 0xF)
                    # Address (A-field)
                    id_ = _api_value(buff, "get_uint8", "getUInt8")()
                    # The Control Information Field (CI-field)
                    ci = _api_value(buff, "get_uint8", "getUInt8")()
                    if ci == 0x0:
                        _api_slot(data, "more_data", "moreData").value = (
                            _api_value(data, "more_data", "moreData")
                            or RequestTypes.FRAME
                        )
                    elif (ci >> 4) == (ci & 0xF):
                        # If this is the last telegram.
                        _api_slot(
                            data, "more_data", "moreData"
                        ).value &= ~RequestTypes.FRAME
                    # If M-Bus data header is present
                    if (tmp and 0x40) != 0:
                        # Message from primary(initiating) station
                        # Destination Transport Service Access Point
                        _api_slot(settings, "client_address", "clientAddress").value = (
                            _api_value(buff, "get_uint8", "getUInt8")()
                        )
                        # Source Transport Service Access Point
                        _api_slot(settings, "server_address", "serverAddress").value = (
                            _api_value(buff, "get_uint8", "getUInt8")()
                        )
                    else:
                        # Message from secondary (responding) station.
                        # Source Transport Service Access Point
                        _api_slot(settings, "server_address", "serverAddress").value = (
                            _api_value(buff, "get_uint8", "getUInt8")()
                        )
                        # Destination Transport Service Access Point
                        _api_slot(settings, "client_address", "clientAddress").value = (
                            _api_value(buff, "get_uint8", "getUInt8")()
                        )
                    if data.xml and data.xml.comments:
                        _api_value(data.xml, "append_comment", "appendComment")(
                            "Command: " + str(cmd_)
                        )
                        _api_value(data.xml, "append_comment", "appendComment")(
                            "A-Field: " + str(id_)
                        )
                        _api_value(data.xml, "append_comment", "appendComment")(
                            "CI-Field: " + str(ci)
                        )
                        if (tmp & 0x40) != 0:
                            _api_value(data.xml, "append_comment", "appendComment")(
                                "Primary station: "
                                + str(
                                    _api_value(
                                        settings, "server_address", "serverAddress"
                                    )
                                )
                            )
                            _api_value(data.xml, "append_comment", "appendComment")(
                                "Secondary station: "
                                + str(
                                    _api_value(
                                        settings, "client_address", "clientAddress"
                                    )
                                )
                            )
                        else:
                            _api_value(data.xml, "append_comment", "appendComment")(
                                "Primary station: "
                                + str(
                                    _api_value(
                                        settings, "client_address", "clientAddress"
                                    )
                                )
                            )
                            _api_value(data.xml, "append_comment", "appendComment")(
                                "Secondary station: "
                                + str(
                                    _api_value(
                                        settings, "server_address", "serverAddress"
                                    )
                                )
                            )

    @classmethod
    def __getWirelessMBusData(cls, settings, buff, data):
        """Extract addressing and payload information from a wireless M-Bus frame."""
        len_ = _api_value(buff, "get_uint8", "getUInt8")()
        # Some meters are counting length to frame size.
        if len(buff) < len_ - 1:
            data.complete = False
            buff.position = buff.position - 1
        else:
            # Some meters are counting length to frame size.
            if len(buff) < len_:
                len_ -= 1
            _api_slot(data, "packet_length", "packetLength").value = len_
            data.complete = True
            cmd = _api_value(buff, "get_uint8", "getUInt8")()
            manufacturerID = _api_value(buff, "get_uint16", "getUInt16")()
            man = _GXCommon.decrypt_manufacturer(manufacturerID)
            # id =
            _api_value(buff, "get_uint32", "getUInt32")()
            meterVersion = _api_value(buff, "get_uint8", "getUInt8")()
            type_ = _api_value(buff, "get_uint8", "getUInt8")()
            ci = _api_value(buff, "get_uint8", "getUInt8")()
            # frameId =
            _api_value(buff, "get_uint8", "getUInt8")()
            # state =
            _api_value(buff, "get_uint8", "getUInt8")()
            configurationWord = _api_value(buff, "get_uint16", "getUInt16")()
            encryption = MBusEncryptionMode(configurationWord & 7)
            _api_slot(settings, "client_address", "clientAddress").value = _api_value(
                buff, "get_uint8", "getUInt8"
            )()
            _api_slot(settings, "server_address", "serverAddress").value = _api_value(
                buff, "get_uint8", "getUInt8"
            )()
            if data.xml and data.xml.comments:
                _api_value(data.xml, "append_comment", "appendComment")(
                    "Command: " + cmd
                )
                _api_value(data.xml, "append_comment", "appendComment")(
                    "Manufacturer: " + man
                )
                _api_value(data.xml, "append_comment", "appendComment")(
                    "Meter Version: " + meterVersion
                )
                _api_value(data.xml, "append_comment", "appendComment")(
                    "Meter Type: " + type_
                )
                _api_value(data.xml, "append_comment", "appendComment")(
                    "Control Info: " + ci
                )
                _api_value(data.xml, "append_comment", "appendComment")(
                    "Encryption: " + encryption
                )
            elif settings.mBus:
                _api_slot(settings.mBus, "manufacturer_id", "manufacturerId").value = (
                    _GXCommon.decrypt_manufacturer(manufacturerID)
                )
                settings.mBus.version = meterVersion
                settings.mBus.meterType = type_

    # Get data from S-FSK PLC frame.
    @classmethod
    def __getPlcData(cls, settings, buff, data):
        # pylint: disable=too-many-locals
        """Extract addressing and payload information from a PLC frame."""
        if buff.available() < 9:
            data.complete = False
            return
        packetStartID = buff.position
        # Find STX.
        pos = buff.position
        while pos < buff.size:
            stx = _api_value(buff, "get_uint8", "getUInt8")()
            if stx == 2:
                packetStartID = pos
                break
            pos = pos + 1
        # Not a PLC frame.
        if buff.position == buff.size:
            # Not enough data to parse
            data.complete = False
            buff.position = packetStartID
            return
        len_ = _api_value(buff, "get_uint8", "getUInt8")()
        index = buff.position
        if buff.available() < len_:
            data.complete = False
            buff.position = buff.position - 2
        else:
            _api_value(buff, "get_uint8", "getUInt8")()
            # Credit fields.  IC, CC, DC
            # credit =
            _api_value(buff, "get_uint8", "getUInt8")()
            # MAC Addresses.
            mac = buff.getUInt24()
            # SA.
            macSa = mac >> 12
            # DA.
            macDa = mac and 0xFFF
            # PAD length.
            padLen = _api_value(buff, "get_uint8", "getUInt8")()
            if buff.size < len_ + padLen + 2:
                data.complete = False
                buff.position = buff.position - (index + 6)
            else:
                # DL.Data.request
                ch = _api_value(buff, "get_uint8", "getUInt8")()
                if ch != PlcDataLinkData.REQUEST:
                    raise Exception(
                        "Parsing MAC LLC data failed. Invalid DataLink data request."
                    )
                # da =
                _api_value(buff, "get_uint8", "getUInt8")()
                # sa =
                _api_value(buff, "get_uint8", "getUInt8")()
                if settings.IsServer:
                    data.complete = data.xml or (
                        macDa
                        in (
                            PlcDestinationAddress.ALL_PHYSICAL,
                            settings.plc.macSourceAddress,
                        )
                        and macSa
                        in (
                            PlcSourceAddress.INITIATOR,
                            settings.plc.macDestinationAddress,
                        )
                    )
                    _api_slot(data, "source_address", "sourceAddress").value = macDa
                    _api_slot(data, "target_address", "targetAddress").value = macSa
                else:
                    data.complete = data.xml or (
                        macDa
                        in (
                            PlcDestinationAddress.ALL_PHYSICAL,
                            PlcSourceAddress.INITIATOR,
                            settings.plc.macDestinationAddress,
                        )
                    )
                    _api_slot(data, "target_address", "targetAddress").value = macDa
                    _api_slot(data, "source_address", "sourceAddress").value = macSa
                # Skip padding.
                if data.complete:
                    crcCount = _GXFCS16.count_fcs16(buff.data, 0, len_ + padLen)
                    crc = _api_value(buff, "get_uint16", "getUInt16")(len_ + padLen)
                    # Check CRC.
                    if crc != crcCount:
                        if not data.xml:
                            raise Exception("Invalid data checksum.")
                        _api_value(data.xml, "append_comment", "appendComment")(
                            "Invalid data checksum."
                        )
                    _api_slot(data, "packet_length", "packetLength").value = len_
                else:
                    buff.position = packetStartID

    # Get data from S-FSK PLC Hdlc frame.
    @classmethod
    def __getPlcHdlcData(cls, settings, buff, data):
        """Extract the HDLC payload carried by a PLC frame."""
        if buff.available() < 2:
            data.complete = False
            return 0
        frame = 0
        # SN field.
        frameLen = GXDLMS.get_plc_sfsk_frame_size(buff)
        if frameLen == 0:
            raise Exception("Invalid PLC frame size.")
        if buff.Available < frameLen:
            data.complete = False
        else:
            buff.position = buff.position + 2
            index = buff.position
            # Credit fields.  IC, CC, DC
            # credit =
            _api_value(buff, "get_uint8", "getUInt8")()
            # MAC Addresses.
            mac = buff.getUInt24()
            # SA.
            sa = mac >> 12
            # DA.
            da = mac & 0xFFF
            if _api_value(settings, "is_server", "isServer"):
                data.complete = data.xml or (
                    da
                    in (
                        PlcDestinationAddress.ALL_PHYSICAL,
                        settings.plc.macSourceAddress,
                    )
                    and sa
                    in (
                        PlcHdlcSourceAddress.INITIATOR,
                        settings.plc.macDestinationAddress,
                    )
                )
                _api_slot(data, "source_address", "sourceAddress").value = da
                _api_slot(data, "target_address", "targetAddress").value = sa
            else:
                data.complete = data.xml or da in (
                    PlcHdlcSourceAddress.INITIATOR,
                    settings.plc.macDestinationAddress,
                )
                _api_slot(data, "target_address", "targetAddress").value = sa
                _api_slot(data, "source_address", "sourceAddress").value = da
            if data.IsComplete:
                # PAD length.
                padLen = _api_value(buff, "get_uint8", "getUInt8")()
                frame = GXDLMS.get_hdlc_data(
                    _api_value(settings, "is_server", "isServer"),
                    settings,
                    buff,
                    data,
                    None,
                )
                GXDLMS.get_data_from_frame(buff, data, True)
                buff.position = buff.position + padLen
                crcCount = _GXFCS16.count_fcs24(buff.data, index, buff.position - index)
                crc = buff.getUInt24(buff.Position)
                # Check CRC.
                if crc != crcCount:
                    if not data.xml:
                        raise Exception("Invalid data checksum.")
                    _api_value(data.xml, "append_comment", "appendComment")(
                        "Invalid data checksum."
                    )
                _api_slot(data, "packet_length", "packetLength").value = (
                    2 + buff.position - index
                )
            else:
                buff.position = buff.position + (frameLen - index - 4)
        return frame

    # Check is this wireless M-Bus message.
    @classmethod
    @_canonical_api(
        "isWirelessMBusData", "is_wireless_m_bus_data", "class", {}, "method"
    )
    def is_wireless_m_bus_data(cls, buff):
        """Check is this wireless M-Bus message."""
        if len(buff) - buff.position < 2:
            return False
        cmd = _api_value(buff, "get_uint8", "getUInt8")(buff.position + 1)
        return cmd in (MBusCommand.SND_NR, MBusCommand.SND_UD, MBusCommand.RSP_UD)

    isWirelessMBusData = _deprecated_method(
        is_wireless_m_bus_data, "isWirelessMBusData", "is_wireless_m_bus_data"
    )

    # Check is this wired M-Bus message.
    @classmethod
    @_canonical_api("isWiredMBusData", "is_wired_m_bus_data", "class", {}, "method")
    def is_wired_m_bus_data(cls, buff):
        """Check is this wired M-Bus message."""
        if len(buff) - buff.position < 1:
            return False
        return _api_value(buff, "get_uint8", "getUInt8")(buff.position) == 0x68

    isWiredMBusData = _deprecated_method(
        is_wired_m_bus_data, "isWiredMBusData", "is_wired_m_bus_data"
    )

    # Check is this PLC S-FSK message.
    # buff: Received data.
    # Returns S-FSK frame size in bytes.
    @classmethod
    @_canonical_api(
        "getPlcSfskFrameSize", "get_plc_sfsk_frame_size", "class", {}, "method"
    )
    def get_plc_sfsk_frame_size(cls, buff):
        """Check is this PLC S-FSK message. buff: Received data. Returns S-FSK frame size in bytes."""
        ret = 0
        if not buff.size - buff.position < 2:
            len_ = _api_value(buff, "get_uint16", "getUInt16")(buff.position)
            if len_ == int(PlcMacSubframes.ONE):
                ret = 36
            elif len_ == int(PlcMacSubframes.TWO):
                ret = 2 * 36
            elif len_ == int(PlcMacSubframes.THREE):
                ret = 3 * 36
            elif len_ == int(PlcMacSubframes.FOUR):
                ret = 4 * 36
            elif len_ == int(PlcMacSubframes.FIVE):
                ret = 5 * 36
            elif len_ == int(PlcMacSubframes.SIX):
                ret = 6 * 36
            elif len_ == int(PlcMacSubframes.SEVEN):
                ret = 7 * 36
        return ret

    getPlcSfskFrameSize = _deprecated_method(
        get_plc_sfsk_frame_size, "getPlcSfskFrameSize", "get_plc_sfsk_frame_size"
    )

    @classmethod
    @_canonical_api(
        "checkWrapperAddress", "check_wrapper_address", "class", {}, "method"
    )
    def check_wrapper_address(cls, settings, buff, data, notify):
        """Execute the check wrapper address operation using the supplied protocol state."""
        ret = True
        value = 0
        if _api_value(settings, "is_server", "isServer"):
            value = _api_value(buff, "get_uint16", "getUInt16")()
            _api_slot(data, "source_address", "sourceAddress").value = value
            # Check that client addresses match.
            if (
                not data.xml
                and _api_value(settings, "client_address", "clientAddress") != 0
                and _api_value(settings, "client_address", "clientAddress") != value
            ):
                raise Exception(
                    "Source addresses do not match. It is "
                    + str(value)
                    + ". It should be "
                    + str(_api_value(settings, "client_address", "clientAddress"))
                    + "."
                )
            _api_slot(settings, "client_address", "clientAddress").value = value
            value = _api_value(buff, "get_uint16", "getUInt16")()
            _api_slot(data, "target_address", "targetAddress").value = value
            if (
                not data.xml
                and _api_value(settings, "server_address", "serverAddress") != 0
                and _api_value(settings, "server_address", "serverAddress") != value
            ):
                raise Exception(
                    "Destination addresses do not match. It is "
                    + str(value)
                    + ". It should be "
                    + str(_api_value(settings, "server_address", "serverAddress"))
                    + "."
                )
            _api_slot(settings, "server_address", "serverAddress").value = value
        else:
            value = _api_value(buff, "get_uint16", "getUInt16")()
            _api_slot(data, "target_address", "targetAddress").value = value
            if (
                _api_value(settings, "client_address", "clientAddress") != 0
                and _api_value(settings, "server_address", "serverAddress") != value
            ):
                if notify is None:
                    raise Exception(
                        "Source addresses do not match. It is "
                        + str(value)
                        + ". It should be "
                        + str(_api_value(settings, "server_address", "serverAddress"))
                        + "."
                    )
                _api_slot(notify, "source_address", "sourceAddress").value = value
                ret = False
            else:
                _api_slot(settings, "server_address", "serverAddress").value = value
            value = _api_value(buff, "get_uint16", "getUInt16")()
            _api_slot(data, "source_address", "sourceAddress").value = value
            if (
                not data.xml
                and _api_value(settings, "client_address", "clientAddress") != 0
                and _api_value(settings, "client_address", "clientAddress") != value
            ):
                if notify is None:
                    raise Exception(
                        "Destination addresses do not match. It is "
                        + str(value)
                        + ". It should be "
                        + str(_api_value(settings, "client_address", "clientAddress"))
                        + "."
                    )
                ret = False
                _api_slot(notify, "target_address", "targetAddress").value = value
            else:
                _api_slot(settings, "client_address", "clientAddress").value = value
        return ret

    checkWrapperAddress = _deprecated_method(
        check_wrapper_address, "checkWrapperAddress", "check_wrapper_address"
    )

    @classmethod
    @_canonical_api(
        "readResponseDataBlockResult",
        "read_response_data_block_result",
        "class",
        {},
        "method",
    )
    def read_response_data_block_result(cls, settings, reply, index):
        """Execute the read response data block result operation using the supplied protocol state."""
        reply.error = 0
        data = reply.data
        lastBlock = _api_value(data, "get_uint8", "getUInt8")()
        number = _api_value(data, "get_uint16", "getUInt16")()
        blockLength = _GXCommon.get_object_count(data)
        if lastBlock == 0:
            _api_slot(reply, "more_data", "moreData").value = RequestTypes(
                _api_value(reply, "more_data", "moreData") | RequestTypes.DATABLOCK
            )
        else:
            _api_slot(reply, "more_data", "moreData").value = RequestTypes(
                _api_value(reply, "more_data", "moreData") & ~RequestTypes.DATABLOCK
            )
        if number != 1 and _api_value(settings, "block_index", "blockIndex") == 1:
            _api_value(settings, "set_block_index", "setBlockIndex")(number)
        expectedIndex = _api_value(settings, "block_index", "blockIndex")
        if number != expectedIndex:
            raise ValueError(
                "Invalid Block number. It is "
                + str(number)
                + " and it should be "
                + str(expectedIndex)
                + "."
            )
        if (_api_value(reply, "more_data", "moreData") & RequestTypes.FRAME) != 0:
            GXDLMS.get_data_from_block(data, index)
            return False
        if blockLength != data.size - data.position:
            raise ValueError("Invalid block length.")
        reply.command = Command.NONE
        if reply.xml:
            data.strip()
            _api_value(reply.xml, "append_start_tag", "appendStartTag")(
                Command.READ_RESPONSE, SingleReadResponse.DATA_BLOCK_RESULT
            )
            _api_value(reply.xml, "append_line", "appendLine")(
                TranslatorTags.LAST_BLOCK,
                None,
                _api_value(reply.xml, "integer_to_hex", "integerToHex")(lastBlock, 2),
            )
            _api_value(reply.xml, "append_line", "appendLine")(
                TranslatorTags.BLOCK_NUMBER,
                None,
                _api_value(reply.xml, "integer_to_hex", "integerToHex")(number, 4),
            )
            _api_value(reply.xml, "append_line", "appendLine")(
                TranslatorTags.RAW_DATA,
                None,
                _api_value(data, "to_hex", "toHex")(False, 0, data.size),
            )
            _api_value(reply.xml, "append_end_tag", "appendEndTag")(
                Command.READ_RESPONSE, SingleReadResponse.DATA_BLOCK_RESULT
            )
            return False
        GXDLMS.get_data_from_block(reply.data, index)
        reply.setTotalCount(0)
        if reply.getMoreData() == RequestTypes.NONE:
            _api_value(settings, "reset_block_index", "resetBlockIndex")()
        return True

    readResponseDataBlockResult = _deprecated_method(
        read_response_data_block_result,
        "readResponseDataBlockResult",
        "read_response_data_block_result",
    )

    @classmethod
    @_canonical_api("handleReadResponse", "handle_read_response", "class", {}, "method")
    def handle_read_response(cls, settings, reply, index):
        """Execute the handle read response operation using the supplied protocol state."""
        data = reply.data
        pos = 0
        cnt = _api_value(reply, "get_total_count", "getTotalCount")()
        first = (
            cnt == 0
            or _api_value(reply, "command_type", "commandType")
            == SingleReadResponse.DATA_BLOCK_RESULT
        )
        if first:
            cnt = _GXCommon.get_object_count(reply.data)
            _api_slot(reply, "total_count", "totalCount").value = cnt
        type_ = 0
        values = None
        if cnt != 1:
            # Parse data after all data is received when readlist is used.
            if _api_value(reply, "is_more_data", "isMoreData")():
                GXDLMS.get_data_from_block(reply.data, 0)
                return False
            if not first:
                reply.data.position = 0
                first = True
            values = []
            if isinstance(reply.value, list):
                values.append(reply.value)
            reply.value = None
        if reply.xml:
            _api_value(reply.xml, "append_start_tag", "appendStartTag")(
                Command.READ_RESPONSE,
                "Qty",
                _api_value(reply.xml, "integer_to_hex", "integerToHex")(cnt, 2),
            )
        while pos != cnt:
            if first:
                type_ = _api_value(data, "get_uint8", "getUInt8")()
                _api_slot(reply, "command_type", "commandType").value = type_
            else:
                type_ = _api_value(reply, "command_type", "commandType")
            standardXml = (
                reply.xml
                and _api_value(reply.xml, "output_type", "outputType")
                == TranslatorOutputType.STANDARD_XML
            )
            if type_ == SingleReadResponse.DATA:
                reply.error = 0
                if reply.xml:
                    if standardXml:
                        _api_value(reply.xml, "append_start_tag", "appendStartTag")(
                            TranslatorTags.CHOICE
                        )
                    _api_value(reply.xml, "append_start_tag", "appendStartTag")(
                        Command.READ_RESPONSE, SingleReadResponse.DATA
                    )
                    di = _GXDataInfo()
                    di.xml = reply.xml
                    _GXCommon.get_data(settings, reply.data, di)
                    _api_value(reply.xml, "append_end_tag", "appendEndTag")(
                        Command.READ_RESPONSE, SingleReadResponse.DATA
                    )
                    if standardXml:
                        _api_value(reply.xml, "append_end_tag", "appendEndTag")(
                            TranslatorTags.CHOICE
                        )
                elif cnt == 1:
                    GXDLMS.get_data_from_block(reply.data, 0)
                else:
                    _api_slot(reply, "read_position", "readPosition").value = (
                        data.position
                    )
                    GXDLMS.get_value_from_data(settings, reply)
                    data.position = _api_value(reply, "read_position", "readPosition")
                    values.append(reply.value)
                    reply.value = None
            elif type_ == SingleReadResponse.DATA_ACCESS_ERROR:
                reply.error = _api_value(data, "get_uint8", "getUInt8")()
                if reply.xml:
                    if standardXml:
                        _api_value(reply.xml, "append_start_tag", "appendStartTag")(
                            TranslatorTags.CHOICE
                        )
                    _api_value(reply.xml, "append_line", "appendLine")(
                        Command.READ_RESPONSE << 8
                        | SingleReadResponse.DATA_ACCESS_ERROR,
                        None,
                        GXDLMS.error_code_to_string(
                            _api_value(reply.xml, "output_type", "outputType"),
                            reply.error,
                        ),
                    )
                    if standardXml:
                        _api_value(reply.xml, "append_end_tag", "appendEndTag")(
                            TranslatorTags.CHOICE
                        )
            elif type_ == SingleReadResponse.DATA_BLOCK_RESULT:
                if not GXDLMS.read_response_data_block_result(settings, reply, index):
                    if reply.xml:
                        _api_value(reply.xml, "append_end_tag", "appendEndTag")(
                            Command.READ_RESPONSE
                        )
                    return False
            elif type_ == SingleReadResponse.BLOCK_NUMBER:
                number = _api_value(data, "get_uint16", "getUInt16")()
                if number != _api_value(settings, "block_index", "blockIndex"):
                    raise ValueError(
                        "Invalid Block number. It is "
                        + str(number)
                        + " and it should be "
                        + str(_api_value(settings, "block_index", "blockIndex"))
                        + "."
                    )
                _api_value(settings, "increase_block_index", "increaseBlockIndex")()
                _api_slot(reply, "more_data", "moreData").value = RequestTypes(
                    _api_value(reply, "more_data", "moreData") | RequestTypes.DATABLOCK
                )
            else:
                raise Exception("HandleReadResponse failed. Invalid tag.")
            pos += 1
        if reply.xml:
            _api_value(reply.xml, "append_end_tag", "appendEndTag")(
                Command.READ_RESPONSE
            )
            return True
        if values:
            reply.value = values
        return cnt == 1

    handleReadResponse = _deprecated_method(
        handle_read_response, "handleReadResponse", "handle_read_response"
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
    @_canonical_api(
        "handleActionResponseNormal",
        "handle_action_response_normal",
        "class",
        {},
        "method",
    )
    def handle_action_response_normal(cls, settings, data):
        """Execute the handle action response normal operation using the supplied protocol state."""
        ret = _api_value(data.data, "get_uint8", "getUInt8")()
        if ret != 0:
            data.error = ret
        if data.xml:
            if (
                _api_value(data.xml, "output_type", "outputType")
                == TranslatorOutputType.STANDARD_XML
            ):
                _api_value(data.xml, "append_start_tag", "appendStartTag")(
                    TranslatorTags.SINGLE_RESPONSE
                )
            _api_value(data.xml, "append_line", "appendLine")(
                TranslatorTags.RESULT,
                None,
                GXDLMS.error_code_to_string(
                    _api_value(data.xml, "output_type", "outputType"), data.error
                ),
            )
        _api_value(settings, "reset_block_index", "resetBlockIndex")()
        if data.data.position < data.data.size:
            ret = _api_value(data.data, "get_uint8", "getUInt8")()
            if ret == 0:
                GXDLMS.get_data_from_block(data.data, 0)
            elif ret == 1:
                ret = int(_api_value(data.data, "get_uint8", "getUInt8")())
                if ret != 0:
                    data.error = _api_value(data.data, "get_uint8", "getUInt8")()
                    if ret == 9 and _api_value(data, "get_error", "getError")() == 16:
                        data.data.position = data.data.position - 2
                        GXDLMS.get_data_from_block(data.data, 0)
                        data.error = 0
                        ret = 0
                else:
                    GXDLMS.get_data_from_block(data.data, 0)
            else:
                raise Exception("HandleActionResponseNormal failed. " + "Invalid tag.")
            if data.xml and (ret != 0 or data.data.position < data.data.size):
                _api_value(data.xml, "append_start_tag", "appendStartTag")(
                    TranslatorTags.RETURN_PARAMETERS
                )
                if ret != 0:
                    _api_value(data.xml, "append_line", "appendLine")(
                        TranslatorTags.DATA_ACCESS_ERROR,
                        None,
                        GXDLMS.error_code_to_string(
                            _api_value(data.xml, "output_type", "outputType"),
                            data.error,
                        ),
                    )
                else:
                    _api_value(data.xml, "append_start_tag", "appendStartTag")(
                        Command.READ_RESPONSE, SingleReadResponse.DATA
                    )
                    di = _GXDataInfo()
                    di.xml = data.xml
                    _GXCommon.get_data(settings, data.data, di)
                    _api_value(data.xml, "append_end_tag", "appendEndTag")(
                        Command.READ_RESPONSE, SingleReadResponse.DATA
                    )
                _api_value(data.xml, "append_end_tag", "appendEndTag")(
                    TranslatorTags.RETURN_PARAMETERS
                )
                if (
                    _api_value(data.xml, "output_type", "outputType")
                    == TranslatorOutputType.STANDARD_XML
                ):
                    _api_value(data.xml, "append_end_tag", "appendEndTag")(
                        TranslatorTags.SINGLE_RESPONSE
                    )

    handleActionResponseNormal = _deprecated_method(
        handle_action_response_normal,
        "handleActionResponseNormal",
        "handle_action_response_normal",
    )

    @classmethod
    @_canonical_api(
        "handleActionResponseWithBlock",
        "handle_action_response_with_block",
        "class",
        {},
        "method",
    )
    def handle_action_response_with_block(cls, settings, reply, index):
        """Execute the handle action response with block operation using the supplied protocol state."""
        ret = True
        ch = _api_value(reply.data, "get_uint8", "getUInt8")()
        if reply.xml:
            # Result start tag.
            _api_value(reply.xml, "append_start_tag", "appendStartTag")(
                TranslatorTags.P_BLOCK
            )
            # LastBlock
            _api_value(reply.xml, "append_line", "appendLine")(
                TranslatorTags.LAST_BLOCK,
                None,
                _api_value(reply.xml, "integer_to_hex", "integerToHex")(ch, 2),
            )
        if ch == 0:
            _api_slot(reply, "more_data", "moreData").value = (
                _api_value(reply, "more_data", "moreData") | RequestTypes.DATABLOCK
            )
        else:
            _api_slot(reply, "more_data", "moreData").value = (
                _api_value(reply, "more_data", "moreData") & ~RequestTypes.DATABLOCK
            )
        # Get Block number.
        number = _api_value(reply.data, "get_uint32", "getUInt32")()
        if reply.xml:
            # BlockNumber
            reply.xml.AppendLine(
                TranslatorTags.BLOCK_NUMBER,
                None,
                _api_value(reply.xml, "integer_to_hex", "integerToHex")(number, 8),
            )
        else:
            # Update initial block index.  This is critical if message is send
            # and received in multiple blocks.
            if number == 1:
                _api_value(settings, "reset_block_index", "resetBlockIndex")()
            if number != _api_value(settings, "block_index", "blockIndex"):
                raise ValueError(
                    "Invalid Block number. It is "
                    + str(number)
                    + " and it should be "
                    + str(settings.BlockIndex)
                    + "."
                )
        # Note!  There is no status!!
        if reply.xml:
            if reply.data.available() != 0:
                # Get data size.
                blockLength = _GXCommon.get_object_count(reply.data)
                # if whole block is read.
                if (
                    _api_value(reply, "more_data", "moreData") & RequestTypes.FRAME
                ) == 0:
                    # Check Block length.
                    if blockLength > reply.data.available():
                        _api_value(reply.xml, "append_comment", "appendComment")(
                            "Block is not complete."
                            + str(reply.data.available())
                            + "/"
                            + str(blockLength)
                            + "."
                        )
                _api_value(reply.xml, "append_line", "appendLine")(
                    TranslatorTags.RAW_DATA,
                    None,
                    GXByteBuffer.to_hex(
                        reply.data.data,
                        False,
                        reply.data.position,
                        reply.data.available(),
                    ),
                )
            reply.xml.AppendEndTag(TranslatorTags.P_BLOCK)
        elif reply.data.available() != 0:
            # Get data size.
            blockLength = _GXCommon.get_object_count(reply.data)
            # if whole block is read.
            if (_api_value(reply, "more_data", "moreData") & RequestTypes.FRAME) == 0:
                # Check Block length.
                if blockLength > reply.data.available():
                    raise GXDLMSInsufficientDataException(
                        blockLength, reply.data.available()
                    )
                # Keep command if this is last block for XML Client.
                if (
                    _api_value(reply, "more_data", "moreData") & RequestTypes.DATABLOCK
                ) != 0:
                    reply.command = Command.NONE
            if blockLength == 0:
                # If meter sends empty data block.
                reply.data.size = index
            else:
                GXDLMS.get_data_from_block(reply.data, index)
            # If last packet and data is not try to peek.
            if _api_value(reply, "more_data", "moreData") == RequestTypes.NONE:
                reply.data.position = 0
                _api_value(settings, "reset_block_index", "resetBlockIndex")()
        elif reply.data.available() == 0:
            # Empty block.  Conformance tests uses this.
            reply.EmptyResponses |= RequestTypes.DATABLOCK
        if (
            _api_value(reply, "more_data", "moreData") == RequestTypes.NONE
            and settings
            and settings.command == Command.METHOD_REQUEST
            and _api_value(settings, "command_type", "commandType")
            == ActionResponseType.WITH_LIST
        ):
            raise ValueError("Action with list is not implemented.")
        return ret

    handleActionResponseWithBlock = _deprecated_method(
        handle_action_response_with_block,
        "handleActionResponseWithBlock",
        "handle_action_response_with_block",
    )

    @classmethod
    @_canonical_api(
        "handleMethodResponse", "handle_method_response", "class", {}, "method"
    )
    def handle_method_response(cls, settings, data, index):
        """Execute the handle method response operation using the supplied protocol state."""
        type_ = int(_api_value(data.data, "get_uint8", "getUInt8")())
        _api_slot(data, "invoke_id", "invokeId").value = _api_value(
            data.data, "get_uint8", "getUInt8"
        )()
        if data.xml:
            _api_value(data.xml, "append_start_tag", "appendStartTag")(
                Command.METHOD_RESPONSE
            )
            _api_value(data.xml, "append_start_tag", "appendStartTag")(
                Command.METHOD_RESPONSE, type_
            )
            _api_value(data.xml, "append_line", "appendLine")(
                TranslatorTags.INVOKE_ID,
                None,
                _api_value(data.xml, "integer_to_hex", "integerToHex")(
                    _api_value(data, "invoke_id", "invokeId"), 2
                ),
            )
        if type_ == ActionResponseType.NORMAL:
            GXDLMS.handle_action_response_normal(settings, data)
        elif type_ == 2:
            GXDLMS.handle_action_response_with_block(settings, data, index)
        elif type_ == 3:
            raise ValueError("Invalid Command.")
        elif type_ == 4:
            number = _api_value(data.data, "get_uint32", "getUInt32")()
            if data.xml:
                _api_value(data.xml, "append_line", "appendLine")(
                    TranslatorTags.BLOCK_NUMBER,
                    None,
                    _api_value(data.xml, "integer_to_hex", "integerToHex")(number, 8),
                )
            elif number != _api_value(settings, "block_index", "blockIndex"):
                raise ValueError(
                    "Invalid Block number. It is "
                    + str(number)
                    + " and it should be "
                    + str(settings.BlockIndex)
                    + "."
                )
            _api_value(settings, "increase_block_index", "increaseBlockIndex")()
        else:
            raise ValueError("Invalid Command.")
        if data.xml:
            _api_value(data.xml, "append_end_tag", "appendEndTag")(
                Command.METHOD_RESPONSE, type_
            )
            _api_value(data.xml, "append_end_tag", "appendEndTag")(
                Command.METHOD_RESPONSE
            )

    handleMethodResponse = _deprecated_method(
        handle_method_response, "handleMethodResponse", "handle_method_response"
    )

    @classmethod
    @_canonical_api("handlePush", "handle_push", "class", {}, "method")
    def handle_push(cls, reply):
        """Execute the handle push operation using the supplied protocol state."""
        data = reply.data
        index = data.position - 1
        last = _api_value(data, "get_uint8", "getUInt8")()
        if (last & 0x80) == 0:
            _api_slot(reply, "more_data", "moreData").value = RequestTypes(
                _api_value(reply, "more_data", "moreData") | RequestTypes.DATABLOCK
            )
        else:
            _api_slot(reply, "more_data", "moreData").value = RequestTypes(
                _api_value(reply, "more_data", "moreData") & ~RequestTypes.DATABLOCK
            )
        _api_value(data, "get_uint8", "getUInt8")()
        _api_value(data, "get_uint8", "getUInt8")()
        _api_value(data, "get_uint8", "getUInt8")()
        _api_value(data, "get_uint8", "getUInt8")()
        if (_api_value(data, "get_uint8", "getUInt8")() & 0x0F) == 0:
            raise ValueError("Invalid data.")
        _api_value(reply.data, "get_uint32", "getUInt32")()
        len_ = _api_value(reply.data, "get_uint8", "getUInt8")()
        if len_ != 0:
            reply.data.position = reply.data.position + len_
        GXDLMS.get_data_from_block(reply.data, index)

    handlePush = _deprecated_method(handle_push, "handlePush", "handle_push")

    @classmethod
    @_canonical_api(
        "handleAccessResponse", "handle_access_response", "class", {}, "method"
    )
    def handle_access_response(cls, settings, reply):
        """Execute the handle access response operation using the supplied protocol state."""
        data = reply.data
        _api_slot(reply, "invoke_id", "invokeId").value = _api_value(
            reply.data, "get_uint32", "getUInt32"
        )()
        len_ = _api_value(reply.data, "get_uint8", "getUInt8")()
        tmp = None
        if len_ != 0:
            tmp = bytearray(len_)
            data.get(tmp)
            reply.time = _GXCommon.change_type(settings, tmp, DataType.DATETIME)
        if reply.xml:
            _api_value(reply.xml, "append_start_tag", "appendStartTag")(
                Command.ACCESS_RESPONSE
            )
            _api_value(reply.xml, "append_line", "appendLine")(
                TranslatorTags.LONG_INVOKE_ID,
                None,
                _api_value(reply.xml, "integer_to_hex", "integerToHex")(
                    _api_value(reply, "invoke_id", "invokeId"), 8
                ),
            )
            if reply.time:
                _api_value(reply.xml, "append_comment", "appendComment")(
                    str(reply.time)
                )
            _api_value(reply.xml, "append_line", "appendLine")(
                TranslatorTags.DATE_TIME, None, GXByteBuffer.hex(tmp, False)
            )
            _api_value(reply.data, "get_uint8", "getUInt8")()
            len_ = _GXCommon.get_object_count(reply.data)
            _api_value(reply.xml, "append_start_tag", "appendStartTag")(
                TranslatorTags.ACCESS_RESPONSE_BODY
            )
            _api_value(reply.xml, "append_start_tag", "appendStartTag")(
                TranslatorTags.ACCESS_RESPONSE_LIST_OF_DATA,
                "Qty",
                _api_value(reply.xml, "integer_to_hex", "integerToHex")(len_, 2),
            )
            pos = 0
            while pos != len_:
                if (
                    _api_value(reply.xml, "output_type", "outputType")
                    == TranslatorOutputType.STANDARD_XML
                ):
                    _api_value(reply.xml, "append_start_tag", "appendStartTag")(
                        Command.WRITE_REQUEST, SingleReadResponse.DATA
                    )
                di = _GXDataInfo()
                di.xml = reply.xml
                _GXCommon.get_data(settings, reply.data, di)
                if (
                    _api_value(reply.xml, "output_type", "outputType")
                    == TranslatorOutputType.STANDARD_XML
                ):
                    _api_value(reply.xml, "append_end_tag", "appendEndTag")(
                        Command.WRITE_REQUEST, SingleReadResponse.DATA
                    )
                pos += 1
            _api_value(reply.xml, "append_end_tag", "appendEndTag")(
                TranslatorTags.ACCESS_RESPONSE_LIST_OF_DATA
            )
            err = int()
            len_ = _GXCommon.get_object_count(reply.data)
            _api_value(reply.xml, "append_start_tag", "appendStartTag")(
                TranslatorTags.LIST_OF_ACCESS_RESPONSE_SPECIFICATION,
                "Qty",
                _api_value(reply.xml, "integer_to_hex", "integerToHex")(len_, 2),
            )
            pos = 0
            while pos != len_:
                type_ = int(_api_value(data, "get_uint8", "getUInt8")())
                err = _api_value(data, "get_uint8", "getUInt8")()
                if err != 0:
                    err = _api_value(data, "get_uint8", "getUInt8")()
                _api_value(reply.xml, "append_start_tag", "appendStartTag")(
                    TranslatorTags.ACCESS_RESPONSE_SPECIFICATION
                )
                _api_value(reply.xml, "append_start_tag", "appendStartTag")(
                    Command.ACCESS_RESPONSE, type_
                )
                _api_value(reply.xml, "append_line", "appendLine")(
                    TranslatorTags.RESULT,
                    None,
                    GXDLMS.error_code_to_string(reply.xml, err),
                )
                _api_value(reply.xml, "append_end_tag", "appendEndTag")(
                    Command.ACCESS_RESPONSE, type_
                )
                _api_value(reply.xml, "append_end_tag", "appendEndTag")(
                    TranslatorTags.ACCESS_RESPONSE_SPECIFICATION
                )
                pos += 1
            _api_value(reply.xml, "append_end_tag", "appendEndTag")(
                TranslatorTags.LIST_OF_ACCESS_RESPONSE_SPECIFICATION
            )
            _api_value(reply.xml, "append_end_tag", "appendEndTag")(
                TranslatorTags.ACCESS_RESPONSE_BODY
            )
            _api_value(reply.xml, "append_end_tag", "appendEndTag")(
                Command.ACCESS_RESPONSE
            )
        else:
            _api_value(data, "get_uint8", "getUInt8")()

    handleAccessResponse = _deprecated_method(
        handle_access_response, "handleAccessResponse", "handle_access_response"
    )

    @classmethod
    @_canonical_api(
        "handleDataNotification", "handle_data_notification", "class", {}, "method"
    )
    def handle_data_notification(cls, settings, reply):
        """Execute the handle data notification operation using the supplied protocol state."""
        data = reply.data
        start = data.position - 1
        _api_slot(reply, "invoke_id", "invokeId").value = _api_value(
            data, "get_uint32", "getUInt32"
        )()
        reply.time = None
        len_ = _api_value(data, "get_uint8", "getUInt8")()
        tmp = None
        if len_ != 0:
            tmp = bytearray(len_)
            data.get(tmp)
            dt = DataType.DATETIME
            if len_ == 4:
                dt = DataType.TIME
            elif len_ == 5:
                dt = DataType.DATE
            info = _GXDataInfo()
            info.type_ = dt
            reply.time = _GXCommon.get_data(settings, GXByteBuffer(tmp), info)
        if reply.xml:
            _api_value(reply.xml, "append_start_tag", "appendStartTag")(
                Command.DATA_NOTIFICATION
            )
            _api_value(reply.xml, "append_line", "appendLine")(
                TranslatorTags.LONG_INVOKE_ID,
                None,
                _api_value(reply.xml, "integer_to_hex", "integerToHex")(
                    _api_value(reply, "invoke_id", "invokeId"), 8
                ),
            )
            if reply.time:
                _api_value(reply.xml, "append_comment", "appendComment")(
                    str(reply.time)
                )
            _api_value(reply.xml, "append_line", "appendLine")(
                TranslatorTags.DATE_TIME, None, GXByteBuffer.hex(tmp, False)
            )
            _api_value(reply.xml, "append_start_tag", "appendStartTag")(
                TranslatorTags.NOTIFICATION_BODY
            )
            _api_value(reply.xml, "append_start_tag", "appendStartTag")(
                TranslatorTags.DATA_VALUE
            )
            di = _GXDataInfo()
            di.xml = reply.xml
            _GXCommon.get_data(settings, reply.data, di)
            _api_value(reply.xml, "append_end_tag", "appendEndTag")(
                TranslatorTags.DATA_VALUE
            )
            _api_value(reply.xml, "append_end_tag", "appendEndTag")(
                TranslatorTags.NOTIFICATION_BODY
            )
            _api_value(reply.xml, "append_end_tag", "appendEndTag")(
                Command.DATA_NOTIFICATION
            )
        else:
            GXDLMS.get_data_from_block(reply.data, start)
            GXDLMS.get_value_from_data(settings, reply)

    handleDataNotification = _deprecated_method(
        handle_data_notification, "handleDataNotification", "handle_data_notification"
    )

    @classmethod
    @_canonical_api("handleSetResponse", "handle_set_response", "class", {}, "method")
    def handle_set_response(cls, data):
        """Execute the handle set response operation using the supplied protocol state."""
        type_ = SetResponseType(_api_value(data.data, "get_uint8", "getUInt8")())
        _api_slot(data, "invoke_id", "invokeId").value = _api_value(
            data.data, "get_uint8", "getUInt8"
        )()
        if data.xml:
            _api_value(data.xml, "append_start_tag", "appendStartTag")(
                Command.SET_RESPONSE
            )
            _api_value(data.xml, "append_start_tag", "appendStartTag")(
                Command.SET_RESPONSE, type_
            )
            _api_value(data.xml, "append_line", "appendLine")(
                TranslatorTags.INVOKE_ID,
                None,
                _api_value(data.xml, "integer_to_hex", "integerToHex")(
                    _api_value(data, "invoke_id", "invokeId"), 2
                ),
            )
        if type_ == SetResponseType.NORMAL:
            data.error = _api_value(data.data, "get_uint8", "getUInt8")()
            if data.xml:
                _api_value(data.xml, "append_line", "appendLine")(
                    TranslatorTags.RESULT,
                    None,
                    GXDLMS.error_code_to_string(
                        _api_value(data.xml, "output_type", "outputType"), data.error
                    ),
                )
        elif type_ == SetResponseType.DATA_BLOCK:
            number = _api_value(data.data, "get_uint32", "getUInt32")()
            if data.xml:
                _api_value(data.xml, "append_line", "appendLine")(
                    TranslatorTags.BLOCK_NUMBER,
                    None,
                    _api_value(data.xml, "integer_to_hex", "integerToHex")(number, 8),
                )
        elif type_ == SetResponseType.LAST_DATA_BLOCK:
            data.error = _api_value(data.data, "get_uint8", "getUInt8")()
            number = _api_value(data.data, "get_uint32", "getUInt32")()
            if data.xml:
                _api_value(data.xml, "append_line", "appendLine")(
                    TranslatorTags.RESULT,
                    None,
                    GXDLMS.error_code_to_string(
                        _api_value(data.xml, "output_type", "outputType"), data.error
                    ),
                )
                _api_value(data.xml, "append_line", "appendLine")(
                    TranslatorTags.BLOCK_NUMBER,
                    None,
                    _api_value(data.xml, "integer_to_hex", "integerToHex")(number, 8),
                )
        elif type_ == SetResponseType.WITH_LIST:
            cnt = _GXCommon.get_object_count(data.data)
            if data.xml:
                _api_value(data.xml, "append_start_tag", "appendStartTag")(
                    TranslatorTags.RESULT, "Qty", str(cnt)
                )
                pos = 0
                while pos != cnt:
                    err = _api_value(data.data, "get_uint8", "getUInt8")()
                    _api_value(data.xml, "append_line", "appendLine")(
                        TranslatorTags.DATA_ACCESS_RESULT,
                        None,
                        GXDLMS.error_code_to_string(
                            _api_value(data.xml, "output_type", "outputType"), err
                        ),
                    )
                    pos += 1
                _api_value(data.xml, "append_end_tag", "appendEndTag")(
                    TranslatorTags.RESULT
                )
            else:
                pos = 0
                while pos != cnt:
                    err = _api_value(data.data, "get_uint8", "getUInt8")()
                    if _api_value(data, "get_error", "getError")() == 0 and err != 0:
                        data.error = err
                    pos += 1
        else:
            raise ValueError("Invalid data type.")
        if data.xml:
            _api_value(data.xml, "append_end_tag", "appendEndTag")(
                Command.SET_RESPONSE, type_
            )
            _api_value(data.xml, "append_end_tag", "appendEndTag")(Command.SET_RESPONSE)

    handleSetResponse = _deprecated_method(
        handle_set_response, "handleSetResponse", "handle_set_response"
    )

    @classmethod
    @_canonical_api(
        "handleWriteResponse", "handle_write_response", "class", {}, "method"
    )
    def handle_write_response(cls, data):
        """Execute the handle write response operation using the supplied protocol state."""
        cnt = _GXCommon.get_object_count(data.data)
        ret = int()
        if data.xml:
            _api_value(data.xml, "append_start_tag", "appendStartTag")(
                Command.WRITE_RESPONSE,
                "Qty",
                _api_value(data.xml, "integer_to_hex", "integerToHex")(cnt, 2),
            )
        pos = 0
        while pos != cnt:
            ret = _api_value(data.data, "get_uint8", "getUInt8")()
            if ret != 0:
                data.error = _api_value(data.data, "get_uint8", "getUInt8")()
            if data.xml:
                if ret == 0:
                    _api_value(data.xml, "append_line", "appendLine")(
                        "<"
                        + GXDLMS.error_code_to_string(
                            _api_value(data.xml, "output_type", "outputType"), ret
                        )
                        + " />"
                    )
                else:
                    _api_value(data.xml, "append_line", "appendLine")(
                        TranslatorTags.DATA_ACCESS_ERROR,
                        None,
                        GXDLMS.error_code_to_string(
                            _api_value(data.xml, "output_type", "outputType"),
                            data.error,
                        ),
                    )
            pos += 1
        if data.xml:
            _api_value(data.xml, "append_end_tag", "appendEndTag")(
                Command.WRITE_RESPONSE
            )

    handleWriteResponse = _deprecated_method(
        handle_write_response, "handleWriteResponse", "handle_write_response"
    )

    @classmethod
    @_canonical_api(
        "handleGetResponseWithList",
        "handle_get_response_with_list",
        "class",
        {},
        "method",
    )
    def handle_get_response_with_list(cls, settings, reply):
        """Execute the handle get response with list operation using the supplied protocol state."""
        cnt = _GXCommon.get_object_count(reply.data)
        values = list([None] * cnt)
        if reply.xml:
            _api_value(reply.xml, "append_start_tag", "appendStartTag")(
                TranslatorTags.RESULT,
                "Qty",
                _api_value(reply.xml, "integer_to_hex", "integerToHex")(cnt, 2),
            )
        pos = 0
        while pos != cnt:
            ch = _api_value(reply.data, "get_uint8", "getUInt8")()
            if ch != 0:
                reply.error = _api_value(reply.data, "get_uint8", "getUInt8")()
            else:
                if reply.xml:
                    di = _GXDataInfo()
                    di.xml = reply.xml
                    _api_value(reply.xml, "append_start_tag", "appendStartTag")(
                        Command.READ_RESPONSE, SingleReadResponse.DATA
                    )
                    _GXCommon.get_data(settings, reply.data, di)
                    _api_value(reply.xml, "append_end_tag", "appendEndTag")(
                        Command.READ_RESPONSE, SingleReadResponse.DATA
                    )
                else:
                    _api_slot(reply, "read_position", "readPosition").value = (
                        reply.data.position
                    )
                    GXDLMS.get_value_from_data(settings, reply)
                    if reply.value is None:
                        # Increase read position if data is null. This is a special case.
                        _api_slot(reply, "read_position", "readPosition").value = (
                            1 + _api_value(reply, "read_position", "readPosition")
                        )
                    reply.data.position = _api_value(
                        reply, "read_position", "readPosition"
                    )
                    if values:
                        values[pos] = reply.value
                    reply.value = None
            pos += 1
        reply.value = values

    handleGetResponseWithList = _deprecated_method(
        handle_get_response_with_list,
        "handleGetResponseWithList",
        "handle_get_response_with_list",
    )

    @classmethod
    @_canonical_api(
        "handleGetResponseNormal", "handle_get_response_normal", "class", {}, "method"
    )
    def handle_get_response_normal(cls, settings, reply):
        """Execute the handle get response normal operation using the supplied protocol state."""
        if reply.data.available() == 0:
            empty = True
            GXDLMS.get_data_from_block(reply.data, 0)
        else:
            empty = False
            # Result
            ch = _api_value(reply.data, "get_uint8", "getUInt8")()
            if ch != 0:
                reply.error = _api_value(reply.data, "get_uint8", "getUInt8")()
            if reply.xml:
                # Result start tag.
                _api_value(reply.xml, "append_start_tag", "appendStartTag")(
                    TranslatorTags.RESULT
                )
                if reply.error:
                    _api_value(reply.xml, "append_line", "appendLine")(
                        TranslatorTags.DATA_ACCESS_ERROR,
                        None,
                        GXDLMS.error_code_to_string(
                            _api_value(reply.xml, "output_type", "outputType"),
                            reply.error,
                        ),
                    )
                else:
                    _api_value(reply.xml, "append_start_tag", "appendStartTag")(
                        TranslatorTags.DATA
                    )
                    di = _GXDataInfo()
                    di.xml = reply.xml
                    _GXCommon.get_data(settings, reply.data, di)
                    _api_value(reply.xml, "append_end_tag", "appendEndTag")(
                        TranslatorTags.DATA
                    )
            else:
                GXDLMS.get_data_from_block(reply.data, 0)
        return empty

    handleGetResponseNormal = _deprecated_method(
        handle_get_response_normal,
        "handleGetResponseNormal",
        "handle_get_response_normal",
    )

    @classmethod
    @_canonical_api(
        "handleGetResponseNextDataBlock",
        "handle_get_response_next_data_block",
        "class",
        {},
        "method",
    )
    def handle_get_response_next_data_block(cls, settings, reply, index):
        """Execute the handle get response next data block operation using the supplied protocol state."""
        ret = True
        ch = _api_value(reply.data, "get_uint8", "getUInt8")()
        if reply.xml:
            _api_value(reply.xml, "append_start_tag", "appendStartTag")(
                TranslatorTags.RESULT
            )
            _api_value(reply.xml, "append_line", "appendLine")(
                TranslatorTags.LAST_BLOCK,
                None,
                _api_value(reply.xml, "integer_to_hex", "integerToHex")(ch, 2),
            )
        if ch == 0:
            _api_slot(reply, "more_data", "moreData").value = (
                _api_value(reply, "more_data", "moreData") | RequestTypes.DATABLOCK
            )
        else:
            _api_slot(reply, "more_data", "moreData").value = (
                _api_value(reply, "more_data", "moreData") & ~RequestTypes.DATABLOCK
            )
        number = _api_value(reply.data, "get_uint32", "getUInt32")()
        if reply.xml:
            _api_value(reply.xml, "append_line", "appendLine")(
                TranslatorTags.BLOCK_NUMBER,
                None,
                _api_value(reply.xml, "integer_to_hex", "integerToHex")(number, 8),
            )
        else:
            # If meter's block index is zero based.
            if number != 1 and _api_value(settings, "block_index", "blockIndex") == 1:
                _api_slot(settings, "block_index", "blockIndex").value = number
            if number != _api_value(settings, "block_index", "blockIndex"):
                raise ValueError(
                    "Invalid Block number. It is "
                    + str(number)
                    + " and it should be "
                    + str(_api_value(settings, "block_index", "blockIndex"))
                    + "."
                )
        # Get status.
        ch = _api_value(reply.data, "get_uint8", "getUInt8")()
        if ch != 0:
            reply.error = _api_value(reply.data, "get_uint8", "getUInt8")()
        if reply.xml:
            _api_value(reply.xml, "append_start_tag", "appendStartTag")(
                TranslatorTags.RESULT
            )
            if _api_value(reply, "get_error", "getError")() != 0:
                _api_value(reply.xml, "append_line", "appendLine")(
                    TranslatorTags.DATA_ACCESS_RESULT,
                    None,
                    GXDLMS.error_code_to_string(
                        _api_value(reply.xml, "output_type", "outputType"), reply.error
                    ),
                )
            elif reply.data.available() != 0:
                blockLength = _GXCommon.get_object_count(reply.data)
                if (
                    _api_value(reply, "more_data", "moreData") & RequestTypes.FRAME
                ) == 0:
                    if blockLength > len(reply.data) - reply.data.position:
                        _api_value(reply.xml, "append_comment", "appendComment")(
                            "Block is not complete."
                            + str(len(reply.data) - reply.data.position)
                            + "/"
                            + str(blockLength)
                            + "."
                        )
                _api_value(reply.xml, "append_line", "appendLine")(
                    TranslatorTags.RAW_DATA,
                    None,
                    _api_value(reply.data, "to_hex", "toHex")(
                        False, reply.data.position, reply.data.available()
                    ),
                )
            _api_value(reply.xml, "append_end_tag", "appendEndTag")(
                TranslatorTags.RESULT
            )
        elif reply.data.available() != 0:
            # Get data size.
            blockLength = _GXCommon.get_object_count(reply.data)
            # if whole block is read.
            if (_api_value(reply, "more_data", "moreData") & RequestTypes.FRAME) == 0:
                # Check Block length.
                if blockLength > reply.data.available():
                    raise GXDLMSInsufficientDataException(
                        blockLength, reply.data.available()
                    )
                # Keep command if this is last block for XML Client.
                if (
                    _api_value(reply, "more_data", "moreData") & RequestTypes.DATABLOCK
                ) != 0:
                    reply.command = Command.NONE
            if blockLength == 0:
                # If meter sends empty data block.
                reply.data.Size = index
            else:
                GXDLMS.get_data_from_block(reply.data, index)
            # If last packet and data is not try to peek.
            if _api_value(reply, "more_data", "moreData") == RequestTypes.NONE:
                reply.data.position = 0
                _api_value(settings, "reset_block_index", "resetBlockIndex")()

            if (
                _api_value(reply, "more_data", "moreData") == RequestTypes.NONE
                and settings
                and settings.command == Command.GET_REQUEST
                and _api_value(settings, "command_type", "commandType")
                == GetCommandType.WITH_LIST
            ):
                GXDLMS.handle_get_response_with_list(settings, reply)
                ret = False
        return ret

    handleGetResponseNextDataBlock = _deprecated_method(
        handle_get_response_next_data_block,
        "handleGetResponseNextDataBlock",
        "handle_get_response_next_data_block",
    )

    @classmethod
    @_canonical_api("handleGetResponse", "handle_get_response", "class", {}, "method")
    def handle_get_response(cls, settings, reply, index):
        # pylint: disable=too-many-locals
        """Execute the handle get response operation using the supplied protocol state."""
        ret = True
        type_ = _api_value(reply.data, "get_uint8", "getUInt8")()
        _api_slot(reply, "invoke_id", "invokeId").value = _api_value(
            reply.data, "get_uint8", "getUInt8"
        )()
        if reply.xml:
            _api_value(reply.xml, "append_start_tag", "appendStartTag")(
                Command.GET_RESPONSE
            )
            _api_value(reply.xml, "append_start_tag", "appendStartTag")(
                Command.GET_RESPONSE, type_
            )
            _api_value(reply.xml, "append_line", "appendLine")(
                TranslatorTags.INVOKE_ID,
                None,
                _api_value(reply.xml, "integer_to_hex", "integerToHex")(
                    _api_value(reply, "invoke_id", "invokeId"), 2
                ),
            )
        empty = False
        if type_ == GetCommandType.NORMAL:
            empty = GXDLMS.handle_get_response_normal(settings, reply)
        elif type_ == GetCommandType.NEXT_DATA_BLOCK:
            GXDLMS.handle_get_response_next_data_block(settings, reply, index)
        elif type_ == GetCommandType.WITH_LIST:
            GXDLMS.handle_get_response_with_list(settings, reply)
            ret = False
        else:
            raise ValueError("Invalid Get response.")
        if reply.xml:
            if not empty:
                _api_value(reply.xml, "append_end_tag", "appendEndTag")(
                    TranslatorTags.RESULT
                )
            _api_value(reply.xml, "append_end_tag", "appendEndTag")(
                Command.GET_RESPONSE, type_
            )
            _api_value(reply.xml, "append_end_tag", "appendEndTag")(
                Command.GET_RESPONSE
            )
        return ret

    handleGetResponse = _deprecated_method(
        handle_get_response, "handleGetResponse", "handle_get_response"
    )

    @classmethod
    @_canonical_api("handleGbt", "handle_gbt", "class", {}, "method")
    def handle_gbt(cls, settings, data):
        # pylint: disable=broad-except
        """Execute the handle gbt operation using the supplied protocol state."""
        index = data.data.position - 1
        _api_slot(data, "gbt_window_size", "gbtWindowSize").value = _api_value(
            settings, "gbt_window_size", "gbtWindowSize"
        )
        bc = _api_value(data.data, "get_uint8", "getUInt8")()
        data.streaming = (bc & 0x40) != 0
        gbtWindowSize = int(bc & 0x3F)
        bn = _api_value(data.data, "get_uint16", "getUInt16")()
        bna = _api_value(data.data, "get_uint16", "getUInt16")()

        if not data.xml:
            # Remove existing data when first block is received.
            if bn == 1:
                index = 0
            elif bna != _api_value(settings, "block_index", "blockIndex") - 1:
                # If this block is already received.
                data.data.size = index
                data.command = Command.NONE
                return

        _api_slot(data, "block_number", "blockNumber").value = bn
        _api_slot(data, "block_number_ack", "blockNumberAck").value = bna
        _api_slot(settings, "block_number_ack", "blockNumberAck").value = _api_value(
            data, "block_number", "blockNumber"
        )
        data.command = Command.NONE
        len_ = _GXCommon.get_object_count(data.data)
        if len_ > data.data.size - data.data.position:
            data.complete = False
            return
        if data.xml:
            if (data.data.size - data.data.position) != len_:
                _api_value(data.xml, "append_comment", "appendComment")(
                    "Data length is "
                    + str(len_)
                    + "and there are "
                    + str(data.data.size - data.data.position)
                    + " bytes."
                )
            _api_value(data.xml, "append_start_tag", "appendStartTag")(
                Command.GENERAL_BLOCK_TRANSFER
            )
            if data.xml.comments:
                _api_value(data.xml, "append_comment", "appendComment")(
                    "Last block: " + (bc & 0x80) != 0
                )
                _api_value(data.xml, "append_comment", "appendComment")(
                    "Streaming: " + data.streaming
                )
                _api_value(data.xml, "append_comment", "appendComment")(
                    "Window size: " + gbtWindowSize
                )
            _api_value(data.xml, "append_line", "appendLine")(
                TranslatorTags.BLOCK_CONTROL,
                None,
                _api_value(data.xml, "integer_to_hex", "integerToHex")(bc, 2),
            )
            _api_value(data.xml, "append_line", "appendLine")(
                TranslatorTags.BLOCK_NUMBER,
                None,
                _api_value(data.xml, "integer_to_hex", "integerToHex")(
                    _api_value(data, "block_number", "blockNumber"), 4
                ),
            )
            _api_value(data.xml, "append_line", "appendLine")(
                TranslatorTags.BLOCK_NUMBER_ACK,
                None,
                _api_value(data.xml, "integer_to_hex", "integerToHex")(
                    _api_value(data, "block_number_ack", "blockNumberAck"), 4
                ),
            )
            if (bc & 0x80) != 0 and data.xml.comments:
                pos = data.data.position
                len2 = _api_value(data.xml, "get_xml_length", "getXmlLength")()
                try:
                    reply = GXReplyData()
                    reply.data = data.data
                    reply.xml = data.xml
                    _api_value(reply.xml, "start_comment", "startComment")("")
                    GXDLMS.get_pdu(settings, reply)
                    _api_value(reply.xml, "end_comment", "endComment")()
                except Exception:
                    _api_slot(data.xml, "set_xml_length", "setXmlLength").value = len2
                data.data.position = pos
            _api_value(data.xml, "append_line", "appendLine")(
                TranslatorTags.BLOCK_DATA,
                None,
                _api_value(data.data, "to_hex", "toHex")(
                    False, data.data.position, len_
                ),
            )
            _api_value(data.xml, "append_end_tag", "appendEndTag")(
                Command.GENERAL_BLOCK_TRANSFER
            )
            return
        GXDLMS.get_data_from_block(data.data, index)
        if (bc & 0x80) == 0:
            _api_slot(data, "more_data", "moreData").value = RequestTypes(
                _api_value(data, "more_data", "moreData") | RequestTypes.GBT
            )
        else:
            _api_slot(data, "more_data", "moreData").value = RequestTypes(
                _api_value(data, "more_data", "moreData") & ~RequestTypes.GBT
            )
            if data.data.size != 0:
                data.data.position = 0
                GXDLMS.get_pdu(settings, data)
            if (
                data.data.position != data.data.size
                and (data.command in (Command.READ_RESPONSE, Command.GET_RESPONSE))
                and (
                    _api_value(data, "more_data", "moreData") == RequestTypes.NONE
                    or data.peek
                )
            ):
                data.data.position = 0
                GXDLMS.get_value_from_data(settings, data)

    handleGbt = _deprecated_method(handle_gbt, "handleGbt", "handle_gbt")

    @classmethod
    @_canonical_api("getPdu", "get_pdu", "class", {}, "method")
    def get_pdu(cls, settings, data):
        """Return the current pdu value."""
        cmd = data.command
        if data.command == Command.NONE:
            if data.data.size - data.data.position == 0:
                raise ValueError("Invalid PDU.")
            index = data.data.position
            cmd = data.data.get_uint8()
            if cmd == Command.GENERAL_SIGNING:
                if data.more_data & RequestTypes.FRAME:
                    data.data.position = index
                    return
                packet = data.data.sub_array(index, data.data.size - index)
                content = _general_signing.verify(settings, packet)
                cipher = settings.cipher
                if cipher.security:
                    key = cipher.dedicated_key or cipher.block_cipher_key
                    params = AesGcmParameter(
                        0, settings.source_system_title or settings.pre_established_system_title,
                        key, cipher.authentication_key,
                    )
                    inner = cls._decrypt_pdu(settings, params, GXByteBuffer(content))
                    if params.security != cipher.security or params.security_suite != cipher.security_suite:
                        raise ValueError("Unexpected GeneralSigning protection")
                    content = inner
                if not content or content[0] not in (
                    Command.GET_RESPONSE, Command.SET_RESPONSE, Command.METHOD_RESPONSE,
                    Command.READ_RESPONSE, Command.WRITE_RESPONSE, Command.ACCESS_RESPONSE,
                    Command.GET_REQUEST, Command.SET_REQUEST, Command.METHOD_REQUEST,
                    Command.READ_REQUEST, Command.WRITE_REQUEST, Command.ACCESS_REQUEST,
                    Command.DATA_NOTIFICATION, Command.EVENT_NOTIFICATION,
                    Command.EXCEPTION_RESPONSE, Command.CONFIRMED_SERVICE_ERROR,
                ):
                    raise ValueError("Invalid signed APDU")
                data.data.size = data.data.position = index
                data.data.set(content)
                data.ciphered_command = cmd
                cmd = data.data.get_uint8()
            elif _general_signing.enabled(getattr(settings, "cipher", None)) and cmd not in (
                Command.AARQ, Command.AARE, Command.RELEASE_REQUEST, Command.RELEASE_RESPONSE,
                Command.GENERAL_BLOCK_TRANSFER, Command.GATEWAY_REQUEST, Command.GATEWAY_RESPONSE,
            ):
                raise ValueError("Expected a signed APDU")
            data.command = cmd
            if cmd == Command.READ_RESPONSE:
                if not GXDLMS.handle_read_response(settings, data, index):
                    return
            elif cmd == Command.GET_RESPONSE:
                if not GXDLMS.handle_get_response(settings, data, index):
                    return
            elif cmd == Command.SET_RESPONSE:
                GXDLMS.handle_set_response(data)
            elif cmd == Command.WRITE_RESPONSE:
                GXDLMS.handle_write_response(data)
            elif cmd == Command.METHOD_RESPONSE:
                GXDLMS.handle_method_response(settings, data, index)
            elif cmd == Command.ACCESS_RESPONSE:
                GXDLMS.handle_access_response(settings, data)
            elif cmd == Command.GENERAL_BLOCK_TRANSFER:
                if data.xml or (
                    not _api_value(settings, "is_server", "isServer")
                    and (_api_value(data, "more_data", "moreData") & RequestTypes.FRAME)
                    == 0
                ):
                    GXDLMS.handle_gbt(settings, data)
            elif cmd in (Command.AARQ, Command.AARE):
                # This is parsed later.
                data.data.position = data.data.position - 1
            elif cmd == Command.RELEASE_RESPONSE:
                pass
            elif cmd == Command.CONFIRMED_SERVICE_ERROR:
                GXDLMS.handle_confirmed_service_error(data)
            elif cmd == Command.EXCEPTION_RESPONSE:
                GXDLMS.handle_exception_response(data)
            elif cmd in (
                Command.GET_REQUEST,
                Command.READ_REQUEST,
                Command.WRITE_REQUEST,
                Command.SET_REQUEST,
                Command.METHOD_REQUEST,
                Command.RELEASE_REQUEST,
            ):
                pass
            elif cmd in (
                Command.GLO_READ_REQUEST,
                Command.GLO_WRITE_REQUEST,
                Command.GLO_GET_REQUEST,
                Command.GLO_SET_REQUEST,
                Command.GLO_METHOD_REQUEST,
                Command.DED_GET_REQUEST,
                Command.DED_SET_REQUEST,
                Command.DED_METHOD_REQUEST,
            ):
                GXDLMS.handle_glo_ded_request(settings, data)
            elif cmd in (
                Command.GLO_READ_RESPONSE,
                Command.GLO_WRITE_RESPONSE,
                Command.GLO_GET_RESPONSE,
                Command.GLO_SET_RESPONSE,
                Command.GLO_METHOD_RESPONSE,
                Command.GENERAL_GLO_CIPHERING,
                Command.GLO_EVENT_NOTIFICATION,
                Command.DED_GET_RESPONSE,
                Command.DED_SET_RESPONSE,
                Command.DED_METHOD_RESPONSE,
                Command.GENERAL_DED_CIPHERING,
                Command.DED_EVENT_NOTIFICATION,
                Command.GLO_CONFIRMED_SERVICE_ERROR,
                Command.DED_CONFIRMED_SERVICE_ERROR,
            ):
                GXDLMS.handle_glo_ded_response(settings, data, index)
            elif cmd == Command.DATA_NOTIFICATION_CONFIRM:
                if data.more_data == RequestTypes.NONE:
                    data.invoke_id = data.data.get_uint32()
                    length = data.data.get_uint8()
                    if length not in (0, 12) or data.data.available() != length:
                        raise ValueError("Invalid notification confirmation.")
                    data.data.position += length
            elif cmd == Command.DATA_NOTIFICATION:
                GXDLMS.handle_data_notification(settings, data)
            elif cmd == Command.EVENT_NOTIFICATION:
                pass
            elif cmd == Command.INFORMATION_REPORT:
                pass
            elif cmd == Command.GENERAL_CIPHERING:
                GXDLMS.handle_general_ciphering(settings, data)
            elif cmd == Command.GATEWAY_REQUEST:
                pass
            elif cmd == Command.GATEWAY_RESPONSE:
                _api_value(data.data, "get_uint8", "getUInt8")()
                pda = bytearray(_GXCommon.get_object_count(data.data))
                data.data.get(pda)
                GXDLMS.get_data_from_block(data.data, index)
                data.command = Command.NONE
                GXDLMS.get_pdu(settings, data)
            else:
                raise ValueError("Invalid Command.")
        elif (_api_value(data, "more_data", "moreData") & RequestTypes.FRAME) == 0:
            if (
                not data.peek
                and _api_value(data, "more_data", "moreData") == RequestTypes.NONE
            ):
                if data.command in (Command.AARE, Command.AARQ):
                    data.data.position = 0
                else:
                    data.data.position = 1
            if cmd == Command.GENERAL_BLOCK_TRANSFER:
                data.data.position = _api_value(data, "cipher_index", "cipherIndex") + 1
                GXDLMS.handle_gbt(settings, data)
                _api_slot(data, "cipher_index", "cipherIndex").value = data.data.size
                data.command = Command.NONE
            elif _api_value(settings, "is_server", "isServer"):
                if cmd in (
                    Command.GLO_READ_REQUEST,
                    Command.GLO_WRITE_REQUEST,
                    Command.GLO_GET_REQUEST,
                    Command.GLO_SET_REQUEST,
                    Command.GLO_METHOD_REQUEST,
                    Command.GLO_EVENT_NOTIFICATION,
                    Command.DED_GET_REQUEST,
                    Command.DED_SET_REQUEST,
                    Command.DED_METHOD_REQUEST,
                    Command.DED_EVENT_NOTIFICATION,
                ):
                    data.command = Command.NONE
                    data.data.position = data.getCipherIndex()
                    GXDLMS.get_pdu(settings, data)
            else:
                # Client do not need a command any more.
                if _api_value(data, "is_more_data", "isMoreData")():
                    data.command = Command.NONE
                if cmd in (
                    Command.GLO_READ_RESPONSE,
                    Command.GLO_WRITE_RESPONSE,
                    Command.GLO_GET_RESPONSE,
                    Command.GLO_SET_RESPONSE,
                    Command.GLO_METHOD_RESPONSE,
                    Command.DED_GET_RESPONSE,
                    Command.DED_SET_RESPONSE,
                    Command.DED_METHOD_RESPONSE,
                    Command.GENERAL_GLO_CIPHERING,
                    Command.GENERAL_DED_CIPHERING,
                ):
                    data.command = Command.NONE
                    data.data.position = _api_value(data, "cipher_index", "cipherIndex")
                    GXDLMS.get_pdu(settings, data)
                if (
                    cmd == Command.READ_RESPONSE
                    and _api_value(data, "total_count", "totalCount") > 1
                ):
                    if not GXDLMS.handle_read_response(settings, data, 0):
                        return

        if (
            cmd == Command.READ_RESPONSE
            and _api_value(data, "command_type", "commandType")
            == SingleReadResponse.DATA_BLOCK_RESULT
            and (_api_value(data, "more_data", "moreData") & RequestTypes.FRAME) != 0
        ):
            return
        if (
            data.xml is None
            and data.data.position != data.data.size
            and cmd
            in (
                Command.READ_RESPONSE,
                Command.GET_RESPONSE,
                Command.METHOD_RESPONSE,
                Command.DATA_NOTIFICATION,
            )
            and (
                _api_value(data, "more_data", "moreData") == RequestTypes.NONE
                or data.peek
            )
        ):
            GXDLMS.get_value_from_data(settings, data)

    getPdu = _deprecated_method(get_pdu, "getPdu", "get_pdu")

    @classmethod
    @_canonical_api(
        "handleConfirmedServiceError",
        "handle_confirmed_service_error",
        "class",
        {},
        "method",
    )
    def handle_confirmed_service_error(cls, data):
        """Execute the handle confirmed service error operation using the supplied protocol state."""
        if data.xml:
            _api_value(data.xml, "append_start_tag", "appendStartTag")(
                Command.CONFIRMED_SERVICE_ERROR
            )
            if (
                _api_value(data.xml, "output_type", "outputType")
                == TranslatorOutputType.STANDARD_XML
            ):
                _api_value(data.data, "get_uint8", "getUInt8")()
                _api_value(data.xml, "append_start_tag", "appendStartTag")(
                    TranslatorTags.INITIATE_ERROR
                )
                type_ = _api_value(data.data, "get_uint8", "getUInt8")()
                tag = TranslatorStandardTags.service_error_to_string(type_)
                value = TranslatorStandardTags.get_service_error_value(
                    type_, _api_value(data.data, "get_uint8", "getUInt8")()
                )
                _api_value(data.xml, "append_line", "appendLine")(
                    "x:" + tag, None, value
                )
                _api_value(data.xml, "append_end_tag", "appendEndTag")(
                    TranslatorTags.INITIATE_ERROR
                )
            else:
                _api_value(data.xml, "append_line", "appendLine")(
                    TranslatorTags.SERVICE,
                    None,
                    _api_value(data.xml, "integer_to_hex", "integerToHex")(
                        _api_value(data.data, "get_uint8", "getUInt8")(), 2
                    ),
                )
                type_ = _api_value(data.data, "get_uint8", "getUInt8")()
                _api_value(data.xml, "append_start_tag", "appendStartTag")(
                    TranslatorTags.SERVICE_ERROR
                )
                _api_value(data.xml, "append_line", "appendLine")(
                    TranslatorSimpleTags.service_error_to_string(type_),
                    None,
                    TranslatorSimpleTags.get_service_error_value(
                        type_, _api_value(data.data, "get_uint8", "getUInt8")()
                    ),
                )
                _api_value(data.xml, "append_end_tag", "appendEndTag")(
                    TranslatorTags.SERVICE_ERROR
                )
            _api_value(data.xml, "append_end_tag", "appendEndTag")(
                Command.CONFIRMED_SERVICE_ERROR
            )
        else:
            service = ConfirmedServiceError(
                _api_value(data.data, "get_uint8", "getUInt8")()
            )
            type_ = _api_value(data.data, "get_uint8", "getUInt8")()
            raise GXDLMSConfirmedServiceError(
                service, type_, _api_value(data.data, "get_uint8", "getUInt8")()
            )

    handleConfirmedServiceError = _deprecated_method(
        handle_confirmed_service_error,
        "handleConfirmedServiceError",
        "handle_confirmed_service_error",
    )

    @classmethod
    @_canonical_api(
        "handleExceptionResponse", "handle_exception_response", "class", {}, "method"
    )
    def handle_exception_response(cls, data):
        """Execute the handle exception response operation using the supplied protocol state."""
        state = _api_value(data.data, "get_uint8", "getUInt8")()
        error = ExceptionServiceError(_api_value(data.data, "get_uint8", "getUInt8")())
        value = None
        if (
            error == ExceptionServiceError.INVOCATION_COUNTER_ERROR
            and data.data.available() > 3
        ):
            value = _api_value(data.data, "get_uint32", "getUInt32")()
        if data.xml:
            _api_value(data.xml, "append_start_tag", "appendStartTag")(
                Command.EXCEPTION_RESPONSE
            )
            if (
                _api_value(data.xml, "output_type", "outputType")
                == TranslatorOutputType.STANDARD_XML
            ):
                _api_value(data.xml, "append_line", "appendLine")(
                    TranslatorTags.STATE_ERROR,
                    None,
                    TranslatorStandardTags.state_error_to_string(state),
                )
                _api_value(data.xml, "append_line", "appendLine")(
                    TranslatorTags.SERVICE_ERROR,
                    None,
                    TranslatorStandardTags.exception_service_error_to_string(error),
                )
            else:
                _api_value(data.xml, "append_line", "appendLine")(
                    TranslatorTags.STATE_ERROR,
                    None,
                    TranslatorSimpleTags.state_error_to_string(state),
                )
                _api_value(data.xml, "append_line", "appendLine")(
                    TranslatorTags.SERVICE_ERROR,
                    None,
                    TranslatorSimpleTags.exception_service_error_to_string(error),
                )
            _api_value(data.xml, "append_end_tag", "appendEndTag")(
                Command.EXCEPTION_RESPONSE
            )
        else:
            raise GXDLMSExceptionResponse(state, error, value)

    handleExceptionResponse = _deprecated_method(
        handle_exception_response,
        "handleExceptionResponse",
        "handle_exception_response",
    )

    @classmethod
    @_canonical_api(
        "handleGloDedRequest", "handle_glo_ded_request", "class", {}, "method"
    )
    def handle_glo_ded_request(cls, settings, data):
        """Execute the handle glo ded request operation using the supplied protocol state."""
        if settings.cipher is None:
            raise ValueError("Secure connection is not supported.")
        if (_api_value(data, "more_data", "moreData") & RequestTypes.FRAME) == 0:
            data.data.position = data.data.position - 1
            p = None
            if (
                _api_value(settings.cipher, "dedicated_key", "dedicatedKey")
                and (settings.connected & ConnectionState.DLMS) != 0
            ):
                p = AesGcmParameter(
                    0,
                    _api_value(settings, "source_system_title", "sourceSystemTitle"),
                    _api_value(settings.cipher, "dedicated_key", "dedicatedKey"),
                    _api_value(
                        settings.cipher, "authentication_key", "authenticationKey"
                    ),
                )
            else:
                p = AesGcmParameter(
                    0,
                    _api_value(settings, "source_system_title", "sourceSystemTitle"),
                    _api_value(settings.cipher, "block_cipher_key", "blockCipherKey"),
                    _api_value(
                        settings.cipher, "authentication_key", "authenticationKey"
                    ),
                )
            tmp = cls._decrypt_pdu(settings, p, data.data)
            if (
                _api_value(data, "is_complete", "isComplete")
                and (_api_value(data, "more_data", "moreData") & RequestTypes.FRAME)
                == 0
            ):
                # pylint: disable=W0212
                settings._onPduEventHandler(
                    _api_value(data, "more_data", "moreData") == 0, tmp
                )
            data.data.clear()
            data.data.set(tmp)
            data.command = Command(_api_value(data.data, "get_uint8", "getUInt8")())
            if data.command in (Command.DATA_NOTIFICATION, Command.INFORMATION_REPORT):
                data.command = Command.NONE
                data.data.position = data.data.position - 1
                GXDLMS.get_pdu(cls, settings, data)
        else:
            data.data.position = data.data.position - 1

    handleGloDedRequest = _deprecated_method(
        handle_glo_ded_request, "handleGloDedRequest", "handle_glo_ded_request"
    )

    @classmethod
    @_canonical_api(
        "handleGloDedResponse", "handle_glo_ded_response", "class", {}, "method"
    )
    def handle_glo_ded_response(cls, settings, data, index):
        """Execute the handle glo ded response operation using the supplied protocol state."""
        if data.xml and not data.xml.comments:
            data.data.position = data.data.position - 1
        else:
            if settings.cipher is None:
                raise ValueError("Secure connection is not supported.")
            if (_api_value(data, "more_data", "moreData") & RequestTypes.FRAME) == 0:
                data.data.position = data.data.position - 1
                bb = GXByteBuffer(data.data)
                data.data.size = data.data.position = index
                p = None
                if (
                    _api_value(settings.cipher, "dedicated_key", "dedicatedKey")
                    and (settings.connected & ConnectionState.DLMS) != 0
                ):
                    p = AesGcmParameter(
                        0,
                        _api_value(
                            settings, "source_system_title", "sourceSystemTitle"
                        ),
                        _api_value(settings.cipher, "dedicated_key", "dedicatedKey"),
                        _api_value(
                            settings.cipher, "authentication_key", "authenticationKey"
                        ),
                    )
                else:
                    p = AesGcmParameter(
                        0,
                        _api_value(
                            settings, "source_system_title", "sourceSystemTitle"
                        ),
                        _api_value(
                            settings.cipher, "block_cipher_key", "blockCipherKey"
                        ),
                        _api_value(
                            settings.cipher, "authentication_key", "authenticationKey"
                        ),
                    )
                tmp = cls._decrypt_pdu(settings, p, bb)
                data.data.set(tmp)
                # pylint: disable=W0212
                settings._onPduEventHandler(
                    _api_value(data, "more_data", "moreData") == 0, data.data.array()
                )
                _api_slot(data, "ciphered_command", "cipheredCommand").value = (
                    data.command
                )
                data.command = Command.NONE
                GXDLMS.get_pdu(settings, data)
                _api_slot(data, "cipher_index", "cipherIndex").value = data.data.size

    handleGloDedResponse = _deprecated_method(
        handle_glo_ded_response, "handleGloDedResponse", "handle_glo_ded_response"
    )

    @classmethod
    @_canonical_api(
        "handleGeneralCiphering", "handle_general_ciphering", "class", {}, "method"
    )
    def handle_general_ciphering(cls, settings, data):
        # pylint: disable=broad-except
        """Execute the handle general ciphering operation using the supplied protocol state."""
        if settings.cipher is None:
            raise ValueError("Secure connection is not supported.")
        if (_api_value(data, "more_data", "moreData") & RequestTypes.FRAME) == 0:
            data.data.position = data.data.position - 1
            p = AesGcmParameter(
                0,
                _api_value(settings, "source_system_title", "sourceSystemTitle"),
                _api_value(settings.cipher, "block_cipher_key", "blockCipherKey"),
                _api_value(settings.cipher, "authentication_key", "authenticationKey"),
            )
            tmp = cls._decrypt_pdu(settings, p, data.data)
            # pylint: disable=W0212
            settings._onPduEventHandler(
                _api_value(data, "more_data", "moreData") == 0, tmp
            )

            data.data.clear()
            data.data.set(tmp)
            data.command = Command.NONE
            if p.security:
                try:
                    GXDLMS.get_pdu(settings, data)
                except Exception as ex:
                    if data.xml is None:
                        raise ex
            if data.xml:
                _api_value(data.xml, "append_start_tag", "appendStartTag")(
                    Command.GENERAL_CIPHERING
                )
                _api_value(data.xml, "append_line", "appendLine")(
                    TranslatorTags.TRANSACTION_ID,
                    None,
                    _api_value(data.xml, "integer_to_hex", "integerToHex")(
                        _api_value(p, "invocation_counter", "invocationCounter"),
                        16,
                        True,
                    ),
                )
                _api_value(data.xml, "append_line", "appendLine")(
                    TranslatorTags.ORIGINATOR_SYSTEM_TITLE,
                    None,
                    GXByteBuffer.hex(
                        _api_value(p, "system_title", "systemTitle"), False
                    ),
                )
                _api_value(data.xml, "append_line", "appendLine")(
                    TranslatorTags.RECIPIENT_SYSTEM_TITLE,
                    None,
                    GXByteBuffer.hex(
                        _api_value(p, "recipient_system_title", "recipientSystemTitle"),
                        False,
                    ),
                )
                _api_value(data.xml, "append_line", "appendLine")(
                    TranslatorTags.DATE_TIME,
                    None,
                    GXByteBuffer.hex(_api_value(p, "date_time", "dateTime"), False),
                )
                _api_value(data.xml, "append_line", "appendLine")(
                    TranslatorTags.OTHER_INFORMATION,
                    None,
                    GXByteBuffer.hex(
                        _api_value(p, "other_information", "otherInformation"), False
                    ),
                )
                _api_value(data.xml, "append_start_tag", "appendStartTag")(
                    TranslatorTags.KEY_INFO
                )
                _api_value(data.xml, "append_start_tag", "appendStartTag")(
                    TranslatorTags.AGREED_KEY
                )
                _api_value(data.xml, "append_line", "appendLine")(
                    TranslatorTags.KEY_PARAMETERS,
                    None,
                    _api_value(data.xml, "integer_to_hex", "integerToHex")(
                        _api_value(p, "key_parameters", "keyParameters"), 2, True
                    ),
                )
                _api_value(data.xml, "append_line", "appendLine")(
                    TranslatorTags.KEY_CIPHERED_DATA,
                    None,
                    GXByteBuffer.hex(
                        _api_value(p, "key_ciphered_data", "keyCipheredData"), False
                    ),
                )
                _api_value(data.xml, "append_end_tag", "appendEndTag")(
                    TranslatorTags.AGREED_KEY
                )
                _api_value(data.xml, "append_end_tag", "appendEndTag")(
                    TranslatorTags.KEY_INFO
                )
                _api_value(data.xml, "append_line", "appendLine")(
                    TranslatorTags.CIPHERED_CONTENT,
                    None,
                    GXByteBuffer.hex(
                        _api_value(p, "ciphered_content", "cipheredContent"), False
                    ),
                )
                _api_value(data.xml, "append_end_tag", "appendEndTag")(
                    Command.GENERAL_CIPHERING
                )

    handleGeneralCiphering = _deprecated_method(
        handle_general_ciphering, "handleGeneralCiphering", "handle_general_ciphering"
    )

    @classmethod
    @_canonical_api("getValueFromData", "get_value_from_data", "class", {}, "method")
    def get_value_from_data(cls, settings, reply):
        """Return the current value from data value."""
        data = reply.data
        info = _GXDataInfo()
        if isinstance(reply.value, list):
            info.type_ = DataType.ARRAY
            info.count = _api_value(reply, "total_count", "totalCount")
            info.index = _api_value(reply, "get_count", "getCount")()
        index = data.position
        data.position = _api_value(reply, "read_position", "readPosition")
        try:
            value = _GXCommon.get_data(settings, data, info)
            if value is not None:
                if not isinstance(value, list):
                    _api_slot(reply, "value_type", "valueType").value = info.type_
                    reply.value = value
                    _api_slot(reply, "total_count", "totalCount").value = 0
                    _api_slot(reply, "read_position", "readPosition").value = (
                        data.position
                    )
                else:
                    if value:
                        if reply.value is None:
                            reply.value = value
                        else:
                            list_ = []
                            list_ += reply.value
                            list_ += value
                            reply.value = list_
                    _api_slot(reply, "read_position", "readPosition").value = (
                        data.position
                    )
                    _api_slot(reply, "total_count", "totalCount").value = info.count
            elif info.complete and reply.command == Command.DATA_NOTIFICATION:
                _api_slot(reply, "read_position", "readPosition").value = data.position
        finally:
            data.position = index
        if (
            reply.command != Command.DATA_NOTIFICATION
            and info.complete
            and _api_value(reply, "more_data", "moreData") == RequestTypes.NONE
        ):
            if settings:
                _api_value(settings, "reset_block_index", "resetBlockIndex")()
            data.position = 0

    getValueFromData = _deprecated_method(
        get_value_from_data, "getValueFromData", "get_value_from_data"
    )

    @classmethod
    @_canonical_api("getData", "get_data", "class", {}, "method")
    def get_data(cls, settings, reply, data, notify):
        """Return the current data value."""
        frame_ = 0
        isLast = True
        isNotify = False
        target = data
        index = reply.position
        if _api_value(settings, "interface_type", "interfaceType") in (
            InterfaceType.HDLC,
            InterfaceType.HDLC_WITH_MODE_E,
        ):
            frame_ = GXDLMS.get_hdlc_data(
                _api_value(settings, "is_server", "isServer"),
                settings,
                reply,
                target,
                notify,
            )
            isLast = (frame_ & 0x10) != 0
            if notify and frame_ in (0x13, 0x3):
                target = notify
                isNotify = True
            _api_slot(target, "frame_id", "frameId").value = frame_
        elif (
            _api_value(settings, "interface_type", "interfaceType")
            == InterfaceType.WRAPPER
        ):
            if not GXDLMS.__getTcpData(settings, reply, target, notify):
                target = notify
                isNotify = True
        elif (
            _api_value(settings, "interface_type", "interfaceType")
            == InterfaceType.WIRELESS_MBUS
        ):
            GXDLMS.__getWirelessMBusData(settings, reply, target)
        elif (
            _api_value(settings, "interface_type", "interfaceType") == InterfaceType.PDU
        ):
            _api_slot(target, "packet_length", "packetLength").value = len(reply)
            target.complete = _api_value(target, "packet_length", "packetLength") != 0
        elif (
            _api_value(settings, "interface_type", "interfaceType") == InterfaceType.PLC
        ):
            GXDLMS.__getPlcData(settings, reply, data)
        elif (
            _api_value(settings, "interface_type", "interfaceType")
            == InterfaceType.PLC_HDLC
        ):
            frame_ = GXDLMS.__getPlcHdlcData(settings, reply, data)
        elif (
            _api_value(settings, "interface_type", "interfaceType")
            == InterfaceType.WIRED_MBUS
        ):
            GXDLMS.__getWiredMBusData(settings, reply, data)
        else:
            raise ValueError("Invalid Interface type.")
        if not target.complete:
            reply.position = index
            return False
        if settings.is_server and settings.interface_type in (InterfaceType.HDLC,InterfaceType.HDLC_WITH_MODE_E):
            if getattr(settings,'hdlc_sequence_error',0) or (not settings.connected&ConnectionState.HDLC and frame_&3!=3):
                target.command=Command.NONE
                reply.position=min(reply.size,target.packet_length+1)
                return True
        if (
            _api_value(settings, "interface_type", "interfaceType")
            != InterfaceType.PLC_HDLC
        ):
            GXDLMS.get_data_from_frame(
                reply,
                target,
                GXDLMS.use_hdlc(
                    _api_value(settings, "interface_type", "interfaceType")
                ),
            )
        # If keepalive or get next frame request.
        if data.xml or (
            (
                frame_ not in (0x13, 0x3)
                or _api_value(data, "is_more_data", "isMoreData")()
            )
            and (frame_ & 0x1) != 0
        ):
            if frame_ == 0x3 and _api_value(target, "is_more_data", "isMoreData")():
                tmp = GXDLMS.get_data(settings, reply, data, notify)
                target.data.position = 0
                return tmp
            return True

        if frame_ == 0x13 and not _api_value(target, "is_more_data", "isMoreData")():
            target.data.position = 0

        GXDLMS.get_pdu(settings, target)
        if notify and not isNotify:
            # Check command to make sure it's not notify message.
            if data.command in (
                Command.DATA_NOTIFICATION,
                Command.GLO_EVENT_NOTIFICATION,
                Command.INFORMATION_REPORT,
                Command.EVENT_NOTIFICATION,
                Command.DED_INFORMATION_REPORT_REQUEST,
                Command.DED_EVENT_NOTIFICATION,
            ):
                isNotify = True
                notify.complete = data.complete
                _api_slot(notify, "more_data", "moreData").value = _api_value(
                    data, "more_data", "moreData"
                )
                notify.command = data.command
                notify.invoke_id = data.invoke_id
                notify.ciphered_command = data.ciphered_command
                data.command = Command.NONE
                notify.time = data.time
                data.time = None
                notify.data.set(data.data)
                data.data.trim()
                notify.value = data.value
                data.value = None
        if not isLast or (
            _api_value(data, "more_data", "moreData") == RequestTypes.GBT
            and reply.available() != 0
        ):
            return GXDLMS.get_data(settings, reply, data, notify)
        if isNotify:
            return False
        return True

    getData = _deprecated_method(get_data, "getData", "get_data")

    @classmethod
    @_canonical_api("getDataFromFrame", "get_data_from_frame", "class", {}, "method")
    def get_data_from_frame(cls, reply, info, hdlc):
        """Return the current data from frame value."""
        data = info.data
        offset = len(data)
        cnt = _api_value(info, "packet_length", "packetLength") - reply.position
        if cnt != 0:
            data.capacity = offset + cnt
            data.set(reply, reply.position, cnt)
            if hdlc:
                reply.position = reply.position + 3
        data.position = offset

    getDataFromFrame = _deprecated_method(
        get_data_from_frame, "getDataFromFrame", "get_data_from_frame"
    )

    @classmethod
    @_canonical_api("getDataFromBlock", "get_data_from_block", "class", {}, "method")
    def get_data_from_block(cls, data, index):
        # pylint: disable=protected-access
        """Return the current data from block value."""
        if len(data) == data.position:
            data.clear()
            return 0
        len_ = data.position - index
        data._data[data.position - len_ : data.position] = data._data[
            data.position : len(data)
        ]
        data.position = data.position - len_
        data.size = len(data) - len_
        return len

    getDataFromBlock = _deprecated_method(
        get_data_from_block, "getDataFromBlock", "get_data_from_block"
    )

    @classmethod
    @_canonical_api(
        "getActionInfo",
        "get_action_info",
        "class",
        {"objectType": "object_type"},
        "method",
    )
    def get_action_info(cls, object_type, value, count):
        """Return the current action info value."""
        if object_type == ObjectType.IMAGE_TRANSFER:
            value[0] = 0x40
            count[0] = 4
        elif object_type == ObjectType.ACTIVITY_CALENDAR:
            value[0] = 0x50
            count[0] = 1
        elif object_type == ObjectType.ASSOCIATION_LOGICAL_NAME:
            value[0] = 0x60
            count[0] = 4
        elif object_type == ObjectType.ASSOCIATION_SHORT_NAME:
            value[0] = 0x20
            count[0] = 8
        elif object_type == ObjectType.CLOCK:
            value[0] = 0x60
            count[0] = 6
            value[0] = 0x48
            count[0] = 2
            value[0] = 0x38
            count[0] = 1
        elif object_type == ObjectType.IP4_SETUP:
            value[0] = 0x60
            count[0] = 3
        elif object_type == ObjectType.MBUS_SLAVE_PORT_SETUP:
            value[0] = 0x60
            count[0] = 8
        elif object_type == ObjectType.PROFILE_GENERIC:
            value[0] = 0x58
            count[0] = 4
            value[0] = 0x28
            count[0] = 1
            value[0] = 0x30
            count[0] = 3
            value[0] = 0x28
            count[0] = 2
        elif object_type == ObjectType.SAP_ASSIGNMENT:
            pass
        elif object_type == ObjectType.SCRIPT_TABLE:
            value[0] = 0x20
            count[0] = 1
        elif object_type == ObjectType.SPECIAL_DAYS_TABLE:
            value[0] = 0x10
            count[0] = 2
        elif object_type == ObjectType.SECURITY_SETUP:
            value[0] = 0x30
            count[0] = 8
        elif object_type == ObjectType.DISCONNECT_CONTROL:
            value[0] = 0x20
            count[0] = 2
        elif object_type == ObjectType.PUSH_SETUP:
            value[0] = 0x38
            count[0] = 1
        else:
            count[0] = 0
            value[0] = 0

    getActionInfo = _deprecated_method(
        get_action_info, "getActionInfo", "get_action_info"
    )

    @classmethod
    @_canonical_api(
        "parseSnrmUaResponse", "parse_snrm_ua_response", "class", {}, "method"
    )
    def parse_snrm_ua_response(cls, data, settings):
        """Execute the parse snrm ua response operation using the supplied protocol state."""
        if data.available() != 0:
            _api_value(data, "get_uint8", "getUInt8")()
            _api_value(data, "get_uint8", "getUInt8")()
            _api_value(data, "get_uint8", "getUInt8")()
            while data.position < len(data):
                id_ = _api_value(data, "get_uint8", "getUInt8")()
                len2 = _api_value(data, "get_uint8", "getUInt8")()
                if len2 == 1:
                    val = _api_value(data, "get_uint8", "getUInt8")()
                elif len2 == 2:
                    val = _api_value(data, "get_uint16", "getUInt16")()
                elif len2 == 4:
                    val = _api_value(data, "get_uint32", "getUInt32")()
                else:
                    raise Exception("Invalid Exception.")
                if id_ == _HDLCInfo.MAX_INFO_RX:
                    _api_slot(settings, "max_info_tx", "maxInfoTX").value = val
                elif id_ == _HDLCInfo.MAX_INFO_TX:
                    _api_slot(settings, "max_info_rx", "maxInfoRX").value = val
                elif id_ == _HDLCInfo.WINDOW_SIZE_RX:
                    _api_slot(settings, "window_size_tx", "windowSizeTX").value = val
                elif id_ == _HDLCInfo.WINDOW_SIZE_TX:
                    _api_slot(settings, "window_size_rx", "windowSizeRX").value = val
                else:
                    raise Exception("Invalid UA response.")

    parseSnrmUaResponse = _deprecated_method(
        parse_snrm_ua_response, "parseSnrmUaResponse", "parse_snrm_ua_response"
    )

    @classmethod
    @_canonical_api(
        "appendHdlcParameter", "append_hdlc_parameter", "class", {}, "method"
    )
    def append_hdlc_parameter(cls, data, value):
        """Execute the append hdlc parameter operation using the supplied protocol state."""
        if value < 0x100:
            _api_value(data, "set_uint8", "setUInt8")(1)
            _api_value(data, "set_uint8", "setUInt8")(value)
        else:
            _api_value(data, "set_uint8", "setUInt8")(2)
            _api_value(data, "set_uint16", "setUInt16")(value)

    appendHdlcParameter = _deprecated_method(
        append_hdlc_parameter, "appendHdlcParameter", "append_hdlc_parameter"
    )
