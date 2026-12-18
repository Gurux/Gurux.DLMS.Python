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

"""Public protocol APIs for GXEcdsa; obsolete spellings remain compatible."""

import os
import hashlib

from .._api_migration import (
    _api_value,
    _canonical_api,
    _deprecated_method,
    _keyword_aliases,
)

from ..GXByteBuffer import GXByteBuffer
from .enums.Ecc import Ecc
from ._GXShamirs import _GXShamirs
from .GXEccPoint import GXEccPoint
from .GXCurve import GXCurve


class GXEcdsa:
    """
    ECDSA asynchronous ciphering.
    """

    __publicKey = None
    """
    Public key.
    """

    __privateKey = None
    """
    Private key.
    """

    __curve = None

    @classmethod
    def __schemeSize(cls, scheme):
        """
        Get scheme size in bytes.

            Parameters:
                scheme:

            Returns:
        """
        if scheme == Ecc.P256:
            return 32
        return 48

    @classmethod
    def __getRandomNumber(cls, scheme):
        """
        Generate random number.

            Parameters:
                scheme: Scheme

            Returns:
                Random number as byte array.
        """
        size = cls.__schemeSize(scheme)
        order = GXCurve(scheme).n
        while True:
            value = os.urandom(size)
            if 0 < int.from_bytes(value, "big") < order:
                return value

    def sign(self, data):
        """
        Sign given data using public and private key.

            Parameters:
                data: Data to sign.

            Returns:
                Signature
        """
        if self.__privateKey is None:
            raise ValueError("Invalid private key.")
        if self.__privateKey.scheme == Ecc.P256:
            digest = hashlib.sha256(bytes(data)).digest()
        elif self.__privateKey.scheme == Ecc.P384:
            digest = hashlib.sha384(bytes(data)).digest()
        else:
            raise ValueError("Invalid private key scheme.")
        msg = int.from_bytes(digest, byteorder="big")
        k = int.from_bytes(
            self.__getRandomNumber(self.__privateKey.scheme), byteorder="big"
        )
        pk = int.from_bytes(
            _api_value(self.__privateKey, "raw_value", "rawValue"), byteorder="big"
        )
        if not 0 < pk < self.__curve.n:
            raise ValueError("Invalid private key scalar.")
        R = GXEccPoint(0, 0)
        _GXShamirs.point_multi(self.__curve, R, self.__curve.g, k)
        r = int(R.x)
        r %= self.__curve.n
        # s = (k ^ -1 * (e + d * r)) mod n
        s = pk
        s *= r
        s += msg
        kinv = pow(k, -1, self.__curve.n)
        s *= kinv
        s %= self.__curve.n
        size = self.__schemeSize(self.__privateKey.scheme)
        signature = bytearray(r.to_bytes(size, byteorder="big"))
        signature.extend(bytearray(s.to_bytes(size, byteorder="big")))
        return bytes(signature)

    @_canonical_api(
        "generateSecret",
        "generate_secret",
        "instance",
        {"publicKey": "public_key"},
        "method",
    )
    def generate_secret(self, public_key):
        """Generate shared secret from public and private key.

        Parameters:
            public_key: Public key.

        Returns:
            Generated secret."""
        if self.__privateKey is None:
            raise ValueError("Invalid private key.")
        if self.__privateKey.scheme != public_key.scheme:
            raise ValueError("Private key scheme is different than public key.")
        self.validate(public_key)
        pk = int.from_bytes(self.__privateKey.raw_value, "big")
        if not 0 < pk < self.__curve.n:
            raise ValueError("Invalid private key scalar.")
        bb = GXByteBuffer()
        bb.set(_api_value(public_key, "raw_value", "rawValue"))
        size = self.__schemeSize(self.__privateKey.scheme)
        x = int.from_bytes(bb.sub_array(1, size), "big")
        y = int.from_bytes(bb.sub_array(1 + size, size), "big")
        p = GXEccPoint(x, y)
        curve = GXCurve(self.__privateKey.scheme)
        ret = GXEccPoint()
        _GXShamirs.point_multi(curve, ret, p, pk)
        return ret.x.to_bytes(size, "big")

    generateSecret = _deprecated_method(
        generate_secret, "generateSecret", "generate_secret"
    )

    # pylint: disable=import-outside-toplevel
    @classmethod
    @_canonical_api("generateKeyPair", "generate_key_pair", "class", {}, "method")
    def generate_key_pair(cls, scheme):
        """Generate public and private key pair.

        Returns:
            Generated public and private keys."""
        from .GXPrivateKey import GXPrivateKey

        raw = cls.__getRandomNumber(scheme)
        pk = GXPrivateKey.from_raw_bytes(raw)
        pub = _api_value(pk, "get_public_key", "getPublicKey")()
        return (pub, pk)

    generateKeyPair = _deprecated_method(
        generate_key_pair, "generateKeyPair", "generate_key_pair"
    )

    def verify(self, signature, data):
        """
        Verify that signature matches the data.

            Parameters:
                signature: Generated signature.
                data: Data to valuate.

            Returns:
                True if the signature is valid; otherwise, false.
        """
        if self.__publicKey is None:
            if self.__privateKey is None:
                raise ValueError("Invalid private key.")
            self.__publicKey = _api_value(
                self.__privateKey, "get_public_key", "getPublicKey"
            )()

        self.validate(self.__publicKey)

        if self.__publicKey.scheme == Ecc.P256:
            digest = hashlib.sha256(bytes(data)).digest()
        elif self.__publicKey.scheme == Ecc.P384:
            digest = hashlib.sha384(bytes(data)).digest()
        else:
            raise ValueError("Invalid private key scheme.")
        msg = int.from_bytes(digest, byteorder="big")
        size = self.__schemeSize(self.__publicKey.scheme)
        if len(signature) != 2 * size:
            return False
        sigR = int.from_bytes(signature[0:size], byteorder="big")
        sigS = int.from_bytes(signature[size:], byteorder="big")
        if not (0 < sigR < self.__curve.n and 0 < sigS < self.__curve.n):
            return False
        w = pow(sigS, -1, self.__curve.n)
        u1 = msg
        u1 *= w
        u1 %= self.__curve.n
        u2 = sigR
        u2 *= w
        u2 %= self.__curve.n
        tmp = GXEccPoint()
        _GXShamirs.trick(self.__curve, self.__publicKey, tmp, u1, u2)
        tmp.x %= self.__curve.n
        return tmp.x == sigR

    @classmethod
    @_keyword_aliases({"publicKey": "public_key"})
    def validate(cls, public_key):
        """Reject noncanonical encodings and points outside the selected curve."""
        if public_key is None:
            raise ValueError("Invalid public key.")
        size = cls.__schemeSize(public_key.scheme)
        raw = _api_value(public_key, "raw_value", "rawValue")
        if len(raw) != 1 + 2 * size or raw[0] != 4:
            raise ValueError("Invalid uncompressed public key encoding.")
        x = int.from_bytes(
            _api_value(public_key, "raw_value", "rawValue")[1 : 1 + size],
            byteorder="big",
        )
        y = int.from_bytes(
            _api_value(public_key, "raw_value", "rawValue")[1 + size :], byteorder="big"
        )
        curve = GXCurve(public_key.scheme)
        if not (0 <= x < curve.p and 0 <= y < curve.p):
            raise ValueError("Public key coordinates are outside the field.")
        y *= y
        y %= curve.p
        tmpX = x
        tmpX *= x
        tmpX %= curve.p
        tmpX += curve.a
        tmpX *= x
        tmpX += curve.b
        tmpX %= curve.p
        if y != tmpX:
            raise ValueError(
                "Public key validate failed. Public key is not valid ECDSA public key."
            )

    # pylint: disable=import-outside-toplevel
    def __init__(self, value):
        """
        Constructor.

            Parameters:
                value: Private key, public key or scheme.
        """
        from .GXPrivateKey import GXPrivateKey
        from .GXPublicKey import GXPublicKey

        self.__privateKey = None
        self.__publicKey = None
        if isinstance(value, GXPrivateKey):
            self.__privateKey = value
            self.__curve = GXCurve(value.scheme)
        elif isinstance(value, GXPublicKey):
            self.__publicKey = value
            self.__curve = GXCurve(value.scheme)
        elif isinstance(value, Ecc):
            self.__curve = GXCurve(value)
        else:
            raise ValueError("argument.")
