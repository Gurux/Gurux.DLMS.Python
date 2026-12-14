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
"""Public protocol APIs for GXAsn1Settings; obsolete spellings remain compatible."""

from .._api_migration import _canonical_api, _deprecated_method, _deprecated_property

from gurux_dlms.enums.BerType import BerType


class GXAsn1Settings:
    """Protocol state and operations for GXAsn1Settings."""

    __count = 0

    __comments = None
    """
    Are comments used.
    """

    __sb = ""

    __tags = {}

    __tagbyName = {}

    @property
    def comments(self):
        """
        Are comments used.
        """
        return self.__comments

    @comments.setter
    def comments(self, value):
        self.__comments = value

    @property
    @_canonical_api("xmlLength", "xml_length", "instance", {}, "fget")
    def xml_length(self):
        """Execute the xml length operation using the supplied protocol state."""
        return len(self.__sb)

    xmlLength = _deprecated_property(xml_length, "xmlLength", "xml_length")

    def __init__(self):
        """
        Constructor.
        """

        self.__addTag(BerType.APPLICATION, "Application")
        self.__addTag((BerType.CONSTRUCTED | BerType.CONTEXT), "Context")
        self.__addTag(
            ((BerType.CONSTRUCTED | BerType.CONTEXT | 1)),
            "Constructed-Context-Specific-1",
        )
        self.__addTag(
            ((BerType.CONSTRUCTED | BerType.CONTEXT | 2)),
            "Constructed-Context-Specific-2",
        )
        self.__addTag(
            ((BerType.CONSTRUCTED | BerType.CONTEXT | 3)),
            "Constructed-Context-Specific-3",
        )
        self.__addTag((BerType.CONSTRUCTED | BerType.SEQUENCE), "Sequence")
        self.__addTag((BerType.CONSTRUCTED | BerType.SET), "Set")
        self.__addTag(BerType.OBJECT_IDENTIFIER, "ObjectIdentifier")
        self.__addTag(BerType.PRINTABLE_STRING, "String")
        self.__addTag(BerType.UTF8STRING, "UTF8")
        self.__addTag(BerType.IA5_STRING, "IA5")
        self.__addTag(BerType.INTEGER, "Integer")
        self.__addTag(BerType.NULL, "Null")
        self.__addTag(BerType.BIT_STRING, "BitString")
        self.__addTag(BerType.UTC_TIME, "UtcTime")
        self.__addTag(BerType.GENERALIZED_TIME, "GeneralizedTime")
        self.__addTag(BerType.OCTET_STRING, "OctetString")
        self.__addTag(BerType.BOOLEAN, "Bool")
        self.__addTag(-1, "Byte")
        self.__addTag(-2, "Short")
        self.__addTag(-4, "Int")
        self.__addTag(-8, "Long")

    def __addTag(self, key, value):
        self.__tags[key] = value
        self.__tagbyName[value.lower()] = key

    @_canonical_api("getTag", "get_tag", "instance", {}, "method")
    def get_tag(self, value):
        """Return the current tag value."""
        if isinstance(value, str):
            return self.__tagbyName[value]
        return self.__tags[value]

    getTag = _deprecated_method(get_tag, "getTag", "get_tag")

    # pylint: disable=unused-variable
    @_canonical_api("appendComment", "append_comment", "instance", {}, "method")
    def append_comment(self, offset, value):
        """Add comment.

        Parameters:
            offset: Offset.
            value: Comment value."""
        if self.comments:
            empty_ = len(self.__sb) == 0
            if empty_:
                tmp = self.__sb
            else:
                tmp = ""

            for pos in range(0, self.__count - 1):
                tmp += " "
            tmp += "<!--"
            tmp += value
            tmp += "-->\r\n"
            if not empty_:
                self.__sb = self.__sb[:offset] + tmp + self.__sb[offset:]

    appendComment = _deprecated_method(
        append_comment, "appendComment", "append_comment"
    )

    # pylint: disable=unused-variable
    @_canonical_api("appendSpaces", "append_spaces", "instance", {}, "method")
    def append_spaces(self):
        """Append spaces to the buffer."""
        for pos in range(0, self.__count - 1):
            __sb += " "

    appendSpaces = _deprecated_method(append_spaces, "appendSpaces", "append_spaces")

    def append(self, value):
        self.__sb += value

    def increase(self):
        self.__count += 1
        self.append("\r\n")

    def decrease(self):
        """Decrease using the supplied protocol values."""
        self.__count -= 1
        self.append_spaces()
