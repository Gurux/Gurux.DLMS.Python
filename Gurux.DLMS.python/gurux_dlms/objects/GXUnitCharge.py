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
"""Public protocol APIs for GXUnitCharge; obsolete spellings remain compatible."""

from .._api_migration import _migrated_attribute

from .GXChargePerUnitScaling import GXChargePerUnitScaling
from .GXCommodity import GXCommodity


###Python 2 requires this
# pylint: disable=bad-option-value,old-style-class,too-few-public-methods
class GXUnitCharge:
    """
    Online help:
    http://www.gurux.fi/Gurux.DLMS.Objects.GXDLMSCharge
    """

    def __init__(self):
        """
        Constructor.
        """
        # Charge per unit scaling.
        self.charge_per_unit_scaling = GXChargePerUnitScaling()
        # Commodity.
        self.commodity = GXCommodity()
        # Charge tables.
        self.charge_tables = []

    def __str__(self):
        """Return the existing textual representation of this protocol value."""
        return (
            str(self.charge_per_unit_scaling)
            + str(self.commodity)
            + str(self.charge_tables)
        )

    charge_per_unit_scaling, chargePerUnitScaling = _migrated_attribute(
        "chargePerUnitScaling", "charge_per_unit_scaling"
    )
    charge_tables, chargeTables = _migrated_attribute("chargeTables", "charge_tables")
