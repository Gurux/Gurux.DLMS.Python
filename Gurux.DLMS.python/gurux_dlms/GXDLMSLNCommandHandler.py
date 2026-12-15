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
"""Public protocol APIs for GXDLMSLNCommandHandler; obsolete spellings remain compatible."""

from __future__ import print_function
from .enums.InterfaceType import InterfaceType

from ._api_migration import _api_slot, _api_value, _canonical_api, _deprecated_method


from .ActionRequestType import ActionRequestType
from .internal._GXCommon import _GXCommon
from .enums import Command, ErrorCode, ObjectType
from .ServiceError import ServiceError
from .enums.Service import Service
from .ConfirmedServiceError import ConfirmedServiceError
from .TranslatorTags import TranslatorTags
from .GXByteBuffer import GXByteBuffer
from .enums.AccessServiceCommandType import AccessServiceCommandType
from .internal._GXDataInfo import _GXDataInfo
from .enums.TranslatorOutputType import TranslatorOutputType
from .SingleReadResponse import SingleReadResponse
from .GetCommandType import GetCommandType
from .GXDLMSLNParameters import GXDLMSLNParameters
from .SetRequestType import SetRequestType
from .ValueEventArgs import ValueEventArgs
from .enums.DataType import DataType
from .objects.enums.AssociationStatus import AssociationStatus
from .ConnectionState import ConnectionState
from .objects.GXDLMSAssociationLogicalName import GXDLMSAssociationLogicalName
from .objects.GXDLMSSecuritySetup import GXDLMSSecuritySetup
from .GXDLMS import GXDLMS
from .GXDLMSLongTransaction import GXDLMSLongTransaction
from .enums.AccessMode import AccessMode
from .enums.MethodAccessMode import MethodAccessMode
from .objects.GXDLMSProfileGeneric import GXDLMSProfileGeneric


