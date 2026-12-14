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
"""Public protocol APIs for GXDLMSXmlClient; obsolete spellings remain compatible."""

from ._api_migration import (
    _api_slot,
    _api_value,
    _canonical_api,
    _deprecated_method,
    _keyword_aliases,
    _migrated_attribute,
)


import xml.etree.cElementTree as ET
from .secure.GXDLMSSecureClient import GXDLMSSecureClient
from .enums import InterfaceType, Command, DataType
from .GXDLMS import GXDLMS
from .internal._GXCommon import _GXCommon
from .GXByteBuffer import GXByteBuffer
from .GXDLMSLNParameters import GXDLMSLNParameters
from .GXDLMSXmlSettings import GXDLMSXmlSettings
from .GXDLMSTranslator import GXDLMSTranslator
from .enums.Security import Security
from .GXDLMSXmlPdu import GXDLMSXmlPdu
from .enums.TranslatorOutputType import TranslatorOutputType


class GXDLMSXmlClient(GXDLMSSecureClient):
    """
    GXDLMS Xml client implements methods to communicate with DLMS/COSEM metering
    devices using XML.
    """

    #
    # Constructor
    #
    # @param type
    #            XML type.
    #
    def __init__(self, type_=TranslatorOutputType.SIMPLE_XML):
        """Initialize independent protocol state using the supplied configuration."""
        GXDLMSSecureClient.__init__(self)
        # XML client don't throw exceptions. It serializes them as a default. Set
        # value to true, if exceptions are thrown.
        #
        self.throw_exceptions = False
        self.translator = GXDLMSTranslator(type_)
        self.translator.hex = False
        self.use_logical_name_referencing = True

    @classmethod
    @_canonical_api(
        "removeRecursively",
        "remove_recursively",
        "class",
        {"nodeType": "node_type"},
        "method",
    )
    def remove_recursively(cls, node, node_type, name):
        """Execute the remove recursively operation using the supplied protocol state."""
        if node.getNodeType() == node_type and (name is None or node.tag == name):
            node.getParentNode().removeChild(node)
        else:
            #  check the children recursively
            list_ = node.getChildNodes()
            i = 0
            while i < list_.getLength():
                cls.remove_recursively(list_.item(i), node_type, name)
                i += 1

    removeRecursively = _deprecated_method(
        remove_recursively, "removeRecursively", "remove_recursively"
    )

    #
    # Load XML commands from the string or file.
    #
    # @param filename
    #            XML file name.
    # @param settings
    #            Load settings.
    # Loaded XML objects.
    # pylint: disable=too-many-locals,too-many-nested-blocks
    @_keyword_aliases({"loadSettings": "load_settings"})
    def load(self, filename, load_settings=None):
        """Load XML commands from the string or file. XML file name. Load settings. Loaded XML objects."""
        tree = ET.parse(filename)
        root = tree.getroot()
        actions = []
        description = None
        error = None
        errorUrl = None
        sleep = None
        for node in root:
            if node.tag == "Description":
                description = node.text
                continue
            if node.tag == "Error":
                error = node.text
                continue
            if node.tag == "ErrorUrl":
                errorUrl = node.text
                continue
            if node.tag == "Sleep":
                sleep = node.text
                continue
            if load_settings and node.tag == "GetRequest":
                structure = node.find(
                    "./GetRequestNormal/AccessSelection/AccessSelector/AccessParameters/Structure"
                )
                if structure:
                    start = False
                    for node2 in structure:
                        if start:
                            bb = GXByteBuffer()
                            if start:
                                _GXCommon.set_data(
                                    self.settings,
                                    bb,
                                    DataType.OCTET_STRING,
                                    load_settings.start,
                                )
                                node2.attrib["Value"] = _api_value(
                                    bb, "to_hex", "toHex"
                                )(False, 2)
                                start = False
                            else:
                                _GXCommon.set_data(
                                    self.settings,
                                    bb,
                                    DataType.OCTET_STRING,
                                    load_settings.end,
                                )
                                node2.attrib["Value"] = _api_value(
                                    bb, "to_hex", "toHex"
                                )(False, 2)

            s = GXDLMSXmlSettings(
                _api_value(self.translator, "output_type", "outputType"),
                self.translator.hex,
                _api_value(self.translator, "show_string_as_hex", "showStringAsHex"),
                _api_value(self.translator, "tags_by_name", "tagsByName"),
            )
            _api_slot(s.settings, "client_address", "clientAddress").value = _api_value(
                self.settings, "client_address", "clientAddress"
            )
            _api_slot(s.settings, "server_address", "serverAddress").value = _api_value(
                self.settings, "server_address", "serverAddress"
            )
            reply = []
            reply = _api_value(self.translator, "xml_to_pdu", "xmlToPdu")(
                GXDLMSXmlPdu.get_outer_xml(node), s
            )
            if s.command == Command.SNRM and not _api_value(
                s.settings, "is_server", "isServer"
            ):
                _api_slot(self.settings.hdlc, "max_info_tx", "maxInfoTX").value = (
                    _api_value(s.settings.hdlc, "max_info_tx", "maxInfoTX")
                )
                _api_slot(self.settings.hdlc, "max_info_rx", "maxInfoRX").value = (
                    _api_value(s.settings.hdlc, "max_info_rx", "maxInfoRX")
                )
                _api_slot(
                    self.settings.hdlc, "window_size_rx", "windowSizeRX"
                ).value = _api_value(s.settings.hdlc, "window_size_rx", "windowSizeRX")
                _api_slot(
                    self.settings.hdlc, "window_size_tx", "windowSizeTX"
                ).value = _api_value(s.settings.hdlc, "window_size_tx", "windowSizeTX")
            elif s.command == Command.UA and _api_value(
                s.settings, "is_server", "isServer"
            ):
                _api_slot(self.settings.hdlc, "max_info_tx", "maxInfoTX").value = (
                    _api_value(s.settings.hdlc, "max_info_tx", "maxInfoTX")
                )
                _api_slot(self.settings.hdlc, "max_info_rx", "maxInfoRX").value = (
                    _api_value(s.settings.hdlc, "max_info_rx", "maxInfoRX")
                )
                _api_slot(
                    self.settings.hdlc, "window_size_rx", "windowSizeRX"
                ).value = _api_value(s.settings.hdlc, "window_size_rx", "windowSizeRX")
                _api_slot(
                    self.settings.hdlc, "window_size_tx", "windowSizeTX"
                ).value = _api_value(s.settings.hdlc, "window_size_tx", "windowSizeTX")
            if s.template:
                reply = None
            p = GXDLMSXmlPdu(s.command, node, reply)
            if description:
                p.description = description
            if error:
                p.error = error
            if errorUrl:
                _api_slot(p, "error_url", "errorUrl").value = errorUrl
            if sleep:
                p.sleep = int(sleep)
            actions.append(p)
        return actions

    @_canonical_api("pduToMessages", "pdu_to_messages", "instance", {}, "method")
    def pdu_to_messages(self, pdu):
        """Execute the pdu to messages operation using the supplied protocol state."""
        self.settings.command = pdu.command
        messages = []
        if pdu.command == Command.SNRM:
            messages.append(pdu.data)
        elif pdu.command == Command.UA:
            messages.append(pdu.data)
        elif pdu.command == Command.DISCONNECT_REQUEST:
            messages.append(
                GXDLMS.get_hdlc_frame(
                    self.settings,
                    int(Command.DISCONNECT_REQUEST),
                    GXByteBuffer(pdu.data),
                )
            )
        else:
            reply = None
            if (
                _api_value(self.settings, "interface_type", "interfaceType")
                == InterfaceType.WRAPPER
            ):
                if self.ciphering.security != Security.NONE:
                    p = GXDLMSLNParameters(
                        self.settings, 0, pdu.command, 0x0, None, None, 0xFF
                    )
                    reply = GXByteBuffer(GXDLMS.cipher0(p, pdu.data))
                else:
                    reply = GXByteBuffer(pdu.data)
            else:
                if self.ciphering.security != Security.NONE:
                    p = GXDLMSLNParameters(
                        self.settings, 0, pdu.command, 0x0, None, None, 0xFF
                    )
                    tmp = GXDLMS.cipher0(p, pdu.data)
                    reply = GXByteBuffer(len(tmp))
                    reply.set(_GXCommon.LLC_SEND_BYTES)
                    reply.set(tmp)
                else:
                    reply = GXByteBuffer(len(pdu.data))
                    reply.set(_GXCommon.LLC_SEND_BYTES)
                    reply.set(pdu.data)
            frame_ = 0
            while reply.position != len(reply):
                if (
                    _api_value(self.settings, "interface_type", "interfaceType")
                    == InterfaceType.WRAPPER
                ):
                    messages.append(
                        GXDLMS.get_wrapper_frame(self.settings, pdu.command, reply)
                    )
                elif _api_value(self.settings, "interface_type", "interfaceType") in (
                    InterfaceType.HDLC,
                    InterfaceType.HDLC_WITH_MODE_E,
                ):
                    if pdu.command == Command.AARQ:
                        frame_ = 0x10
                    elif pdu.command == Command.AARE:
                        frame_ = 0x30
                    elif pdu.command == Command.EVENT_NOTIFICATION:
                        frame_ = 0x13
                    messages.append(GXDLMS.get_hdlc_frame(self.settings, frame_, reply))
                    if reply.position != len(reply):
                        frame_ = _api_value(
                            self.settings, "get_next_send", "getNextSend"
                        )(False)
                elif (
                    _api_value(self.settings, "interface_type", "interfaceType")
                    == InterfaceType.PDU
                ):
                    messages.append(reply.array())
                    break
                else:
                    raise ValueError("InterfaceType")
        return messages

    pduToMessages = _deprecated_method(
        pdu_to_messages, "pduToMessages", "pdu_to_messages"
    )

    throw_exceptions, throwExceptions = _migrated_attribute(
        "throwExceptions", "throw_exceptions"
    )
    use_logical_name_referencing, useLogicalNameReferencing = _migrated_attribute(
        "useLogicalNameReferencing", "use_logical_name_referencing"
    )
