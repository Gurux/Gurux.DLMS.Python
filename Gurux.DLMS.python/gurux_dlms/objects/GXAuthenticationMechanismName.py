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
"""Public protocol APIs for GXAuthenticationMechanismName; obsolete spellings remain compatible."""

from .._api_migration import _migrated_attribute

from ..enums import Authentication


###Python 2 requires this
# pylint: disable=bad-option-value,old-style-class
class GXAuthenticationMechanismName:
    # pylint: disable=too-many-instance-attributes,too-few-public-methods

    """Protocol state and operations for GXAuthenticationMechanismName."""

    def __init__(self):
        # Constructor.
        """Initialize independent protocol state using the supplied configuration."""
        self.mechanism_id = Authentication.NONE
        self.joint_iso_ctt = 2
        self.country = 16
        self.country_name = 756
        self.identified_organization = 5
        self.dlms_ua = 8
        self.authentication_mechanism_name = 2

    def __str__(self):
        """Return the existing textual representation of this protocol value."""
        return (
            str(self.joint_iso_ctt)
            + " "
            + str(self.country)
            + " "
            + str(self.country_name)
            + " "
            + str(self.identified_organization)
            + " "
            + str(self.dlms_ua)
            + " "
            + str(self.authentication_mechanism_name)
            + " "
            + str(self.mechanism_id)
        )

    authentication_mechanism_name, authenticationMechanismName = _migrated_attribute(
        "authenticationMechanismName", "authentication_mechanism_name"
    )
    country_name, countryName = _migrated_attribute("countryName", "country_name")
    dlms_ua, dlmsUA = _migrated_attribute("dlmsUA", "dlms_ua")
    identified_organization, identifiedOrganization = _migrated_attribute(
        "identifiedOrganization", "identified_organization"
    )
    joint_iso_ctt, jointIsoCtt = _migrated_attribute("jointIsoCtt", "joint_iso_ctt")
    mechanism_id, mechanismId = _migrated_attribute("mechanismId", "mechanism_id")
