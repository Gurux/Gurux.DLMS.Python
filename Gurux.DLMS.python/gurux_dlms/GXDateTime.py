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
"""Public protocol APIs for GXDateTime; obsolete spellings remain compatible."""

import datetime
import calendar
import time

from ._api_migration import (
    _api_value,
    _canonical_api,
    _deprecated_method,
    _migrated_attribute,
)

from .enums import DateTimeSkips, ClockStatus, DateTimeExtraInfo
from .GXTimeZone import GXTimeZone


###Python 2 requires this
# pylint: disable=bad-option-value,old-style-class
class GXDateTime:
    """Protocol state and operations for GXDateTime."""

    def __init__(self, value=None, pattern=None):
        """
        Constructor.

        value: Date-time value.
        pattern: Date-time pattern that is used when value is a string.
        """
        self.extra = DateTimeExtraInfo.NONE
        self.skip = DateTimeSkips.NONE
        self.status = ClockStatus.OK
        self.day_of_week = 0xFF
        if isinstance(value, datetime.datetime):
            if value.tzinfo is None:
                if time.localtime().tm_isdst:
                    # If DST is used.
                    tz = GXTimeZone(int(-time.altzone / 60))
                else:
                    tz = GXTimeZone(int(-time.timezone / 60))
                self.value = datetime.datetime(
                    value.year,
                    value.month,
                    value.day,
                    value.hour,
                    value.minute,
                    value.second,
                    0,
                    tzinfo=tz,
                )
            else:
                self.value = value
        elif isinstance(value, str):
            self.value = self.from_string(value, pattern)
        elif isinstance(value, GXDateTime):
            self.value = value.value
            self.skip = value.skip
            self.extra = value.extra
        elif not value:
            self.value = None
        else:
            raise ValueError("Invalid datetime value.")

    @classmethod
    def __isNumeric(cls, value):
        return "0" <= value <= "9"

    @classmethod
    def __get_pattern(cls, loading):
        tm = datetime.datetime(1901, 2, 3, 13, 14, 15)
        pm = tm.strftime("%p")
        date = tm.strftime("%x")
        for s in date:
            if s < "0" or s > "9":
                sep = s
                break
        dp = ""
        tp = ""
        appendPM = ""
        date = date.replace(" ", sep).replace(" ", "")
        for d in date.split(sep):
            if not cls.__isNumeric(d):
                if d == "" and sep != ".":
                    d = "."
                appendPM += d
                continue
            dp += sep
            tmp = int(d)
            if tmp in (1901, 1):
                if loading:
                    dp += "%Y"
                elif len(d) == 2:
                    dp += "%y"
                elif len(d) == 1:
                    dp += "%-y"
                else:
                    dp += "%Y"
            elif tmp == 2:
                if len(d) == 2 or loading:
                    dp += "%m"
                else:
                    dp += "%-m"
            elif tmp == 3:
                if len(d) == 2 or loading:
                    dp += "%d"
                else:
                    dp += "%-d"

        date = tm.strftime("%X").replace(pm, "").replace(" ", "")
        for s in date:
            if s < "0" or s > "9":
                sep = s
                break
        for t in date.split(sep):
            tp += sep
            tmp = int(t)
            if tmp in (13, 1):
                if len(t) == 2 or loading:
                    tp += "%H"
                else:
                    tp += "%-H"
            elif tmp == 14:
                if len(t) == 2 or loading:
                    tp += "%M"
                else:
                    tp += "%-M"
            elif tmp == 15:
                if len(t) == 2 or loading:
                    tp += "%S"
                else:
                    tp += "%-S"
        if not pm or tm.strftime("%c").find(pm) == -1:
            return dp[1:] + appendPM + " " + tp[1:]
        tp = tp.replace("H", "I")
        if not appendPM:
            return dp[1:] + " " + tp[1:] + " " + pm
        return dp[1:] + " " + appendPM + " " + tp[1:]

    # Check is time zone included and return index of time zone.
    @classmethod
    def __timeZonePosition(cls, value):
        if len(value) > 5:
            pos = len(value) - 6
            sep = value[pos]
            if sep in ("-", "+"):
                return pos
            if value[len(value) - 1] == "Z":
                return len(value) - 1
        return -1

    #
    # Constructor
    #
    # @param value
    #            Date time value as a string.
    # pylint: disable=too-many-nested-blocks
    @_canonical_api("fromString", "from_string", "instance", {}, "method")
    def from_string(self, value, pattern=None):
        """Date time value as a string."""
        if self.skip is None:
            self.skip = DateTimeSkips.NONE
        if self.status is None:
            self.status = ClockStatus.OK
        if self.extra is None:
            self.extra = DateTimeExtraInfo.NONE
        if value:
            if not pattern:
                pattern = self.__get_pattern(True)
            pattern = self._remove(pattern)
            if value.find("BEGIN") != -1:
                self.extra |= DateTimeExtraInfo.DST_BEGIN
                value = value.replace("BEGIN", "01")
            if value.find("END") != -1:
                self.extra |= DateTimeExtraInfo.DST_END
                value = value.replace("END", "01")
            if value.find("LASTDAY2") != -1:
                self.extra |= DateTimeExtraInfo.LAST_DAY2
                value = value.replace("LASTDAY2", "01")
            if value.find("LASTDAY") != -1:
                self.extra |= DateTimeExtraInfo.LAST_DAY
                value = value.replace("LASTDAY", "01")
            v = value
            # Time zone is not added to time or date objects.
            addTimeZone = type(self).__name__ == GXDateTime.__name__
            if value.find("*") != -1:
                lastFormatIndex = -1
                pos = 0
                while pos < len(value):
                    c = value[pos]
                    if not self.__isNumeric(c):
                        if c == "*":
                            end = lastFormatIndex + 1
                            c = pattern[end]
                            while end + 1 < len(pattern) and pattern[end] == c:
                                end += 1
                            if pattern[end] == "Y":
                                v = str(v[0:pos]) + "Y" + str(v[pos + 1 :])
                            elif pattern[end] == "%-Y":
                                v = str(v[0:pos]) + "Y" + str(v[pos + 1 :])
                            elif pattern[end] == "%Y":
                                v = str(v[0:pos]) + "Y" + str(v[pos + 1 :])
                            else:
                                v = str(v[0:pos]) + "1" + str(v[pos + 1 :])
                            tmp = pattern[lastFormatIndex + 1 : end + 1].strip()
                            if tmp in ("%y", "%-y", "%Y", "%-Y"):
                                addTimeZone = False
                                self.skip |= DateTimeSkips.YEAR
                            elif tmp in ("%m", "%-m"):
                                addTimeZone = False
                                self.skip |= DateTimeSkips.MONTH
                            elif tmp in ("%d", "%-d"):
                                addTimeZone = False
                                self.skip |= DateTimeSkips.DAY
                            elif tmp in ("%H", "%-H"):
                                addTimeZone = False
                                self.skip |= DateTimeSkips.HOUR
                                pos2 = pattern.find("%p")
                                if pos2 != -1:
                                    pattern.replace(pos2, pos2 + 1, "")
                            elif tmp in ("%M", "%-M"):
                                addTimeZone = False
                                self.skip |= DateTimeSkips.MINUTE
                            elif tmp in ("%S", "%-S"):
                                self.skip |= DateTimeSkips.SECOND
                            elif tmp and not tmp == "G":
                                raise ValueError("Invalid date time format.")
                        else:
                            lastFormatIndex = pattern.find(str(c), lastFormatIndex + 1)
                    pos += 1
                v = v.replace("Y", "2000")
            self.skip |= DateTimeSkips.DAY_OF_WEEK | DateTimeSkips.MILLISECOND
            # If time zone is used.
            if addTimeZone:
                pos = self.__timeZonePosition(v)
                tz = None
                if pos != -1:
                    if v[pos] != "Z":
                        tz = 60 * int(v[pos + 1 : pos + 3]) + int(v[pos + 4 :])
                    else:
                        tz = 0
                    v = v[0:pos]
                tmp = datetime.datetime.strptime(v, pattern)
                if tz is None:
                    tmp = datetime.datetime(
                        tmp.year,
                        tmp.month,
                        tmp.day,
                        tmp.hour,
                        tmp.minute,
                        tmp.second,
                        0,
                    )
                else:
                    tmp = datetime.datetime(
                        tmp.year,
                        tmp.month,
                        tmp.day,
                        tmp.hour,
                        tmp.minute,
                        tmp.second,
                        0,
                        tzinfo=GXTimeZone(tz),
                    )
                return tmp
            return datetime.datetime.strptime(v.strip(), pattern.strip())
        return None

    fromString = _deprecated_method(from_string, "fromString", "from_string")

    # pylint: disable=no-self-use
    def _remove(self, format_):
        # Do nothing.
        return format_

    @_canonical_api("toFormatString", "to_format_string", "instance", {}, "method")
    def to_format_string(self, pattern=None):
        """Execute the to format string operation using the supplied protocol state."""
        return self.__toFormatString(True, pattern)

    toFormatString = _deprecated_method(
        to_format_string, "toFormatString", "to_format_string"
    )

    @_canonical_api(
        "toFormatMeterString", "to_format_meter_string", "instance", {}, "method"
    )
    def to_format_meter_string(self, pattern=None):
        """Execute the to format meter string operation using the supplied protocol state."""
        return self.__toFormatString(False, pattern)

    toFormatMeterString = _deprecated_method(
        to_format_meter_string, "toFormatMeterString", "to_format_meter_string"
    )

    @classmethod
    def __toLocal(cls, value):
        # Convert current time to local.
        if value.tzinfo is None:
            # If meter is not use time zone.
            return value
        timestamp = calendar.timegm(value.utctimetuple())
        local_dt = datetime.datetime.fromtimestamp(timestamp)
        assert value.resolution >= datetime.timedelta(microseconds=1)
        return local_dt.replace(microsecond=value.microsecond)

    def __getTimeZone(self):
        if self.value.tzinfo:
            return self.value.tzname()
        return ""

    def __toFormatString(self, useLocalTime, pattern=None):
        if not self.value:
            return ""
        if self.skip != DateTimeSkips.NONE:
            #  Separate date and time parts.
            if not pattern:
                pattern = self.__get_pattern(True)
            pattern = self._remove(pattern)

            if self.extra & DateTimeExtraInfo.DST_BEGIN != 0:
                pattern = self._replace(pattern, "%m", "BEGIN")
                pattern = self._replace(pattern, "%-m", "BEGIN")
            elif self.extra & DateTimeExtraInfo.DST_END != 0:
                pattern = self._replace(pattern, "%m", "END")
                pattern = self._replace(pattern, "%-m", "END")
            elif self.extra & DateTimeExtraInfo.LAST_DAY != 0:
                pattern = self._replace(pattern, "%d", "LASTDAY")
                pattern = self._replace(pattern, "%-d", "LASTDAY")
            elif self.extra & DateTimeExtraInfo.LAST_DAY2 != 0:
                pattern = self._replace(pattern, "%d", "LASTDAY2")
                pattern = self._replace(pattern, "%-d", "LASTDAY2")

            if self.skip & DateTimeSkips.YEAR != DateTimeSkips.NONE:
                pattern = self._replace(pattern, "%y", "*")
                pattern = self._replace(pattern, "%-y", "*")
                pattern = self._replace(pattern, "%-Y", "*")
                pattern = self._replace(pattern, "%Y", "*")
            if self.skip & DateTimeSkips.MONTH != DateTimeSkips.NONE:
                pattern = self._replace(pattern, "%m", "*")
                pattern = self._replace(pattern, "%-m", "*")
            if self.skip & DateTimeSkips.DAY != DateTimeSkips.NONE:
                pattern = self._replace(pattern, "%d", "*")
                pattern = self._replace(pattern, "%-d", "*")
            if self.skip & DateTimeSkips.HOUR != DateTimeSkips.NONE:
                pattern = self._replace(pattern, "%H", "*")
                pattern = self._replace(pattern, "%-H", "*")
                pattern = self._replace(pattern, "%I", "*")
                pattern = self._replace(pattern, "%-I", "*")
                pattern = self._remove_(pattern, "p", False)
            if self.skip & DateTimeSkips.MILLISECOND != DateTimeSkips.NONE:
                pattern = self._replace(pattern, "%f", "*")
            else:
                index = pattern.find("%S")
                if index != -1:
                    sep = pattern[index - 1]
                    pattern.replace("%S", "%S" + sep + "%f")
                else:
                    index = pattern.find("%-S")
                    if index != -1:
                        sep = pattern[index - 1]
                        pattern.replace("%-S", "%-S" + sep + "%f")
            if self.skip & DateTimeSkips.SECOND != DateTimeSkips.NONE:
                pattern = self._replace(pattern, "%S", "*")
                pattern = self._replace(pattern, "%-S", "*")
            else:
                index = pattern.find("%M")
                if index != -1:
                    sep = pattern[index - 1]
                    pattern.replace("%M", "%M" + sep + "%S")
            if self.skip & DateTimeSkips.MINUTE != DateTimeSkips.NONE:
                pattern = self._replace(pattern, "%M", "*")
                pattern = self._replace(pattern, "%-M", "*")

            if useLocalTime:
                return self.__toLocal(self.value).strftime(pattern)
            return self.value.strftime(pattern) + self.__getTimeZone()
        if pattern:
            if useLocalTime:
                return self.__toLocal(self.value).strftime(pattern)
            return self.value.strftime(pattern) + self.__getTimeZone()
        if useLocalTime:
            return self.__toLocal(self.value).strftime("%x %X")
        return self.value.strftime(self.__get_pattern(True)) + self.__getTimeZone()

    @classmethod
    def _remove_(cls, value, tag, removeSeparator):
        pos = value.find(tag)
        if pos != -1:
            len_ = pos + len(tag)
            if pos != 0 and removeSeparator:
                pos -= 1
            value = value[0:pos] + value[len_:]
        return value

    @classmethod
    def _replace(cls, value, tag, replacement):
        pos = value.find(tag)
        if pos != -1:
            value = value.replace(tag, replacement)
        return value

    def __str__(self):
        # Returns date-time of the meter using local time zone.
        return self.__toString(True)

    @_canonical_api("toString", "to_string", "instance", {}, "method")
    def to_string(self, pattern=None):
        """Execute the to string operation using the supplied protocol state."""
        return self.__toString(True, pattern)

    toString = _deprecated_method(to_string, "toString", "to_string")

    @_canonical_api("toMeterString", "to_meter_string", "instance", {}, "method")
    def to_meter_string(self, pattern=None):
        # Returns date-time of the meter using meter time zone.
        """Execute the to meter string operation using the supplied protocol state."""
        return self.__toString(False, pattern)

    toMeterString = _deprecated_method(
        to_meter_string, "toMeterString", "to_meter_string"
    )

    def __toString(self, useLocalTime, pattern=None):
        if not self.value:
            return ""
        if self.skip != DateTimeSkips.NONE:
            #  Separate date and time parts.
            if not pattern:
                pattern = self.__get_pattern(False)
            pattern = self._remove(pattern)
            if self.skip & DateTimeSkips.YEAR != DateTimeSkips.NONE:
                pattern = self._remove_(pattern, "%Y", True)
                pattern = self._remove_(pattern, "%y", True)
                pattern = self._remove_(pattern, "%-y", True)
                pattern = self._remove_(pattern, "%-Y", True)
            if self.skip & DateTimeSkips.MONTH != DateTimeSkips.NONE:
                pattern = self._remove_(pattern, "%m", True)
                pattern = self._remove_(pattern, "%-m", True)
            if self.skip & DateTimeSkips.DAY != DateTimeSkips.NONE:
                pattern = self._remove_(pattern, "%d", True)
                pattern = self._remove_(pattern, "%-d", True)
            if self.skip & DateTimeSkips.HOUR != DateTimeSkips.NONE:
                pattern = self._remove_(pattern, "%H", True)
                pattern = self._remove_(pattern, "%-H", True)
                pattern = self._remove_(pattern, "%p", True)
            if self.skip & DateTimeSkips.MILLISECOND != DateTimeSkips.NONE:
                pattern = self._remove_(pattern, "%f", True)
            else:
                index = pattern.find("%S")
                if index != -1:
                    sep = pattern[index - 1]
                    pattern = pattern.replace("%S", "%S" + sep + "%f")
                else:
                    index = pattern.find("%-S")
                    if index != -1:
                        sep = pattern[index - 1]
                        pattern = pattern.replace("%-S", "%-S" + sep + "%f")
            if self.skip & DateTimeSkips.SECOND != DateTimeSkips.NONE:
                pattern = self._remove_(pattern, "%S", True)
                pattern = self._remove_(pattern, "%-S", True)
            else:
                index = pattern.find("%M")
                if index == -1:
                    index = pattern.find("%-M")
                    if index != -1:
                        sep = pattern[index - 1]
                        pattern.replace("%-M", "%-M" + sep + "-S")
                    else:
                        sep = pattern[index - 1]
                        pattern.replace("%M", "%M" + sep + "S")
            if self.skip & DateTimeSkips.MINUTE != DateTimeSkips.NONE:
                pattern = self._remove_(pattern, "%M", True)
                pattern = self._remove_(pattern, "%-M", True)
            if useLocalTime:
                return self.__toLocal(self.value).strftime(pattern.strip())
            return self.value.strftime(pattern.strip()) + self.__getTimeZone()
        if pattern:
            if useLocalTime:
                return self.__toLocal(self.value).strftime(pattern)
            return self.value.strftime(pattern) + self.__getTimeZone()
        if useLocalTime:
            return self.__toLocal(self.value).strftime("%x %X")
        return self.value.strftime("%x %X") + self.__getTimeZone()

    #
    # Get difference between given time and run time in ms.
    #
    # @param start
    #            Start date time.
    # @param to
    #            Compared time.
    # Difference in milliseconds.
    #
    @classmethod
    @_canonical_api("getDifference", "get_difference", "class", {}, "method")
    def get_difference(cls, start, to):
        """Get difference between given time and run time in ms. Start date time. Compared time. Difference in milliseconds."""
        diff = 0
        cal = to.value
        #  Compare seconds.
        if to.skip & DateTimeSkips.SECOND == DateTimeSkips.NONE:
            if start.second < cal.second:
                diff += (cal.second - start.second) * 1000
            else:
                diff -= (start.second - cal.second) * 1000
        elif diff < 0:
            diff += 60000
        #  Compare minutes.
        if to.skip & DateTimeSkips.MINUTE == DateTimeSkips.NONE:
            if start.minute < cal.minute:
                diff += (cal.minute - start.minute) * 60000
            else:
                diff -= (start.minute - cal.minute) * 60000
        elif diff < 0:
            diff += 60 * 60000
        #  Compare hours.
        if to.skip & DateTimeSkips.HOUR == DateTimeSkips.NONE:
            if start.hour < cal.hour:
                diff += (cal.hour - start.hour) * 60 * 60000
            else:
                diff -= (start.hour - cal.hour) * 60 * 60000
        elif diff < 0:
            diff += 60 * 60000
        #  Compare days.
        if to.skip & DateTimeSkips.DAY == DateTimeSkips.NONE:
            if start.day < cal.day:
                diff += (cal.day - start.day) * 24 * 60 * 60000
            elif start.day != cal.day:
                if not to.skip & DateTimeSkips.DAY != DateTimeSkips.NONE:
                    if to.extra & DateTimeExtraInfo.LAST_DAY:
                        diff += (
                            (cls.days_in_month(start.year, start.month) - start.day)
                            * 24
                            * 60
                            * 60000
                        )
                    elif to.extra & DateTimeExtraInfo.LAST_DAY2:
                        diff += (
                            (cls.days_in_month(start.year, start.month) - 1 - start.day)
                            * 24
                            * 60
                            * 60000
                        )
                    else:
                        diff += (cal.day - start.day) * 24 * 60 * 60000
                else:
                    diff += (
                        (
                            cls.days_in_month(start.year, start.month)
                            - start.day
                            + cal.day
                        )
                        * 24
                        * 60
                        * 60000
                    )
        elif diff < 0:
            diff += 24 * 60 * 60000
        #  Compare months.
        if to.skip & DateTimeSkips.MONTH == DateTimeSkips.NONE:
            if start.month < cal.month:
                m = start.month
                while m != cal.month:
                    diff += cls.days_in_month(start.year, m) * 24 * 60 * 60000
                    m += 1
            else:
                m = cal.month
                while m != start.month:
                    diff -= cls.days_in_month(start.year, m) * 24 * 60 * 60000
                    m += 1
        elif diff < 0:
            diff = cls.days_in_month(start.year, start.month) * 24 * 60 * 60000 + diff
        #  Compare years.
        if to.skip & DateTimeSkips.YEAR == DateTimeSkips.NONE:
            if start.year < cal.year:
                y = start.year
                while y != cal.year:
                    for m in range(1, 13):
                        diff += cls.days_in_month(y, m) * 24 * 60 * 60000
                    y += 1
            else:
                y = cal.year
                while y != start.year:
                    for m in range(1, 13):
                        diff -= cls.days_in_month(y, m) * 24 * 60 * 60000
                    y += 1
        elif diff < 0:
            for m in range(1, 13):
                diff += cls.days_in_month(start.year, m) * 24 * 60 * 60000
        return diff

    getDifference = _deprecated_method(
        get_difference, "getDifference", "get_difference"
    )

    #
    # Get the number of days in that month.
    #
    # year
    # Year.
    # month
    # Month.
    # Number of days in month.
    #
    @classmethod
    @_canonical_api("daysInMonth", "days_in_month", "class", {}, "method")
    def days_in_month(cls, year, month):
        """Get the number of days in that month. year Year. month Month. Number of days in month."""
        return calendar.monthrange(year, month)[1]

    daysInMonth = _deprecated_method(days_in_month, "daysInMonth", "days_in_month")

    #
    # Get date time from Epoch time.
    #
    # @param unixTime
    #            Unix time.
    # Date and time.
    #
    @classmethod
    @_canonical_api(
        "fromUnixTime", "from_unix_time", "class", {"unixTime": "unix_time"}, "method"
    )
    def from_unix_time(cls, unix_time):
        """Get date time from Epoch time. Unix time. Date and time."""
        return GXDateTime(datetime.datetime(unix_time * 1000))

    fromUnixTime = _deprecated_method(from_unix_time, "fromUnixTime", "from_unix_time")

    #
    # Convert date time to Epoch time.
    #
    # @param value
    #            Date and time.
    # Returns unix time.
    #
    @classmethod
    @_canonical_api("toUnixTime", "to_unix_time", "class", {}, "method")
    def to_unix_time(cls, value):
        """Convert date time to Epoch time. Date and time. Returns unix time."""
        if isinstance(value, (datetime.datetime)):
            return value.utctimetuple()
        if isinstance(value, (GXDateTime)):
            return value.value.utctimetuple()
        return int(value.value / 1000)

    toUnixTime = _deprecated_method(to_unix_time, "toUnixTime", "to_unix_time")

    #
    # Get date time from high resolution clock time.
    #
    # highResolution:  High resolution clock time is milliseconds since 1970-01-01 00:00:00.
    # Returns Date and time.
    #
    @classmethod
    @_canonical_api(
        "fromHighResolutionTime",
        "from_high_resolution_time",
        "class",
        {"unixTime": "unix_time"},
        "method",
    )
    def from_high_resolution_time(cls, unix_time):
        """Get date time from high resolution clock time. highResolution:  High resolution clock time is milliseconds since 1970-01-01 00:00:00. Returns Date and time."""
        return GXDateTime(datetime.datetime(unix_time))

    fromHighResolutionTime = _deprecated_method(
        from_high_resolution_time, "fromHighResolutionTime", "from_high_resolution_time"
    )

    #
    # Convert date time to high resolution time.
    #
    # @param value
    #            Date and time.
    # Returns high resolution time.
    #
    @classmethod
    @_canonical_api(
        "toHighResolutionTime", "to_high_resolution_time", "class", {}, "method"
    )
    def to_high_resolution_time(cls, value):
        """Convert date time to high resolution time. Date and time. Returns high resolution time."""
        if isinstance(value, datetime.datetime):
            return value.utctimetuple() * 1000.0
        if isinstance(value, GXDateTime):
            return value.value.utctimetuple() * 1000.0
        return int(value.value)

    toHighResolutionTime = _deprecated_method(
        to_high_resolution_time, "toHighResolutionTime", "to_high_resolution_time"
    )

    #
    # Get date time as hex string.
    #
    # @param addSpace
    #           Add space between bytes.
    # @param useMeterTimeZone
    #           Date-Time values are shown using meter's time zone and it's not localized to use PC time.</param>
    # Returns date time as a hex string.
    #
    @_canonical_api(
        "toHex",
        "to_hex",
        "instance",
        {"addSpace": "add_space", "useMeterTimeZone": "use_meter_time_zone"},
        "method",
    )
    def to_hex(self, add_space, use_meter_time_zone):
        # pylint: disable=import-outside-toplevel
        """Get date time as hex string. Add space between bytes. Date-Time values are shown using meter's time zone and it's not localized to use PC time.</param> Returns date time as a hex string."""
        from .GXByteBuffer import GXByteBuffer
        from .enums import DataType
        from .internal._GXCommon import _GXCommon
        from .GXDLMSSettings import GXDLMSSettings

        buff = GXByteBuffer()
        settings = GXDLMSSettings(False, None)
        settings.UseUtc2NormalTime = use_meter_time_zone
        _GXCommon.set_data(settings, buff, DataType.OCTET_STRING, self)
        # Dont add data type or length.
        return _api_value(buff, "to_hex", "toHex")(add_space, 2)

    toHex = _deprecated_method(to_hex, "toHex", "to_hex")

    day_of_week, dayOfWeek = _migrated_attribute("dayOfWeek", "day_of_week")
