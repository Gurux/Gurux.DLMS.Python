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
"""Public protocol APIs for GXStandardObisCode; obsolete spellings remain compatible."""

from ._api_migration import _keyword_aliases, _migrated_attribute


class GXStandardObisCode:
    # pylint: disable=too-few-public-methods
    #
    # Constructor.
    #
    """Protocol state and operations for GXStandardObisCode."""

    @_keyword_aliases(
        {
            "forObis": "for_obis",
            "forInterfaces": "for_interfaces",
            "forDataType": "for_data_type",
        }
    )
    def __init__(self, for_obis, desc=None, for_interfaces=None, for_data_type=""):
        # OBIS code.
        """Initialize GXStandardObisCode with the supplied configuration."""
        if for_obis is None:
            self.obis = [0, 0, 0, 0, 0, 0]
        else:
            self.obis = for_obis
        # OBIS code description.
        self.description = desc
        # Interfaces that are using this OBIS code.
        self.interfaces = for_interfaces
        # Standard data types.
        self.data_type = for_data_type
        # Standard UI data types.
        self.ui_data_type = None

    #
    # Convert to string.
    #
    # @return
    #
    def __str__(self):
        str_ = ""
        for s in self.obis:
            if str_:
                str_ += "."
            str_ += s
        return str_ + " " + self.description

    data_type, dataType = _migrated_attribute("dataType", "data_type")
    ui_data_type, uiDataType = _migrated_attribute("uiDataType", "ui_data_type")
