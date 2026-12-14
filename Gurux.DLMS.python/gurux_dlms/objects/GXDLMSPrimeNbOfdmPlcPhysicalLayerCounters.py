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
"""Public protocol APIs for GXDLMSPrimeNbOfdmPlcPhysicalLayerCounters; obsolete spellings remain compatible."""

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
from ..enums import ObjectType, DataType
from ..internal._GXLocalizer import _GXLocalizer


# pylint: disable=too-many-instance-attributes
class GXDLMSPrimeNbOfdmPlcPhysicalLayerCounters(GXDLMSObject, IGXDLMSBase):
    """
    Online help:
    http://www.gurux.fi/Gurux.DLMS.Objects.GXDLMSPrimeNbOfdmPlcPhysicalLayerCounters
    """

    def __init__(self, ln="0.0.28.1.0.255", sn=0):
        """
        Constructor.

        ln : Logical Name of the object.
        sn : Short Name of the object.
        """
        GXDLMSObject.__init__(
            self, ObjectType.PRIME_NB_OFDM_PLC_PHYSICAL_LAYER_COUNTERS, ln, sn
        )
        # Number of bursts received on the physical layer for which the CRC was incorrect.
        self.crc_incorrect_count = 0
        # Number of bursts received on the physical layer for which the CRC
        # was
        # correct, but the Protocol field of PHY header had invalid value.
        self.crc_failed_count = 0

        # Number of times when PHY layer received new data to transmit.
        self.tx_drop_count = 0
        # Number of times when the PHY layer received new data on the
        # channel.
        self.rx_drop_count = 0

    @_canonical_api("getValues", "get_values", "instance", {}, "method")
    def get_values(self):
        """Return native COSEM attribute values in protocol index order."""
        return [
            self.logical_name,
            self.crc_incorrect_count,
            self.crc_failed_count,
            self.tx_drop_count,
            self.rx_drop_count,
        ]

    getValues = _deprecated_method(get_values, "getValues", "get_values")

    def reset(self, client):
        """Reset value."""
        return client.method(self, 1, 0, DataType.INT8)

    def invoke(self, settings, e):
        #  Resets the value to the default value.
        #  The default value is an instance specific constant.
        """Dispatch a COSEM method request and record unsupported access on the event."""
        if e.index == 1:
            self.crc_incorrect_count = self.crc_failed_count = self.tx_drop_count = (
                self.rx_drop_count
            ) = 0
        else:
            e.error = ErrorCode.READ_WRITE_DENIED

    #
    # Returns collection of attributes to read.  If attribute is static and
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
        #  CrcIncorrectCount
        if all_ or self.can_read(2):
            attributes.append(2)
        #  CrcFailedCount
        if all_ or self.can_read(3):
            attributes.append(3)
        #  TxDropCount
        if all_ or self.can_read(4):
            attributes.append(4)
        #  RxDropCount
        if all_ or self.can_read(5):
            attributes.append(5)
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
        return 5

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
            _GXLocalizer.gettext("Crc incorrect count"),
            _GXLocalizer.gettext("Crc failed count"),
            _GXLocalizer.gettext("Tx drop count"),
            _GXLocalizer.gettext("Rx drop count"),
        )

    getNames = _deprecated_method(get_names, "getNames", "get_names")

    @_canonical_api("getMethodNames", "get_method_names", "instance", {}, "method")
    def get_method_names(self):
        """Return display labels in COSEM method-index order."""
        return (_GXLocalizer.gettext("Reset"),)

    getMethodNames = _deprecated_method(
        get_method_names, "getMethodNames", "get_method_names"
    )

    @_canonical_api("getDataType", "get_data_type", "instance", {}, "method")
    def get_data_type(self, index):
        """Return the DLMS wire type of the requested attribute or value."""
        if index == 1:
            return DataType.OCTET_STRING
        if index in (2, 3, 4, 5):
            return DataType.UINT16
        raise ValueError("getDataType failed. Invalid attribute index.")

    getDataType = _deprecated_method(get_data_type, "getDataType", "get_data_type")

    #
    # Returns value of given attribute.
    #
    @_canonical_api("getValue", "get_value", "instance", {}, "method")
    def get_value(self, settings, e):
        """Read the requested COSEM attribute and report invalid access in the event."""
        if e.index == 1:
            return _GXCommon.logical_name_to_bytes(self.logical_name)
        if e.index == 2:
            return self.crc_incorrect_count
        if e.index == 3:
            return self.crc_failed_count
        if e.index == 4:
            return self.tx_drop_count
        if e.index == 5:
            return self.rx_drop_count
        e.error = ErrorCode.READ_WRITE_DENIED
        return None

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
            self.crc_incorrect_count = e.value
        elif e.index == 3:
            self.crc_failed_count = e.value
        elif e.index == 4:
            self.tx_drop_count = e.value
        elif e.index == 5:
            self.rx_drop_count = e.value
        else:
            e.error = ErrorCode.READ_WRITE_DENIED

    setValue = _deprecated_method(set_value, "setValue", "set_value")

    def load(self, reader):
        """Restore COSEM attributes from the supplied Gurux XML reader."""
        self.crc_incorrect_count = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("CrcIncorrectCount")
        self.crc_failed_count = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("CrcFailedCount")
        self.tx_drop_count = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("TxDropCount")
        self.rx_drop_count = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("RxDropCount")

    def save(self, writer):
        """Write the current COSEM attributes to the supplied Gurux XML writer."""
        _api_value(writer, "write_element_string", "writeElementString")(
            "CrcIncorrectCount", self.crc_incorrect_count
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "CrcFailedCount", self.crc_failed_count
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "TxDropCount", self.tx_drop_count
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "RxDropCount", self.rx_drop_count
        )

    crc_failed_count, crcFailedCount = _migrated_attribute(
        "crcFailedCount", "crc_failed_count"
    )
    crc_incorrect_count, crcIncorrectCount = _migrated_attribute(
        "crcIncorrectCount", "crc_incorrect_count"
    )
    logical_name, logicalName = _migrated_attribute("logicalName", "logical_name")
    rx_drop_count, rxDropCount = _migrated_attribute("rxDropCount", "rx_drop_count")
    tx_drop_count, txDropCount = _migrated_attribute("txDropCount", "tx_drop_count")
