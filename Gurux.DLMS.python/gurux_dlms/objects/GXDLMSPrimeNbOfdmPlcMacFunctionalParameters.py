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
"""Public protocol APIs for GXDLMSPrimeNbOfdmPlcMacFunctionalParameters; obsolete spellings remain compatible."""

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
from .enums.MacState import MacState
from ..internal._GXLocalizer import _GXLocalizer


# pylint: disable=too-many-instance-attributes
class GXDLMSPrimeNbOfdmPlcMacFunctionalParameters(GXDLMSObject, IGXDLMSBase):
    """
    Online help:
    http://www.gurux.fi/Gurux.DLMS.Objects.GXDLMSPrimeNbOfdmPlcMacFunctionalParameters
    """

    def __init__(self, ln="0.0.28.3.0.255", sn=0):
        """
        Constructor.

        ln : Logical Name of the object.
        sn : Short Name of the object.
        """
        GXDLMSObject.__init__(
            self, ObjectType.PRIME_NB_OFDM_PLC_MAC_FUNCTIONAL_PARAMETERS, ln, sn
        )
        # LNID allocated to this node at time of its registration.
        self.ln_id = 0
        # LSID allocated to this node at the time of its promotion.
        self.ls_id = 0
        # SID of the switch node through which this node is connected to the
        # subnetwork.
        self.s_id = 0
        # Subnetwork address to which this node is registered.
        self.sna = None
        # Present functional state of the node.
        self.state = MacState.DISCONNECTED
        # The SCP length, in symbols, in present frame.
        self.scp_length = 0
        # Level of this node in subnetwork hierarchy.
        self.node_hierarchy_level = 0
        # Number of beacon slots provisioned in present frame structure.
        self.beacon_slot_count = 0
        # Beacon slot in which this device's switch node transmits its
        # beacon.
        self.beacon_rx_slot = 0
        # Beacon slot in which this device transmits its beacon.
        self.beacon_tx_slot = 0
        # Number of frames between receptions of two successive beacons.
        self.beacon_rx_frequency = 0
        # Number of frames between transmissions of two successive beacons.
        self.beacon_tx_frequency = 0
        # This attribute defines the capabilities of the node.
        self.capabilities = 0

    @_canonical_api("getValues", "get_values", "instance", {}, "method")
    def get_values(self):
        """Return native COSEM attribute values in protocol index order."""
        return [
            self.logical_name,
            self.ln_id,
            self.ls_id,
            self.s_id,
            self.sna,
            self.state,
            self.scp_length,
            self.node_hierarchy_level,
            self.beacon_slot_count,
            self.beacon_rx_slot,
            self.beacon_tx_slot,
            self.beacon_rx_frequency,
            self.beacon_tx_frequency,
            self.capabilities,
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
        #  LN is static and read only once.
        if all_ or not self.logical_name:
            attributes.append(1)
        # LnId
        if all_ or self.can_read(2):
            attributes.append(2)
        # LsId
        if all_ or self.can_read(3):
            attributes.append(3)
        # SId
        if all_ or self.can_read(4):
            attributes.append(4)
        # SNa
        if all_ or self.can_read(5):
            attributes.append(5)
        # State
        if all_ or self.can_read(6):
            attributes.append(6)
        # ScpLength
        if all_ or self.can_read(7):
            attributes.append(7)
        # NodeHierarchyLevel
        if all_ or self.can_read(8):
            attributes.append(8)
        # BeaconSlotCount
        if all_ or self.can_read(9):
            attributes.append(9)
        # BeaconRxSlot
        if all_ or self.can_read(10):
            attributes.append(10)
        # BeaconTxSlot
        if all_ or self.can_read(11):
            attributes.append(11)
        # BeaconRxFrequency
        if all_ or self.can_read(12):
            attributes.append(12)
        # BeaconTxFrequency
        if all_ or self.can_read(13):
            attributes.append(13)
        # Capabilities
        if all_ or self.can_read(14):
            attributes.append(14)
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
        return 14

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
            _GXLocalizer.gettext("Ln id"),
            _GXLocalizer.gettext("Ls id"),
            _GXLocalizer.gettext("SId"),
            _GXLocalizer.gettext("SNa"),
            _GXLocalizer.gettext("State"),
            _GXLocalizer.gettext("Scp length"),
            _GXLocalizer.gettext("Node hierarchy level"),
            _GXLocalizer.gettext("Beacon slot count"),
            _GXLocalizer.gettext("Beacon rx slot"),
            _GXLocalizer.gettext("Beacon tx slot"),
            _GXLocalizer.gettext("Beacon rx frequency"),
            _GXLocalizer.gettext("Beacon tx frequency"),
            _GXLocalizer.gettext("Capabilities"),
        )

    getNames = _deprecated_method(get_names, "getNames", "get_names")

    @_canonical_api("getDataType", "get_data_type", "instance", {}, "method")
    def get_data_type(self, index):
        """Return the DLMS wire type of the requested attribute or value."""
        if index == 1:
            ret = DataType.OCTET_STRING
        elif index == 2:
            ret = DataType.INT16
        elif index in (3, 4):
            ret = DataType.UINT8
        elif index == 5:
            ret = DataType.OCTET_STRING
        elif index == 6:
            ret = DataType.ENUM
        elif index == 7:
            ret = DataType.INT16
        elif index in (8, 9, 10, 11, 12, 13):
            ret = DataType.UINT8
        elif index == 14:
            ret = DataType.UINT16
        else:
            raise ValueError("getDataType failed. Invalid attribute index.")
        return ret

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
            ret = self.ln_id
        elif e.index == 3:
            ret = self.ls_id
        elif e.index == 4:
            ret = self.s_id
        elif e.index == 5:
            ret = self.sna
        elif e.index == 6:
            ret = self.state
        elif e.index == 7:
            ret = self.scp_length
        elif e.index == 8:
            ret = self.node_hierarchy_level
        elif e.index == 9:
            ret = self.beacon_slot_count
        elif e.index == 10:
            ret = self.beacon_rx_slot
        elif e.index == 11:
            ret = self.beacon_tx_slot
        elif e.index == 12:
            ret = self.beacon_rx_frequency
        elif e.index == 13:
            ret = self.beacon_tx_frequency
        elif e.index == 14:
            ret = self.capabilities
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
            self.ln_id = e.value
        elif e.index == 3:
            self.ls_id = e.value
        elif e.index == 4:
            self.s_id = e.value
        elif e.index == 5:
            self.sna = e.value
        elif e.index == 6:
            self.state = e.value
        elif e.index == 7:
            self.scp_length = e.value
        elif e.index == 8:
            self.node_hierarchy_level = e.value
        elif e.index == 9:
            self.beacon_slot_count = e.value
        elif e.index == 10:
            self.beacon_rx_slot = e.value
        elif e.index == 11:
            self.beacon_tx_slot = e.value
        elif e.index == 12:
            self.beacon_rx_frequency = e.value
        elif e.index == 13:
            self.beacon_tx_frequency = e.value
        elif e.index == 14:
            self.capabilities = e.value
        else:
            e.error = ErrorCode.READ_WRITE_DENIED

    setValue = _deprecated_method(set_value, "setValue", "set_value")

    def load(self, reader):
        """Restore COSEM attributes from the supplied Gurux XML reader."""
        self.ln_id = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("LnId")
        self.ls_id = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("LsId")
        self.s_id = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("SId")
        self.sna = GXByteBuffer.hex_to_bytes(
            _api_value(
                reader, "read_element_content_as_string", "readElementContentAsString"
            )("SNa")
        )
        self.state = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("State")
        self.scp_length = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("ScpLength")
        self.node_hierarchy_level = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("NodeHierarchyLevel")
        self.beacon_slot_count = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("BeaconSlotCount")
        self.beacon_rx_slot = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("BeaconRxSlot")
        self.beacon_tx_slot = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("BeaconTxSlot")
        self.beacon_rx_frequency = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("BeaconRxFrequency")
        self.beacon_tx_frequency = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("BeaconTxFrequency")
        self.capabilities = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("Capabilities")

    def save(self, writer):
        """Write the current COSEM attributes to the supplied Gurux XML writer."""
        _api_value(writer, "write_element_string", "writeElementString")(
            "LnId", self.ln_id
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "LsId", self.ls_id
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "SId", self.s_id
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "SNa", self.sna
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "State", self.state
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "ScpLength", self.scp_length
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "NodeHierarchyLevel", self.node_hierarchy_level
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "BeaconSlotCount", self.beacon_slot_count
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "BeaconRxSlot", self.beacon_rx_slot
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "BeaconTxSlot", self.beacon_tx_slot
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "BeaconRxFrequency", self.beacon_rx_frequency
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "BeaconTxFrequency", self.beacon_tx_frequency
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "Capabilities", self.capabilities
        )

    beacon_rx_frequency, beaconRxFrequency = _migrated_attribute(
        "beaconRxFrequency", "beacon_rx_frequency"
    )
    beacon_rx_slot, beaconRxSlot = _migrated_attribute("beaconRxSlot", "beacon_rx_slot")
    beacon_slot_count, beaconSlotCount = _migrated_attribute(
        "beaconSlotCount", "beacon_slot_count"
    )
    beacon_tx_frequency, beaconTxFrequency = _migrated_attribute(
        "beaconTxFrequency", "beacon_tx_frequency"
    )
    beacon_tx_slot, beaconTxSlot = _migrated_attribute("beaconTxSlot", "beacon_tx_slot")
    ln_id, lnId = _migrated_attribute("lnId", "ln_id")
    logical_name, logicalName = _migrated_attribute("logicalName", "logical_name")
    ls_id, lsId = _migrated_attribute("lsId", "ls_id")
    node_hierarchy_level, nodeHierarchyLevel = _migrated_attribute(
        "nodeHierarchyLevel", "node_hierarchy_level"
    )
    s_id, sId = _migrated_attribute("sId", "s_id")
    scp_length, scpLength = _migrated_attribute("scpLength", "scp_length")
