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
"""COSEM interface class 8192: TariffPlan."""

from .._api_migration import _api_slot, _api_value


from ._cosem_support import _CosemObject, _alias
from .GXDLMSObject import GXDLMSObject
from ..enums import DataType, ObjectType
from ..enums import ErrorCode
from ..GXDateTime import GXDateTime
from ..GXDate import GXDate
from ..GXTime import GXTime
from ..GXByteBuffer import GXByteBuffer
from ..internal._GXCommon import _GXCommon
from .gx_tariff_plan import GXTariffPlan


class GXDLMSTariffPlan(_CosemObject):
    """Implement TariffPlan attributes and protocol serialization.

    Fields use snake_case; camelCase properties delegate with a
    DeprecationWarning. See the migration guide for interface aliases.
    """

    _ATTRIBUTES = (
        ("calendar_name", "CalendarName", "text"),
        ("enabled", "Enabled", DataType.BOOLEAN),
        ("plan", "Plan", GXTariffPlan),
        ("activation_time", "ActivationTime", DataType.DATETIME),
    )
    """Attribute field names, XML tags and nested AXDR types."""
    _METHODS = ()
    """Action labels in protocol index order."""
    _MAX_VERSION = 0
    """Highest supported interface version."""

    _XML_FIELDS = (
        ("Name", "calendar_name", "named", None),
        ("Enabled", "enabled", "named", None),
        ("Plan", "plan", "named", None),
        ("ActivationTime", "activation_time", "named", None),
    )
    """Reference XML tags, canonical field paths and serialization modes."""

    def __init__(self, ln: str = "0.0.94.39.21.101", sn: int = 0) -> None:
        """Initialize protocol defaults.

        Args:
            ln: Six-component OBIS logical name, or None for an unassigned name.
            sn: Base address for short-name referencing; zero for logical names.
        """
        GXDLMSObject.__init__(self, ObjectType.TARIFF_PLAN, ln, sn)
        self.version = 0
        self.calendar_name = ""
        self.enabled = False
        self.plan = GXTariffPlan()
        self.activation_time = None

    calendarName = _alias("calendar_name", "calendarName")
    activationTime = _alias("activation_time", "activationTime")

    def get_data_type(self, index: int) -> DataType:
        """Return a time/date structure for activation time, as specified by UNI/TS."""
        if index == 5:
            return DataType.STRUCTURE
        return super(GXDLMSTariffPlan, self).get_data_type(index)

    def get_value(self, settings, e):
        """Encode activation as time and date octet strings in that order."""
        if e.index != 5:
            return super(GXDLMSTariffPlan, self).get_value(settings, e)
        import datetime

        value = self.activation_time or GXDateTime(datetime.datetime.min)
        data = GXByteBuffer()
        _api_value(data, "set_uint8", "setUInt8")(DataType.STRUCTURE)
        _api_value(data, "set_uint8", "setUInt8")(2)
        _GXCommon.set_data(settings, data, DataType.OCTET_STRING, GXTime(value))
        _GXCommon.set_data(settings, data, DataType.OCTET_STRING, GXDate(value))
        _api_slot(e, "byte_array", "byteArray").value = True
        return data.array()

    def set_value(self, settings, e) -> None:
        """Decode activation time/date and preserve skipped date/time fields."""
        if e.index != 5:
            super(GXDLMSTariffPlan, self).set_value(settings, e)
            return
        try:
            from ._cosem_support import _convert
            from ..enums import DateTimeSkips

            time_value, date_value = _convert(
                ("structure", (DataType.TIME, DataType.DATE)), e.value, settings
            )
            result = GXDateTime(date_value)
            result.value = result.value.replace(
                hour=time_value.value.hour,
                minute=time_value.value.minute,
                second=time_value.value.second,
                microsecond=time_value.value.microsecond,
            )
            time_fields = (
                DateTimeSkips.HOUR
                | DateTimeSkips.MINUTE
                | DateTimeSkips.SECOND
                | DateTimeSkips.MILLISECOND
            )
            result.skip = (date_value.skip & ~time_fields) | (
                time_value.skip & time_fields
            )
            self.activation_time = result
        except (ValueError, TypeError, AttributeError, OverflowError):
            e.error = ErrorCode.UNMATCHED_TYPE
