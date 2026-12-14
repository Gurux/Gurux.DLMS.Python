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
"""Public protocol APIs for GXApplicationContextName; obsolete spellings remain compatible."""

from .._api_migration import _migrated_attribute

from .enums import ApplicationContextName


###Python 2 requires this
# pylint: disable=bad-option-value,old-style-class,too-few-public-methods
class GXApplicationContextName:
    """Protocol state and operations for GXApplicationContextName."""

    def __init__(self):
        """
        Constructor.
        """
        self.joint_iso_ctt = 2
        self.country = 16
        self.country_name = 756
        self.identified_organization = 5
        self.dlms_ua = 8
        self.application_context = 1
        self.context_id = ApplicationContextName.LOGICAL_NAME

    def __str__(self):
        """Return the existing textual representation of this protocol value."""
        str_ = str(self.joint_iso_ctt) + " " + str(self.country) + " "
        str_ += str(self.country_name) + " " + str(self.identified_organization) + " "
        str_ += (
            str(self.dlms_ua)
            + " "
            + str(self.application_context)
            + " "
            + str(self.context_id)
        )
        return str_

    application_context, applicationContext = _migrated_attribute(
        "applicationContext", "application_context"
    )
    context_id, contextId = _migrated_attribute("contextId", "context_id")
    country_name, countryName = _migrated_attribute("countryName", "country_name")
    dlms_ua, dlmsUA = _migrated_attribute("dlmsUA", "dlms_ua")
    identified_organization, identifiedOrganization = _migrated_attribute(
        "identifiedOrganization", "identified_organization"
    )
    joint_iso_ctt, jointIsoCtt = _migrated_attribute("jointIsoCtt", "joint_iso_ctt")
