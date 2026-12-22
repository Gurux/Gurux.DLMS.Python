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
"""Public protocol APIs for GXDLMSPrimeNbOfdmPlcMacNetworkAdministrationData; obsolete spellings remain compatible."""

from .._api_migration import (
    _canonical_api,
    _deprecated_method,
    _migrated_attribute,
)


from .GXDLMSObject import GXDLMSObject
from .IGXDLMSBase import IGXDLMSBase
from ..enums import ErrorCode
from ..internal._GXCommon import _GXCommon
from ..enums import ObjectType, DataType
from ..GXByteBuffer import GXByteBuffer
from .GXMacMulticastEntry import GXMacMulticastEntry
from .GXMacDirectTable import GXMacDirectTable
from .GXMacAvailableSwitch import GXMacAvailableSwitch
from .GXMacPhyCommunication import GXMacPhyCommunication
from ..internal._GXLocalizer import _GXLocalizer


# pylint: disable=too-many-instance-attributes
class GXDLMSPrimeNbOfdmPlcMacNetworkAdministrationData(GXDLMSObject, IGXDLMSBase):
    """
    Online help:
    http://www.gurux.fi/Gurux.DLMS.Objects.GXDLMSPrimeNbOfdmPlcMacNetworkAdministrationData
    """

    def __init__(self, ln="0.0.28.5.0.255", sn=0):
        """
        Constructor.

        ln : Logical Name of the object.
        sn : Short Name of the object.
        """
        GXDLMSObject.__init__(
            self, ObjectType.PRIME_NB_OFDM_PLC_MAC_NETWORK_ADMINISTRATION_DATA, ln, sn
        )
        # List of entries in multicast switching table.
        self.multicast_entries = []
        # Switch table.
        self.switch_table = []
        # List of entries in multicast switching table.
        self.direct_table = []
        # List of available switches.
        self.available_switches = []
        # List of PHY communication parameters.
        self.communications = []

    @_canonical_api("getValues", "get_values", "instance", {}, "method")
    def get_values(self):
        """Return native COSEM attribute values in protocol index order."""
        return [
            self.logical_name,
            self.multicast_entries,
            self.switch_table,
            self.direct_table,
            self.available_switches,
            self.communications,
        ]

    getValues = _deprecated_method(get_values, "getValues", "get_values")

    def reset(self, client):
        """Reset the values."""
        return client.method(self, 1, 0, DataType.INT8)

    def invoke(self, settings, e):
        #  Resets the value to the default value.
        #  The default value is an instance specific constant.
        """Dispatch a COSEM method request and record unsupported access on the event."""
        if e.index == 1:
            self.multicast_entries = []
            self.switch_table = []
            self.direct_table = []
            self.available_switches = []
            self.communications = []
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
        #  MulticastEntries
        if all_ or self.can_read(2):
            attributes.append(2)
        #  SwitchTable
        if all_ or self.can_read(3):
            attributes.append(3)
        #  DirectTable
        if all_ or self.can_read(4):
            attributes.append(4)
        #  AvailableSwitches
        if all_ or self.can_read(5):
            attributes.append(5)
        #  Communications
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
            _GXLocalizer.gettext("Multicast entries"),
            _GXLocalizer.gettext("Switch table"),
            _GXLocalizer.gettext("Direct table"),
            _GXLocalizer.gettext("Available switches"),
            _GXLocalizer.gettext("Communications"),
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
        if index in (2, 3, 4, 5, 6):
            return DataType.ARRAY
        raise ValueError("getDataType failed. Invalid attribute index.")

    getDataType = _deprecated_method(get_data_type, "getDataType", "get_data_type")

    def __getMulticastEntries(self, settings):
        """Return the protocol representation of multicast entries."""
        bb = GXByteBuffer()
        bb.set_uint8(DataType.ARRAY)
        if not self.multicast_entries:
            _GXCommon.set_object_count(0, bb)
        else:
            _GXCommon.set_object_count(len(self.multicast_entries), bb)
            for it in self.multicast_entries:
                bb.set_uint8(DataType.STRUCTURE)
                bb.set_uint8(2)
                _GXCommon.set_data(settings, bb, DataType.INT8, it.id)
                _GXCommon.set_data(settings, bb, DataType.INT16, it.members)
        return bb.array()

    def __getSwitchTable(self, settings):
        """Return the protocol representation of switch table."""
        bb = GXByteBuffer()
        bb.set_uint8(DataType.ARRAY)
        if not self.switch_table:
            _GXCommon.set_object_count(0, bb)
        else:
            _GXCommon.set_object_count(len(self.switch_table), bb)
            for it in self.switch_table:
                _GXCommon.set_data(settings, bb, DataType.INT16, it)
        return bb.array()

    def __getDirectTable(self, settings):
        """Return the protocol representation of direct table."""
        bb = GXByteBuffer()
        bb.set_uint8(DataType.ARRAY)
        if not self.direct_table:
            _GXCommon.set_object_count(0, bb)
        else:
            _GXCommon.set_object_count(len(self.direct_table), bb)
            for it in self.direct_table:
                bb.set_uint8(DataType.STRUCTURE)
                bb.set_uint8(7)
                _GXCommon.set_data(
                    settings,
                    bb,
                    DataType.INT16,
                    it.source_s_id,
                )
                _GXCommon.set_data(
                    settings,
                    bb,
                    DataType.INT16,
                    it.source_ln_id,
                )
                _GXCommon.set_data(
                    settings,
                    bb,
                    DataType.INT16,
                    it.source_lc_id,
                )
                _GXCommon.set_data(
                    settings,
                    bb,
                    DataType.INT16,
                    it.destination_s_id,
                )
                _GXCommon.set_data(
                    settings,
                    bb,
                    DataType.INT16,
                    it.destination_ln_id,
                )
                _GXCommon.set_data(
                    settings,
                    bb,
                    DataType.INT16,
                    it.destination_lc_id,
                )
                _GXCommon.set_data(settings, bb, DataType.OCTET_STRING, it.did)
        return bb.array()

    def __getAvailableSwitches(self, settings):
        """Return the protocol representation of available switches."""
        bb = GXByteBuffer()
        bb.set_uint8(DataType.ARRAY)
        if not self.available_switches:
            _GXCommon.set_object_count(0, bb)
        else:
            _GXCommon.set_object_count(len(self.available_switches), bb)
            for it in self.available_switches:
                bb.set_uint8(DataType.STRUCTURE)
                bb.set_uint8(5)
                _GXCommon.set_data(settings, bb, DataType.OCTET_STRING, it.sna)
                _GXCommon.set_data(settings, bb, DataType.INT16, it.ls_id)
                _GXCommon.set_data(settings, bb, DataType.INT8, it.level)
                _GXCommon.set_data(settings, bb, DataType.INT8, it.rx_level)
                _GXCommon.set_data(settings, bb, DataType.INT8, it.rx_snr)
        return bb.array()

    def __getCommunications(self, settings):
        """Return the protocol representation of communications."""
        bb = GXByteBuffer()
        bb.set_uint8(DataType.ARRAY)
        if not self.communications:
            _GXCommon.set_object_count(0, bb)
        else:
            _GXCommon.set_object_count(len(self.communications), bb)
            for it in self.communications:
                bb.set_uint8(DataType.STRUCTURE)
                bb.set_uint8(9)
                _GXCommon.set_data(settings, bb, DataType.OCTET_STRING, it.eui)
                _GXCommon.set_data(settings, bb, DataType.INT8, it.tx_power)
                _GXCommon.set_data(settings, bb, DataType.INT8, it.tx_coding)
                _GXCommon.set_data(settings, bb, DataType.INT8, it.rx_coding)
                _GXCommon.set_data(settings, bb, DataType.INT8, it.rx_lvl)
                _GXCommon.set_data(settings, bb, DataType.INT8, it.snr)
                _GXCommon.set_data(
                    settings,
                    bb,
                    DataType.INT8,
                    it.tx_power_modified,
                )
                _GXCommon.set_data(
                    settings,
                    bb,
                    DataType.INT8,
                    it.tx_coding_modified,
                )
                _GXCommon.set_data(
                    settings,
                    bb,
                    DataType.INT8,
                    it.rx_coding_modified,
                )
        return bb.array()

    #
    # Returns value of given attribute.
    #
    @_canonical_api("getValue", "get_value", "instance", {}, "method")
    def get_value(self, settings, e):
        """Read the requested COSEM attribute and report invalid access in the event."""
        if e.index == 1:
            ret = _GXCommon.logical_name_to_bytes(self.logical_name)
        elif e.index == 2:
            ret = self.__getMulticastEntries(settings)
        elif e.index == 3:
            ret = self.__getSwitchTable(settings)
        elif e.index == 4:
            ret = self.__getDirectTable(settings)
        elif e.index == 5:
            ret = self.__getAvailableSwitches(settings)
        elif e.index == 6:
            ret = self.__getCommunications(settings)
        else:
            ret = None
            e.error = ErrorCode.READ_WRITE_DENIED
        return ret

    getValue = _deprecated_method(get_value, "getValue", "get_value")

    @classmethod
    def __setMulticastEntry(cls, value):
        data = []
        if value:
            for it in value:
                v = GXMacMulticastEntry()
                v.id = it[0]
                v.members = it[1]
                data.append(v)
        return data

    @classmethod
    def __setSwitchTable(cls, value):
        data = []
        if value:
            for it in value:
                data.append(it)
        return data

    @classmethod
    def __setDirectTable(cls, value):
        data = []
        if value:
            for it in value:
                v = GXMacDirectTable()
                v.source_s_id = it[0]
                v.source_ln_id = it[1]
                v.source_lc_id = it[2]
                v.destination_s_id = it[3]
                v.destination_ln_id = it[4]
                v.destination_lc_id = it[5]
                v.did = it[6]
                data.append(v)
        return data

    @classmethod
    def __setAvailableSwitches(cls, value):
        data = []
        if value:
            for it in value:
                v = GXMacAvailableSwitch()
                v.sna = it[0]
                v.ls_id = it[1]
                v.level = it[2]
                v.rx_level = it[3]
                v.rx_snr = it[4]
                data.append(v)
        return data

    @classmethod
    def __setCommunications(cls, value):
        data = []
        if value:
            for it in value:
                v = GXMacPhyCommunication()
                v.eui = it[0]
                v.tx_power = it[1]
                v.tx_coding = it[2]
                v.rx_coding = it[3]
                v.rx_lvl = it[4]
                v.snr = it[5]
                v.tx_power_modified = it[6]
                v.tx_coding_modified = it[7]
                v.rx_coding_modified = it[8]
                data.append(v)
        return data

    #
    # Set value of given attribute.
    #
    @_canonical_api("setValue", "set_value", "instance", {}, "method")
    def set_value(self, settings, e):
        """Assign a decoded COSEM attribute and report invalid access in the event."""
        if e.index == 1:
            self.logical_name = _GXCommon.to_logical_name(e.value)
        elif e.index == 2:
            self.multicast_entries = self.__setMulticastEntry(e.value)
        elif e.index == 3:
            self.switch_table = self.__setSwitchTable(e.value)
        elif e.index == 4:
            self.direct_table = self.__setDirectTable(e.value)
        elif e.index == 5:
            self.available_switches = self.__setAvailableSwitches(e.value)
        elif e.index == 6:
            self.communications = self.__setCommunications(e.value)
        else:
            e.error = ErrorCode.READ_WRITE_DENIED

    setValue = _deprecated_method(set_value, "setValue", "set_value")

    @classmethod
    def __loadMulticastEntries(cls, reader):
        """Restore the multicast entries entries from their persisted representation."""
        list_ = []
        if reader.is_start_element("MulticastEntries", True):
            while reader.is_start_element("Item", True):
                it = GXMacMulticastEntry()
                list_.append(it)
                it.id = reader.read_element_content_as_int("Id")
                it.members = reader.read_element_content_as_int("Members")
            reader.read_end_element("MulticastEntries")
        return list_

    @classmethod
    def __loadSwitchTable(cls, reader):
        """Restore the switch table entries from their persisted representation."""
        list_ = []
        if reader.is_start_element("SwitchTable", True):
            while reader.is_start_element("Item", False):
                list_.append(reader.read_element_content_as_int("Item"))
            reader.read_end_element("SwitchTable")
        return list_

    @classmethod
    def __loadDirectTable(cls, reader):
        """Restore the direct table entries from their persisted representation."""
        list_ = []
        if reader.is_start_element("DirectTable", True):
            while reader.is_start_element("Item", True):
                it = GXMacDirectTable()
                list_.append(it)
                it.source_s_id = reader.read_element_content_as_int("SourceSId")
                it.source_ln_id = reader.read_element_content_as_int("SourceLnId")
                it.source_lc_id = reader.read_element_content_as_int("SourceLcId")
                it.destination_s_id = reader.read_element_content_as_int(
                    "DestinationSId"
                )
                it.destination_ln_id = reader.read_element_content_as_int(
                    "DestinationLnId"
                )
                it.destination_lc_id = reader.read_element_content_as_int(
                    "DestinationLcId"
                )
                it.did = GXByteBuffer.hex_to_bytes(
                    reader.read_element_content_as_string("Did")
                )
            reader.read_end_element("DirectTable")
        return list_

    @classmethod
    def __loadAvailableSwitches(cls, reader):
        """Restore the available switches entries from their persisted representation."""
        list_ = []
        if reader.is_start_element("AvailableSwitches", True):
            while reader.is_start_element("Item", True):
                it = GXMacAvailableSwitch()
                list_.append(it)
                it.sna = GXByteBuffer.hex_to_bytes(
                    reader.read_element_content_as_string("Sna")
                )
                it.ls_id = reader.read_element_content_as_int("LsId")
                it.level = reader.read_element_content_as_int("Level")
                it.rx_level = reader.read_element_content_as_int("RxLevel")
                it.rx_snr = reader.read_element_content_as_int("RxSnr")
            reader.read_end_element("AvailableSwitches")
        return list_

    @classmethod
    def __loadCommunications(cls, reader):
        """Restore the communications entries from their persisted representation."""
        list_ = []
        if reader.is_start_element("Communications", True):
            while reader.is_start_element("Item", True):
                it = GXMacPhyCommunication()
                list_.append(it)
                it.eui = GXByteBuffer.hex_to_bytes(
                    reader.read_element_content_as_string("Eui")
                )
                it.tx_power = reader.read_element_content_as_int("TxPower")
                it.tx_coding = reader.read_element_content_as_int("TxCoding")
                it.rx_coding = reader.read_element_content_as_int("RxCoding")
                it.rx_lvl = reader.read_element_content_as_int("RxLvl")
                it.snr = reader.read_element_content_as_int("Snr")
                it.tx_power_modified = reader.read_element_content_as_int(
                    "TxPowerModified"
                )
                it.tx_coding_modified = reader.read_element_content_as_int(
                    "TxCodingModified"
                )
                it.rx_coding_modified = reader.read_element_content_as_int(
                    "RxCodingModified"
                )
            reader.read_end_element("Communications")
        return list_

    def load(self, reader):
        """Restore COSEM attributes from the supplied Gurux XML reader."""
        self.multicast_entries = self.__loadMulticastEntries(reader)
        self.switch_table = self.__loadSwitchTable(reader)
        self.direct_table = self.__loadDirectTable(reader)
        self.available_switches = self.__loadAvailableSwitches(reader)
        self.communications = self.__loadCommunications(reader)

    def __saveMulticastEntries(self, writer):
        """Write the multicast entries entries to their persisted representation."""
        writer.write_start_element("MulticastEntries")
        if self.multicast_entries:
            for it in self.multicast_entries:
                writer.write_start_element("Item")
                writer.write_element_string("Id", it.id)
                writer.write_element_string("Members", it.members)
                writer.write_end_element()
        writer.write_end_element()

    def __saveSwitchTable(self, writer):
        """Write the switch table entries to their persisted representation."""
        writer.write_start_element("SwitchTable")
        if self.switch_table:
            for it in self.switch_table:
                writer.write_element_string("Item", it)
        writer.write_end_element()

    def __saveDirectTable(self, writer):
        """Write the direct table entries to their persisted representation."""
        writer.write_start_element("DirectTable")
        if self.direct_table:
            for it in self.direct_table:
                writer.write_start_element("Item")
                writer.write_element_string("SourceSId", it.source_s_id)
                writer.write_element_string("SourceLnId", it.source_ln_id)
                writer.write_element_string("SourceLcId", it.source_lc_id)
                writer.write_element_string(
                    "DestinationSId",
                    it.destination_s_id,
                )
                writer.write_element_string(
                    "DestinationLnId",
                    it.destination_ln_id,
                )
                writer.write_element_string(
                    "DestinationLcId",
                    it.destination_lc_id,
                )
                writer.write_element_string("Did", GXByteBuffer.hex(it.did, False))
                writer.write_end_element()
        writer.write_end_element()

    def __saveAvailableSwitches(self, writer):
        """Write the available switches entries to their persisted representation."""
        writer.write_start_element("AvailableSwitches")
        if self.available_switches:
            for it in self.available_switches:
                writer.write_start_element("Item")
                writer.write_element_string("Sna", GXByteBuffer.hex(it.sna, False))
                writer.write_element_string("LsId", it.ls_id)
                writer.write_element_string("Level", it.level)
                writer.write_element_string("RxLevel", it.rx_level)
                writer.write_element_string("RxSnr", it.rx_snr)
                writer.write_end_element()
        writer.write_end_element()

    def __saveCommunications(self, writer):
        """Write the communications entries to their persisted representation."""
        writer.write_start_element("Communications")
        if self.communications:
            for it in self.communications:
                writer.write_start_element("Item")
                writer.write_element_string("Eui", GXByteBuffer.hex(it.eui, False))
                writer.write_element_string("TxPower", it.tx_power)
                writer.write_element_string("TxCoding", it.tx_coding)
                writer.write_element_string("RxCoding", it.rx_coding)
                writer.write_element_string("RxLvl", it.rx_lvl)
                writer.write_element_string("Snr", it.snr)
                writer.write_element_string(
                    "TxPowerModified",
                    it.tx_power_modified,
                )
                writer.write_element_string(
                    "TxCodingModified",
                    it.tx_coding_modified,
                )
                writer.write_element_string(
                    "RxCodingModified",
                    it.rx_coding_modified,
                )
                writer.write_end_element()
        writer.write_end_element()

    def save(self, writer):
        self.__saveMulticastEntries(writer)
        self.__saveSwitchTable(writer)
        self.__saveDirectTable(writer)
        self.__saveAvailableSwitches(writer)
        self.__saveCommunications(writer)

    available_switches, availableSwitches = _migrated_attribute(
        "availableSwitches", "available_switches"
    )
    direct_table, directTable = _migrated_attribute("directTable", "direct_table")
    logical_name, logicalName = _migrated_attribute("logicalName", "logical_name")
    multicast_entries, multicastEntries = _migrated_attribute(
        "multicastEntries", "multicast_entries"
    )
    switch_table, switchTable = _migrated_attribute("switchTable", "switch_table")
