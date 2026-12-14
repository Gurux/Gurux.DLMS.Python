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
"""Public protocol APIs for GXDLMSSNCommandHandler; obsolete spellings remain compatible."""

from __future__ import print_function

from ._api_migration import _api_slot, _api_value, _canonical_api, _deprecated_method


from .enums.TranslatorOutputType import TranslatorOutputType
from .TranslatorTags import TranslatorTags
from .ConfirmedServiceError import ConfirmedServiceError
from .ServiceError import ServiceError
from .enums import (
    Command,
    ErrorCode,
    DataType,
    AccessMode,
    Service,
    ObjectType,
    MethodAccessMode,
)
from .VariableAccessSpecification import VariableAccessSpecification
from .internal._GXCommon import _GXCommon
from .internal._GXDataInfo import _GXDataInfo
from .GXByteBuffer import GXByteBuffer
from .GXDLMS import GXDLMS
from .GXDLMSSNParameters import GXDLMSSNParameters
from .SingleReadResponse import SingleReadResponse
from .GXSNInfo import GXSNInfo
from .ValueEventArgs import ValueEventArgs
from .GXDLMSLongTransaction import GXDLMSLongTransaction
from .SingleWriteResponse import SingleWriteResponse


# pylint: disable=bad-option-value,too-many-locals,too-many-arguments,old-style-class
class GXDLMSSNCommandHandler:
    # Constructor.
    """Protocol state and operations for GXDLMSSNCommandHandler."""

    def __init__(self):
        pass

    @classmethod
    @_canonical_api(
        "handleRead", "handle_read", "class", {"replyData": "reply_data"}, "method"
    )
    def handle_read(
        cls, settings, server, type_, data, list_, reads, actions, reply_data, xml
    ):
        #  GetRequest normal
        """Execute the handle read operation using the supplied protocol state."""
        sn = _api_value(data, "get_int16", "getInt16")()
        if xml:
            if (
                _api_value(xml, "output_type", "outputType")
                == TranslatorOutputType.STANDARD_XML
            ):
                _api_value(xml, "append_start_tag", "appendStartTag")(
                    TranslatorTags.VARIABLE_ACCESS_SPECIFICATION
                )
            else:
                sn &= 0xFFFF
            if type_ == VariableAccessSpecification.PARAMETERISED_ACCESS:
                _api_value(xml, "append_start_tag", "appendStartTag")(
                    Command.READ_REQUEST,
                    VariableAccessSpecification.PARAMETERISED_ACCESS,
                )
                _api_value(xml, "append_line", "appendLine")(
                    Command.READ_REQUEST << 8
                    | VariableAccessSpecification.VARIABLE_NAME,
                    "Value",
                    _api_value(xml, "integer_to_hex", "integerToHex")(sn, 4),
                )
                _api_value(xml, "append_line", "appendLine")(
                    TranslatorTags.SELECTOR,
                    "Value",
                    _api_value(xml, "integer_to_hex", "integerToHex")(
                        _api_value(data, "get_uint8", "getUInt8")(), 2
                    ),
                )
                di = _GXDataInfo()
                di.xml = xml
                _api_value(xml, "append_start_tag", "appendStartTag")(
                    TranslatorTags.PARAMETER
                )
                _GXCommon.get_data(settings, data, di)
                _api_value(xml, "append_end_tag", "appendEndTag")(
                    TranslatorTags.PARAMETER
                )
                _api_value(xml, "append_end_tag", "appendEndTag")(
                    Command.READ_REQUEST,
                    VariableAccessSpecification.PARAMETERISED_ACCESS,
                )
            else:
                _api_value(xml, "append_line", "appendLine")(
                    Command.READ_REQUEST << 8
                    | VariableAccessSpecification.VARIABLE_NAME,
                    "Value",
                    _api_value(xml, "integer_to_hex", "integerToHex")(sn, 4),
                )
            if (
                _api_value(xml, "output_type", "outputType")
                == TranslatorOutputType.STANDARD_XML
            ):
                _api_value(xml, "append_end_tag", "appendEndTag")(
                    TranslatorTags.VARIABLE_ACCESS_SPECIFICATION
                )
            return
        sn = sn & 0xFFFF
        i = cls.find_sn_object(server, server.settings, sn)
        e = ValueEventArgs(server, i.item, i.index, 0, None)
        e.action = i.action
        if type_ == VariableAccessSpecification.PARAMETERISED_ACCESS:
            e.selector = _api_value(data, "get_uint8", "getUInt8")()
            di = _GXDataInfo()
            e.parameters = _GXCommon.get_data(settings, data, di)
        #  Return error if connection is not established.
        if not _api_value(settings, "accept_connection", "acceptConnection")() and (
            not e.action
            or _api_value(e.target, "short_name", "shortName") != 0xFA00
            or e.index != 8
        ):
            reply_data.set(
                _api_value(
                    server,
                    "generate_confirmed_service_error",
                    "generateConfirmedServiceError",
                )(
                    ConfirmedServiceError.INITIATE_ERROR,
                    ServiceError.SERVICE,
                    Service.UNSUPPORTED,
                )
            )
            return
        list_.append(e)
        if (
            not e.action
            and _api_value(server, "on_get_attribute_access", "onGetAttributeAccess")(e)
            == AccessMode.NO_ACCESS
        ):
            e.error = ErrorCode.READ_WRITE_DENIED
        elif (
            e.action
            and _api_value(server, "on_get_method_access", "onGetMethodAccess")(e)
            == MethodAccessMode.NO_ACCESS
        ):
            e.error = ErrorCode.READ_WRITE_DENIED
        else:
            if e.action:
                actions.append(e)
            else:
                reads.append(e)

    handleRead = _deprecated_method(handle_read, "handleRead", "handle_read")

    #
    # Handle read Block in blocks.
    #
    # @param data
    #            Received data.
    #
    @classmethod
    @_canonical_api(
        "handleReadBlockNumberAccess",
        "handle_read_block_number_access",
        "class",
        {"replyData": "reply_data"},
        "method",
    )
    def handle_read_block_number_access(cls, settings, server, data, reply_data, xml):
        """Handle read Block in blocks. Received data."""
        blockNumber = _api_value(data, "get_uint16", "getUInt16")()
        if xml:
            _api_value(xml, "append_start_tag", "appendStartTag")(
                Command.READ_REQUEST, VariableAccessSpecification.BLOCK_NUMBER_ACCESS
            )
            _api_value(xml, "append_line", "appendLine")(
                TranslatorTags.BLOCK_NUMBER,
                "Value",
                _api_value(xml, "integer_to_hex", "integerToHex")(blockNumber, 4),
            )
            _api_value(xml, "append_end_tag", "appendEndTag")(
                Command.READ_REQUEST, VariableAccessSpecification.BLOCK_NUMBER_ACCESS
            )
            return
        bb = GXByteBuffer()
        if blockNumber != _api_value(settings, "block_index", "blockIndex"):
            _api_value(bb, "set_uint8", "setUInt8")(ErrorCode.DATA_BLOCK_NUMBER_INVALID)
            GXDLMS.get_sn_pdu(
                GXDLMSSNParameters(
                    settings,
                    Command.READ_RESPONSE,
                    1,
                    SingleReadResponse.DATA_ACCESS_ERROR,
                    bb,
                    None,
                ),
                reply_data,
            )
            _api_value(settings, "reset_block_index", "resetBlockIndex")()
            return
        if (
            settings.index != settings.count
            and server.transaction.data.size
            < _api_value(settings, "max_pdu_size", "maxPduSize")
        ):
            reads = []
            actions = []
            for it in server.transaction.targets:
                if it.action:
                    actions.append(it)
                else:
                    reads.append(it)
            if reads:
                _api_value(server, "on_pre_read", "onPreRead")(reads)
            if actions:
                _api_value(server, "on_pre_action", "onPreAction")(actions)
            cls.get_read_data(
                settings, server.transaction.targets, server.transaction.data
            )
            if reads:
                _api_value(server, "on_post_read", "onPostRead")(reads)
            if actions:
                _api_value(server, "on_post_action", "onPostAction")(actions)
        _api_value(settings, "increase_block_index", "increaseBlockIndex")()
        p = GXDLMSSNParameters(
            settings,
            Command.READ_RESPONSE,
            1,
            SingleReadResponse.DATA_BLOCK_RESULT,
            bb,
            server.transaction.data,
        )
        _api_slot(p, "multiple_blocks", "multipleBlocks").value = True
        GXDLMS.get_sn_pdu(p, reply_data)
        if server.transaction.data.size == server.transaction.data.position:
            server.transaction = None
            _api_value(settings, "reset_block_index", "resetBlockIndex")()
        else:
            server.transaction.data.strip()

    handleReadBlockNumberAccess = _deprecated_method(
        handle_read_block_number_access,
        "handleReadBlockNumberAccess",
        "handle_read_block_number_access",
    )

    @classmethod
    @_canonical_api("getReadData", "get_read_data", "class", {}, "method")
    def get_read_data(cls, settings, list_, data):
        """Return the current read data value."""
        value = None
        first = True
        type_ = SingleReadResponse.DATA
        for e in list_:
            if e.handled:
                value = e.value
            else:
                if e.action:
                    value = e.target.invoke(settings, e)
                else:
                    value = _api_value(e.target, "get_value", "getValue")(settings, e)
            if e.error == ErrorCode.OK:
                if not first and list_:
                    _api_value(data, "set_uint8", "setUInt8")(SingleReadResponse.DATA)
                if e.action:
                    _GXCommon.set_data(
                        settings, data, _GXCommon.get_dlms_data_type(value), value
                    )
                else:
                    GXDLMS.append_data(settings, e.target, e.index, data, value)
            else:
                if not first and list_:
                    _api_value(data, "set_uint8", "setUInt8")(
                        SingleReadResponse.DATA_ACCESS_ERROR
                    )
                _api_value(data, "set_uint8", "setUInt8")(e.error)
                type_ = SingleReadResponse.DATA_ACCESS_ERROR
            first = False
        return type_

    getReadData = _deprecated_method(get_read_data, "getReadData", "get_read_data")

    @classmethod
    @_canonical_api(
        "handleReadDataBlockAccess",
        "handle_read_data_block_access",
        "class",
        {"replyData": "reply_data"},
        "method",
    )
    def handle_read_data_block_access(
        cls, settings, server, command, data, cnt, reply_data, xml
    ):
        """Execute the handle read data block access operation using the supplied protocol state."""
        bb = GXByteBuffer()
        lastBlock = _api_value(data, "get_uint8", "getUInt8")()
        blockNumber = _api_value(data, "get_uint16", "getUInt16")()
        if xml:
            if command == Command.WRITE_RESPONSE:
                _api_value(xml, "append_start_tag", "appendStartTag")(
                    TranslatorTags.WRITE_DATA_BLOCK_ACCESS
                )
            else:
                _api_value(xml, "append_start_tag", "appendStartTag")(
                    TranslatorTags.READ_DATA_BLOCK_ACCESS
                )
            _api_value(xml, "append_line", "appendLine")(
                '<LastBlock Value="'
                + _api_value(xml, "integer_to_hex", "integerToHex")(lastBlock, 2)
                + '" />'
            )
            _api_value(xml, "append_line", "appendLine")(
                '<BlockNumber Value="'
                + _api_value(xml, "integer_to_hex", "integerToHex")(blockNumber, 4)
                + '" />'
            )
            if command == Command.WRITE_RESPONSE:
                _api_value(xml, "append_end_tag", "appendEndTag")(
                    TranslatorTags.WRITE_DATA_BLOCK_ACCESS
                )
            else:
                _api_value(xml, "append_end_tag", "appendEndTag")(
                    TranslatorTags.READ_DATA_BLOCK_ACCESS
                )
            return
        if blockNumber != _api_value(settings, "block_index", "blockIndex"):
            _api_value(bb, "set_uint8", "setUInt8")(ErrorCode.DATA_BLOCK_NUMBER_INVALID)
            GXDLMS.get_sn_pdu(
                GXDLMSSNParameters(
                    settings, command, 1, SingleReadResponse.DATA_ACCESS_ERROR, bb, None
                ),
                reply_data,
            )
            _api_value(settings, "reset_block_index", "resetBlockIndex")()
            return
        count = 1
        type1 = DataType.OCTET_STRING
        if command == Command.WRITE_RESPONSE:
            count = _api_value(data, "get_uint8", "getUInt8")()
            type1 = _api_value(data, "get_uint8", "getUInt8")()
        size = _GXCommon.get_object_count(data)
        realSize = len(data) - data.position
        if count != 1 or type1 != DataType.OCTET_STRING or size != realSize:
            _api_value(bb, "set_uint8", "setUInt8")(ErrorCode.DATA_BLOCK_UNAVAILABLE)
            GXDLMS.get_sn_pdu(
                GXDLMSSNParameters(
                    settings,
                    command,
                    cnt,
                    SingleReadResponse.DATA_ACCESS_ERROR,
                    bb,
                    None,
                ),
                reply_data,
            )
            _api_value(settings, "reset_block_index", "resetBlockIndex")()
            return
        if server.transaction is None:
            server.setTransaction(GXDLMSLongTransaction(None, command, data))
        else:
            server.transaction.data.set(data)
        if lastBlock == 0:
            # pylint: disable=bad-option-value,redefined-variable-type
            _api_value(bb, "set_uint16", "setUInt16")(blockNumber)
            _api_value(settings, "increase_block_index", "increaseBlockIndex")()
            if command == Command.READ_RESPONSE:
                type2 = SingleReadResponse.BLOCK_NUMBER
            else:
                type2 = SingleWriteResponse.BLOCK_NUMBER
            GXDLMS.get_sn_pdu(
                GXDLMSSNParameters(settings, command, cnt, type2, None, bb), reply_data
            )
            return
        if server.transaction:
            data.size(0)
            data.set(server.transaction.data)
            server.setTransaction(None)
        if command == Command.READ_RESPONSE:
            cls.handle_read_request(settings, server, data, reply_data, xml)
        else:
            cls.handle_write_request(settings, server, data, reply_data, xml)
        _api_value(settings, "reset_block_index", "resetBlockIndex")()

    handleReadDataBlockAccess = _deprecated_method(
        handle_read_data_block_access,
        "handleReadDataBlockAccess",
        "handle_read_data_block_access",
    )

    @classmethod
    @_canonical_api(
        "handleReadRequest",
        "handle_read_request",
        "class",
        {"replyData": "reply_data"},
        "method",
    )
    def handle_read_request(cls, settings, server, data, reply_data, xml):
        """Execute the handle read request operation using the supplied protocol state."""
        bb = GXByteBuffer()
        cnt = 0xFF
        list_ = []
        if xml is None and not data:
            if server.transaction:
                return
            bb.set(reply_data)
            reply_data.clear()
            for it in server.transaction.targets:
                list_.append(it)
        else:
            cnt = _GXCommon.get_object_count(data)
            reads = []
            actions = []
            if xml:
                _api_value(xml, "append_start_tag", "appendStartTag")(
                    Command.READ_REQUEST,
                    "Qty",
                    _api_value(xml, "integer_to_hex", "integerToHex")(cnt, 2),
                )
            pos = 0
            while pos != cnt:
                type_ = _api_value(data, "get_uint8", "getUInt8")()
                if type_ in (
                    VariableAccessSpecification.VARIABLE_NAME,
                    VariableAccessSpecification.PARAMETERISED_ACCESS,
                ):
                    cls.handle_read(
                        settings,
                        server,
                        type_,
                        data,
                        list_,
                        reads,
                        actions,
                        reply_data,
                        xml,
                    )
                elif type_ == VariableAccessSpecification.BLOCK_NUMBER_ACCESS:
                    cls.handle_read_block_number_access(
                        settings, server, data, reply_data, xml
                    )
                    if xml:
                        _api_value(xml, "append_end_tag", "appendEndTag")(
                            Command.READ_REQUEST
                        )
                    return
                elif type_ == VariableAccessSpecification.READ_DATA_BLOCK_ACCESS:
                    cls.handle_read_data_block_access(
                        settings,
                        server,
                        Command.READ_RESPONSE,
                        data,
                        cnt,
                        reply_data,
                        xml,
                    )
                    if xml:
                        _api_value(xml, "append_end_tag", "appendEndTag")(
                            Command.READ_REQUEST
                        )
                    return
                else:
                    cls.return_sn_error(
                        settings,
                        Command.READ_RESPONSE,
                        ErrorCode.READ_WRITE_DENIED,
                        reply_data,
                    )
                    return
                pos += 1
            if reads:
                _api_value(server, "on_pre_read", "onPreRead")(reads)
            if actions:
                _api_value(server, "on_pre_action", "onPreAction")(actions)
        if xml:
            _api_value(xml, "append_end_tag", "appendEndTag")(Command.READ_REQUEST)
            return
        requestType = cls.get_read_data(settings, list_, bb)
        p = GXDLMSSNParameters(
            settings, Command.READ_RESPONSE, cnt, requestType, None, bb
        )
        GXDLMS.get_sn_pdu(p, reply_data)
        if server.transaction() is None and (
            len(bb) != bb.position or settings.count != settings.index
        ):
            reads = []
            for it in list_:
                reads.append(it)
            if reads:
                _api_value(server, "on_post_read", "onPostRead")(reads)
            server.setTransaction(
                GXDLMSLongTransaction(reads, Command.READ_REQUEST, bb)
            )
        elif server.transaction:
            reply_data.set(bb)
            return

    handleReadRequest = _deprecated_method(
        handle_read_request, "handleReadRequest", "handle_read_request"
    )

    @classmethod
    @_canonical_api(
        "returnSNError",
        "return_sn_error",
        "class",
        {"replyData": "reply_data"},
        "method",
    )
    def return_sn_error(cls, settings, cmd, error, reply_data):
        """Execute the return snerror operation using the supplied protocol state."""
        bb = GXByteBuffer()
        _api_value(bb, "set_uint8", "setUInt8")(error)
        GXDLMS.get_sn_pdu(
            GXDLMSSNParameters(
                settings, cmd, 1, SingleReadResponse.DATA_ACCESS_ERROR, bb, None
            ),
            reply_data,
        )
        _api_value(settings, "reset_block_index", "resetBlockIndex")()

    returnSNError = _deprecated_method(
        return_sn_error, "returnSNError", "return_sn_error"
    )

    @classmethod
    @_canonical_api("findSNObject", "find_sn_object", "class", {}, "method")
    def find_sn_object(cls, server, settings, sn):
        """Execute the find snobject operation using the supplied protocol state."""
        i = GXSNInfo()
        offset = [0]
        count = [0]
        for it in settings.objects:
            if sn >= _api_value(it, "short_name", "shortName"):
                if (
                    sn
                    < _api_value(it, "short_name", "shortName")
                    + _api_value(it, "get_attribute_count", "getAttributeCount")() * 8
                ):
                    i.action = False
                    i.item = it
                    i.index = ((sn - _api_value(it, "short_name", "shortName")) / 8) + 1
                    break
                GXDLMS.get_action_info(
                    _api_value(it, "object_type", "objectType"), offset, count
                )
                if sn < _api_value(it, "get_short_name", "getShortName")() + offset[
                    0
                ] + (8 * count[0]):
                    i.item = it
                    i.action = True
                    i.index = (
                        sn - _api_value(it, "short_name", "shortName") - offset[0]
                    ) / 8 + 1
                    break
        if i.item is None and server:
            i.item = _api_value(server, "on_find_object", "onFindObject")(
                ObjectType.NONE, sn, None
            )
        return i

    findSNObject = _deprecated_method(find_sn_object, "findSNObject", "find_sn_object")

    @classmethod
    @_canonical_api(
        "handleWriteRequest",
        "handle_write_request",
        "class",
        {"replyData": "reply_data"},
        "method",
    )
    def handle_write_request(cls, settings, server, data, reply_data, xml):
        """Execute the handle write request operation using the supplied protocol state."""
        if xml is None and not _api_value(
            settings, "accept_connection", "acceptConnection"
        ):
            reply_data.set(
                _api_value(
                    server,
                    "generate_confirmed_service_error",
                    "generateConfirmedServiceError",
                )(
                    ConfirmedServiceError.INITIATE_ERROR,
                    ServiceError.SERVICE,
                    Service.UNSUPPORTED,
                )
            )
            return
        type_ = int()
        value = None
        targets = []
        cnt = _GXCommon.get_object_count(data)
        if xml:
            _api_value(xml, "append_start_tag", "appendStartTag")(Command.WRITE_REQUEST)
            _api_value(xml, "append_start_tag", "appendStartTag")(
                TranslatorTags.LIST_OF_VARIABLE_ACCESS_SPECIFICATION,
                "Qty",
                _api_value(xml, "integer_to_hex", "integerToHex")(cnt, 2),
            )
            if (
                _api_value(xml, "output_type", "outputType")
                == TranslatorOutputType.STANDARD_XML
            ):
                _api_value(xml, "append_start_tag", "appendStartTag")(
                    TranslatorTags.VARIABLE_ACCESS_SPECIFICATION
                )
        results = GXByteBuffer(cnt)
        pos = 0
        while pos != cnt:
            type_ = _api_value(data, "get_uint8", "getUInt8")()
            if type_ == VariableAccessSpecification.VARIABLE_NAME:
                sn = _api_value(data, "get_uint16", "getUInt16")()
                if xml:
                    _api_value(xml, "append_line", "appendLine")(
                        Command.WRITE_REQUEST << 8
                        | VariableAccessSpecification.VARIABLE_NAME,
                        "Value",
                        _api_value(xml, "integer_to_hex", "integerToHex")(sn, 4),
                    )
                else:
                    i = cls.find_sn_object(server, server.settings, sn)
                    targets.append(i)
                    if i is None:
                        _api_value(results, "set_uint8", "setUInt8")(
                            ErrorCode.UNDEFINED_OBJECT
                        )
                    else:
                        _api_value(results, "set_uint8", "setUInt8")(ErrorCode.OK)
            elif type_ == VariableAccessSpecification.WRITE_DATA_BLOCK_ACCESS:
                cls.handle_read_data_block_access(
                    settings, server, Command.WRITE_RESPONSE, data, cnt, reply_data, xml
                )
                if xml is None:
                    return
            else:
                _api_value(results, "set_uint8", "setUInt8")(ErrorCode.HARDWARE_FAULT)
            pos += 1
        if xml:
            if (
                _api_value(xml, "output_type", "outputType")
                == TranslatorOutputType.STANDARD_XML
            ):
                _api_value(xml, "append_end_tag", "appendEndTag")(
                    TranslatorTags.VARIABLE_ACCESS_SPECIFICATION
                )
            _api_value(xml, "append_end_tag", "appendEndTag")(
                TranslatorTags.LIST_OF_VARIABLE_ACCESS_SPECIFICATION
            )
        cnt = _GXCommon.get_object_count(data)
        di = _GXDataInfo()
        if xml:
            di.xml = xml
            _api_value(xml, "append_start_tag", "appendStartTag")(
                TranslatorTags.LIST_OF_DATA,
                "Qty",
                _api_value(xml, "integer_to_hex", "integerToHex")(cnt, 2),
            )
        pos = 0
        while pos != cnt:
            di.clear()
            if xml:
                if (
                    _api_value(xml, "output_type", "outputType")
                    == TranslatorOutputType.STANDARD_XML
                ):
                    _api_value(xml, "append_start_tag", "appendStartTag")(
                        Command.WRITE_REQUEST << 8 | SingleReadResponse.DATA
                    )
                value = _GXCommon.get_data(settings, data, di)
                if not di.complete:
                    value = GXByteBuffer.hex(
                        data.data, False, data.position, len(data) - data.position
                    )
                    _api_value(xml, "append_line", "appendLine")(
                        _GXCommon.DATA_TYPE_OFFSET + di.type, "Value", str(value)
                    )
                if (
                    _api_value(xml, "output_type", "outputType")
                    == TranslatorOutputType.STANDARD_XML
                ):
                    _api_value(xml, "append_end_tag", "appendEndTag")(
                        Command.WRITE_REQUEST << 8 | SingleReadResponse.DATA
                    )
            elif _api_value(results, "get_uint8", "getUInt8")(pos) == 0:
                target = targets[pos]
                value = _GXCommon.get_data(settings, data, di)
                if isinstance(value, bytearray):
                    dt = _api_value(target.getItem(), "get_data_type", "getDataType")(
                        target.index
                    )
                    if dt not in (DataType.NONE, DataType.OCTET_STRING):
                        value = _GXCommon.change_type(settings, value, dt)
                e = ValueEventArgs(server, target.getItem(), target.index, 0, None)
                am = _api_value(
                    server, "on_get_attribute_access", "onGetAttributeAccess"
                )(e)
                if am not in (AccessMode.WRITE, AccessMode.READ_WRITE):
                    _api_value(results, "set_uint8", "setUInt8")(
                        pos, ErrorCode.READ_WRITE_DENIED
                    )
                else:
                    e.value = value
                    _api_value(server, "on_pre_write", "onPreWrite")(list(e))
                    if e.error != ErrorCode.OK:
                        _api_value(results, "set_uint8", "setUInt8")(pos, e.error)
                    elif not e.handled:
                        _api_value(target.item, "set_value", "setValue")(settings, e)
                    _api_value(server, "on_post_write", "onPostWrite")((e))
            pos += 1
        if xml:
            _api_value(xml, "append_end_tag", "appendEndTag")(
                TranslatorTags.LIST_OF_DATA
            )
            _api_value(xml, "append_end_tag", "appendEndTag")(Command.WRITE_REQUEST)
            return
        bb = GXByteBuffer((2 * cnt))
        ret = int()
        pos = 0
        while pos != cnt:
            ret = _api_value(results, "get_uint8", "getUInt8")(pos)
            if ret != 0:
                _api_value(bb, "set_uint8", "setUInt8")(1)
            _api_value(bb, "set_uint8", "setUInt8")(ret)
            pos += 1
        p = GXDLMSSNParameters(settings, Command.WRITE_RESPONSE, cnt, 0xFF, None, bb)
        GXDLMS.get_sn_pdu(p, reply_data)

    handleWriteRequest = _deprecated_method(
        handle_write_request, "handleWriteRequest", "handle_write_request"
    )

    @classmethod
    @_canonical_api(
        "handleInformationReport", "handle_information_report", "class", {}, "method"
    )
    def handle_information_report(cls, settings, reply, list_):
        """Execute the handle information report operation using the supplied protocol state."""
        data = reply.data
        reply.time = None
        len_ = _api_value(data, "get_uint8", "getUInt8")()
        tmp = None
        if len_ != 0:
            tmp = bytearray(len_)
            data.get(tmp)
            reply.t = _GXCommon.change_type(settings, tmp, DataType.DATETIME)
        type_ = 0
        ot = TranslatorOutputType.SIMPLE_XML
        if reply.xml:
            ot = _api_value(reply.xml, "output_type", "outputType")
        count = _GXCommon.get_object_count(reply.data)
        if reply.xml:
            _api_value(reply.xml, "append_start_tag", "appendStartTag")(
                Command.INFORMATION_REPORT
            )
            if reply.time:
                _api_value(reply.xml, "append_comment", "appendComment")(
                    str(reply.time)
                )
                if ot == TranslatorOutputType.SIMPLE_XML:
                    _api_value(reply.xml, "append_line", "appendLine")(
                        TranslatorTags.CURRENT_TIME, None, GXByteBuffer.hex(tmp, False)
                    )
                else:
                    _api_value(reply.xml, "append_line", "appendLine")(
                        TranslatorTags.CURRENT_TIME,
                        None,
                        _GXCommon.generalized_time(reply.time),
                    )
            _api_value(reply.xml, "append_start_tag", "appendStartTag")(
                TranslatorTags.LIST_OF_VARIABLE_ACCESS_SPECIFICATION,
                "Qty",
                _api_value(reply.xml, "integer_to_hex", "integerToHex")(count, 2),
            )
        pos = 0
        while pos != count:
            type_ = _api_value(data, "get_uint8", "getUInt8")()
            if type_ == VariableAccessSpecification.VARIABLE_NAME:
                sn = _api_value(data, "get_uint16", "getUInt16")()
                if reply.xml:
                    if ot == TranslatorOutputType.STANDARD_XML:
                        _api_value(reply.xml, "append_start_tag", "appendStartTag")(
                            TranslatorTags.VARIABLE_ACCESS_SPECIFICATION
                        )
                    _api_value(reply.xml, "append_line", "appendLine")(
                        Command.WRITE_REQUEST << 8
                        | VariableAccessSpecification.VARIABLE_NAME,
                        "Value",
                        _api_value(reply.xml, "integer_to_hex", "integerToHex")(sn, 4),
                    )
                    if ot == TranslatorOutputType.STANDARD_XML:
                        _api_value(reply.xml, "append_end_tag", "appendEndTag")(
                            TranslatorTags.VARIABLE_ACCESS_SPECIFICATION
                        )
                else:
                    info = cls.find_sn_object(None, settings, sn)
                    if info.item:
                        list_.append((info.item, info.index))
                    else:
                        print("InformationReport message. Unknown object : " + str(sn))
            pos += 1
        if reply.xml:
            _api_value(reply.xml, "append_end_tag", "appendEndTag")(
                TranslatorTags.LIST_OF_VARIABLE_ACCESS_SPECIFICATION
            )
            _api_value(reply.xml, "append_start_tag", "appendStartTag")(
                TranslatorTags.LIST_OF_DATA,
                "Qty",
                _api_value(reply.xml, "integer_to_hex", "integerToHex")(count, 2),
            )
        count = _GXCommon.get_object_count(reply.data)
        di = _GXDataInfo()
        di.xml = reply.xml
        pos = 0
        while pos != count:
            di.clear()
            if reply.xml:
                if ot == TranslatorOutputType.STANDARD_XML:
                    _api_value(reply.xml, "append_start_tag", "appendStartTag")(
                        Command.WRITE_REQUEST << 8 | SingleReadResponse.DATA
                    )
                _GXCommon.get_data(settings, reply.data, di)
                if ot == TranslatorOutputType.STANDARD_XML:
                    _api_value(reply.xml, "append_end_tag", "appendEndTag")(
                        Command.WRITE_REQUEST << 8 | SingleReadResponse.DATA
                    )
            else:
                v = ValueEventArgs(list_[pos].key, list_[pos].value, 0, None)
                v.value = _GXCommon.get_data(settings, reply.data, di)
                _api_value(
                    _api_value(list_.get(pos), "get_key", "getKey")(),
                    "set_value",
                    "setValue",
                )(settings, v)
            pos += 1
        if reply.xml:
            _api_value(reply.xml, "append_end_tag", "appendEndTag")(
                TranslatorTags.LIST_OF_DATA
            )
            _api_value(reply.xml, "append_end_tag", "appendEndTag")(
                Command.INFORMATION_REPORT
            )

    handleInformationReport = _deprecated_method(
        handle_information_report,
        "handleInformationReport",
        "handle_information_report",
    )
