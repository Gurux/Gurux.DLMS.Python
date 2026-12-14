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
"""Public protocol APIs for GXDLMSCertificateInfo; obsolete spellings remain compatible."""

from .._api_migration import _migrated_attribute

from .enums import CertificateEntity, CertificateType


###Python 2 requires this
# pylint: disable=bad-option-value,old-style-class,too-few-public-methods
class GXDLMSCertificateInfo:
    #
    # Constructor.
    #
    """Protocol state and operations for GXDLMSCertificateInfo."""

    def __init__(self):
        """Initialize independent protocol state using the supplied configuration."""
        self.entity = CertificateEntity.SERVER
        self.type_ = CertificateType.DIGITAL_SIGNATURE
        self.serial_number = None
        self.issuer = None
        self.subject = None
        self.subject_alt_name = None

    serial_number, serialNumber = _migrated_attribute("serialNumber", "serial_number")
    subject_alt_name, subjectAltName = _migrated_attribute(
        "subjectAltName", "subject_alt_name"
    )
