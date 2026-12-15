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
"""Public protocol APIs for GXCertificateRequest; obsolete spellings remain compatible."""

from gurux_dlms.asn.enums.ExtendedKeyUsage import ExtendedKeyUsage
from gurux_dlms.objects.enums.CertificateType import CertificateType

from .._api_migration import _canonical_api, _deprecated_property, _keyword_aliases


class GXCertificateRequest:
    """
    Certificate request
    """

    __certificateType = CertificateType.DIGITAL_SIGNATURE
    """
    Certificate type.
    """

    __extendedKeyUsage = ExtendedKeyUsage.NONE
    """
    Indicates the purpose for which the certified public key is used.
    """

    __certificate = None
    """
    Certificate Signing Request.
    """

    @property
    @_canonical_api("certificateType", "certificate_type", "instance", {}, "fget")
    def certificate_type(self):
        """Certificate type."""
        return self.__certificateType

    @certificate_type.setter
    @_canonical_api("certificateType", "certificate_type", "instance", {}, "fset")
    def certificate_type(self, value):
        """Execute the certificate type operation using the supplied protocol state."""
        self.__certificateType = value

    certificateType = _deprecated_property(
        certificate_type, "certificateType", "certificate_type"
    )

    @property
    @_canonical_api("extendedKeyUsage", "extended_key_usage", "instance", {}, "fget")
    def extended_key_usage(self):
        """Indicates the purpose for which the certified public key is used."""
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
    def certificate(self):
        """
        Certificate Signing Request.
        """
        return self.__certificate

    @certificate.setter
    def certificate(self, value):
        self.__certificate = value

    @_keyword_aliases({"certificateType": "certificate_type"})
    def __init__(
        self, certificate_type=CertificateType.DIGITAL_SIGNATURE, certificate=None
    ):
        """Initialize GXCertificateRequest with the supplied configuration."""
        self.__certificate = certificate
        self.__certificateType = certificate_type
