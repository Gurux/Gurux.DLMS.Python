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
"""Public protocol APIs for GXAsn1Converter; obsolete spellings remain compatible."""

import datetime

from gurux_dlms.GXByteBuffer import GXByteBuffer
from gurux_dlms.objects.enums.CertificateType import CertificateType
from gurux_dlms.internal._GXCommon import _GXCommon
from gurux_dlms.enums.BerType import BerType

from .._api_migration import _api_value, _canonical_api, _deprecated_method

from ..GXDLMSInsufficientDataException import GXDLMSInsufficientDataException
from .GXAsn1Context import GXAsn1Context
from .enums.X509Name import X509Name
from .enums.X9ObjectIdentifier import X9ObjectIdentifier
from .X9ObjectIdentifierConverter import X9ObjectIdentifierConverter
from ..ecdsa.enums.Ecc import Ecc
from .GXAsn1Ia5String import GXAsn1Ia5String
from .GXAsn1Utf8String import GXAsn1Utf8String
from .GXAsn1ObjectIdentifier import GXAsn1ObjectIdentifier
from .X509NameConverter import X509NameConverter
from .GXAsn1Sequence import GXAsn1Sequence
from .GXAsn1Integer import GXAsn1Integer
from ..GXBitString import GXBitString
from .enums.KeyUsage import KeyUsage
from .GXx509Certificate import GXx509Certificate
from .enums.PkcsType import PkcsType
from ..GXInt8 import GXInt8
from ..GXInt16 import GXInt16
from ..GXInt32 import GXInt32
from ..GXInt64 import GXInt64
from ..GXArray import GXArray
from ..asn.GXAsn1PublicKey import GXAsn1PublicKey


