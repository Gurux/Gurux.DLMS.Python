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
"""Public protocol APIs for GXDLMSGprsSetup; obsolete spellings remain compatible."""

from .._api_migration import (
    _api_slot,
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
from .GXDLMSQualityOfService import GXDLMSQualityOfService
from ..internal._GXLocalizer import _GXLocalizer


# pylint: disable=too-many-instance-attributes
class GXDLMSGprsSetup(GXDLMSObject, IGXDLMSBase):
    """
    Online help:
    http://www.gurux.fi/Gurux.DLMS.Objects.GXDLMSGprsSetup
    """

    def __init__(self, ln="0.0.25.4.0.255", sn=0):
        """
        Constructor.

        ln : Logical Name of the object.
        sn : Short Name of the object.
        """
        GXDLMSObject.__init__(self, ObjectType.GPRS_SETUP, ln, sn)
        self.apn = ""
        self.pin_code = 0
        self.default_quality_of_service = GXDLMSQualityOfService()
        self.requested_quality_of_service = GXDLMSQualityOfService()

    @_canonical_api("getValues", "get_values", "instance", {}, "method")
    def get_values(self):
        """Return native COSEM attribute values in protocol index order."""
        return [
            self.logical_name,
            self.apn,
            self.pin_code,
            self.default_quality_of_service,
            self.requested_quality_of_service,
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
        #  APN
        if all_ or not self.is_read(2):
            attributes.append(2)
        #  PINCode
        if all_ or not self.is_read(3):
            attributes.append(3)
        #  DefaultQualityOfService + RequestedQualityOfService
        if all_ or not self.is_read(4):
            attributes.append(4)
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
        return 4

    getAttributeCount = _deprecated_method(
        get_attribute_count, "getAttributeCount", "get_attribute_count"
    )

    #
    # Returns amount of methods.
    #
    @_canonical_api("getMethodCount", "get_method_count", "instance", {}, "method")
    def get_method_count(self):
        """Return the number of methods supported by this object version."""
        return 0

    getMethodCount = _deprecated_method(
        get_method_count, "getMethodCount", "get_method_count"
    )

    @_canonical_api("getNames", "get_names", "instance", {}, "method")
    def get_names(self):
        """Return display labels in COSEM attribute-index order."""
        return (
            _GXLocalizer.gettext("Logical name"),
            _GXLocalizer.gettext("APN"),
            _GXLocalizer.gettext("PIN code"),
            _GXLocalizer.gettext(
                "Default quality of service and requested quality of service"
            ),
        )

    getNames = _deprecated_method(get_names, "getNames", "get_names")

    @_canonical_api("getDataType", "get_data_type", "instance", {}, "method")
    def get_data_type(self, index):
        """Return the DLMS wire type of the requested attribute or value."""
        if index == 1:
            ret = DataType.OCTET_STRING
        elif index == 2:
            ret = DataType.OCTET_STRING
        elif index == 3:
            ret = DataType.UINT16
        elif index == 4:
            ret = DataType.ARRAY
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
        if e.index == 1:
            ret = _GXCommon.logical_name_to_bytes(self.logical_name)
        elif e.index == 2:
            if not self.apn:
                ret = None
            else:
                ret = self.apn.encode()
        elif e.index == 3:
            ret = self.pin_code
        elif e.index == 4:
            data = GXByteBuffer()
            _api_value(data, "set_uint8", "setUInt8")(DataType.STRUCTURE)
            _api_value(data, "set_uint8", "setUInt8")(2)
            _api_value(data, "set_uint8", "setUInt8")(DataType.STRUCTURE)
            _api_value(data, "set_uint8", "setUInt8")(5)
            _GXCommon.set_data(
                settings,
                data,
                DataType.UINT8,
                self.default_quality_of_service.precedence,
            )
            _GXCommon.set_data(
                settings, data, DataType.UINT8, self.default_quality_of_service.delay
            )
            _GXCommon.set_data(
                settings,
                data,
                DataType.UINT8,
                self.default_quality_of_service.reliability,
            )
            _GXCommon.set_data(
                settings,
                data,
                DataType.UINT8,
                _api_value(
                    self.default_quality_of_service, "peak_throughput", "peakThroughput"
                ),
            )
            _GXCommon.set_data(
                settings,
                data,
                DataType.UINT8,
                _api_value(
                    self.default_quality_of_service, "mean_throughput", "meanThroughput"
                ),
            )
            _api_value(data, "set_uint8", "setUInt8")(DataType.STRUCTURE)
            _api_value(data, "set_uint8", "setUInt8")(5)
            _GXCommon.set_data(
                settings,
                data,
                DataType.UINT8,
                self.requested_quality_of_service.precedence,
            )
            _GXCommon.set_data(
                settings, data, DataType.UINT8, self.requested_quality_of_service.delay
            )
            _GXCommon.set_data(
                settings,
                data,
                DataType.UINT8,
                self.requested_quality_of_service.reliability,
            )
            _GXCommon.set_data(
                settings,
                data,
                DataType.UINT8,
                _api_value(
                    self.requested_quality_of_service,
                    "peak_throughput",
                    "peakThroughput",
                ),
            )
            _GXCommon.set_data(
                settings,
                data,
                DataType.UINT8,
                _api_value(
                    self.requested_quality_of_service,
                    "mean_throughput",
                    "meanThroughput",
                ),
            )
            ret = data.array()
        else:
            ret = None
            e.error = ErrorCode.READ_WRITE_DENIED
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
            if isinstance(e.value, str):
                self.apn = e.value
            else:
                self.apn = _GXCommon.change_type(settings, e.value, DataType.STRING)
        elif e.index == 3:
            self.pin_code = e.value
        elif e.index == 4:
            arr = (e.value)[0]
            self.default_quality_of_service.precedence = arr[0]
            self.default_quality_of_service.delay = arr[1]
            self.default_quality_of_service.reliability = arr[2]
            _api_slot(
                self.default_quality_of_service, "peak_throughput", "peakThroughput"
            ).value = arr[3]
            _api_slot(
                self.default_quality_of_service, "mean_throughput", "meanThroughput"
            ).value = arr[4]
            arr = (e.value)[1]
            self.requested_quality_of_service.precedence = arr[0]
            self.requested_quality_of_service.delay = arr[1]
            self.requested_quality_of_service.reliability = arr[2]
            _api_slot(
                self.requested_quality_of_service, "peak_throughput", "peakThroughput"
            ).value = arr[3]
            _api_slot(
                self.requested_quality_of_service, "mean_throughput", "meanThroughput"
            ).value = arr[4]
        else:
            e.error = ErrorCode.READ_WRITE_DENIED

    setValue = _deprecated_method(set_value, "setValue", "set_value")

    def load(self, reader):
        """Restore COSEM attributes from the supplied Gurux XML reader."""
        self.apn = _api_value(
            reader, "read_element_content_as_string", "readElementContentAsString"
        )("APN")
        self.pin_code = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("PINCode")
        if _api_value(reader, "is_start_element", "isStartElement")(
            "DefaultQualityOfService", True
        ):
            self.default_quality_of_service.precedence = _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )("Precedence")
            self.default_quality_of_service.delay = _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )("Delay")
            self.default_quality_of_service.reliability = _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )("Reliability")
            _api_slot(
                self.default_quality_of_service, "peak_throughput", "peakThroughput"
            ).value = _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )(
                "PeakThroughput"
            )
            _api_slot(
                self.default_quality_of_service, "mean_throughput", "meanThroughput"
            ).value = _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )(
                "MeanThroughput"
            )
            _api_value(reader, "read_end_element", "readEndElement")(
                "DefaultQualityOfService"
            )
        if _api_value(reader, "is_start_element", "isStartElement")(
            "RequestedQualityOfService", True
        ):
            self.requested_quality_of_service.precedence = _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )("Precedence")
            self.requested_quality_of_service.delay = _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )("Delay")
            self.requested_quality_of_service.reliability = _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )("Reliability")
            _api_slot(
                self.requested_quality_of_service, "peak_throughput", "peakThroughput"
            ).value = _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )(
                "PeakThroughput"
            )
            _api_slot(
                self.requested_quality_of_service, "mean_throughput", "meanThroughput"
            ).value = _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )(
                "MeanThroughput"
            )
            _api_value(reader, "read_end_element", "readEndElement")(
                "DefaultQualityOfService"
            )

    def save(self, writer):
        """Write the current COSEM attributes to the supplied Gurux XML writer."""
        _api_value(writer, "write_element_string", "writeElementString")(
            "APN", self.apn
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "PINCode", self.pin_code
        )
        if self.default_quality_of_service:
            _api_value(writer, "write_start_element", "writeStartElement")(
                "DefaultQualityOfService"
            )
            _api_value(writer, "write_element_string", "writeElementString")(
                "Precedence", self.default_quality_of_service.precedence
            )
            _api_value(writer, "write_element_string", "writeElementString")(
                "Delay", self.default_quality_of_service.delay
            )
            _api_value(writer, "write_element_string", "writeElementString")(
                "Reliability", self.default_quality_of_service.reliability
            )
            _api_value(writer, "write_element_string", "writeElementString")(
                "PeakThroughput",
                _api_value(
                    self.default_quality_of_service, "peak_throughput", "peakThroughput"
                ),
            )
            _api_value(writer, "write_element_string", "writeElementString")(
                "MeanThroughput",
                _api_value(
                    self.default_quality_of_service, "mean_throughput", "meanThroughput"
                ),
            )
            _api_value(writer, "write_end_element", "writeEndElement")()
        if self.requested_quality_of_service:
            _api_value(writer, "write_start_element", "writeStartElement")(
                "RequestedQualityOfService"
            )
            _api_value(writer, "write_element_string", "writeElementString")(
                "Precedence", self.requested_quality_of_service.precedence
            )
            _api_value(writer, "write_element_string", "writeElementString")(
                "Delay", self.requested_quality_of_service.delay
            )
            _api_value(writer, "write_element_string", "writeElementString")(
                "Reliability", self.requested_quality_of_service.reliability
            )
            _api_value(writer, "write_element_string", "writeElementString")(
                "PeakThroughput",
                _api_value(
                    self.requested_quality_of_service,
                    "peak_throughput",
                    "peakThroughput",
                ),
            )
            _api_value(writer, "write_element_string", "writeElementString")(
                "MeanThroughput",
                _api_value(
                    self.requested_quality_of_service,
                    "mean_throughput",
                    "meanThroughput",
                ),
            )
            _api_value(writer, "write_end_element", "writeEndElement")()

    default_quality_of_service, defaultQualityOfService = _migrated_attribute(
        "defaultQualityOfService", "default_quality_of_service"
    )
    logical_name, logicalName = _migrated_attribute("logicalName", "logical_name")
    pin_code, pinCode = _migrated_attribute("pinCode", "pin_code")
    requested_quality_of_service, requestedQualityOfService = _migrated_attribute(
        "requestedQualityOfService", "requested_quality_of_service"
    )
