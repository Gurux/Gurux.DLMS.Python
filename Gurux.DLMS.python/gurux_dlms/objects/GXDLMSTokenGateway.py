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
"""Public protocol APIs for GXDLMSTokenGateway; obsolete spellings remain compatible."""

from .._api_migration import (
    _api_value,
    _canonical_api,
    _deprecated_method,
    _migrated_attribute,
)

from .GXDLMSObject import GXDLMSObject
from .IGXDLMSBase import IGXDLMSBase
from ..enums import ErrorCode
from ..internal._GXCommon import _GXCommon
from ..GXByteBuffer import GXByteBuffer
from ..enums import ObjectType, DataType
from .enums import TokenDelivery, TokenStatusCode
from ..internal._GXLocalizer import _GXLocalizer


# pylint: disable=too-many-instance-attributes
class GXDLMSTokenGateway(GXDLMSObject, IGXDLMSBase):
    """
    Online help:
    http://www.gurux.fi/Gurux.DLMS.Objects.GXDLMSTokenGateway
    """

    def __init__(self, ln="0.0.19.40.0.255", sn=0):
        """
        Constructor.

        ln : Logical Name of the object.
        sn : Short Name of the object.
        """
        super(GXDLMSTokenGateway, self).__init__(ObjectType.TOKEN_GATEWAY, ln, sn)
        # Descriptions.
        self.descriptions = []
        # Token Delivery method.
        self.delivery_method = TokenDelivery.LOCAL
        # Token status code.
        self.status_code = TokenStatusCode.FORMAT_OK
        # Token.
        self.token = []
        # Time.
        self.time = None
        # Token data value.
        self.data_value = None

    @_canonical_api("getValues", "get_values", "instance", {}, "method")
    def get_values(self):
        """Return native COSEM attribute values in protocol index order."""
        return [
            self.logical_name,
            self.token,
            self.time,
            self.descriptions,
            self.delivery_method,
            [self.status_code, self.data_value],
        ]

    getValues = _deprecated_method(get_values, "getValues", "get_values")

    #
    # Returns collection of attributes to read.  If attribute is static
    #      and
    # already read or device is returned HW error it is not returned.
    #
    @_canonical_api(
        "getAttributeIndexToRead",
        "get_attribute_index_to_read",
        "instance",
        {},
        "method",
    )
    def get_attribute_index_to_read(self, all_):
        """Select readable attributes using the access flags and prior read state."""
        attributes = []
        #  LN is static and read only once.
        if all_ or not self.logical_name:
            attributes.append(1)
        #  Token
        if all_ or self.can_read(2):
            attributes.append(2)
        #  Time
        if all_ or self.can_read(3):
            attributes.append(3)
        #  Description
        if all_ or self.can_read(4):
            attributes.append(4)
        #  DeliveryMethod
        if all_ or self.can_read(5):
            attributes.append(5)
        #  Status
        if all_ or self.can_read(6):
            attributes.append(6)
        return attributes

    getAttributeIndexToRead = _deprecated_method(
        get_attribute_index_to_read,
        "getAttributeIndexToRead",
        "get_attribute_index_to_read",
    )

    #
    # Returns amount of attributes.
    #
    @_canonical_api(
        "getAttributeCount", "get_attribute_count", "instance", {}, "method"
    )
    def get_attribute_count(self):
        """Return the number of attributes supported by this object version."""
        return 6

    getAttributeCount = _deprecated_method(
        get_attribute_count, "getAttributeCount", "get_attribute_count"
    )

    #
    # Returns amount of methods.
    #
    @_canonical_api("getMethodCount", "get_method_count", "instance", {}, "method")
    def get_method_count(self):
        """Return the number of methods supported by this object version."""
        return 1

    getMethodCount = _deprecated_method(
        get_method_count, "getMethodCount", "get_method_count"
    )

    @_canonical_api("getNames", "get_names", "instance", {}, "method")
    def get_names(self):
        """Return display labels in COSEM attribute-index order."""
        return (
            _GXLocalizer.gettext("Logical name"),
            _GXLocalizer.gettext("Token"),
            _GXLocalizer.gettext("Time"),
            _GXLocalizer.gettext("Description"),
            _GXLocalizer.gettext("Delivery method"),
            _GXLocalizer.gettext("Status"),
        )

    getNames = _deprecated_method(get_names, "getNames", "get_names")

    @_canonical_api("getMethodNames", "get_method_names", "instance", {}, "method")
    def get_method_names(self):
        """Return display labels in COSEM method-index order."""
        return (_GXLocalizer.gettext("Enter"),)

    getMethodNames = _deprecated_method(
        get_method_names, "getMethodNames", "get_method_names"
    )

    @_canonical_api("getDataType", "get_data_type", "instance", {}, "method")
    def get_data_type(self, index):
        """Return the DLMS wire type of the requested attribute or value."""
        if index == 1:
            ret = DataType.OCTET_STRING
        elif index == 2:
            ret = DataType.OCTET_STRING
        elif index == 3:
            ret = DataType.OCTET_STRING
        elif index == 4:
            ret = DataType.ARRAY
        elif index == 5:
            ret = DataType.ENUM
        elif index == 6:
            ret = DataType.STRUCTURE
        else:
            raise ValueError("getDataType failed. Invalid attribute index.")
        return ret

    getDataType = _deprecated_method(get_data_type, "getDataType", "get_data_type")

    #
    # Returns value of given attribute.
    #
    @_canonical_api("getValue", "get_value", "instance", {}, "method")
    def get_value(self, settings, e):
        # pylint: disable=bad-option-value,redefined-variable-type
        """Read the requested COSEM attribute and report invalid access in the event."""
        bb = None
        if e.index == 1:
            ret = _GXCommon.logical_name_to_bytes(self.logical_name)
        elif e.index == 2:
            ret = self.token
        elif e.index == 3:
            ret = self.time
        elif e.index == 4:
            bb = GXByteBuffer()
            _api_value(bb, "set_uint8", "setUInt8")(DataType.ARRAY)
            if not self.descriptions:
                _api_value(bb, "set_uint8", "setUInt8")(0)
            else:
                _api_value(bb, "set_uint8", "setUInt8")(len(self.descriptions))
                for it in self.descriptions:
                    _api_value(bb, "set_uint8", "setUInt8")(DataType.OCTET_STRING)
                    _api_value(bb, "set_uint8", "setUInt8")(int(len(it)))
                    bb.set(it)
            ret = bb
        elif e.index == 5:
            ret = self.delivery_method
        elif e.index == 6:
            bb = GXByteBuffer()
            _api_value(bb, "set_uint8", "setUInt8")(DataType.STRUCTURE)
            _api_value(bb, "set_uint8", "setUInt8")(2)
            _GXCommon.set_data(settings, bb, DataType.ENUM, self.status_code)
            _GXCommon.set_data(settings, bb, DataType.BITSTRING, self.data_value)
            ret = bb
        else:
            e.error = ErrorCode.READ_WRITE_DENIED
            return None
        return ret

    getValue = _deprecated_method(get_value, "getValue", "get_value")

    #
    # Set value of given attribute.
    #
    @_canonical_api("setValue", "set_value", "instance", {}, "method")
    def set_value(self, settings, e):
        """Assign a decoded COSEM attribute and report invalid access in the event."""
        if e.index == 1:
            self.logical_name = _GXCommon.to_logical_name(e.value)
        elif e.index == 2:
            self.token = e.value
        elif e.index == 3:
            self.time = _GXCommon.change_type(settings, e.value, DataType.DATETIME)
        elif e.index == 4:
            self.descriptions = []
            if e.value:
                for it in e.value:
                    self.descriptions.append(it)
        elif e.index == 5:
            self.delivery_method = e.value
        elif e.index == 6:
            self.status_code = e.value[0]
            self.data_value = str(e.value[1])
        else:
            e.error = ErrorCode.READ_WRITE_DENIED

    setValue = _deprecated_method(set_value, "setValue", "set_value")

    def load(self, reader):
        """Restore COSEM attributes from the supplied Gurux XML reader."""
        self.token = GXByteBuffer.hex_to_bytes(
            _api_value(
                reader, "read_element_content_as_string", "readElementContentAsString"
            )("Token")
        )
        self.time = _api_value(
            reader, "read_element_content_as_date_time", "readElementContentAsDateTime"
        )("Time")
        self.descriptions = []
        if _api_value(reader, "is_start_element", "isStartElement")(
            "Descriptions", True
        ):
            while _api_value(reader, "is_start_element", "isStartElement")(
                "Item", True
            ):
                self.descriptions.append(
                    _api_value(
                        reader,
                        "read_element_content_as_string",
                        "readElementContentAsString",
                    )("Name")
                )
            _api_value(reader, "read_end_element", "readEndElement")("Descriptions")
        self.delivery_method = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("DeliveryMethod")
        self.status_code = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("Status")
        self.data_value = _api_value(
            reader, "read_element_content_as_string", "readElementContentAsString"
        )("Data")

    def save(self, writer):
        """Write the current COSEM attributes to the supplied Gurux XML writer."""
        _api_value(writer, "write_element_string", "writeElementString")(
            "Token", GXByteBuffer.hex(self.token, False)
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "Time", self.time
        )
        if self.descriptions:
            _api_value(writer, "write_start_element", "writeStartElement")(
                "Descriptions"
            )
            for it in self.descriptions:
                _api_value(writer, "write_start_element", "writeStartElement")("Item")
                _api_value(writer, "write_element_string", "writeElementString")(
                    "Name", it
                )
                _api_value(writer, "write_end_element", "writeEndElement")()
            _api_value(writer, "write_end_element", "writeEndElement")()
        _api_value(writer, "write_element_string", "writeElementString")(
            "DeliveryMethod", int(self.delivery_method)
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "Status", int(self.status_code)
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "Data", self.data_value
        )

    data_value, dataValue = _migrated_attribute("dataValue", "data_value")
    delivery_method, deliveryMethod = _migrated_attribute(
        "deliveryMethod", "delivery_method"
    )
    logical_name, logicalName = _migrated_attribute("logicalName", "logical_name")
    status_code, statusCode = _migrated_attribute("statusCode", "status_code")
