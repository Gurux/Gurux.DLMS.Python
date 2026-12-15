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
"""Public protocol APIs for GXPrivateKey; obsolete spellings remain compatible."""

from .._api_migration import (
    _api_value,
    _canonical_api,
    _deprecated_method,
    _deprecated_property,
)

from ..ecdsa.enums.Ecc import Ecc
from ..asn.enums.X9ObjectIdentifier import X9ObjectIdentifier
from ..asn.enums.CertificateVersion import CertificateVersion
from ..internal._GXCommon import _GXCommon
from ..asn.GXAsn1Converter import GXAsn1Converter
from ..asn.X9ObjectIdentifierConverter import X9ObjectIdentifierConverter
from .GXPublicKey import GXPublicKey
from ..GXBitString import GXBitString
from ..asn.GXAsn1Sequence import GXAsn1Sequence
from ..asn.GXAsn1ObjectIdentifier import GXAsn1ObjectIdentifier
from ..asn.GXAsn1Context import GXAsn1Context
from .GXCurve import GXCurve
from .GXEccPoint import GXEccPoint
from ._GXShamirs import _GXShamirs
from ..GXByteBuffer import GXByteBuffer
from ..GXInt8 import GXInt8

# from gurux_dlms.GXDLMSTranslator import GXDLMSTranslator


