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
"""Public protocol APIs for GXDLMSXmlPdu; obsolete spellings remain compatible."""

from ._api_migration import (
    _api_value,
    _canonical_api,
    _deprecated_method,
    _keyword_aliases,
    _migrated_attribute,
)

import xml.etree.cElementTree as ET
from .enums.Command import Command


# pylint: disable=bad-option-value,old-style-class
class GXDLMSXmlPdu:
    # pylint: disable=too-many-instance-attributes
    """Protocol state and operations for GXDLMSXmlPdu."""

    def __init__(self, command=0, xml=None, pdu=None):
        # XML Node.
        """Initialize independent protocol state using the supplied configuration."""
        self.xml_node = xml
        # Command.
        self.command = command
        # Description of the test.
        self.description = None
        # Shown error if this test fails.
        self.error = None
        # Error url if test fails.
        self.error_url = None
        # Generated Pdu.
        self.data = pdu
        # Sleep time in milliseconds.
        self.private_sleep = 0

    @classmethod
    @_canonical_api("getOuterXml", "get_outer_xml", "class", {}, "method")
    def get_outer_xml(cls, node):
        """Return the current outer xml value."""
        return ET.tostring(node)

    getOuterXml = _deprecated_method(get_outer_xml, "getOuterXml", "get_outer_xml")

    #
    # Return PDU as XML string.
    #
    @_canonical_api("getPduAsXml", "get_pdu_as_xml", "instance", {}, "method")
    def get_pdu_as_xml(self):
        """Return PDU as XML string."""
        if self.xml_node is None:
            return None
        return self.get_outer_xml(self.xml_node).decode("utf-8")

    getPduAsXml = _deprecated_method(get_pdu_as_xml, "getPduAsXml", "get_pdu_as_xml")

    @classmethod
    @_keyword_aliases({"expectedNode": "expected_node", "actualNode": "actual_node"})
    def compare(cls, expected_node, actual_node, list_):
        """Execute the compare operation using the supplied protocol state."""
        cnt = expected_node.getChildNodes().getLength()
        if expected_node.getNodeName().compareTo(actual_node.getNodeName()) != 0:
            a = _api_value(
                expected_node, "get_attributes", "getAttributes"
            )().getNamedItem("Value")
            if (
                expected_node.getNodeName().compareTo("None") == 0
                and a
                and a.getNodeValue().compareTo("*") == 0
            ):
                return
            list_.append(expected_node.getNodeName() + "-" + actual_node.getNodeName())
            return
        if cnt != actual_node.getChildNodes().getLength():
            #  If we are reading array items count might vary.
            if (
                expected_node.getNodeName() == "Array"
                or expected_node.getNodeName() == "Structure"
            ):
                #  Check only first If meter is returning more nodes what
                #  wehave in template.
                if not cnt < actual_node.getChildNodes().getLength():
                    cnt = actual_node.getChildNodes().getLength()
            else:
                list_.append(
                    "Different amount: "
                    + expected_node.getNodeName()
                    + "-"
                    + actual_node.getNodeName()
                )
                return
        pos = 0
        while pos != cnt:
            if actual_node.getChildNodes().item(pos) is None:
                list_.append(
                    "Different values. Expected: '"
                    + expected_node.getChildNodes().item(pos).getNodeValue()
                    + "'. Actual: 'null'."
                )
            elif actual_node.getChildNodes().item(pos).getChildNodes().getLength() != 0:
                cls.compare(
                    expected_node.getChildNodes().item(pos),
                    actual_node.getChildNodes().item(pos),
                    list_,
                )
            elif (
                expected_node.getChildNodes()
                .item(pos)
                .getNodeValue()
                .compareTo(actual_node.getChildNodes().item(pos).getNodeValue())
                != 0
            ):
                a = _api_value(
                    expected_node.getChildNodes().item(pos),
                    "get_attributes",
                    "getAttributes",
                )().getNamedItem("Value")
                if (
                    a is None
                    or (
                        expected_node.getChildNodes()
                        .item(pos)
                        .getNodeName()
                        .compareTo("None")
                        != 0
                        and expected_node.getChildNodes()
                        .item(pos)
                        .getNodeName()
                        .compareTo(actual_node.getChildNodes().item(pos).getNodeName())
                        != 0
                    )
                    or a.getNodeValue().compareTo("*") != 0
                ):
                    if (
                        not expected_node.getFirstChild().getNodeName() == "Structure"
                        and not expected_node.getFirstChild().getNodeName() == "Array"
                        and not expected_node.getParentNode().getNodeName() == "Array"
                    ):
                        list_.append(
                            "Different values. Expected: '"
                            + expected_node.getChildNodes().item(pos).getNodeValue()
                            + "'. Actual: '"
                            + actual_node.getChildNodes().item(pos).getNodeValue()
                            + "'."
                        )
            pos += 1

    @_canonical_api("isRequest", "is_request", "instance", {}, "method")
    def is_request(self):
        """Report whether request."""
        return self.command in (
            Command.SNRM,
            Command.AARQ,
            Command.READ_REQUEST,
            Command.GLO_READ_REQUEST,
            Command.WRITE_REQUEST,
            Command.GLO_WRITE_REQUEST,
            Command.GET_REQUEST,
            Command.GLO_GET_REQUEST,
            Command.SET_REQUEST,
            Command.GLO_SET_REQUEST,
            Command.METHOD_REQUEST,
            Command.GLO_METHOD_REQUEST,
            Command.DISCONNECT_REQUEST,
            Command.RELEASE_REQUEST,
        )

    isRequest = _deprecated_method(is_request, "isRequest", "is_request")

    def __str__(self):
        """Return the existing textual representation of this protocol value."""
        return self.get_pdu_as_xml()

    error_url, errorUrl = _migrated_attribute("errorUrl", "error_url")
    private_sleep, privateSleep = _migrated_attribute("privateSleep", "private_sleep")
    xml_node, xmlNode = _migrated_attribute("xmlNode", "xml_node")
