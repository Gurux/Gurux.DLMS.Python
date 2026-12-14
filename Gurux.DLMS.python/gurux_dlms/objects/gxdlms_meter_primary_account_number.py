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
"""Typed fields for the GXDLMSMeterPrimaryAccountNumber COSEM structure."""

from ._cosem_support import _CosemStructure, _alias
from ..enums import DataType


class GXDLMSMeterPrimaryAccountNumber(_CosemStructure):
    """Mutable protocol record; fields follow the .NET reference wire order."""

    _FIELDS = (
        ("issuer_id", "IssuerId", DataType.UINT32),
        ("decoder_reference_number", "DecoderReferenceNumber", DataType.UINT64),
        ("pan_check_digit", "PanCheckDigit", DataType.UINT8),
    )
    """Ordered field names, XML tags and AXDR type descriptors."""

    def __init__(self) -> None:
        """Initialize an independent record with the protocol defaults."""
        self.issuer_id = 0
        self.decoder_reference_number = 0
        self.pan_check_digit = 0

    issuerId = _alias("issuer_id", "issuerId")
    decoderReferenceNumber = _alias(
        "decoder_reference_number", "decoderReferenceNumber"
    )
    panCheckDigit = _alias("pan_check_digit", "panCheckDigit")
