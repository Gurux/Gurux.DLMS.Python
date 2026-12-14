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
"""Public protocol APIs for GXPkcs10; obsolete spellings remain compatible."""

from .._api_migration import (
    _api_value,
    _canonical_api,
    _deprecated_method,
    _deprecated_property,
    _keyword_aliases,
)

import re
import urllib.request
from .enums.CertificateVersion import CertificateVersion
from .enums.HashAlgorithm import HashAlgorithm
from .enums.PkcsObjectIdentifier import PkcsObjectIdentifier
from .enums.X9ObjectIdentifier import X9ObjectIdentifier
from ..ecdsa.GXPublicKey import GXPublicKey
from ..GXInt8 import GXInt8
from ..GXByteBuffer import GXByteBuffer
from ..GXBitString import GXBitString
from ..ecdsa.GXDLMSCertificateException import GXDLMSCertificateException
from .GXAsn1Sequence import GXAsn1Sequence
from .GXAsn1Converter import GXAsn1Converter
from .PkcsObjectIdentifierConverter import PkcsObjectIdentifierConverter
from .GXAsn1ObjectIdentifier import GXAsn1ObjectIdentifier
from .enums.PkcsType import PkcsType
from ..ecdsa.enums.Ecc import Ecc
from .GXAsn1Context import GXAsn1Context
from .GXAsn1Integer import GXAsn1Integer
from ..internal._GXCommon import _GXCommon
from .HashAlgorithmConverter import HashAlgorithmConverter
from .X9ObjectIdentifierConverter import X9ObjectIdentifierConverter
from ..ecdsa.GXEcdsa import GXEcdsa
from ..objects.enums.CertificateType import CertificateType
from ..asn.enums.KeyUsage import KeyUsage
from .enums.ExtendedKeyUsage import ExtendedKeyUsage
from .GXx509Certificate import GXx509Certificate
from ..GXArray import GXArray


