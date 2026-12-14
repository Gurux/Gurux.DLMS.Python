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
"""Native DLMS physical and datagram interface identifiers."""

from ..GXIntEnum import GXIntEnum

class InterfaceType(GXIntEnum):
    """InterfaceType enumerates the usable types of connection in GuruxDLMS."""
    #pylint: disable=too-few-public-methods

    # General interface type is used for meters that support IEC 62056-46 Data link layer using HDLC protocol.
    HDLC = 0
    # Network interface type is used for meters that support IEC 62056-47 COSEM transport layers for IPv4 networks.
    WRAPPER = 1
    # Plain PDU is returned.
    PDU = 2
    # EN 13757-4/-5 Wireless M-Bus profile is used.
    WIRELESS_MBUS = 3
    # IEC 62056-21 E-Mode is used to initialize communication before moving to HDLC protocol.
    HDLC_WITH_MODE_E = 4
    #PLC Logical link control (LLC) profile is used with IEC 61334-4-32 connectionless LLC sublayer.
    PLC = 5
    # PLC Logical link control (LLC) profile is used with HDLC.
    PLC_HDLC = 6
    # LowPower Wide Area Networks (LPWAN) profile is used.
    LPWAN = 7
    # Wi-SUN FAN mesh network is used.
    WI_SUN = 8
    # OFDM PLC PRIME is defined in IEC 62056-8-4.
    PLC_PRIME = 9
    # EN 13757-2 wired (twisted pair based) M-Bus scheme is used.
    WIRED_MBUS = 10

    # SMS short wrapper scheme.
    SMS = 11
    # PRIME data concentrator wrapper.
    PRIME_DC_WRAPPER = 12
    # RFC 7252 CoAP datagrams carrying DLMS PDUs.
    COAP = 13