class GXAsn1Converter:
    """
    ASN1 converter. This class is used to convert public and private keys to byte array and vice verse.
    """

    @classmethod
    @_canonical_api("encodeSubject", "encode_subject", "class", {}, "method")
    def encode_subject(cls, value):
        """Execute the encode subject operation using the supplied protocol state."""
        list_ = []
        for tmp in value.split(","):
            it = tmp.split("=")
            if len(it) != 2:
                raise ValueError("Invalid subject.")
            name = X509Name.valueof_string(it[0].strip())
            if name == X509Name.C:
                # Country code is printable string
                val = it[1]
            elif name == X509Name.E:
                # email address in Verisign certificates
                val = GXAsn1Ia5String(it[1].strip())
            else:
                val = GXAsn1Utf8String(it[1].strip())
            oid = X509NameConverter.get_string(name)
            list_.append((GXAsn1ObjectIdentifier(oid), val))
        return list_

    encodeSubject = _deprecated_method(
        encode_subject, "encodeSubject", "encode_subject"
    )

    @classmethod
    @_canonical_api("getSubject", "get_subject", "class", {}, "method")
    def get_subject(cls, values):
        """Return the current subject value."""
        sb = ""
        first = True
        for k, v in values:
            if first:
                first = False
            else:
                sb += ", "
            sb += str(X509NameConverter.from_string(str(k)))
            sb += "="
            sb += str(v)
        return sb

    getSubject = _deprecated_method(get_subject, "getSubject", "get_subject")

    # pylint: disable=too-many-locals
    @classmethod
    def __getValue(cls, bb, objects, s, getNext):
        """Return the buffer value using the requested decoding parameters."""
        type_ = _api_value(bb, "get_uint8", "getUInt8")()
        len_ = _GXCommon.get_object_count(bb)
        if len_ > bb.available():
            raise GXDLMSInsufficientDataException(len_, bb.available())
        connectPos = 0
        if s:
            connectPos = _api_value(s, "xml_length", "xmlLength")
        start = bb.position
        tagString = ""
        if s:
            _api_value(s, "append_spaces", "appendSpaces")()
            if type == BerType.INTEGER:
                if len_ in (1, 2, 4, 8):
                    tagString = _api_value(s, "get_tag", "getTag")(-len_)
                else:
                    tagString = _api_value(s, "get_tag", "getTag")(BerType.INTEGER)
            else:
                tagString = s.GetTag(type_)
            s.append("<" + tagString + ">")

        if type_ in (
            (BerType.CONSTRUCTED | BerType.CONTEXT),
            (BerType.CONSTRUCTED | BerType.CONTEXT | 1),
            (BerType.CONSTRUCTED | BerType.CONTEXT | 2),
            (BerType.CONSTRUCTED | BerType.CONTEXT | 3),
            (BerType.CONSTRUCTED | BerType.CONTEXT | 4),
            (BerType.CONSTRUCTED | BerType.CONTEXT | 5),
        ):
            if s:
                s.increase()
            tmp = GXAsn1Context()
            tmp.index = type_ & 0xF
            objects.append(tmp)
            while bb.position < start + len_:
                cls.__getValue(bb, tmp, s, False)
            if s:
                s.decrease()
        elif type_ == (BerType.CONSTRUCTED | BerType.SEQUENCE):
            if s:
                s.increase()
            tmp = GXAsn1Sequence()
            objects.append(tmp)
            cnt = 0
            while bb.position < start + len_:
                cnt += 1
                cls.__getValue(bb, tmp, s, False)
                if getNext:
                    break
            if s:
                # Append comment.
                _api_value(s, "append_comment", "appendComment")(
                    connectPos, str(cnt) + " elements."
                )
                s.decrease()
        elif type_ == (BerType.CONSTRUCTED | BerType.SET):
            if s:
                s.increase()
            tmp = []
            cls.__getValue(bb, tmp, s, False)
            if isinstance(tmp[0], GXAsn1Sequence):
                tmp = tmp[0]
                v = None
                if len(tmp) != 1:
                    v = tmp[1]
                objects.append((tmp[0], v))
            else:
                e = (tmp, None)
                objects.append(e)
            if s:
                s.decrease()
        elif type_ == BerType.OBJECT_IDENTIFIER:
            oi = GXAsn1ObjectIdentifier(bb, len_)
            objects.append(oi)
            if s:
                if oi.description:
                    _api_value(s, "append_comment", "appendComment")(
                        connectPos, oi.description
                    )
                s.append(str(oi))
        elif type_ == BerType.PRINTABLE_STRING:
            str_ = _api_value(bb, "get_string", "getString")(bb.position, len_)
            bb.position += len_
            objects.append(str_)
            if s:
                s.Append(str_)
        elif type_ == BerType.BMP_STRING:
            str_ = bb.GetStringUnicode(len_)
            objects.append(str_)
            if s:
                s.Append(str_)
        elif type_ == BerType.UTF8STRING:
            objects.append(
                GXAsn1Utf8String(
                    _api_value(bb, "get_string", "getString")(bb.position, len_)
                )
            )
            bb.position += len_
            if s:
                s.append(str(objects[len(objects) - 1]))
        elif type_ == BerType.IA5_STRING:
            objects.append(
                GXAsn1Ia5String(_api_value(bb, "get_string", "getString")(len_))
            )
            if s:
                s.Append(str(objects[len(objects) - 1]))
        elif type_ == BerType.INTEGER:
            if len_ == 1:
                objects.append(_api_value(bb, "get_int8", "getInt8")())
            elif len_ == 2:
                objects.append(_api_value(bb, "get_int16", "getInt16")())
            elif len_ == 4:
                objects.append(_api_value(bb, "get_int32", "getInt32")())
            else:
                tmp2 = bytearray(len_)
                bb.get(tmp2)
                objects.append(GXAsn1Integer(tmp2))
            if s:
                s.Append(str(objects[len(objects) - 1]))
        elif type_ == BerType.NULL:
            objects.append(None)
        elif type_ == BerType.BIT_STRING:
            tmp3 = GXBitString(
                _api_value(bb, "sub_array", "subArray")(bb.position, len_)
            )
            objects.append(tmp3)
            bb.position += len_
            if s:
                # Append comment.
                _api_value(s, "append_comment", "appendComment")(
                    connectPos, str(len(tmp3)) + " bit."
                )
                s.append(str(tmp3))
        elif type_ == BerType.UTC_TIME:
            tmp2 = bytearray(len_)
            bb.get(tmp2)
            objects.append(cls.__getUtcTime(tmp2.decode("utf-8")))
            if s:
                s.append(str(objects[objects.Count - 1]))
        elif type_ == BerType.GENERALIZED_TIME:
            tmp2 = bytes(len_)
            bb.get(tmp2)
            objects.append(_GXCommon.get_generalized_time(str(tmp2)))
            if s:
                s.append(str(objects[objects.Count - 1]))
        elif type_ in (
            BerType.CONTEXT,
            (BerType.CONTEXT | 1),
            (BerType.CONTEXT | 2),
            (BerType.CONTEXT | 3),
            (BerType.CONTEXT | 4),
            (BerType.CONTEXT | 5),
            (BerType.CONTEXT | 6),
        ):
            tmp = GXAsn1Context()
            tmp.constructed = False
            tmp.index = type_ & 0xF
            tmp2 = bytearray(len_)
            bb.get(tmp2)
            tmp.append(tmp2)
            objects.append(tmp)
            if s:
                s.append(GXByteBuffer.to_hex(tmp2, False))
        elif type_ == BerType.OCTET_STRING:
            # RFC 5915 ECPrivateKey stores an opaque scalar after version 1.
            # Its first byte may happen to be a SEQUENCE or BIT STRING tag.
            scalar = (
                isinstance(objects, GXAsn1Sequence)
                and len(objects) == 1
                and objects[0] == 1
                and len_ in (32, 48)
            )
            t = bb.get_uint8(bb.position) if len_ and not scalar else None
            if t in ((BerType.CONSTRUCTED | BerType.SEQUENCE), BerType.BIT_STRING):
                if s:
                    s.increase()
                cls.__getValue(bb, objects, s, False)
                if s:
                    s.decrease()
            else:
                tmp2 = bytearray(len_)
                bb.get(tmp2)
                objects.append(tmp2)
                if s:
                    s.append(GXByteBuffer.to_hex(tmp2, False))
        elif type_ == BerType.BOOLEAN:
            b = _api_value(bb, "get_uint8", "getUInt8")() != 0
            objects.append(b)
            if s:
                s.append(str(b))
        else:
            raise ValueError("Invalid type: " + str(type_))
        if s:
            s.append("</" + tagString + ">\r\n")

    @classmethod
    def __getUtcTime(cls, dateString):
        year = 2000 + int(dateString[0:2])
        month = int(dateString[2:4])
        day = int(dateString[4:6])
        hour = int(dateString[6:8])
        minute = int(dateString[8:10])
        # If UTC time.
        if dateString.find("Z") != -1:
            second = 0
            if len(dateString) > 11:
                second = int(dateString[10:12])
            return datetime.datetime(year, month, day, hour, minute, second, 0)
        if len(dateString) > 15:
            second = int(dateString[10:12])
        return datetime.datetime(year, month, day, hour, minute, second, 0)

    @classmethod
    def __dateToString(cls, date):
        sb = f"{date.year - 2000:02d}"
        sb += f"{date.month:02d}"
        sb += f"{date.day:02d}"
        sb += f"{date.hour:02d}"
        sb += f"{date.minute:02d}"
        sb += f"{date.second:02d}"
        sb += "Z"
        return sb

    @classmethod
    @_canonical_api("fromByteArray", "from_byte_array", "class", {}, "method")
    def from_byte_array(cls, data):
        """Convert byte array to ASN1 objects.

        Parameters:
            data: ASN-1 bytes.

        Returns:
            Parsed objects."""
        bb = GXByteBuffer(data)
        objects = []
        while bb.position != bb.size:
            cls.__getValue(bb, objects, None, False)

        if not objects:
            return None
        return objects[0]

    fromByteArray = _deprecated_method(
        from_byte_array, "fromByteArray", "from_byte_array"
    )

    @staticmethod
    def _ec_scheme(algorithm):
        """Read the named EC curve from an ASN.1 AlgorithmIdentifier."""
        if (
            not isinstance(algorithm, GXAsn1Sequence)
            or len(algorithm) != 2
            or str(algorithm[0]) != X9ObjectIdentifierConverter.get_string(
                X9ObjectIdentifier.ID_EC_PUBLIC_KEY
            )
        ):
            raise ValueError("Expected an EC key with a named curve.")
        curve = str(algorithm[1])
        if curve == X9ObjectIdentifierConverter.get_string(X9ObjectIdentifier.PRIME256V1):
            return Ecc.P256
        if curve == X9ObjectIdentifierConverter.get_string(X9ObjectIdentifier.SECP384R1):
            return Ecc.P384
        raise ValueError("Expected a P-256 or P-384 key.")

    @staticmethod
    def _encode_ecdsa_signature(raw):
        """Encode a plain P-256 or P-384 signature as two positive DER INTEGERs."""
        if len(raw) not in (64, 96):
            raise ValueError("Invalid ECDSA signature size.")
        width = len(raw) // 2
        pair = GXAsn1Sequence()
        for block in (raw[:width], raw[width:]):
            scalar = bytes(block).lstrip(b"\x00")
            if not scalar:
                raise ValueError("Invalid ECDSA scalar.")
            if scalar[0] & 0x80:
                scalar = b"\x00" + scalar
            pair.append(GXAsn1Integer(scalar))
        return GXAsn1Converter.to_byte_array(pair)

    @classmethod
    def _decode_ecdsa_signature(cls, signature, width):
        """Restore the fixed-width unsigned r and s expected by GXEcdsa."""
        pair = cls.from_byte_array(signature)
        if not isinstance(pair, GXAsn1Sequence) or len(pair) != 2:
            raise ValueError("Invalid ECDSA signature.")
        raw = bytearray()
        for value in pair:
            if type(value) not in (int, GXAsn1Integer) or not 0 < value < 1 << (8 * width):
                raise ValueError("Invalid ECDSA scalar.")
            raw.extend(value.to_bytes(width, "big"))
        if cls._encode_ecdsa_signature(raw) != signature:
            raise ValueError("Non-canonical ECDSA signature.")
        return raw

    # Get next ASN1 value from the byte buffer.
    @classmethod
    def _getNext(cls, data):
        objects = []
        cls.__getValue(data, objects, None, True)
        return objects[0]

    # add ASN1 object to byte buffer.
    @classmethod
    def __getBytes(cls, bb, target):
        """add ASN1 object to byte buffer."""
        start = bb.size
        cnt = 0
        if isinstance(target, GXAsn1Context):
            tmp = GXByteBuffer()
            for it in target:
                cnt += cls.__getBytes(tmp, it)
            start = bb.size
            if target.constructed:
                _api_value(bb, "set_uint8", "setUInt8")(
                    BerType.CONSTRUCTED | BerType.CONTEXT | target.index
                )
                _GXCommon.set_object_count(cnt, bb)
            else:
                _api_value(tmp, "set_uint8", "setUInt8")(
                    0, BerType.CONTEXT | target.index
                )
            cnt += bb.size - start
            bb.set(tmp)
            return cnt
        if isinstance(target, GXArray):
            tmp = GXByteBuffer()
            for it in target:
                cnt += cls.__getBytes(tmp, it)
            start = bb.size
            _api_value(bb, "set_uint8", "setUInt8")(
                BerType.CONSTRUCTED | BerType.SEQUENCE
            )
            _GXCommon.set_object_count(cnt, bb)
            cnt += bb.size - start
            bb.set(tmp)
            return cnt
        if isinstance(target, str):
            _api_value(bb, "set_uint8", "setUInt8")(BerType.PRINTABLE_STRING)
            _GXCommon.set_object_count(len(target), bb)
            bb.set(target)
        elif isinstance(target, GXInt8):
            _api_value(bb, "set_uint8", "setUInt8")(BerType.INTEGER)
            _GXCommon.set_object_count(1, bb)
            _api_value(bb, "set_int8", "setInt8")(target)
        elif isinstance(target, GXInt16):
            _api_value(bb, "set_uint8", "setUInt8")(BerType.INTEGER)
            _GXCommon.set_object_count(2, bb)
            bb.setInt16(target)
        elif isinstance(target, GXInt32):
            _api_value(bb, "set_uint8", "setUInt8")(BerType.INTEGER)
            _GXCommon.set_object_count(4, bb)
            bb.setInt32(target)
        elif isinstance(target, GXAsn1Integer):
            _api_value(bb, "set_uint8", "setUInt8")(BerType.INTEGER)
            b = _api_value(target, "to_array", "toArray")()
            _GXCommon.set_object_count(len(b), bb)
            bb.set(b)
        elif isinstance(target, GXInt64):
            _api_value(bb, "set_uint8", "setUInt8")(BerType.INTEGER)
            _GXCommon.set_object_count(8, bb)
            bb.setInt64(target)
        elif isinstance(target, (bytes, bytearray)):
            _api_value(bb, "set_uint8", "setUInt8")(BerType.OCTET_STRING)
            _GXCommon.set_object_count(len(target), bb)
            bb.set(target)
        elif target is None:
            _api_value(bb, "set_uint8", "setUInt8")(BerType.NULL)
            _GXCommon.set_object_count(0, bb)
        elif isinstance(target, bool):
            _api_value(bb, "set_uint8", "setUInt8")(BerType.BOOLEAN)
            _api_value(bb, "set_uint8", "setUInt8")(1)
            if target:
                _api_value(bb, "set_uint8", "setUInt8")(255)
            else:
                _api_value(bb, "set_uint8", "setUInt8")(0)
        elif isinstance(target, GXAsn1ObjectIdentifier):
            _api_value(bb, "set_uint8", "setUInt8")(BerType.OBJECT_IDENTIFIER)
            t = target.encoded
            _GXCommon.set_object_count(len(t), bb)
            bb.set(t)
        elif isinstance(target, tuple):
            tmp2 = GXByteBuffer()
            if target[1]:
                tmp = GXByteBuffer()
                cnt += cls.__getBytes(tmp2, target[0])
                cnt += cls.__getBytes(tmp2, target[1])
                _api_value(tmp, "set_uint8", "setUInt8")(
                    BerType.CONSTRUCTED | BerType.SEQUENCE
                )
                _GXCommon.set_object_count(cnt, tmp)
                tmp.set(tmp2)
            else:
                cls.__getBytes(tmp2, target[0])
                tmp = tmp2
            # Update len.
            cnt = bb.size
            _api_value(bb, "set_uint8", "setUInt8")(BerType.CONSTRUCTED | BerType.SET)
            _GXCommon.set_object_count(tmp.size, bb)
            bb.set(tmp)
            return bb.size - cnt
        elif isinstance(target, GXAsn1Utf8String):
            _api_value(bb, "set_uint8", "setUInt8")(BerType.UTF8STRING)
            str_ = str(target)
            _GXCommon.set_object_count(len(str_), bb)
            bb.set(str_)
        elif isinstance(target, GXAsn1Ia5String):
            _api_value(bb, "set_uint8", "setUInt8")(BerType.IA5_STRING)
            _GXCommon.set_object_count(len(target), bb)
            bb.set(target)
        elif isinstance(target, GXBitString):
            _api_value(bb, "set_uint8", "setUInt8")(BerType.BIT_STRING)
            _GXCommon.set_object_count(1 + len(target.value), bb)
            _api_value(bb, "set_uint8", "setUInt8")(
                _api_value(target, "pad_bits_legacy", "padBits")
            )
            bb.set(target.value)
        elif isinstance(target, GXAsn1PublicKey):
            _api_value(bb, "set_uint8", "setUInt8")(BerType.BIT_STRING)
            # size is 64 bytes + padding and uncompressed point indicator.
            _GXCommon.set_object_count(66, bb)
            # add padding.
            _api_value(bb, "set_uint8", "setUInt8")(0)
            # prefixed with the uncompressed point indicator 04
            _api_value(bb, "set_uint8", "setUInt8")(4)
            bb.add(target.value)
            # Count is type + size + 64 bytes + padding + uncompressed point
            # indicator.
            return 68
        elif isinstance(target, datetime.datetime):
            # Save date time in UTC.
            _api_value(bb, "set_uint8", "setUInt8")(BerType.UTC_TIME)
            if target.tzinfo is not None:
                target = target.astimezone(datetime.timezone.utc)
            str_ = cls.__dateToString(target)
            _api_value(bb, "set_uint8", "setUInt8")(len(str_))
            bb.set(str_.encode("ascii"))
        elif isinstance(target, (GXAsn1Sequence, list)):
            tmp = GXByteBuffer()
            for it in target:
                cnt += cls.__getBytes(tmp, it)
            start = bb.size
            if isinstance(target, GXAsn1Context):
                if target.constructed:
                    _api_value(bb, "set_uint8", "setUInt8")(
                        (BerType.CONSTRUCTED | BerType.SEQUENCE | target.Index)
                    )
                else:
                    _api_value(bb, "set_uint8", "setUInt8")(
                        BerType.SEQUENCE | target.index
                    )
            else:
                _api_value(bb, "set_uint8", "setUInt8")(
                    BerType.CONSTRUCTED | BerType.SEQUENCE
                )
            _GXCommon.set_object_count(cnt, bb)
            cnt += bb.size - start
            bb.set(tmp)
            return cnt
        else:
            raise ValueError("Invalid type: " + str(target))
        return bb.size - start

    # Convert ASN1 objects to byte array.
    @classmethod
    @_canonical_api("toByteArray", "to_byte_array", "class", {}, "method")
    def to_byte_array(cls, objects):
        """Convert ASN1 objects to byte array."""
        bb = GXByteBuffer()
        cls.__getBytes(bb, objects)
        return bb.array()

    toByteArray = _deprecated_method(to_byte_array, "toByteArray", "to_byte_array")

    @classmethod
    @_canonical_api(
        "systemTitleToSubject",
        "system_title_to_subject",
        "class",
        {"systemTitle": "system_title"},
        "method",
    )
    def system_title_to_subject(cls, system_title):
        """Convert system title to subject.

        Parameters:
            system_title: System title.

        Returns:
            Subject."""
        bb = GXByteBuffer(system_title)
        return "CN=" + _api_value(bb, "to_hex", "toHex")(False, 0)

    systemTitleToSubject = _deprecated_method(
        system_title_to_subject, "systemTitleToSubject", "system_title_to_subject"
    )

    @classmethod
    @_canonical_api(
        "systemTitleFromSubject", "system_title_from_subject", "class", {}, "method"
    )
    def system_title_from_subject(cls, subject):
        """Get system title from the subject.

        Parameters:
            subject: Subject.

        Returns:
            System title."""
        return GXByteBuffer.hex_to_bytes(cls.hex_system_title_from_subject(subject))

    systemTitleFromSubject = _deprecated_method(
        system_title_from_subject, "systemTitleFromSubject", "system_title_from_subject"
    )

    @classmethod
    @_canonical_api(
        "hexSystemTitleFromSubject",
        "hex_system_title_from_subject",
        "class",
        {},
        "method",
    )
    def hex_system_title_from_subject(cls, subject):
        """Get system title in hex string from the subject.

        Parameters:
            subject: Subject.

        Returns:
            System title."""
        index = subject.find("CN=")
        if index == -1:
            raise ValueError("System title not found from the subject.")
        return subject[index + 3 : index + 3 + 16]

    hexSystemTitleFromSubject = _deprecated_method(
        hex_system_title_from_subject,
        "hexSystemTitleFromSubject",
        "hex_system_title_from_subject",
    )

    @classmethod
    @_canonical_api(
        "certificateTypeToKeyUsage",
        "certificate_type_to_key_usage",
        "class",
        {},
        "method",
    )
    def certificate_type_to_key_usage(cls, value):
        """Convert ASN1 certificate type to DLMS key usage.

        Parameters:
            type: Certificate type.

        Returns:
            Key usage."""
        if value == CertificateType.DIGITAL_SIGNATURE:
            k = KeyUsage.DIGITAL_SIGNATURE
        elif value == CertificateType.KEY_AGREEMENT:
            k = KeyUsage.KEY_AGREEMENT
        elif value == CertificateType.TLS:
            k = KeyUsage.KEY_CERT_SIGN
        elif value == CertificateType.OTHER:
            k = KeyUsage.CRL_SIGN
        else:
            # At least one bit must be used.
            k = KeyUsage.NONE
        return k

    certificateTypeToKeyUsage = _deprecated_method(
        certificate_type_to_key_usage,
        "certificateTypeToKeyUsage",
        "certificate_type_to_key_usage",
    )

    @classmethod
    @_canonical_api("getCertificateType", "get_certificate_type", "class", {}, "method")
    def get_certificate_type(cls, value):
        """Get certificate type from byte array or DER string.

        Parameters:
            value: Byte array or DER string.

        Returns:
            Certificate type."""
        if isinstance(value, str):
            return cls.__getCertificateType(_GXCommon.from_base64(value), None)
        return cls.__getCertificateType(value, None)

    getCertificateType = _deprecated_method(
        get_certificate_type, "getCertificateType", "get_certificate_type"
    )

    # pylint: disable=bare-except, import-outside-toplevel
    @classmethod
    def __getCertificateType(cls, data, seq):
        """Return the protocol representation of certificate type."""
        if not seq:
            seq = GXAsn1Converter.from_byte_array(data)
        if isinstance(seq[0], GXAsn1Sequence):
            try:
                GXx509Certificate(data)
                return PkcsType.X509CERTIFICATE
            except:
                # It's ok if this fails.
                pass
        if isinstance(seq[0], GXAsn1Sequence):
            try:
                from .GXPkcs10 import GXPkcs10

                GXPkcs10(data)
                return PkcsType.PKCS10
            except:
                # It's ok if this fails.
                pass
        if isinstance(seq[0], int):
            try:
                from .GXPkcs8 import GXPkcs8

                GXPkcs8(data)
                return PkcsType.PKCS8
            except:
                # It's ok if this fails.
                pass
        return PkcsType.NONE
