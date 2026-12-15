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
"""Public protocol APIs for HashAlgorithmConverter; obsolete spellings remain compatible."""

from gurux_dlms.asn.enums.HashAlgorithm import HashAlgorithm

from .._api_migration import _canonical_api, _deprecated_method


class HashAlgorithmConverter:
    """Convert between hash algorithms and ASN.1 object identifiers."""

    _OIDS = {
        HashAlgorithm.SHA1RSA: "1.2.840.113549.1.1.5",
        HashAlgorithm.MD5RSA: "1.2.840.113549.1.1.4",
        HashAlgorithm.SHA1DSA: "1.2.840.10040.4.3",
        HashAlgorithm.SHA1RSA1: "1.3.14.3.2.29",
        HashAlgorithm.SHA_RSA: "1.3.14.3.2.15",
        HashAlgorithm.MD5RSA1: "1.3.14.3.2.3",
        HashAlgorithm.MD2RSA1: "1.2.840.113549.1.1.2",
        HashAlgorithm.MD4RSA: "1.2.840.113549.1.1.3",
        HashAlgorithm.MD4RSA1: "1.3.14.3.2.2",
        HashAlgorithm.MD4RSA2: "1.3.14.3.2.4",
        HashAlgorithm.MD2RSA: "1.3.14.7.2.3.1",
        HashAlgorithm.SHA1DSA1: "1.3.14.3.2.13",
        HashAlgorithm.DSA_SHA1: "1.3.14.3.2.27",
        HashAlgorithm.MOSAIC_UPDATED_SIG: "2.16.840.1.101.2.1.1.19",
        HashAlgorithm.SHA1NO_SIGN: "1.3.14.3.2.26",
        HashAlgorithm.MD5NO_SIGN: "1.2.840.113549.2.5",
        HashAlgorithm.SHA256NO_SIGN: "2.16.840.1.101.3.4.2.1",
        HashAlgorithm.SHA384NO_SIGN: "2.16.840.1.101.3.4.2.2",
        HashAlgorithm.SHA512NO_SIGN: "2.16.840.1.101.3.4.2.3",
        HashAlgorithm.SHA256RSA: "1.2.840.113549.1.1.11",
        HashAlgorithm.SHA384RSA: "1.2.840.113549.1.1.12",
        HashAlgorithm.SHA512RSA: "1.2.840.113549.1.1.13",
        HashAlgorithm.RSA_SSA_PSS: "1.2.840.113549.1.1.10",
        HashAlgorithm.SHA1WITHECDSA: "1.2.840.10045.4.1",
        HashAlgorithm.SHA256WITH_ECDSA: "1.2.840.10045.4.3.2",
        HashAlgorithm.SHA384WITH_ECDSA: "1.2.840.10045.4.3.3",
        HashAlgorithm.SHA512WITH_ECDSA: "1.2.840.10045.4.3.4",
        HashAlgorithm.SPECIFIED_ECDSA: "1.2.840.10045.4.3",
    }
    _ALGORITHMS = {oid: algorithm for algorithm, oid in _OIDS.items()}

    @classmethod
    @_canonical_api("getString", "get_string", "class", {}, "method")
    def get_string(cls, value):
        """Return the object identifier for a supported hash algorithm."""
        try:
            return cls._OIDS[value]
        except KeyError as error:
            raise ValueError(f"Invalid HashAlgorithm. {value}") from error

    getString = _deprecated_method(get_string, "getString", "get_string")

    @classmethod
    @_canonical_api("fromString", "from_string", "class", {}, "method")
    def from_string(cls, value):
        """Return the matching algorithm or NONE for an unknown identifier."""
        return cls._ALGORITHMS.get(value, HashAlgorithm.NONE)

    fromString = _deprecated_method(from_string, "fromString", "from_string")
