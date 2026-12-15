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
"""Public protocol APIs for GXx509Certificate; obsolete spellings remain compatible."""

import base64
import os

from .._api_migration import (
    _api_value,
    _canonical_api,
    _deprecated_method,
    _deprecated_property,
)

from .enums.CertificateVersion import CertificateVersion
from .enums.ExtendedKeyUsage import ExtendedKeyUsage
from .enums.HashAlgorithm import HashAlgorithm
from .enums.KeyUsage import KeyUsage
from ..enums.BerType import BerType

from ..objects.enums.CertificateType import CertificateType
from ..internal._GXCommon import _GXCommon
from ..ecdsa.enums.Ecc import Ecc
from ..GXByteBuffer import GXByteBuffer
from .HashAlgorithmConverter import HashAlgorithmConverter
from .GXAsn1ObjectIdentifier import GXAsn1ObjectIdentifier
from ..GXBitString import GXBitString
from ..ecdsa.GXEcdsa import GXEcdsa
from ..ecdsa.GXDLMSCertificateException import GXDLMSCertificateException
from .GXAsn1Sequence import GXAsn1Sequence
from .GXAsn1Integer import GXAsn1Integer
from .X509CertificateTypeConverter import X509CertificateTypeConverter
from .enums.X509CertificateType import X509CertificateType
from .X509NameConverter import X509NameConverter
from .enums.X509Name import X509Name
from ..GXArray import GXArray
from .GXAsn1Context import GXAsn1Context
from ..GXInt8 import GXInt8
from .enums.PkcsType import PkcsType


