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

from ._api_migration import _api_value, _canonical_api, _deprecated_method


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
from . import _general_signing
from .enums.AccessMode3 import AccessMode3
from .GXDLMSLongTransaction import GXDLMSLongTransaction
from .enums.AccessMode import AccessMode
from .enums.Conformance import Conformance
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
        if xml is None and not settings.accept_connection():
            reply_data.set(bytearray([0xD8, 1, 2]))
            if settings.interface_type in (
                InterfaceType.HDLC,
                InterfaceType.HDLC_WITH_MODE_E,
            ):
                GXDLMS.add_llc_bytes(settings, reply_data)
            return
        #  Get type.
        type_ = int(data.get_uint8())
        #  Get invoke ID and priority.
        invokeID = data.get_uint8()
        settings.update_invoke_id(invokeID)
        if xml:
            xml.append_start_tag(Command.GET_REQUEST)
            xml.append_start_tag(Command.GET_REQUEST, type_)
            xml.append_line(
                TranslatorTags.INVOKE_ID,
                "Value",
                xml.integer_to_hex(invokeID, 2),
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
            xml.append_end_tag(Command.GET_REQUEST, type_)
            xml.append_end_tag(Command.GET_REQUEST)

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
        if xml is None and not settings.accept_connection():
            reply_data.set(bytearray([0xD8, 1, 2]))
            if settings.interface_type in (
                InterfaceType.HDLC,
                InterfaceType.HDLC_WITH_MODE_E,
            ):
                GXDLMS.add_llc_bytes(settings, reply_data)
            return
        #  Get type.
        type_ = int(data.get_uint8())
        #  Get invoke ID and priority.
        invoke = data.get_uint8()
        settings.update_invoke_id(invoke)
        #  SetRequest normal or Set Request With First Data Block
        p = GXDLMSLNParameters(
            settings, invoke, Command.SET_RESPONSE, type_, None, None, 0
        )
        if xml:
            xml.append_start_tag(Command.SET_REQUEST)
            xml.append_start_tag(Command.SET_REQUEST, type_)
            #  InvokeIdAndPriority
            xml.append_line(
                TranslatorTags.INVOKE_ID,
                "Value",
                xml.integer_to_hex(invoke, 2),
            )
        if type_ in (SetRequestType.NORMAL, SetRequestType.FIRST_DATA_BLOCK):
            cls.handle_set_request_normal(settings, server, data, type_, p, xml)
        elif type_ == SetRequestType.WITH_DATA_BLOCK:
            cls.hanle_set_request_with_data_block(settings, server, data, p, xml)
        elif type_ == SetRequestType.WITH_LIST:
            if not xml:
                return cls._write_list(settings, server, data, reply_data, p, False)
            cls.hanle_set_request_with_list(settings, invoke, server, data, xml)
        else:
            settings.reset_block_index()
            p.status = ErrorCode.HARDWARE_FAULT
        if xml:
            xml.append_end_tag(Command.SET_REQUEST, type_)
            xml.append_end_tag(Command.SET_REQUEST)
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
        xml.append_start_tag(TranslatorTags.ATTRIBUTE_DESCRIPTOR)
        if xml.comments:
            ot = ObjectType(ci)
            if ot:
                xml.append_comment(str(ot))
        xml.append_line(
            TranslatorTags.CLASS_ID,
            "Value",
            xml.integer_to_hex(ci, 4),
        )
        xml.append_comment(_GXCommon.to_logical_name(ln))
        xml.append_line(
            TranslatorTags.INSTANCE_ID, "Value", GXByteBuffer.hex(ln, False)
        )
        xml.append_line(
            TranslatorTags.ATTRIBUTE_ID,
            "Value",
            xml.integer_to_hex(attribute_index, 2),
        )
        xml.append_end_tag(TranslatorTags.ATTRIBUTE_DESCRIPTOR)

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
        xml.append_start_tag(TranslatorTags.METHOD_DESCRIPTOR)
        if xml.comments:
            ot = ObjectType(ci)
            if ot:
                xml.append_comment(str(ot))
        xml.append_line(
            TranslatorTags.CLASS_ID,
            "Value",
            xml.integer_to_hex(ci, 4),
        )
        xml.append_comment(_GXCommon.to_logical_name(ln))
        xml.append_line(
            TranslatorTags.INSTANCE_ID, "Value", GXByteBuffer.hex(ln, False)
        )
        xml.append_line(
            TranslatorTags.METHOD_ID,
            "Value",
            xml.integer_to_hex(attribute_index, 2),
        )
        xml.append_end_tag(TranslatorTags.METHOD_DESCRIPTOR)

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

    # pylint: disable=too-many-positional-arguments
    def get_request_normal(cls, settings, invoke_id, server, data, reply_data, xml):
        """Handle get request normal command. Received data."""
        bb = GXByteBuffer()
        e = None
        status = ErrorCode.OK
        settings.set_count(0)
        settings.set_index(0)
        settings.reset_block_index()
        #  CI
        ci = data.get_uint16()
        ln = bytearray(6)
        data.get(ln)
        #  Attribute Id
        attributeIndex = data.get_uint8()
        #  AccessSelection
        selection = data.get_uint8()
        selector = 0
        parameters = None
        info = _GXDataInfo()
        if selection != 0:
            selector = data.get_uint8()
        if xml:
            cls.append_attribute_descriptor(xml, ci, ln, attributeIndex)
            if selection != 0:
                info.xml = xml
                xml.append_start_tag(TranslatorTags.ACCESS_SELECTION)
                xml.append_line(
                    TranslatorTags.ACCESS_SELECTOR,
                    "Value",
                    xml.integer_to_hex(selector, 2),
                )
                xml.append_start_tag(TranslatorTags.ACCESS_PARAMETERS)
                _GXCommon.get_data(settings, data, info)
                xml.append_end_tag(TranslatorTags.ACCESS_PARAMETERS)
                xml.append_end_tag(TranslatorTags.ACCESS_SELECTION)
            return
        if selection != 0:
            parameters = _GXCommon.get_data(settings, data, info)
        ot = ObjectType(ci)
        obj = settings.objects.find_by_ln(ot, _GXCommon.to_logical_name(ln))
        if obj is None:
            obj = _api_value(server, "on_find_object", "onFindObject")(
                ot, 0, _GXCommon.to_logical_name(ln)
            )
        p = GXDLMSLNParameters(settings, invoke_id, Command.GET_RESPONSE, 1, None, bb, 0)
        e = ValueEventArgs(server, obj, attributeIndex, selector, parameters)
        e.invoke_id = invoke_id
        if obj is None:
            #  "Access Error : Device reports a undefined object."
            status = ErrorCode.UNDEFINED_OBJECT
        else:
            e.invoke_id = invoke_id
            access = _api_value(server, "on_get_attribute_access", "onGetAttributeAccess")(e)
            if not access & AccessMode.READ or not cls._protect(settings, server, e, access, False, p):
                #  Read Write denied.
                status = ErrorCode.READ_WRITE_DENIED
            else:
                if isinstance(obj, (GXDLMSProfileGeneric,)) and attributeIndex == 2:
                    dt = None
                    rowsize = 0
                    pg = e.target
                    #  Count how many rows we can fit to one PDU.
                    for k, v in pg.capture_objects:
                        dt = k.get_data_type(v.attribute_index)
                        if dt == DataType.OCTET_STRING:
                            dt = k.get_ui_data_type(v.attribute_index)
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
                        e.row_to_pdu = int(settings.max_pdu_size / rowsize)
                server.on_pre_read([e])
                value = None
                if e.handled:
                    value = e.value
                else:
                    settings.set_count(e.row_end_index - e.row_begin_index)
                    value = obj.get_value(settings, e)
                _api_value(server, "on_post_read", "onPostRead")([e])
                if e.byte_array:
                    bb.set(value)
                else:
                    GXDLMS.append_data(settings, obj, attributeIndex, bb, value)
                status = e.error
        p.invoke_id, p.status = e.invoke_id, status
        GXDLMS.get_ln_pdu(p, reply_data)
        if settings.count != settings.index or len(bb) != bb.position:
            server.transaction = GXDLMSLongTransaction([e], Command.GET_REQUEST, bb)
            server.transaction.sign_response = p.sign_response
            server.transaction.signed_request = (
                getattr(getattr(server, "info", None), "ciphered_command", None) == Command.GENERAL_SIGNING
            )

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

    # pylint: disable=too-many-positional-arguments
    def get_request_next_data_block(
        cls, settings, invoke_id, server, data, reply_data, xml, streaming
    ):
        """Handle get request next data block command. Received data."""
        bb = GXByteBuffer()
        if not streaming:
            index = int(data.get_uint32())
            #  Get block index.
            if xml:
                xml.append_line(
                    TranslatorTags.BLOCK_NUMBER,
                    None,
                    xml.integer_to_hex(index, 8),
                )
                return
            if index != settings.block_index:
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
        settings.increase_block_index()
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
        p.gbt_window_size = settings.gbt_window_size
        #  If transaction is not in progress.
        if server.transaction is None:
            p.status = int(ErrorCode.NO_LONG_GET_OR_READ_IN_PROGRESS)
        else:
            if (not streaming and server.transaction.signed_request
                    and server.info.ciphered_command != Command.GENERAL_SIGNING):
                raise ValueError("Signed GET continuation required")
            p.sign_response = not streaming and server.transaction.sign_response
            bb.set(server.transaction.data)
            moreData = settings.index != settings.get_count()
            if moreData:
                #  If there is multiple blocks on the buffer.
                #  This might happen when Max PDU size is very small.
                if len(bb) < settings.max_pdu_size:
                    value = None
                    for arg in server.transaction.targets:
                        arg.invoke_id = p.invoke_id
                        _api_value(server, "on_pre_read", "onPreRead")([arg])
                        if arg.handled:
                            value = arg.value
                        else:
                            value = arg.target.get_value(settings, arg)
                        p.invoke_id = arg.invoke_id
                        #  Add data.
                        if arg.byte_array:
                            bb.set(value)
                        else:
                            GXDLMS.append_data(
                                settings, arg.target, arg.index, bb, value
                            )
                    moreData = settings.index != settings.get_count()
            p.multiple_blocks = True
            GXDLMS.get_ln_pdu(p, reply_data)
            if moreData or len(bb) - bb.position != 0:
                server.transaction.data = GXByteBuffer(bb.array()[bb.position :])
            else:
                server.transaction = None
                settings.reset_block_index()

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
    # pylint: disable=too-many-positional-arguments
    def get_request_with_list(cls, settings, invoke_id, server, data, reply_data, xml):
        """Handle get request with list command. Received data."""
        bb = GXByteBuffer()
        p = GXDLMSLNParameters(
            settings, invoke_id, Command.GET_RESPONSE, 3, None, bb, 0xFF
        )
        pos = int()
        cnt = _GXCommon.get_object_count(data)
        _GXCommon.set_object_count(cnt, bb)
        list_ = []
        if xml:
            xml.append_start_tag(
                TranslatorTags.ATTRIBUTE_DESCRIPTOR_LIST,
                "Qty",
                xml.integer_to_hex(cnt, 2),
            )
        while pos != cnt:
            ci = ObjectType(data.get_uint16())
            ln = bytearray(6)
            data.get(ln)
            attributeIndex = data.get_uint8()
            #  AccessSelection
            selection = data.get_uint8()
            selector = 0
            parameters = None
            if selection != 0:
                selector = data.get_uint8()
                i = _GXDataInfo()
                parameters = _GXCommon.get_data(settings, data, i)
            if xml:
                xml.append_start_tag(TranslatorTags.ATTRIBUTE_DESCRIPTOR_WITH_SELECTION)
                xml.append_start_tag(TranslatorTags.ATTRIBUTE_DESCRIPTOR)
                if xml.comments:
                    xml.append_comment(str(ci))
                xml.append_line(
                    TranslatorTags.CLASS_ID,
                    "Value",
                    xml.integer_to_hex(ci.value, 4),
                )
                xml.append_comment(_GXCommon.to_logical_name(ln))
                xml.append_line(
                    TranslatorTags.INSTANCE_ID, "Value", GXByteBuffer.hex(ln, False)
                )
                xml.append_line(
                    TranslatorTags.ATTRIBUTE_ID,
                    "Value",
                    xml.integer_to_hex(attributeIndex, 2),
                )
                xml.append_end_tag(TranslatorTags.ATTRIBUTE_DESCRIPTOR)
                xml.append_end_tag(TranslatorTags.ATTRIBUTE_DESCRIPTOR_WITH_SELECTION)
            else:
                obj = settings.objects.find_by_ln(ci, _GXCommon.to_logical_name(ln))
                if obj is None:
                    obj = _api_value(server, "on_find_object", "onFindObject")(
                        ci, 0, _GXCommon.to_logical_name(ln)
                    )
                arg = ValueEventArgs(server, obj, attributeIndex, selector, parameters)
                arg.invoke_id = invoke_id
                if obj is None:
                    arg.error = ErrorCode.UNDEFINED_OBJECT
                    list_.append(arg)
                else:
                    access = _api_value(server, "on_get_attribute_access", "onGetAttributeAccess")(arg)
                    if not access & AccessMode.READ or not cls._protect(settings, server, arg, access, False, p):
                        arg.error = ErrorCode.READ_WRITE_DENIED
                    list_.append(arg)
            pos += 1
        if xml:
            xml.append_end_tag(TranslatorTags.ATTRIBUTE_DESCRIPTOR_LIST)
            return
        admitted = [item for item in list_ if not item.error]
        if admitted:
            _api_value(server, "on_pre_read", "onPreRead")(admitted)
        value = None
        pos = 0
        for it in list_:
            if it.error:
                bb.set_uint8(1)
                bb.set_uint8(it.error)
                continue
            try:
                if it.handled:
                    value = it.value
                else:
                    value = it.target.get_value(settings, it)
                bb.set_uint8(it.error)
                if it.byte_array:
                    bb.set(value)
                else:
                    GXDLMS.append_data(settings, it.target, it.index, bb, value)
                p.invoke_id = it.invoke_id
            except Exception:
                bb.set_uint8(1)
                bb.set_uint8(ErrorCode.HARDWARE_FAULT)
            pos += 1
        if admitted:
            _api_value(server, "on_post_read", "onPostRead")(admitted)
        GXDLMS.get_ln_pdu(p, reply_data)
        if settings.index != settings.count or bb.available():
            server.transaction = GXDLMSLongTransaction(admitted, Command.GET_REQUEST, bb)
            server.transaction.sign_response = p.sign_response
            server.transaction.signed_request = (
                getattr(getattr(server, "info", None), "ciphered_command", None) == Command.GENERAL_SIGNING
            )

    getRequestWithList = _deprecated_method(
        get_request_with_list, "getRequestWithList", "get_request_with_list"
    )

    # pylint: disable=too-many-positional-arguments
    @classmethod
    @_canonical_api(
        "handleSetRequestNormal", "handle_set_request_normal", "class", {}, "method"
    )
    def handle_set_request_normal(cls, settings, server, data, type_, p, xml):
        """Execute the handle set request normal operation using the supplied protocol state."""
        value = None
        reply = _GXDataInfo()
        #  CI
        ci = data.get_int16()
        ot = ObjectType(ci & 0xFFFF)
        ln = bytearray(6)
        data.get(ln)
        #  Attribute index.
        index = data.get_uint8()
        #  Get Access Selection.
        data.get_uint8()
        if type_ == 2:
            lastBlock = data.get_uint8()
            p.multiple_blocks = lastBlock == 0
            blockNumber = data.get_uint32()
            if blockNumber != settings.block_index:
                p.status = ErrorCode.DATA_BLOCK_NUMBER_INVALID
                return
            settings.increase_block_index()
            size = _GXCommon.get_object_count(data)
            realSize = len(data) - data.position
            if size != realSize:
                p.status = ErrorCode.DATA_BLOCK_UNAVAILABLE
                return
            if xml:
                cls.append_attribute_descriptor(xml, ci, ln, index)
                xml.append_start_tag(TranslatorTags.DATA_BLOCK)
                xml.append_line(
                    TranslatorTags.LAST_BLOCK,
                    "Value",
                    xml.integer_to_hex(lastBlock, 2),
                )
                xml.append_line(
                    TranslatorTags.BLOCK_NUMBER,
                    "Value",
                    xml.integer_to_hex(blockNumber, 8),
                )
                xml.append_line(
                    TranslatorTags.RAW_DATA,
                    "Value",
                    data.remaining_hex_string(False),
                )
                xml.append_end_tag(TranslatorTags.DATA_BLOCK)
            return
        if xml:
            cls.append_attribute_descriptor(xml, ci, ln, index)
            xml.append_start_tag(TranslatorTags.VALUE)
            di = _GXDataInfo()
            di.xml = xml
            value = _GXCommon.get_data(settings, data, di)
            if not di.complete:
                value = GXByteBuffer.hex(
                    data.data, False, data.position, len(data) - data.position
                )
            elif isinstance(value, bytearray):
                value = GXByteBuffer.hex(value, False)
            xml.append_end_tag(TranslatorTags.VALUE)
            return
        if not p.multiple_blocks:
            settings.reset_block_index()
            value = _GXCommon.get_data(settings, data, reply)
        obj = settings.objects.find_by_ln(ot, _GXCommon.to_logical_name(ln))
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
            e.invoke_id = p.invoke_id
            am = _api_value(server, "on_get_attribute_access", "onGetAttributeAccess")(
                e
            )
            #  If write is denied.
            if not am & AccessMode.WRITE or not cls._protect(settings, server, e, am, False, p):
                #  Read Write denied.
                p.status = ErrorCode.READ_WRITE_DENIED
            else:
                try:
                    if isinstance(value, bytearray):
                        dt = obj.get_data_type(index)
                        if dt not in (DataType.NONE, DataType.OCTET_STRING):
                            value = _GXCommon.change_type(settings, value, dt)
                    e.value = value
                    list_ = [e]
                    if p.multiple_blocks:
                        server.transaction = GXDLMSLongTransaction(
                            list_, Command.SET_REQUEST, data
                        )
                        server.transaction.sign_response = p.sign_response
                        server.transaction.signed_request = (
                            getattr(getattr(server, "info", None), "ciphered_command", None) == Command.GENERAL_SIGNING
                        )
                    _api_value(server, "on_pre_write", "onPreWrite")(list_)
                    if e.error != ErrorCode.OK:
                        p.status = e.error
                    elif not e.handled and not p.multiple_blocks:
                        obj.set_value(settings, e)
                    _api_value(server, "on_post_write", "onPostWrite")(list_)
                    p.invoke_id = e.invoke_id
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
        lastBlock = data.get_uint8()
        p.multiple_blocks = lastBlock == 0
        blockNumber = data.get_uint32()
        if xml is None and blockNumber != settings.block_index:
            p.status = ErrorCode.DATA_BLOCK_NUMBER_INVALID
        else:
            settings.increase_block_index()
            size = _GXCommon.get_object_count(data)
            realSize = len(data) - data.position
            if size != realSize:
                p.status = ErrorCode.DATA_BLOCK_UNAVAILABLE
            if xml:
                xml.append_start_tag(TranslatorTags.DATA_BLOCK)
                xml.append_line(
                    TranslatorTags.LAST_BLOCK,
                    "Value",
                    xml.integer_to_hex(lastBlock, 2),
                )
                xml.append_line(
                    TranslatorTags.BLOCK_NUMBER,
                    "Value",
                    xml.integer_to_hex(blockNumber, 8),
                )
                xml.append_line(
                    TranslatorTags.RAW_DATA,
                    "Value",
                    data.remaining_hex_string(False),
                )
                xml.append_end_tag(TranslatorTags.DATA_BLOCK)
                return
            p.sign_response = server.transaction.sign_response
            if (server.transaction.signed_request and server.info.ciphered_command != Command.GENERAL_SIGNING
                    or not cls._protect(settings, server, server.transaction.targets[0], 0, False, p)):
                p.status = ErrorCode.READ_WRITE_DENIED
                server.transaction = None
                return
            server.transaction.data.set(data)
            if not p.multiple_blocks:
                try:
                    value = _GXCommon.get_data(settings, server.transaction.data, reply)
                    if isinstance(value, bytearray):
                        dt = server.transaction.targets[0].target.get_data_type(
                            server.transaction.targets[0].index
                        )
                        if dt not in (DataType.NONE, DataType.OCTET_STRING):
                            value = _GXCommon.change_type(settings, value, dt)
                    server.transaction.targets[0].set_value(value)
                    _api_value(server, "on_pre_write", "onPreWrite")(
                        server.transaction.targets
                    )
                    if (
                        not server.transaction.targets[0].handled
                        and not p.multiple_blocks
                    ):
                        server.transaction.targets[0].target.set_value(
                            settings, server.transaction.targets[0]
                        )
                    _api_value(server, "on_post_write", "onPostWrite")(
                        server.transaction.targets
                    )
                except Exception:
                    p.status = ErrorCode.HARDWARE_FAULT
                finally:
                    server.transaction = None
                settings.reset_block_index()
        p.multiple_blocks = True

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
            xml.append_start_tag(
                TranslatorTags.ATTRIBUTE_DESCRIPTOR_LIST,
                "Qty",
                xml.integer_to_hex(cnt, 2),
            )
        try:
            pos = 0
            while pos != cnt:
                ci = ObjectType(data.get_uint16())
                ln = bytearray(6)
                data.get(ln)
                attributeIndex = data.get_uint8()
                selection = data.get_uint8()
                selector = 0
                parameters = None
                if selection != 0:
                    selector = data.get_uint8()
                    info = _GXDataInfo()
                    parameters = _GXCommon.get_data(settings, data, info)
                if xml:
                    xml.append_start_tag(
                        TranslatorTags.ATTRIBUTE_DESCRIPTOR_WITH_SELECTION
                    )
                    xml.append_start_tag(TranslatorTags.ATTRIBUTE_DESCRIPTOR)
                    xml.append_comment(str(ci))
                    xml.append_line(
                        TranslatorTags.CLASS_ID,
                        "Value",
                        xml.integer_to_hex(ci.value, 4),
                    )
                    xml.append_comment(_GXCommon.to_logical_name(ln))
                    xml.append_line(
                        TranslatorTags.INSTANCE_ID, "Value", GXByteBuffer.hex(ln, False)
                    )
                    xml.append_line(
                        TranslatorTags.ATTRIBUTE_ID,
                        "Value",
                        xml.integer_to_hex(attributeIndex, 2),
                    )
                    xml.append_end_tag(TranslatorTags.ATTRIBUTE_DESCRIPTOR)
                    xml.append_end_tag(
                        TranslatorTags.ATTRIBUTE_DESCRIPTOR_WITH_SELECTION
                    )
                else:
                    obj = settings.objects.find_by_ln(ci, _GXCommon.to_logical_name(ln))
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
                        arg.invoke_id = invoke_id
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
                xml.append_end_tag(TranslatorTags.ATTRIBUTE_DESCRIPTOR_LIST)
                xml.append_start_tag(
                    TranslatorTags.VALUE_LIST,
                    "Qty",
                    xml.integer_to_hex(cnt, 2),
                )
            pos = 0
            while pos != cnt:
                di = _GXDataInfo()
                di.xml = xml
                if xml and xml.output_type == TranslatorOutputType.STANDARD_XML:
                    xml.append_start_tag(Command.WRITE_REQUEST, SingleReadResponse.DATA)
                value = _GXCommon.get_data(settings, data, di)
                if not di.complete:
                    value = GXByteBuffer.hex(
                        data.data, False, data.position, len(data) - data.position
                    )
                elif isinstance(value, bytearray):
                    value = GXByteBuffer.hex(value, False)
                if xml and xml.output_type == TranslatorOutputType.STANDARD_XML:
                    xml.append_end_tag(Command.WRITE_REQUEST, SingleReadResponse.DATA)
                pos += 1
            if xml:
                xml.append_end_tag(TranslatorTags.VALUE_LIST)
        except Exception as ex:
            if xml is None:
                raise ex

    hanleSetRequestWithList = _deprecated_method(
        hanle_set_request_with_list,
        "hanleSetRequestWithList",
        "hanle_set_request_with_list",
    )

    # pylint: disable=too-many-positional-arguments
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
        type_ = data.get_uint8()
        invokeId = data.get_uint8()
        settings.update_invoke_id(invokeId)
        p = GXDLMSLNParameters(settings, invokeId, Command.METHOD_RESPONSE, 1, None, bb, error)
        if not xml and type_ == ActionRequestType.WITH_LIST:
            return cls._write_list(settings, server, data, reply_data, p, True)
        ci = data.get_uint16()
        ot = ObjectType(ci)
        ln = bytearray(6)
        data.get(ln)
        id_ = data.get_uint8()
        parameters = None
        selection = data.get_uint8()
        if xml:
            xml.append_start_tag(Command.METHOD_REQUEST)
            if type_ == ActionRequestType.NORMAL:
                xml.append_start_tag(Command.METHOD_REQUEST, ActionRequestType.NORMAL)
                xml.append_line(
                    TranslatorTags.INVOKE_ID,
                    "Value",
                    xml.integer_to_hex(invokeId, 2),
                )
                cls.append_method_descriptor(xml, ci, ln, id_)
                if selection != 0:
                    xml.append_start_tag(TranslatorTags.METHOD_INVOCATION_PARAMETERS)
                    di = _GXDataInfo()
                    di.xml = xml
                    _GXCommon.get_data(settings, data, di)
                    xml.append_end_tag(TranslatorTags.METHOD_INVOCATION_PARAMETERS)
                xml.append_end_tag(Command.METHOD_REQUEST, ActionRequestType.NORMAL)
            xml.append_end_tag(Command.METHOD_REQUEST)
            return
        if selection != 0:
            info = _GXDataInfo()
            parameters = _GXCommon.get_data(settings, data, info)
        obj = settings.objects.find_by_ln(ot, _GXCommon.to_logical_name(ln))
        if not settings.accept_connection() and (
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
            e.invoke_id = invokeId
            access = _api_value(server, "on_get_method_access", "onGetMethodAccess")(e)
            if (not access & MethodAccessMode.ACCESS and access != MethodAccessMode.AUTHENTICATED_ACCESS
                    or not cls._protect(settings, server, e, access, True, p)):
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
                    bb.set_uint8(1)
                    bb.set_uint8(0)
                    if e.byte_array:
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
                    bb.set_uint8(0)
                invokeId = int(e.invoke_id)
        p.invoke_id, p.status = invokeId, error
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
            obj.apply_keys(settings, e)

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
        if xml is None and (
            not settings.accept_connection()
            or not settings.negotiated_conformance & Conformance.ACCESS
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
        invokeId = data.get_uint32()
        settings.set_long_invoke_id(invokeId)
        len_ = _GXCommon.get_object_count(data)
        if xml is None and len_ not in (0, 4, 5, 12):
            raise ValueError("Invalid ACCESS timestamp.")
        tmp = None
        if len_ != 0:
            tmp = bytearray(len_)
            data.get(tmp)
        cnt = _GXCommon.get_object_count(data)
        start = data.position
        if xml is None and not 1 <= cnt <= 16:
            raise ValueError("Invalid ACCESS operation count.")
        operations = []
        if xml:
            xml.append_start_tag(Command.ACCESS_REQUEST)
            xml.append_line(
                TranslatorTags.LONG_INVOKE_ID,
                "Value",
                xml.integer_to_hex(invokeId, 8),
            )
            xml.append_line(
                TranslatorTags.DATE_TIME, "Value", GXByteBuffer.hex(tmp, False)
            )
            xml.append_start_tag(TranslatorTags.ACCESS_REQUEST_BODY)
            xml.append_start_tag(
                TranslatorTags.LIST_OF_ACCESS_REQUEST_SPECIFICATION,
                "Qty",
                xml.integer_to_hex(cnt, 2),
            )
        type_ = 0
        pos = 0
        while pos != cnt:
            type_ = AccessServiceCommandType(data.get_uint8())
            if type_ not in (
                AccessServiceCommandType.GET,
                AccessServiceCommandType.SET,
                AccessServiceCommandType.ACTION,
            ):
                raise ValueError("Invalid access service command type.")
            ci = data.get_uint16()
            ln = bytearray(6)
            data.get(ln)
            attributeIndex = data.get_uint8()
            if xml is None:
                operations.append((type_, ci, _GXCommon.to_logical_name(ln), attributeIndex))
            if xml:
                xml.append_start_tag(TranslatorTags.ACCESS_REQUEST_SPECIFICATION)
                xml.append_start_tag(Command.ACCESS_REQUEST, type_)
                cls.append_attribute_descriptor(xml, ci, ln, attributeIndex)
                xml.append_end_tag(Command.ACCESS_REQUEST, type_)
                xml.append_end_tag(TranslatorTags.ACCESS_REQUEST_SPECIFICATION)
            pos += 1
        if xml:
            xml.append_end_tag(TranslatorTags.LIST_OF_ACCESS_REQUEST_SPECIFICATION)
            xml.append_start_tag(
                TranslatorTags.ACCESS_REQUEST_LIST_OF_DATA,
                "Qty",
                xml.integer_to_hex(cnt, 2),
            )
        cnt = _GXCommon.get_object_count(data)
        if xml is None:
            if cnt != len(operations):
                raise ValueError("ACCESS list sizes differ.")
            # Validate the entire list before running any operation.
            inputs = []
            for _ in operations:
                info = _GXDataInfo()
                inputs.append(_GXCommon.get_data(settings, data, info))
                if not info.complete:
                    raise ValueError("Incomplete ACCESS data.")
            if data.available():
                raise ValueError("Unexpected ACCESS data.")
            body = GXByteBuffer()
            describe = bool(invokeId & 0x10000000)
            body.set_uint8(int(describe))
            if describe:
                _GXCommon.set_object_count(cnt, body)
                body.set(data.array()[start:start + 10 * cnt])
            _GXCommon.set_object_count(cnt, body)
            results = GXByteBuffer()
            _GXCommon.set_object_count(cnt, results)
            stopped = False
            params = GXDLMSLNParameters(
                settings, invokeId, Command.ACCESS_RESPONSE, 0xFF, None, body, 0xFF
            )
            signed = getattr(getattr(server, "info", None), "ciphered_command", None)
            params.sign_response = signed == Command.GENERAL_SIGNING or _general_signing.enabled(settings.cipher)
            for operation, value in zip(operations, inputs):
                output = GXByteBuffer()
                try:
                    if stopped:
                        status = ErrorCode.READ_WRITE_DENIED
                    else:
                        status = cls._access_item(settings, server, operation, value, output, params)
                except (ValueError, TypeError, IndexError, OverflowError):
                    status = ErrorCode.HARDWARE_FAULT
                if status and invokeId & 0x20000000:
                    stopped = True
                if status or not output:
                    body.set_uint8(DataType.NONE)
                else:
                    body.set(output)
                results.set_uint8(operation[0])
                results.set_uint8(status)
            if invokeId & 0x40000000:
                body.set(results)
                GXDLMS.get_ln_pdu(params, reply)
            return
        pos = 0
        while pos != cnt:
            di = _GXDataInfo()
            di.xml = xml
            if xml and xml.output_type == TranslatorOutputType.STANDARD_XML:
                xml.append_start_tag(Command.WRITE_REQUEST, SingleReadResponse.DATA)
            value = _GXCommon.get_data(settings, data, di)
            if not di.complete:
                value = GXByteBuffer.hex(
                    data.data, False, data.position, len(data) - data.position
                )
            elif isinstance(value, bytearray):
                value = GXByteBuffer.hex(value, False)
            if xml and xml.output_type == TranslatorOutputType.STANDARD_XML:
                xml.append_end_tag(Command.WRITE_REQUEST, SingleReadResponse.DATA)
            pos += 1
        if xml:
            xml.append_end_tag(TranslatorTags.ACCESS_REQUEST_LIST_OF_DATA)
            xml.append_end_tag(TranslatorTags.ACCESS_REQUEST_BODY)
            xml.append_end_tag(Command.ACCESS_REQUEST)

    @classmethod
    def _write_list(cls, settings, server, data, reply, params, action):
        service = Conformance.ACTION if action else Conformance.SET
        if not settings.negotiated_conformance & service or not settings.connected & ConnectionState.DLMS:
            raise ValueError("Service was not negotiated")
        count = _GXCommon.get_object_count(data)
        if not 0 < count <= data.available() // 9:
            raise ValueError("Invalid descriptor count")
        items = []
        kind = AccessServiceCommandType.ACTION if action else AccessServiceCommandType.SET
        for _ in range(count):
            ci = data.get_uint16()
            ln = bytearray(6)
            data.get(ln)
            index = data.get_uint8()
            if not action and data.get_uint8():
                raise ValueError("Unsupported selective write")
            items.append((kind, ci, _GXCommon.to_logical_name(ln), index))
        if _GXCommon.get_object_count(data) != count:
            raise ValueError("Mismatched list size")
        values = []
        for _ in items:
            info = _GXDataInfo()
            values.append(_GXCommon.get_data(settings, data, info))
            if not info.complete:
                raise ValueError("Incomplete list item")
        if data.available():
            raise ValueError("Trailing list data")
        params.request_type = 3 if action else 5
        params.status = 0xFF
        params.data = GXByteBuffer()
        _GXCommon.set_object_count(count, params.data)
        for item, value in zip(items, values):
            output = GXByteBuffer()
            status = cls._access_item(settings, server, item, value, output, params)
            params.data.set_uint8(status)
            if action:
                params.data.set_uint8(int(bool(output) and not status))
                if output and not status:
                    params.data.set_uint8(0)
                    params.data.set(output)
        GXDLMS.get_ln_pdu(params, reply)

    @staticmethod
    def _protect(settings, server, event, access, action, params):
        obj, index = event.target, event.index
        required = int(obj.get_method_access3(index) if action else obj.get_access3(index))
        if not isinstance(access, (AccessMode, MethodAccessMode)):
            required |= int(access)
        command = getattr(getattr(server, "info", None), "ciphered_command", None)
        security = int(settings.cipher.security) if settings.cipher else 0
        # Map AccessMode3 authentication and encryption flags to the security control byte.
        request = (required & 0x0C) << 2
        response = (required & 0x60) >> 1
        if request and (not isinstance(command, int) or not command or security & request != request):
            return False
        if security & response != response:
            return False
        if required & AccessMode3.DIGITALLY_SIGNED_REQUEST and command != Command.GENERAL_SIGNING:
            return False
        if command == Command.GENERAL_SIGNING or _general_signing.enabled(settings.cipher) or params.sign_response or required & AccessMode3.DIGITALLY_SIGNED_RESPONSE:
            if not GXDLMSLNCommandHandler._can_sign_access(settings):
                return False
            params.sign_response = True
        return True

    @staticmethod
    def _can_sign_access(settings):
        if settings.cipher is None:
            return False
        try:
            _general_signing.response_key(settings)
            return True
        except (ValueError, TypeError, IndexError):
            return False

    @staticmethod
    def _access_item(settings, server, operation, value, output, params):
        kind, class_id, name, index = operation
        obj = settings.objects.find_by_ln(class_id, name)
        if obj is None:
            return ErrorCode.UNAVAILABLE_OBJECT
        action = kind == AccessServiceCommandType.ACTION
        if not index and kind == AccessServiceCommandType.GET and class_id == 1:
            output.set_uint8(DataType.STRUCTURE)
            output.set_uint8(2)
            for attribute in (1, 2):
                result = GXDLMSLNCommandHandler._access_item(
                    settings, server, (kind, class_id, name, attribute), None, output, params
                )
                if result:
                    return result
            return ErrorCode.OK
        if not 1 <= index <= (obj.get_method_count() if action else obj.get_attribute_count()):
            return ErrorCode.READ_WRITE_DENIED
        event = ValueEventArgs(server, obj, index, 0, value if action else None)
        if kind == AccessServiceCommandType.SET and index == 1:
            return ErrorCode.READ_WRITE_DENIED
        # Scope the nested ACCESS service to this permission check.
        negotiated = settings.negotiated_conformance
        try:
            if action:
                settings.negotiated_conformance = negotiated | Conformance.ACTION
                access = server.on_get_method_access(event)
            else:
                if kind == AccessServiceCommandType.SET:
                    settings.negotiated_conformance = negotiated | Conformance.SET
                access = server.on_get_attribute_access(event)
        finally:
            settings.negotiated_conformance = negotiated
        if not GXDLMSLNCommandHandler._protect(settings, server, event, access, action, params):
            return ErrorCode.READ_WRITE_DENIED
        args = [event]
        if action:
            if access != MethodAccessMode.AUTHENTICATED_ACCESS and not access & MethodAccessMode.ACCESS:
                return ErrorCode.READ_WRITE_DENIED
            server.on_pre_action(args)
            if not event.error:
                answer = event.value if event.handled else obj.invoke(settings, event)
                if answer is not None and not event.error:
                    if event.byte_array:
                        output.set(answer)
                    else:
                        _GXCommon.set_data(
                            settings, output, _GXCommon.get_dlms_data_type(answer), answer
                        )
            server.on_post_action(args)
        elif kind == AccessServiceCommandType.GET:
            if not access & AccessMode.READ:
                return ErrorCode.READ_WRITE_DENIED
            server.on_pre_read(args)
            if not event.error:
                answer = event.value if event.handled else obj.get_value(settings, event)
                if settings.index != settings.count:
                    settings.index = settings.count = 0
                    event.error = ErrorCode.READ_WRITE_DENIED
                elif not event.error:
                    if event.byte_array:
                        output.set(answer)
                    else:
                        GXDLMS.append_data(settings, obj, index, output, answer)
            server.on_post_read(args)
        else:
            if not access & AccessMode.WRITE:
                return ErrorCode.READ_WRITE_DENIED
            if isinstance(value, (bytes, bytearray)):
                dt = obj.get_data_type(index)
                if dt not in (DataType.NONE, DataType.OCTET_STRING, DataType.STRUCTURE):
                    value = _GXCommon.change_type(settings, value, dt)
            event.value = value
            server.on_pre_write(args)
            if not event.handled and not event.error:
                obj.set_value(settings, event)
            server.on_post_write(args)
        return event.error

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
        len_ = data.get_uint8()
        tmp = None
        if len_ != 0:
            len_ = data.get_uint8()
            tmp = bytearray(len_)
            data.get(tmp)
            reply.time = _GXCommon.change_type(settings, tmp, DataType.DATETIME)
        if reply.xml:
            reply.xml.append_start_tag(Command.EVENT_NOTIFICATION)
            if reply.time:
                reply.xml.append_comment(str(reply.time))
                reply.xml.append_line(
                    TranslatorTags.TIME, None, GXByteBuffer.hex(tmp, False)
                )
        ci = data.get_uint16()
        ln = bytearray(6)
        data.get(ln)
        index = data.get_uint8()
        if reply.xml:
            cls.append_attribute_descriptor(reply.xml, ci, ln, index)
            reply.xml.append_start_tag(TranslatorTags.ATTRIBUTE_VALUE)
        di = _GXDataInfo()
        di.xml = reply.xml
        value = _GXCommon.get_data(settings, reply.data, di)
        if reply.xml:
            reply.xml.append_end_tag(TranslatorTags.ATTRIBUTE_VALUE)
            reply.xml.append_end_tag(Command.EVENT_NOTIFICATION)
        else:
            obj = settings.objects.find_by_ln(
                ObjectType(ci), _GXCommon.to_logical_name(ln)
            )
            if obj:
                v = ValueEventArgs(obj, index, 0, None)
                v.value = value
                obj.set_value(settings, v)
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
