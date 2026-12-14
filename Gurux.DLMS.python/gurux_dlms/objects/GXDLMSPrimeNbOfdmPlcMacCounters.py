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
"""Public protocol APIs for GXDLMSPrimeNbOfdmPlcMacCounters; obsolete spellings remain compatible."""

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
class GXDLMSPrimeNbOfdmPlcMacCounters(GXDLMSObject, IGXDLMSBase):
    """
    Online help:
    http://www.gurux.fi/Gurux.DLMS.Objects.GXDLMSPrimeNbOfdmPlcMacCounters
    """

    def __init__(self, ln="0.0.28.4.0.255", sn=0):
        """
        Constructor.

        ln : Logical Name of the object.
        sn : Short Name of the object.
        """
        GXDLMSObject.__init__(self, ObjectType.PRIME_NB_OFDM_PLC_MAC_COUNTERS, ln, sn)
        # Count of successfully transmitted MSDUs.
        self.tx_data_pkt_count = 0
        # Count of successfully received MSDUs whose destination address
        # was this node.
        self.rx_data_pkt_count = 0
        # Count of successfully transmitted MAC control packets.
        self.tx_ctrl_pkt_count = 0
        # Count of successfully received MAC control packets whose
        # destination was this node.
        self.rx_ctrl_pkt_count = 0
        # Count of failed CSMA transmit attempts.
        self.csma_fail_count = 0
        # Count of number of times this node has to back off SCP
        # transmission due to channel busy state.
        self.csma_ch_busy_count = 0

    @_canonical_api("getValues", "get_values", "instance", {}, "method")
    def get_values(self):
        """Return native COSEM attribute values in protocol index order."""
        return [
            self.logical_name,
            self.tx_data_pkt_count,
            self.rx_data_pkt_count,
            self.tx_ctrl_pkt_count,
            self.rx_ctrl_pkt_count,
            self.csma_fail_count,
            self.csma_ch_busy_count,
        ]

    getValues = _deprecated_method(get_values, "getValues", "get_values")

    def reset(self, client):
        """Reset all counters."""
        return client.method(self, 1, 0, DataType.INT8)

    def invoke(self, settings, e):
        #  Resets the value to the default value.
        #  The default value is an instance specific constant.
        """Dispatch a COSEM method request and record unsupported access on the event."""
        if e.index == 1:
            self.tx_data_pkt_count = self.rx_data_pkt_count = self.tx_ctrl_pkt_count = (
                self.rx_ctrl_pkt_count
            ) = self.csma_fail_count = self.csma_ch_busy_count = 0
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
        #  TxDataPktCount
        if all_ or self.can_read(2):
            attributes.append(2)
        #  RxDataPktCount
        if all_ or self.can_read(3):
            attributes.append(3)
        #  TxCtrlPktCount
        if all_ or self.can_read(4):
            attributes.append(4)
        #  RxCtrlPktCount
        if all_ or self.can_read(5):
            attributes.append(5)
        #  CsmaFailCount
        if all_ or self.can_read(6):
            attributes.append(6)
        #  CsmaChBusyCount
        if all_ or self.can_read(7):
            attributes.append(7)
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
        return 7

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
            _GXLocalizer.gettext("Tx data pkt count"),
            _GXLocalizer.gettext("Rx data pkt count"),
            _GXLocalizer.gettext("Tx ctrl pkt count"),
            _GXLocalizer.gettext("Rx ctrl pkt count"),
            _GXLocalizer.gettext("Csma fail count"),
            _GXLocalizer.gettext("Csma ch busy count"),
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
        if index in (2, 3, 4, 5, 6, 7):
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
            ret = self.tx_data_pkt_count
        elif e.index == 3:
            ret = self.rx_data_pkt_count
        elif e.index == 4:
            ret = self.tx_ctrl_pkt_count
        elif e.index == 5:
            ret = self.rx_ctrl_pkt_count
        elif e.index == 6:
            ret = self.csma_fail_count
        elif e.index == 7:
            ret = self.csma_ch_busy_count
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
            self.tx_data_pkt_count = e.value
        elif e.index == 3:
            self.rx_data_pkt_count = e.value
        elif e.index == 4:
            self.tx_ctrl_pkt_count = e.value
        elif e.index == 5:
            self.rx_ctrl_pkt_count = e.value
        elif e.index == 6:
            self.csma_fail_count = e.value
        elif e.index == 7:
            self.csma_ch_busy_count = e.value
        else:
            e.error = ErrorCode.READ_WRITE_DENIED

    setValue = _deprecated_method(set_value, "setValue", "set_value")

    def load(self, reader):
        """Restore COSEM attributes from the supplied Gurux XML reader."""
        self.tx_data_pkt_count = _api_value(
            reader, "read_element_content_as_long", "readElementContentAsLong"
        )("TxDataPktCount")
        self.rx_data_pkt_count = _api_value(
            reader, "read_element_content_as_long", "readElementContentAsLong"
        )("RxDataPktCount")
        self.tx_ctrl_pkt_count = _api_value(
            reader, "read_element_content_as_long", "readElementContentAsLong"
        )("TxCtrlPktCount")
        self.rx_ctrl_pkt_count = _api_value(
            reader, "read_element_content_as_long", "readElementContentAsLong"
        )("RxCtrlPktCount")
        self.csma_fail_count = _api_value(
            reader, "read_element_content_as_long", "readElementContentAsLong"
        )("CsmaFailCount")
        self.csma_ch_busy_count = _api_value(
            reader, "read_element_content_as_long", "readElementContentAsLong"
        )("CsmaChBusyCount")

    def save(self, writer):
        """Write the current COSEM attributes to the supplied Gurux XML writer."""
        _api_value(writer, "write_element_string", "writeElementString")(
            "TxDataPktCount", self.tx_data_pkt_count
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "RxDataPktCount", self.rx_data_pkt_count
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "TxCtrlPktCount", self.tx_ctrl_pkt_count
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "RxCtrlPktCount", self.rx_ctrl_pkt_count
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "CsmaFailCount", self.csma_fail_count
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "CsmaChBusyCount", self.csma_ch_busy_count
        )

    csma_ch_busy_count, csmaChBusyCount = _migrated_attribute(
        "csmaChBusyCount", "csma_ch_busy_count"
    )
    csma_fail_count, csmaFailCount = _migrated_attribute(
        "csmaFailCount", "csma_fail_count"
    )
    logical_name, logicalName = _migrated_attribute("logicalName", "logical_name")
    rx_ctrl_pkt_count, rxCtrlPktCount = _migrated_attribute(
        "rxCtrlPktCount", "rx_ctrl_pkt_count"
    )
    rx_data_pkt_count, rxDataPktCount = _migrated_attribute(
        "rxDataPktCount", "rx_data_pkt_count"
    )
    tx_ctrl_pkt_count, txCtrlPktCount = _migrated_attribute(
        "txCtrlPktCount", "tx_ctrl_pkt_count"
    )
    tx_data_pkt_count, txDataPktCount = _migrated_attribute(
        "txDataPktCount", "tx_data_pkt_count"
    )
