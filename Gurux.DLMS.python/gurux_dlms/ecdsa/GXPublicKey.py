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
"""Public protocol APIs for GXPublicKey; obsolete spellings remain compatible."""

from .._api_migration import (
    _api_value,
    _canonical_api,
    _deprecated_method,
    _deprecated_property,
)

from gurux_dlms.ecdsa.enums.Ecc import Ecc
from gurux_dlms.GXByteBuffer import GXByteBuffer
from gurux_dlms.internal._GXCommon import _GXCommon

from gurux_dlms.asn.GXAsn1Converter import GXAsn1Converter
from gurux_dlms.asn.X9ObjectIdentifierConverter import X9ObjectIdentifierConverter
from gurux_dlms.asn.enums.X9ObjectIdentifier import X9ObjectIdentifier
from gurux_dlms.asn.GXAsn1Sequence import GXAsn1Sequence
from gurux_dlms.asn.GXAsn1ObjectIdentifier import GXAsn1ObjectIdentifier

# from gurux_dlms.GXDLMSTranslator import GXDLMSTranslator
from gurux_dlms.GXBitString import GXBitString


class GXPublicKey:
    """
    Public key.
    """

    _scheme = Ecc.P256
    """
    Used scheme.
    """

    __rawValue = bytearray()
    """
    Private key raw value.
    """

    __systemTitle = bytearray()
    """
    SystemTitle is an extra information that can be used in debugging.
    """

    @property
    def scheme(self):
        """
        Used scheme.
        """
        return self._scheme

    @property
    @_canonical_api("rawValue", "raw_value", "instance", {}, "fget")
    def raw_value(self):
        """Private key raw value."""
        return self.__rawValue

    rawValue = _deprecated_property(raw_value, "rawValue", "raw_value")

    @property
    @_canonical_api("systemTitle", "system_title", "instance", {}, "fget")
    def system_title(self):
        """SystemTitle is an extra information that can be used in debugging."""
        return self.__systemTitle

    @system_title.setter
    @_canonical_api("systemTitle", "system_title", "instance", {}, "fset")
    def system_title(self, value):
        """Execute the system title operation using the supplied protocol state."""
        self.__systemTitle = value

    systemTitle = _deprecated_property(system_title, "systemTitle", "system_title")

    @property
    def x(self):
        """
        X Coordinate.
        """
        pk = GXByteBuffer(self.__rawValue)
        size = int(pk.size / 2)
        return _api_value(pk, "sub_array", "subArray")(1, size)

    @property
    def y(self):
        """
        Y Coordinate.
        """
        pk = GXByteBuffer(self.__rawValue)
        size = int(pk.size / 2)
        return _api_value(pk, "sub_array", "subArray")(1 + size, size)

    # pylint: disable=unused-private-member
    @classmethod
    @_canonical_api("fromRawBytes", "from_raw_bytes", "class", {}, "method")
    def from_raw_bytes(cls, key):
        """Create the public key from raw bytes.

        Parameters:
            key: Raw data

        Returns:
            Public key."""
        value = GXPublicKey()
        if len(key) == 65:
            value._scheme = Ecc.P256
            value.__rawValue = key
        elif len(key) == 97:
            value._scheme = Ecc.P384
            value.__rawValue = key
        elif len(key) == 64:
            # Compression tag is not send in DLMS messages.
            value._scheme = Ecc.P256
            value.__rawValue = [65]
            value.__rawValue[0] = 4
            value.__rawValue[1:64] = key[0:64]
        elif len(key) == 96:
            # Compression tag is not send in DLMS messages.
            value._scheme = Ecc.P384
            value.__rawValue = [96]
            value.__rawValue[0] = 4
            value.__rawValue[1:95] = key[0:95]
        else:
            raise ValueError("Invalid public key.")
        return value

    fromRawBytes = _deprecated_method(from_raw_bytes, "fromRawBytes", "from_raw_bytes")

    @classmethod
    @_canonical_api("fromDer", "from_der", "class", {}, "method")
    def from_der(cls, der):
        """Create the public key from DER.

        Parameters:
            der: DER Base64 coded string.

        Returns:
            Public key."""
        der = der.replace("\r\n", "")
        der = der.replace("\n", "")
        value = GXPublicKey()
        key = _GXCommon.from_base64(der)
        seq = GXAsn1Converter.from_byte_array(key)
        id_ = X9ObjectIdentifierConverter.from_string(str(seq[0][1]))
        if id_ == X9ObjectIdentifier.PRIME256V1:
            value._scheme = Ecc.P256
        elif id_ == X9ObjectIdentifier.SECP384R1:
            value._scheme = Ecc.P384
        else:
            if id_ == X9ObjectIdentifier.NONE:
                raise ValueError("Invalid public key " + str(seq[0]) + ".")
            raise ValueError("Invalid public key " + id_ + " " + str(seq[0]) + ".")
        if isinstance(seq[1], bytes):
            value.__rawValue = seq[1]
        else:
            # Open SSL PEM.
            value.__rawValue = seq[1].value
        return value

    fromDer = _deprecated_method(from_der, "fromDer", "from_der")

    @classmethod
    @_canonical_api("fromPem", "from_pem", "class", {}, "method")
    def from_pem(cls, pem):
        """Create the public key from PEM.

        Parameters:
            pem: PEM Base64 coded string.

        Returns:
            Public key."""
        pem = pem.replace("\r\n", "\n")
        START = "-----BEGIN PUBLIC KEY-----\n"
        END = "\n-----END PUBLIC KEY-----"
        index = pem.find(START)
        if index == -1:
            raise ValueError("Invalid PEM file.")
        pem = pem[index + len(START) :]
        index = pem.find(END)
        if index == -1:
            raise ValueError("Invalid PEM file.")
        return cls.from_der(pem[0:index])

    fromPem = _deprecated_method(from_pem, "fromPem", "from_pem")

    @classmethod
    def load(cls, path):
        """
        Create the public key from PEM file.

            Parameters:
                path: Path to the PEM file.

            Returns
            Public key.
        """
        with open(path, "r", encoding="utf-8") as file:
            return cls.from_pem(file.read())

    def save(self, path):
        """
        Save public key to PEM file.

            Parameters:
                path: File path.
        """
        with open(path, "w", encoding="utf-8") as file:
            file.write(self.to_pem())

    @_canonical_api("toHex", "to_hex", "instance", {}, "method")
    def to_hex(self):
        """Returns the public key as a hex string."""
        return GXByteBuffer.hex(self.__rawValue)

    toHex = _deprecated_method(to_hex, "toHex", "to_hex")

    @_canonical_api("toDer", "to_der", "instance", {}, "method")
    def to_der(self):
        """Get public key as DER format."""
        return _GXCommon.to_base64(self.to_encoded())

    toDer = _deprecated_method(to_der, "toDer", "to_der")

    @_canonical_api("toEncoded", "to_encoded", "instance", {}, "method")
    def to_encoded(self):
        """Get public key as encoded format."""
        # Subject Public Key Info.
        d = GXAsn1Sequence()
        d1 = GXAsn1Sequence()
        d1.append(GXAsn1ObjectIdentifier("1.2.840.10045.2.1"))
        if self.scheme == Ecc.P256:
            d1.append(GXAsn1ObjectIdentifier("1.2.840.10045.3.1.7"))
        elif self.scheme == Ecc.P384:
            d1.append(GXAsn1ObjectIdentifier("1.3.132.0.34"))
        else:
            raise ValueError("Invalid ECC scheme.")
        d.append(d1)
        d.append(GXBitString(self.__rawValue, 0))
        return GXAsn1Converter.to_byte_array(d)

    toEncoded = _deprecated_method(to_encoded, "toEncoded", "to_encoded")

    @_canonical_api("toPem", "to_pem", "instance", {}, "method")
    def to_pem(self):
        """Get public key as PEM format."""
        return (
            "-----BEGIN PUBLIC KEY-----\n"
            + self.to_der()
            + "\n-----END PUBLIC KEY-----\n"
        )

    toPem = _deprecated_method(to_pem, "toPem", "to_pem")

    def __str__(self):
        if self.scheme == Ecc.P256:
            sb = "NIST P-256"
            size = 32
        elif self.scheme == Ecc.P384:
            sb = "NIST P-384"
            size = 48
        else:
            raise ValueError("Invalid scheme.")
        sb += " public x coord: 0x"
        sb += format(
            int.from_bytes(self.__rawValue[1 : 1 + size], byteorder="big"), "X"
        )
        sb += "\r public y coord: 0x"
        sb += (
            format(int.from_bytes(self.__rawValue[1 + size :], byteorder="big"), "X")
            + "\r"
        )
        return sb

    def __eq__(self, other):
        """Compare protocol values using the established equality rules."""
        return isinstance(other, GXPublicKey) and self.__rawValue == _api_value(
            other, "raw_value", "rawValue"
        )
