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
"""COSEM interface class 76: MBusPortSetup."""

from ._cosem_support import _CosemObject, _alias
from ..enums import DataType, ObjectType


# pylint: disable=too-many-instance-attributes
class GXDLMSMBusPortSetup(_CosemObject):
    """Implement MBusPortSetup attributes and protocol serialization.

    Fields use snake_case; camelCase properties delegate with a
    DeprecationWarning. See the migration guide for interface aliases.
    """

    _ATTRIBUTES = (
        ("profile_selection", "ProfileSelection", "logical_name"),
        ("port_communication_status", "PortCommunicationStatus", DataType.ENUM),
        ("data_header_type", "DataHeaderType", DataType.ENUM),
        ("primary_address", "PrimaryAddress", DataType.UINT8),
        ("identification_number", "IdentificationNumber", DataType.UINT32),
        ("manufacturer_id", "ManufacturerId", DataType.UINT16),
        ("m_bus_version", "MBusVersion", DataType.UINT8),
        ("device_type", "DeviceType", DataType.UINT8),
        ("max_pdu_size", "MaxPduSize", DataType.UINT16),
        (
            "listening_window",
            "ListeningWindow",
            (
                "array",
                (
                    "structure",
                    (
                        "datetime_octets",
                        "datetime_octets",
                    ),
                ),
            ),
        ),
    )
    """Attribute field names, XML tags and nested AXDR types."""
    _METHODS = ()
    """Action labels in protocol index order."""
    _MAX_VERSION = 0
    """Highest supported interface version."""

    _XML_FIELDS = (
        ("ProfileSelection", "profile_selection", "named", None),
        ("Status", "port_communication_status", "named", None),
        ("DataHeaderType", "data_header_type", "named", None),
        ("PrimaryAddress", "primary_address", "named", None),
        ("IdentificationNumber", "identification_number", "named", None),
        ("ManufacturerId", "manufacturer_id", "named", None),
        ("MBusVersion", "m_bus_version", "named", None),
        ("DeviceType", "device_type", "named", None),
        ("MaxPduSize", "max_pdu_size", "named", None),
        ("ListeningWindow", "listening_window", "named", None),
    )
    """Reference XML tags, canonical field paths and serialization modes."""

    def __init__(self, ln: str = "0.0.24.8.0.255", sn: int = 0) -> None:
        """Initialize protocol defaults.

        Args:
            ln: Six-component OBIS logical name, or None for an unassigned name.
            sn: Base address for short-name referencing; zero for logical names.
        """
        super().__init__(ObjectType.MBUS_PORT_SETUP, ln, sn)
        self.version = 0
        self.profile_selection = ""
        self.port_communication_status = 0
        self.data_header_type = 0
        self.primary_address = 0
        self.identification_number = 0
        self.manufacturer_id = 0
        self.m_bus_version = 0
        self.device_type = 0
        self.max_pdu_size = 0
        self.listening_window = []

    profileSelection = _alias("profile_selection", "profileSelection")
    portCommunicationStatus = _alias(
        "port_communication_status", "portCommunicationStatus"
    )
    dataHeaderType = _alias("data_header_type", "dataHeaderType")
    primaryAddress = _alias("primary_address", "primaryAddress")
    identificationNumber = _alias("identification_number", "identificationNumber")
    manufacturerId = _alias("manufacturer_id", "manufacturerId")
    mBusVersion = _alias("m_bus_version", "mBusVersion")
    deviceType = _alias("device_type", "deviceType")
    maxPduSize = _alias("max_pdu_size", "maxPduSize")
    listeningWindow = _alias("listening_window", "listeningWindow")
