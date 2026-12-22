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
"""Synchronous COSEM server scheduling in UTC."""

import calendar
from copy import deepcopy
import datetime as dt

from .ConnectionState import ConnectionState
from .enums import DateTimeSkips as Skip, InterfaceType, ObjectType
from .enums.DateTimeExtraInfo import DateTimeExtraInfo
from .objects.enums.ScriptActionType import ScriptActionType
from .ValueEventArgs import ValueEventArgs

_EPOCH = dt.datetime(1970, 1, 1, tzinfo=dt.timezone.utc)
_FIELDS = (Skip.YEAR, Skip.MONTH, Skip.DAY, Skip.HOUR, Skip.MINUTE, Skip.SECOND)


def _compare(pattern, now, date_only=False):
    """Compare specified meter fields, ignoring deviation and fractions."""
    value = pattern.value
    day = value.day
    if pattern.extra & (DateTimeExtraInfo.LAST_DAY | DateTimeExtraInfo.LAST_DAY2):
        day = calendar.monthrange(now.year, now.month)[1]
        if pattern.extra & DateTimeExtraInfo.LAST_DAY2:
            day -= 1
    fields = _FIELDS[:3] if date_only else _FIELDS
    expected = (value.year, value.month, day, value.hour, value.minute, value.second)
    actual = (now.year, now.month, now.day, now.hour, now.minute, now.second)
    for field, a, b in zip(fields, expected, actual):
        if not pattern.skip & field and a != b:
            return 1 if a > b else -1
        if (field == Skip.DAY and not pattern.skip & Skip.DAY_OF_WEEK
                and 1 <= pattern.day_of_week <= 7 and pattern.day_of_week != now.isoweekday()):
            return 1 if pattern.day_of_week > now.isoweekday() else -1
    return 0


def _earlier(deadline, candidate):
    if deadline is None or (candidate is not None and candidate < deadline):
        return candidate
    return deadline


def _next(pattern, now):
    """Find the next matching UTC second within the datetime range."""
    try:
        current = now + dt.timedelta(seconds=1)
        value = pattern.value
        skip = pattern.skip
        while True:
            if not skip & Skip.YEAR and current.year != value.year:
                if current.year > value.year:
                    break
                current = dt.datetime(value.year, 1, 1, tzinfo=dt.timezone.utc)
            elif not skip & Skip.MONTH and current.month != value.month:
                if current.year == dt.MAXYEAR and current.month == 12:
                    return None
                current = dt.datetime(current.year + (current.month == 12),
                                      current.month % 12 + 1, 1, tzinfo=dt.timezone.utc)
            elif _compare(pattern, current, True):
                current = current.replace(hour=0, minute=0, second=0) + dt.timedelta(days=1)
            elif not skip & Skip.HOUR and value.hour != current.hour:
                current = current.replace(minute=0, second=0) + dt.timedelta(
                    hours=(value.hour - current.hour) % 24)
            elif not skip & Skip.MINUTE and value.minute != current.minute:
                current = current.replace(second=0) + dt.timedelta(
                    minutes=(value.minute - current.minute) % 60)
            elif not skip & Skip.SECOND and value.second != current.second:
                current += dt.timedelta(seconds=(value.second - current.second) % 60)
            else:
                return current
    except OverflowError:
        return None
    return None


def _invoke(server, target, index, parameter=None, action=True):
    event = ValueEventArgs(server, target, index)
    event.internal = True
    event.action = action
    args = [event]
    if action:
        event.parameters = parameter
        server.on_pre_action(args)
    else:
        event.value = parameter
        server.on_pre_write(args)
    if not event.handled and not event.error:
        if not action:
            target.set_value(server.settings, event)
            server.on_post_write(args)
        else:
            if target.object_type == ObjectType.ACTIVITY_CALENDAR and index == 1:
                for name in ("calendar_name", "season_profile", "week_profile_table",
                             "day_profile_table"):
                    setattr(target, name + "_active", deepcopy(getattr(target, name + "_passive")))
            else:
                target.invoke(server.settings, event)
            server.on_post_action(args)
    return event.error


def _script(server, table, selector, now):
    if not table:
        return
    for script in table.scripts:
        if script.id != selector:
            continue
        for item in script.actions:
            target = item.target or server.get_items().find_by_ln(
                item.object_type, item.logical_name)
            if not target:
                break
            if target.object_type == ObjectType.PUSH_SETUP and target.communication_window:
                if not any(_compare(a, now) <= 0 < _compare(b, now)
                           for a, b in target.communication_window):
                    continue
            if _invoke(server, target, item.index, item.parameter,
                       item.type_ == ScriptActionType.EXECUTE):
                break


