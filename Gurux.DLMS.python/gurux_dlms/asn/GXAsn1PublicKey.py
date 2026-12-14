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
"""Public protocol APIs for GXAsn1PublicKey; obsolete spellings remain compatible."""

from ..GXBitString import GXBitString
from ..asn.GXAsn1Sequence import GXAsn1Sequence
from ..GXByteBuffer import GXByteBuffer


# pylint: disable=too-few-public-methods, import-outside-toplevel
class GXAsn1PublicKey:
    """
    ASN1 Public key.
    """

    def __init__(self, key=None):
        """
        Constructor.
        - key: bytes or GXBitString
        """
        self.value = None
        if key is None:
            return

        if isinstance(key, GXBitString):
            from gurux_dlms.asn.GXAsn1Converter import GXAsn1Converter

            seq = GXAsn1Converter.from_byte_array(key.value)
            if not isinstance(seq, GXAsn1Sequence):
                raise ValueError("Invalid ASN1 sequence")
            self._init(GXAsn1Converter.to_byte_array([seq[0], seq[1]]))
        elif isinstance(key, (bytes, bytearray)):
            self._init(key)
        else:
            raise TypeError("Invalid argument type for key")

    def _init(self, key: bytes):
        if key is None or len(key) != 270:
            raise ValueError("data")
        self.value = bytearray(key)  # Kopioidaan key ? value

    def __str__(self):
        """
        Returns the public key as a hex string.
        """
        if self.value is None:
            return ""
        return GXByteBuffer.hex(self.value, False)
