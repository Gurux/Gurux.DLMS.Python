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
"""COSEM interface class 116: IEC6205541Attributes."""

from ._cosem_support import _CosemObject, _alias
from .GXDLMSObject import GXDLMSObject
from ..enums import DataType, ObjectType
from .gxdlms_meter_primary_account_number import GXDLMSMeterPrimaryAccountNumber


class GXDLMSIEC6205541Attributes(_CosemObject):
    """Implement IEC6205541Attributes attributes and protocol serialization.

    Fields use snake_case; camelCase properties delegate with a
    DeprecationWarning. See the migration guide for interface aliases.
    """

    _ATTRIBUTES = (
        ("meter_pan", "MeterPan", GXDLMSMeterPrimaryAccountNumber),
        ("commodity", "Commodity", DataType.STRING),
        ("token_carrier_types", "TokenCarrierTypes", ("array", DataType.UINT8)),
        ("encryption_algorithm", "EncryptionAlgorithm", DataType.UINT8),
        ("supply_group_code", "SupplyGroupCode", DataType.UINT32),
        ("tariff_index", "TariffIndex", DataType.UINT8),
        ("key_revision_number", "KeyRevisionNumber", DataType.UINT8),
        ("key_type", "KeyType", DataType.UINT8),
        ("key_expiry_number", "KeyExpiryNumber", DataType.UINT8),
        ("kct_supported", "KctSupported", DataType.UINT8),
        ("sts_certificate", "StsCertificate", DataType.STRING),
    )
    """Attribute field names, XML tags and nested AXDR types."""
    _METHODS = ()
    """Action labels in protocol index order."""
    _MAX_VERSION = 0
    """Highest supported interface version."""

    _XML_FIELDS = (
        ("IssuerId", "meter_pan.issuer_id", "named", None),
        ("DecoderReferenceNumber", "meter_pan.decoder_reference_number", "named", None),
        ("PanCheckDigit", "meter_pan.pan_check_digit", "named", None),
        ("Commodity", "commodity", "named", None),
        ("TokenCarrierTypes", "token_carrier_types", "Value", None),
        ("EncryptionAlgorithm", "encryption_algorithm", "named", None),
        ("SupplyGroupCode", "supply_group_code", "named", None),
        ("TariffIndex", "tariff_index", "named", None),
        ("KeyRevisionNumber", "key_revision_number", "named", None),
        ("KeyType", "key_type", "named", None),
        ("KeyExpiryNumber", "key_expiry_number", "named", None),
        ("KctSupported", "kct_supported", "named", None),
        ("StsCertificate", "sts_certificate", "named", None),
    )
    """Reference XML tags, canonical field paths and serialization modes."""

    def __init__(self, ln: str = "0.0.19.60.0.255", sn: int = 0) -> None:
        """Initialize protocol defaults.

        Args:
            ln: Six-component OBIS logical name, or None for an unassigned name.
            sn: Base address for short-name referencing; zero for logical names.
        """
        GXDLMSObject.__init__(self, ObjectType.IEC_6205541_ATTRIBUTES, ln, sn)
        self.version = 0
        self.meter_pan = GXDLMSMeterPrimaryAccountNumber()
        self.commodity = ""
        self.token_carrier_types = bytearray()
        self.encryption_algorithm = 0
        self.supply_group_code = 0
        self.tariff_index = 0
        self.key_revision_number = 0
        self.key_type = 0
        self.key_expiry_number = 0
        self.kct_supported = 0
        self.sts_certificate = ""

    meterPan = _alias("meter_pan", "meterPan")
    tokenCarrierTypes = _alias("token_carrier_types", "tokenCarrierTypes")
    encryptionAlgorithm = _alias("encryption_algorithm", "encryptionAlgorithm")
    supplyGroupCode = _alias("supply_group_code", "supplyGroupCode")
    tariffIndex = _alias("tariff_index", "tariffIndex")
    keyRevisionNumber = _alias("key_revision_number", "keyRevisionNumber")
    keyType = _alias("key_type", "keyType")
    keyExpiryNumber = _alias("key_expiry_number", "keyExpiryNumber")
    kctSupported = _alias("kct_supported", "kctSupported")
    stsCertificate = _alias("sts_certificate", "stsCertificate")