class GXPrivateKey:
    """
    Private key.
    """

    __scheme = Ecc.P256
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

    __publicKey = None

    @property
    def scheme(self):
        """
        Used scheme.
        """
        return self.__scheme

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

    # pylint: disable=unused-private-member
    @classmethod
    @_canonical_api("fromRawBytes", "from_raw_bytes", "class", {}, "method")
    def from_raw_bytes(cls, key):
        """Create the private key from raw bytes.

        Parameters:
            key: Raw data

        Returns:
            Private key."""
        value = GXPrivateKey()
        # If private key is given
        if len(key) == 32:
            value.__scheme = Ecc.P256
            value.__rawValue = key
        elif len(key) == 48:
            value.__scheme = Ecc.P384
            value.__rawValue = key
        else:
            raise ValueError("Invalid private key.")
        return value

    fromRawBytes = _deprecated_method(from_raw_bytes, "fromRawBytes", "from_raw_bytes")

    # pylint: disable=unused-private-member
    @classmethod
    @_canonical_api("fromDer", "from_der", "class", {}, "method")
    def from_der(cls, der):
        """Create the private key from DER.

        Parameters:
            key: DER Base64 coded string.

        Returns:
            Private key."""
        der = der.replace("\r\n", "")
        der = der.replace("\n", "")
        key = _GXCommon.from_base64(der)
        seq = GXAsn1Converter.from_byte_array(key)
        if not isinstance(seq, GXAsn1Sequence) or len(seq) not in (3, 4):
            raise ValueError("Invalid EC private key.")
        if (
            seq[0] != 1
            or not isinstance(seq[1], (bytes, bytearray))
            or not isinstance(seq[2], (GXAsn1Context, GXAsn1Sequence))
            or len(seq[2]) != 1
        ):
            raise ValueError("Invalid EC private key.")
        value = cls.from_raw_bytes(seq[1])
        curve = (
            X9ObjectIdentifier.PRIME256V1 if value.scheme == Ecc.P256
            else X9ObjectIdentifier.SECP384R1
        )
        if str(seq[2][0]) != X9ObjectIdentifierConverter.get_string(curve):
            raise ValueError("Private key does not match the named curve.")
        # The public point is optional in SEC 1. Derive it lazily if absent.
        if len(seq) == 3:
            return value
        if isinstance(seq[3], bytes):
            value.__publicKey = GXPublicKey.from_raw_bytes(seq[3])
        elif isinstance(seq[3], GXBitString):
            value.__publicKey = GXPublicKey.from_raw_bytes((seq[3]).value)
        else:
            # Open SSL PEM.
            value.__publicKey = GXPublicKey.from_raw_bytes(seq[3][0].value)
        return value

    fromDer = _deprecated_method(from_der, "fromDer", "from_der")

    @classmethod
    @_canonical_api("fromPem", "from_pem", "class", {}, "method")
    def from_pem(cls, pem):
        """Create the private key from PEM.

            Parameters:
                pem: PEM in Base64 coded string.

        Returns
            Private key."""
        pem = pem.replace("\r\n", "\n")
        START = "PRIVATE KEY-----\n"
        END = "-----END"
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
        Create the private key from PEM file.

            Parameters:
                path: Path to the PEM file.

            Returns
                Private key.
        """
        with open(path, "r", encoding="utf-8") as file:
            return cls.from_pem(file.read())

    def save(self, path):
        """
        Save private key to PEM file.

            Parameters:
                path: File path.
        """
        with open(path, "w", encoding="utf-8") as file:
            file.write(self.to_pem())

    @_canonical_api("toDer", "to_der", "instance", {}, "method")
    def to_der(self):
        """Execute the to der operation using the supplied protocol state."""
        d = GXAsn1Sequence()
        d.append(GXInt8(CertificateVersion.VERSION2))
        d.append(self.__rawValue)
        d1 = GXAsn1Sequence()
        if self.scheme == Ecc.P256:
            d1.append(GXAsn1ObjectIdentifier("1.2.840.10045.3.1.7"))
        elif self.scheme == Ecc.P384:
            d1.append(GXAsn1ObjectIdentifier("1.3.132.0.34"))
        else:
            raise ValueError("Invalid ECC scheme.")
        d.append(d1)
        d2 = GXAsn1Context()
        d2.index = 1
        d2.append(
            GXBitString(_api_value(self.get_public_key(), "raw_value", "rawValue"), 0)
        )
        d.append(d2)
        return _GXCommon.to_base64(GXAsn1Converter.to_byte_array(d))

    toDer = _deprecated_method(to_der, "toDer", "to_der")

    @_canonical_api("toPem", "to_pem", "instance", {}, "method")
    def to_pem(self):
        """Get private key as PEM format."""
        return (
            "-----BEGIN EC PRIVATE KEY-----\n"
            + self.to_der()
            + "\n-----END EC PRIVATE KEY-----"
        )

    toPem = _deprecated_method(to_pem, "toPem", "to_pem")

    @_canonical_api("getPublicKey", "get_public_key", "instance", {}, "method")
    def get_public_key(self):
        """Get public key from private key.

        @returns:
            Public key."""
        if not self.__publicKey:
            pk = int.from_bytes(self.__rawValue, byteorder="big")
            curve = GXCurve(self.scheme)
            ret = GXEccPoint()
            _GXShamirs.point_multi(curve, ret, curve.g, pk)
            if self.scheme == Ecc.P256:
                size = 32
            else:
                size = 48
            # Public key is un-compressed format.
            key = bytearray(int(4).to_bytes(1))
            key.extend(ret.x.to_bytes(size, byteorder="big"))
            key.extend(ret.y.to_bytes(size, byteorder="big"))
            self.__publicKey = GXPublicKey.from_raw_bytes(key)
        return self.__publicKey

    getPublicKey = _deprecated_method(get_public_key, "getPublicKey", "get_public_key")

    @_canonical_api("toHex", "to_hex", "instance", {"addSpace": "add_space"}, "method")
    def to_hex(self, add_space=True):
        """Returns the private key as a hex string.

               Parameters:
                   add_space: Is space added between the bytes.

        *
        * @return Private key as hex string."""
        return GXByteBuffer.hex(self.__rawValue, add_space)

    toHex = _deprecated_method(to_hex, "toHex", "to_hex")

    def __eq__(self, other):
        """Compare protocol values using the established equality rules."""
        return isinstance(other, GXPrivateKey) and self.__rawValue == _api_value(
            other, "raw_value", "rawValue"
        )

    def __str__(self):
        """Return the existing textual representation of this protocol value."""
        return self.to_hex(True)
