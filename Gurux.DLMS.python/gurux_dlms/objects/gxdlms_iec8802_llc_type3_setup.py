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
"""COSEM interface class 59: Iec8802LlcType3Setup."""

from ._cosem_support import _CosemObject, _alias
from .GXDLMSObject import GXDLMSObject
from ..enums import DataType, ObjectType


class GXDLMSIec8802LlcType3Setup(_CosemObject):
    """Implement Iec8802LlcType3Setup attributes and protocol serialization.

    Fields use snake_case; camelCase properties delegate with a
    DeprecationWarning. See the migration guide for interface aliases.
    """

    _ATTRIBUTES = (
        ("maximum_octets_a_cn_pdu", "MaximumOctetsACnPdu", DataType.UINT16),
        ("maximum_transmissions", "MaximumTransmissions", DataType.UINT8),
        ("acknowledgement_time", "AcknowledgementTime", DataType.UINT16),
        ("receive_lifetime", "ReceiveLifetime", DataType.UINT16),
        ("transmit_lifetime", "TransmitLifetime", DataType.UINT16),
    )
    """Attribute field names, XML tags and nested AXDR types."""
    _METHODS = ()
    """Action labels in protocol index order."""
    _MAX_VERSION = 0
    """Highest supported interface version."""

    _XML_FIELDS = (
        ("MaximumOctetsACnPdu", "maximum_octets_a_cn_pdu", "named", None),
        ("MaximumTransmissions", "maximum_transmissions", "named", None),
        ("AcknowledgementTime", "acknowledgement_time", "named", None),
        ("ReceiveLifetime", "receive_lifetime", "named", None),
        ("TransmitLifetime", "transmit_lifetime", "named", None),
    )
    """Reference XML tags, canonical field paths and serialization modes."""

    def __init__(self, ln: str = "0.0.27.2.0.255", sn: int = 0) -> None:
        """Initialize protocol defaults.

        Args:
            ln: Six-component OBIS logical name, or None for an unassigned name.
            sn: Base address for short-name referencing; zero for logical names.
        """
        GXDLMSObject.__init__(self, ObjectType.IEC8802_LLC_TYPE3_SETUP, ln, sn)
        self.version = 0
        self.maximum_octets_a_cn_pdu = 0
        self.maximum_transmissions = 0
        self.acknowledgement_time = 0
        self.receive_lifetime = 0
        self.transmit_lifetime = 0

    maximumOctetsACnPdu = _alias("maximum_octets_a_cn_pdu", "maximumOctetsACnPdu")
    maximumTransmissions = _alias("maximum_transmissions", "maximumTransmissions")
    acknowledgementTime = _alias("acknowledgement_time", "acknowledgementTime")
    receiveLifetime = _alias("receive_lifetime", "receiveLifetime")
    transmitLifetime = _alias("transmit_lifetime", "transmitLifetime")
