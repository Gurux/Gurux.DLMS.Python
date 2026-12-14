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
"""Public protocol APIs for GXDLMSNeighbourTable; obsolete spellings remain compatible."""

from .._api_migration import _canonical_api, _deprecated_property

from gurux_dlms.objects.enums.GainResolution import GainResolution
from gurux_dlms.objects.enums.Modulation import Modulation


# pylint: disable=too-many-instance-attributes
class GXDLMSNeighbourTable:
    """
    The neighbour table contains information about all the devices within the POS of the device
    """

    __shortAddress = None
    "MAC Short Address of the node."

    __enabled = None
    "Is Payload Modulation scheme used."

    __toneMap = ""
    "Frequency sub-band can be used for communication with the device."

    __modulation = Modulation.ROBUST_MODE
    "Modulation type."

    __txGain = None
    "Tx Gain."

    __txRes = GainResolution.D_B6
    "Tx Gain resolution."

    __txCoeff = ""
    "Transmitter gain for each group of tones represented by one valid bit of the tone map."

    __lqi = 0
    "Link Quality Indicator."

    __phaseDifferential = None
    "Phase difference in multiples of 60 degrees between the mains phase of the local node and the neighbour node."

    __tMRValidTime = 0
    "Remaining time in minutes until which the tone map response parameters in the neighbour table are considered valid."

    __neighbourValidTime = 0
    "Remaining time in minutes until which this entry in the neighbour table is considered valid."

    @property
    @_canonical_api("shortAddress", "short_address", "instance", {}, "fget")
    def short_address(self):
        """MAC Short Address of the node."""
        return self.__shortAddress

    @short_address.setter
    @_canonical_api("shortAddress", "short_address", "instance", {}, "fset")
    def short_address(self, value):
        """Execute the short address operation using the supplied protocol state."""
        self.__shortAddress = value

    shortAddress = _deprecated_property(short_address, "shortAddress", "short_address")

    @property
    def enabled(self):
        """
        Is Payload Modulation scheme used.
        """
        return self.__enabled

    @enabled.setter
    def enabled(self, value):
        self.__enabled = value

    @property
    @_canonical_api("toneMap", "tone_map", "instance", {}, "fget")
    def tone_map(self):
        """Frequency sub-band can be used for communication with the device."""
        return self.__toneMap

    @tone_map.setter
    @_canonical_api("toneMap", "tone_map", "instance", {}, "fset")
    def tone_map(self, value):
        """Execute the tone map operation using the supplied protocol state."""
        self.__toneMap = value

    toneMap = _deprecated_property(tone_map, "toneMap", "tone_map")

    @property
    def modulation(self):
        """
        Modulation type.
        """
        return self.__modulation

    @modulation.setter
    def modulation(self, value):
        self.__modulation = value

    @property
    @_canonical_api("txGain", "tx_gain", "instance", {}, "fget")
    def tx_gain(self):
        """Tx Gain."""
        return self.__txGain

    @tx_gain.setter
    @_canonical_api("txGain", "tx_gain", "instance", {}, "fset")
    def tx_gain(self, value):
        """Execute the tx gain operation using the supplied protocol state."""
        self.__txGain = value

    txGain = _deprecated_property(tx_gain, "txGain", "tx_gain")

    @property
    @_canonical_api("txRes", "tx_res", "instance", {}, "fget")
    def tx_res(self):
        """Tx Gain resolution."""
        return self.__txRes

    @tx_res.setter
    @_canonical_api("txRes", "tx_res", "instance", {}, "fset")
    def tx_res(self, value):
        """Execute the tx res operation using the supplied protocol state."""
        self.__txRes = value

    txRes = _deprecated_property(tx_res, "txRes", "tx_res")

    @property
    @_canonical_api("txCoeff", "tx_coeff", "instance", {}, "fget")
    def tx_coeff(self):
        """Transmitter gain for each group of tones represented by one valid bit of the tone map."""
        return self.__txCoeff

    @tx_coeff.setter
    @_canonical_api("txCoeff", "tx_coeff", "instance", {}, "fset")
    def tx_coeff(self, value):
        """Execute the tx coeff operation using the supplied protocol state."""
        self.__txCoeff = value

    txCoeff = _deprecated_property(tx_coeff, "txCoeff", "tx_coeff")

    @property
    def lqi(self):
        """
        Link Quality Indicator.
        """
        return self.__lqi

    @lqi.setter
    def lqi(self, value):
        self.__lqi = value

    @property
    @_canonical_api("phaseDifferential", "phase_differential", "instance", {}, "fget")
    def phase_differential(self):
        """Phase difference in multiples of 60 degrees between the mains phase of the local node and the neighbour node."""
        return self.__phaseDifferential

    @phase_differential.setter
    @_canonical_api("phaseDifferential", "phase_differential", "instance", {}, "fset")
    def phase_differential(self, value):
        """Execute the phase differential operation using the supplied protocol state."""
        self.__phaseDifferential = value

    phaseDifferential = _deprecated_property(
        phase_differential, "phaseDifferential", "phase_differential"
    )

    @property
    @_canonical_api("tMRValidTime", "t_mr_valid_time", "instance", {}, "fget")
    def t_mr_valid_time(self):
        """Remaining time in minutes until which the tone map response parameters in the neighbour table are considered valid."""
        return self.__tMRValidTime

    @t_mr_valid_time.setter
    @_canonical_api("tMRValidTime", "t_mr_valid_time", "instance", {}, "fset")
    def t_mr_valid_time(self, value):
        """Execute the t mrvalid time operation using the supplied protocol state."""
        self.__tMRValidTime = value

    tMRValidTime = _deprecated_property(
        t_mr_valid_time, "tMRValidTime", "t_mr_valid_time"
    )

    @property
    @_canonical_api(
        "neighbourValidTime", "neighbour_valid_time", "instance", {}, "fget"
    )
    def neighbour_valid_time(self):
        """Remaining time in minutes until which this entry in the neighbour table is considered valid."""
        return self.__neighbourValidTime

    @neighbour_valid_time.setter
    @_canonical_api(
        "neighbourValidTime", "neighbour_valid_time", "instance", {}, "fset"
    )
    def neighbour_valid_time(self, value):
        """Execute the neighbour valid time operation using the supplied protocol state."""
        self.__neighbourValidTime = value

    neighbourValidTime = _deprecated_property(
        neighbour_valid_time, "neighbourValidTime", "neighbour_valid_time"
    )
