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
"""Typed fields for the GXBandDescriptor COSEM structure."""

from ..internal._GXLocalizer import _GXLocalizer

from ._cosem_support import _CosemStructure, _alias
from ..enums import DataType
from .gxdlms_interval import GXDLMSInterval


class GXBandDescriptor(_CosemStructure):
    """Mutable protocol record; fields follow the .NET reference wire order."""

    _FIELDS = (
        ("day_of_month", "DayOfMonth", DataType.UINT8),
        ("month", "Month", DataType.UINT8),
        ("working_day_intervals", "WorkingDayIntervals", ("array", GXDLMSInterval)),
        ("saturday_intervals", "SaturdayIntervals", ("array", GXDLMSInterval)),
        ("holiday_intervals", "HolidayIntervals", ("array", GXDLMSInterval)),
    )
    """Ordered field names, XML tags and AXDR type descriptors."""

    def __init__(self) -> None:
        """Initialize an independent record with the protocol defaults."""
        self.day_of_month = 0
        self.month = 0
        self.working_day_intervals = [GXDLMSInterval() for _ in range(5)]
        self.saturday_intervals = [GXDLMSInterval() for _ in range(5)]
        self.holiday_intervals = [GXDLMSInterval() for _ in range(5)]

    dayOfMonth = _alias("day_of_month", "dayOfMonth")
    workingDayIntervals = _alias("working_day_intervals", "workingDayIntervals")
    saturdayIntervals = _alias("saturday_intervals", "saturdayIntervals")
    holidayIntervals = _alias("holiday_intervals", "holidayIntervals")

    def to_value(self, version=1):
        """Return the season date and three arrays of five packed tariff bytes."""
        from ._cosem_support import _native, _structure
        from ..GXArray import GXArray

        values = [
            _native(DataType.UINT8, self.day_of_month),
            _native(DataType.UINT8, self.month),
        ]
        for intervals in (
            self.working_day_intervals,
            self.saturday_intervals,
            self.holiday_intervals,
        ):
            if len(intervals) != 5:
                raise ValueError(
                    _GXLocalizer.gettext("A tariff day must contain five intervals.")
                )
            values.append(
                GXArray(
                    [
                        _native(
                            DataType.UINT8,
                            (item.start_hour & 31)
                            | ((item.interval_tariff & 3) << 5)
                            | (128 if item.use_interval else 0),
                        )
                        for item in intervals
                    ]
                )
            )
        return _structure(values)

    @classmethod
    def from_value(cls, value, settings=None):
        """Decode the packed interval arrays and validate their fixed lengths."""
        from ._cosem_support import _convert

        fields = _convert(
            (
                "structure",
                (
                    DataType.UINT8,
                    DataType.UINT8,
                    ("array", DataType.UINT8),
                    ("array", DataType.UINT8),
                    ("array", DataType.UINT8),
                ),
            ),
            value,
            settings,
        )
        result = cls()
        result.day_of_month, result.month = fields[:2]
        for name, items in zip(
            ("working_day_intervals", "saturday_intervals", "holiday_intervals"),
            fields[2:],
        ):
            if len(items) != 5:
                raise ValueError(
                    _GXLocalizer.gettext("A tariff day must contain five intervals.")
                )
            intervals = []
            for item in items:
                interval = GXDLMSInterval()
                interval.start_hour = item & 31
                interval.interval_tariff = (item >> 5) & 3
                interval.use_interval = bool(item & 128)
                intervals.append(interval)
            setattr(result, name, intervals)
        return result
