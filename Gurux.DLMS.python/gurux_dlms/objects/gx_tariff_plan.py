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
"""Typed fields for the GXTariffPlan COSEM structure."""

from ..internal._GXLocalizer import _GXLocalizer

from ._cosem_support import _CosemStructure, _alias
from ..enums import DataType
from .gx_band_descriptor import GXBandDescriptor


class GXTariffPlan(_CosemStructure):
    """Mutable protocol record; fields follow the .NET reference wire order."""

    _FIELDS = (
        ("default_tariff_band", "DefaultTariffBand", DataType.UINT8),
        ("winter_season", "WinterSeason", GXBandDescriptor),
        ("summer_season", "SummerSeason", GXBandDescriptor),
        ("weekly_activation", "WeeklyActivation", DataType.BITSTRING),
        ("special_days", "SpecialDays", ("array", DataType.UINT16)),
    )
    """Ordered field names, XML tags and AXDR type descriptors."""

    def __init__(self) -> None:
        """Initialize an independent record with the protocol defaults."""
        self.default_tariff_band = 0
        self.winter_season = GXBandDescriptor()
        self.summer_season = GXBandDescriptor()
        self.weekly_activation = ""
        self.special_days = []

    defaultTariffBand = _alias("default_tariff_band", "defaultTariffBand")
    winterSeason = _alias("winter_season", "winterSeason")
    summerSeason = _alias("summer_season", "summerSeason")
    weeklyActivation = _alias("weekly_activation", "weeklyActivation")
    specialDays = _alias("special_days", "specialDays")

    def to_value(self, version=1):
        """Return the default band, seasonal array, weekly bits and special days."""
        from ._cosem_support import _native, _structure

        return _structure(
            [
                _native(DataType.UINT8, self.default_tariff_band),
                _native(
                    ("array", GXBandDescriptor),
                    [self.winter_season, self.summer_season],
                ),
                _native(DataType.BITSTRING, self.weekly_activation),
                _native(("array", DataType.UINT16), self.special_days),
            ]
        )

    @classmethod
    def from_value(cls, value, settings=None):
        """Decode a tariff plan and require exactly two seasonal descriptors."""
        from ._cosem_support import _convert

        fields = _convert(
            (
                "structure",
                (
                    DataType.UINT8,
                    ("array", GXBandDescriptor),
                    DataType.BITSTRING,
                    ("array", DataType.UINT16),
                ),
            ),
            value,
            settings,
        )
        if len(fields[1]) != 2:
            raise ValueError(
                _GXLocalizer.gettext("A tariff plan must contain two seasons.")
            )
        result = cls()
        result.default_tariff_band = fields[0]
        result.winter_season, result.summer_season = fields[1]
        result.weekly_activation, result.special_days = fields[2:]
        return result
