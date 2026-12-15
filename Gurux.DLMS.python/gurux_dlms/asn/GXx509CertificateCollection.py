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
"""Public protocol APIs for GXx509CertificateCollection; obsolete spellings remain compatible."""

from os import listdir
from os.path import isfile, join

from .._api_migration import _api_value, _canonical_api, _deprecated_method

from .enums.KeyUsage import KeyUsage
from .GXAsn1Converter import GXAsn1Converter
from .GXx509Certificate import GXx509Certificate


class GXx509CertificateCollection(list):
    """
    List of x509 certificates.
    """

    def find(self, key):
        """
        Find public key certificate by public key.

            Parameters:
                key: X509 certificate to search for.

            Returns:
                Certificate found or null, if the certificate is not found.
        """
        for it in self:
            if _api_value(it, "public_key", "publicKey") == key:
                return it
        return None

    @_canonical_api(
        "findBySerial",
        "find_by_serial",
        "instance",
        {"serialNumber": "serial_number"},
        "method",
    )
    def find_by_serial(self, serial_number, issuer):
        """Find public key certificate by serial number.

        Parameters:
            serial_number: X509 certificate serial number to search for.
            issuer: X509 certificate issuer.

        Returns:
            Certificate found or null, if the certificate is not found."""
        for it in self:
            if (
                _api_value(it, "serial_number", "serialNumber") == serial_number
                and it.issuer == issuer
            ):
                return it
        return None

    findBySerial = _deprecated_method(find_by_serial, "findBySerial", "find_by_serial")

    @_canonical_api(
        "findBySystemTitle",
        "find_by_system_title",
        "instance",
        {"systemTitle": "system_title"},
        "method",
    )
    def find_by_system_title(self, system_title, usage):
        """Find public key certificate by system title.

        Parameters:
            system_title: System title.
            usage: Key usage.

        Returns:
            Certificate found or null, if the certificate is not found."""
        if not system_title:
            commonName = None
        else:
            commonName = GXAsn1Converter.system_title_to_subject(system_title)
        return self.find_by_common_name(commonName, usage)

    findBySystemTitle = _deprecated_method(
        find_by_system_title, "findBySystemTitle", "find_by_system_title"
    )

    @_canonical_api("getCertificates", "get_certificates", "instance", {}, "method")
    def get_certificates(self, usage):
        """Find certificates by key usage.

        Parameters:
            usage: Key usage.

        Returns:
            Found certificates."""
        certificates = []
        for it in self:
            if _api_value(it, "key_usage", "keyUsage") == usage:
                certificates.append(it)
        return certificates

    getCertificates = _deprecated_method(
        get_certificates, "getCertificates", "get_certificates"
    )

    @_canonical_api(
        "findByCommonName",
        "find_by_common_name",
        "instance",
        {"commonName": "common_name"},
        "method",
    )
    def find_by_common_name(self, common_name, usage):
        """Find public key certificate by common name (CN).

        Parameters:
            common_name: Common name.
            usage: Key usage.

        Returns:
            Certificate found or null, if the certificate is not found."""
        for it in self:
            if (
                usage == KeyUsage.NONE
                or (_api_value(it, "key_usage", "keyUsage") and usage) != 0
                and it.subject.contains(common_name)
            ):
                return it
        return None

    findByCommonName = _deprecated_method(
        find_by_common_name, "findByCommonName", "find_by_common_name"
    )

    def import_(self, folder):
        """
        Import certificates from the given folder.

            Parameters:
                path: The folder from which the certificates are imported.
        """

        files = [f for f in listdir(folder) if isfile(join(folder, f))]
        for it in files:
            if it.endswith(".pem") or it.endswith(".cer"):
                cert = GXx509Certificate.load(it)
                self.append(cert)
