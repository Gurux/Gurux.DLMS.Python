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
"""Public protocol APIs for GXCreditChargeConfiguration; obsolete spellings remain compatible."""

from .._api_migration import _migrated_attribute

from .enums import CreditCollectionConfiguration


class GXCreditChargeConfiguration:
    """
    Online help:
    http://www.gurux.fi/Gurux.DLMS.Objects.GXDLMSAccount
    """

    # pylint: disable=bad-option-value,old-style-class,too-few-public-methods
    #
    # Constructor.
    #
    def __init__(self):
        """Initialize independent protocol state using the supplied configuration."""
        self.credit_reference = None
        self.charge_reference = None
        self.collection_configuration = CreditCollectionConfiguration.NONE

    charge_reference, chargeReference = _migrated_attribute(
        "chargeReference", "charge_reference"
    )
    collection_configuration, collectionConfiguration = _migrated_attribute(
        "collectionConfiguration", "collection_configuration"
    )
    credit_reference, creditReference = _migrated_attribute(
        "creditReference", "credit_reference"
    )
