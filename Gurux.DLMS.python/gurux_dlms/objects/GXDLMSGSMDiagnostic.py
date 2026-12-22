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
"""Public protocol APIs for GXDLMSGSMDiagnostic; obsolete spellings remain compatible."""

from .._api_migration import (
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
from .enums import GsmStatus, GsmCircuitSwitchStatus, GsmPacketSwitchStatus
from .GXDLMSGSMCellInfo import GXDLMSGSMCellInfo
from .GXAdjacentCell import GXAdjacentCell
from ..internal._GXLocalizer import _GXLocalizer


# pylint: disable=too-many-instance-attributes
class GXDLMSGSMDiagnostic(GXDLMSObject, IGXDLMSBase):
    """
    Online help:
    http://www.gurux.fi/Gurux.DLMS.Objects.GXDLMSGSMDiagnostic
    """

    def __init__(self, ln="0.0.25.6.0.255", sn=0):
        """
        Constructor.

        ln : Logical Name of the object.
        sn : Short Name of the object.
        """
        GXDLMSObject.__init__(self, ObjectType.GSM_DIAGNOSTIC, ln, sn)
        self.version = 1
        self.cell_info = GXDLMSGSMCellInfo()
        self.adjacent_cells = []
        self.operator = ""
        self.status = GsmStatus.NONE
        self.circuit_switch_status = GsmCircuitSwitchStatus.INACTIVE
        self.packet_switch_status = GsmPacketSwitchStatus.INACTIVE
        self.capture_time = None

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
        #  Operator
        if all_ or self.can_read(2):
            attributes.append(2)
        #  Status
        if all_ or self.can_read(3):
            attributes.append(3)
        #  CircuitSwitchStatus
        if all_ or self.can_read(4):
            attributes.append(4)
        #  PacketSwitchStatus
        if all_ or self.can_read(5):
            attributes.append(5)
        #  CellInfo
        if all_ or self.can_read(6):
            attributes.append(6)
        #  AdjacentCells
        if all_ or self.can_read(7):
            attributes.append(7)
        #  CaptureTime
        if all_ or self.can_read(8):
            attributes.append(8)
        return attributes

    getAttributeIndexToRead = _deprecated_method(
        get_attribute_index_to_read,
        "getAttributeIndexToRead",
        "get_attribute_index_to_read",
    )

    @_canonical_api("getValues", "get_values", "instance", {}, "method")
    def get_values(self):
        """Return native COSEM attribute values in protocol index order."""
        return [
            self.logical_name,
            self.operator,
            self.status,
            self.circuit_switch_status,
            self.packet_switch_status,
            self.cell_info,
            self.adjacent_cells,
            self.capture_time,
        ]

    getValues = _deprecated_method(get_values, "getValues", "get_values")

    #
    # Returns amount of attributes.
    #
    @_canonical_api(
        "getAttributeCount", "get_attribute_count", "instance", {}, "method"
    )
    def get_attribute_count(self):
        """Return the number of attributes supported by this object version."""
        return 8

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
            _GXLocalizer.gettext("Operator"),
            _GXLocalizer.gettext("Status"),
            _GXLocalizer.gettext("Circuit switch status"),
            _GXLocalizer.gettext("Packet switch status"),
            _GXLocalizer.gettext("Cell info"),
            _GXLocalizer.gettext("Adjacent cells"),
            _GXLocalizer.gettext("Capture time"),
        )

    getNames = _deprecated_method(get_names, "getNames", "get_names")

    @_canonical_api("getDataType", "get_data_type", "instance", {}, "method")
    def get_data_type(self, index):
        """Return the DLMS wire type of the requested attribute or value."""
        if index == 1:
            ret = DataType.OCTET_STRING
        elif index == 2:
            ret = DataType.STRING
        elif index == 3:
            ret = DataType.ENUM
        elif index == 4:
            ret = DataType.ENUM
        elif index == 5:
            ret = DataType.ENUM
        elif index == 6:
            ret = DataType.STRUCTURE
        elif index == 7:
            ret = DataType.ARRAY
        elif index == 8:
            ret = DataType.DATETIME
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
        bb = None
        if e.index == 1:
            ret = _GXCommon.logical_name_to_bytes(self.logical_name)
        elif e.index == 2:
            # pylint: disable=bad-option-value,redefined-variable-type
            if self.operator is None:
                ret = None
            else:
                ret = self.operator.encode()
        elif e.index == 3:
            if not self.status:
                ret = 0
            else:
                ret = self.status
        elif e.index == 4:
            ret = self.circuit_switch_status
        elif e.index == 5:
            ret = self.packet_switch_status
        elif e.index == 6:
            bb = GXByteBuffer()
            bb.set_uint8(DataType.STRUCTURE)
            if self.version == 0:
                bb.set_uint8(4)
                _GXCommon.set_data(
                    settings,
                    bb,
                    DataType.UINT16,
                    self.cell_info.cell_id,
                )
            else:
                bb.set_uint8(7)
                _GXCommon.set_data(
                    settings,
                    bb,
                    DataType.UINT32,
                    self.cell_info.cell_id,
                )
            _GXCommon.set_data(
                settings,
                bb,
                DataType.UINT16,
                self.cell_info.location_id,
            )
            _GXCommon.set_data(
                settings,
                bb,
                DataType.UINT8,
                self.cell_info.signal_quality,
            )
            _GXCommon.set_data(settings, bb, DataType.UINT8, self.cell_info.ber)
            if self.version > 0:
                _GXCommon.set_data(
                    settings,
                    bb,
                    DataType.UINT16,
                    self.cell_info.mobile_country_code,
                )
                _GXCommon.set_data(
                    settings,
                    bb,
                    DataType.UINT16,
                    self.cell_info.mobile_network_code,
                )
                _GXCommon.set_data(
                    settings,
                    bb,
                    DataType.UINT32,
                    self.cell_info.channel_number,
                )
            ret = bb
        elif e.index == 7:
            bb = GXByteBuffer()
            bb.set_uint8(DataType.ARRAY)
            if self.adjacent_cells is None:
                bb.set_uint8(0)
            else:
                bb.set_uint8(len(self.adjacent_cells))
            for it in self.adjacent_cells:
                bb.set_uint8(DataType.STRUCTURE)
                bb.set_uint8(2)
                if self.version == 0:
                    _GXCommon.set_data(
                        settings,
                        bb,
                        DataType.UINT16,
                        it.cell_id,
                    )
                else:
                    _GXCommon.set_data(
                        settings,
                        bb,
                        DataType.UINT32,
                        it.cell_id,
                    )
                _GXCommon.set_data(
                    settings,
                    bb,
                    DataType.UINT8,
                    it.signal_quality,
                )
            ret = bb
        elif e.index == 8:
            ret = self.capture_time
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
            if isinstance(e.value, bytearray):
                self.operator = str(e.value)
            elif isinstance(self.operator, (str,)):
                self.operator = str(e.value)
            elif self.operator is None:
                self.operator = None
            else:
                e.error = ErrorCode.READ_WRITE_DENIED
        elif e.index == 3:
            self.status = GsmStatus(e.value)
        elif e.index == 4:
            self.circuit_switch_status = GsmCircuitSwitchStatus(e.value)
        elif e.index == 5:
            self.packet_switch_status = GsmPacketSwitchStatus(e.value)
        elif e.index == 6:
            if e.value:
                self.cell_info.cell_id = e.value[0]
                self.cell_info.location_id = e.value[1]
                self.cell_info.signal_quality = e.value[2]
                self.cell_info.ber = e.value[3]
                if self.version > 0:
                    self.cell_info.mobile_country_code = e.value[4]
                    self.cell_info.mobile_network_code = e.value[5]
                    self.cell_info.channel_number = e.value[6]
        elif e.index == 7:
            self.adjacent_cells = []
            if e.value:
                for it in e.value:
                    ac = GXAdjacentCell()
                    ac.cell_id = it[0]
                    ac.signal_quality = it[1]
                    self.adjacent_cells.append(ac)
        elif e.index == 8:
            if isinstance(e.value, bytearray):
                self.capture_time = _GXCommon.change_type(
                    settings, e.value, DataType.DATETIME
                )
            else:
                self.capture_time = e.value
        else:
            e.error = ErrorCode.READ_WRITE_DENIED

    setValue = _deprecated_method(set_value, "setValue", "set_value")

    def load(self, reader):
        """Restore COSEM attributes from the supplied Gurux XML reader."""
        self.operator = reader.read_element_content_as_string("Operator")
        self.status = reader.read_element_content_as_int("Status")
        self.circuit_switch_status = reader.read_element_content_as_int(
            "CircuitSwitchStatus"
        )
        self.packet_switch_status = reader.read_element_content_as_int(
            "PacketSwitchStatus"
        )
        if reader.is_start_element("CellInfo", True):
            self.cell_info.cell_id = reader.read_element_content_as_long("CellId")
            self.cell_info.location_id = reader.read_element_content_as_int(
                "LocationId"
            )
            self.cell_info.signal_quality = reader.read_element_content_as_int(
                "SignalQuality"
            )
            self.cell_info.ber = reader.read_element_content_as_int("Ber")
            reader.read_end_element("CellInfo")
        self.adjacent_cells = []
        if reader.is_start_element("AdjacentCells", True):
            while reader.is_start_element("Item", True):
                it = GXAdjacentCell()
                it.cell_id = reader.read_element_content_as_long("CellId")
                it.signal_quality = reader.read_element_content_as_int("SignalQuality")
                self.adjacent_cells.append(it)
            reader.read_end_element("AdjacentCells")
        self.capture_time = reader.read_element_content_as_date_time("CaptureTime")

    def save(self, writer):
        """Write the current COSEM attributes to the supplied Gurux XML writer."""
        writer.write_element_object("Operator", self.operator)
        writer.write_element_string("Status", int(self.status))
        writer.write_element_string(
            "CircuitSwitchStatus", int(self.circuit_switch_status)
        )
        writer.write_element_string(
            "PacketSwitchStatus", int(self.packet_switch_status)
        )
        if self.cell_info:
            writer.write_start_element("CellInfo")
            writer.write_element_string("CellId", self.cell_info.cell_id)
            writer.write_element_string("LocationId", self.cell_info.location_id)
            writer.write_element_string(
                "SignalQuality",
                self.cell_info.signal_quality,
            )
            writer.write_element_string("Ber", self.cell_info.ber)
            writer.write_end_element()
        if self.adjacent_cells:
            writer.write_start_element("AdjacentCells")
            for it in self.adjacent_cells:
                writer.write_start_element("Item")
                writer.write_element_string("CellId", it.cell_id)
                writer.write_element_string("SignalQuality", it.signal_quality)
                writer.write_end_element()
            writer.write_end_element()
        writer.write_element_string("CaptureTime", self.capture_time)

    adjacent_cells, adjacentCells = _migrated_attribute(
        "adjacentCells", "adjacent_cells"
    )
    capture_time, captureTime = _migrated_attribute("captureTime", "capture_time")
    cell_info, cellInfo = _migrated_attribute("cellInfo", "cell_info")
    circuit_switch_status, circuitSwitchStatus = _migrated_attribute(
        "circuitSwitchStatus", "circuit_switch_status"
    )
    logical_name, logicalName = _migrated_attribute("logicalName", "logical_name")
    packet_switch_status, packetSwitchStatus = _migrated_attribute(
        "packetSwitchStatus", "packet_switch_status"
    )
