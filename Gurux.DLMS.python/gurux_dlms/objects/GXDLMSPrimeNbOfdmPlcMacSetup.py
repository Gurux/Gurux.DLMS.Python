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
"""Public protocol APIs for GXDLMSPrimeNbOfdmPlcMacSetup; obsolete spellings remain compatible."""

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
class GXDLMSPrimeNbOfdmPlcMacSetup(GXDLMSObject, IGXDLMSBase):
    """
    Online help:
    http://www.gurux.fi/Gurux.DLMS.Objects.GXDLMSPrimeNbOfdmPlcMacSetup
    """

    def __init__(self, ln="0.0.28.2.0.255", sn=0):
        """
        Constructor.

        ln : Logical Name of the object.
        sn : Short Name of the object.
        """
        GXDLMSObject.__init__(self, ObjectType.PRIME_NB_OFDM_PLC_MAC_SETUP, ln, sn)
        # PIB attribute 0x0010.
        self.mac_min_switch_search_time = 0
        # PIB attribute 0x0011.
        self.mac_max_promotion_pdu = 0
        # PIB attribute 0x0012.
        self.mac_promotion_pdu_tx_period = 0
        # PIB attribute 0x0013.
        self.mac_beacons_per_frame = 0
        # PIB attribute 0x0014.
        self.mac_scp_max_tx_attempts = 0
        # PIB attribute 0x0015.
        self.mac_ctl_re_tx_timer = 0
        # PIB attribute 0x0018.
        self.mac_max_ctl_re_tx = 0

    @_canonical_api("getValues", "get_values", "instance", {}, "method")
    def get_values(self):
        """Return native COSEM attribute values in protocol index order."""
        return [
            self.logical_name,
            self.mac_min_switch_search_time,
            self.mac_max_promotion_pdu,
            self.mac_promotion_pdu_tx_period,
            self.mac_beacons_per_frame,
            self.mac_scp_max_tx_attempts,
            self.mac_ctl_re_tx_timer,
            self.mac_max_ctl_re_tx,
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
        #  MacMinSwitchSearchTime
        if all_ or self.can_read(2):
            attributes.append(2)
        #  MacMaxPromotionPdu
        if all_ or self.can_read(3):
            attributes.append(3)
        #  MacPromotionPduTxPeriod
        if all_ or self.can_read(4):
            attributes.append(4)
        #  MacBeaconsPerFrame
        if all_ or self.can_read(5):
            attributes.append(5)
        #  MacScpMaxTxAttempts
        if all_ or self.can_read(6):
            attributes.append(6)
        #  MacCtlReTxTimer
        if all_ or self.can_read(7):
            attributes.append(7)
        #  MacMaxCtlReTx
        if all_ or self.can_read(8):
            attributes.append(8)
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
            _GXLocalizer.gettext("MAC min switch search time"),
            _GXLocalizer.gettext("MAC max promotion pdu"),
            _GXLocalizer.gettext("MAC promotion pdu tx period"),
            _GXLocalizer.gettext("MAC beacons per frame"),
            _GXLocalizer.gettext("MAC scp max tx attempts"),
            _GXLocalizer.gettext("MAC ctl re tx timer"),
            _GXLocalizer.gettext("MAC max ctl re tx"),
        )

    getNames = _deprecated_method(get_names, "getNames", "get_names")

    @_canonical_api("getDataType", "get_data_type", "instance", {}, "method")
    def get_data_type(self, index):
        """Return the DLMS wire type of the requested attribute or value."""
        if index == 1:
            return DataType.OCTET_STRING
        if index in (2, 3, 4, 5, 6, 7, 8):
            return DataType.UINT8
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
            ret = self.mac_min_switch_search_time
        elif e.index == 3:
            ret = self.mac_max_promotion_pdu
        elif e.index == 4:
            ret = self.mac_promotion_pdu_tx_period
        elif e.index == 5:
            ret = self.mac_beacons_per_frame
        elif e.index == 6:
            ret = self.mac_scp_max_tx_attempts
        elif e.index == 7:
            ret = self.mac_ctl_re_tx_timer
        elif e.index == 8:
            ret = self.mac_max_ctl_re_tx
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
            self.mac_min_switch_search_time = e.value
        elif e.index == 3:
            self.mac_max_promotion_pdu = e.value
        elif e.index == 4:
            self.mac_promotion_pdu_tx_period = e.value
        elif e.index == 5:
            self.mac_beacons_per_frame = e.value
        elif e.index == 6:
            self.mac_scp_max_tx_attempts = e.value
        elif e.index == 7:
            self.mac_ctl_re_tx_timer = e.value
        elif e.index == 8:
            self.mac_max_ctl_re_tx = e.value
        else:
            e.error = ErrorCode.READ_WRITE_DENIED

    setValue = _deprecated_method(set_value, "setValue", "set_value")

    def load(self, reader):
        """Restore COSEM attributes from the supplied Gurux XML reader."""
        self.mac_min_switch_search_time = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("MacMinSwitchSearchTime")
        self.mac_max_promotion_pdu = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("MacMaxPromotionPdu")
        self.mac_promotion_pdu_tx_period = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("MacPromotionPduTxPeriod")
        self.mac_beacons_per_frame = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("MacBeaconsPerFrame")
        self.mac_scp_max_tx_attempts = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("MacScpMaxTxAttempts")
        self.mac_ctl_re_tx_timer = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("MacCtlReTxTimer")
        self.mac_max_ctl_re_tx = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("MacMaxCtlReTx")

    def save(self, writer):
        """Write the current COSEM attributes to the supplied Gurux XML writer."""
        _api_value(writer, "write_element_string", "writeElementString")(
            "MacMinSwitchSearchTime", self.mac_min_switch_search_time
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "MacMaxPromotionPdu", self.mac_max_promotion_pdu
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "MacPromotionPduTxPeriod", self.mac_promotion_pdu_tx_period
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "MacBeaconsPerFrame", self.mac_beacons_per_frame
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "MacScpMaxTxAttempts", self.mac_scp_max_tx_attempts
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "MacCtlReTxTimer", self.mac_ctl_re_tx_timer
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "MacMaxCtlReTx", self.mac_max_ctl_re_tx
        )

    logical_name, logicalName = _migrated_attribute("logicalName", "logical_name")
    mac_beacons_per_frame, macBeaconsPerFrame = _migrated_attribute(
        "macBeaconsPerFrame", "mac_beacons_per_frame"
    )
    mac_ctl_re_tx_timer, macCtlReTxTimer = _migrated_attribute(
        "macCtlReTxTimer", "mac_ctl_re_tx_timer"
    )
    mac_max_ctl_re_tx, macMaxCtlReTx = _migrated_attribute(
        "macMaxCtlReTx", "mac_max_ctl_re_tx"
    )
    mac_max_promotion_pdu, macMaxPromotionPdu = _migrated_attribute(
        "macMaxPromotionPdu", "mac_max_promotion_pdu"
    )
    mac_min_switch_search_time, macMinSwitchSearchTime = _migrated_attribute(
        "macMinSwitchSearchTime", "mac_min_switch_search_time"
    )
    mac_promotion_pdu_tx_period, macPromotionPduTxPeriod = _migrated_attribute(
        "macPromotionPduTxPeriod", "mac_promotion_pdu_tx_period"
    )
    mac_scp_max_tx_attempts, macScpMaxTxAttempts = _migrated_attribute(
        "macScpMaxTxAttempts", "mac_scp_max_tx_attempts"
    )
