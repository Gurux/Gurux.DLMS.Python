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
"""COSEM interface class 170: Attestation."""

from .._api_migration import _canonical_api


from ._cosem_support import _CosemObject, _alias, _legacy
from .GXDLMSObject import GXDLMSObject
from ..enums import DataType, ObjectType
from .gxdlms_attestation_certificate import GXDLMSAttestationCertificate


class GXDLMSAttestation(_CosemObject):
    """Implement Attestation attributes and protocol serialization.

    Fields use snake_case; camelCase properties delegate with a
    DeprecationWarning. See the migration guide for interface aliases.
    """

    _ATTRIBUTES = (
        ("attestation_token", "AttestationToken", DataType.OCTET_STRING),
        ("certificates", "Certificates", ("array", GXDLMSAttestationCertificate)),
        (
            "qualification_declaration",
            "QualificationDeclaration",
            DataType.OCTET_STRING,
        ),
    )
    """Attribute field names, XML tags and nested AXDR types."""
    _METHODS = ("Generate Attestation Token",)
    """Action labels in protocol index order."""
    _MAX_VERSION = 0
    """Highest supported interface version."""

    _XML_FIELDS = (
        ("AttestationToken", "attestation_token", "named", None),
        ("Certificates", "certificates", "typed", None),
        ("QualificationDeclaration", "qualification_declaration", "named", None),
    )
    """Reference XML tags, canonical field paths and serialization modes."""

    def __init__(self, ln: str = "0.0.43.3.0.255", sn: int = 0) -> None:
        """Initialize protocol defaults.

        Args:
            ln: Six-component OBIS logical name, or None for an unassigned name.
            sn: Base address for short-name referencing; zero for logical names.
        """
        GXDLMSObject.__init__(self, ObjectType.ATTESTATION, ln, sn)
        self.version = 0
        self.attestation_token = bytearray()
        self.certificates = []
        self.qualification_declaration = bytearray()

    attestationToken = _alias("attestation_token", "attestationToken")
    qualificationDeclaration = _alias(
        "qualification_declaration", "qualificationDeclaration"
    )

    @_canonical_api(
        "generateAttestationToken",
        "generate_attestation_token",
        "instance",
        {},
        "method",
    )
    def generate_attestation_token(self, client, data):
        """Encode action 1 using client.method and return its request frames."""
        return client.method(self, 1, data, DataType.OCTET_STRING)

    generateAttestationToken = _legacy("generate_attestation_token")
