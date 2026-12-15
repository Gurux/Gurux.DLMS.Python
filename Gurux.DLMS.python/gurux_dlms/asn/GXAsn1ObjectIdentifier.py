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
"""Public protocol APIs for GXAsn1ObjectIdentifier; obsolete spellings remain compatible."""

from gurux_dlms.GXByteBuffer import GXByteBuffer
from gurux_dlms.asn.enums.HashAlgorithm import HashAlgorithm
from gurux_dlms.asn.enums.PkcsObjectIdentifier import PkcsObjectIdentifier
from gurux_dlms.asn.enums.X509CertificateType import X509CertificateType
from gurux_dlms.asn.enums.X509Name import X509Name
from gurux_dlms.asn.enums.X9ObjectIdentifier import X9ObjectIdentifier

from .._api_migration import (
    _api_value,
    _canonical_api,
    _deprecated_method,
    _deprecated_property,
)

from .X509NameConverter import X509NameConverter
from .HashAlgorithmConverter import HashAlgorithmConverter
from .PkcsObjectIdentifierConverter import PkcsObjectIdentifierConverter
from .X9ObjectIdentifierConverter import X9ObjectIdentifierConverter
from .X509CertificateTypeConverter import X509CertificateTypeConverter


class GXAsn1ObjectIdentifier:
    """Protocol state and operations for GXAsn1ObjectIdentifier."""

    __objectIdentifier = ""

    @property
    @_canonical_api("objectIdentifier", "object_identifier", "instance", {}, "fget")
    def object_identifier(self):
        """Execute the object identifier operation using the supplied protocol state."""
        return self.__objectIdentifier

    objectIdentifier = _deprecated_property(
        object_identifier, "objectIdentifier", "object_identifier"
    )

    @property
    def encoded(self):
        """Return this value in its existing encoded protocol representation."""
        return self.oid_stringto_bytes(self.__objectIdentifier)

    @property
    def description(self):
        """Return the existing description associated with this protocol object."""
        tmp = X509NameConverter.from_string(self.__objectIdentifier)
        if tmp != X509Name.NONE:
            return X509NameConverter.get_string(tmp)
        tmp = HashAlgorithmConverter.from_string(self.object_identifier)
        if tmp != HashAlgorithm.NONE:
            return HashAlgorithmConverter.get_string(tmp)
        tmp = X9ObjectIdentifierConverter.from_string(self.object_identifier)
        if tmp != X9ObjectIdentifier.NONE:
            return X9ObjectIdentifierConverter.get_string(tmp)
        tmp = PkcsObjectIdentifierConverter.from_string(self.__objectIdentifier)
        if tmp != PkcsObjectIdentifier.NONE:
            return PkcsObjectIdentifierConverter.get_string(tmp)
        tmp = X509CertificateTypeConverter.from_string(self.__objectIdentifier)
        if tmp != X509CertificateType.NONE:
            return X509CertificateTypeConverter.get_string(tmp)
        return None

    @classmethod
    def __oidStringFromBytes(cls, bb, len_):
        """
        Get OID string from bytes.

            Parameters:
                bb: converted bytes.
                len: byte count.

            Returns:
                OID string.
        """
        sb = ""
        value = 0
        if len_ != 0:
            # pylint: disable=unused-variable
            # Get first byte.
            tmp = _api_value(bb, "get_uint8", "getUInt8")()
            sb += str(int(tmp / 40))
            sb += "."
            sb += str(tmp % 40)
            for pos in range(1, len_):
                tmp = _api_value(bb, "get_uint8", "getUInt8")()
                if (tmp & 0x80) != 0:
                    value += tmp & 0x7F
                    value <<= 7
                else:
                    value += tmp
                    sb += "."
                    sb += str(value)
                    value = 0
        return sb

    @classmethod
    @_canonical_api("oidStringtoBytes", "oid_stringto_bytes", "class", {}, "method")
    def oid_stringto_bytes(cls, oid):
        """Convert OID string to bytes."""
        arr = oid.strip().split(".")
        # Make first byte.
        tmp = GXByteBuffer()
        value = int(arr[0]) * 40
        value += int(arr[1])
        _api_value(tmp, "set_uint8", "setUInt8")(value)
        for pos in range(2, len(arr)):
            value = int(arr[pos])
            if value < 0x80:
                _api_value(tmp, "set_uint8", "setUInt8")(value)
            elif value < 0x4000:
                _api_value(tmp, "set_uint8", "setUInt8")((0x80 | (value >> 7)))
                _api_value(tmp, "set_uint8", "setUInt8")((value & 0x7F))
            elif value < 0x200000:
                _api_value(tmp, "set_uint8", "setUInt8")((0x80 | (value >> 14)))
                _api_value(tmp, "set_uint8", "setUInt8")((0x80 | (value >> 7)))
                _api_value(tmp, "set_uint8", "setUInt8")((value & 0x7F))
            elif value < 0x10000000:
                _api_value(tmp, "set_uint8", "setUInt8")((0x80 | (value >> 21)))
                _api_value(tmp, "set_uint8", "setUInt8")((0x80 | (value >> 14)))
                _api_value(tmp, "set_uint8", "setUInt8")((0x80 | (value >> 7)))
                _api_value(tmp, "set_uint8", "setUInt8")((value & 0x7F))
            elif value < 0x800000000:
                _api_value(tmp, "set_uint8", "setUInt8")((0x80 | (value >> 49)))
                _api_value(tmp, "set_uint8", "setUInt8")((0x80 | (value >> 42)))
                _api_value(tmp, "set_uint8", "setUInt8")((0x80 | (value >> 35)))
                _api_value(tmp, "set_uint8", "setUInt8")((0x80 | (value >> 28)))
                _api_value(tmp, "set_uint8", "setUInt8")((0x80 | (value >> 21)))
                _api_value(tmp, "set_uint8", "setUInt8")((0x80 | (value >> 14)))
                _api_value(tmp, "set_uint8", "setUInt8")((0x80 | (value >> 7)))
                _api_value(tmp, "set_uint8", "setUInt8")((value & 0x7F))
            else:
                raise ValueError("Invalid OID.")
        return tmp.array()

    oidStringtoBytes = _deprecated_method(
        oid_stringto_bytes, "oidStringtoBytes", "oid_stringto_bytes"
    )

    def __str__(self):
        return self.__objectIdentifier

    def __init__(self, oid, count=None):
        """
        Constructor.

            Parameters:
                oid: Object identifier in dotted format.
        """
        if isinstance(oid, GXByteBuffer):
            self.__objectIdentifier = self.__oidStringFromBytes(oid, count)
        elif isinstance(oid, str):
            self.__objectIdentifier = oid
        else:
            raise ValueError("Invalid Object identifier.")
