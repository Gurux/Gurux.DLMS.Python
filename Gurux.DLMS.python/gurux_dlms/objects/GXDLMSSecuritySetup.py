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
"""Public protocol APIs for GXDLMSSecuritySetup; obsolete spellings remain compatible."""

from __future__ import print_function

from .._api_migration import (
    _api_slot,
    _api_value,
    _canonical_api,
    _deprecated_method,
    _migrated_attribute,
)


from .GXDLMSObject import GXDLMSObject
from .IGXDLMSBase import IGXDLMSBase
from ..internal._GXCommon import _GXCommon
from ..GXByteBuffer import GXByteBuffer
from ..enums import ErrorCode, ObjectType, DataType
from .enums import (
    SecuritySuite,
    CertificateEntity,
    CertificateType,
    SecurityPolicy0,
    SecurityPolicy,
)
from .GXDLMSCertificateInfo import GXDLMSCertificateInfo
from ..enums.Security import Security
from .enums.GlobalKeyType import GlobalKeyType
from ..internal._GXLocalizer import _GXLocalizer
from ..asn.GXAsn1Converter import GXAsn1Converter
from ..asn.GXAsn1Integer import GXAsn1Integer


# pylint: disable=too-many-public-methods,too-many-instance-attributes
class GXDLMSSecuritySetup(GXDLMSObject, IGXDLMSBase):
    """
    Online help:
    http://www.gurux.fi/Gurux.DLMS.Objects.GXDLMSSecuritySetup
    """

    def __init__(self, ln="0.0.43.0.0.255", sn=0):
        """
        Constructor.

        ln : Logical Name of the object.
        sn : Short Name of the object.
        """
        super(GXDLMSSecuritySetup, self).__init__(ObjectType.SECURITY_SETUP, ln, sn)
        self.version = 1
        self.security_policy = SecurityPolicy0.NOTHING
        # Security policy for version 1.
        self.security_suite = SecuritySuite.SUITE_0
        self.certificates = []
        # Client system title.
        self.client_system_title = None
        # Server system title.
        self.server_system_title = None
        # Available certificates.
        self.certificates = []

    @_canonical_api("getValues", "get_values", "instance", {}, "method")
    def get_values(self):
        """Return native COSEM attribute values in protocol index order."""
        return [
            self.logical_name,
            self.security_policy,
            self.security_suite,
            self.client_system_title,
            self.server_system_title,
            self.certificates,
        ]

    getValues = _deprecated_method(get_values, "getValues", "get_values")

    #
    # Activates and strengthens the security policy.
    #
    # client: DLMS client that is used to generate action.
    # security: New security level.
    # Generated action.
    def activate(self, client, security):
        return client.method(self, 1, security, DataType.ENUM)

    #
    # Updates one or more global keys.
    #
    # client: DLMS client that is used to generate action.
    # kek: Master key, also known as Key Encrypting Key.
    # list: List of Global key types and keys.
    # Generated action.
    #
    @_canonical_api(
        "globalKeyTransfer", "global_key_transfer", "instance", {}, "method"
    )
    def global_key_transfer(self, client, kek, list_):
        # pylint: disable=import-outside-toplevel
        """Updates one or more global keys. client: DLMS client that is used to generate action. kek: Master key, also known as Key Encrypting Key. list: List of Global key types and keys. Generated action."""
        from ..secure.GXDLMSSecureClient import GXDLMSSecureClient

        if not list_:
            raise ValueError("Invalid list. It is empty.")
        bb = GXByteBuffer()
        _api_value(bb, "set_uint8", "setUInt8")(DataType.ARRAY)
        _api_value(bb, "set_uint8", "setUInt8")(int(len(list_)))
        for it in list_:
            _api_value(bb, "set_uint8", "setUInt8")(DataType.STRUCTURE)
            _api_value(bb, "set_uint8", "setUInt8")(2)
            _GXCommon.set_data(None, bb, DataType.ENUM, it[0])
            tmp = GXDLMSSecureClient.encrypt(kek, it[1])
            _GXCommon.set_data(None, bb, DataType.OCTET_STRING, tmp)
        return client.method(self, 2, bb.array(), DataType.ARRAY)

    globalKeyTransfer = _deprecated_method(
        global_key_transfer, "globalKeyTransfer", "global_key_transfer"
    )

    #
    # Agree on one or more symmetric keys using the key agreement
    #      algorithm.
    #
    # @param client
    # DLMS client that is used to generate action.
    # @param list
    # List of keys.
    # Generated action.
    #
    def __keyAgreement(self, client, list_):
        """Agree on one or more symmetric keys using the key agreement algorithm. DLMS client that is used to generate action. List of keys. Generated action."""
        if not list_:
            raise ValueError("Invalid list. It is empty.")
        bb = GXByteBuffer()
        _api_value(bb, "set_uint8", "setUInt8")(DataType.ARRAY)
        _api_value(bb, "set_uint8", "setUInt8")(int(len(list_)))
        for it in list_:
            _api_value(bb, "set_uint8", "setUInt8")(DataType.STRUCTURE)
            _api_value(bb, "set_uint8", "setUInt8")(2)
            _GXCommon.set_data(
                None, bb, DataType.ENUM, _api_value(it, "get_key", "getKey")()
            )
            _GXCommon.set_data(None, bb, DataType.OCTET_STRING, it)
        return client.method(self, 3, bb.array(), DataType.ARRAY)

    #
    # Agree on one or more symmetric keys using the key agreement
    #      algorithm.
    #
    # @param client
    # DLMS client that is used to generate action.
    # @param type
    # Global key type.
    # Generated action.
    @_canonical_api("keyAgreement", "key_agreement", "instance", {}, "method")
    def key_agreement(self, client, type_):
        """Agree on one or more symmetric keys using the key agreement algorithm. DLMS client that is used to generate action. Global key type. Generated action."""
        bb = GXByteBuffer()
        data = self.get_ephemeral_public_key_data(
            type_,
            _api_value(
                client.ciphering, "ephemeral_key_pair", "ephemeralKeyPair"
            ).public,
        )
        bb.set(data, 1, 64)
        print(
            "Signin public key: "
            + str(
                _api_value(
                    client.ciphering, "signing_key_pair", "signingKeyPair"
                ).public
            )
        )
        # sign = GXASymmetric.getEphemeralPublicKeySignature(type_ ,
        # client.ciphering.ephemeralKeyPair.public,
        # client.ciphering.signingKeyPair.private)
        #  bb.set(sign)
        # print("Data: " + GXByteBuffer.hex(data))
        # print("Sign: " + GXByteBuffer.hex(sign))
        list_ = []
        list_.append((type_, bb.array()))
        return self.__keyAgreement(client, list_)

    keyAgreement = _deprecated_method(key_agreement, "keyAgreement", "key_agreement")

    @_canonical_api("generateKeyPair", "generate_key_pair", "instance", {}, "method")
    def generate_key_pair(self, client, type_):
        """Execute the generate key pair operation using the supplied protocol state."""
        return client.method(self, 4, type_, DataType.ENUM)

    generateKeyPair = _deprecated_method(
        generate_key_pair, "generateKeyPair", "generate_key_pair"
    )

    @_canonical_api(
        "generateCertificate", "generate_certificate", "instance", {}, "method"
    )
    def generate_certificate(self, client, type_):
        """Execute the generate certificate operation using the supplied protocol state."""
        return client.method(self, 5, type_, DataType.ENUM)

    generateCertificate = _deprecated_method(
        generate_certificate, "generateCertificate", "generate_certificate"
    )

    @_canonical_api("importCertificate", "import_certificate", "instance", {}, "method")
    def import_certificate(self, client, certificate):
        """Execute the import certificate operation using the supplied protocol state."""
        return client.method(self, 6, certificate.encoded, DataType.OCTET_STRING)

    importCertificate = _deprecated_method(
        import_certificate, "importCertificate", "import_certificate"
    )

    @classmethod
    @_canonical_api("verifyIssuer", "verify_issuer", "class", {}, "method")
    def verify_issuer(cls, issuer):
        """Verify that issuer is in ASN1 format.

        :param issuer: Certificate issuer as bytes.
        :raises ValueError: If the issuer is invalid or not in ASN1 format."""
        try:
            if not issuer:
                raise ValueError("Issuer is empty.")
            GXAsn1Converter.from_byte_array(issuer)
        except Exception:
            raise ValueError("Invalid issuer. Issuer must be in ASN1 format.")

    verifyIssuer = _deprecated_method(verify_issuer, "verifyIssuer", "verify_issuer")

    @_canonical_api(
        "exportCertificateByEntity",
        "export_certificate_by_entity",
        "instance",
        {"systemTitle": "system_title"},
        "method",
    )
    def export_certificate_by_entity(self, client, entity, type_, system_title):
        """Execute the export certificate by entity operation using the supplied protocol state."""
        if not system_title:
            raise ValueError("Invalid system title.")
        bb = GXByteBuffer()
        _api_value(bb, "set_uint8", "setUInt8")(DataType.STRUCTURE)
        _api_value(bb, "set_uint8", "setUInt8")(2)
        _api_value(bb, "set_uint8", "setUInt8")(DataType.ENUM)
        _api_value(bb, "set_uint8", "setUInt8")(0)
        _api_value(bb, "set_uint8", "setUInt8")(DataType.STRUCTURE)
        _api_value(bb, "set_uint8", "setUInt8")(3)
        _api_value(bb, "set_uint8", "setUInt8")(DataType.ENUM)
        _api_value(bb, "set_uint8", "setUInt8")(entity)
        _api_value(bb, "set_uint8", "setUInt8")(DataType.ENUM)
        _api_value(bb, "set_uint8", "setUInt8")(type_)
        _GXCommon.set_data(None, bb, DataType.OCTET_STRING, system_title)
        return client.method(self, 7, bb.array(), DataType.STRUCTURE)

    exportCertificateByEntity = _deprecated_method(
        export_certificate_by_entity,
        "exportCertificateByEntity",
        "export_certificate_by_entity",
    )

    @_canonical_api(
        "exportCertificateBySerial",
        "export_certificate_by_serial",
        "instance",
        {"serialNumber": "serial_number"},
        "method",
    )
    def export_certificate_by_serial(self, client, serial_number, issuer):
        """Execute the export certificate by serial operation using the supplied protocol state."""
        self.verify_issuer(issuer)
        bb = GXByteBuffer()
        _api_value(bb, "set_uint8", "setUInt8")(DataType.STRUCTURE)
        _api_value(bb, "set_uint8", "setUInt8")(2)
        _api_value(bb, "set_uint8", "setUInt8")(DataType.ENUM)
        _api_value(bb, "set_uint8", "setUInt8")(1)
        _api_value(bb, "set_uint8", "setUInt8")(DataType.STRUCTURE)
        _api_value(bb, "set_uint8", "setUInt8")(2)
        sn = GXAsn1Converter.to_byte_array(GXAsn1Integer(serial_number))
        _GXCommon.set_data(None, bb, DataType.OCTET_STRING, sn)
        _GXCommon.set_data(None, bb, DataType.OCTET_STRING, issuer)
        return client.method(self, 7, bb.array(), DataType.STRUCTURE)

    exportCertificateBySerial = _deprecated_method(
        export_certificate_by_serial,
        "exportCertificateBySerial",
        "export_certificate_by_serial",
    )

    @_canonical_api(
        "removeCertificateByEntity",
        "remove_certificate_by_entity",
        "instance",
        {"systemTitle": "system_title"},
        "method",
    )
    def remove_certificate_by_entity(self, client, entity, type_, system_title):
        """Execute the remove certificate by entity operation using the supplied protocol state."""
        bb = GXByteBuffer()
        _api_value(bb, "set_uint8", "setUInt8")(DataType.STRUCTURE)
        _api_value(bb, "set_uint8", "setUInt8")(2)
        _api_value(bb, "set_uint8", "setUInt8")(DataType.ENUM)
        _api_value(bb, "set_uint8", "setUInt8")(0)
        _api_value(bb, "set_uint8", "setUInt8")(DataType.STRUCTURE)
        _api_value(bb, "set_uint8", "setUInt8")(3)
        _api_value(bb, "set_uint8", "setUInt8")(DataType.ENUM)
        _api_value(bb, "set_uint8", "setUInt8")(entity)
        _api_value(bb, "set_uint8", "setUInt8")(DataType.ENUM)
        _api_value(bb, "set_uint8", "setUInt8")(type_)
        _GXCommon.set_data(None, bb, DataType.OCTET_STRING, system_title)
        return client.method(self, 8, bb.array(), DataType.STRUCTURE)

    removeCertificateByEntity = _deprecated_method(
        remove_certificate_by_entity,
        "removeCertificateByEntity",
        "remove_certificate_by_entity",
    )

    @_canonical_api(
        "removeCertificateBySerial",
        "remove_certificate_by_serial",
        "instance",
        {"serialNumber": "serial_number"},
        "method",
    )
    def remove_certificate_by_serial(self, client, serial_number, issuer):
        """Execute the remove certificate by serial operation using the supplied protocol state."""
        bb = GXByteBuffer()
        _api_value(bb, "set_uint8", "setUInt8")(DataType.STRUCTURE)
        _api_value(bb, "set_uint8", "setUInt8")(2)
        _api_value(bb, "set_uint8", "setUInt8")(DataType.ENUM)
        _api_value(bb, "set_uint8", "setUInt8")(1)
        _api_value(bb, "set_uint8", "setUInt8")(DataType.STRUCTURE)
        _api_value(bb, "set_uint8", "setUInt8")(2)
        _GXCommon.set_data(None, bb, DataType.OCTET_STRING, serial_number.encode())
        _GXCommon.set_data(None, bb, DataType.OCTET_STRING, issuer.encode())
        return client.method(self, 8, bb.array(), DataType.STRUCTURE)

    removeCertificateBySerial = _deprecated_method(
        remove_certificate_by_serial,
        "removeCertificateBySerial",
        "remove_certificate_by_serial",
    )

    @classmethod
    @_canonical_api(
        "systemTitleToSubject",
        "system_title_to_subject",
        "class",
        {"systemTitle": "system_title"},
        "method",
    )
    def system_title_to_subject(cls, system_title):
        """Execute the system title to subject operation using the supplied protocol state."""
        bb = GXByteBuffer(system_title)
        _api_value(bb, "set_uint8", "setUInt8")(0, 0)
        _api_value(bb, "set_uint8", "setUInt8")(0, 1)
        _api_value(bb, "set_uint8", "setUInt8")(0, 2)
        subject = "CN=" + str(system_title, 0, 3)
        subject += str(_api_value(bb, "get_uint64", "getUInt64")())
        return subject

    systemTitleToSubject = _deprecated_method(
        system_title_to_subject, "systemTitleToSubject", "system_title_to_subject"
    )

    def invoke(self, settings, e):
        # pylint: disable=bad-option-value,redefined-variable-type
        """Dispatch a COSEM method request and record unsupported access on the event."""
        if e.index == 1:
            if self.version == 0:
                self.security_policy = SecurityPolicy0(e.parameters)
                if self.security_policy == SecurityPolicy0.AUTHENTICATED:
                    settings.cipher.security = Security.AUTHENTICATION
                elif self.security_policy == SecurityPolicy0.ENCRYPTED:
                    settings.cipher.security = Security.ENCRYPTION
                elif self.security_policy == SecurityPolicy0.AUTHENTICATED_ENCRYPTED:
                    settings.cipher.security = Security.AUTHENTICATION_ENCRYPTION
            elif self.version == 1:
                self.security_policy = SecurityPolicy(e.parameters)
                if self.security_policy & SecurityPolicy.AUTHENTICATED_RESPONSE != 0:
                    settings.cipher.security = Security(
                        settings.cipher.security | Security.AUTHENTICATION
                    )
                if self.security_policy & SecurityPolicy.ENCRYPTED_RESPONSE != 0:
                    settings.cipher.security = Security(
                        settings.cipher.security | Security.ENCRYPTION
                    )
        elif e.index == 2:
            from ..secure.GXDLMSSecureClient import GXDLMSSecureClient
            try:
                if not isinstance(e.parameters,(list,tuple)) or not e.parameters:raise ValueError('Empty key transfer')
                staged={}
                for item in e.parameters:
                    if not isinstance(item,(list,tuple)) or len(item)!=2:raise ValueError('Invalid key descriptor')
                    identifier=int(item[0])
                    if identifier not in (0,1,2,3) or identifier in staged:raise ValueError('Invalid or duplicate key identifier')
                    value=GXDLMSSecureClient.decrypt(settings.kek,item[1])
                    if len(value)!=(32 if self.security_suite==2 else 16):raise ValueError('Invalid key length')
                    staged[identifier]=bytearray(value)
                for identifier,value in staged.items():setattr(self,{0:'guek',1:'gbek',2:'gak',3:'kek'}[identifier],value)
                e._staged_keys=staged
            except (ValueError,TypeError,IndexError):
                e.error=ErrorCode.READ_WRITE_DENIED
        elif e.index == 3:
            e.rror = ErrorCode.HARDWARE_FAULT
        elif e.index == 4:
            e.rror = ErrorCode.HARDWARE_FAULT
        elif e.index == 5:
            e.rror = ErrorCode.HARDWARE_FAULT
        elif e.index == 6:
            e.rror = ErrorCode.HARDWARE_FAULT
        elif e.index == 8:
            e.error = ErrorCode.READ_WRITE_DENIED
        else:
            e.error = ErrorCode.READ_WRITE_DENIED

    @classmethod
    @_canonical_api("applyKeys", "apply_keys", "class", {}, "method")
    def apply_keys(cls, settings, e):
        # pylint: disable=import-outside-toplevel
        """Execute the apply keys operation using the supplied protocol state."""
        from ..secure.GXDLMSSecureClient import GXDLMSSecureClient

        if e.error!=ErrorCode.OK:return
        for identifier,value in getattr(e,'_staged_keys',{}).items():
            if identifier==0:settings.cipher.block_cipher_key=value
            elif identifier==1:settings.cipher.broadcast_block_cipher_key=value
            elif identifier==2:settings.cipher.authentication_key=value
            elif identifier==3:settings.kek=value

    applyKeys = _deprecated_method(apply_keys, "applyKeys", "apply_keys")

    @_canonical_api(
        "getAttributeIndexToRead",
        "get_attribute_index_to_read",
        "instance",
        {},
        "method",
    )
    def get_attribute_index_to_read(self, all_):
        """Select readable attributes using the access flags and prior read state."""
        attributes = []
        if all_ or not self.logical_name:
            attributes.append(1)
        if all_ or self.can_read(2):
            attributes.append(2)
        if all_ or self.can_read(3):
            attributes.append(3)
        if all_ or self.can_read(4):
            attributes.append(4)
        if all_ or self.can_read(5):
            attributes.append(5)
        if self.version != 0:
            if all_ or self.can_read(6):
                attributes.append(6)
        return attributes

    getAttributeIndexToRead = _deprecated_method(
        get_attribute_index_to_read,
        "getAttributeIndexToRead",
        "get_attribute_index_to_read",
    )

    @_canonical_api(
        "getAttributeCount", "get_attribute_count", "instance", {}, "method"
    )
    def get_attribute_count(self):
        """Return the number of attributes supported by this object version."""
        if self.version == 0:
            return 5
        return 6

    getAttributeCount = _deprecated_method(
        get_attribute_count, "getAttributeCount", "get_attribute_count"
    )

    @_canonical_api("getMethodCount", "get_method_count", "instance", {}, "method")
    def get_method_count(self):
        """Return the number of methods supported by this object version."""
        if self.version == 0:
            return 2
        return 8

    getMethodCount = _deprecated_method(
        get_method_count, "getMethodCount", "get_method_count"
    )

    @_canonical_api("getNames", "get_names", "instance", {}, "method")
    def get_names(self):
        """Return display labels in COSEM attribute-index order."""
        return (
            _GXLocalizer.gettext("Logical name"),
            _GXLocalizer.gettext("Security policy"),
            _GXLocalizer.gettext("Security suite"),
            _GXLocalizer.gettext("Client system title"),
            _GXLocalizer.gettext("Server system title"),
            _GXLocalizer.gettext("Certificates"),
        )

    getNames = _deprecated_method(get_names, "getNames", "get_names")

    @_canonical_api("getMethodNames", "get_method_names", "instance", {}, "method")
    def get_method_names(self):
        """Return display labels in COSEM method-index order."""
        return (
            _GXLocalizer.gettext("Adjust to quarter"),
            _GXLocalizer.gettext("Adjust to measuring period"),
            _GXLocalizer.gettext("Adjust to minute"),
            _GXLocalizer.gettext("Adjust to preset time"),
            _GXLocalizer.gettext("Preset adjusting time"),
            _GXLocalizer.gettext("Shift time"),
        )

    getMethodNames = _deprecated_method(
        get_method_names, "getMethodNames", "get_method_names"
    )

    @_canonical_api("getDataType", "get_data_type", "instance", {}, "method")
    def get_data_type(self, index):
        """Return the DLMS wire type of the requested attribute or value."""
        if index == 1:
            ret = DataType.OCTET_STRING
        elif index == 2:
            ret = DataType.ENUM
        elif index == 3:
            ret = DataType.ENUM
        elif index == 4:
            ret = DataType.OCTET_STRING
        elif index == 5:
            ret = DataType.OCTET_STRING
        elif self.version > 0:
            if index == 6:
                ret = DataType.ARRAY
            else:
                raise ValueError("getDataType failed. Invalid attribute index.")
        else:
            raise ValueError("getDataType failed. Invalid attribute index.")
        return ret

    getDataType = _deprecated_method(get_data_type, "getDataType", "get_data_type")

    @classmethod
    @_canonical_api(
        "getCertificatesByteArray", "get_certificates_byte_array", "class", {}, "method"
    )
    def get_certificates_byte_array(cls, settings):
        """Return the current certificates byte array value."""
        bb = GXByteBuffer()
        _api_value(bb, "set_uint8", "setUInt8")(DataType.ARRAY)
        if settings.cipher.certificates:
            _GXCommon.set_object_count(len(settings.cipher.certificates), bb)
            for it in settings.cipher.certificates:
                _api_value(bb, "set_uint8", "setUInt8")(DataType.STRUCTURE)
                _GXCommon.set_object_count(6, bb)
                _api_value(bb, "set_uint8", "setUInt8")(DataType.ENUM)
                _api_value(bb, "set_uint8", "setUInt8")(CertificateEntity.SERVER)
                _api_value(bb, "set_uint8", "setUInt8")(DataType.ENUM)
                _api_value(bb, "set_uint8", "setUInt8")(
                    CertificateType.DIGITAL_SIGNATURE
                )
                _GXCommon.add_string(
                    _api_value(it, "serial_number", "serialNumber"), bb
                )
                _GXCommon.add_string(it.issuer, bb)
                _GXCommon.add_string(it.subject, bb)
                _GXCommon.add_string("", bb)
        else:
            _api_value(bb, "set_uint8", "setUInt8")(0)
        return bb.array()

    getCertificatesByteArray = _deprecated_method(
        get_certificates_byte_array,
        "getCertificatesByteArray",
        "get_certificates_byte_array",
    )

    @_canonical_api("getValue", "get_value", "instance", {}, "method")
    def get_value(self, settings, e):
        # pylint: disable=bad-option-value,redefined-variable-type
        """Read the requested COSEM attribute and report invalid access in the event."""
        if e.index == 1:
            ret = _GXCommon.logical_name_to_bytes(self.logical_name)
        elif e.index == 2:
            ret = self.security_policy
        elif e.index == 3:
            ret = self.security_suite
        elif e.index == 4:
            ret = self.client_system_title
        elif e.index == 5:
            ret = self.server_system_title
        elif e.index == 6:
            ret = self.get_certificates_byte_array(settings)
        else:
            ret = None
            e.error = ErrorCode.READ_WRITE_DENIED
        return ret

    getValue = _deprecated_method(get_value, "getValue", "get_value")

    @_canonical_api(
        "updateSertificates", "update_sertificates", "instance", {}, "method"
    )
    def update_sertificates(self, list_):
        """Execute the update sertificates operation using the supplied protocol state."""
        self.certificates = []
        if list_:
            for it in list_:
                info = GXDLMSCertificateInfo()
                info.entity = CertificateEntity(it[0])
                info.type_ = CertificateType(it[1])
                _api_slot(info, "serial_number", "serialNumber").value = it[2]
                info.issuer = it[3]
                info.subject = it[4]
                _api_slot(info, "subject_alt_name", "subjectAltName").value = it[5]
                self.certificates.append(info)

    updateSertificates = _deprecated_method(
        update_sertificates, "updateSertificates", "update_sertificates"
    )

    @_canonical_api("setValue", "set_value", "instance", {}, "method")
    def set_value(self, settings, e):
        # pylint: disable=bad-option-value,redefined-variable-type
        """Assign a decoded COSEM attribute and report invalid access in the event."""
        if e.index == 1:
            self.logical_name = _GXCommon.to_logical_name(e.value)
        elif e.index == 2:
            if _api_value(settings, "is_server", "isServer"):
                e.error = ErrorCode.READ_WRITE_DENIED
            else:
                if self.version == 0:
                    self.security_policy = SecurityPolicy0(e.value)
                else:
                    self.security_policy = SecurityPolicy(e.value)
        elif e.index == 3:
            self.security_suite = e.value
        elif e.index == 4:
            self.client_system_title = e.value
        elif e.index == 5:
            self.server_system_title = e.value
        elif e.index == 6:
            self.update_sertificates(e.value)
        else:
            e.error = ErrorCode.READ_WRITE_DENIED

    setValue = _deprecated_method(set_value, "setValue", "set_value")

    @classmethod
    @_canonical_api(
        "getEphemeralPublicKeyData",
        "get_ephemeral_public_key_data",
        "class",
        {"keyId": "key_id", "ephemeralKey": "ephemeral_key"},
        "method",
    )
    def get_ephemeral_public_key_data(cls, key_id, ephemeral_key):
        # pylint: disable=unused-argument
        # tmp =
        # (GXAsn1Converter.fromByteArray(ephemeralKey.getEncoded())).get(1)
        # epk = GXByteBuffer(tmp.value)
        # epk.setUInt8(int(keyId), 0)
        # return epk
        """Return the current ephemeral public key data value."""
        return None

    getEphemeralPublicKeyData = _deprecated_method(
        get_ephemeral_public_key_data,
        "getEphemeralPublicKeyData",
        "get_ephemeral_public_key_data",
    )

    def load(self, reader):
        """Restore COSEM attributes from the supplied Gurux XML reader."""
        self.security_policy = SecurityPolicy(
            _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )("SecurityPolicy")
        )
        self.security_suite = SecuritySuite(
            _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )("SecuritySuite")
        )
        str_ = _api_value(
            reader, "read_element_content_as_string", "readElementContentAsString"
        )("ClientSystemTitle")
        if str_ is None:
            self.client_system_title = None
        else:
            self.client_system_title = GXByteBuffer.hex_to_bytes(str_)
        str_ = _api_value(
            reader, "read_element_content_as_string", "readElementContentAsString"
        )("ServerSystemTitle")
        if str_ is None:
            self.server_system_title = None
        else:
            self.server_system_title = GXByteBuffer.hex_to_bytes(str_)
        self.certificates = []
        if _api_value(reader, "is_start_element", "isStartElement")(
            "Certificates", True
        ):
            while _api_value(reader, "is_start_element", "isStartElement")(
                "Item", True
            ):
                it = GXDLMSCertificateInfo()
                self.certificates.append(it)
                it.entity = CertificateEntity(
                    _api_value(
                        reader, "read_element_content_as_int", "readElementContentAsInt"
                    )("Entity")
                )
                it.type_ = CertificateType(
                    _api_value(
                        reader, "read_element_content_as_int", "readElementContentAsInt"
                    )("Type")
                )
                _api_slot(it, "serial_number", "serialNumber").value = _api_value(
                    reader,
                    "read_element_content_as_string",
                    "readElementContentAsString",
                )("SerialNumber")
                it.issuer = _api_value(
                    reader,
                    "read_element_content_as_string",
                    "readElementContentAsString",
                )("Issuer")
                it.subject = _api_value(
                    reader,
                    "read_element_content_as_string",
                    "readElementContentAsString",
                )("Subject")
                _api_slot(it, "subject_alt_name", "subjectAltName").value = _api_value(
                    reader,
                    "read_element_content_as_string",
                    "readElementContentAsString",
                )("SubjectAltName")
            _api_value(reader, "read_end_element", "readEndElement")("Certificates")

    def save(self, writer):
        """Write the current COSEM attributes to the supplied Gurux XML writer."""
        _api_value(writer, "write_element_string", "writeElementString")(
            "SecurityPolicy", int(self.security_policy)
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "SecuritySuite", int(self.security_suite)
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "ClientSystemTitle", GXByteBuffer.hex(self.client_system_title)
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "ServerSystemTitle", GXByteBuffer.hex(self.server_system_title)
        )
        _api_value(writer, "write_start_element", "writeStartElement")("Certificates")
        if self.certificates:
            for it in self.certificates:
                _api_value(writer, "write_start_element", "writeStartElement")("Item")
                _api_value(writer, "write_element_string", "writeElementString")(
                    "Entity", it.entity
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "Type", it.type_
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "SerialNumber", _api_value(it, "serial_number", "serialNumber")
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "Issuer", it.issuer
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "Subject", it.subject
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "SubjectAltName",
                    _api_value(it, "subject_alt_name", "subjectAltName"),
                )
                _api_value(writer, "write_end_element", "writeEndElement")()
        _api_value(writer, "write_end_element", "writeEndElement")()

    client_system_title, clientSystemTitle = _migrated_attribute(
        "clientSystemTitle", "client_system_title"
    )
    logical_name, logicalName = _migrated_attribute("logicalName", "logical_name")
    security_policy, securityPolicy = _migrated_attribute(
        "securityPolicy", "security_policy"
    )
    security_suite, securitySuite = _migrated_attribute(
        "securitySuite", "security_suite"
    )
    server_system_title, serverSystemTitle = _migrated_attribute(
        "serverSystemTitle", "server_system_title"
    )
