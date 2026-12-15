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
"""Public protocol APIs for GXXmlReader; obsolete spellings remain compatible."""

import xml.etree.ElementTree as ET
from collections import deque

from .._api_migration import (
    _api_value,
    _canonical_api,
    _deprecated_method,
    _migrated_attribute,
)

from ..enums import DataType
from ..GXByteBuffer import GXByteBuffer
from ..GXDateTime import GXDateTime
from ..GXDate import GXDate
from ..GXTime import GXTime
from ..GXDLMSConverter import GXDLMSConverter


###Python 2 requires this
# pylint: disable=bad-option-value,old-style-class
class GXXmlReader:
    """Read serialized COSEM object from the file."""

    def __init__(self, filename, objects):
        """
        Constructor.
        filename: File name.
        """
        self.tree = ET.parse(filename)
        self.root = self.tree.getroot()
        self.iter = self.tree.iter()
        self.current_element = None
        self.objects = objects
        dd = deque(self.tree.iter(), maxlen=1)
        self.last_element = dd.pop()

    @_canonical_api("getNext", "get_next", "instance", {}, "method")
    def get_next(self):
        """Return the current next value."""
        if self.is_eof():
            return None
        self.current_element = next(self.iter)
        return self.current_element

    getNext = _deprecated_method(get_next, "getNext", "get_next")

    @_canonical_api("isEOF", "is_eof", "instance", {}, "method")
    def is_eof(self):
        """Report whether eof."""
        return self.current_element == self.last_element

    isEOF = _deprecated_method(is_eof, "isEOF", "is_eof")

    @classmethod
    def read(cls):
        return True

    @_canonical_api("readEndElement", "read_end_element", "instance", {}, "method")
    def read_end_element(self, name):
        """Execute the read end element operation using the supplied protocol state."""
        if name == self.name():
            self.get_next()

    readEndElement = _deprecated_method(
        read_end_element, "readEndElement", "read_end_element"
    )

    def name(self):
        """Return the current element or protocol name."""
        return self.current_element.tag

    @_canonical_api(
        "isStartElement",
        "is_start_element",
        "instance",
        {"getNext": "get_next"},
        "method",
    )
    def is_start_element(self, name=None, get_next=False):
        """Report whether start element."""
        if name is None:
            ret = isinstance(self.current_element, (ET.Element,))
        else:
            ret = (
                isinstance(self.current_element, (ET.Element,))
                and self.current_element.tag == name
            )
        if ret and get_next:
            self.get_next()
        return ret

    isStartElement = _deprecated_method(
        is_start_element, "isStartElement", "is_start_element"
    )

    @_canonical_api("getAttribute", "get_attribute", "instance", {}, "method")
    def get_attribute(self, index):
        """Return the current attribute value."""
        for it in self.current_element.attrib:
            if index == 0:
                return self.current_element.attrib[it]
            index -= 1
        return None

    getAttribute = _deprecated_method(get_attribute, "getAttribute", "get_attribute")

    @_canonical_api(
        "readElementContentAsInt",
        "read_element_content_as_int",
        "instance",
        {"defaultValue": "default_value"},
        "method",
    )
    def read_element_content_as_int(self, name, default_value=0):
        """Execute the read element content as int operation using the supplied protocol state."""
        if name == self.name():
            str_ = self.current_element.text
            if not str_:
                ret = 0
            else:
                ret = int(str_)
            self.get_next()
            return ret
        return default_value

    readElementContentAsInt = _deprecated_method(
        read_element_content_as_int,
        "readElementContentAsInt",
        "read_element_content_as_int",
    )

    @_canonical_api(
        "readElementContentAsLong",
        "read_element_content_as_long",
        "instance",
        {"defaultValue": "default_value"},
        "method",
    )
    def read_element_content_as_long(self, name, default_value=0):
        """Execute the read element content as long operation using the supplied protocol state."""
        return self.read_element_content_as_int(name, default_value)

    readElementContentAsLong = _deprecated_method(
        read_element_content_as_long,
        "readElementContentAsLong",
        "read_element_content_as_long",
    )

    @_canonical_api(
        "readElementContentAsULong",
        "read_element_content_as_u_long",
        "instance",
        {"defaultValue": "default_value"},
        "method",
    )
    def read_element_content_as_u_long(self, name, default_value=0):
        """Execute the read element content as ulong operation using the supplied protocol state."""
        return self.read_element_content_as_int(name, default_value)

    readElementContentAsULong = _deprecated_method(
        read_element_content_as_u_long,
        "readElementContentAsULong",
        "read_element_content_as_u_long",
    )

    @_canonical_api(
        "readElementContentAsDouble",
        "read_element_content_as_double",
        "instance",
        {"defaultValue": "default_value"},
        "method",
    )
    def read_element_content_as_double(self, name, default_value=0):
        """Execute the read element content as double operation using the supplied protocol state."""
        if name == self.name():
            str_ = self.current_element.text
            ret = float(str_)
            self.get_next()
            return ret
        return default_value

    readElementContentAsDouble = _deprecated_method(
        read_element_content_as_double,
        "readElementContentAsDouble",
        "read_element_content_as_double",
    )

    @_canonical_api("readArray", "read_array", "instance", {}, "method")
    def read_array(self):
        """Execute the read array operation using the supplied protocol state."""
        list_ = []
        while self.is_start_element("Item", False):
            list_.append(self.read_element_content_as_object("Item", None))
        return list_

    readArray = _deprecated_method(read_array, "readArray", "read_array")

    @_canonical_api(
        "readElementContentAsObject",
        "read_element_content_as_object",
        "instance",
        {"defaultValue": "default_value"},
        "method",
    )
    def read_element_content_as_object(self, name, default_value, obj=None, index=0):
        # pylint: disable=bad-option-value,redefined-variable-type
        """Execute the read element content as object operation using the supplied protocol state."""
        if name == self.name():
            ret = None
            str_ = self.get_attribute(0)
            if str_:
                tp = int(str_)
            else:
                tp = 0
            str_ = self.get_attribute(1)
            if str_:
                uiType = int(str_)
            else:
                uiType = tp
            if obj:
                _api_value(obj, "set_data_type", "setDataType")(index, tp)
                if uiType:
                    _api_value(obj, "set_ui_data_type", "setUIDataType")(index, uiType)
            if tp in (DataType.ARRAY, DataType.STRUCTURE):
                self.get_next()
                ret = self.read_array()
            else:
                str_ = self.current_element.text
                if uiType == DataType.OCTET_STRING:
                    ret = GXByteBuffer.hex_to_bytes(str_)
                elif uiType == DataType.DATETIME:
                    ret = GXDateTime(str_, "%m/%d/%Y %H:%M:%S")
                elif uiType == DataType.DATE:
                    ret = GXDate(str_, "%m/%d/%Y")
                elif uiType == DataType.TIME:
                    ret = GXTime(str_, "%H:%M:%S")
                elif uiType == DataType.NONE:
                    ret = str_
                else:
                    ret = GXDLMSConverter.change_type(str_, uiType)
                self.get_next()
            return ret
        return default_value

    readElementContentAsObject = _deprecated_method(
        read_element_content_as_object,
        "readElementContentAsObject",
        "read_element_content_as_object",
    )

    @_canonical_api(
        "readElementContentAsString",
        "read_element_content_as_string",
        "instance",
        {"defaultValue": "default_value"},
        "method",
    )
    def read_element_content_as_string(self, name, default_value=None):
        """Execute the read element content as string operation using the supplied protocol state."""
        if name == self.current_element.tag:
            str_ = self.current_element.text
            self.get_next()
            return str_
        return default_value

    readElementContentAsString = _deprecated_method(
        read_element_content_as_string,
        "readElementContentAsString",
        "read_element_content_as_string",
    )

    @_canonical_api(
        "readElementContentAsDateTime",
        "read_element_content_as_date_time",
        "instance",
        {},
        "method",
    )
    def read_element_content_as_date_time(self, name):
        """Execute the read element content as date time operation using the supplied protocol state."""
        if name == self.current_element.tag:
            str_ = self.current_element.text
            self.get_next()
            if str_:
                return GXDateTime(str_, "%m/%d/%Y %H:%M:%S")
        return None

    readElementContentAsDateTime = _deprecated_method(
        read_element_content_as_date_time,
        "readElementContentAsDateTime",
        "read_element_content_as_date_time",
    )

    @_canonical_api(
        "readElementContentAsDate",
        "read_element_content_as_date",
        "instance",
        {},
        "method",
    )
    def read_element_content_as_date(self, name):
        """Execute the read element content as date operation using the supplied protocol state."""
        if name == self.current_element.tag:
            str_ = self.current_element.text
            self.get_next()
            if str_:
                return GXDate(str_, "%m/%d/%Y")
        return None

    readElementContentAsDate = _deprecated_method(
        read_element_content_as_date,
        "readElementContentAsDate",
        "read_element_content_as_date",
    )

    @_canonical_api(
        "readElementContentAsTime",
        "read_element_content_as_time",
        "instance",
        {},
        "method",
    )
    def read_element_content_as_time(self, name):
        """Execute the read element content as time operation using the supplied protocol state."""
        if name == self.current_element.tag:
            str_ = self.current_element.text
            self.get_next()
            if str_:
                return GXTime(str_, "%H:%M:%S")
        return None

    readElementContentAsTime = _deprecated_method(
        read_element_content_as_time,
        "readElementContentAsTime",
        "read_element_content_as_time",
    )

    current_element, currentElement = _migrated_attribute(
        "currentElement", "current_element"
    )
