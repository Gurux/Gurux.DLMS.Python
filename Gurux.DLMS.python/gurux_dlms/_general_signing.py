"""DLMS GeneralSigning envelopes for security suites 1 and 2."""

from .ecdsa import GXEcdsa, GXPrivateKey, GXPublicKey
from .ecdsa.enums import Ecc
from .enums import Command
from .GXByteBuffer import GXByteBuffer
from .internal._GXCommon import _GXCommon


def enabled(cipher):
    """Match the DLMS GeneralSigning scheme, including integer enum values."""
    return getattr(cipher, "signing", 0) == 4


def _scheme(cipher):
    if cipher.security_suite == 1:
        return Ecc.P256, 32
    if cipher.security_suite == 2:
        return Ecc.P384, 48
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


def response_key(settings):
    """Validate signing prerequisites before invoking an ACCESS operation."""
    cipher = settings.cipher
    local, peer = _titles(settings)
    scheme, width = _scheme(cipher)
    private = cipher.signing_key_pair[1] if cipher.signing_key_pair else None
    if (
        not isinstance(private, GXPrivateKey)
        or private.scheme != scheme
        or len(private.raw_value) != width
    ):
        raise ValueError("Missing or incompatible private signing key")
    if getattr(cipher, "invocation_counter", 0) > 0xFFFFFFFF:
        raise ValueError("Invocation counter exhausted")
    return local, peer, private


def sign(settings, content):
    """Sign the header and content, excluding the tag and content length."""
    local, peer, private = response_key(settings)
    # Empty transaction ID, date-time and other-information fields.
    header = b"\x00" + _field(local) + _field(peer) + b"\x00\x00"
    # GXEcdsa already returns the DLMS fixed-width r || s representation.
    signature = GXEcdsa(private).sign(header + bytes(content))
    return (
        bytes([Command.GENERAL_SIGNING]) + header + _field(content) + _field(signature)
    )


def verify(settings, packet):
    """Authenticate a complete envelope before exposing its inner APDU."""
    cipher = settings.cipher
    local, peer = _titles(settings)
    scheme, width = _scheme(cipher)
    public = cipher.signing_key_pair[0] if cipher.signing_key_pair else None
    if not public:
        raise ValueError("Missing peer verification key")
    if not isinstance(public, GXPublicKey) or public.scheme != scheme:
        raise ValueError("Incompatible peer verification key")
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
    if not GXEcdsa(public).verify(signature, header + content):
        raise ValueError("Invalid GeneralSigning signature")
    return bytearray(content)
