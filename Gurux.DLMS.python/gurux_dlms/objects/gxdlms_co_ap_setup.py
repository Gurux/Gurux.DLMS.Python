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
"""COSEM interface class 152: CoAPSetup."""

from ._cosem_support import _CosemObject, _alias
from .GXDLMSObject import GXDLMSObject
from ..enums import DataType, ObjectType


class GXDLMSCoAPSetup(_CosemObject):
    """Implement CoAPSetup attributes and protocol serialization.

    Fields use snake_case; camelCase properties delegate with a
    DeprecationWarning. See the migration guide for interface aliases.
    """

    _ATTRIBUTES = (
        ("udp_reference", "UdpReference", "reference"),
        ("ack_timeout", "AckTimeout", DataType.UINT16),
        ("ack_random_factor", "AckRandomFactor", DataType.UINT16),
        ("max_retransmit", "MaxRetransmit", DataType.UINT16),
        ("n_start", "NStart", DataType.UINT16),
        ("delay_ack_timeout", "DelayAckTimeout", DataType.UINT16),
        ("exponential_back_off", "ExponentialBackOff", DataType.UINT16),
        ("probing_rate", "ProbingRate", DataType.UINT16),
        ("co_ap_uri_path", "CoAPUriPath", "text"),
        ("transport_mode", "TransportMode", DataType.ENUM),
        ("wrapper_version", "WrapperVersion", DataType.NONE),
        ("token_length", "TokenLength", DataType.UINT8),
    )
    """Attribute field names, XML tags and nested AXDR types."""
    _METHODS = ()
    """Action labels in protocol index order."""
    _MAX_VERSION = 0
    """Highest supported interface version."""

    _XML_FIELDS = (
        ("UdpReference", "udp_reference", "named", None),
        ("AckTimeout", "ack_timeout", "named", None),
        ("AckRandomFactor", "ack_random_factor", "named", None),
        ("MaxRetransmit", "max_retransmit", "named", None),
        ("NStart", "n_start", "named", None),
        ("DelayAckTimeout", "delay_ack_timeout", "named", None),
        ("ExponentialBackOff", "exponential_back_off", "named", None),
        ("ProbingRate", "probing_rate", "named", None),
        ("CoAPUriPath", "co_ap_uri_path", "named", None),
        ("TransportMode", "transport_mode", "named", None),
        ("WrapperVersion", "wrapper_version", "typed", None),
        ("TokenLength", "token_length", "named", None),
    )
    """Reference XML tags, canonical field paths and serialization modes."""

    def __init__(self, ln: str = "0.0.25.16.0.255", sn: int = 0) -> None:
        """Initialize protocol defaults.

        Args:
            ln: Six-component OBIS logical name, or None for an unassigned name.
            sn: Base address for short-name referencing; zero for logical names.
        """
        GXDLMSObject.__init__(self, ObjectType.COAP_SETUP, ln, sn)
        self.version = 0
        self.udp_reference = None
        self.ack_timeout = 0
        self.ack_random_factor = 0
        self.max_retransmit = 0
        self.n_start = 0
        self.delay_ack_timeout = 0
        self.exponential_back_off = 0
        self.probing_rate = 0
        self.co_ap_uri_path = ""
        self.transport_mode = 0
        self.wrapper_version = None
        self.token_length = 0

    udpReference = _alias("udp_reference", "udpReference")
    ackTimeout = _alias("ack_timeout", "ackTimeout")
    ackRandomFactor = _alias("ack_random_factor", "ackRandomFactor")
    maxRetransmit = _alias("max_retransmit", "maxRetransmit")
    nStart = _alias("n_start", "nStart")
    delayAckTimeout = _alias("delay_ack_timeout", "delayAckTimeout")
    exponentialBackOff = _alias("exponential_back_off", "exponentialBackOff")
    probingRate = _alias("probing_rate", "probingRate")
    coAPUriPath = _alias("co_ap_uri_path", "coAPUriPath")
    transportMode = _alias("transport_mode", "transportMode")
    wrapperVersion = _alias("wrapper_version", "wrapperVersion")
    tokenLength = _alias("token_length", "tokenLength")