# pylint: disable=too-many-instance-attributes
class GXPkcs10:
    """
    Pkcs10 Certificate Signing Request.
    """

    __rawData = bytearray()
    """
    Loaded PKCS #10 certificate as a raw data.
    """

    __version = CertificateVersion.VERSION1
    """
    Certificate version.
    """

    __subject = ""
    """
    Subject.
    """

    __attributes = []
    """
    Collection of attributes providing additional information about the subject of the certificate.
    """

    __algorithm = X9ObjectIdentifier.ID_EC_PUBLIC_KEY
    """
    Algorithm.
    """

    __publicKey = None
    """
    Subject public key.
    """

    __signatureAlgorithm = HashAlgorithm.NONE
    """
    Signature algorithm.
    """

    __signatureParameters = None
    """
    Signature parameters.
    """

    __signature = bytearray()
    """
    Signature.
    """

    @property
    def version(self):
        """
        Certificate version.
        """
        return self.__version

    @property
    def subject(self):
        """
        Subject.
        """
        return self.__subject

    @property
    def attributes(self):
        """
        Collection of attributes providing additional information about the subject of the certificate.
        """
        return self.__attributes

    @property
    def algorithm(self):
        """
        Algorithm.
        """
        return self.__algorithm

    @property
    @_canonical_api("publicKey", "public_key", "instance", {}, "fget")
    def public_key(self):
        """Subject public key."""
        return self.__publicKey

    publicKey = _deprecated_property(public_key, "publicKey", "public_key")

    @property
    @_canonical_api("signatureAlgorithm", "signature_algorithm", "instance", {}, "fget")
    def signature_algorithm(self):
        """Signature algorithm."""
        return self.__signatureAlgorithm

    signatureAlgorithm = _deprecated_property(
        signature_algorithm, "signatureAlgorithm", "signature_algorithm"
    )

    @property
    @_canonical_api(
        "signatureParameters", "signature_parameters", "instance", {}, "fget"
    )
    def signature_parameters(self):
        """Signature parameters."""
        return self.__signatureParameters

    signatureParameters = _deprecated_property(
        signature_parameters, "signatureParameters", "signature_parameters"
    )

    @property
    def signature(self):
        """
        Signature.
        """
        return self.__signature

    @property
    def encoded(self):
        """Return this value in its existing encoded protocol representation."""
        if self.__rawData:
            return self.__rawData
        if not self.signature:
            raise ValueError("Sign first.")

        # Certification request info.
        # subject Public key info.
        sa = GXAsn1ObjectIdentifier(
            HashAlgorithmConverter.get_string(self.__signatureAlgorithm)
        )
        value = GXArray(
            (self.__getData(), GXArray((sa,)), GXBitString(self.signature, 0))
        )
        return GXAsn1Converter.to_byte_array(value)

    def __init__(self, value=None):
        """
        Constructor.
        """
        if value:
            self.__init(value)

    # pylint: disable=too-many-locals, protected-access
    def __init(self, data):
        """Init using the supplied protocol values."""
        self.__rawData = data
        seq = GXAsn1Converter.from_byte_array(data)
        if len(seq) < 3:
            raise ValueError("Wrong number of elements in sequence.")
        if not isinstance(seq[0], GXAsn1Sequence):
            type_ = GXAsn1Converter.__getCertificateType(data, seq)
            if type_ == PkcsType.PKCS8:
                raise GXDLMSCertificateException(
                    "Invalid Certificate. This is PKCS 8, not PKCS 10."
                )
            if type_ == PkcsType.X509CERTIFICATE:
                raise GXDLMSCertificateException(
                    "Invalid Certificate. This is PKCS x509 certificate, not PKCS 10."
                )
            raise GXDLMSCertificateException("Invalid Certificate Version.")

        reqInfo = seq[0]
        self.__version = CertificateVersion(reqInfo[0])
        self.__subject = GXAsn1Converter.get_subject(reqInfo[1])
        # subject Public key info.
        subjectPKInfo = reqInfo[2]
        if len(reqInfo) > 3:
            # PkcsObjectIdentifier
            for it in reqInfo[3]:
                values = []
                for _, v in it[1]:
                    values.append(v)
                self.attributes.append(
                    (PkcsObjectIdentifierConverter.from_string(str(it[0])), values)
                )

        tmp = GXAsn1Sequence(subjectPKInfo[0])
        self.__algorithm = X9ObjectIdentifierConverter.from_string(str(tmp[0]))
        if self.__algorithm != X9ObjectIdentifier.ID_EC_PUBLIC_KEY:
            algorithm = self.algorithm
            if self.algorithm == X9ObjectIdentifier.NONE:
                algorithm = PkcsObjectIdentifierConverter.from_string(str(tmp[0]))
                if algorithm == PkcsObjectIdentifier.NONE:
                    algorithm = str(tmp[0])
            raise ValueError("Invalid PKCS #10 certificate algorithm. " + algorithm)

        self.__publicKey = GXPublicKey.from_raw_bytes(subjectPKInfo[1].value)
        GXEcdsa.validate(self.public_key)
        # signatureAlgorithm
        sign = seq[1]
        self.__signatureAlgorithm = HashAlgorithmConverter.from_string(str(sign[0]))
        if not self.__signatureAlgorithm in (
            HashAlgorithm.SHA256WITH_ECDSA,
            HashAlgorithm.SHA384WITH_ECDSA,
        ):
            raise GXDLMSCertificateException(
                "Invalid signature algorithm. " + str(sign[0])
            )
        if len(sign) != 1:
            self.signature_parameters = sign[1]
        # signature
        # Get raw data
        tmp2 = GXByteBuffer()
        tmp2.set(data)
        GXAsn1Converter._getNext(tmp2)
        tmp2.size = tmp2.position
        tmp2.position = 1
        _GXCommon.get_object_count(tmp2)
        # Get signature.
        self.__signature = seq[2].value
        e = GXEcdsa(self.public_key)
        tmp3 = GXAsn1Converter.from_byte_array(self.signature)
        bb = GXByteBuffer()
        if self.__signatureAlgorithm == HashAlgorithm.SHA256WITH_ECDSA:
            size = 32
        else:
            size = 48
        # Some implementations might add extra byte. It must removed.
        if tmp3[0].length == size:
            start = 0
        else:
            start = 1

        bb.set(_api_value(tmp3[0], "to_array", "toArray")(), start, size)
        if tmp3[1].length == size:
            start = 0
        else:
            start = 1
        bb.set(_api_value(tmp3[1], "to_array", "toArray")(), start, size)
        if not e.verify(
            bb.array(),
            _api_value(tmp2, "sub_array", "subArray")(tmp2.position, tmp2.available()),
        ):
            raise ValueError("Invalid Signature.")

    def __getData(self):
        """Return the protocol representation of data."""
        if self.public_key.scheme == Ecc.P256:
            alg = GXAsn1ObjectIdentifier("1.2.840.10045.3.1.7")
        else:
            alg = GXAsn1ObjectIdentifier("1.3.132.0.34")

        subjectPKInfo = GXBitString(
            _api_value(self.public_key, "raw_value", "rawValue"), 0
        )
        tmp = GXArray([GXAsn1ObjectIdentifier("1.2.840.10045.2.1"), alg])
        attributes = GXAsn1Context()
        for k, v in self.attributes:
            s = GXAsn1Sequence()
            s.append(
                GXAsn1ObjectIdentifier(PkcsObjectIdentifierConverter.get_string(k))
            )
            # Convert object array to list.
            values = v
            s.append((values, None))
            attributes.append(s)
        return GXArray(
            [
                GXInt8(self.version),
                GXAsn1Converter.encode_subject(self.subject),
                GXArray([tmp, subjectPKInfo]),
                attributes,
            ]
        )

    @_keyword_aliases({"hashAlgorithm": "hash_algorithm"})
    def sign(self, key, hash_algorithm):
        """Sign

        Parameters:
            key: Private key.
            hash_algorithm: Used algorithm for signing."""
        data = GXAsn1Converter.to_byte_array(self.__getData())
        e = GXEcdsa(key)
        self.__signatureAlgorithm = hash_algorithm
        bb = e.sign(data)
        if self.__signatureAlgorithm == HashAlgorithm.SHA256WITH_ECDSA:
            size = 32
        else:
            size = 48
        tmp = GXArray((GXAsn1Integer(bb[0:size]), GXAsn1Integer(bb[size:])))
        self.__signature = GXAsn1Converter.to_byte_array(tmp)

    @classmethod
    @_canonical_api("fromHexString", "from_hex_string", "class", {}, "method")
    def from_hex_string(cls, data):
        """Create PKCS 10 from hex string.

        Parameters:
            data: Hex string.

        Returns:
            PKCS 10"""
        cert = GXPkcs10()
        cert.__init(GXByteBuffer.hex_to_bytes(data))
        return cert

    fromHexString = _deprecated_method(
        from_hex_string, "fromHexString", "from_hex_string"
    )

    @classmethod
    @_canonical_api("fromPem", "from_pem", "class", {}, "method")
    def from_pem(cls, data):
        """Create x509Certificate from PEM string.

        Parameters:
            data: PEM string."""
        data.replace("\r\n", "\n")
        START = "CERTIFICATE REQUEST-----\n"
        END = "-----END"
        data = data.replace("\r\n", "\n")
        start = data.find(START)
        if start == -1:
            raise ValueError("Invalid PEM file.")
        data = data[start + len(START) :]
        end = data.find(END)
        if end == -1:
            raise ValueError("Invalid PEM file.")
        return cls.from_der(data[0:end].strip())

    fromPem = _deprecated_method(from_pem, "fromPem", "from_pem")

    @classmethod
    @_canonical_api("fromDer", "from_der", "class", {}, "method")
    def from_der(cls, der):
        """Create x509Certificate from DER Base64 encoded string.

        Parameters:
            der: Base64 DER string.

        Returns:"""
        der = der.replace("\r\n", "")
        der = der.replace("\n", "")
        cert = GXPkcs10()
        cert.__init(_GXCommon.from_base64(der))
        return cert

    fromDer = _deprecated_method(from_der, "fromDer", "from_der")

    @_canonical_api("toString", "to_string", "instance", {}, "method")
    def to_string(self):
        """Execute the to string operation using the supplied protocol state."""
        bb = "PKCS #10 certificate request:"
        bb += "\r\n"
        bb += "Version: " + str(self.version)
        bb += "\r\n"
        bb += "Subject: " + self.subject
        bb += "\r\n"
        bb += "Algorithm: " + str(self.algorithm)
        bb += "\r\n"
        bb += "Public Key: "
        if self.public_key:
            bb += str(self.public_key)
        bb += "\r\n"
        bb += "Signature algorithm: " + str(self.__signatureAlgorithm)
        bb += "\r\n"
        if self.signature_parameters:
            bb += "Signature parameters: "
            bb += str(self.signature_parameters)
            bb += "\r\n"

        bb += "Signature: " + GXByteBuffer.to_hex(self.signature, False)
        bb += "\r\n"
        return bb

    toString = _deprecated_method(to_string, "toString", "to_string")

    # pylint: disable=unused-private-member
    @classmethod
    @_canonical_api(
        "createCertificateSigningRequest",
        "create_certificate_signing_request",
        "class",
        {},
        "method",
    )
    def create_certificate_signing_request(cls, kp, subject):
        """Create Certificate Signing Request.

        Parameters:
            kp: KeyPair
            subject: Subject.

        Returns:
            Created GXPkcs10."""
        if not subject or subject.find("CN=") == -1:
            raise ValueError("subject")

        pkc10 = GXPkcs10()
        pkc10.__algorithm = X9ObjectIdentifier.ID_EC_PUBLIC_KEY
        pkc10.__publicKey = kp[0]
        pkc10.__subject = subject
        if pkc10.__publicKey.scheme == Ecc.P256:
            ha = HashAlgorithm.SHA256WITH_ECDSA
        else:
            ha = HashAlgorithm.SHA384WITH_ECDSA
        pkc10.sign(kp[1], ha)
        return pkc10

    createCertificateSigningRequest = _deprecated_method(
        create_certificate_signing_request,
        "createCertificateSigningRequest",
        "create_certificate_signing_request",
    )

    @classmethod
    @_canonical_api("getCertificate", "get_certificate", "class", {}, "method")
    def get_certificate(cls, address, certifications):
        """Ask Gurux certificate server to generate the new certificate.

        Parameters:
            address: Certificate server address.
            certifications: List of certification requests.

        Returns:
            Generated certificate(s)."""
        usage = ""
        for it in certifications:
            if usage:
                usage += ", "
            usage += '{"KeyUsage":'
            if (
                _api_value(it, "certificate_type", "certificateType")
                == CertificateType.DIGITAL_SIGNATURE
            ):
                usage += str(int(KeyUsage.DIGITAL_SIGNATURE))
            elif (
                _api_value(it, "certificate_type", "certificateType")
                == CertificateType.KEY_AGREEMENT
            ):
                usage += str(int(KeyUsage.KEY_AGREEMENT))
            elif (
                _api_value(it, "certificate_type", "certificateType")
                == CertificateType.TLS
            ):
                usage += str(int(KeyUsage.DIGITAL_SIGNATURE | KeyUsage.KEY_AGREEMENT))
            else:
                raise ValueError("Invalid type.")

            if (
                _api_value(it, "extended_key_usage", "extendedKeyUsage")
                != ExtendedKeyUsage.NONE
            ):
                usage += ', "ExtendedKeyUsage":'
                usage += str(
                    int(_api_value(it, "extended_key_usage", "extendedKeyUsage"))
                )
            usage += ', "CSR":"'
            usage += _api_value(it.certificate, "to_der", "toDer")()
            usage += '"}'

        der = '{"Certificates":[' + usage + "]}"
        req = urllib.request.Request(address, der.encode("utf-8"), method="POST")
        req.add_header("Content-Type", "application/json")
        with urllib.request.urlopen(req) as response:
            result = response.read().decode("utf-8")
            pos = result.find("[")
            if pos == -1:
                raise ValueError("Certificates are missing.")
            result = result[pos + 2 :]
            pos = result.find("]")
            if pos == -1:
                raise ValueError("Certificates are missing.")

            result = result[0 : pos - 1]
            certs = []
            tmp = re.split(r'[";,]', result)
            tmp = [p for p in tmp if p.strip()]
            pos = 0
            for it in tmp:
                # Ignore empty.
                if it:
                    x509 = GXx509Certificate.from_der(it)
                    if _api_value(
                        _api_value(
                            certifications[pos].certificate, "public_key", "publicKey"
                        ),
                        "raw_value",
                        "rawValue",
                    ) != _api_value(
                        _api_value(x509, "public_key", "publicKey"),
                        "raw_value",
                        "rawValue",
                    ):
                        raise ValueError(
                            "Create certificate signingRequest generated wrong public key."
                        )
                    pos += 1
                    certs.append(x509)
        return certs

    getCertificate = _deprecated_method(
        get_certificate, "getCertificate", "get_certificate"
    )

    @classmethod
    def load(cls, path):
        """
        Load Pkcs10 Certificate Signing Request from the PEM (.csr) file.

            Parameters:
                path: File path.

            Returns:
                Created GXPkcs10 object.
        """

        with open(path, "r", encoding="utf-8") as file:
            return cls.from_pem(file.read())

    def save(self, path):
        """
        Save Pkcs #10 Certificate Signing Request to PEM file.

            Parameters:
                path: File path.
        """

        with open(path, "w", encoding="utf-8") as file:
            file.write(self.to_pem())

    @_canonical_api("toPem", "to_pem", "instance", {}, "method")
    def to_pem(self):
        """Pkcs #10 Certificate Signing Request in DER format.
        Returns:
            Public key as in PEM string."""
        sb = "-----BEGIN CERTIFICATE REQUEST-----\r"
        sb += self.to_der()
        sb += "-----END CERTIFICATE REQUEST-----\r"
        return sb

    toPem = _deprecated_method(to_pem, "toPem", "to_pem")

    @_canonical_api("toDer", "to_der", "instance", {}, "method")
    def to_der(self):
        """Pkcs #10 Certificate Signing Request in DER format.
        Returns:
            Public key as in PEM string."""
        return _GXCommon.to_base64(self.encoded)

    toDer = _deprecated_method(to_der, "toDer", "to_der")