def _day_id(server, obj, now):
    for table in server.get_items():
        if table.object_type == ObjectType.SPECIAL_DAYS_TABLE:
            for day in table.entries or ():
                if day.date and not _compare(day.date, now, True):
                    return day.day_id
    seasons = [s for s in obj.season_profile_active or () if s.start and s.start.value
               and any(not s.start.skip & field for field in _FIELDS)]
    if seasons:
        season = seasons[-1]
        for item in seasons:
            if _compare(item.start, now, True) <= 0:
                season = item
        for week in obj.week_profile_table_active or ():
            if week.name == season.week_name:
                return (week.monday, week.tuesday, week.wednesday, week.thursday,
                        week.friday, week.saturday, week.sunday)[now.weekday()]
    return None


def _calendar(server, obj, now):
    deadline = None
    if obj.time and obj.time.value and any(not obj.time.skip & f for f in _FIELDS):
        if not _compare(obj.time, now):
            _invoke(server, obj, 1)
        deadline = _next(obj.time, now)
    day_id = _day_id(server, obj, now)
    if day_id is None:
        return deadline
    for day in obj.day_profile_table_active or ():
        for entry in day.day_schedules or ():
            if not entry.start_time or not entry.start_time.value:
                continue
            deadline = _earlier(deadline, _next(entry.start_time, now))
            if day.day_id == day_id and not _compare(entry.start_time, now):
                table = server.get_items().find_by_ln(
                    ObjectType.SCRIPT_TABLE, entry.script_logical_name)
                _script(server, table, entry.script_selector, now)
    return deadline


def run(server, now):
    if not isinstance(now, dt.datetime):
        raise TypeError("now must be a datetime")
    if now.utcoffset() is None:
        raise ValueError("now must be timezone-aware")
    instant = now.astimezone(dt.timezone.utc)
    now = instant.replace(microsecond=0)
    deadline = None
    objects = server.get_items()
    # pylint: disable-next=protected-access
    executed = server._execution_times
    for obj in objects:
        if obj.object_type == ObjectType.PROFILE_GENERIC and obj.capture_period > 0:
            period = dt.timedelta(seconds=obj.capture_period)
            remainder = (now - _EPOCH) % period
            delay = period - remainder
            if delay <= dt.datetime.max.replace(tzinfo=dt.timezone.utc) - now:
                deadline = _earlier(deadline, now + delay)
            if not remainder:
                _invoke(server, obj, 2)
    for obj in objects:
        if obj.object_type == ObjectType.ACTION_SCHEDULE and obj.target:
            for when in obj.execution_time or ():
                if not when or not when.value:
                    continue
                deadline = _earlier(deadline, _next(when, now))
                if (obj not in executed or executed[obj] < now) and not _compare(when, now):
                    executed[obj] = now
                    _script(server, obj.target, obj.executed_script_selector, now)
    for obj in objects:
        if obj.object_type == ObjectType.ACTIVITY_CALENDAR:
            deadline = _earlier(deadline, _calendar(server, obj, now))
    for obj in objects:
        if obj.object_type == ObjectType.AUTO_CONNECT:
            for start, end in obj.calling_window or ():
                deadline = _earlier(deadline, _next(start, now))
                if ((obj not in executed or executed[obj] < now) and
                        _compare(start, now) <= 0 <= _compare(end, now)):
                    executed[obj] = now
                    _invoke(server, obj, 1)
    if (server.settings.connected & ConnectionState.DLMS or
            server.settings.pre_established_system_title is not None):
        interface = server.get_interface_type()
        setup = None
        if interface in (InterfaceType.HDLC, InterfaceType.HDLC_WITH_MODE_E):
            setup = server.hdlc
        elif interface == InterfaceType.WRAPPER:
            setup = server.wrapper
        if setup and setup.inactivity_timeout and server.data_received:
            expires = server.data_received.astimezone(dt.timezone.utc) + dt.timedelta(
                seconds=setup.inactivity_timeout)
            if expires <= instant:
                try:
                    # pylint: disable-next=protected-access
                    server.on_disconnected(server._last_connection_info)
                finally:
                    server.reset()
                    server.data_received = 0
            else:
                deadline = _earlier(deadline, expires)
    return deadline - instant if deadline is not None else None
