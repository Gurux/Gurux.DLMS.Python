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

"""Public protocol APIs for GXDLMSTranslatorStructure; obsolete spellings remain compatible."""

from xml.sax.saxutils import escape

from ._api_migration import (
    _canonical_api,
    _deprecated_method,
    _keyword_aliases,
    _migrated_attribute,
)

from .enums.TranslatorOutputType import TranslatorOutputType
from .internal._GXCommon import _GXCommon


# pylint: disable=too-many-arguments, too-many-instance-attributes
class GXDLMSTranslatorStructure:
    """
    This class is used internally in GXDLMSTranslator to save generated XML.
    """

    @_canonical_api("setOffset", "set_offset", "instance", {}, "method")
    def set_offset(self, value):
        """Amount of spaces."""
        if value < 0:
            raise ValueError("offset")
        self.offset = value

    setOffset = _deprecated_method(set_offset, "setOffset", "set_offset")

    #
    # Constructor.
    #
    # @param list
    #            List of tags.
    #
    @_keyword_aliases(
        {
            "numericsAshex": "numerics_ashex",
            "isHex": "is_hex",
            "addComments": "add_comments",
        }
    )

    # pylint: disable=too-many-positional-arguments
    def __init__(self, type_, numerics_ashex, numericshex, is_hex, add_comments, list_):
        """Initialize GXDLMSTranslatorStructure with the supplied configuration."""
        self.sb = ""
        self.tags = None
        self.output_type = None
        # Are numeric values shows as hex.
        self.show_numerics_as_hex = False
        # Amount of spaces.
        self.offset = 0
        self.output_type = type_
        self.show_numerics_as_hex = numericshex
        self.show_string_as_hex = is_hex
        self.tags = list_
        # Are comments added.
        self.comments = add_comments
        self._comment_depth = 0
        self.omit_name_space = bool(numerics_ashex)

    def __str__(self):
        return str(self.sb)

    @_canonical_api("getDataType", "get_data_type", "instance", {}, "method")
    def get_data_type(self, type_):
        """Return the DLMS wire type of the requested attribute or value."""
        return self.__getTag(_GXCommon.DATA_TYPE_OFFSET + type_)

    getDataType = _deprecated_method(get_data_type, "getDataType", "get_data_type")

    def __getTag(self, tag):
        """Return the protocol representation of tag."""
        if self.output_type == TranslatorOutputType.SIMPLE_XML or self.omit_name_space:
            return self.tags.get(tag)
        return "x:" + self.tags.get(tag)

    #
    # Append spaces to the buffer.
    #
    # @param count
    #            Amount of spaces.
    #
    @_canonical_api("appendSpaces", "append_spaces", "instance", {}, "method")
    def append_spaces(self, count):
        """Append spaces to the buffer. Amount of spaces."""
        pos = 0
        while pos != count:
            self.sb += " "
            pos += 1

    appendSpaces = _deprecated_method(append_spaces, "appendSpaces", "append_spaces")

    @_canonical_api("appendLine", "append_line", "instance", {}, "method")
    def append_line(self, tag, name=None, value=None):
        """Execute the append line operation using the supplied protocol state."""
        self.append_spaces(2 * self.offset)
        if name is None and value is None:
            self.sb += tag
        else:
            self.sb += "<"
            if isinstance(tag, int):
                tag = self.__getTag(tag)
            self.sb += tag
            if self.output_type == TranslatorOutputType.SIMPLE_XML:
                self.sb += " "
                if name is None:
                    self.sb += "Value"
                else:
                    self.sb += name
                self.sb += '="'
            else:
                self.sb += ">"
            self.sb += escape(
                str(value), {'"': "&quot;", "\r": "&#13;", "\n": "&#10;", "\t": "&#9;"}
            )
            if self.output_type == TranslatorOutputType.SIMPLE_XML:
                self.sb += '" />'
            else:
                self.sb += "</"
                self.sb += tag
                self.sb += ">"
        self.sb += "\r"
        self.sb += "\n"

    appendLine = _deprecated_method(append_line, "appendLine", "append_line")

    #
    # Append comment.
    #
    # @param comment
    #            Comment to add.
    #
    @_canonical_api("appendComment", "append_comment", "instance", {}, "method")
    def append_comment(self, comment):
        """Append diagnostic text without nesting XML comment delimiters."""
        if self.comments:
            self.append_spaces(2 * self.offset)
            safe = str(comment).replace("--", "- -")
            self.sb += (
                "<!-- " + safe + " -->" if self._comment_depth == 0 else "# " + safe
            ) + "\r\n"

    appendComment = _deprecated_method(
        append_comment, "appendComment", "append_comment"
    )

    #
    # Start comment section.
    #
    # @param comment
    #            Comment to add.
    #
    @_canonical_api("startComment", "start_comment", "instance", {}, "method")
    def start_comment(self, comment):
        """Start a diagnostic section, emitting only one XML comment wrapper."""
        if self.comments:
            self.append_spaces(2 * self.offset)
            self.sb += "<!-- " if self._comment_depth == 0 else "# "
            self.sb += str(comment).replace("--", "- -") + "\r\n"
            self._comment_depth += 1
            self.offset += 1

    startComment = _deprecated_method(start_comment, "startComment", "start_comment")

    #
    # End comment section.
    #
    @_canonical_api("endComment", "end_comment", "instance", {}, "method")
    def end_comment(self):
        """Close the current diagnostic section and its outer XML wrapper."""
        if self.comments and self._comment_depth > 0:
            self.offset -= 1
            self._comment_depth -= 1
            if self._comment_depth == 0:
                self.append_spaces(2 * self.offset)
                self.sb += "-->"
            self.sb += "\r\n"

    endComment = _deprecated_method(end_comment, "endComment", "end_comment")

    def append(self, tag, start=None):
        """Append using the supplied protocol values."""
        if isinstance(tag, str):
            self.sb += tag
            return
        if start:
            self.append_spaces(2 * self.offset)
            self.sb += "<"
        else:
            self.sb += "</"
        self.sb += self.__getTag(tag)
        self.sb += ">"

    @_canonical_api("appendStartTag", "append_start_tag", "instance", {}, "method")
    def append_start_tag(self, tag, name=None, value=None, plain=False):
        """Execute the append start tag operation using the supplied protocol state."""
        if isinstance(name, int):
            tag = self.__getTag(tag << 8 | name)
            name = None
        elif isinstance(tag, int):
            tag = self.__getTag(tag)
        self.append_spaces(2 * self.offset)
        self.sb += "<"
        self.sb += tag
        if self.output_type == TranslatorOutputType.SIMPLE_XML and name:
            self.sb += " "
            self.sb += name
            self.sb += '="'
            self.sb += value
            self.sb += '" >'
        else:
            self.sb += ">"
        if not plain:
            self.sb += "\r"
            self.sb += "\n"
        self.offset += 1

    appendStartTag = _deprecated_method(
        append_start_tag, "appendStartTag", "append_start_tag"
    )

    @_canonical_api("appendEndTag", "append_end_tag", "instance", {}, "method")
    def append_end_tag(self, tag, plain=False):
        """Execute the append end tag operation using the supplied protocol state."""
        if isinstance(tag, int):
            if not isinstance(plain, bool) and (isinstance(plain, int)):
                tag = self.__getTag(tag << 8 | plain)
            else:
                tag = self.__getTag(tag)
        self.set_offset(self.offset - 1)
        if not isinstance(plain, bool) or not plain:
            self.append_spaces(2 * self.offset)
        self.sb += "</"
        self.sb += tag
        self.sb += ">"
        self.sb += "\r"
        self.sb += "\n"

    appendEndTag = _deprecated_method(append_end_tag, "appendEndTag", "append_end_tag")

    @_canonical_api("appendEmptyTag", "append_empty_tag", "instance", {}, "method")
    def append_empty_tag(self, tag):
        """Execute the append empty tag operation using the supplied protocol state."""
        if isinstance(tag, int):
            tag = self.__getTag(tag)
        self.append_spaces(2 * self.offset)
        self.sb += "<"
        self.sb += tag
        self.sb += "/"
        self.sb += ">"
        self.sb += "\r"
        self.sb += "\n"

    appendEmptyTag = _deprecated_method(
        append_empty_tag, "appendEmptyTag", "append_empty_tag"
    )

    def trim(self):
        """
        Remove \r\n.
        """
        self.sb = self.sb[:-2]

    @_canonical_api("getXmlLength", "get_xml_length", "instance", {}, "method")
    def get_xml_length(self):
        """XML Length."""
        return len(self.sb)

    getXmlLength = _deprecated_method(get_xml_length, "getXmlLength", "get_xml_length")

    @_canonical_api("setXmlLength", "set_xml_length", "instance", {}, "method")
    def set_xml_length(self, value):
        """Set XML Length."""
        self.sb = self.sb[0:value]

    setXmlLength = _deprecated_method(set_xml_length, "setXmlLength", "set_xml_length")

    #
    # Convert integer to string.
    #
    # @param value
    #            Converted value.
    # @param desimals
    #            Amount of decimals.
    # @param forceHex
    #            Force value as hex.
    # Integer as string.
    #
    @_canonical_api(
        "integerToHex",
        "integer_to_hex",
        "instance",
        {"forceHex": "force_hex"},
        "method",
    )
    def integer_to_hex(self, value, desimals, force_hex=False):
        """Convert integer to string. Converted value. Amount of decimals. Force value as hex. Integer as string."""
        if force_hex or (
            self.show_numerics_as_hex
            and self.output_type == TranslatorOutputType.SIMPLE_XML
        ):
            return _GXCommon.integer_to_hex(value, desimals)
        return str(value)

    integerToHex = _deprecated_method(integer_to_hex, "integerToHex", "integer_to_hex")

    omit_name_space, omitNameSpace = _migrated_attribute(
        "omitNameSpace", "omit_name_space"
    )
    output_type, outputType = _migrated_attribute("outputType", "output_type")
    show_numerics_as_hex, showNumericsAsHex = _migrated_attribute(
        "showNumericsAsHex", "show_numerics_as_hex"
    )
    show_string_as_hex, showStringAsHex = _migrated_attribute(
        "showStringAsHex", "show_string_as_hex"
    )
