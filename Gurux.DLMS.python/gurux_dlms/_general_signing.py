"""DLMS GeneralSigning envelopes for security suites 1 and 2."""

from .enums import Command
from .GXByteBuffer import GXByteBuffer
from .internal._GXCommon import _GXCommon


def enabled(cipher):
    """Match the DLMS GeneralSigning scheme, including integer enum values."""
    return getattr(cipher, "signing", 0) == 4


def _algorithm(cipher):
    from cryptography.hazmat.primitives import hashes
    from cryptography.hazmat.primitives.asymmetric import ec

    if cipher.security_suite == 1:
        return ec.SECP256R1(), ec.ECDSA(hashes.SHA256()), 32
    if cipher.security_suite == 2:
        return ec.SECP384R1(), ec.ECDSA(hashes.SHA384()), 48
    raise ValueError("GeneralSigning requires Suite1 or Suite2")


def _titles(settings):
    local = settings.cipher.system_title
    peer = settings.source_system_title or settings.pre_established_system_title
    if len(local or b"") != 8 or len(peer or b"") != 8:
        raise ValueError("GeneralSigning requires two 8-byte system titles")
    if (
        settings.pre_established_system_title
        and peer != settings.pre_established_system_title
    ):
        raise ValueError("Unexpected peer system title")
    return local, peer


def _field(value):
    field = GXByteBuffer()
    _GXCommon.set_object_count(len(value), field)
    field.set(value)
    return bytes(field.array())


def _read_field(buffer):
    size = _GXCommon.get_object_count(buffer)
    if size < 0 or size > buffer.available():
        raise ValueError("Invalid GeneralSigning field length")
    value = bytearray(size)
    buffer.get(value)
    return bytes(value)


def sign(settings, content):
    """Sign the header and content, excluding the tag and content length."""
    from cryptography.hazmat.primitives.asymmetric import ec, utils

    cipher = settings.cipher
    local, peer = _titles(settings)
    curve, algorithm, width = _algorithm(cipher)
    private = cipher.signing_key_pair[1] if cipher.signing_key_pair else None
    if not private or len(private.raw_value) != width:
        raise ValueError("Missing or incompatible private signing key")
    key = ec.derive_private_key(int.from_bytes(private.raw_value, "big"), curve)
    # Empty transaction ID, date-time and other-information fields.
    header = b"\x00" + _field(local) + _field(peer) + b"\x00\x00"
    r, s = utils.decode_dss_signature(key.sign(header + bytes(content), algorithm))
    signature = r.to_bytes(width, "big") + s.to_bytes(width, "big")
    return (
        bytes([Command.GENERAL_SIGNING]) + header + _field(content) + _field(signature)
    )


def verify(settings, packet):
    """Authenticate a complete envelope before exposing its inner APDU."""
    from cryptography.exceptions import InvalidSignature
    from cryptography.hazmat.primitives.asymmetric import ec, utils

    cipher = settings.cipher
    local, peer = _titles(settings)
    curve, algorithm, width = _algorithm(cipher)
    public = cipher.signing_key_pair[0] if cipher.signing_key_pair else None
    if not public:
        raise ValueError("Missing peer verification key")
    key = ec.EllipticCurvePublicKey.from_encoded_point(curve, bytes(public.raw_value))
    buf = GXByteBuffer(packet)
    if buf.get_uint8() != Command.GENERAL_SIGNING or len(_read_field(buf)) > 8:
        raise ValueError("Invalid GeneralSigning header")
    if _read_field(buf) != peer or _read_field(buf) != local:
        raise ValueError("Unexpected GeneralSigning system title")
    if len(_read_field(buf)) not in (0, 12):
        raise ValueError("Invalid GeneralSigning date-time")
    _read_field(buf)
    header = bytes(buf.sub_array(1, buf.position - 1))
    content = _read_field(buf)
    signature = _read_field(buf)
    if not content or buf.available() or len(signature) != 2 * width:
        raise ValueError("Invalid GeneralSigning envelope")
    der = utils.encode_dss_signature(
        int.from_bytes(signature[:width], "big"),
        int.from_bytes(signature[width:], "big"),
    )
    try:
        key.verify(der, header + content, algorithm)
    except InvalidSignature as error:
        raise ValueError("Invalid GeneralSigning signature") from error
    return bytearray(content)
