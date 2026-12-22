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

from ._api_migration import _api_value, _canonical_api, _deprecated_method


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

    # pylint: disable=too-many-positional-arguments
    def handle_read(
        cls, settings, server, type_, data, list_, reads, actions, reply_data, xml
    ):
        #  GetRequest normal
        """Execute the handle read operation using the supplied protocol state."""
        sn = data.get_int16()
        if xml:
            if xml.output_type == TranslatorOutputType.STANDARD_XML:
                xml.append_start_tag(TranslatorTags.VARIABLE_ACCESS_SPECIFICATION)
            else:
                sn &= 0xFFFF
            if type_ == VariableAccessSpecification.PARAMETERISED_ACCESS:
                xml.append_start_tag(
                    Command.READ_REQUEST,
                    VariableAccessSpecification.PARAMETERISED_ACCESS,
                )
                xml.append_line(
                    Command.READ_REQUEST << 8
                    | VariableAccessSpecification.VARIABLE_NAME,
                    "Value",
                    xml.integer_to_hex(sn, 4),
                )
                xml.append_line(
                    TranslatorTags.SELECTOR,
                    "Value",
                    xml.integer_to_hex(data.get_uint8(), 2),
                )
                di = _GXDataInfo()
                di.xml = xml
                xml.append_start_tag(TranslatorTags.PARAMETER)
                _GXCommon.get_data(settings, data, di)
                xml.append_end_tag(TranslatorTags.PARAMETER)
                xml.append_end_tag(
                    Command.READ_REQUEST,
                    VariableAccessSpecification.PARAMETERISED_ACCESS,
                )
            else:
                xml.append_line(
                    Command.READ_REQUEST << 8
                    | VariableAccessSpecification.VARIABLE_NAME,
                    "Value",
                    xml.integer_to_hex(sn, 4),
                )
            if xml.output_type == TranslatorOutputType.STANDARD_XML:
                xml.append_end_tag(TranslatorTags.VARIABLE_ACCESS_SPECIFICATION)
            return
        sn = sn & 0xFFFF
        i = cls.find_sn_object(server, server.settings, sn)
        e = ValueEventArgs(server, i.item, i.index, 0, None)
        e.action = i.action
        if type_ == VariableAccessSpecification.PARAMETERISED_ACCESS:
            e.selector = data.get_uint8()
            di = _GXDataInfo()
            e.parameters = _GXCommon.get_data(settings, data, di)
        #  Return error if connection is not established.
        if not settings.accept_connection() and (
            not e.action or e.target.short_name != 0xFA00 or e.index != 8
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
        blockNumber = data.get_uint16()
        if xml:
            xml.append_start_tag(
                Command.READ_REQUEST, VariableAccessSpecification.BLOCK_NUMBER_ACCESS
            )
            xml.append_line(
                TranslatorTags.BLOCK_NUMBER,
                "Value",
                xml.integer_to_hex(blockNumber, 4),
            )
            xml.append_end_tag(
                Command.READ_REQUEST, VariableAccessSpecification.BLOCK_NUMBER_ACCESS
            )
            return
        bb = GXByteBuffer()
        if blockNumber != settings.block_index:
            bb.set_uint8(ErrorCode.DATA_BLOCK_NUMBER_INVALID)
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
            settings.reset_block_index()
            return
        if (
            settings.index != settings.count
            and server.transaction.data.size < settings.max_pdu_size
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
        settings.increase_block_index()
        p = GXDLMSSNParameters(
            settings,
            Command.READ_RESPONSE,
            1,
            SingleReadResponse.DATA_BLOCK_RESULT,
            bb,
            server.transaction.data,
        )
        p.multiple_blocks = True
        GXDLMS.get_sn_pdu(p, reply_data)
        if server.transaction.data.size == server.transaction.data.position:
            server.transaction = None
            settings.reset_block_index()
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
                    value = e.target.get_value(settings, e)
            if e.error == ErrorCode.OK:
                if not first and list_:
                    data.set_uint8(SingleReadResponse.DATA)
                if e.action:
                    _GXCommon.set_data(
                        settings, data, _GXCommon.get_dlms_data_type(value), value
                    )
                else:
                    GXDLMS.append_data(settings, e.target, e.index, data, value)
            else:
                if not first and list_:
                    data.set_uint8(SingleReadResponse.DATA_ACCESS_ERROR)
                data.set_uint8(e.error)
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

    # pylint: disable=too-many-positional-arguments
    def handle_read_data_block_access(
        cls, settings, server, command, data, cnt, reply_data, xml
    ):
        """Execute the handle read data block access operation using the supplied protocol state."""
        bb = GXByteBuffer()
        lastBlock = data.get_uint8()
        blockNumber = data.get_uint16()
        if xml:
            if command == Command.WRITE_RESPONSE:
                xml.append_start_tag(TranslatorTags.WRITE_DATA_BLOCK_ACCESS)
            else:
                xml.append_start_tag(TranslatorTags.READ_DATA_BLOCK_ACCESS)
            xml.append_line(
                '<LastBlock Value="' + xml.integer_to_hex(lastBlock, 2) + '" />'
            )
            xml.append_line(
                '<BlockNumber Value="' + xml.integer_to_hex(blockNumber, 4) + '" />'
            )
            if command == Command.WRITE_RESPONSE:
                xml.append_end_tag(TranslatorTags.WRITE_DATA_BLOCK_ACCESS)
            else:
                xml.append_end_tag(TranslatorTags.READ_DATA_BLOCK_ACCESS)
            return
        if blockNumber != settings.block_index:
            bb.set_uint8(ErrorCode.DATA_BLOCK_NUMBER_INVALID)
            GXDLMS.get_sn_pdu(
                GXDLMSSNParameters(
                    settings, command, 1, SingleReadResponse.DATA_ACCESS_ERROR, bb, None
                ),
                reply_data,
            )
            settings.reset_block_index()
            return
        count = 1
        type1 = DataType.OCTET_STRING
        if command == Command.WRITE_RESPONSE:
            count = data.get_uint8()
            type1 = data.get_uint8()
        size = _GXCommon.get_object_count(data)
        realSize = len(data) - data.position
        if count != 1 or type1 != DataType.OCTET_STRING or size != realSize:
            bb.set_uint8(ErrorCode.DATA_BLOCK_UNAVAILABLE)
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
            settings.reset_block_index()
            return
        if server.transaction is None:
            server.setTransaction(GXDLMSLongTransaction(None, command, data))
        else:
            server.transaction.data.set(data)
        if lastBlock == 0:
            # pylint: disable=bad-option-value,redefined-variable-type
            bb.set_uint16(blockNumber)
            settings.increase_block_index()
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
        settings.reset_block_index()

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
                xml.append_start_tag(
                    Command.READ_REQUEST,
                    "Qty",
                    xml.integer_to_hex(cnt, 2),
                )
            pos = 0
            while pos != cnt:
                type_ = data.get_uint8()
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
                        xml.append_end_tag(Command.READ_REQUEST)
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
                        xml.append_end_tag(Command.READ_REQUEST)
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
            xml.append_end_tag(Command.READ_REQUEST)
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
        bb.set_uint8(error)
        GXDLMS.get_sn_pdu(
            GXDLMSSNParameters(
                settings, cmd, 1, SingleReadResponse.DATA_ACCESS_ERROR, bb, None
            ),
            reply_data,
        )
        settings.reset_block_index()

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
            if sn >= it.short_name:
                if sn < it.short_name + it.get_attribute_count() * 8:
                    i.action = False
                    i.item = it
                    i.index = ((sn - it.short_name) / 8) + 1
                    break
                GXDLMS.get_action_info(it.object_type, offset, count)
                if sn < it.get_short_name() + offset[0] + (8 * count[0]):
                    i.item = it
                    i.action = True
                    i.index = (sn - it.short_name - offset[0]) / 8 + 1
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
        if xml is None and not settings.accept_connection:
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
            xml.append_start_tag(Command.WRITE_REQUEST)
            xml.append_start_tag(
                TranslatorTags.LIST_OF_VARIABLE_ACCESS_SPECIFICATION,
                "Qty",
                xml.integer_to_hex(cnt, 2),
            )
            if xml.output_type == TranslatorOutputType.STANDARD_XML:
                xml.append_start_tag(TranslatorTags.VARIABLE_ACCESS_SPECIFICATION)
        results = GXByteBuffer(cnt)
        pos = 0
        while pos != cnt:
            type_ = data.get_uint8()
            if type_ == VariableAccessSpecification.VARIABLE_NAME:
                sn = data.get_uint16()
                if xml:
                    xml.append_line(
                        Command.WRITE_REQUEST << 8
                        | VariableAccessSpecification.VARIABLE_NAME,
                        "Value",
                        xml.integer_to_hex(sn, 4),
                    )
                else:
                    i = cls.find_sn_object(server, server.settings, sn)
                    targets.append(i)
                    if i is None:
                        results.set_uint8(ErrorCode.UNDEFINED_OBJECT)
                    else:
                        results.set_uint8(ErrorCode.OK)
            elif type_ == VariableAccessSpecification.WRITE_DATA_BLOCK_ACCESS:
                cls.handle_read_data_block_access(
                    settings, server, Command.WRITE_RESPONSE, data, cnt, reply_data, xml
                )
                if xml is None:
                    return
            else:
                results.set_uint8(ErrorCode.HARDWARE_FAULT)
            pos += 1
        if xml:
            if xml.output_type == TranslatorOutputType.STANDARD_XML:
                xml.append_end_tag(TranslatorTags.VARIABLE_ACCESS_SPECIFICATION)
            xml.append_end_tag(TranslatorTags.LIST_OF_VARIABLE_ACCESS_SPECIFICATION)
        cnt = _GXCommon.get_object_count(data)
        di = _GXDataInfo()
        if xml:
            di.xml = xml
            xml.append_start_tag(
                TranslatorTags.LIST_OF_DATA,
                "Qty",
                xml.integer_to_hex(cnt, 2),
            )
        pos = 0
        while pos != cnt:
            di.clear()
            if xml:
                if xml.output_type == TranslatorOutputType.STANDARD_XML:
                    xml.append_start_tag(
                        Command.WRITE_REQUEST << 8 | SingleReadResponse.DATA
                    )
                value = _GXCommon.get_data(settings, data, di)
                if not di.complete:
                    value = GXByteBuffer.hex(
                        data.data, False, data.position, len(data) - data.position
                    )
                    xml.append_line(
                        _GXCommon.DATA_TYPE_OFFSET + di.type, "Value", str(value)
                    )
                if xml.output_type == TranslatorOutputType.STANDARD_XML:
                    xml.append_end_tag(
                        Command.WRITE_REQUEST << 8 | SingleReadResponse.DATA
                    )
            elif results.get_uint8(pos) == 0:
                target = targets[pos]
                value = _GXCommon.get_data(settings, data, di)
                if isinstance(value, bytearray):
                    dt = target.getItem().get_data_type(target.index)
                    if dt not in (DataType.NONE, DataType.OCTET_STRING):
                        value = _GXCommon.change_type(settings, value, dt)
                e = ValueEventArgs(server, target.getItem(), target.index, 0, None)
                am = _api_value(
                    server, "on_get_attribute_access", "onGetAttributeAccess"
                )(e)
                if am not in (AccessMode.WRITE, AccessMode.READ_WRITE):
                    results.set_uint8(pos, ErrorCode.READ_WRITE_DENIED)
                else:
                    e.value = value
                    _api_value(server, "on_pre_write", "onPreWrite")(list(e))
                    if e.error != ErrorCode.OK:
                        results.set_uint8(pos, e.error)
                    elif not e.handled:
                        target.item.set_value(settings, e)
                    _api_value(server, "on_post_write", "onPostWrite")((e))
            pos += 1
        if xml:
            xml.append_end_tag(TranslatorTags.LIST_OF_DATA)
            xml.append_end_tag(Command.WRITE_REQUEST)
            return
        bb = GXByteBuffer((2 * cnt))
        ret = int()
        pos = 0
        while pos != cnt:
            ret = results.get_uint8(pos)
            if ret != 0:
                bb.set_uint8(1)
            bb.set_uint8(ret)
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
        len_ = data.get_uint8()
        tmp = None
        if len_ != 0:
            tmp = bytearray(len_)
            data.get(tmp)
            reply.t = _GXCommon.change_type(settings, tmp, DataType.DATETIME)
        type_ = 0
        ot = TranslatorOutputType.SIMPLE_XML
        if reply.xml:
            ot = reply.xml.output_type
        count = _GXCommon.get_object_count(reply.data)
        if reply.xml:
            reply.xml.append_start_tag(Command.INFORMATION_REPORT)
            if reply.time:
                reply.xml.append_comment(str(reply.time))
                if ot == TranslatorOutputType.SIMPLE_XML:
                    reply.xml.append_line(
                        TranslatorTags.CURRENT_TIME, None, GXByteBuffer.hex(tmp, False)
                    )
                else:
                    reply.xml.append_line(
                        TranslatorTags.CURRENT_TIME,
                        None,
                        _GXCommon.generalized_time(reply.time),
                    )
            reply.xml.append_start_tag(
                TranslatorTags.LIST_OF_VARIABLE_ACCESS_SPECIFICATION,
                "Qty",
                reply.xml.integer_to_hex(count, 2),
            )
        pos = 0
        while pos != count:
            type_ = data.get_uint8()
            if type_ == VariableAccessSpecification.VARIABLE_NAME:
                sn = data.get_uint16()
                if reply.xml:
                    if ot == TranslatorOutputType.STANDARD_XML:
                        reply.xml.append_start_tag(
                            TranslatorTags.VARIABLE_ACCESS_SPECIFICATION
                        )
                    reply.xml.append_line(
                        Command.WRITE_REQUEST << 8
                        | VariableAccessSpecification.VARIABLE_NAME,
                        "Value",
                        reply.xml.integer_to_hex(sn, 4),
                    )
                    if ot == TranslatorOutputType.STANDARD_XML:
                        reply.xml.append_end_tag(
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
            reply.xml.append_end_tag(
                TranslatorTags.LIST_OF_VARIABLE_ACCESS_SPECIFICATION
            )
            reply.xml.append_start_tag(
                TranslatorTags.LIST_OF_DATA,
                "Qty",
                reply.xml.integer_to_hex(count, 2),
            )
        count = _GXCommon.get_object_count(reply.data)
        di = _GXDataInfo()
        di.xml = reply.xml
        pos = 0
        while pos != count:
            di.clear()
            if reply.xml:
                if ot == TranslatorOutputType.STANDARD_XML:
                    reply.xml.append_start_tag(
                        Command.WRITE_REQUEST << 8 | SingleReadResponse.DATA
                    )
                _GXCommon.get_data(settings, reply.data, di)
                if ot == TranslatorOutputType.STANDARD_XML:
                    reply.xml.append_end_tag(
                        Command.WRITE_REQUEST << 8 | SingleReadResponse.DATA
                    )
            else:
                v = ValueEventArgs(list_[pos].key, list_[pos].value, 0, None)
                v.value = _GXCommon.get_data(settings, reply.data, di)
                list_.get(pos).get_key().set_value(settings, v)
            pos += 1
        if reply.xml:
            reply.xml.append_end_tag(TranslatorTags.LIST_OF_DATA)
            reply.xml.append_end_tag(Command.INFORMATION_REPORT)

    handleInformationReport = _deprecated_method(
        handle_information_report,
        "handleInformationReport",
        "handle_information_report",
    )
