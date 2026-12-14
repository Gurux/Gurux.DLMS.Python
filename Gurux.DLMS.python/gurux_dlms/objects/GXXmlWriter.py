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
"""Public protocol APIs for GXXmlWriter; obsolete spellings remain compatible."""

from .._api_migration import (
    _api_value,
    _canonical_api,
    _deprecated_method,
    _migrated_attribute,
)

import xml.etree.cElementTree as ET

# pylint: disable=broad-except,no-name-in-module
from ..GXByteBuffer import GXByteBuffer
from ..GXDateTime import GXDateTime
from ..GXDLMSConverter import GXDLMSConverter
from ..internal._GXCommon import _GXCommon
from ..enums import DataType
from ..GXArray import GXArray
from ..GXStructure import GXStructure
from ..GXIntEnum import GXIntEnum
from ..GXIntFlag import GXIntFlag


###Python 2 requires this
# pylint: disable=bad-option-value,old-style-class
class GXXmlWriter:
    """
    Save COSEM object to the file.
    """

    def __init__(self):
        """
        Constructor.
        """
        self.objects = []
        self.skip_defaults = False

    @_canonical_api("getTarget", "get_target", "instance", {}, "method")
    def get_target(self):
        """Return the current target value."""
        return self.objects[len(self.objects) - 1]

    getTarget = _deprecated_method(get_target, "getTarget", "get_target")

    # pylint: disable=unused-argument
    @_canonical_api(
        "writeStartElement",
        "write_start_element",
        "instance",
        {
            "elementName": "element_name",
            "attributeName": "attribute_name",
            "newLine": "new_line",
        },
        "method",
    )
    def write_start_element(
        self, element_name, attribute_name=None, value=None, new_line=True
    ):
        """Execute the write start element operation using the supplied protocol state."""
        target = None
        if value:
            target = ET.SubElement(self.get_target(), element_name)
        else:
            target = ET.SubElement(self.get_target(), element_name)

        if attribute_name:
            target.set(attribute_name, value)
        self.objects.append(target)
        return target

    writeStartElement = _deprecated_method(
        write_start_element, "writeStartElement", "write_start_element"
    )

    @_canonical_api("writeEndElement", "write_end_element", "instance", {}, "method")
    def write_end_element(self):
        """Execute the write end element operation using the supplied protocol state."""
        self.objects.pop()

    writeEndElement = _deprecated_method(
        write_end_element, "writeEndElement", "write_end_element"
    )

    @_canonical_api(
        "writeElementString",
        "write_element_string",
        "instance",
        {"defaultValue": "default_value"},
        "method",
    )
    def write_element_string(self, name, value, default_value=None):
        """Execute the write element string operation using the supplied protocol state."""
        if isinstance(value, (GXIntEnum, GXIntFlag)):
            value = int(value)

        if not (value and self.skip_defaults) or value != default_value:
            if value is None:
                ET.SubElement(self.get_target(), name)
            elif isinstance(value, str):
                ET.SubElement(self.get_target(), name).text = value
            elif isinstance(value, GXDateTime):
                ET.SubElement(self.get_target(), name).text = _api_value(
                    value, "to_format_meter_string", "toFormatMeterString"
                )("%m/%d/%Y %H:%M:%S")
            elif isinstance(value, bool):
                if value:
                    ET.SubElement(self.get_target(), name).text = "1"
                else:
                    ET.SubElement(self.get_target(), name).text = "0"
            elif isinstance(value, int):
                ET.SubElement(self.get_target(), name).text = str(value)
            elif isinstance(value, (bytearray, bytes)):
                ET.SubElement(self.get_target(), name).text = GXByteBuffer.hex(value)
            elif isinstance(value, (float)):
                ET.SubElement(self.get_target(), name).text = str(value).replace(
                    ",", "."
                )

    writeElementString = _deprecated_method(
        write_element_string, "writeElementString", "write_element_string"
    )

    @_canonical_api("writeArray", "write_array", "instance", {}, "method")
    def write_array(self, data):
        """Execute the write array operation using the supplied protocol state."""
        if isinstance(data, (list)):
            arr = data
            for tmp in arr:
                if isinstance(tmp, bytearray):
                    self.write_element_object("Item", tmp)
                elif isinstance(tmp, (GXArray,)):
                    self.write_start_element(
                        "Item", "Type", str(int(DataType.ARRAY)), True
                    )
                    self.write_array(tmp)
                    self.write_end_element()
                elif isinstance(tmp, (GXStructure,)):
                    self.write_start_element(
                        "Item", "Type", str(int(DataType.STRUCTURE)), True
                    )
                    self.write_array(tmp)
                    self.write_end_element()
                else:
                    self.write_element_object("Item", tmp)

    writeArray = _deprecated_method(write_array, "writeArray", "write_array")

    #
    # Write object value to file.
    #
    # @param name
    # Object name.
    # @param value
    # Object value.
    #
    # pylint: disable=too-many-arguments
    @_canonical_api(
        "writeElementObject",
        "write_element_object",
        "instance",
        {"uiType": "ui_type"},
        "method",
    )
    def write_element_object(
        self, name, value, dt=DataType.NONE, ui_type=DataType.NONE
    ):
        """Write object value to file. Object name. Object value."""
        if isinstance(value, (GXIntEnum, GXIntFlag)):
            value = int(value)

        if value or not self.skip_defaults:
            if value is None:
                target = self.write_start_element(name)
                self.write_end_element()
                return
            if dt == DataType.OCTET_STRING:
                if ui_type == DataType.STRING:
                    value = str(value)
                elif ui_type == DataType.OCTET_STRING:
                    value = GXByteBuffer.hex(value)
            elif dt != DataType.NONE and not isinstance(value, (float, GXDateTime)):
                value = GXDLMSConverter.change_type(value, dt)

            if dt == DataType.NONE:
                dt = _GXCommon.get_dlms_data_type(value)

            target = self.write_start_element(name, "Type", str(int(dt)), False)
            if (
                ui_type != DataType.NONE
                and ui_type != dt
                and (ui_type != DataType.STRING or dt == DataType.OCTET_STRING)
            ):
                target.set("UIType", str(int(ui_type)))
            if dt in (DataType.ARRAY, DataType.STRUCTURE):
                self.write_array(value)
            else:
                if isinstance(value, (float)):
                    target.set("UIType", str(int(DataType.FLOAT64)))
                if isinstance(value, GXDateTime):
                    target.text = _api_value(
                        value, "to_format_meter_string", "toFormatMeterString"
                    )("%m/%d/%Y %H:%M:%S")
                elif isinstance(value, (bytearray, bytes)):
                    target.text = GXByteBuffer.hex(value)
                elif isinstance(value, bool):
                    if value:
                        target.text = "1"
                    else:
                        target.text = "0"
                else:
                    target.text = str(value)
            self.write_end_element()

    writeElementObject = _deprecated_method(
        write_element_object, "writeElementObject", "write_element_object"
    )

    skip_defaults, skipDefaults = _migrated_attribute("skipDefaults", "skip_defaults")
