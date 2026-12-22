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
"""Public protocol APIs for GXDLMSG3PlcMacSetup; obsolete spellings remain compatible."""

from .._api_migration import (
    _canonical_api,
    _deprecated_method,
    _deprecated_property,
    _migrated_attribute,
)


from .GXDLMSObject import GXDLMSObject
from .IGXDLMSBase import IGXDLMSBase
from ..enums import ErrorCode
from ..internal._GXCommon import _GXCommon
from ..GXByteBuffer import GXByteBuffer
from ..enums import ObjectType, DataType
from .enums.GainResolution import GainResolution
from .enums.Modulation import Modulation
from ..internal._GXDataInfo import _GXDataInfo
from .GXDLMSMacPosTable import GXDLMSMacPosTable
from .GXDLMSNeighbourTable import GXDLMSNeighbourTable
from ..internal._GXLocalizer import _GXLocalizer


# pylint: disable=too-many-instance-attributes, too-many-public-methods
class GXDLMSG3PlcMacSetup(GXDLMSObject, IGXDLMSBase):
    """
    Online help:
    https://www.gurux.fi/Gurux.DLMS.Objects.GXDLMSG3PlcMacSetup
    """

    def __init__(self, ln="0.0.29.1.0.255", sn=0):
        self.mac_pos_recent_entry_threshold = 120
        self.mac_pos_recent_entries = 1
        self.mac_preamble_length = 8
        GXDLMSObject.__init__(self, ObjectType.G3_PLC_MAC_SETUP, ln, sn)
        self.version = 3
        self.__keyTable = []
        self.__shortAddress = 0xFFFF
        self.__rcCoord = 0xFFFF
        self.__panId = 0xFFFF
        self.__frameCounter = 0
        self.__tmrTtl = 2
        self.__maxFrameRetries = 5
        self.__neighbourTable = []
        self.__neighbourTableEntryTtl = 255
        self.__highPriorityWindowSize = 7
        self.__cscmFairnessLimit = 25
        self.__beaconRandomizationWindowLength = 12
        self.__a = 8
        self.__k = 5
        self.__minCwAttempts = 10
        self.__cenelecLegacyMode = 1
        self.__fccLegacyMode = 1
        self.__maxBe = 8
        self.__maxCsmaBackoffs = 50
        self.__minBe = 3
        self.__toneMask = ""
        self.__macBroadcastMaxCwEnabled = False
        self.__macTransmitAtten = 0
        self.__macPosTable = []
        self.__macDuplicateDetectionTtl = 0

    @classmethod
    def __getNeighbourTables(cls, tables):
        """Return the protocol representation of neighbour tables."""
        bb = GXByteBuffer()
        bb.set_uint8(DataType.ARRAY)
        if tables is None:
            bb.set_uint8(0)
        else:
            _GXCommon.set_object_count(len(tables), bb)
            for it in tables:
                bb.set_uint8(DataType.STRUCTURE)
                bb.set_uint8(11)
                _GXCommon.set_data(
                    None,
                    bb,
                    DataType.UINT16,
                    it.short_address,
                )
                _GXCommon.set_data(None, bb, DataType.BOOLEAN, it.enabled)
                _GXCommon.set_data(None, bb, DataType.BITSTRING, it.tone_map)
                _GXCommon.set_data(None, bb, DataType.ENUM, it.modulation)
                _GXCommon.set_data(None, bb, DataType.INT8, it.tx_gain)
                _GXCommon.set_data(None, bb, DataType.ENUM, it.tx_res)
                _GXCommon.set_data(None, bb, DataType.BITSTRING, it.tx_coeff)
                _GXCommon.set_data(None, bb, DataType.UINT8, it.lqi)
                _GXCommon.set_data(
                    None,
                    bb,
                    DataType.INT8,
                    it.phase_differential,
                )
                _GXCommon.set_data(None, bb, DataType.UINT8, it.tmrValidTime)
                _GXCommon.set_data(
                    None,
                    bb,
                    DataType.UINT8,
                    it.neighbour_valid_time,
                )
        return bb.array()

    @classmethod
    def __getPosTables(cls, tables):
        """Return the protocol representation of pos tables."""
        bb = GXByteBuffer()
        bb.set_uint8(DataType.ARRAY)
        if tables is None:
            bb.set_uint8(0)
        else:
            _GXCommon.set_object_count(len(tables), bb)
            for it in tables:
                bb.set_uint8(DataType.STRUCTURE)
                bb.set_uint8(3)
                _GXCommon.set_data(
                    None,
                    bb,
                    DataType.UINT16,
                    it.short_address,
                )
                _GXCommon.set_data(None, bb, DataType.UINT8, it.l_qi)
                _GXCommon.set_data(None, bb, DataType.UINT8, it.valid_time)
        return bb.array()

    def invoke(self, settings, e):
        """Dispatch a COSEM method request and record unsupported access on the event."""
        list_ = []
        if e.index == 1:
            index = e.value
            for it in self.__neighbourTable:
                if it.short_address == index:
                    list_.append(it)
            return self.__getNeighbourTables(list_)
        if e.index == 2:
            index = e.value
            for it in self.__macPosTable:
                if it.short_address == index:
                    list_.append(it)
            return self.__getPosTables(list_)
        e.error = ErrorCode.READ_WRITE_DENIED
        return None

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
        # MacShortAddress
        if all_ or self.can_read(2):
            attributes.append(2)
        # MacRcCoord
        if all_ or self.can_read(3):
            attributes.append(3)
        # MacPANId
        if all_ or self.can_read(4):
            attributes.append(4)
        # MackeyTable
        if all_ or self.can_read(5):
            attributes.append(5)
        # MacFrameCounter
        if all_ or self.can_read(6):
            attributes.append(6)
        # MacToneMask
        if all_ or self.can_read(7):
            attributes.append(7)
        # MacTmrTtl
        if all_ or self.can_read(8):
            attributes.append(8)
        # MacMaxFrameRetries
        if all_ or self.can_read(9):
            attributes.append(9)
        # MacneighbourTableEntryTtl
        if all_ or self.can_read(10):
            attributes.append(10)
        # MacNeighbourTable
        if all_ or self.can_read(11):
            attributes.append(11)
        # MachighPriorityWindowSize
        if all_ or self.can_read(12):
            attributes.append(12)
        # MacCscmFairnessLimit
        if all_ or self.can_read(13):
            attributes.append(13)
        # MacBeaconRandomizationWindowLength
        if all_ or self.can_read(14):
            attributes.append(14)
        # MacA
        if all_ or self.can_read(15):
            attributes.append(15)
        # MacK
        if all_ or self.can_read(16):
            attributes.append(16)
        # MacMinCwAttempts
        if all_ or self.can_read(17):
            attributes.append(17)
        # MacCenelecLegacyMode
        if all_ or self.can_read(18):
            attributes.append(18)
        # MacFCCLegacyMode
        if all_ or self.can_read(19):
            attributes.append(19)
        # MacMaxBe
        if all_ or self.can_read(20):
            attributes.append(20)
        # MacMaxCsmaBackoffs,
        if all_ or self.can_read(21):
            attributes.append(21)
        # MacMinBe
        if all_ or self.can_read(22):
            attributes.append(22)
        # MacBroadcastMaxCwEnabled
        if self.version >= 2 and (all_ or self.can_read(23)):
            attributes.append(23)
        # MacTransmitAtten
        if self.version >= 2 and (all_ or self.can_read(24)):
            attributes.append(24)
        # MacPosTable
        if self.version >= 2 and (all_ or self.can_read(25)):
            attributes.append(25)
        # MacDuplicateDetectionTtl
        if self.version > 2:
            if all_ or self.can_read(26):
                attributes.append(26)
        if self.version >= 4:
            attributes.extend(i for i in range(27, 30) if all_ or self.can_read(i))
        return attributes

    getAttributeIndexToRead = _deprecated_method(
        get_attribute_index_to_read,
        "getAttributeIndexToRead",
        "get_attribute_index_to_read",
    )

    @classmethod
    def __parseNeighbourTableEntry(cls, value):
        list_ = []
        if value:
            for tmp in value:
                it = GXDLMSNeighbourTable()
                it.short_address = tmp[0]
                it.enabled = tmp[1]
                it.tone_map = str(tmp[2])
                it.modulation = Modulation(tmp[3])
                it.tx_gain = tmp[4]
                it.tx_res = GainResolution(tmp[5])
                it.tx_coeff = str(tmp[6])
                it.lqi = tmp[7]
                it.phase_differential = tmp[8]
                it.tmrValidTime = tmp[9]
                it.neighbour_valid_time = tmp[10]
                list_.append(it)
        return list_

    @classmethod
    def __parsePosTableEntry(cls, value):
        list_ = []
        if value:
            for arr in value:
                it = GXDLMSMacPosTable()
                it.short_address = arr[0]
                it.l_qi = arr[1]
                it.valid_time = arr[2]
                list_.append(it)
        return list_

    @_canonical_api(
        "getAttributeCount", "get_attribute_count", "instance", {}, "method"
    )
    def get_attribute_count(self):
        """Return the number of attributes supported by this object version."""
        if self.version >= 4:
            return 29
        if self.version >= 3:
            return 26
        if self.version == 2:
            return 25
        return 22

    getAttributeCount = _deprecated_method(
        get_attribute_count, "getAttributeCount", "get_attribute_count"
    )

    @_canonical_api("getMethodCount", "get_method_count", "instance", {}, "method")
    def get_method_count(self):
        """Return the number of methods supported by this object version."""
        if self.version >= 3:
            return 2
        return 1

    getMethodCount = _deprecated_method(
        get_method_count, "getMethodCount", "get_method_count"
    )

    @_canonical_api("getValue", "get_value", "instance", {}, "method")
    def get_value(self, settings, e):
        """Read the requested COSEM attribute and report invalid access in the event."""
        if self.version >= 4:
            if e.index == 27:
                return self.mac_pos_recent_entry_threshold
            if e.index == 28:
                return self.mac_pos_recent_entries
            if e.index == 29:
                return self.mac_preamble_length
        if e.index == 1:
            ret = _GXCommon.logical_name_to_bytes(self.logical_name)
        elif e.index == 2:
            ret = self.__shortAddress
        elif e.index == 3:
            ret = self.__rcCoord
        elif e.index == 4:
            ret = self.__panId
        elif e.index == 5:
            bb = GXByteBuffer()
            bb.set_uint8(DataType.ARRAY)
            if self.__keyTable is None:
                bb.set_uint8(0)
            else:
                _GXCommon.set_object_count(len(self.__keyTable), bb)
                for k, v in self.__keyTable:
                    bb.set_uint8(DataType.STRUCTURE)
                    bb.set_uint8(2)
                    _GXCommon.set_data(settings, bb, DataType.UINT8, k)
                    _GXCommon.set_data(settings, bb, DataType.OCTET_STRING, v)
            ret = bb.array()
        elif e.index == 6:
            ret = self.__frameCounter
        elif e.index == 7:
            ret = self.__toneMask
        elif e.index == 8:
            ret = self.__tmrTtl
        elif e.index == 9:
            ret = self.__maxFrameRetries
        elif e.index == 10:
            ret = self.__neighbourTableEntryTtl
        elif e.index == 11:
            ret = self.__getNeighbourTables(self.__neighbourTable)
        elif e.index == 12:
            ret = self.__highPriorityWindowSize
        elif e.index == 13:
            ret = self.__cscmFairnessLimit
        elif e.index == 14:
            ret = self.__beaconRandomizationWindowLength
        elif e.index == 15:
            ret = self.__a
        elif e.index == 16:
            ret = self.__k
        elif e.index == 17:
            ret = self.__minCwAttempts
        elif e.index == 18:
            ret = self.__cenelecLegacyMode
        elif e.index == 19:
            ret = self.__fccLegacyMode
        elif e.index == 20:
            ret = self.__maxBe
        elif e.index == 21:
            ret = self.__maxCsmaBackoffs
        elif e.index == 22:
            ret = self.__minBe
        elif e.index == 23:
            ret = self.__macBroadcastMaxCwEnabled
        elif e.index == 24:
            ret = self.__macTransmitAtten
        elif e.index == 25:
            ret = self.__getPosTables(self.__macPosTable)
        elif e.index == 26:
            ret = self.__macDuplicateDetectionTtl
        else:
            e.error = ErrorCode.READ_WRITE_DENIED
            ret = None
        return ret

    getValue = _deprecated_method(get_value, "getValue", "get_value")

    @_canonical_api("setValue", "set_value", "instance", {}, "method")
    def set_value(self, settings, e):
        """Assign a decoded COSEM attribute and report invalid access in the event."""
        if self.version >= 4:
            if e.index == 27:
                self.mac_pos_recent_entry_threshold = int(e.value)
                return
            if e.index == 28:
                self.mac_pos_recent_entries = int(e.value)
                return
            if e.index == 29:
                self.mac_preamble_length = int(e.value)
                return
        if e.index == 1:
            self.logical_name = _GXCommon.to_logical_name(e.value)
        elif e.index == 2:
            self.__shortAddress = e.value
        elif e.index == 3:
            self.__rcCoord = e.value
        elif e.index == 4:
            self.__panId = e.value
        elif e.index == 5:
            self.__keyTable.clear()
            if e.value:
                for arr in e.value:
                    self.__keyTable.append((arr[0], arr[1]))
        elif e.index == 6:
            self.frame_counter = e.value
        elif e.index == 7:
            self.tone_mask = e.value
        elif e.index == 8:
            self.tmr_ttl = e.value
        elif e.index == 9:
            self.max_frame_retries = e.value
        elif e.index == 10:
            self.neighbour_table_entry_ttl = e.value
        elif e.index == 11:
            self.__neighbourTable = self.__parseNeighbourTableEntry(e.value)
        elif e.index == 12:
            self.high_priority_window_size = e.value
        elif e.index == 13:
            self.cscm_fairness_limit = e.value
        elif e.index == 14:
            self.beacon_randomization_window_length = e.value
        elif e.index == 15:
            self.a = e.value
        elif e.index == 16:
            self.k = e.value
        elif e.index == 17:
            self.min_cw_attempts = e.value
        elif e.index == 18:
            self.cenelec_legacy_mode = e.value
        elif e.index == 19:
            self.fcc_legacy_mode = e.value
        elif e.index == 20:
            self.max_be = e.value
        elif e.index == 21:
            self.max_csma_backoffs = e.value
        elif e.index == 22:
            self.min_be = e.value
        elif e.index == 23:
            self.mac_broadcast_max_cw_enabled = e.value
        elif e.index == 24:
            self.mac_transmit_atten = e.value
        elif e.index == 25:
            self.__macPosTable = self.__parsePosTableEntry(e.value)
        elif e.index == 26:
            self.mac_duplicate_detection_ttl = e.value
        else:
            e.error = ErrorCode.READ_WRITE_DENIED

    setValue = _deprecated_method(set_value, "setValue", "set_value")

    @property
    @_canonical_api("shortAddress", "short_address", "instance", {}, "fget")
    def short_address(self):
        """The 16-bit address the device is using to communicate through the PAN."""
        return self.__shortAddress

    @short_address.setter
    @_canonical_api("shortAddress", "short_address", "instance", {}, "fset")
    def short_address(self, value):
        """Execute the short address operation using the supplied protocol state."""
        self.__shortAddress = value

    shortAddress = _deprecated_property(short_address, "shortAddress", "short_address")

    @property
    @_canonical_api("rcCoord", "rc_coord", "instance", {}, "fget")
    def rc_coord(self):
        """Route cost to coordinator."""
        return self.__rcCoord

    @rc_coord.setter
    @_canonical_api("rcCoord", "rc_coord", "instance", {}, "fset")
    def rc_coord(self, value):
        """Execute the rc coord operation using the supplied protocol state."""
        self.__rcCoord = value

    rcCoord = _deprecated_property(rc_coord, "rcCoord", "rc_coord")

    @property
    @_canonical_api("pANId", "p_an_id", "instance", {}, "fget")
    def p_an_id(self):
        """The 16-bit identifier of the PAN through which the device is operating."""
        return self.__panId

    @p_an_id.setter
    @_canonical_api("pANId", "p_an_id", "instance", {}, "fset")
    def p_an_id(self, value):
        """Execute the p anid operation using the supplied protocol state."""
        self.__panId = value

    pANId = _deprecated_property(p_an_id, "pANId", "p_an_id")

    @property
    @_canonical_api("keyTable", "key_table", "instance", {}, "fget")
    def key_table(self):
        """self attribute holds GMK keys required for MAC layer ciphering."""
        return self.__keyTable

    @key_table.setter
    @_canonical_api("keyTable", "key_table", "instance", {}, "fset")
    def key_table(self, value):
        """Execute the key table operation using the supplied protocol state."""
        self.__keyTable = value

    keyTable = _deprecated_property(key_table, "keyTable", "key_table")

    @property
    @_canonical_api("frameCounter", "frame_counter", "instance", {}, "fget")
    def frame_counter(self):
        """The outgoing frame counter for self device, used when ciphering frames at MAC layer."""
        return self.__frameCounter

    @frame_counter.setter
    @_canonical_api("frameCounter", "frame_counter", "instance", {}, "fset")
    def frame_counter(self, value):
        """Execute the frame counter operation using the supplied protocol state."""
        self.__frameCounter = value

    frameCounter = _deprecated_property(frame_counter, "frameCounter", "frame_counter")

    @property
    @_canonical_api("toneMask", "tone_mask", "instance", {}, "fget")
    def tone_mask(self):
        """Defines the tone mask to use during symbol formation."""
        return self.__toneMask

    @tone_mask.setter
    @_canonical_api("toneMask", "tone_mask", "instance", {}, "fset")
    def tone_mask(self, value):
        """Execute the tone mask operation using the supplied protocol state."""
        self.__toneMask = value

    toneMask = _deprecated_property(tone_mask, "toneMask", "tone_mask")

    @property
    @_canonical_api("tmrTtl", "tmr_ttl", "instance", {}, "fget")
    def tmr_ttl(self):
        """Maximum time to live of tone map parameters entry in the neighbour table in minutes."""
        return self.__tmrTtl

    @tmr_ttl.setter
    @_canonical_api("tmrTtl", "tmr_ttl", "instance", {}, "fset")
    def tmr_ttl(self, value):
        """Execute the tmr ttl operation using the supplied protocol state."""
        self.__tmrTtl = value

    tmrTtl = _deprecated_property(tmr_ttl, "tmrTtl", "tmr_ttl")

    @property
    @_canonical_api("maxFrameRetries", "max_frame_retries", "instance", {}, "fget")
    def max_frame_retries(self):
        """Maximum number of retransmissions."""
        return self.__maxFrameRetries

    @max_frame_retries.setter
    @_canonical_api("maxFrameRetries", "max_frame_retries", "instance", {}, "fset")
    def max_frame_retries(self, value):
        """Execute the max frame retries operation using the supplied protocol state."""
        self.__maxFrameRetries = value

    maxFrameRetries = _deprecated_property(
        max_frame_retries, "maxFrameRetries", "max_frame_retries"
    )

    @property
    @_canonical_api(
        "neighbourTableEntryTtl", "neighbour_table_entry_ttl", "instance", {}, "fget"
    )
    def neighbour_table_entry_ttl(self):
        """Maximum time to live for an entry in the neighbour table in minutes"""
        return self.__neighbourTableEntryTtl

    @neighbour_table_entry_ttl.setter
    @_canonical_api(
        "neighbourTableEntryTtl", "neighbour_table_entry_ttl", "instance", {}, "fset"
    )
    def neighbour_table_entry_ttl(self, value):
        """Execute the neighbour table entry ttl operation using the supplied protocol state."""
        self.__neighbourTableEntryTtl = value

    neighbourTableEntryTtl = _deprecated_property(
        neighbour_table_entry_ttl, "neighbourTableEntryTtl", "neighbour_table_entry_ttl"
    )

    @property
    @_canonical_api("neighbourTable", "neighbour_table", "instance", {}, "fget")
    def neighbour_table(self):
        """The neighbour table contains information about all the devices within the POS of the device"""
        return self.__neighbourTable

    @neighbour_table.setter
    @_canonical_api("neighbourTable", "neighbour_table", "instance", {}, "fset")
    def neighbour_table(self, value):
        """Execute the neighbour table operation using the supplied protocol state."""
        self.__neighbourTable = value

    neighbourTable = _deprecated_property(
        neighbour_table, "neighbourTable", "neighbour_table"
    )

    @property
    @_canonical_api(
        "highPriorityWindowSize", "high_priority_window_size", "instance", {}, "fget"
    )
    def high_priority_window_size(self):
        """The high priority contention window size in number of slots."""
        return self.__highPriorityWindowSize

    @high_priority_window_size.setter
    @_canonical_api(
        "highPriorityWindowSize", "high_priority_window_size", "instance", {}, "fset"
    )
    def high_priority_window_size(self, value):
        """Execute the high priority window size operation using the supplied protocol state."""
        self.__highPriorityWindowSize = value

    highPriorityWindowSize = _deprecated_property(
        high_priority_window_size, "highPriorityWindowSize", "high_priority_window_size"
    )

    @property
    @_canonical_api("cscmFairnessLimit", "cscm_fairness_limit", "instance", {}, "fget")
    def cscm_fairness_limit(self):
        """Channel access fairness limit."""
        return self.__cscmFairnessLimit

    @cscm_fairness_limit.setter
    @_canonical_api("cscmFairnessLimit", "cscm_fairness_limit", "instance", {}, "fset")
    def cscm_fairness_limit(self, value):
        """Execute the cscm fairness limit operation using the supplied protocol state."""
        self.__cscmFairnessLimit = value

    cscmFairnessLimit = _deprecated_property(
        cscm_fairness_limit, "cscmFairnessLimit", "cscm_fairness_limit"
    )

    @property
    @_canonical_api(
        "beaconRandomizationWindowLength",
        "beacon_randomization_window_length",
        "instance",
        {},
        "fget",
    )
    def beacon_randomization_window_length(self):
        """Duration time in seconds for the beacon randomization."""
        return self.__beaconRandomizationWindowLength

    @beacon_randomization_window_length.setter
    @_canonical_api(
        "beaconRandomizationWindowLength",
        "beacon_randomization_window_length",
        "instance",
        {},
        "fset",
    )
    def beacon_randomization_window_length(self, value):
        """Execute the beacon randomization window length operation using the supplied protocol state."""
        self.__beaconRandomizationWindowLength = value

    beaconRandomizationWindowLength = _deprecated_property(
        beacon_randomization_window_length,
        "beaconRandomizationWindowLength",
        "beacon_randomization_window_length",
    )

    @property
    def a(self):
        """
        self parameter controls the adaptive CW linear decrease.
        """
        return self.__a

    @a.setter
    def a(self, value):
        self.__a = value

    @property
    def k(self):
        """
        Rate adaptation factor for channel access fairness limit.
        """
        return self.__k

    @k.setter
    def k(self, value):
        self.__k = value

    @property
    @_canonical_api("minCwAttempts", "min_cw_attempts", "instance", {}, "fget")
    def min_cw_attempts(self):
        """Number of consecutive attempts while using minimum CW."""
        return self.__minCwAttempts

    @min_cw_attempts.setter
    @_canonical_api("minCwAttempts", "min_cw_attempts", "instance", {}, "fset")
    def min_cw_attempts(self, value):
        """Execute the min cw attempts operation using the supplied protocol state."""
        self.__minCwAttempts = value

    minCwAttempts = _deprecated_property(
        min_cw_attempts, "minCwAttempts", "min_cw_attempts"
    )

    @property
    @_canonical_api("cenelecLegacyMode", "cenelec_legacy_mode", "instance", {}, "fget")
    def cenelec_legacy_mode(self):
        """self read only attribute indicates the capability of the node."""
        return self.__cenelecLegacyMode

    @cenelec_legacy_mode.setter
    @_canonical_api("cenelecLegacyMode", "cenelec_legacy_mode", "instance", {}, "fset")
    def cenelec_legacy_mode(self, value):
        """Execute the cenelec legacy mode operation using the supplied protocol state."""
        self.__cenelecLegacyMode = value

    cenelecLegacyMode = _deprecated_property(
        cenelec_legacy_mode, "cenelecLegacyMode", "cenelec_legacy_mode"
    )

    @property
    @_canonical_api("fccLegacyMode", "fcc_legacy_mode", "instance", {}, "fget")
    def fcc_legacy_mode(self):
        """self read only attribute indicates the capability of the node."""
        return self.__fccLegacyMode

    @fcc_legacy_mode.setter
    @_canonical_api("fccLegacyMode", "fcc_legacy_mode", "instance", {}, "fset")
    def fcc_legacy_mode(self, value):
        """Execute the fcc legacy mode operation using the supplied protocol state."""
        self.__fccLegacyMode = value

    fccLegacyMode = _deprecated_property(
        fcc_legacy_mode, "fccLegacyMode", "fcc_legacy_mode"
    )

    @property
    @_canonical_api("maxBe", "max_be", "instance", {}, "fget")
    def max_be(self):
        """Maximum value of backoff exponent."""
        return self.__maxBe

    @max_be.setter
    @_canonical_api("maxBe", "max_be", "instance", {}, "fset")
    def max_be(self, value):
        """Execute the max be operation using the supplied protocol state."""
        self.__maxBe = value

    maxBe = _deprecated_property(max_be, "maxBe", "max_be")

    @property
    @_canonical_api("maxCsmaBackoffs", "max_csma_backoffs", "instance", {}, "fget")
    def max_csma_backoffs(self):
        """Maximum number of backoff attempts."""
        return self.__maxCsmaBackoffs

    @max_csma_backoffs.setter
    @_canonical_api("maxCsmaBackoffs", "max_csma_backoffs", "instance", {}, "fset")
    def max_csma_backoffs(self, value):
        """Execute the max csma backoffs operation using the supplied protocol state."""
        self.__maxCsmaBackoffs = value

    maxCsmaBackoffs = _deprecated_property(
        max_csma_backoffs, "maxCsmaBackoffs", "max_csma_backoffs"
    )

    @property
    @_canonical_api("minBe", "min_be", "instance", {}, "fget")
    def min_be(self):
        """Minimum value of backoff exponent."""
        return self.__minBe

    @min_be.setter
    @_canonical_api("minBe", "min_be", "instance", {}, "fset")
    def min_be(self, value):
        """Execute the min be operation using the supplied protocol state."""
        self.__minBe = value

    minBe = _deprecated_property(min_be, "minBe", "min_be")

    @property
    @_canonical_api(
        "macBroadcastMaxCwEnabled",
        "mac_broadcast_max_cw_enabled",
        "instance",
        {},
        "fget",
    )
    def mac_broadcast_max_cw_enabled(self):
        """If True, MAC uses maximum contention window."""
        return self.__macBroadcastMaxCwEnabled

    @mac_broadcast_max_cw_enabled.setter
    @_canonical_api(
        "macBroadcastMaxCwEnabled",
        "mac_broadcast_max_cw_enabled",
        "instance",
        {},
        "fset",
    )
    def mac_broadcast_max_cw_enabled(self, value):
        """Execute the mac broadcast max cw enabled operation using the supplied protocol state."""
        self.__macBroadcastMaxCwEnabled = value

    macBroadcastMaxCwEnabled = _deprecated_property(
        mac_broadcast_max_cw_enabled,
        "macBroadcastMaxCwEnabled",
        "mac_broadcast_max_cw_enabled",
    )

    @property
    @_canonical_api("macTransmitAtten", "mac_transmit_atten", "instance", {}, "fget")
    def mac_transmit_atten(self):
        """Attenuation of the output level in dB."""
        return self.__macTransmitAtten

    @mac_transmit_atten.setter
    @_canonical_api("macTransmitAtten", "mac_transmit_atten", "instance", {}, "fset")
    def mac_transmit_atten(self, value):
        """Execute the mac transmit atten operation using the supplied protocol state."""
        self.__macTransmitAtten = value

    macTransmitAtten = _deprecated_property(
        mac_transmit_atten, "macTransmitAtten", "mac_transmit_atten"
    )

    @property
    @_canonical_api("macPosTable", "mac_pos_table", "instance", {}, "fget")
    def mac_pos_table(self):
        """The neighbour table contains some information

        about all the devices within the POS of the device."""
        return self.__macPosTable

    @mac_pos_table.setter
    @_canonical_api("macPosTable", "mac_pos_table", "instance", {}, "fset")
    def mac_pos_table(self, value):
        """Execute the mac pos table operation using the supplied protocol state."""
        self.__macPosTable = value

    macPosTable = _deprecated_property(mac_pos_table, "macPosTable", "mac_pos_table")

    @property
    @_canonical_api(
        "macDuplicateDetectionTtl",
        "mac_duplicate_detection_ttl",
        "instance",
        {},
        "fget",
    )
    def mac_duplicate_detection_ttl(self):
        """Duplicate frame detection time in seconds."""
        return self.__macDuplicateDetectionTtl

    @mac_duplicate_detection_ttl.setter
    @_canonical_api(
        "macDuplicateDetectionTtl",
        "mac_duplicate_detection_ttl",
        "instance",
        {},
        "fset",
    )
    def mac_duplicate_detection_ttl(self, value):
        """Execute the mac duplicate detection ttl operation using the supplied protocol state."""
        self.__macDuplicateDetectionTtl = value

    macDuplicateDetectionTtl = _deprecated_property(
        mac_duplicate_detection_ttl,
        "macDuplicateDetectionTtl",
        "mac_duplicate_detection_ttl",
    )

    @_canonical_api("getValues", "get_values", "instance", {}, "method")
    def get_values(self):
        """Returns attributes as an array.

        Returns:
            Collection of COSEM object values."""
        return (
            self.logical_name,
            self.__shortAddress,
            self.__rcCoord,
            self.__panId,
            self.__keyTable,
            self.__frameCounter,
            self.__toneMask,
            self.__tmrTtl,
            self.__maxFrameRetries,
            self.__neighbourTableEntryTtl,
            self.__neighbourTable,
            self.__highPriorityWindowSize,
            self.__cscmFairnessLimit,
            self.__beaconRandomizationWindowLength,
            self.__a,
            self.__k,
            self.__minCwAttempts,
            self.__cenelecLegacyMode,
            self.__fccLegacyMode,
            self.__maxBe,
            self.__maxCsmaBackoffs,
            self.__minBe,
            self.__macBroadcastMaxCwEnabled,
            self.__macTransmitAtten,
            self.__macPosTable,
            self.__macDuplicateDetectionTtl,
        ) + (
            (
                self.mac_pos_recent_entry_threshold,
                self.mac_pos_recent_entries,
                self.mac_preamble_length,
            )
            if self.version >= 4
            else ()
        )

    getValues = _deprecated_method(get_values, "getValues", "get_values")

    @_canonical_api(
        "getNeighbourTableEntry", "get_neighbour_table_entry", "instance", {}, "method"
    )
    def get_neighbour_table_entry(self, client, address):
        """Retrieves the MAC neighbour table.

        Parameters:
            client: DLMS client.
            address: MAC short address

        Returns:
            Generated bytes."""
        return client.method(self, 1, address)

    getNeighbourTableEntry = _deprecated_method(
        get_neighbour_table_entry, "getNeighbourTableEntry", "get_neighbour_table_entry"
    )

    @_canonical_api(
        "parseNeighbourTableEntry",
        "parse_neighbour_table_entry",
        "instance",
        {},
        "method",
    )
    def parse_neighbour_table_entry(self, reply):
        """Parse neighbour table entry.

        Parameters:
            reply: Received reply

        Returns:"""
        info = _GXDataInfo()
        value = _GXCommon.get_data(None, reply, info)
        return self.__parseNeighbourTableEntry(value)

    parseNeighbourTableEntry = _deprecated_method(
        parse_neighbour_table_entry,
        "parseNeighbourTableEntry",
        "parse_neighbour_table_entry",
    )

    @_canonical_api("getPosTableEntry", "get_pos_table_entry", "instance", {}, "method")
    def get_pos_table_entry(self, client, address):
        """Retrieves the mac POS table.

        Parameters:
            client: DLMS client.
            address: MAC short address

        Returns:
            Generated bytes."""
        return client.method(self, 2, address)

    getPosTableEntry = _deprecated_method(
        get_pos_table_entry, "getPosTableEntry", "get_pos_table_entry"
    )

    @_canonical_api(
        "parsePosTableEntry", "parse_pos_table_entry", "instance", {}, "method"
    )
    def parse_pos_table_entry(self, reply):
        """Parse MAC POS tables.

        Parameters:
            reply: Received reply

        Returns:"""
        info = _GXDataInfo()
        value = _GXCommon.get_data(None, reply, info)
        return self.__parsePosTableEntry(value)

    parsePosTableEntry = _deprecated_method(
        parse_pos_table_entry, "parsePosTableEntry", "parse_pos_table_entry"
    )

    @_canonical_api("getNames", "get_names", "instance", {}, "method")
    def get_names(self):
        """Return display labels in COSEM attribute-index order."""
        return (
            _GXLocalizer.gettext("Logical name"),
            _GXLocalizer.gettext("MAC short address"),
            _GXLocalizer.gettext("MAC rc coord"),
            _GXLocalizer.gettext("MAC panid"),
            _GXLocalizer.gettext("MAC key table"),
            _GXLocalizer.gettext("MAC frame counter"),
            _GXLocalizer.gettext("MAC tone mask"),
            _GXLocalizer.gettext("MAC tmr ttl"),
            _GXLocalizer.gettext("MAC max frame retries"),
            _GXLocalizer.gettext("MAC neighbour table entry ttl"),
            _GXLocalizer.gettext("MAC neighbour table"),
            _GXLocalizer.gettext("MAC high priority window size"),
            _GXLocalizer.gettext("MAC CSCM fairness limit"),
            _GXLocalizer.gettext("MAC beacon randomization window length"),
            _GXLocalizer.gettext("MAC a"),
            _GXLocalizer.gettext("MAC k"),
            _GXLocalizer.gettext("MAC min cw attempts"),
            _GXLocalizer.gettext("MAC cenelec legacy mode"),
            _GXLocalizer.gettext("MAC fcclegacy mode"),
            _GXLocalizer.gettext("MAC max be"),
            _GXLocalizer.gettext("MAC max csma backoffs"),
            _GXLocalizer.gettext("MAC min be"),
            _GXLocalizer.gettext("MAC broadcast max cw enabled"),
            _GXLocalizer.gettext("MAC transmit atten"),
            _GXLocalizer.gettext("MAC pos table"),
            _GXLocalizer.gettext("MAC duplicate detection ttl"),
        ) + (
            (
                _GXLocalizer.gettext("Mac pos recent entry threshold"),
                _GXLocalizer.gettext("Mac pos recent entries"),
                _GXLocalizer.gettext("Mac preamble length"),
            )
            if self.version >= 4
            else ()
        )

    getNames = _deprecated_method(get_names, "getNames", "get_names")

    @_canonical_api("getMethodNames", "get_method_names", "instance", {}, "method")
    def get_method_names(self):
        """Return display labels in COSEM method-index order."""
        return (
            _GXLocalizer.gettext("MAC get neighbour table entry"),
            _GXLocalizer.gettext("MAC get pos tableentry"),
        )

    getMethodNames = _deprecated_method(
        get_method_names, "getMethodNames", "get_method_names"
    )

    @_canonical_api("getDataType", "get_data_type", "instance", {}, "method")
    def get_data_type(self, index):
        """Return the DLMS wire type of the requested attribute or value."""
        if self.version >= 4:
            if index == 27:
                return DataType.UINT8
            if index == 28:
                return DataType.UINT16
            if index == 29:
                return DataType.UINT8
        if index == 1:
            ret = DataType.OCTET_STRING
        elif index == 2:
            ret = DataType.UINT16
        elif index == 3:
            ret = DataType.UINT16
        elif index == 4:
            ret = DataType.UINT16
        elif index == 5:
            ret = DataType.ARRAY
        elif index == 6:
            ret = DataType.UINT32
        elif index == 7:
            ret = DataType.BITSTRING
        elif index == 8:
            ret = DataType.UINT8
        elif index == 9:
            ret = DataType.UINT8
        elif index == 10:
            ret = DataType.UINT8
        elif index == 11:
            ret = DataType.ARRAY
        elif index == 12:
            ret = DataType.UINT8
        elif index == 13:
            ret = DataType.UINT8
        elif index == 14:
            ret = DataType.UINT8
        elif index == 15:
            ret = DataType.UINT8
        elif index == 16:
            ret = DataType.UINT8
        elif index == 17:
            ret = DataType.UINT8
        elif index == 18:
            ret = DataType.UINT8
        elif index == 19:
            ret = DataType.UINT8
        elif index == 20:
            ret = DataType.UINT8
        elif index == 21:
            ret = DataType.UINT8
        elif index == 22:
            ret = DataType.UINT8
        elif index == 23:
            ret = DataType.BOOLEAN
        elif index == 24:
            ret = DataType.UINT8
        elif index == 25:
            ret = DataType.ARRAY
        elif index == 26:
            ret = DataType.UINT8
        else:
            raise ValueError("GetDataType failed. Invalid attribute index.")
        return ret

    getDataType = _deprecated_method(get_data_type, "getDataType", "get_data_type")

    def __loadKeyTable(self, reader):
        """Restore the key table entries from their persisted representation."""
        self.__keyTable.clear()
        if reader.is_start_element("KeyTable", True):
            while reader.is_start_element("Item", True):
                k = reader.read_element_content_as_int("Key")
                d = GXByteBuffer.hex_to_bytes(
                    reader.read_element_content_as_string("Data")
                )
                self.__keyTable.append((k, d))
            reader.read_end_element("KeyTable")

    def __loadNeighbourTable(self, reader):
        """Restore the neighbour table entries from their persisted representation."""
        self.__neighbourTable.clear()
        if reader.is_start_element("NeighbourTable", True):
            while reader.is_start_element("Item", True):
                it = GXDLMSNeighbourTable()
                it.short_address = reader.read_element_content_as_int("ShortAddress")
                it.enabled = reader.read_element_content_as_int("Enabled") != 0
                it.tone_map = reader.read_element_content_as_string("ToneMap")
                it.modulation = Modulation(
                    reader.read_element_content_as_int("Modulation")
                )
                it.tx_gain = reader.read_element_content_as_int("TxGain")
                it.tx_res = GainResolution(reader.read_element_content_as_int("TxRes"))
                it.tx_coeff = reader.read_element_content_as_string("TxCoeff")
                it.lqi = reader.read_element_content_as_int("Lqi")
                it.phase_differential = reader.read_element_content_as_int(
                    "PhaseDifferential"
                )
                it.tmrValidTime = reader.read_element_content_as_int("TMRValidTime")
                it.neighbour_valid_time = reader.read_element_content_as_int(
                    "NeighbourValidTime"
                )
                self.__neighbourTable.append(it)
            reader.read_end_element("NeighbourTable")

    def __loadMacPosTable(self, reader):
        """Restore the mac pos table entries from their persisted representation."""
        self.__macPosTable.clear()
        if reader.is_start_element("MacPosTable", True):
            while reader.is_start_element("Item", True):
                it = GXDLMSMacPosTable()
                it.short_address = reader.read_element_content_as_int("ShortAddress")
                it.lqi = reader.read_element_content_as_int("LQI")
                it.valid_time = reader.read_element_content_as_int("ValidTime")
                self.__macPosTable.append(it)
            reader.read_end_element("MacPosTable")

    def load(self, reader):
        """Restore COSEM attributes from the supplied Gurux XML reader."""
        self.__shortAddress = reader.read_element_content_as_int("ShortAddress")
        self.__rcCoord = reader.read_element_content_as_int("RcCoord")
        self.__panId = reader.read_element_content_as_int("PANId")
        self.__loadKeyTable(reader)
        self.__frameCounter = reader.read_element_content_as_int("FrameCounter")
        self.__toneMask = reader.read_element_content_as_string("ToneMask")
        self.__tmrTtl = reader.read_element_content_as_int("TmrTtl")
        self.__maxFrameRetries = reader.read_element_content_as_int("MaxFrameRetries")
        self.__neighbourTableEntryTtl = reader.read_element_content_as_int(
            "NeighbourTableEntryTtl"
        )
        self.__loadNeighbourTable(reader)
        self.__highPriorityWindowSize = reader.read_element_content_as_int(
            "HighPriorityWindowSize"
        )
        self.__cscmFairnessLimit = reader.read_element_content_as_int(
            "CscmFairnessLimit"
        )
        self.__beaconRandomizationWindowLength = reader.read_element_content_as_int(
            "BeaconRandomizationWindowLength"
        )
        self.__a = reader.read_element_content_as_int("A")
        self.__k = reader.read_element_content_as_int("K")
        self.__minCwAttempts = reader.read_element_content_as_int("MinCwAttempts")
        self.__cenelecLegacyMode = reader.read_element_content_as_int(
            "CenelecLegacyMode"
        )
        self.__fccLegacyMode = reader.read_element_content_as_int("FccLegacyMode")
        self.__maxBe = reader.read_element_content_as_int("MaxBe")
        self.__maxCsmaBackoffs = reader.read_element_content_as_int("MaxCsmaBackoffs")
        self.__minBe = reader.read_element_content_as_int("MinBe")
        self.__macBroadcastMaxCwEnabled = (
            reader.read_element_content_as_int("MacBroadcastMaxCwEnabled") != 0
        )
        self.__macTransmitAtten = reader.read_element_content_as_int("MacTransmitAtten")
        self.__loadMacPosTable(reader)
        self.__macDuplicateDetectionTtl = reader.read_element_content_as_int(
            "MacDuplicateDetectionTtl"
        )

    def __saveKeyTable(self, writer):
        """Write the key table entries to their persisted representation."""
        writer.write_start_element("KeyTable")
        if self.__keyTable:
            for k, v in self.__keyTable:
                writer.write_start_element("Item")
                writer.write_element_string("Key", k)
                writer.write_element_string("Data", GXByteBuffer.hex(v))
                writer.write_end_element()
        writer.write_end_element()  # KeyTable

    def __saveNeighbourTable(self, writer):
        """Write the neighbour table entries to their persisted representation."""
        writer.write_start_element("NeighbourTable")
        if self.__neighbourTable:
            for it in self.__neighbourTable:
                writer.write_start_element("Item")
                writer.write_element_string("ShortAddress", it.short_address)
                writer.write_element_string("Enabled", it.enabled)
                writer.write_element_string("ToneMap", it.tone_map)
                writer.write_element_string("Modulation", it.modulation)
                writer.write_element_string("TxGain", it.tx_gain)
                writer.write_element_string("TxRes", it.tx_res)
                writer.write_element_string("TxCoeff", it.tx_coeff)
                writer.write_element_string("Lqi", it.lqi)
                writer.write_element_string(
                    "PhaseDifferential",
                    it.phase_differential,
                )
                writer.write_element_string("TMRValidTime", it.tmrValidTime)
                writer.write_element_string(
                    "NeighbourValidTime",
                    it.neighbour_valid_time,
                )
                writer.write_end_element()
        writer.write_end_element()  # NeighbourTable

    def __saveMacPosTable(self, writer):
        """Write the mac pos table entries to their persisted representation."""
        writer.write_start_element("MacPosTable")
        if self.__macPosTable:
            for it in self.__macPosTable:
                writer.write_start_element("Item")
                writer.write_element_string("ShortAddress", it.short_address)
                writer.write_element_string("LQI", it.lqi)
                writer.write_element_string("ValidTime", it.valid_time)
                writer.write_end_element()
        writer.write_end_element()  # MacPosTable

    def save(self, writer):
        """Write the current COSEM attributes to the supplied Gurux XML writer."""
        writer.write_element_string("ShortAddress", self.__shortAddress)
        writer.write_element_string("RcCoord", self.__rcCoord)
        writer.write_element_string("PANId", self.__panId)
        self.__saveKeyTable(writer)
        writer.write_element_string("FrameCounter", self.__frameCounter)
        writer.write_element_string("ToneMask", self.__toneMask)
        writer.write_element_string("TmrTtl", self.__tmrTtl)
        writer.write_element_string("MaxFrameRetries", self.__maxFrameRetries)
        writer.write_element_string(
            "NeighbourTableEntryTtl", self.__neighbourTableEntryTtl
        )
        self.__saveNeighbourTable(writer)
        writer.write_element_string(
            "HighPriorityWindowSize", self.__highPriorityWindowSize
        )
        writer.write_element_string("CscmFairnessLimit", self.__cscmFairnessLimit)
        writer.write_element_string(
            "BeaconRandomizationWindowLength", self.__beaconRandomizationWindowLength
        )
        writer.write_element_string("A", self.__a)
        writer.write_element_string("K", self.__k)
        writer.write_element_string("MinCwAttempts", self.__minCwAttempts)
        writer.write_element_string("CenelecLegacyMode", self.__cenelecLegacyMode)
        writer.write_element_string("FccLegacyMode", self.__fccLegacyMode)
        writer.write_element_string("MaxBe", self.__maxBe)
        writer.write_element_string("MaxCsmaBackoffs", self.__maxCsmaBackoffs)
        writer.write_element_string("MinBe", self.__minBe)
        writer.write_element_string(
            "MacBroadcastMaxCwEnabled", self.__macBroadcastMaxCwEnabled
        )
        writer.write_element_string("MacTransmitAtten", self.__macTransmitAtten)
        self.__saveMacPosTable(writer)
        writer.write_element_string(
            "MacDuplicateDetectionTtl", self.__macDuplicateDetectionTtl
        )

    logical_name, logicalName = _migrated_attribute("logicalName", "logical_name")
