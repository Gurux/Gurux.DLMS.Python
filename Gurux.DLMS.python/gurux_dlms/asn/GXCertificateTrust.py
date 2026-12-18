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

"""Local trust for the DLMS ECDSA certificate profile. No system trust store."""
from datetime import datetime, timezone
import re
from typing import Iterable, Optional

from .GXx509Certificate import GXx509Certificate
from .enums.KeyUsage import KeyUsage
from .enums.HashAlgorithm import HashAlgorithm
from ..ecdsa.enums.Ecc import Ecc
from ..ecdsa.GXEcdsa import GXEcdsa


def _fields(data):
    """Split definite-length DER fields without re-encoding signed names."""
    pos = 0
    while pos < len(data):
        tag, size = data[pos:pos + 2]
        pos += 2
        if size >= 128:
            count = size & 127
            if count not in (1, 2) or not data[pos]:
                raise ValueError("Invalid DER length")
            size = int.from_bytes(data[pos:pos + count], "big")
            pos += count
            if size < 128:
                raise ValueError("Non-minimal DER length")
        if size > len(data) - pos:
            raise ValueError("Truncated DER")
        yield tag, data[pos:pos + size]
        pos += size


def _sequence(raw):
    """Yield the contents of a single DER sequence or raise ValueError."""
    (tag, content), = _fields(raw)
    if tag != 48:
        raise ValueError("Expected DER sequence")
    return _fields(content)


class _Certificate:
    """Retain the original signed bytes and the fields needed for path checks."""

    def __init__(self, raw):
        """Parse a DER certificate of at most 8192 bytes and check its profile."""
        if not 0 < len(raw) <= 8192:
            raise ValueError("Invalid certificate length")
        (tag, tbs), algorithm, signature = _sequence(raw)
        fields = list(_fields(tbs))
        if (tag != 48 or fields[2] != algorithm or signature[0] != 3 or
                [t for t, _ in fields] != [160, 2, 48, 48, 48, 48, 48, 163]):
            raise ValueError("Invalid certificate profile")
        self.issuer = fields[3][1]
        self.subject = fields[5][1]
        self.limit = None
        seen = set()
        for kind, extension in _sequence(fields[7][1]):
            items = list(_fields(extension))
            oid = items[0][1]
            if (kind != 48 or items[0][0] != 6 or items[-1][0] != 4 or
                    len(items) not in (2, 3) or oid in seen or oid == b"\x55\x1d\x1e"):
                raise ValueError("Unsupported or duplicate extension")
            seen.add(oid)
            if len(items) == 3 and (items[1] != (1, b"\xff") or
                    oid not in (b"\x55\x1d\x13", b"\x55\x1d\x0f")):
                raise ValueError("Unsupported critical extension")
            if oid == b"\x55\x1d\x13":
                constraints = list(_sequence(items[-1][1]))
                if constraints and constraints[0] != (1, b"\xff"):
                    raise ValueError("Invalid CA flag")
                if len(constraints) > 1:
                    (_, _), (tag, value) = constraints
                    if tag != 2 or not value or value[0] >= 128:
                        raise ValueError("Invalid path length")
                    self.limit = int.from_bytes(value, "big")
        self.gx = GXx509Certificate(bytearray(raw))
        GXEcdsa.validate(self.gx.public_key)

    def valid(self, now):
        """Return whether the validity interval includes the UTC instant now."""
        return self.gx.valid_from <= now <= self.gx.valid_to

    def issued_by(self, parent):
        """Match issuer names and verify the signature with the candidate CA."""
        expected = (HashAlgorithm.SHA256WITH_ECDSA if parent.gx.public_key.scheme == Ecc.P256
                    else HashAlgorithm.SHA384WITH_ECDSA)
        return (self.issuer == parent.subject and
                self.gx.signature_algorithm == expected and
                self.gx.is_certified(parent.gx.public_key))


class GXCertificateTrust:
    """Check a request against an exact pin or explicitly provisioned roots."""

    @staticmethod
    def accept(der: bytes, scheme: Ecc, pin: Optional[bytes] = None,
               roots: Iterable[bytes] = (), intermediates: Iterable[bytes] = ()) -> bool:
        """Check a DER certificate against local trust material.

        A supplied pin requires an exact end-entity DER match. Otherwise the
        issuer path must reach one of the local roots. Intermediates do not
        confer trust. The scheme selects the expected end-entity curve.
        Return False for invalid, expired or untrusted certificates.
        """
        try:
            now = datetime.now(timezone.utc).replace(tzinfo=None)
            leaf = _Certificate(bytes(der))
            gx = leaf.gx
            if not leaf.valid(now):
                return False
            if gx.basic_constraints:
                if pin is not None or not gx.key_usage & KeyUsage.KEY_CERT_SIGN or leaf.subject == leaf.issuer:
                    return False
            elif (gx.public_key.scheme != scheme or not gx.key_usage or
                  int(gx.key_usage) & ~int(KeyUsage.DIGITAL_SIGNATURE | KeyUsage.KEY_AGREEMENT) or
                  len(re.findall(r"(?:^|,\s*)CN=", gx.subject)) != 1 or
                  not re.search(r"(?:^|,\s*)CN=[0-9A-Fa-f]{16}(?:,|$)", gx.subject) or
                  len(gx.get_system_title()) != 8):
                return False
            if pin is not None:
                return der == pin
            parents = []
            for anchor, source in ((True, roots), (False, intermediates)):
                for raw in source:
                    ca = _Certificate(bytes(raw))
                    if (ca.valid(now) and ca.gx.basic_constraints and
                            ca.gx.key_usage & KeyUsage.KEY_CERT_SIGN):
                        parents.append((ca, anchor))
            # Breadth first visits each issuer at its smallest CA depth.
            pending = [(leaf, int(bool(gx.basic_constraints)))]
            seen = set()
            for child, depth in pending:
                for ca, anchor in parents:
                    if ca in seen or (ca.limit is not None and depth > ca.limit):
                        continue
                    if not child.issued_by(ca):
                        continue
                    seen.add(ca)
                    if anchor:
                        if ca.issued_by(ca):
                            return True
                    elif depth < 16:
                        pending.append((ca, depth + 1))
        except Exception:  # Older Gurux ASN.1 readers raise plain Exception on bad DER.
            return False
        return False
