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
"""Public protocol APIs for GXLteNetworkParameters; obsolete spellings remain compatible."""

from .._api_migration import _canonical_api, _deprecated_property


# pylint: disable=too-many-instance-attributes
class GXLteNetworkParameters:
    """
    Network parameters for the LTE network
    """

    __t3402 = 0
    "T3402 timer in seconds."

    __t3412 = 0
    "T3412 timer in seconds."

    __t3412ext2 = 0
    "T3412ext2 timer in seconds."

    __t3324 = 0
    "Power saving mode active timer timer in 0,01 seconds."

    __teDRX = 0
    "Extended idle mode DRX cycle timer in 0,01 seconds."

    __tPTW = 0
    "DRX paging time window timer in seconds."

    __qRxlevMin = 0
    "The minimum required Rx level in the cell in dBm."

    __qRxlevMinCE = 0
    "The minimum required Rx level in enhanced coverage CE Mode A."

    __qRxLevMinCE1 = 0
    "The minimum required Rx level in enhanced coverage CE Mode B."

    @property
    def t3402(self):
        """
        T3402 timer in seconds.
        """
        return self.__t3402

    @t3402.setter
    def t3402(self, value):
        self.__t3402 = value

    @property
    def t3412(self):
        """
        T3412 timer in seconds.
        """
        return self.__t3412

    @t3412.setter
    def t3412(self, value):
        self.__t3412 = value

    @property
    def t3412ext2(self):
        """
        T3412ext2 timer in seconds.
        """
        return self.__t3412ext2

    @t3412ext2.setter
    def t3412ext2(self, value):
        self.__t3412ext2 = value

    @property
    def t3324(self):
        """
        Power saving mode active timer timer in 0,01 seconds.
        """
        return self.__t3324

    @t3324.setter
    def t3324(self, value):
        self.__t3324 = value

    @property
    @_canonical_api("teDRX", "te_drx", "instance", {}, "fget")
    def te_drx(self):
        """Extended idle mode DRX cycle timer in 0,01 seconds."""
        return self.__teDRX

    @te_drx.setter
    @_canonical_api("teDRX", "te_drx", "instance", {}, "fset")
    def te_drx(self, value):
        """Execute the te drx operation using the supplied protocol state."""
        self.__teDRX = value

    teDRX = _deprecated_property(te_drx, "teDRX", "te_drx")

    @property
    @_canonical_api("tPTW", "t_ptw", "instance", {}, "fget")
    def t_ptw(self):
        """DRX paging time window timer in seconds."""
        return self.__tPTW

    @t_ptw.setter
    @_canonical_api("tPTW", "t_ptw", "instance", {}, "fset")
    def t_ptw(self, value):
        """Execute the t ptw operation using the supplied protocol state."""
        self.__tPTW = value

    tPTW = _deprecated_property(t_ptw, "tPTW", "t_ptw")

    @property
    @_canonical_api("qRxlevMin", "q_rxlev_min", "instance", {}, "fget")
    def q_rxlev_min(self):
        """The minimum required Rx level in the cell in dBm."""
        return self.__qRxlevMin

    @q_rxlev_min.setter
    @_canonical_api("qRxlevMin", "q_rxlev_min", "instance", {}, "fset")
    def q_rxlev_min(self, value):
        """Execute the q rxlev min operation using the supplied protocol state."""
        self.__qRxlevMin = value

    qRxlevMin = _deprecated_property(q_rxlev_min, "qRxlevMin", "q_rxlev_min")

    @property
    @_canonical_api("qRxlevMinCE", "q_rxlev_min_ce", "instance", {}, "fget")
    def q_rxlev_min_ce(self):
        """The minimum required Rx level in enhanced coverage CE Mode A."""
        return self.__qRxlevMinCE

    @q_rxlev_min_ce.setter
    @_canonical_api("qRxlevMinCE", "q_rxlev_min_ce", "instance", {}, "fset")
    def q_rxlev_min_ce(self, value):
        """Execute the q rxlev min ce operation using the supplied protocol state."""
        self.__qRxlevMinCE = value

    qRxlevMinCE = _deprecated_property(q_rxlev_min_ce, "qRxlevMinCE", "q_rxlev_min_ce")

    @property
    @_canonical_api("qRxLevMinCE1", "q_rx_lev_min_ce1", "instance", {}, "fget")
    def q_rx_lev_min_ce1(self):
        """The minimum required Rx level in enhanced coverage CE Mode B."""
        return self.__qRxLevMinCE1

    @q_rx_lev_min_ce1.setter
    @_canonical_api("qRxLevMinCE1", "q_rx_lev_min_ce1", "instance", {}, "fset")
    def q_rx_lev_min_ce1(self, value):
        """Execute the q rx lev min ce1 operation using the supplied protocol state."""
        self.__qRxLevMinCE1 = value

    qRxLevMinCE1 = _deprecated_property(
        q_rx_lev_min_ce1, "qRxLevMinCE1", "q_rx_lev_min_ce1"
    )
