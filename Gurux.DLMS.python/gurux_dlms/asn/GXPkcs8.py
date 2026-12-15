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
"""Public protocol APIs for GXPkcs8; obsolete spellings remain compatible."""

import os

from .._api_migration import (
    _api_value,
    _canonical_api,
    _deprecated_method,
    _deprecated_property,
)

from ..asn.enums.CertificateVersion import CertificateVersion
from ..asn.enums.X9ObjectIdentifier import X9ObjectIdentifier
from ..ecdsa.enums.Ecc import Ecc
from ..objects.enums.CertificateType import CertificateType
from ..internal._GXCommon import _GXCommon
from ..GXByteBuffer import GXByteBuffer
from .GXAsn1Sequence import GXAsn1Sequence
from .GXAsn1ObjectIdentifier import GXAsn1ObjectIdentifier
from .X9ObjectIdentifierConverter import X9ObjectIdentifierConverter
from .GXAsn1Context import GXAsn1Context
from ..GXBitString import GXBitString
from .GXAsn1Converter import GXAsn1Converter
from ..GXInt8 import GXInt8
from ..ecdsa.GXDLMSCertificateException import GXDLMSCertificateException
from ..ecdsa.GXEcdsa import GXEcdsa
from .enums.PkcsType import PkcsType


class GXPkcs8:
    """
    Pkcs8 certification request. Private key is saved using this format.
    """

    __rawData = bytearray()
    """
    Loaded PKCS #8 certificate as a raw data.
    """

    __description = ""
    """
    Description is extra metadata that is saved to PEM file.
    """

    __version = CertificateVersion.VERSION1
    """
    Private key version.
    """

    __algorithm = X9ObjectIdentifier.ID_EC_PUBLIC_KEY
    """
    Algorithm.
    """

    __privateKey = None
    """
    Private key.
    """

    __publicKey = None
    """
    Public key.
    """

    @property
    def algorithm(self):
        """
        Algorithm.
        """
        return self.__algorithm

    @property
    def description(self):
        """
        Description is extra metadata that is saved to PEM file.
        """
        return self.__description

    @description.setter
    def description(self, value):
        self.__description = value

    @property
    def version(self):
        """
        Private key version.
        """
        return self.__version

    @version.setter
    def version(self, value):
        self.__version = value

    @property
    @_canonical_api("privateKey", "private_key", "instance", {}, "fget")
    def private_key(self):
        """Private key."""
        return self.__privateKey

    privateKey = _deprecated_property(private_key, "privateKey", "private_key")

    @property
    @_canonical_api("publicKey", "public_key", "instance", {}, "fget")
    def public_key(self):
        """Public key."""
        return self.__publicKey

    publicKey = _deprecated_property(public_key, "publicKey", "public_key")

    @property
    def encoded(self):
        """Return this value in its existing encoded protocol representation."""
        if self.__rawData:
            return self.__rawData
        d = GXAsn1Sequence()
        d.append(GXInt8(self.version))
        d1 = GXAsn1Sequence()
        d1.append(
            GXAsn1ObjectIdentifier(
                X9ObjectIdentifierConverter.get_string(self.__algorithm)
            )
        )
        if self.public_key.scheme == Ecc.P256:
            alg = GXAsn1ObjectIdentifier("1.2.840.10045.3.1.7")
        else:
            alg = GXAsn1ObjectIdentifier("1.3.132.0.34")
        d1.append(alg)
        d.append(d1)
        d2 = GXAsn1Sequence()
        d2.append(GXInt8(1))
        d2.append(_api_value(self.private_key, "raw_value", "rawValue"))
        d3 = GXAsn1Context()
        d3.index = 1
        d3.append(GXBitString(_api_value(self.public_key, "raw_value", "rawValue"), 0))
        d2.append(d3)
        d.append(GXAsn1Converter.to_byte_array(d2))
        self.__rawData = GXAsn1Converter.to_byte_array(d)
        return self.__rawData

    def __init__(self, pair=None):
        """
        Constructor.

            Parameters:
                pair: Private key or private/public key pair.
        """
        if pair:
            self.__privateKey = pair[1]
            self.__publicKey = pair[0]

    @classmethod
    @_canonical_api(
        "getFilePath",
        "get_file_path",
        "class",
        {"certificateType": "certificate_type", "systemTitle": "system_title"},
        "method",
    )
    def get_file_path(cls, scheme, certificate_type, system_title):
        """Returns default file path.

        Parameters:
            scheme: Used scheme.
            certificate_type: Certificate type.
            system_title: System title.

        Returns:
            File path."""
        if certificate_type == CertificateType.DIGITAL_SIGNATURE:
            path = "D"
        elif certificate_type == CertificateType.KEY_AGREEMENT:
            path = "A"
        elif certificate_type == CertificateType.TLS:
            path = "T"
        else:
            raise ValueError("Unknown certificate type.")

        path += GXByteBuffer.hex(system_title, False) + ".pem"
        if scheme == Ecc.P256:
            path = os.path.join("Keys", path)
        else:
            path = os.path.join("Keys384", path)
        return path

    getFilePath = _deprecated_method(get_file_path, "getFilePath", "get_file_path")

    # pylint: disable=unused-private-member
    @classmethod
    @_canonical_api("fromPem", "from_pem", "class", {}, "method")
    def from_pem(cls, data):
        """Create PKCS #8 from PEM string.

        Parameters:
            data: PEM string."""
        START = "PRIVATE KEY-----\n"
        END = "-----END"
        data = data.replace("\r\n", "\n").replace("\r", "\n")
        start = data.find(START)
        if start == -1:
            raise ValueError("Invalid PEM file.")
        desc = None
        if start != len(START):
            desc = data[:start]
            DESCRIPTION = "#Description"
            # Check if there is a description metadata.
            descStart = desc.rfind(DESCRIPTION)
            if descStart != -1:
                descEnd = desc.find("\n", descStart, start)
                desc = desc[descStart + len(DESCRIPTION) : descEnd - len(DESCRIPTION)]
                desc = desc.strip()
            else:
                desc = None
        data = data[start + len(START) :]
        end = data.find(END)
        if end == -1:
            raise ValueError("Invalid PEM file.")

        cert = cls.from_der(data[0:end])
        cert.__description = desc
        return cert

    fromPem = _deprecated_method(from_pem, "fromPem", "from_pem")

    @classmethod
    @_canonical_api("fromHexString", "from_hex_string", "class", {}, "method")
    def from_hex_string(cls, data):
        """Create PKCS 8 from hex string.

            Parameters:
                data: Hex string.

        Returns:
            PKCS 8"""
        cert = GXPkcs8()
        cert.__init(GXByteBuffer.hex_to_bytes(data))
        return cert

    fromHexString = _deprecated_method(
        from_hex_string, "fromHexString", "from_hex_string"
    )

    @classmethod
    @_canonical_api("fromDer", "from_der", "class", {}, "method")
    def from_der(cls, der):
        """Create PKCS #8 from DER Base64 encoded string.

               Parameters:
                   der: Base64 DER string.

        *
        * @return"""
        der = der.replace("\r\n", "")
        der = der.replace("\n", "")
        cert = GXPkcs8()
        cert.__init(_GXCommon.from_base64(der))
        return cert

    fromDer = _deprecated_method(from_der, "fromDer", "from_der")

    # pylint: disable=import-outside-toplevel, unused-private-member, protected-access
    def __init(self, data):
        """
        Initialize the private key from ASN.1 encoded data.
        :param data: Byte array containing ASN.1 encoded PKCS#8 data.
        """
        from gurux_dlms.ecdsa.GXPrivateKey import GXPrivateKey
        from gurux_dlms.ecdsa.GXPublicKey import GXPublicKey

        self.__rawData = data
        seq = GXAsn1Converter.from_byte_array(data)
        if len(seq) < 3:
            raise ValueError("Wrong number of elements in sequence.")

        if not isinstance(seq[0], int):
            cert_type = GXAsn1Converter.__getCertificateType(data, seq)
            if cert_type == PkcsType.PKCS10:
                raise GXDLMSCertificateException(
                    "Invalid Certificate. This is PKCS 10 certification request, not PKCS 8."
                )
            if cert_type == PkcsType.X509CERTIFICATE:
                raise GXDLMSCertificateException(
                    "Invalid Certificate. This is a PKCS x509 certificate, not PKCS 8."
                )
            raise GXDLMSCertificateException("Invalid Certificate Version.")

        self.version = CertificateVersion(seq[0])

        if isinstance(seq[1], (bytes, bytearray)):
            raise GXDLMSCertificateException(
                "Invalid Certificate. This looks more like a private key, not PKCS 8."
            )

        scheme = GXAsn1Converter._ec_scheme(seq[1])
        self.__algorithm = X9ObjectIdentifier.ID_EC_PUBLIC_KEY
        inner = seq[2]
        if (
            not isinstance(inner, GXAsn1Sequence)
            or len(inner) < 2
            or inner[0] != 1
            or not isinstance(inner[1], (bytes, bytearray))
        ):
            raise GXDLMSCertificateException("Invalid EC private key.")
        self.__privateKey = GXPrivateKey.from_raw_bytes(inner[1])
        if self.__privateKey.scheme != scheme:
            raise GXDLMSCertificateException("Private key does not match the named curve.")

        # The optional [1] public point may follow a [0] curve identifier.
        if len(inner) > 2 and isinstance(inner[-1], GXAsn1Context) and inner[-1].index == 1:
            self.__publicKey = GXPublicKey.from_raw_bytes(inner[-1][0].value)
            if self.__publicKey.scheme != scheme:
                raise GXDLMSCertificateException("Public key does not match the named curve.")
            GXEcdsa.validate(self.__publicKey)
        else:
            self.__publicKey = _api_value(
                self.__privateKey, "get_public_key", "getPublicKey"
            )()

    def __str__(self):
        """Return the existing textual representation of this protocol value."""
        bb = "PKCS #8:"
        bb += "Version: " + str(self.version) + "\n"
        bb += "Algorithm: " + str(self.algorithm) + "\n"
        bb += "PrivateKey: " + _api_value(self.private_key, "to_hex", "toHex")() + "\n"
        bb += "PublicKey: " + str(self.public_key)
        return bb

    @classmethod
    def load(cls, path):
        """
        Load private key from the PEM file.

            Parameters:
                path: File path.

            Returns:
                Created GXPkcs8 object.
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

    @_canonical_api("toPem", "to_pem", "instance", {}, "method")
    def to_pem(self):
        """Private key in PEM format.
        *
        * @return Private key as in PEM string."""
        sb = ""
        if not self.private_key:
            raise ValueError("Public or private key is not set.")
        if self.description:
            sb = "#Description"
            sb += self.description + "\r"
        sb += "-----BEGIN PRIVATE KEY-----\r"
        sb += self.to_der()
        sb += "\r-----END PRIVATE KEY-----"
        return sb

    toPem = _deprecated_method(to_pem, "toPem", "to_pem")

    @_canonical_api("toDer", "to_der", "instance", {}, "method")
    def to_der(self):
        """Private key in DER format.

        Returns:
            Private key as in DER string."""
        return _GXCommon.to_base64(self.encoded)

    toDer = _deprecated_method(to_der, "toDer", "to_der")

    def __eq__(self, other):
        """Compare protocol values using the established equality rules."""
        return isinstance(other, GXPkcs8) and self.private_key == _api_value(
            other, "private_key", "privateKey"
        )