# pylint: disable=bad-option-value,too-many-locals,too-many-arguments,broad-except,too-many-nested-blocks,old-style-class
class GXDLMSLNCommandHandler:
    # Constructor.
    """Protocol state and operations for GXDLMSLNCommandHandler."""

    def __init__(self):
        pass

    @classmethod
    @_canonical_api(
        "handleGetRequest",
        "handle_get_request",
        "class",
        {"replyData": "reply_data"},
        "method",
    )
    def handle_get_request(cls, settings, server, data, reply_data, xml):
        #  Return error if connection is not established.
        """Execute the handle get request operation using the supplied protocol state."""
        if (
            xml is None
            and not _api_value(settings, "accept_connection", "acceptConnection")()
        ):
            reply_data.set(bytearray([0xD8, 1, 2]))
            if settings.interface_type in (
                InterfaceType.HDLC,
                InterfaceType.HDLC_WITH_MODE_E,
            ):
                GXDLMS.add_llc_bytes(settings, reply_data)
            return
        #  Get type.
        type_ = int(_api_value(data, "get_uint8", "getUInt8")())
        #  Get invoke ID and priority.
        invokeID = _api_value(data, "get_uint8", "getUInt8")()
        _api_value(settings, "update_invoke_id", "updateInvokeId")(invokeID)
        if xml:
            _api_value(xml, "append_start_tag", "appendStartTag")(Command.GET_REQUEST)
            _api_value(xml, "append_start_tag", "appendStartTag")(
                Command.GET_REQUEST, type_
            )
            _api_value(xml, "append_line", "appendLine")(
                TranslatorTags.INVOKE_ID,
                "Value",
                _api_value(xml, "integer_to_hex", "integerToHex")(invokeID, 2),
            )
        #  GetRequest normal
        if type_ == GetCommandType.NORMAL:
            cls.get_request_normal(settings, invokeID, server, data, reply_data, xml)
        elif type_ == GetCommandType.NEXT_DATA_BLOCK:
            #  Get request for next data block
            cls.get_request_next_data_block(
                settings, invokeID, server, data, reply_data, xml, False
            )
        elif type_ == GetCommandType.WITH_LIST:
            #  Get request with a list.
            cls.get_request_with_list(settings, invokeID, server, data, reply_data, xml)
        else:
            reply_data.set(bytearray([0xD8, 1, 2]))
            if settings.interface_type in (
                InterfaceType.HDLC,
                InterfaceType.HDLC_WITH_MODE_E,
            ):
                GXDLMS.add_llc_bytes(settings, reply_data)
        if xml:
            _api_value(xml, "append_end_tag", "appendEndTag")(
                Command.GET_REQUEST, type_
            )
            _api_value(xml, "append_end_tag", "appendEndTag")(Command.GET_REQUEST)

    handleGetRequest = _deprecated_method(
        handle_get_request, "handleGetRequest", "handle_get_request"
    )

    #
    # Handle set request.
    #
    # Reply to the client.
    #
    @classmethod
    @_canonical_api(
        "handleSetRequest",
        "handle_set_request",
        "class",
        {"replyData": "reply_data"},
        "method",
    )
    def handle_set_request(cls, settings, server, data, reply_data, xml):
        #  Return error if connection is not established.
        """Handle set request. Reply to the client."""
        if (
            xml is None
            and not _api_value(settings, "accept_connection", "acceptConnection")()
        ):
            reply_data.set(bytearray([0xD8, 1, 2]))
            if settings.interface_type in (
                InterfaceType.HDLC,
                InterfaceType.HDLC_WITH_MODE_E,
            ):
                GXDLMS.add_llc_bytes(settings, reply_data)
            return
        #  Get type.
        type_ = int(_api_value(data, "get_uint8", "getUInt8")())
        #  Get invoke ID and priority.
        invoke = _api_value(data, "get_uint8", "getUInt8")()
        _api_value(settings, "update_invoke_id", "updateInvokeId")(invoke)
        #  SetRequest normal or Set Request With First Data Block
        p = GXDLMSLNParameters(
            settings, invoke, Command.SET_RESPONSE, type_, None, None, 0
        )
        if xml:
            _api_value(xml, "append_start_tag", "appendStartTag")(Command.SET_REQUEST)
            _api_value(xml, "append_start_tag", "appendStartTag")(
                Command.SET_REQUEST, type_
            )
            #  InvokeIdAndPriority
            _api_value(xml, "append_line", "appendLine")(
                TranslatorTags.INVOKE_ID,
                "Value",
                _api_value(xml, "integer_to_hex", "integerToHex")(invoke, 2),
            )
        if type_ in (SetRequestType.NORMAL, SetRequestType.FIRST_DATA_BLOCK):
            cls.handle_set_request_normal(settings, server, data, type_, p, xml)
        elif type_ == SetRequestType.WITH_DATA_BLOCK:
            cls.hanle_set_request_with_data_block(settings, server, data, p, xml)
        elif type_ == SetRequestType.WITH_LIST:
            cls.hanle_set_request_with_list(settings, invoke, server, data, xml)
        else:
            _api_value(settings, "reset_block_index", "resetBlockIndex")()
            p.status = ErrorCode.HARDWARE_FAULT
        if xml:
            _api_value(xml, "append_end_tag", "appendEndTag")(
                Command.SET_REQUEST, type_
            )
            _api_value(xml, "append_end_tag", "appendEndTag")(Command.SET_REQUEST)
            return
        GXDLMS.get_ln_pdu(p, reply_data)

    handleSetRequest = _deprecated_method(
        handle_set_request, "handleSetRequest", "handle_set_request"
    )

    @classmethod
    @_canonical_api(
        "appendAttributeDescriptor",
        "append_attribute_descriptor",
        "class",
        {"attributeIndex": "attribute_index"},
        "method",
    )
    def append_attribute_descriptor(cls, xml, ci, ln, attribute_index):
        """Execute the append attribute descriptor operation using the supplied protocol state."""
        _api_value(xml, "append_start_tag", "appendStartTag")(
            TranslatorTags.ATTRIBUTE_DESCRIPTOR
        )
        if xml.comments:
            ot = ObjectType(ci)
            if ot:
                _api_value(xml, "append_comment", "appendComment")(str(ot))
        _api_value(xml, "append_line", "appendLine")(
            TranslatorTags.CLASS_ID,
            "Value",
            _api_value(xml, "integer_to_hex", "integerToHex")(ci, 4),
        )
        _api_value(xml, "append_comment", "appendComment")(
            _GXCommon.to_logical_name(ln)
        )
        _api_value(xml, "append_line", "appendLine")(
            TranslatorTags.INSTANCE_ID, "Value", GXByteBuffer.hex(ln, False)
        )
        _api_value(xml, "append_line", "appendLine")(
            TranslatorTags.ATTRIBUTE_ID,
            "Value",
            _api_value(xml, "integer_to_hex", "integerToHex")(attribute_index, 2),
        )
        _api_value(xml, "append_end_tag", "appendEndTag")(
            TranslatorTags.ATTRIBUTE_DESCRIPTOR
        )

    appendAttributeDescriptor = _deprecated_method(
        append_attribute_descriptor,
        "appendAttributeDescriptor",
        "append_attribute_descriptor",
    )

    @classmethod
    @_canonical_api(
        "appendMethodDescriptor",
        "append_method_descriptor",
        "class",
        {"attributeIndex": "attribute_index"},
        "method",
    )
    def append_method_descriptor(cls, xml, ci, ln, attribute_index):
        """Execute the append method descriptor operation using the supplied protocol state."""
        _api_value(xml, "append_start_tag", "appendStartTag")(
            TranslatorTags.METHOD_DESCRIPTOR
        )
        if xml.comments:
            ot = ObjectType(ci)
            if ot:
                _api_value(xml, "append_comment", "appendComment")(str(ot))
        _api_value(xml, "append_line", "appendLine")(
            TranslatorTags.CLASS_ID,
            "Value",
            _api_value(xml, "integer_to_hex", "integerToHex")(ci, 4),
        )
        _api_value(xml, "append_comment", "appendComment")(
            _GXCommon.to_logical_name(ln)
        )
        _api_value(xml, "append_line", "appendLine")(
            TranslatorTags.INSTANCE_ID, "Value", GXByteBuffer.hex(ln, False)
        )
        _api_value(xml, "append_line", "appendLine")(
            TranslatorTags.METHOD_ID,
            "Value",
            _api_value(xml, "integer_to_hex", "integerToHex")(attribute_index, 2),
        )
        _api_value(xml, "append_end_tag", "appendEndTag")(
            TranslatorTags.METHOD_DESCRIPTOR
        )

    appendMethodDescriptor = _deprecated_method(
        append_method_descriptor, "appendMethodDescriptor", "append_method_descriptor"
    )

    #
    # Handle get request normal command.
    #
    # @param data
    #            Received data.
    #
    @classmethod
    @_canonical_api(
        "getRequestNormal",
        "get_request_normal",
        "class",
        {"invokeID": "invoke_id", "replyData": "reply_data"},
        "method",
    )
    def get_request_normal(cls, settings, invoke_id, server, data, reply_data, xml):
        """Handle get request normal command. Received data."""
        bb = GXByteBuffer()
        e = None
        status = ErrorCode.OK
        _api_value(settings, "set_count", "setCount")(0)
        _api_value(settings, "set_index", "setIndex")(0)
        _api_value(settings, "reset_block_index", "resetBlockIndex")()
        #  CI
        ci = _api_value(data, "get_uint16", "getUInt16")()
        ln = bytearray(6)
        data.get(ln)
        #  Attribute Id
        attributeIndex = _api_value(data, "get_uint8", "getUInt8")()
        #  AccessSelection
        selection = _api_value(data, "get_uint8", "getUInt8")()
        selector = 0
        parameters = None
        info = _GXDataInfo()
        if selection != 0:
            selector = _api_value(data, "get_uint8", "getUInt8")()
        if xml:
            cls.append_attribute_descriptor(xml, ci, ln, attributeIndex)
            if selection != 0:
                info.xml = xml
                _api_value(xml, "append_start_tag", "appendStartTag")(
                    TranslatorTags.ACCESS_SELECTION
                )
                _api_value(xml, "append_line", "appendLine")(
                    TranslatorTags.ACCESS_SELECTOR,
                    "Value",
                    _api_value(xml, "integer_to_hex", "integerToHex")(selector, 2),
                )
                _api_value(xml, "append_start_tag", "appendStartTag")(
                    TranslatorTags.ACCESS_PARAMETERS
                )
                _GXCommon.get_data(settings, data, info)
                _api_value(xml, "append_end_tag", "appendEndTag")(
                    TranslatorTags.ACCESS_PARAMETERS
                )
                _api_value(xml, "append_end_tag", "appendEndTag")(
                    TranslatorTags.ACCESS_SELECTION
                )
            return
        if selection != 0:
            parameters = _GXCommon.get_data(settings, data, info)
        ot = ObjectType(ci)
        obj = _api_value(settings.objects, "find_by_ln", "findByLN")(
            ot, _GXCommon.to_logical_name(ln)
        )
        if obj is None:
            obj = _api_value(server, "on_find_object", "onFindObject")(
                ot, 0, _GXCommon.to_logical_name(ln)
            )
        e = ValueEventArgs(server, obj, attributeIndex, selector, parameters)
        e.invoke_id=invoke_id
        if obj is None:
            #  "Access Error : Device reports a undefined object."
            status = ErrorCode.UNDEFINED_OBJECT
        else:
            _api_slot(e, "invoke_id", "invokeId").value = invoke_id
            if (
                _api_value(server, "on_get_attribute_access", "onGetAttributeAccess")(e)
                == AccessMode.NO_ACCESS
            ):
                #  Read Write denied.
                status = ErrorCode.READ_WRITE_DENIED
            else:
                if isinstance(obj, (GXDLMSProfileGeneric,)) and attributeIndex == 2:
                    dt = None
                    rowsize = 0
                    pg = e.target
                    #  Count how many rows we can fit to one PDU.
                    for k, v in _api_value(pg, "capture_objects", "captureObjects"):
                        dt = _api_value(k, "get_data_type", "getDataType")(
                            _api_value(v, "attribute_index", "attributeIndex")
                        )
                        if dt == DataType.OCTET_STRING:
                            dt = _api_value(k, "get_ui_data_type", "getUIDataType")(
                                _api_value(v, "attribute_index", "attributeIndex")
                            )
                            if dt == DataType.DATETIME:
                                rowsize += _GXCommon.get_data_type_size(
                                    DataType.DATETIME
                                )
                            elif dt == DataType.DATE:
                                rowsize += _GXCommon.get_data_type_size(DataType.DATE)
                            elif dt == DataType.TIME:
                                rowsize += _GXCommon.get_data_type_size(DataType.TIME)
                        elif dt == DataType.NONE:
                            rowsize += 2
                        else:
                            rowsize += _GXCommon.get_data_type_size(dt)
                    if rowsize != 0:
                        _api_slot(e, "row_to_pdu", "rowToPdu").value = int(
                            _api_value(settings, "max_pdu_size", "maxPduSize") / rowsize
                        )
                server.on_pre_read([e])
                value = None
                if e.handled:
                    value = e.value
                else:
                    _api_value(settings, "set_count", "setCount")(
                        _api_value(e, "row_end_index", "rowEndIndex")
                        - _api_value(e, "row_begin_index", "rowBeginIndex")
                    )
                    value = _api_value(obj, "get_value", "getValue")(settings, e)
                _api_value(server, "on_post_read", "onPostRead")([e])
                if _api_value(e, "byte_array", "byteArray"):
                    bb.set(value)
                else:
                    GXDLMS.append_data(settings, obj, attributeIndex, bb, value)
                status = e.error
        GXDLMS.get_ln_pdu(
            GXDLMSLNParameters(
                settings,
                _api_value(e, "invoke_id", "invokeId"),
                Command.GET_RESPONSE,
                1,
                None,
                bb,
                status,
            ),
            reply_data,
        )
        if settings.count != settings.index or len(bb) != bb.position:
            server.transaction = GXDLMSLongTransaction([e], Command.GET_REQUEST, bb)

    getRequestNormal = _deprecated_method(
        get_request_normal, "getRequestNormal", "get_request_normal"
    )

    #
    # Handle get request next data block command.
    #
    # @param data
    #            Received data.
    #
    @classmethod
    @_canonical_api(
        "getRequestNextDataBlock",
        "get_request_next_data_block",
        "class",
        {"invokeID": "invoke_id", "replyData": "reply_data"},
        "method",
    )
    def get_request_next_data_block(
        cls, settings, invoke_id, server, data, reply_data, xml, streaming
    ):
        """Handle get request next data block command. Received data."""
        bb = GXByteBuffer()
        if not streaming:
            index = int(_api_value(data, "get_uint32", "getUInt32")())
            #  Get block index.
            if xml:
                _api_value(xml, "append_line", "appendLine")(
                    TranslatorTags.BLOCK_NUMBER,
                    None,
                    _api_value(xml, "integer_to_hex", "integerToHex")(index, 8),
                )
                return
            if index != _api_value(settings, "block_index", "blockIndex"):
                GXDLMS.get_ln_pdu(
                    GXDLMSLNParameters(
                        settings,
                        invoke_id,
                        Command.GET_RESPONSE,
                        2,
                        None,
                        bb,
                        ErrorCode.DATA_BLOCK_NUMBER_INVALID,
                    ),
                    reply_data,
                )
                return
        _api_value(settings, "increase_block_index", "increaseBlockIndex")()
        p = GXDLMSLNParameters(
            settings,
            invoke_id,
            Command.GENERAL_BLOCK_TRANSFER if streaming else Command.GET_RESPONSE,
            2,
            None,
            bb,
            ErrorCode.OK,
        )
        p.streaming = streaming
        _api_slot(p, "gbt_window_size", "gbtWindowSize").value = _api_value(
            settings, "gbt_window_size", "gbtWindowSize"
        )
        #  If transaction is not in progress.
        if server.transaction is None:
            p.status = int(ErrorCode.NO_LONG_GET_OR_READ_IN_PROGRESS)
        else:
            bb.set(server.transaction.data)
            moreData = settings.index != _api_value(settings, "get_count", "getCount")()
            if moreData:
                #  If there is multiple blocks on the buffer.
                #  This might happen when Max PDU size is very small.
                if len(bb) < settings.max_pdu_size:
                    value = None
                    for arg in server.transaction.targets:
                        _api_slot(arg, "invoke_id", "invokeId").value = _api_value(
                            p, "invoke_id", "invokeId"
                        )
                        _api_value(server, "on_pre_read", "onPreRead")([arg])
                        if arg.handled:
                            value = arg.value
                        else:
                            value = _api_value(arg.target, "get_value", "getValue")(
                                settings, arg
                            )
                        _api_slot(p, "invoke_id", "invokeId").value = _api_value(
                            arg, "invoke_id", "invokeId"
                        )
                        #  Add data.
                        if _api_value(arg, "byte_array", "byteArray"):
                            bb.set(value)
                        else:
                            GXDLMS.append_data(
                                settings, arg.target, arg.index, bb, value
                            )
                    moreData = (
                        settings.index
                        != _api_value(settings, "get_count", "getCount")()
                    )
            _api_slot(p, "multiple_blocks", "multipleBlocks").value = True
            GXDLMS.get_ln_pdu(p, reply_data)
            if moreData or len(bb) - bb.position != 0:
                server.transaction.data = GXByteBuffer(bb.array()[bb.position:])
            else:
                server.transaction = None
                _api_value(settings, "reset_block_index", "resetBlockIndex")()

    getRequestNextDataBlock = _deprecated_method(
        get_request_next_data_block,
        "getRequestNextDataBlock",
        "get_request_next_data_block",
    )

    #
    # Handle get request with list command.
    #
    # @param data
    #            Received data.
    #
    @classmethod
    @_canonical_api(
        "getRequestWithList",
        "get_request_with_list",
        "class",
        {"invokeID": "invoke_id", "replyData": "reply_data"},
        "method",
    )
    def get_request_with_list(cls, settings, invoke_id, server, data, reply_data, xml):
        """Handle get request with list command. Received data."""
        bb = GXByteBuffer()
        pos = int()
        cnt = _GXCommon.get_object_count(data)
        _GXCommon.set_object_count(cnt, bb)
        list_ = []
        if xml:
            _api_value(xml, "append_start_tag", "appendStartTag")(
                TranslatorTags.ATTRIBUTE_DESCRIPTOR_LIST,
                "Qty",
                _api_value(xml, "integer_to_hex", "integerToHex")(cnt, 2),
            )
        while pos != cnt:
            ci = ObjectType(_api_value(data, "get_uint16", "getUInt16")())
            ln = bytearray(6)
            data.get(ln)
            attributeIndex = _api_value(data, "get_uint8", "getUInt8")()
            #  AccessSelection
            selection = _api_value(data, "get_uint8", "getUInt8")()
            selector = 0
            parameters = None
            if selection != 0:
                selector = _api_value(data, "get_uint8", "getUInt8")()
                i = _GXDataInfo()
                parameters = _GXCommon.get_data(settings, data, i)
            if xml:
                _api_value(xml, "append_start_tag", "appendStartTag")(
                    TranslatorTags.ATTRIBUTE_DESCRIPTOR_WITH_SELECTION
                )
                _api_value(xml, "append_start_tag", "appendStartTag")(
                    TranslatorTags.ATTRIBUTE_DESCRIPTOR
                )
                if xml.comments:
                    _api_value(xml, "append_comment", "appendComment")(str(ci))
                _api_value(xml, "append_line", "appendLine")(
                    TranslatorTags.CLASS_ID,
                    "Value",
                    _api_value(xml, "integer_to_hex", "integerToHex")(ci.value, 4),
                )
                _api_value(xml, "append_comment", "appendComment")(
                    _GXCommon.to_logical_name(ln)
                )
                _api_value(xml, "append_line", "appendLine")(
                    TranslatorTags.INSTANCE_ID, "Value", GXByteBuffer.hex(ln, False)
                )
                _api_value(xml, "append_line", "appendLine")(
                    TranslatorTags.ATTRIBUTE_ID,
                    "Value",
                    _api_value(xml, "integer_to_hex", "integerToHex")(
                        attributeIndex, 2
                    ),
                )
                _api_value(xml, "append_end_tag", "appendEndTag")(
                    TranslatorTags.ATTRIBUTE_DESCRIPTOR
                )
                _api_value(xml, "append_end_tag", "appendEndTag")(
                    TranslatorTags.ATTRIBUTE_DESCRIPTOR_WITH_SELECTION
                )
            else:
                obj = _api_value(settings.objects, "find_by_ln", "findByLN")(
                    ci, _GXCommon.to_logical_name(ln)
                )
                if obj is None:
                    obj = _api_value(server, "on_find_object", "onFindObject")(
                        ci, 0, _GXCommon.to_logical_name(ln)
                    )
                arg = ValueEventArgs(server, obj, attributeIndex, selector, parameters)
                _api_slot(arg, "invoke_id", "invokeId").value = invoke_id
                if obj is None:
                    arg.error = ErrorCode.UNDEFINED_OBJECT
                    list_.append(arg)
                else:
                    if (
                        _api_value(
                            server, "on_get_attribute_access", "onGetAttributeAccess"
                        )(arg)
                        == AccessMode.NO_ACCESS
                    ):
                        #  Read Write denied.
                        arg.error = ErrorCode.READ_WRITE_DENIED
                        list_.append(arg)
                    else:
                        list_.append(arg)
            pos += 1
        if xml:
            _api_value(xml, "append_end_tag", "appendEndTag")(
                TranslatorTags.ATTRIBUTE_DESCRIPTOR_LIST
            )
            return
        _api_value(server, "on_pre_read", "onPreRead")(list_)
        value = None
        pos = 0
        p = GXDLMSLNParameters(
            settings, invoke_id, Command.GET_RESPONSE, 3, None, bb, 0xFF
        )
        for it in list_:
            try:
                if it.handled:
                    value = it.value
                else:
                    value = _api_value(it.target, "get_value", "getValue")(settings, it)
                _api_value(bb, "set_uint8", "setUInt8")(it.error)
                if _api_value(it, "byte_array", "byteArray"):
                    bb.set(value)
                else:
                    GXDLMS.append_data(settings, it.target, it.index, bb, value)
                _api_slot(p, "invoke_id", "invokeId").value = _api_value(
                    it, "invoke_id", "invokeId"
                )
            except Exception:
                _api_value(bb, "set_uint8", "setUInt8")(ErrorCode.HARDWARE_FAULT)
            if settings.index != settings.count:
                server.transaction = (
                    GXDLMSLongTransaction(list_, Command.GET_REQUEST, None)
                )
            pos += 1
        _api_value(server, "on_post_read", "onPostRead")(list_)
        GXDLMS.get_ln_pdu(p, reply_data)

    getRequestWithList = _deprecated_method(
        get_request_with_list, "getRequestWithList", "get_request_with_list"
    )

    @classmethod
    @_canonical_api(
        "handleSetRequestNormal", "handle_set_request_normal", "class", {}, "method"
    )
    def handle_set_request_normal(cls, settings, server, data, type_, p, xml):
        """Execute the handle set request normal operation using the supplied protocol state."""
        value = None
        reply = _GXDataInfo()
        #  CI
        ci = _api_value(data, "get_int16", "getInt16")()
        ot = ObjectType(ci & 0xFFFF)
        ln = bytearray(6)
        data.get(ln)
        #  Attribute index.
        index = _api_value(data, "get_uint8", "getUInt8")()
        #  Get Access Selection.
        _api_value(data, "get_uint8", "getUInt8")()
        if type_ == 2:
            lastBlock = _api_value(data, "get_uint8", "getUInt8")()
            _api_slot(p, "multiple_blocks", "multipleBlocks").value = lastBlock == 0
            blockNumber = _api_value(data, "get_uint32", "getUInt32")()
            if blockNumber != _api_value(settings, "block_index", "blockIndex"):
                p.status = ErrorCode.DATA_BLOCK_NUMBER_INVALID
                return
            _api_value(settings, "increase_block_index", "increaseBlockIndex")()
            size = _GXCommon.get_object_count(data)
            realSize = len(data) - data.position
            if size != realSize:
                p.status = ErrorCode.DATA_BLOCK_UNAVAILABLE
                return
            if xml:
                cls.append_attribute_descriptor(xml, ci, ln, index)
                _api_value(xml, "append_start_tag", "appendStartTag")(
                    TranslatorTags.DATA_BLOCK
                )
                _api_value(xml, "append_line", "appendLine")(
                    TranslatorTags.LAST_BLOCK,
                    "Value",
                    _api_value(xml, "integer_to_hex", "integerToHex")(lastBlock, 2),
                )
                _api_value(xml, "append_line", "appendLine")(
                    TranslatorTags.BLOCK_NUMBER,
                    "Value",
                    _api_value(xml, "integer_to_hex", "integerToHex")(blockNumber, 8),
                )
                _api_value(xml, "append_line", "appendLine")(
                    TranslatorTags.RAW_DATA,
                    "Value",
                    _api_value(data, "remaining_hex_string", "remainingHexString")(
                        False
                    ),
                )
                _api_value(xml, "append_end_tag", "appendEndTag")(
                    TranslatorTags.DATA_BLOCK
                )
            return
        if xml:
            cls.append_attribute_descriptor(xml, ci, ln, index)
            _api_value(xml, "append_start_tag", "appendStartTag")(TranslatorTags.VALUE)
            di = _GXDataInfo()
            di.xml = xml
            value = _GXCommon.get_data(settings, data, di)
            if not di.complete:
                value = GXByteBuffer.hex(
                    data.data, False, data.position, len(data) - data.position
                )
            elif isinstance(value, bytearray):
                value = GXByteBuffer.hex(value, False)
            _api_value(xml, "append_end_tag", "appendEndTag")(TranslatorTags.VALUE)
            return
        if not p.multiple_blocks:
            _api_value(settings, "reset_block_index", "resetBlockIndex")()
            value = _GXCommon.get_data(settings, data, reply)
        obj = _api_value(settings.objects, "find_by_ln", "findByLN")(
            ot, _GXCommon.to_logical_name(ln)
        )
        if obj is None:
            obj = _api_value(server, "on_find_object", "onFindObject")(
                ot, 0, _GXCommon.to_logical_name(ln)
            )
        #  If target is unknown.
        if obj is None:
            #  Device reports a undefined object.
            p.status = ErrorCode.UNDEFINED_OBJECT
        else:
            e = ValueEventArgs(server, obj, index, 0, None)
            _api_slot(e, "invoke_id", "invokeId").value = _api_value(
                p, "invoke_id", "invokeId"
            )
            am = _api_value(server, "on_get_attribute_access", "onGetAttributeAccess")(
                e
            )
            #  If write is denied.
            if am not in (AccessMode.WRITE, AccessMode.READ_WRITE):
                #  Read Write denied.
                p.status = ErrorCode.READ_WRITE_DENIED
            else:
                try:
                    if isinstance(value, bytearray):
                        dt = _api_value(obj, "get_data_type", "getDataType")(index)
                        if dt not in (DataType.NONE, DataType.OCTET_STRING):
                            value = _GXCommon.change_type(settings, value, dt)
                    e.value = value
                    list_ = [e]
                    if p.multiple_blocks:
                        server.transaction = (
                            GXDLMSLongTransaction(list_, Command.GET_REQUEST, data)
                        )
                    _api_value(server, "on_pre_write", "onPreWrite")(list_)
                    if e.error != ErrorCode.OK:
                        p.status = e.error
                    elif not e.handled and not _api_value(
                        p, "multiple_blocks", "multipleBlocks"
                    ):
                        _api_value(obj, "set_value", "setValue")(settings, e)
                    _api_value(server, "on_post_write", "onPostWrite")(list_)
                    _api_slot(p, "invoke_id", "invokeId").value = _api_value(
                        e, "invoke_id", "invokeId"
                    )
                except Exception:
                    p.status = ErrorCode.HARDWARE_FAULT

    handleSetRequestNormal = _deprecated_method(
        handle_set_request_normal, "handleSetRequestNormal", "handle_set_request_normal"
    )

    @classmethod
    @_canonical_api(
        "hanleSetRequestWithDataBlock",
        "hanle_set_request_with_data_block",
        "class",
        {},
        "method",
    )
    def hanle_set_request_with_data_block(cls, settings, server, data, p, xml):
        """Execute the hanle set request with data block operation using the supplied protocol state."""
        reply = _GXDataInfo()
        lastBlock = _api_value(data, "get_uint8", "getUInt8")()
        _api_slot(p, "multiple_blocks", "multipleBlocks").value = lastBlock == 0
        blockNumber = _api_value(data, "get_uint32", "getUInt32")()
        if xml is None and blockNumber != _api_value(
            settings, "block_index", "blockIndex"
        ):
            p.status = ErrorCode.DATA_BLOCK_NUMBER_INVALID
        else:
            _api_value(settings, "increase_block_index", "increaseBlockIndex")()
            size = _GXCommon.get_object_count(data)
            realSize = len(data) - data.position
            if size != realSize:
                p.status = ErrorCode.DATA_BLOCK_UNAVAILABLE
            if xml:
                _api_value(xml, "append_start_tag", "appendStartTag")(
                    TranslatorTags.DATA_BLOCK
                )
                _api_value(xml, "append_line", "appendLine")(
                    TranslatorTags.LAST_BLOCK,
                    "Value",
                    _api_value(xml, "integer_to_hex", "integerToHex")(lastBlock, 2),
                )
                _api_value(xml, "append_line", "appendLine")(
                    TranslatorTags.BLOCK_NUMBER,
                    "Value",
                    _api_value(xml, "integer_to_hex", "integerToHex")(blockNumber, 8),
                )
                _api_value(xml, "append_line", "appendLine")(
                    TranslatorTags.RAW_DATA,
                    "Value",
                    _api_value(data, "remaining_hex_string", "remainingHexString")(
                        False
                    ),
                )
                _api_value(xml, "append_end_tag", "appendEndTag")(
                    TranslatorTags.DATA_BLOCK
                )
                return
            server.transaction.data.set(data)
            if not p.multiple_blocks:
                try:
                    value = _GXCommon.get_data(
                        settings, server.transaction.data, reply
                    )
                    if isinstance(value, bytearray):
                        dt = _api_value(
                            server.transaction.targets[0].target,
                            "get_data_type",
                            "getDataType",
                        )(server.transaction.targets[0].index)
                        if dt not in (DataType.NONE, DataType.OCTET_STRING):
                            value = _GXCommon.change_type(settings, value, dt)
                    _api_value(server.transaction.targets[0], "set_value", "setValue")(
                        value
                    )
                    _api_value(server, "on_pre_write", "onPreWrite")(
                        server.transaction.targets
                    )
                    if (
                        not server.transaction.targets[0].handled
                        and not p.multiple_blocks
                    ):
                        _api_value(
                            server.transaction.targets[0].target,
                            "set_value",
                            "setValue",
                        )(settings, server.transaction.targets[0])
                    _api_value(server, "on_post_write", "onPostWrite")(
                        server.transaction.targets
                    )
                except Exception:
                    p.status = ErrorCode.HARDWARE_FAULT
                finally:
                    server.transaction = None
                _api_value(settings, "reset_block_index", "resetBlockIndex")()
        _api_slot(p, "multiple_blocks", "multipleBlocks").value = True

    hanleSetRequestWithDataBlock = _deprecated_method(
        hanle_set_request_with_data_block,
        "hanleSetRequestWithDataBlock",
        "hanle_set_request_with_data_block",
    )

    @classmethod
    @_canonical_api(
        "hanleSetRequestWithList",
        "hanle_set_request_with_list",
        "class",
        {"invokeID": "invoke_id"},
        "method",
    )
    def hanle_set_request_with_list(cls, settings, invoke_id, server, data, xml):
        """Execute the hanle set request with list operation using the supplied protocol state."""
        e = None
        cnt = _GXCommon.get_object_count(data)
        list_ = []
        if xml:
            _api_value(xml, "append_start_tag", "appendStartTag")(
                TranslatorTags.ATTRIBUTE_DESCRIPTOR_LIST,
                "Qty",
                _api_value(xml, "integer_to_hex", "integerToHex")(cnt, 2),
            )
        try:
            pos = 0
            while pos != cnt:
                ci = ObjectType(_api_value(data, "get_uint16", "getUInt16")())
                ln = bytearray(6)
                data.get(ln)
                attributeIndex = _api_value(data, "get_uint8", "getUInt8")()
                selection = _api_value(data, "get_uint8", "getUInt8")()
                selector = 0
                parameters = None
                if selection != 0:
                    selector = _api_value(data, "get_uint8", "getUInt8")()
                    info = _GXDataInfo()
                    parameters = _GXCommon.get_data(settings, data, info)
                if xml:
                    _api_value(xml, "append_start_tag", "appendStartTag")(
                        TranslatorTags.ATTRIBUTE_DESCRIPTOR_WITH_SELECTION
                    )
                    _api_value(xml, "append_start_tag", "appendStartTag")(
                        TranslatorTags.ATTRIBUTE_DESCRIPTOR
                    )
                    _api_value(xml, "append_comment", "appendComment")(str(ci))
                    _api_value(xml, "append_line", "appendLine")(
                        TranslatorTags.CLASS_ID,
                        "Value",
                        _api_value(xml, "integer_to_hex", "integerToHex")(ci.value, 4),
                    )
                    _api_value(xml, "append_comment", "appendComment")(
                        _GXCommon.to_logical_name(ln)
                    )
                    _api_value(xml, "append_line", "appendLine")(
                        TranslatorTags.INSTANCE_ID, "Value", GXByteBuffer.hex(ln, False)
                    )
                    _api_value(xml, "append_line", "appendLine")(
                        TranslatorTags.ATTRIBUTE_ID,
                        "Value",
                        _api_value(xml, "integer_to_hex", "integerToHex")(
                            attributeIndex, 2
                        ),
                    )
                    _api_value(xml, "append_end_tag", "appendEndTag")(
                        TranslatorTags.ATTRIBUTE_DESCRIPTOR
                    )
                    _api_value(xml, "append_end_tag", "appendEndTag")(
                        TranslatorTags.ATTRIBUTE_DESCRIPTOR_WITH_SELECTION
                    )
                else:
                    obj = _api_value(settings.objects, "find_by_ln", "findByLN")(
                        ci, _GXCommon.to_logical_name(ln)
                    )
                    if obj is None:
                        obj = _api_value(server, "on_find_object", "onFindObject")(
                            ci, 0, _GXCommon.to_logical_name(ln)
                        )
                    if obj is None:
                        e = ValueEventArgs(server, obj, attributeIndex, 0, 0)
                        e.error = ErrorCode.UNDEFINED_OBJECT
                        list_.append(e)
                    else:
                        arg = ValueEventArgs(
                            server, obj, attributeIndex, selector, parameters
                        )
                        _api_slot(arg, "invoke_id", "invokeId").value = invoke_id
                        if (
                            _api_value(
                                server,
                                "on_get_attribute_access",
                                "onGetAttributeAccess",
                            )(arg)
                            == AccessMode.NO_ACCESS
                        ):
                            arg.error = ErrorCode.READ_WRITE_DENIED
                            list_.append(arg)
                        else:
                            list_.append(arg)
                pos += 1
            cnt = _GXCommon.get_object_count(data)
            if xml:
                _api_value(xml, "append_end_tag", "appendEndTag")(
                    TranslatorTags.ATTRIBUTE_DESCRIPTOR_LIST
                )
                _api_value(xml, "append_start_tag", "appendStartTag")(
                    TranslatorTags.VALUE_LIST,
                    "Qty",
                    _api_value(xml, "integer_to_hex", "integerToHex")(cnt, 2),
                )
            pos = 0
            while pos != cnt:
                di = _GXDataInfo()
                di.xml = xml
                if (
                    xml
                    and _api_value(xml, "output_type", "outputType")
                    == TranslatorOutputType.STANDARD_XML
                ):
                    _api_value(xml, "append_start_tag", "appendStartTag")(
                        Command.WRITE_REQUEST, SingleReadResponse.DATA
                    )
                value = _GXCommon.get_data(settings, data, di)
                if not di.complete:
                    value = GXByteBuffer.hex(
                        data.data, False, data.position, len(data) - data.position
                    )
                elif isinstance(value, bytearray):
                    value = GXByteBuffer.hex(value, False)
                if (
                    xml
                    and _api_value(xml, "output_type", "outputType")
                    == TranslatorOutputType.STANDARD_XML
                ):
                    _api_value(xml, "append_end_tag", "appendEndTag")(
                        Command.WRITE_REQUEST, SingleReadResponse.DATA
                    )
                pos += 1
            if xml:
                _api_value(xml, "append_end_tag", "appendEndTag")(
                    TranslatorTags.VALUE_LIST
                )
        except Exception as ex:
            if xml is None:
                raise ex

    hanleSetRequestWithList = _deprecated_method(
        hanle_set_request_with_list,
        "hanleSetRequestWithList",
        "hanle_set_request_with_list",
    )

    @classmethod
    @_canonical_api(
        "handleMethodRequest",
        "handle_method_request",
        "class",
        {"connectionInfo": "connection_info", "replyData": "reply_data"},
        "method",
    )
    def handle_method_request(
        cls, settings, server, data, connection_info, reply_data, xml
    ):
        """Execute the handle method request operation using the supplied protocol state."""
        error = ErrorCode.OK
        bb = GXByteBuffer()
        type_ = _api_value(data, "get_uint8", "getUInt8")()
        invokeId = _api_value(data, "get_uint8", "getUInt8")()
        _api_value(settings, "update_invoke_id", "updateInvokeId")(invokeId)
        ci = _api_value(data, "get_uint16", "getUInt16")()
        ot = ObjectType(ci)
        ln = bytearray(6)
        data.get(ln)
        id_ = _api_value(data, "get_uint8", "getUInt8")()
        parameters = None
        selection = _api_value(data, "get_uint8", "getUInt8")()
        if xml:
            _api_value(xml, "append_start_tag", "appendStartTag")(
                Command.METHOD_REQUEST
            )
            if type_ == ActionRequestType.NORMAL:
                _api_value(xml, "append_start_tag", "appendStartTag")(
                    Command.METHOD_REQUEST, ActionRequestType.NORMAL
                )
                _api_value(xml, "append_line", "appendLine")(
                    TranslatorTags.INVOKE_ID,
                    "Value",
                    _api_value(xml, "integer_to_hex", "integerToHex")(invokeId, 2),
                )
                cls.append_method_descriptor(xml, ci, ln, id_)
                if selection != 0:
                    _api_value(xml, "append_start_tag", "appendStartTag")(
                        TranslatorTags.METHOD_INVOCATION_PARAMETERS
                    )
                    di = _GXDataInfo()
                    di.xml = xml
                    _GXCommon.get_data(settings, data, di)
                    _api_value(xml, "append_end_tag", "appendEndTag")(
                        TranslatorTags.METHOD_INVOCATION_PARAMETERS
                    )
                _api_value(xml, "append_end_tag", "appendEndTag")(
                    Command.METHOD_REQUEST, ActionRequestType.NORMAL
                )
            _api_value(xml, "append_end_tag", "appendEndTag")(Command.METHOD_REQUEST)
            return
        if selection != 0:
            info = _GXDataInfo()
            parameters = _GXCommon.get_data(settings, data, info)
        obj = _api_value(settings.objects, "find_by_ln", "findByLN")(
            ot, _GXCommon.to_logical_name(ln)
        )
        if not _api_value(settings, "accept_connection", "acceptConnection")() and (
            ci != ObjectType.ASSOCIATION_LOGICAL_NAME or id_ != 1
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
            if settings.interface_type in (
                InterfaceType.HDLC,
                InterfaceType.HDLC_WITH_MODE_E,
            ):
                GXDLMS.add_llc_bytes(settings, reply_data)
            return
        if obj is None:
            obj = _api_value(server, "on_find_object", "onFindObject")(
                ot, 0, _GXCommon.to_logical_name(ln)
            )
        if obj is None:
            error = ErrorCode.UNDEFINED_OBJECT
        else:
            e = ValueEventArgs(server, obj, id_, 0, parameters)
            _api_slot(e, "invoke_id", "invokeId").value = invokeId
            if (
                _api_value(server, "on_get_method_access", "onGetMethodAccess")(e)
                == MethodAccessMode.NO_ACCESS
            ):
                error = ErrorCode.READ_WRITE_DENIED
            else:
                _api_value(server, "on_pre_action", "onPreAction")([e])
                if e.error != ErrorCode.OK:
                    actionReply = None
                elif e.handled:
                    actionReply = e.value
                else:
                    actionReply = obj.invoke(settings, e)
                _api_value(server, "on_post_action", "onPostAction")([e])
                if actionReply and e.error == ErrorCode.OK:
                    _api_value(bb, "set_uint8", "setUInt8")(1)
                    _api_value(bb, "set_uint8", "setUInt8")(0)
                    if _api_value(e, "byte_array", "byteArray"):
                        bb.set(actionReply)
                    else:
                        _GXCommon.set_data(
                            settings,
                            bb,
                            _GXCommon.get_dlms_data_type(actionReply),
                            actionReply,
                        )
                else:
                    error = e.error
                    _api_value(bb, "set_uint8", "setUInt8")(0)
                invokeId = int(_api_value(e, "invoke_id", "invokeId"))
        p = GXDLMSLNParameters(
            settings, invokeId, Command.METHOD_RESPONSE, 1, None, bb, error
        )
        GXDLMS.get_ln_pdu(p, reply_data)
        if isinstance(obj, (GXDLMSAssociationLogicalName,)) and id_ == 1:
            if obj.association_status == AssociationStatus.ASSOCIATED:
                server.on_connected(connection_info)
                settings.connected |= ConnectionState.DLMS
            else:
                _api_value(server, "on_invalid_connection", "onInvalidConnection")(
                    connection_info
                )
                settings.connected &= ~ConnectionState.DLMS

        # Start to use new keys.
        if (
            e is not None
            and error == 0
            and isinstance(obj, GXDLMSSecuritySetup)
            and id_ == 2
        ):
            _api_value(obj, "apply_keys", "applyKeys")(settings, e)

    handleMethodRequest = _deprecated_method(
        handle_method_request, "handleMethodRequest", "handle_method_request"
    )

    @classmethod
    @_canonical_api(
        "handleAccessRequest", "handle_access_request", "class", {}, "method"
    )
    def handle_access_request(cls, settings, server, data, reply, xml):
        # pylint: disable=bad-option-value,redefined-variable-type
        """Execute the handle access request operation using the supplied protocol state."""
        if (
            xml is None
            and not _api_value(settings, "accept_connection", "acceptConnection")()
        ):
            reply.set(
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
        invokeId = _api_value(data, "get_uint32", "getUInt32")()
        _api_value(settings, "set_long_invoke_id", "setLongInvokeID")(invokeId)
        len_ = _GXCommon.get_object_count(data)
        tmp = None
        if len_ != 0:
            tmp = bytearray(len_)
            data.get(tmp)
            if xml is None:
                dt = DataType.DATETIME
                if len_ == 4:
                    dt = DataType.TIME
                elif len_ == 5:
                    dt = DataType.DATE
                info = _GXDataInfo()
                info.type = dt
                _GXCommon.get_data(settings, GXByteBuffer(tmp), info)
        cnt = _GXCommon.get_object_count(data)
        if xml:
            _api_value(xml, "append_start_tag", "appendStartTag")(
                Command.ACCESS_REQUEST
            )
            _api_value(xml, "append_line", "appendLine")(
                TranslatorTags.LONG_INVOKE_ID,
                "Value",
                _api_value(xml, "integer_to_hex", "integerToHex")(invokeId, 8),
            )
            _api_value(xml, "append_line", "appendLine")(
                TranslatorTags.DATE_TIME, "Value", GXByteBuffer.hex(tmp, False)
            )
            _api_value(xml, "append_start_tag", "appendStartTag")(
                TranslatorTags.ACCESS_REQUEST_BODY
            )
            _api_value(xml, "append_start_tag", "appendStartTag")(
                TranslatorTags.LIST_OF_ACCESS_REQUEST_SPECIFICATION,
                "Qty",
                _api_value(xml, "integer_to_hex", "integerToHex")(cnt, 2),
            )
        type_ = 0
        pos = 0
        while pos != cnt:
            type_ = AccessServiceCommandType(
                _api_value(data, "get_uint8", "getUInt8")()
            )
            if type_ not in (
                AccessServiceCommandType.GET,
                AccessServiceCommandType.SET,
                AccessServiceCommandType.ACTION,
            ):
                raise ValueError("Invalid access service command type.")
            ci = _api_value(data, "get_uint16", "getUInt16")()
            ln = bytearray(6)
            data.get(ln)
            attributeIndex = _api_value(data, "get_uint8", "getUInt8")()
            if xml:
                _api_value(xml, "append_start_tag", "appendStartTag")(
                    TranslatorTags.ACCESS_REQUEST_SPECIFICATION
                )
                _api_value(xml, "append_start_tag", "appendStartTag")(
                    Command.ACCESS_REQUEST, type_
                )
                cls.append_attribute_descriptor(xml, ci, ln, attributeIndex)
                _api_value(xml, "append_end_tag", "appendEndTag")(
                    Command.ACCESS_REQUEST, type_
                )
                _api_value(xml, "append_end_tag", "appendEndTag")(
                    TranslatorTags.ACCESS_REQUEST_SPECIFICATION
                )
            pos += 1
        if xml:
            _api_value(xml, "append_end_tag", "appendEndTag")(
                TranslatorTags.LIST_OF_ACCESS_REQUEST_SPECIFICATION
            )
            _api_value(xml, "append_start_tag", "appendStartTag")(
                TranslatorTags.ACCESS_REQUEST_LIST_OF_DATA,
                "Qty",
                _api_value(xml, "integer_to_hex", "integerToHex")(cnt, 2),
            )
        cnt = _GXCommon.get_object_count(data)
        pos = 0
        while pos != cnt:
            di = _GXDataInfo()
            di.xml = xml
            if (
                xml
                and _api_value(xml, "output_type", "outputType")
                == TranslatorOutputType.STANDARD_XML
            ):
                _api_value(xml, "append_start_tag", "appendStartTag")(
                    Command.WRITE_REQUEST, SingleReadResponse.DATA
                )
            value = _GXCommon.get_data(settings, data, di)
            if not di.complete:
                value = GXByteBuffer.hex(
                    data.data, False, data.position, len(data) - data.position
                )
            elif isinstance(value, bytearray):
                value = GXByteBuffer.hex(value, False)
            if (
                xml
                and _api_value(xml, "output_type", "outputType")
                == TranslatorOutputType.STANDARD_XML
            ):
                _api_value(xml, "append_end_tag", "appendEndTag")(
                    Command.WRITE_REQUEST, SingleReadResponse.DATA
                )
            pos += 1
        if xml:
            _api_value(xml, "append_end_tag", "appendEndTag")(
                TranslatorTags.ACCESS_REQUEST_LIST_OF_DATA
            )
            _api_value(xml, "append_end_tag", "appendEndTag")(
                TranslatorTags.ACCESS_REQUEST_BODY
            )
            _api_value(xml, "append_end_tag", "appendEndTag")(Command.ACCESS_REQUEST)

    handleAccessRequest = _deprecated_method(
        handle_access_request, "handleAccessRequest", "handle_access_request"
    )

    @classmethod
    @_canonical_api(
        "handleEventNotification", "handle_event_notification", "class", {}, "method"
    )
    def handle_event_notification(cls, settings, reply, list_):
        """Execute the handle event notification operation using the supplied protocol state."""
        data = reply.data
        reply.time = None
        # Check is date-time available.
        len_ = _api_value(data, "get_uint8", "getUInt8")()
        tmp = None
        if len_ != 0:
            len_ = _api_value(data, "get_uint8", "getUInt8")()
            tmp = bytearray(len_)
            data.get(tmp)
            reply.time = _GXCommon.change_type(settings, tmp, DataType.DATETIME)
        if reply.xml:
            _api_value(reply.xml, "append_start_tag", "appendStartTag")(
                Command.EVENT_NOTIFICATION
            )
            if reply.time:
                _api_value(reply.xml, "append_comment", "appendComment")(
                    str(reply.time)
                )
                _api_value(reply.xml, "append_line", "appendLine")(
                    TranslatorTags.TIME, None, GXByteBuffer.hex(tmp, False)
                )
        ci = _api_value(data, "get_uint16", "getUInt16")()
        ln = bytearray(6)
        data.get(ln)
        index = _api_value(data, "get_uint8", "getUInt8")()
        if reply.xml:
            cls.append_attribute_descriptor(reply.xml, ci, ln, index)
            _api_value(reply.xml, "append_start_tag", "appendStartTag")(
                TranslatorTags.ATTRIBUTE_VALUE
            )
        di = _GXDataInfo()
        di.xml = reply.xml
        value = _GXCommon.get_data(settings, reply.data, di)
        if reply.xml:
            _api_value(reply.xml, "append_end_tag", "appendEndTag")(
                TranslatorTags.ATTRIBUTE_VALUE
            )
            _api_value(reply.xml, "append_end_tag", "appendEndTag")(
                Command.EVENT_NOTIFICATION
            )
        else:
            obj = _api_value(settings.objects, "find_by_ln", "findByLN")(
                ObjectType(ci), _GXCommon.to_logical_name(ln)
            )
            if obj:
                v = ValueEventArgs(obj, index, 0, None)
                v.value = value
                _api_value(obj, "set_value", "setValue")(settings, v)
                list_.append((obj, int(index)))
            else:
                print(
                    "InformationReport message. Unknown object : "
                    + str(ObjectType(ci))
                    + " "
                    + _GXCommon.to_logical_name(ln)
                )

    handleEventNotification = _deprecated_method(
        handle_event_notification,
        "handleEventNotification",
        "handle_event_notification",
    )
