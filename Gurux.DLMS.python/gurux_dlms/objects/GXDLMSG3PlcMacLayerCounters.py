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
"""Public protocol APIs for GXDLMSG3PlcMacLayerCounters; obsolete spellings remain compatible."""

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
class GXDLMSG3PlcMacLayerCounters(GXDLMSObject, IGXDLMSBase):
    """
    Online help:
    http://www.gurux.fi/Gurux.DLMS.Objects.GXDLMSData
    """

    def __init__(self, ln="0.0.29.0.0.255", sn=0):
        """
        Constructor.

        ln : Logical Name of the object.
        sn : Short Name of the object.
        """
        GXDLMSObject.__init__(self, ObjectType.G3_PLC_MAC_LAYER_COUNTERS, ln, sn)
        self.version = 1
        self.tx_data_packet_count = 0
        self.rx_data_packet_count = 0
        self.tx_cmd_packet_count = 0
        self.rx_cmd_packet_count = 0
        self.csma_fail_count = 0
        self.csma_no_ack_count = 0
        self.bad_crc_count = 0
        self.tx_data_broadcast_count = 0
        self.rx_data_broadcast_count = 0

    @_canonical_api("getValues", "get_values", "instance", {}, "method")
    def get_values(self):
        """Return native COSEM attribute values in protocol index order."""
        return [
            self.logical_name,
            self.tx_data_packet_count,
            self.rx_data_packet_count,
            self.tx_cmd_packet_count,
            self.rx_cmd_packet_count,
            self.csma_fail_count,
            self.csma_no_ack_count,
            self.bad_crc_count,
            self.tx_data_broadcast_count,
            self.rx_data_broadcast_count,
        ]

    getValues = _deprecated_method(get_values, "getValues", "get_values")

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
        # LN is static and read only once.
        if all_ or not self.logical_name:
            attributes.append(1)
        if all or self.can_read(2):
            attributes.append(2)
        if all or self.can_read(3):
            attributes.append(3)
        if all or self.can_read(4):
            attributes.append(4)
        if all or self.can_read(5):
            attributes.append(5)
        if all or self.can_read(6):
            attributes.append(6)
        if all or self.can_read(7):
            attributes.append(7)
        if all or self.can_read(8):
            attributes.append(8)
        if all or self.can_read(9):
            attributes.append(9)
        if all or self.can_read(10):
            attributes.append(10)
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
        return 10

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
            _GXLocalizer.gettext("Tx data packet count"),
            _GXLocalizer.gettext("Rx data packet count"),
            _GXLocalizer.gettext("Tx cmd packet count"),
            _GXLocalizer.gettext("Rx cmd packet count"),
            _GXLocalizer.gettext("CSMAFail count"),
            _GXLocalizer.gettext("CSMANo ack count"),
            _GXLocalizer.gettext("Bad crc count"),
            _GXLocalizer.gettext("Tx data broadcast count"),
            _GXLocalizer.gettext("Rx data broadcast count"),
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
        if index in range(2, 11):
            # pylint: disable=super-with-arguments
            return DataType.UINT32
        raise ValueError("getDataType failed. Invalid attribute index.")

    getDataType = _deprecated_method(get_data_type, "getDataType", "get_data_type")

    #
    # Returns value of given attribute.
    #
    @_canonical_api("getValue", "get_value", "instance", {}, "method")
    def get_value(self, settings, e):
        """Read the requested COSEM attribute and report invalid access in the event."""
        if e.index == 1:
            ret = _GXCommon.logical_name_to_bytes(self.logical_name)
        elif e.index == 2:
            ret = self.tx_data_packet_count
        elif e.index == 3:
            ret = self.rx_data_packet_count
        elif e.index == 4:
            ret = self.tx_cmd_packet_count
        elif e.index == 5:
            ret = self.rx_cmd_packet_count
        elif e.index == 6:
            ret = self.csma_fail_count
        elif e.index == 7:
            ret = self.csma_no_ack_count
        elif e.index == 8:
            ret = self.bad_crc_count
        elif e.index == 9:
            ret = self.tx_data_broadcast_count
        elif e.index == 10:
            ret = self.rx_data_broadcast_count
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
            self.tx_data_packet_count = int(e.value)
        elif e.index == 3:
            self.rx_data_packet_count = int(e.value)
        elif e.index == 4:
            self.tx_cmd_packet_count = int(e.value)
        elif e.index == 5:
            self.rx_cmd_packet_count = int(e.value)
        elif e.index == 6:
            self.csma_fail_count = int(e.value)
        elif e.index == 7:
            self.csma_no_ack_count = int(e.value)
        elif e.index == 8:
            self.bad_crc_count = int(e.value)
        elif e.index == 9:
            self.tx_data_broadcast_count = int(e.value)
        elif e.index == 10:
            self.rx_data_broadcast_count = int(e.value)
        else:
            e.error = ErrorCode.READ_WRITE_DENIED

    setValue = _deprecated_method(set_value, "setValue", "set_value")

    def load(self, reader):
        """Restore COSEM attributes from the supplied Gurux XML reader."""
        self.tx_data_packet_count = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("TxDataPacketCount")
        self.rx_data_packet_count = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("RxDataPacketCount")
        self.tx_cmd_packet_count = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("TxCmdPacketCount")
        self.rx_cmd_packet_count = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("RxCmdPacketCount")
        self.csma_fail_count = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("CSMAFailCount")
        self.csma_no_ack_count = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("CSMANoAckCount")
        self.bad_crc_count = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("BadCrcCount")
        self.tx_data_broadcast_count = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("TxDataBroadcastCount")
        self.rx_data_broadcast_count = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("RxDataBroadcastCount")

    def save(self, writer):
        """Write the current COSEM attributes to the supplied Gurux XML writer."""
        _api_value(writer, "write_element_string", "writeElementString")(
            "TxDataPacketCount", self.tx_data_packet_count
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "RxDataPacketCount", self.rx_data_packet_count
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "TxCmdPacketCount", self.tx_cmd_packet_count
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "RxCmdPacketCount", self.rx_cmd_packet_count
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "CSMAFailCount", self.csma_fail_count
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "CSMANoAckCount", self.csma_no_ack_count
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "BadCrcCount", self.bad_crc_count
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "TxDataBroadcastCount", self.tx_data_broadcast_count
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "RxDataBroadcastCount", self.rx_data_broadcast_count
        )

    bad_crc_count, badCrcCount = _migrated_attribute("badCrcCount", "bad_crc_count")
    csma_fail_count, csmaFailCount = _migrated_attribute(
        "csmaFailCount", "csma_fail_count"
    )
    csma_no_ack_count, csmaNoAckCount = _migrated_attribute(
        "csmaNoAckCount", "csma_no_ack_count"
    )
    logical_name, logicalName = _migrated_attribute("logicalName", "logical_name")
    rx_cmd_packet_count, rxCmdPacketCount = _migrated_attribute(
        "rxCmdPacketCount", "rx_cmd_packet_count"
    )
    rx_data_broadcast_count, rxDataBroadcastCount = _migrated_attribute(
        "rxDataBroadcastCount", "rx_data_broadcast_count"
    )
    rx_data_packet_count, rxDataPacketCount = _migrated_attribute(
        "rxDataPacketCount", "rx_data_packet_count"
    )
    tx_cmd_packet_count, txCmdPacketCount = _migrated_attribute(
        "txCmdPacketCount", "tx_cmd_packet_count"
    )
    tx_data_broadcast_count, txDataBroadcastCount = _migrated_attribute(
        "txDataBroadcastCount", "tx_data_broadcast_count"
    )
    tx_data_packet_count, txDataPacketCount = _migrated_attribute(
        "txDataPacketCount", "tx_data_packet_count"
    )