# pylint: disable=too-many-public-methods, too-many-instance-attributes
class GXx509Certificate:
    """
    x509 Certificate.
    """

    __description = ""
    """
    Description is extra metadata that is saved to PEM file.
    """

    __rawData = bytearray()
    """
    Loaded x509Certificate as raw data.
    """

    __subjectKeyIdentifier = bytearray()
    """
    This extension identifies the public key being certified.
    """

    __authorityKeyIdentifier = bytearray()
    """
    May be used either as a certificate or CRL extension. It identifies the
        
 public key to be used to verify the signature on this certificate or CRL.
        
 It enables distinct keys used by the same CA to be distinguished.
    """

    __authorityCertificationSerialNumber = None
    """
    Authority certification serial number.
    """

    __basicConstraints = False
    """
    Indicates if the Subject may act as a CA.
    """

    __extendedKeyUsage = ExtendedKeyUsage.NONE
    """
    Indicates that a certificate can be used as an TLS server or client certificate.
    """

    __signatureAlgorithm = HashAlgorithm.SHA256WITH_ECDSA
    """
    Signature algorithm.
    """

    __signatureParameters = None
    """
    Signature Parameters.
    """

    __publicKey = None
    """
    Public key.
    """

    __publicKeyAlgorithm = HashAlgorithm.NONE
    """
    Public Key algorithm.
    """

    __publicKeyParameters = None
    """
    Parameters.
    """

    __signature = bytearray()
    """
    Signature.
    """

    __subject = ""
    """
    Subject. Example: "CN=Test, O=Gurux, L=Tampere, C=FI".
    """

    __subjectAlternativeName = ""
    """
    Subject Alternative Name.
    """

    __issuer = ""
    """
    Issuer. Example: "CN=Test O=Gurux, L=Tampere, C=FI".
    """

    __issuerRaw = bytearray()
    """
    Raw Issuer in ASN1 format.
    """

    __authorityCertIssuer = ""
    """
    Authority Cert Issuer. Example: "CN=Test O=Gurux, L=Tampere, C=FI".
    """

    __serialNumber = None
    """
    Serial number.
    """

    __version = CertificateVersion.VERSION3
    """
    Version.
    """

    __validFrom = None
    """
    Validity from.
    """

    __validTo = None
    """
    Validity to.
    """

    __keyUsage = KeyUsage.NONE
    """
    Indicates the purpose for which the certified public key is used.
    """

    # pylint: disable=import-outside-toplevel
    @classmethod
    @_canonical_api("getFilePath", "get_file_path", "class", {}, "method")
    def get_file_path(cls, cert):
        """Returns the default file path."""
        from .GXAsn1Converter import GXAsn1Converter

        if _api_value(cert, "key_usage", "keyUsage") == KeyUsage.DIGITAL_SIGNATURE:
            path = "D"
        elif _api_value(cert, "key_usage", "keyUsage") == KeyUsage.KEY_AGREEMENT:
            path = "A"
        elif _api_value(cert, "key_usage", "keyUsage") == (
            KeyUsage.DIGITAL_SIGNATURE | KeyUsage.KEY_AGREEMENT
        ):
            path = "T"
        else:
            raise ValueError("Unknown certificate type.")

        st = GXAsn1Converter.hex_system_title_from_subject(cert.subject).strip()
        path += st + ".pem"
        if _api_value(cert, "public_key", "publicKey").scheme == Ecc.P256:
            path = os.path.join("Certificates", path)
        else:
            path = os.path.join("Certificates384", path)
        return path

    getFilePath = _deprecated_method(get_file_path, "getFilePath", "get_file_path")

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
    @_canonical_api("rawData", "raw_data", "instance", {}, "fget")
    def raw_data(self):
        """Loaded x509Certificate as raw data."""
        return self.__rawData

    rawData = _deprecated_property(raw_data, "rawData", "raw_data")

    @property
    @_canonical_api(
        "subjectKeyIdentifier", "subject_key_identifier_legacy", "instance", {}, "fget"
    )
    def subject_key_identifier_legacy(self):
        """This extension identifies the public key being certified."""
        return self.__subjectKeyIdentifier

    @subject_key_identifier_legacy.setter
    @_canonical_api(
        "subjectKeyIdentifier", "subject_key_identifier_legacy", "instance", {}, "fset"
    )
    def subject_key_identifier_legacy(self, value):
        """Execute the subject key identifier operation using the supplied protocol state."""
        self.__subjectKeyIdentifier = value

    subjectKeyIdentifier = _deprecated_property(
        subject_key_identifier_legacy,
        "subjectKeyIdentifier",
        "subject_key_identifier_legacy",
    )

    @property
    @_canonical_api(
        "authorityKeyIdentifier",
        "authority_key_identifier_legacy",
        "instance",
        {},
        "fget",
    )
    def authority_key_identifier_legacy(self):
        """May be used either as a certificate or CRL extension. It identifies the
        public key to be used to verify the signature on this certificate or CRL.
        It enables distinct keys used by the same CA to be distinguished."""
        return self.__authorityKeyIdentifier

    @authority_key_identifier_legacy.setter
    @_canonical_api(
        "authorityKeyIdentifier",
        "authority_key_identifier_legacy",
        "instance",
        {},
        "fset",
    )
    def authority_key_identifier_legacy(self, value):
        """Execute the authority key identifier operation using the supplied protocol state."""
        self.__authorityKeyIdentifier = value

    authorityKeyIdentifier = _deprecated_property(
        authority_key_identifier_legacy,
        "authorityKeyIdentifier",
        "authority_key_identifier_legacy",
    )

    @property
    @_canonical_api(
        "authorityCertificationSerialNumber",
        "authority_certification_serial_number",
        "instance",
        {},
        "fget",
    )
    def authority_certification_serial_number(self):
        """Authority certification serial number."""
        return self.__authorityCertificationSerialNumber

    @authority_certification_serial_number.setter
    @_canonical_api(
        "authorityCertificationSerialNumber",
        "authority_certification_serial_number",
        "instance",
        {},
        "fset",
    )
    def authority_certification_serial_number(self, value):
        """Execute the authority certification serial number operation using the supplied protocol state."""
        self.__authorityCertificationSerialNumber = value

    authorityCertificationSerialNumber = _deprecated_property(
        authority_certification_serial_number,
        "authorityCertificationSerialNumber",
        "authority_certification_serial_number",
    )

    @property
    @_canonical_api(
        "basicConstraints", "basic_constraints_legacy", "instance", {}, "fget"
    )
    def basic_constraints_legacy(self):
        """Indicates if the Subject may act as a CA."""
        return self.__basicConstraints

    @basic_constraints_legacy.setter
    @_canonical_api(
        "basicConstraints", "basic_constraints_legacy", "instance", {}, "fset"
    )
    def basic_constraints_legacy(self, value):
        """Execute the basic constraints operation using the supplied protocol state."""
        self.__basicConstraints = value

    basic_constraints = basic_constraints_legacy
    basicConstraints = _deprecated_property(
        basic_constraints_legacy, "basicConstraints", "basic_constraints_legacy"
    )

    @property
    @_canonical_api("extendedKeyUsage", "extended_key_usage", "instance", {}, "fget")
    def extended_key_usage(self):
        """Indicates that a certificate can be used as an TLS server or client certificate."""
        return self.__extendedKeyUsage

    @extended_key_usage.setter
    @_canonical_api("extendedKeyUsage", "extended_key_usage", "instance", {}, "fset")
    def extended_key_usage(self, value):
        """Execute the extended key usage operation using the supplied protocol state."""
        self.__extendedKeyUsage = value

    extendedKeyUsage = _deprecated_property(
        extended_key_usage, "extendedKeyUsage", "extended_key_usage"
    )

    @property
    @_canonical_api("signatureAlgorithm", "signature_algorithm", "instance", {}, "fget")
    def signature_algorithm(self):
        """Signature algorithm."""
        return self.__signatureAlgorithm

    @signature_algorithm.setter
    @_canonical_api("signatureAlgorithm", "signature_algorithm", "instance", {}, "fset")
    def signature_algorithm(self, value):
        """Execute the signature algorithm operation using the supplied protocol state."""
        self.__signatureAlgorithm = value

    signatureAlgorithm = _deprecated_property(
        signature_algorithm, "signatureAlgorithm", "signature_algorithm"
    )

    @property
    @_canonical_api(
        "signatureParameters", "signature_parameters", "instance", {}, "fget"
    )
    def signature_parameters(self):
        """Signature Parameters."""
        return self.__signatureParameters

    @signature_parameters.setter
    @_canonical_api(
        "signatureParameters", "signature_parameters", "instance", {}, "fset"
    )
    def signature_parameters(self, value):
        """Execute the signature parameters operation using the supplied protocol state."""
        self.__signatureParameters = value

    signatureParameters = _deprecated_property(
        signature_parameters, "signatureParameters", "signature_parameters"
    )

    @property
    @_canonical_api("publicKey", "public_key", "instance", {}, "fget")
    def public_key(self):
        """Public key."""
        return self.__publicKey

    @public_key.setter
    @_canonical_api("publicKey", "public_key", "instance", {}, "fset")
    def public_key(self, value):
        """Execute the public key operation using the supplied protocol state."""
        self.__publicKey = value

    publicKey = _deprecated_property(public_key, "publicKey", "public_key")

    @property
    @_canonical_api(
        "publicKeyAlgorithm", "public_key_algorithm", "instance", {}, "fget"
    )
    def public_key_algorithm(self):
        """Public Key algorithm."""
        return self.__publicKeyAlgorithm

    @public_key_algorithm.setter
    @_canonical_api(
        "publicKeyAlgorithm", "public_key_algorithm", "instance", {}, "fset"
    )
    def public_key_algorithm(self, value):
        """Execute the public key algorithm operation using the supplied protocol state."""
        self.__publicKeyAlgorithm = value

    publicKeyAlgorithm = _deprecated_property(
        public_key_algorithm, "publicKeyAlgorithm", "public_key_algorithm"
    )

    @property
    @_canonical_api(
        "publicKeyParameters", "public_key_parameters", "instance", {}, "fget"
    )
    def public_key_parameters(self):
        """Parameters."""
        return self.__publicKeyParameters

    @public_key_parameters.setter
    @_canonical_api(
        "publicKeyParameters", "public_key_parameters", "instance", {}, "fset"
    )
    def public_key_parameters(self, value):
        """Execute the public key parameters operation using the supplied protocol state."""
        self.__publicKeyParameters = value

    publicKeyParameters = _deprecated_property(
        public_key_parameters, "publicKeyParameters", "public_key_parameters"
    )

    @property
    def signature(self):
        """
        Signature.
        """
        return self.__signature

    @signature.setter
    def signature(self, value):
        self.__signature = value
        self.__rawData = None

    @property
    def subject(self):
        """
        Subject. Example: "CN=Test, O=Gurux, L=Tampere, C=FI".
        """
        return self.__subject

    @subject.setter
    def subject(self, value):
        self.__subject = value

    @property
    @_canonical_api(
        "subjectAlternativeName",
        "subject_alternative_name_legacy",
        "instance",
        {},
        "fget",
    )
    def subject_alternative_name_legacy(self):
        """Subject Alternative Name."""
        return self.__subjectAlternativeName

    @subject_alternative_name_legacy.setter
    @_canonical_api(
        "subjectAlternativeName",
        "subject_alternative_name_legacy",
        "instance",
        {},
        "fset",
    )
    def subject_alternative_name_legacy(self, value):
        """Execute the subject alternative name operation using the supplied protocol state."""
        self.__subjectAlternativeName = value

    subjectAlternativeName = _deprecated_property(
        subject_alternative_name_legacy,
        "subjectAlternativeName",
        "subject_alternative_name_legacy",
    )

    @property
    def issuer(self):
        """
        Issuer. Example: "CN=Test O=Gurux, L=Tampere, C=FI".
        """
        return self.__issuer

    @issuer.setter
    def issuer(self, value):
        self.__issuer = value

    @property
    @_canonical_api("issuerRaw", "issuer_raw", "instance", {}, "fget")
    def issuer_raw(self):
        """Raw Issuer in ASN1 format."""
        return self.__issuerRaw

    issuerRaw = _deprecated_property(issuer_raw, "issuerRaw", "issuer_raw")

    @property
    @_canonical_api(
        "authorityCertIssuer", "authority_cert_issuer_legacy", "instance", {}, "fget"
    )
    def authority_cert_issuer_legacy(self):
        """Authority Cert Issuer. Example: "CN=Test O=Gurux, L=Tampere, C=FI"."""
        return self.__authorityCertIssuer

    @authority_cert_issuer_legacy.setter
    @_canonical_api(
        "authorityCertIssuer", "authority_cert_issuer_legacy", "instance", {}, "fset"
    )
    def authority_cert_issuer_legacy(self, value):
        """Execute the authority cert issuer operation using the supplied protocol state."""
        self.__authorityCertIssuer = value

    authorityCertIssuer = _deprecated_property(
        authority_cert_issuer_legacy,
        "authorityCertIssuer",
        "authority_cert_issuer_legacy",
    )

    @property
    @_canonical_api("serialNumber", "serial_number", "instance", {}, "fget")
    def serial_number(self):
        """Serial number."""
        return self.__serialNumber

    @serial_number.setter
    @_canonical_api("serialNumber", "serial_number", "instance", {}, "fset")
    def serial_number(self, value):
        """Execute the serial number operation using the supplied protocol state."""
        self.__serialNumber = value

    serialNumber = _deprecated_property(serial_number, "serialNumber", "serial_number")

    @property
    def version(self):
        """
        Version.
        """
        return self.__version

    @property
    @_canonical_api("validFrom", "valid_from", "instance", {}, "fget")
    def valid_from(self):
        """Validity from."""
        return self.__validFrom

    @valid_from.setter
    @_canonical_api("validFrom", "valid_from", "instance", {}, "fset")
    def valid_from(self, value):
        """Execute the valid from operation using the supplied protocol state."""
        self.__validFrom = value

    validFrom = _deprecated_property(valid_from, "validFrom", "valid_from")

    @property
    @_canonical_api("validTo", "valid_to", "instance", {}, "fget")
    def valid_to(self):
        """Validity to."""
        return self.__validTo

    @valid_to.setter
    @_canonical_api("validTo", "valid_to", "instance", {}, "fset")
    def valid_to(self, value):
        """Execute the valid to operation using the supplied protocol state."""
        self.__validTo = value

    validTo = _deprecated_property(valid_to, "validTo", "valid_to")

    @property
    @_canonical_api("keyUsage", "key_usage", "instance", {}, "fget")
    def key_usage(self):
        """Indicates the purpose for which the certified public key is used."""
        return self.__keyUsage

    @key_usage.setter
    @_canonical_api("keyUsage", "key_usage", "instance", {}, "fset")
    def key_usage(self, value):
        """Execute the key usage operation using the supplied protocol state."""
        self.__keyUsage = value

    keyUsage = _deprecated_property(key_usage, "keyUsage", "key_usage")

    def __init__(self, data=None):
        """
        Constructor.
        """
        if data:
            self.__init(data)

    @classmethod
    @_canonical_api("fromHexString", "from_hex_string", "class", {}, "method")
    def from_hex_string(cls, data):
        """Create x509Certificate from hex string.

        Parameters:
            data: Hex string.
        Returns:
            x509 certificate"""
        cert = GXx509Certificate()
        cert.__init(GXByteBuffer.hex_to_bytes(data))
        return cert

    fromHexString = _deprecated_method(
        from_hex_string, "fromHexString", "from_hex_string"
    )

    @staticmethod
    def _pem_data(data):
        """Return the optional description prefix and the certificate DER."""
        from ssl import PEM_cert_to_DER_cert

        data = data.replace("\r\n", "\n").replace("\r", "\n")
        prefix, begin, rest = data.partition("-----BEGIN CERTIFICATE-----")
        body, end, _ = rest.partition("-----END CERTIFICATE-----")
        if not begin or not end:
            raise ValueError("Invalid PEM file.")
        raw = PEM_cert_to_DER_cert(begin + body + end)
        return prefix, raw

    @classmethod
    def load_public_key(cls, path):
        """Extract a pre-trusted meter key without requiring DLMS certificate extensions.

        This does not establish trust or validate the certificate chain. Use load()
        for the full DLMS certificate profile checks.
        """
        from .GXAsn1Converter import GXAsn1Converter
        from ..ecdsa.GXPublicKey import GXPublicKey

        with open(path, "r", encoding="utf-8") as file:
            _, raw = cls._pem_data(file.read())
        cert = GXAsn1Converter.from_byte_array(bytearray(raw))
        if not isinstance(cert, GXAsn1Sequence) or len(cert) != 3:
            raise GXDLMSCertificateException("Invalid X.509 certificate.")
        if (
            not isinstance(cert[0], GXAsn1Sequence)
            or not isinstance(cert[1], GXAsn1Sequence)
            or not isinstance(cert[2], GXBitString)
        ):
            raise GXDLMSCertificateException("Invalid X.509 certificate.")
        tbs = cert[0]
        # The explicit version field is absent from version 1 certificates.
        offset = 1 if tbs and isinstance(tbs[0], GXAsn1Context) else 0
        if len(tbs) <= 5 + offset:
            raise GXDLMSCertificateException("Missing certificate public key.")
        info = tbs[5 + offset]
        if (
            not isinstance(info, GXAsn1Sequence)
            or len(info) != 2
            or not isinstance(info[1], GXBitString)
            or info[1].pad_bits
            or len(info[1].value) not in (65, 97)
        ):
            raise GXDLMSCertificateException("Invalid certificate public key.")
        scheme = GXAsn1Converter._ec_scheme(info[0])
        key = GXPublicKey.from_raw_bytes(info[1].value)
        if key.scheme != scheme:
            raise GXDLMSCertificateException("Public key does not match the named curve.")
        GXEcdsa.validate(key)
        return key

    @classmethod
    @_canonical_api("fromPem", "from_pem", "class", {}, "method")
    def from_pem(cls, data):
        """Create x509Certificate from PEM string.

        Parameters:
            data: PEM string.

        Returns:
            x509 certificate"""
        prefix, raw = cls._pem_data(data)
        cert = cls(bytearray(raw))
        for line in prefix.splitlines():
            if line.startswith("#Description"):
                cert.description = line[len("#Description") :].strip()
        return cert

    fromPem = _deprecated_method(from_pem, "fromPem", "from_pem")

    @classmethod
    @_canonical_api("fromDer", "from_der", "class", {}, "method")
    def from_der(cls, der):
        """Create x509Certificate from DER Base64 encoded string.

        Parameters:
            der: Base64 DER string.

        Returns:
            x509 certificate"""
        raw = base64.b64decode("".join(der.split()), validate=True)
        return cls(bytearray(raw))

    fromDer = _deprecated_method(from_der, "fromDer", "from_der")

    # pylint: disable=import-outside-toplevel, too-many-locals, protected-access
    def __init(self, data):
        """Init using the supplied protocol values."""
        from .GXAsn1Converter import GXAsn1Converter
        from ..ecdsa.GXPublicKey import GXPublicKey

        self.__rawData = data
        seq = GXAsn1Converter.from_byte_array(data)
        if len(seq) != 3:
            raise GXDLMSCertificateException(
                "Invalid Certificate Version. Wrong number of elements in sequence."
            )

        if not isinstance(seq[0], GXAsn1Sequence):
            certType = GXAsn1Converter.__getCertificateType(data, seq)
            if certType == PkcsType.PKCS8:
                raise GXDLMSCertificateException(
                    "Invalid Certificate. This is PKCS 8 private key, not x509 certificate."
                )
            if certType == PkcsType.PKCS10:
                raise GXDLMSCertificateException(
                    "Invalid Certificate. This is PKCS 10 certification requests, not x509 certificate."
                )
            raise GXDLMSCertificateException("Invalid Certificate Version.")

        req_info = seq[0]

        if isinstance(req_info[0], GXAsn1Integer):
            raise GXDLMSCertificateException(
                "Invalid Certificate. DLMS certificate version number must be integer."
            )

        self.__version = CertificateVersion(req_info[0][0])
        self.__serialNumber = req_info[1]
        self.__signatureAlgorithm = HashAlgorithmConverter.from_string(
            str(req_info[2][0])
        )
        if self.__signatureAlgorithm not in [
            HashAlgorithm.SHA256WITH_ECDSA,
            HashAlgorithm.SHA384WITH_ECDSA,
        ]:
            raise Exception(
                "DLMS certificate must be signed with ECDSA with SHA256 or SHA384."
            )

        if len(req_info[2]) > 1:
            self.__signatureParameters = req_info[2][1]

        self.__issuerRaw = GXAsn1Converter.to_byte_array(req_info[3])
        self.__issuer = GXAsn1Converter.get_subject(req_info[3])

        validity = req_info[4]

        self.__validFrom = validity[0]
        self.__validTo = validity[1]
        self.__subject = GXAsn1Converter.get_subject(req_info[5])

        subject_pk_info = req_info[6]
        self.__publicKey = GXPublicKey.from_raw_bytes(subject_pk_info[1].value)
        GXEcdsa.validate(self.__publicKey)
        basicConstraintsExists = False
        if len(req_info) > 7:
            for s in req_info[7][0]:
                oid = s[0]
                value = s[2] if len(s) == 3 and isinstance(s[1], bool) else s[1]
                cert_type = X509CertificateTypeConverter.from_string(str(oid))

                if cert_type == X509CertificateType.SUBJECT_KEY_IDENTIFIER:
                    self.subject_key_identifier = value

                elif cert_type == X509CertificateType.SUBJECT_ALTERNATIVE_NAME:
                    alt_names = []
                    for it in value:
                        alt_names.append("DNS:" + it[0].decode("ascii"))
                    self.subject_alternative_name = ", ".join(alt_names)

                elif cert_type == X509CertificateType.AUTHORITY_KEY_IDENTIFIER:
                    for it in value:
                        if it.index == 0:
                            self.authority_key_identifier = it[0]
                        elif it.index == 1:
                            pairs = [
                                f"{X509NameConverter.from_string(str(k))}={v}"
                                for k, v in it[0][0]
                            ]
                            self.authority_cert_issuer = ", ".join(pairs)
                        elif it.index == 2:
                            self.__authorityCertificationSerialNumber = int.from_bytes(
                                it[0], "big"
                            )
                        else:
                            raise Exception(f"Invalid context. {it.index}")

                elif cert_type == X509CertificateType.KEY_USAGE:
                    if isinstance(value, GXBitString):
                        self.__keyUsage = KeyUsage(
                            _api_value(value, "to_integer", "toInteger")()
                        )
                    else:
                        self.__keyUsage = KeyUsage(
                            _api_value(value[2], "to_integer", "toInteger")()
                        )

                elif cert_type == X509CertificateType.EXTENDED_KEY_USAGE:
                    self.__extendedKeyUsage = ExtendedKeyUsage.NONE
                    for it in value:
                        if it.object_identifier == "1.3.6.1.5.5.7.3.1":
                            self.__extendedKeyUsage |= ExtendedKeyUsage.SERVER_AUTH
                        elif it.object_identifier == "1.3.6.1.5.5.7.3.2":
                            self.__extendedKeyUsage |= ExtendedKeyUsage.CLIENT_AUTH
                        else:
                            raise Exception("Invalid extended key usage.")

                elif cert_type == X509CertificateType.BASIC_CONSTRAINTS:
                    basicConstraintsExists = True
                    if not isinstance(value, GXAsn1Sequence):
                        raise ValueError("Invalid BasicConstraints.")
                    self.basic_constraints = bool(value and value[0] is True)

        if not basicConstraintsExists:
            cnFound = False
            for k, v in req_info[5]:
                if (
                    X509NameConverter.get_string(X509Name.CN) == str(k)
                    and len(str(v)) == 16
                ):
                    cnFound = True
                    break
            if not cnFound:
                raise GXDLMSCertificateException(
                    "Common name doesn't exist or system title is invalid."
                )

        if self.__keyUsage == KeyUsage.NONE:
            raise Exception("Key usage not present. It's mandatory.")

        if (
            self.__keyUsage & (KeyUsage.KEY_CERT_SIGN | KeyUsage.CRL_SIGN)
        ) and not basicConstraintsExists:
            raise Exception("Basic Constraints value not present. It's mandatory.")

        if (
            self.__keyUsage == (KeyUsage.DIGITAL_SIGNATURE | KeyUsage.KEY_AGREEMENT)
            and self.__extendedKeyUsage == ExtendedKeyUsage.NONE
        ):
            raise Exception("Extended key usage not present. It's mandatory for TLS.")

        if self.__extendedKeyUsage != ExtendedKeyUsage.NONE and self.__keyUsage != (
            KeyUsage.DIGITAL_SIGNATURE | KeyUsage.KEY_AGREEMENT
        ):
            raise Exception("Extended key usage present. It's used only for TLS.")

        self.__publicKeyAlgorithm = HashAlgorithmConverter.from_string(str(seq[1][0]))

        if self.__publicKeyAlgorithm not in [
            HashAlgorithm.SHA256WITH_ECDSA,
            HashAlgorithm.SHA384WITH_ECDSA,
        ]:
            raise Exception(
                "DLMS certificate must be signed with ECDSA with SHA256 or SHA384."
            )

        if len(seq[1]) > 1:
            self.__publicKeyParameters = seq[1][1]
        self.__signature = seq[2].value

    # pylint: disable=import-outside-toplevel,too-many-locals
    @_canonical_api("getDataList", "get_data_list", "instance", {}, "method")
    def get_data_list(self):
        """Return the current data list value."""
        from .GXAsn1Converter import GXAsn1Converter

        if not self.__serialNumber or self.__serialNumber < 0:
            raise ValueError("Invalid certificate serial number.")
        if not self.issuer:
            raise ValueError("Issuer is empty.")
        if not self.subject:
            raise ValueError("Subject is empty.")

        a = GXAsn1ObjectIdentifier(
            HashAlgorithmConverter.get_string(self.__signatureAlgorithm)
        )

        p = GXAsn1Context()
        p.append(GXInt8(self.version))

        s = GXAsn1Sequence()

        if self.__subjectKeyIdentifier:
            s1 = GXAsn1Sequence()
            s1.append(
                GXAsn1ObjectIdentifier(
                    X509CertificateTypeConverter.get_string(
                        X509CertificateType.SUBJECT_KEY_IDENTIFIER
                    )
                )
            )
            bb = GXByteBuffer()
            _api_value(bb, "set_uint8", "setUInt8")(BerType.OCTET_STRING)
            _GXCommon.set_object_count(len(self.__subjectKeyIdentifier), bb)
            bb.set(self.__subjectKeyIdentifier)
            s1.append(bb.array())
            s.append(s1)

            if (
                self.authority_key_identifier_legacy
                or self.authority_cert_issuer_legacy
                or self.authority_certification_serial_number
            ):
                s1 = GXAsn1Sequence()
                s1.append(
                    GXAsn1ObjectIdentifier(
                        X509CertificateTypeConverter.get_string(
                            X509CertificateType.AUTHORITY_KEY_IDENTIFIER
                        )
                    )
                )
                s.append(s1)
                s2 = GXAsn1Context()
                s2.index = 3
                c1 = GXAsn1Sequence()
                if self.authority_key_identifier_legacy:
                    c4 = GXAsn1Context()
                    c4.constructed = False
                    c4.index = 0
                    c4.append(self.authority_key_identifier_legacy)
                    c1.append(c4)
                    s1.append(GXAsn1Converter.to_byte_array(c1))

                if self.authority_cert_issuer_legacy:
                    c2 = GXAsn1Context()
                    c2.index = 1
                    c1.append(c2)
                    c3 = GXAsn1Context()
                    c3.index = 4
                    c2.append(c3)
                    c3.append(
                        GXAsn1Converter.encode_subject(
                            self.authority_cert_issuer_legacy
                        )
                    )
                    s2.append(c1)
                if self.authority_certification_serial_number:
                    c4 = GXAsn1Context()
                    c4.constructed = False
                    c4.index = 2
                    tmp5 = _api_value(
                        self.authority_certification_serial_number,
                        "to_byte_array",
                        "toByteArray",
                    )()
                    tmp5.reverse()
                    c4.append(tmp5)
                    c1.append(c4)
                    s1.append(GXAsn1Converter.to_byte_array(c1))
        # BasicConstraints
        s1 = GXAsn1Sequence()
        s1.append(
            GXAsn1ObjectIdentifier(
                X509CertificateTypeConverter.get_string(
                    X509CertificateType.BASIC_CONSTRAINTS
                )
            )
        )
        seq = GXAsn1Sequence()

        if self.__basicConstraints:
            s1.append(True)  # critical
            seq.append(True)  # cA
        elif self.__keyUsage == KeyUsage.NONE:
            raise Exception("Key usage not present.")

        s1.append(GXAsn1Converter.to_byte_array(seq))
        s.append(s1)

        # KeyUsage
        s1 = GXAsn1Sequence()
        s1.append(
            GXAsn1ObjectIdentifier(
                X509CertificateTypeConverter.get_string(X509CertificateType.KEY_USAGE)
            )
        )

        keyUsage = _GXCommon.swap_bits(self.__keyUsage)
        min_bit = min(bit for bit in KeyUsage if bit & keyUsage)
        ignore = min_bit.bit_length() - 1 if min_bit else 0

        bs = GXBitString(bytes((keyUsage,)), ignore % 8)
        s1.append(GXAsn1Converter.to_byte_array(bs))
        s.append(s1)

        # ExtendedKeyUsage
        if self.__extendedKeyUsage != ExtendedKeyUsage.NONE:
            s1 = GXAsn1Sequence()
            s1.append(
                GXAsn1ObjectIdentifier(
                    X509CertificateTypeConverter.get_string(
                        X509CertificateType.EXTENDED_KEY_USAGE
                    )
                )
            )
            s2 = GXAsn1Sequence()
            if self.__extendedKeyUsage & ExtendedKeyUsage.SERVER_AUTH:
                s2.append(GXAsn1ObjectIdentifier("1.3.6.1.5.5.7.3.1"))
            if self.__extendedKeyUsage & ExtendedKeyUsage.CLIENT_AUTH:
                s2.append(GXAsn1ObjectIdentifier("1.3.6.1.5.5.7.3.2"))

            s1.append(GXAsn1Converter.to_byte_array(s2))
            s.append(s1)

        valid = GXAsn1Sequence()
        valid.append(self.__validFrom)
        valid.append(self.__validTo)
        if self.__publicKey.scheme == Ecc.P256:
            alg = GXAsn1ObjectIdentifier("1.2.840.10045.3.1.7")
        else:
            alg = GXAsn1ObjectIdentifier("1.3.132.0.34")
        tmp3 = GXArray((GXAsn1ObjectIdentifier("1.2.840.10045.2.1"), alg))
        tmp4 = GXAsn1Context()
        tmp4.index = 3
        tmp4.append(s)

        tmp2 = GXArray(
            (
                tmp3,
                GXBitString(_api_value(self.__publicKey, "raw_value", "rawValue"), 0),
            )
        )
        if self.signature_parameters:
            p2 = GXArray((a, self.signature_parameters))
        else:
            p2 = GXArray((a,))

        return GXArray(
            (
                p,
                GXAsn1Integer(self.__serialNumber.to_bytes(
                    self.__serialNumber.bit_length() // 8 + 1, "big"
                )),
                p2,
                GXAsn1Converter.encode_subject(self.__issuer),
                valid,
                GXAsn1Converter.encode_subject(self.__subject),
                tmp2,
                tmp4,
            )
        )

    getDataList = _deprecated_method(get_data_list, "getDataList", "get_data_list")

    # pylint: disable=import-outside-toplevel
    @property
    def encoded(self):
        """Return this value in its existing encoded protocol representation."""
        from .GXAsn1Converter import GXAsn1Converter

        if self.__rawData:
            return self.__rawData
        tmp = GXArray(
            (
                GXAsn1ObjectIdentifier(
                    HashAlgorithmConverter.get_string(self.signature_algorithm)
                ),  # Don't remove the comma.
            )
        )
        list_ = GXArray((self.get_data_list(), tmp, GXBitString(self.signature, 0)))
        self.__rawData = GXAsn1Converter.to_byte_array(list_)
        return self.__rawData

    # pylint: disable=import-outside-toplevel
    @_canonical_api("getData", "get_data", "instance", {}, "method")
    def get_data(self):
        """Get data as byte array."""
        from .GXAsn1Converter import GXAsn1Converter

        return GXAsn1Converter.to_byte_array(self.get_data_list())

    getData = _deprecated_method(get_data, "getData", "get_data")

    def sign(self, key):
        """Sign this certificate with its issuer's P-256 or P-384 private key."""
        from .GXAsn1Converter import GXAsn1Converter

        self.signature_algorithm = (
            HashAlgorithm.SHA256WITH_ECDSA if key.scheme == Ecc.P256
            else HashAlgorithm.SHA384WITH_ECDSA
        )
        self.public_key_algorithm = self.signature_algorithm
        self.signature_parameters = None
        self.signature = GXAsn1Converter._encode_ecdsa_signature(
            GXEcdsa(key).sign(self.get_data())
        )

    def __str__(self):
        """Return the existing textual representation of this protocol value."""
        bb = ""
        if self.extended_key_usage == ExtendedKeyUsage.SERVER_AUTH:
            bb = "Server certificate" + os.linesep
        elif self.extended_key_usage == ExtendedKeyUsage.CLIENT_AUTH:
            bb = "Client certificate" + os.linesep
        elif self.extended_key_usage == (
            ExtendedKeyUsage.SERVER_AUTH | ExtendedKeyUsage.CLIENT_AUTH
        ):
            bb = "TLS certificate" + os.linesep
        bb += os.linesep
        bb += "Version: " + str(self.version)
        bb += os.linesep + "SerialNumber: " + str(self.serial_number)
        bb += os.linesep + "Signature: " + str(self.signature_algorithm)
        bb += ", OID = "
        bb += HashAlgorithmConverter.get_string(self.signature_algorithm)
        bb += os.linesep
        bb += "Issuer: " + self.issuer
        bb += os.linesep
        bb += "Validity: [From: " + str(self.valid_from)
        bb += " GMT To: " + str(self.valid_to) + " GMT]" + os.linesep
        bb += "Subject: "
        bb += self.subject
        bb += os.linesep
        bb += "Public Key Algorithm: "
        bb += str(self.public_key_algorithm)
        bb += os.linesep
        bb += "Key: "
        bb += _api_value(self.public_key, "to_hex", "toHex")()
        bb += os.linesep
        if self.public_key.scheme == Ecc.P256:
            bb += "ASN1 OID: prime256v1" + os.linesep
            bb += "NIST CURVE: P-256"
        elif self.public_key.scheme == Ecc.P384:
            bb += "ASN1 OID: prime384v1" + os.linesep
            bb += os.linesep
            bb += "NIST CURVE: P-384"
        bb += os.linesep
        bb += "Basic constraints: "
        bb += self.basic_constraints_legacy
        bb += os.linesep
        bb += "SubjectKeyIdentifier: "
        bb += GXByteBuffer.hex(self.subject_key_identifier_legacy, True)
        bb += os.linesep
        bb += "KeyUsage: "
        bb += str(self.key_usage)
        bb += os.linesep
        bb += "Signature Algorithm: "
        bb += str(self.signature_algorithm)
        bb += os.linesep
        bb += "Signature: "
        bb += GXByteBuffer.hex(self.signature, False)
        bb += os.linesep
        return bb

    @classmethod
    def load(cls, path):
        """
        Load x509 certificate from the PEM file.

            Parameters:
                path: File path.

            Returns:
                Created GXx509Certificate object.
        """
        with open(path, "r", encoding="utf-8") as file:
            return cls.from_pem(file.read())

    def save(self, path):
        """
        x509 certificate to PEM file.

            Parameters:
                path: File path.
        """
        with open(path, "w", encoding="utf-8") as file:
            file.write(self.to_pem())

    @_canonical_api("toPem", "to_pem", "instance", {}, "method")
    def to_pem(self):
        """x509 certificate in PEM format.
        *
        * @return Public key as in PEM string."""
        if not self.public_key:
            raise ValueError("Public or private key is not set.")
        from ssl import DER_cert_to_PEM_cert

        prefix = "#Description" + self.description + "\n" if self.description else ""
        return prefix + DER_cert_to_PEM_cert(bytes(self.encoded))

    toPem = _deprecated_method(to_pem, "toPem", "to_pem")

    @_canonical_api("toDer", "to_der", "instance", {}, "method")
    def to_der(self):
        """x509 certificate in DER format.
        *
        * @return Public key as in PEM string."""
        return base64.b64encode(self.encoded).decode("ascii")

    toDer = _deprecated_method(to_der, "toDer", "to_der")

    def __eq__(self, other):
        """Compare protocol values using the established equality rules."""
        return isinstance(
            other, GXx509Certificate
        ) and self.serial_number == _api_value(other, "serial_number", "serialNumber")

    # pylint: disable=import-outside-toplevel,protected-access
    @_canonical_api("isCertified", "is_certified", "instance", {}, "method")
    def is_certified(self, certifier):
        """Test is x509 file certified by the certifier.

        Parameters:
            certifier: Public key of the certifier.

        Returns:
            True, if certifier has certified the certificate."""
        from .GXAsn1Converter import GXAsn1Converter

        if not certifier:
            raise ValueError("certifier")
        # Get raw data
        tmp2 = GXByteBuffer()
        tmp2.set(self.encoded)
        GXAsn1Converter._getNext(tmp2)
        tmp2.size = tmp2.position
        tmp2.position = 1
        _GXCommon.get_object_count(tmp2)
        e = GXEcdsa(certifier)
        size = 32 if self.signature_algorithm == HashAlgorithm.SHA256WITH_ECDSA else 48
        signature = GXAsn1Converter._decode_ecdsa_signature(self.signature, size)
        return e.verify(
            signature,
            _api_value(tmp2, "sub_array", "subArray")(tmp2.position, tmp2.available()),
        )

    isCertified = _deprecated_method(is_certified, "isCertified", "is_certified")

    # pylint: disable=import-outside-toplevel, bare-except
    @classmethod
    def search(cls, folder, type_, systemtitle):
        """
        Search x509 Certificate from the PEM file in given folder.

            Parameters:
                folder: Folder to search.
                type: Certificate type.

            Returns:
                Created GXPkcs8 object.
        """
        from .GXAsn1Converter import GXAsn1Converter

        if type_ == CertificateType.DIGITAL_SIGNATURE:
            usage = KeyUsage.DIGITAL_SIGNATURE
        elif type_ == CertificateType.KEY_AGREEMENT:
            usage = KeyUsage.KEY_AGREEMENT
        elif type_ == CertificateType.TLS:
            usage = KeyUsage.DIGITAL_SIGNATURE | KeyUsage.KEY_AGREEMENT
        else:
            usage = KeyUsage.NONE
        subject = GXAsn1Converter.system_title_to_subject(systemtitle)
        certificates = []
        files = [
            f for f in os.listdir(folder) if os.path.isfile(os.path.join(folder, f))
        ]
        for it in files:
            if it.endswith(".pem") or it.endswith(".cer"):
                try:
                    cert = cls.load(it)
                    if (
                        usage
                        in (KeyUsage.NONE, _api_value(cert, "key_usage", "keyUsage"))
                    ) and cert.subject.contains(subject):
                        certificates.append(cert)
                except:
                    pass
        return certificates

    # pylint: disable=import-outside-toplevel
    @_canonical_api("getSystemTitle", "get_system_title", "instance", {}, "method")
    def get_system_title(self):
        """Returns system title from the certificate."""
        from .GXAsn1Converter import GXAsn1Converter

        if not self.subject:
            return None
        return GXByteBuffer.hex_to_bytes(
            GXAsn1Converter.hex_system_title_from_subject(self.subject)
        )

    getSystemTitle = _deprecated_method(
        get_system_title, "getSystemTitle", "get_system_title"
    )
