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

"""Public protocol APIs for _GXCommon; obsolete spellings remain compatible."""

from .._api_migration import _api_slot, _api_value, _canonical_api, _deprecated_method


from ..GXDLMSInsufficientDataException import GXDLMSInsufficientDataException
from datetime import datetime
from ..GXTimeZone import GXTimeZone
from ._GXDataInfo import _GXDataInfo
from ..GXByteBuffer import GXByteBuffer
from ..GXBitString import GXBitString
from ..enums import DataType
from ..enums import DateTimeSkips, DateTimeExtraInfo, ClockStatus
from ..TranslatorTags import TranslatorTags
from ..enums.TranslatorOutputType import TranslatorOutputType
from ..GXArray import GXArray
from ..GXStructure import GXStructure
from ..enums.Standard import Standard
from ..GXEnum import GXEnum
from ..GXInt8 import GXInt8
from ..GXInt16 import GXInt16
from ..GXInt32 import GXInt32
from ..GXInt64 import GXInt64
from ..GXUInt8 import GXUInt8
from ..GXUInt16 import GXUInt16
from ..GXUInt32 import GXUInt32
from ..GXUInt64 import GXUInt64
from ..GXDateTime import GXDateTime
from ..GXDate import GXDate
from ..GXTime import GXTime
from ..GXFloat32 import GXFloat32
from ..GXFloat64 import GXFloat64
from ..GXDeltaInt8 import GXDeltaInt8
from ..GXDeltaInt16 import GXDeltaInt16
from ..GXDeltaInt32 import GXDeltaInt32
from ..GXDeltaUInt8 import GXDeltaUInt8
from ..GXDeltaUInt16 import GXDeltaUInt16
from ..GXDeltaUInt32 import GXDeltaUInt32

# Delta values have their own wire tags but reuse the bounded integer codecs.
_DELTA_TYPES = {
    DataType.DELTA_INT8: (GXDeltaInt8, "get_int8", 1, True),
    DataType.DELTA_INT16: (GXDeltaInt16, "get_int16", 2, True),
    DataType.DELTA_INT32: (GXDeltaInt32, "get_int32", 4, True),
    DataType.DELTA_UINT8: (GXDeltaUInt8, "get_uint8", 1, False),
    DataType.DELTA_UINT16: (GXDeltaUInt16, "get_uint16", 2, False),
    DataType.DELTA_UINT32: (GXDeltaUInt32, "get_uint32", 4, False),
}


# pylint: disable=too-many-public-methods
class _GXCommon:
    """This class is for internal use only and is subject to changes or removal
    in future versions of the API.  Don't use it."""

    #      HDLC frame start and end character.
    HDLC_FRAME_START_END = 0x7E
    LLC_SEND_BYTES = bytearray([0xE6, 0xE6, 0x00])
    LLC_REPLY_BYTES = bytearray([0xE6, 0xE7, 0x00])
    DATA_TYPE_OFFSET = 0xFF0000
    zeroes = "00000000000000000000000000000000"

    @classmethod
    @_canonical_api("getBytes", "get_bytes", "class", {}, "method")
    def get_bytes(cls, value):
        """Convert string to byte array.
        value: String value.
        returns String as bytes."""
        if not value:
            return None
        return value.encode()

    getBytes = _deprecated_method(get_bytes, "getBytes", "get_bytes")

    #
    # Is string hex string.
    #
    # value: String value.
    # Return true, if string is hex string.
    #
    @classmethod
    @_canonical_api("isHexString", "is_hex_string", "class", {}, "method")
    def is_hex_string(cls, value):
        # pylint: disable=chained-comparison
        """Is string hex string. Return true, if string is hex string."""
        if not value:
            return False
        ch = str()
        pos = 0
        while pos != len(value):
            ch = value.charAt(pos)
            if ch != " ":
                if not (
                    (ch > 0x40 and ch < "G")
                    or (ch > 0x60 and ch < "g")
                    or (ch > "/" and ch < ":")
                ):
                    return False
            pos += 1
        return True

    isHexString = _deprecated_method(is_hex_string, "isHexString", "is_hex_string")

    #
    # Get object count.  If first byte is 0x80 or higger it will tell
    #      bytes
    # count.
    # data received data.
    # Object count.
    #
    @classmethod
    @_canonical_api("getObjectCount", "get_object_count", "class", {}, "method")
    def get_object_count(cls, data):
        """Get object count.  If first byte is 0x80 or higger it will tell bytes count. data received data. Object count."""
        cnt = _api_value(data, "get_uint8", "getUInt8")()
        if cnt > 0x80:
            if cnt == 0x81:
                cnt = _api_value(data, "get_uint8", "getUInt8")()
            elif cnt == 0x82:
                cnt = _api_value(data, "get_uint16", "getUInt16")()
            elif cnt == 0x84:
                cnt = int(_api_value(data, "get_uint32", "getUInt32")())
            else:
                raise ValueError("Invalid count.")
        return cnt

    getObjectCount = _deprecated_method(
        get_object_count, "getObjectCount", "get_object_count"
    )

    #
    # Return how many bytes object count takes.
    #
    # count
    # Value
    # Value size in bytes.
    #
    @classmethod
    @_canonical_api(
        "getObjectCountSizeInBytes",
        "get_object_count_size_in_bytes",
        "class",
        {},
        "method",
    )
    def get_object_count_size_in_bytes(cls, count):
        """Return how many bytes object count takes. count Value Value size in bytes."""
        if count < 0x80:
            ret = 1
        elif count < 0x100:
            ret = 2
        elif count < 0x10000:
            ret = 3
        else:
            ret = 5
        return ret

    getObjectCountSizeInBytes = _deprecated_method(
        get_object_count_size_in_bytes,
        "getObjectCountSizeInBytes",
        "get_object_count_size_in_bytes",
    )

    #
    # Add string to byte buffer.
    #
    # value
    # String to add.
    # bb
    # Byte buffer where string is added.
    #
    @classmethod
    @_canonical_api("addString", "add_string", "class", {}, "method")
    def add_string(cls, value, bb):
        """Add string to byte buffer. value String to add. bb Byte buffer where string is added."""
        _api_value(bb, "set_uint8", "setUInt8")(DataType.OCTET_STRING)
        if not value:
            _GXCommon.set_object_count(0, bb)
        else:
            _GXCommon.set_object_count(len(value), bb)
            bb.set(value.encode())

    addString = _deprecated_method(add_string, "addString", "add_string")

    #
    # Set item count.
    # count
    # buff
    #
    @classmethod
    @_canonical_api("setObjectCount", "set_object_count", "class", {}, "method")
    def set_object_count(cls, count, buff):
        """Set item count. count buff"""
        if count < 0x80:
            _api_value(buff, "set_uint8", "setUInt8")(count)
            ret = 1
        elif count < 0x100:
            _api_value(buff, "set_uint8", "setUInt8")(0x81)
            _api_value(buff, "set_uint8", "setUInt8")(count)
            ret = 2
        elif count < 0x10000:
            _api_value(buff, "set_uint8", "setUInt8")(0x82)
            _api_value(buff, "set_uint16", "setUInt16")(count)
            ret = 3
        else:
            _api_value(buff, "set_uint8", "setUInt8")(0x84)
            _api_value(buff, "set_uint32", "setUInt32")(count)
            ret = 5
        return ret

    setObjectCount = _deprecated_method(
        set_object_count, "setObjectCount", "set_object_count"
    )

    #
    # Reserved for internal use.
    #
    @classmethod
    @_canonical_api("toBitString", "to_bit_string", "class", {}, "method")
    def to_bit_string(cls, value, count):
        """Reserved for internal use."""
        count2 = count
        sb = ""
        if count2 > 0:
            count2 = min(count2, 8)
            pos = 7
            while pos != 8 - count2 - 1:
                if (value & (1 << pos)) != 0:
                    sb += "1"
                else:
                    sb += "0"
                pos -= 1
        return sb

    toBitString = _deprecated_method(to_bit_string, "toBitString", "to_bit_string")

    @classmethod
    @_canonical_api("changeType", "change_type", "class", {}, "method")
    def change_type(cls, settings, value, type_):
        # pylint: disable=import-outside-toplevel
        """Execute the change type operation using the supplied protocol state."""
        if value is None:
            ret = None
        elif type_ == DataType.NONE:
            ret = GXByteBuffer.hex(value, True)
        elif type_ in (DataType.STRING, DataType.OCTET_STRING) and not value:
            ret = ""
        elif type_ == DataType.OCTET_STRING:
            ret = GXByteBuffer(value)
        elif type_ == DataType.STRING and not GXByteBuffer.is_ascii_string(value):
            ret = GXByteBuffer(value)
        elif type_ == DataType.DATETIME and not value:
            ret = GXDateTime(None)
        elif type_ == DataType.DATE and not value:
            ret = GXDate(None)
        elif type_ == DataType.TIME and not value:
            ret = GXTime(None)
        else:
            info = _GXDataInfo()
            info.type_ = type_
            buff = GXByteBuffer(value)
            ret = _GXCommon.get_data(settings, buff, info)
            if not info.complete:
                raise GXDLMSInsufficientDataException(
                    _GXCommon.get_object_count(buff), buff.available()
                )
            if type_ == DataType.OCTET_STRING and isinstance(ret, bytes):
                ret = GXByteBuffer.hex(ret)
        return ret

    changeType = _deprecated_method(change_type, "changeType", "change_type")

    #
    # Get data from DLMS frame.
    #
    # data
    # received data.
    # info
    # Data info.
    # Received data.
    #
    @classmethod
    @_canonical_api("getData", "get_data", "class", {}, "method")
    def get_data(cls, settings, data, info):
        """Get data from DLMS frame. data received data. info Data info. Received data."""
        value = None
        startIndex = data.position
        if data.position == len(data):
            info.complete = False
            return None
        info.complete = True
        knownType = info.type_ != DataType.NONE
        #  Get data type if it is unknown.
        if not knownType:
            info.type_ = _api_value(data, "get_uint8", "getUInt8")()
        if info.type_ == DataType.NONE:
            if info.xml:
                _api_value(info.xml, "append_line", "appendLine")(
                    "<"
                    + _api_value(info.xml, "get_data_type", "getDataType")(info.type_)
                    + " />"
                )
            return value
        if data.position == len(data):
            info.complete = False
            return None
        if info.type_ in (DataType.ARRAY, DataType.STRUCTURE):
            value = cls.get_array(settings, data, info, startIndex)
        elif info.type_ in _DELTA_TYPES:
            wrapper, reader, _, _ = _DELTA_TYPES[info.type_]
            value = getattr(cls, reader)(data, info)
            if info.complete:
                value = wrapper(value)
        elif info.type_ == DataType.BOOLEAN:
            value = cls.get_boolean(data, info)
        elif info.type_ == DataType.BITSTRING:
            value = cls.get_bit_string(data, info)
        elif info.type_ == DataType.INT32:
            value = cls.get_int32(data, info)
        elif info.type_ == DataType.UINT32:
            value = cls.get_uint32(data, info)
        elif info.type_ == DataType.STRING:
            value = cls.get_string(data, info, knownType)
        elif info.type_ == DataType.STRING_UTF8:
            value = cls.get_utf_string(data, info, knownType)
        elif info.type_ == DataType.OCTET_STRING:
            value = cls.get_octet_string(settings, data, info, knownType)
        elif info.type_ == DataType.BCD:
            value = cls.get_bcd(data, info)
        elif info.type_ == DataType.INT8:
            value = cls.get_int8(data, info)
        elif info.type_ == DataType.INT16:
            value = cls.get_int16(data, info)
        elif info.type_ == DataType.UINT8:
            value = cls.get_uint8(data, info)
        elif info.type_ == DataType.UINT16:
            value = cls.get_uint16(data, info)
        elif info.type_ == DataType.COMPACT_ARRAY:
            value = cls.get_compact_array(settings, data, info)
        elif info.type_ == DataType.INT64:
            value = cls.get_int64(data, info)
        elif info.type_ == DataType.UINT64:
            value = cls.get_uint64(data, info)
        elif info.type_ == DataType.ENUM:
            value = cls.get_enum(data, info)
        elif info.type_ == DataType.FLOAT32:
            value = cls.get_float(settings, data, info)
        elif info.type_ == DataType.FLOAT64:
            value = cls.get_double(settings, data, info)
        elif info.type_ == DataType.DATETIME:
            value = cls.get_date_time(settings, data, info)
        elif info.type_ == DataType.DATE:
            value = cls.get_date(data, info)
        elif info.type_ == DataType.TIME:
            value = cls.get_time(data, info)
        else:
            raise ValueError("Invalid data type.")
        return value

    getData = _deprecated_method(get_data, "getData", "get_data")

    #
    # Convert value to hex string.
    # value value to convert.
    # desimals Amount of decimals.
    # @return
    #
    @classmethod
    @_canonical_api("integerToHex", "integer_to_hex", "class", {}, "method")
    def integer_to_hex(cls, value, desimals):
        """Convert value to hex string. value value to convert. desimals Amount of decimals."""
        if desimals:
            nbits = desimals * 4
            str_ = hex((value + (1 << nbits)) % (1 << nbits))[2:].upper()
        else:
            str_ = hex(value)[2:].upper()
        if not desimals or desimals == len(str_):
            return str_
        return _GXCommon.zeroes[0 : desimals - len(str_)] + str_.upper()

    integerToHex = _deprecated_method(integer_to_hex, "integerToHex", "integer_to_hex")

    #
    # Convert value to hex string.
    # value value to convert.
    # desimals Amount of decimals.
    # @return
    #
    @classmethod
    @_canonical_api("integerString", "integer_string", "class", {}, "method")
    def integer_string(cls, value, desimals):
        """Convert value to hex string. value value to convert. desimals Amount of decimals."""
        str_ = str(value)
        if desimals == 0 or len(_GXCommon.zeroes) == len(str_):
            return str_
        return _GXCommon.zeroes[0 : desimals - len(str_)] + str_

    integerString = _deprecated_method(
        integer_string, "integerString", "integer_string"
    )

    #
    # Get array from DLMS data.
    #
    # buff
    # Received DLMS data.
    # info
    # Data info.
    # index
    # starting index.
    # Object array.
    #
    @classmethod
    @_canonical_api("getArray", "get_array", "class", {}, "method")
    def get_array(cls, settings, buff, info, index):
        """Get array from DLMS data. buff Received DLMS data. info Data info. index starting index. Object array."""
        value = None
        if info.count == 0:
            info.count = _GXCommon.get_object_count(buff)
        if info.xml:
            _api_value(info.xml, "append_start_tag", "appendStartTag")(
                _api_value(info.xml, "get_data_type", "getDataType")(info.type_),
                "Qty",
                _api_value(info.xml, "integer_to_hex", "integerToHex")(info.count, 2),
            )
        size = len(buff) - buff.position
        if info.count != 0 and size < 1:
            info.complete = False
            return None
        startIndex = index
        if info.type_ == DataType.ARRAY:
            value = GXArray()
        else:
            value = GXStructure()
        #  Position where last row was found.  Cache uses this info.
        pos = info.index
        while pos != info.count:
            info2 = _GXDataInfo()
            info2.xml = info.xml
            tmp = cls.get_data(settings, buff, info2)
            if not info2.complete:
                buff.position = startIndex
                info.complete = False
                break
            if info2.count == info2.index:
                startIndex = buff.position
                value.append(tmp)
            pos += 1
        if info.xml:
            _api_value(info.xml, "append_end_tag", "appendEndTag")(
                _api_value(info.xml, "get_data_type", "getDataType")(info.type_)
            )
        info.index = pos
        return value

    getArray = _deprecated_method(get_array, "getArray", "get_array")

    #
    # Get time from DLMS data.
    #
    # buff
    # Received DLMS data.
    # info
    # Data info.
    # Parsed time.
    #
    @classmethod
    @_canonical_api("getTime", "get_time", "class", {}, "method")
    def get_time(cls, buff, info):
        # pylint: disable=broad-except
        """Get time from DLMS data. buff Received DLMS data. info Data info. Parsed time."""
        value = None
        if len(buff) - buff.position < 4:
            #  If there is not enough data available.
            info.complete = False
            return None
        str_ = None
        if info.xml:
            str_ = _api_value(buff, "to_hex", "toHex")(False, buff.position, 4)
        try:
            value = GXTime(None)
            #  Get time.
            hour = _api_value(buff, "get_uint8", "getUInt8")()
            if hour == 0xFF:
                hour = 0
                value.skip |= DateTimeSkips.HOUR
            minute = _api_value(buff, "get_uint8", "getUInt8")()
            if minute == 0xFF:
                minute = 0
                value.skip |= DateTimeSkips.MINUTE
            second = _api_value(buff, "get_uint8", "getUInt8")()
            if second == 0xFF:
                second = 0
                value.skip |= DateTimeSkips.SECOND
            ms = _api_value(buff, "get_uint8", "getUInt8")()
            if ms != 0xFF:
                ms *= 10
            else:
                ms = 0
                value.skip |= DateTimeSkips.MILLISECOND
            value.value = datetime(1900, 1, 1, hour, minute, second, ms)
        except Exception as ex:
            if info.xml is None:
                raise ex
        if info.xml:
            if value:
                _api_value(info.xml, "append_comment", "appendComment")(str(value))
            _api_value(info.xml, "append_line", "appendLine")(
                _api_value(info.xml, "get_data_type", "getDataType")(info.type_),
                None,
                str_,
            )
        return value

    getTime = _deprecated_method(get_time, "getTime", "get_time")

    #
    # Get date from DLMS data.
    #
    # buff
    # Received DLMS data.
    # info
    # Data info.
    # Parsed date.
    #
    @classmethod
    @_canonical_api("getDate", "get_date", "class", {}, "method")
    def get_date(cls, buff, info):
        # pylint: disable=broad-except
        """Get date from DLMS data. buff Received DLMS data. info Data info. Parsed date."""
        value = None
        if len(buff) - buff.position < 5:
            #  If there is not enough data available.
            info.complete = False
            return None
        str_ = None
        if info.xml:
            str_ = _api_value(buff, "to_hex", "toHex")(False, buff.position, 5)
        try:
            dt = GXDate()
            #  Get year.
            year = _api_value(buff, "get_uint16", "getUInt16")()
            if year < 1900 or year == 0xFFFF:
                dt.skip |= DateTimeSkips.YEAR
                year = 2000
            #  Get month
            month = _api_value(buff, "get_uint8", "getUInt8")()
            if month == 0xFE:
                dt.extra |= DateTimeExtraInfo.DST_BEGIN
                month = 1
            elif month == 0xFD:
                dt.extra |= DateTimeExtraInfo.DST_END
                month = 1
            else:
                if month < 1 or month > 12:
                    dt.skip |= DateTimeSkips.MONTH
                    month = 1
            #  Get day
            day = _api_value(buff, "get_uint8", "getUInt8")()
            if day == 0xFE:
                dt.extra |= DateTimeExtraInfo.LAST_DAY
                day = 1
            elif day == 0xFD:
                dt.extra |= DateTimeExtraInfo.LAST_DAY2
                day = 1
            else:
                if day < 1 or day > 31:
                    dt.skip |= DateTimeSkips.DAY
                    day = 1
            dt.value = datetime(year, month, day, 0, 0, 0, 0)
            value = dt
            #  Skip week day
            if _api_value(buff, "get_uint8", "getUInt8")() == 0xFF:
                dt.skip |= DateTimeSkips.DAY_OF_WEEK
        except Exception as ex:
            if info.xml is None:
                raise ex
        if info.xml:
            if value:
                _api_value(info.xml, "append_comment", "appendComment")(str(value))
            _api_value(info.xml, "append_line", "appendLine")(
                _api_value(info.xml, "get_data_type", "getDataType")(info.type_),
                None,
                str_,
            )
        return value

    getDate = _deprecated_method(get_date, "getDate", "get_date")

    #
    # Get date and time from DLMS data.
    #
    # buff
    # Received DLMS data.
    # info
    # Data info.
    # Parsed date and time.
    #
    @classmethod
    @_canonical_api("getDateTime", "get_date_time", "class", {}, "method")
    def get_date_time(cls, settings, buff, info):
        # pylint: disable=too-many-locals, broad-except
        """Get date and time from DLMS data. buff Received DLMS data. info Data info. Parsed date and time."""
        value = None
        skip = DateTimeSkips.NONE
        #  If there is not enough data available.
        if len(buff) - buff.position < 12:
            info.complete = False
            return None
        str_ = None
        if info.xml:
            str_ = _api_value(buff, "to_hex", "toHex")(False, buff.position, 12)
        dt = GXDateTime()
        try:
            #  Get year.
            year = _api_value(buff, "get_uint16", "getUInt16")()
            #  Get month
            month = _api_value(buff, "get_uint8", "getUInt8")()
            #  Get day
            day = _api_value(buff, "get_uint8", "getUInt8")()
            #  Skip week day
            dayOfWeek = _api_value(buff, "get_uint8", "getUInt8")()
            if dayOfWeek == 0xFF:
                skip |= DateTimeSkips.DAY_OF_WEEK
            else:
                _api_slot(dt, "day_of_week", "dayOfWeek").value = dayOfWeek
            #  Get time.
            hour = _api_value(buff, "get_uint8", "getUInt8")()
            minute = _api_value(buff, "get_uint8", "getUInt8")()
            second = _api_value(buff, "get_uint8", "getUInt8")()
            ms = _api_value(buff, "get_uint8", "getUInt8")() & 0xFF
            if ms != 0xFF:
                ms *= 10
            else:
                ms = -1
            deviation = _api_value(buff, "get_int16", "getInt16")()
            if deviation == -32768:
                deviation = 0x8000
                skip |= DateTimeSkips.DEVITATION
            status = _api_value(buff, "get_uint8", "getUInt8")()
            dt.status = status
            if year < 1900 or year == 0xFFFF:
                skip |= DateTimeSkips.YEAR
                year = 2000
            if month == 0xFE:
                dt.extra |= DateTimeExtraInfo.DST_BEGIN
                month = 1
            elif month == 0xFD:
                dt.extra |= DateTimeExtraInfo.DST_END
                month = 1
            else:
                if month < 1 or month > 12:
                    skip |= DateTimeSkips.MONTH
                    month = 1

            if day == 0xFE:
                dt.extra |= DateTimeExtraInfo.LAST_DAY
                day = 1
            elif day == 0xFD:
                dt.extra |= DateTimeExtraInfo.LAST_DAY2
                day = 1
            else:
                if day == -1 or day == 0 or day > 31:
                    skip |= DateTimeSkips.DAY
                    day = 1

            if hour < 0 or hour > 24:
                skip |= DateTimeSkips.HOUR
                hour = 0
            if minute < 0 or minute > 60:
                skip |= DateTimeSkips.MINUTE
                minute = 0
            if second < 0 or second > 60:
                skip |= DateTimeSkips.SECOND
                second = 0
            #  If ms is Zero it's skipped.
            if ms < 0 or ms > 1000:
                skip |= DateTimeSkips.MILLISECOND
                ms = 0
            tz = None
            if deviation != 0x8000:
                if _api_value(settings, "use_utc2_normal_time", "useUtc2NormalTime"):
                    tz = deviation
                else:
                    tz = -deviation
            if tz is None:
                dt.value = datetime(year, month, day, hour, minute, second, ms * 1000)
            else:
                dt.value = datetime(
                    year,
                    month,
                    day,
                    hour,
                    minute,
                    second,
                    ms * 1000,
                    tzinfo=GXTimeZone(tz),
                )
            dt.skip = skip
            value = dt
        except Exception as ex:
            if info.xml is None:
                raise ex
        if info.xml:
            if dt.skip & DateTimeSkips.YEAR == 0 and value:
                _api_value(info.xml, "append_comment", "appendComment")(str(value))
            _api_value(info.xml, "append_line", "appendLine")(
                _api_value(info.xml, "get_data_type", "getDataType")(info.type_),
                None,
                str_,
            )
        return value

    getDateTime = _deprecated_method(get_date_time, "getDateTime", "get_date_time")

    #
    # Get double value from DLMS data.
    #
    # buff
    # Received DLMS data.
    # info
    # Data info.
    # Parsed double value.
    #
    @classmethod
    @_canonical_api("getDouble", "get_double", "class", {}, "method")
    def get_double(cls, settings, buff, info):
        """Get double value from DLMS data. buff Received DLMS data. info Data info. Parsed double value."""
        value = None
        #  If there is not enough data available.
        if len(buff) - buff.position < 8:
            info.complete = False
            return None
        value = _api_value(buff, "get_double", "getDouble")()
        if info.xml:
            if info.xml.comments:
                _api_value(info.xml, "append_comment", "appendComment")(
                    f"{value}".rstrip("0").rstrip(".")
                )
            tmp = GXByteBuffer()
            cls.set_data(settings, tmp, DataType.FLOAT64, value)
            _api_value(info.xml, "append_line", "appendLine")(
                _api_value(info.xml, "get_data_type", "getDataType")(info.type_),
                None,
                _api_value(tmp, "to_hex", "toHex")(False, 1, len(tmp) - 1),
            )
        return GXFloat64(value)

    getDouble = _deprecated_method(get_double, "getDouble", "get_double")

    #
    # Get float value from DLMS data.
    #
    # buff
    # Received DLMS data.
    # info
    # Data info.
    # Parsed float value.
    #
    @classmethod
    @_canonical_api("getFloat", "get_float", "class", {}, "method")
    def get_float(cls, settings, buff, info):
        """Get float value from DLMS data. buff Received DLMS data. info Data info. Parsed float value."""
        value = None
        #  If there is not enough data available.
        if len(buff) - buff.position < 4:
            info.complete = False
            return None
        value = _api_value(buff, "get_float", "getFloat")()
        if info.xml:
            if info.xml.comments:
                _api_value(info.xml, "append_comment", "appendComment")(
                    f"{value}".rstrip("0").rstrip(".")
                )
            tmp = GXByteBuffer()
            cls.set_data(settings, tmp, DataType.FLOAT32, value)
            _api_value(info.xml, "append_line", "appendLine")(
                _api_value(info.xml, "get_data_type", "getDataType")(info.type_),
                None,
                _api_value(tmp, "to_hex", "toHex")(False, 1, len(tmp) - 1),
            )
        return GXFloat32(value)

    getFloat = _deprecated_method(get_float, "getFloat", "get_float")

    #
    # Get enumeration value from DLMS data.
    #
    # buff
    # Received DLMS data.
    # info
    # Data info.
    # parsed enumeration value.
    #
    @classmethod
    @_canonical_api("getEnum", "get_enum", "class", {}, "method")
    def get_enum(cls, buff, info):
        """Get enumeration value from DLMS data. buff Received DLMS data. info Data info. parsed enumeration value."""
        value = None
        #  If there is not enough data available.
        if len(buff) - buff.position < 1:
            info.complete = False
            return None
        value = _api_value(buff, "get_uint8", "getUInt8")()
        if info.xml:
            _api_value(info.xml, "append_line", "appendLine")(
                _api_value(info.xml, "get_data_type", "getDataType")(info.type_),
                None,
                _api_value(info.xml, "integer_to_hex", "integerToHex")(value, 2),
            )
        return GXEnum(value)

    getEnum = _deprecated_method(get_enum, "getEnum", "get_enum")

    #
    # Get UInt64 value from DLMS data.
    #
    # buff
    # Received DLMS data.
    # info
    # Data info.
    # parsed UInt64 value.
    #
    @classmethod
    @_canonical_api("getUInt64", "get_uint64", "class", {}, "method")
    def get_uint64(cls, buff, info):
        """Get UInt64 value from DLMS data. buff Received DLMS data. info Data info. parsed UInt64 value."""
        value = None
        #  If there is not enough data available.
        if len(buff) - buff.position < 8:
            info.complete = False
            return None
        value = _api_value(buff, "get_uint64", "getUInt64")()
        if info.xml:
            _api_value(info.xml, "append_line", "appendLine")(
                _api_value(info.xml, "get_data_type", "getDataType")(info.type_),
                None,
                _api_value(info.xml, "integer_to_hex", "integerToHex")(value, 16),
            )
        return GXUInt64(value)

    getUInt64 = _deprecated_method(get_uint64, "getUInt64", "get_uint64")

    #
    # Get Int64 value from DLMS data.
    #
    # buff
    # Received DLMS data.
    # info
    # Data info.
    # parsed Int64 value.
    #
    @classmethod
    @_canonical_api("getInt64", "get_int64", "class", {}, "method")
    def get_int64(cls, buff, info):
        """Get Int64 value from DLMS data. buff Received DLMS data. info Data info. parsed Int64 value."""
        value = None
        #  If there is not enough data available.
        if len(buff) - buff.position < 8:
            info.complete = False
            return None
        value = _api_value(buff, "get_int64", "getInt64")()
        if info.xml:
            _api_value(info.xml, "append_line", "appendLine")(
                _api_value(info.xml, "get_data_type", "getDataType")(info.type_),
                None,
                _api_value(info.xml, "integer_to_hex", "integerToHex")(value, 16),
            )
        return value

    getInt64 = _deprecated_method(get_int64, "getInt64", "get_int64")

    #
    # Get UInt16 value from DLMS data.
    #
    # buff
    # Received DLMS data.
    # info
    # Data info.
    # parsed UInt16 value.
    #
    @classmethod
    @_canonical_api("getUInt16", "get_uint16", "class", {}, "method")
    def get_uint16(cls, buff, info):
        """Get UInt16 value from DLMS data. buff Received DLMS data. info Data info. parsed UInt16 value."""
        value = None
        #  If there is not enough data available.
        if len(buff) - buff.position < 2:
            info.complete = False
            return None
        value = _api_value(buff, "get_uint16", "getUInt16")()
        if info.xml:
            _api_value(info.xml, "append_line", "appendLine")(
                _api_value(info.xml, "get_data_type", "getDataType")(info.type_),
                None,
                _api_value(info.xml, "integer_to_hex", "integerToHex")(value, 4),
            )
        return GXUInt16(value)

    getUInt16 = _deprecated_method(get_uint16, "getUInt16", "get_uint16")

    # pylint: disable=too-many-arguments
    @classmethod
    @_canonical_api(
        "getCompactArrayItem", "get_compact_array_item", "class", {}, "method"
    )
    def get_compact_array_item(cls, settings, buff, dt, list_, len_):
        """Return the current compact array item value."""
        if isinstance(dt, list):
            tmp2 = []
            for it in dt:
                if isinstance(it, DataType):
                    cls.get_compact_array_item(settings, buff, it, tmp2, 1)
                else:
                    cls.get_compact_array_item(settings, buff, it, tmp2, 1)
            list_.append(tmp2)
            return

        tmp = _GXDataInfo()
        tmp.type_ = dt
        start = buff.position
        if dt == DataType.STRING:
            while buff.position - start < len_:
                tmp.clear()
                tmp.type = dt
                list_.append(cls.get_string(buff, tmp, False))
                if not tmp.complete:
                    break
        elif dt == DataType.OCTET_STRING:
            while buff.position - start < len_:
                tmp.clear()
                tmp.type = dt
                list_.append(cls.get_octet_string(settings, buff, tmp, False))
                if not tmp.complete:
                    break
        else:
            while buff.position - start < len_:
                tmp.clear()
                tmp.type_ = dt
                list_.append(cls.get_data(settings, buff, tmp))
                if not tmp.complete:
                    break

    getCompactArrayItem = _deprecated_method(
        get_compact_array_item, "getCompactArrayItem", "get_compact_array_item"
    )

    @classmethod
    @_canonical_api("getDataTypes", "get_data_types", "class", {}, "method")
    def get_data_types(cls, buff, cols, len_):
        """Return the current data types value."""
        dt = None
        pos = 0
        while pos != len_:
            dt = _api_value(buff, "get_uint8", "getUInt8")()
            if dt == DataType.ARRAY:
                cnt = _api_value(buff, "get_uint16", "getUInt16")()
                tmp = []
                tmp2 = []
                cls.get_data_types(buff, tmp, 1)
                i = 0
                while i != cnt:
                    tmp2.append(tmp)
                    i += 1
                cols.append(tmp2)
            elif dt == DataType.STRUCTURE:
                tmp = []
                cls.get_data_types(
                    buff, tmp, _api_value(buff, "get_uint8", "getUInt8")()
                )
                cols.append(tmp)
            else:
                cols.append(dt)
            pos += 1

    getDataTypes = _deprecated_method(get_data_types, "getDataTypes", "get_data_types")

    @classmethod
    @_canonical_api(
        "appendDataTypeAsXml", "append_data_type_as_xml", "class", {}, "method"
    )
    def append_data_type_as_xml(cls, cols, info):
        """Execute the append data type as xml operation using the supplied protocol state."""
        for it in cols:
            if isinstance(it, (DataType,)):
                _api_value(info.xml, "append_empty_tag", "appendEmptyTag")(
                    _api_value(info.xml, "get_data_type", "getDataType")(it)
                )
            elif isinstance(it, GXStructure):
                _api_value(info.xml, "append_start_tag", "appendStartTag")(
                    cls.DATA_TYPE_OFFSET + DataType.STRUCTURE, None, None
                )
                cls.append_data_type_as_xml(it, info)
                _api_value(info.xml, "append_end_tag", "appendEndTag")(
                    cls.DATA_TYPE_OFFSET + DataType.STRUCTURE
                )
            elif isinstance(it, GXArray):
                _api_value(info.xml, "append_start_tag", "appendStartTag")(
                    cls.DATA_TYPE_OFFSET + DataType.ARRAY, None, None
                )
                cls.append_data_type_as_xml(it, info)
                _api_value(info.xml, "append_end_tag", "appendEndTag")(
                    cls.DATA_TYPE_OFFSET + DataType.ARRAY
                )

    appendDataTypeAsXml = _deprecated_method(
        append_data_type_as_xml, "appendDataTypeAsXml", "append_data_type_as_xml"
    )

    #
    # Get compact array value from DLMS data.
    #
    # buff
    # Received DLMS data.
    # info
    # Data info.
    # parsed UInt16 value.
    #
    @classmethod
    @_canonical_api("getCompactArray", "get_compact_array", "class", {}, "method")
    def get_compact_array(cls, settings, buff, info):
        """Decode bounded nested compact arrays and preserve their XML descriptor."""
        from ._GXCompactArray import decode_compact_array

        return decode_compact_array(settings, buff, info)

    getCompactArray = _deprecated_method(
        get_compact_array, "getCompactArray", "get_compact_array"
    )

    #
    # Get UInt8 value from DLMS data.
    #
    # buff
    # Received DLMS data.
    # info
    # Data info.
    # parsed UInt8 value.
    #
    @classmethod
    @_canonical_api("getUInt8", "get_uint8", "class", {}, "method")
    def get_uint8(cls, buff, info):
        """Get UInt8 value from DLMS data. buff Received DLMS data. info Data info. parsed UInt8 value."""
        value = None
        #  If there is not enough data available.
        if len(buff) - buff.position < 1:
            info.complete = False
            return None
        value = _api_value(buff, "get_uint8", "getUInt8")() & 0xFF
        if info.xml:
            _api_value(info.xml, "append_line", "appendLine")(
                _api_value(info.xml, "get_data_type", "getDataType")(info.type_),
                None,
                _api_value(info.xml, "integer_to_hex", "integerToHex")(value, 2),
            )
        return GXUInt8(value)

    getUInt8 = _deprecated_method(get_uint8, "getUInt8", "get_uint8")

    #
    # Get Int16 value from DLMS data.
    #
    # buff
    # Received DLMS data.
    # info
    # Data info.
    # parsed Int16 value.
    #
    @classmethod
    @_canonical_api("getInt16", "get_int16", "class", {}, "method")
    def get_int16(cls, buff, info):
        """Get Int16 value from DLMS data. buff Received DLMS data. info Data info. parsed Int16 value."""
        value = None
        #  If there is not enough data available.
        if len(buff) - buff.position < 2:
            info.complete = False
            return None
        value = int(_api_value(buff, "get_int16", "getInt16")())
        if info.xml:
            _api_value(info.xml, "append_line", "appendLine")(
                _api_value(info.xml, "get_data_type", "getDataType")(info.type_),
                None,
                _api_value(info.xml, "integer_to_hex", "integerToHex")(value, 4),
            )
        return value

    getInt16 = _deprecated_method(get_int16, "getInt16", "get_int16")

    #
    # Get Int8 value from DLMS data.
    #
    # buff
    # Received DLMS data.
    # info
    # Data info.
    # parsed Int8 value.
    #
    @classmethod
    @_canonical_api("getInt8", "get_int8", "class", {}, "method")
    def get_int8(cls, buff, info):
        """Get Int8 value from DLMS data. buff Received DLMS data. info Data info. parsed Int8 value."""
        value = None
        #  If there is not enough data available.
        if len(buff) - buff.position < 1:
            info.complete = False
            return None
        value = int(_api_value(buff, "get_int8", "getInt8")())
        if info.xml:
            _api_value(info.xml, "append_line", "appendLine")(
                _api_value(info.xml, "get_data_type", "getDataType")(info.type_),
                None,
                _api_value(info.xml, "integer_to_hex", "integerToHex")(value, 2),
            )
        return GXInt8(value)

    getInt8 = _deprecated_method(get_int8, "getInt8", "get_int8")

    #
    # Get BCD value from DLMS data.
    #
    # buff: Received DLMS data.
    # info: Data info.
    # Returns parsed BCD value.
    #
    @classmethod
    @_canonical_api("getBcd", "get_bcd", "class", {}, "method")
    def get_bcd(cls, buff, info):
        #  If there is not enough data available.
        """Get BCD value from DLMS data. buff: Received DLMS data. info: Data info. Returns parsed BCD value."""
        if len(buff) - buff.position < 1:
            info.complete = False
            return None
        value = _api_value(buff, "get_uint8", "getUInt8")()
        if info.xml:
            _api_value(info.xml, "append_line", "appendLine")(
                _api_value(info.xml, "get_data_type", "getDataType")(info.type_),
                None,
                _api_value(info.xml, "integer_to_hex", "integerToHex")(value, 2),
            )
        return value

    getBcd = _deprecated_method(get_bcd, "getBcd", "get_bcd")

    #
    # Get UTF string value from DLMS data.
    #
    # buff
    # Received DLMS data.
    # info
    # Data info.
    # parsed UTF string value.
    #
    @classmethod
    @_canonical_api(
        "getUtfString", "get_utf_string", "class", {"knownType": "known_type"}, "method"
    )
    def get_utf_string(cls, buff, info, known_type):
        """Decode the length-delimited UTF-8 bytes and advance the input buffer.

        Incomplete values leave ``info.complete`` false. Invalid UTF-8 raises
        UnicodeDecodeError instead of silently turning text into hex.
        """
        if known_type:
            len_ = len(buff)
        else:
            len_ = _GXCommon.get_object_count(buff)
            #  If there is not enough data available.
            if len(buff) - buff.position < len_:
                info.complete = False
                return None
        if len_ > 0:
            value = bytes(buff.sub_array(buff.position, len_)).decode("utf-8")
            buff.position += len_
        else:
            value = ""
        if info.xml:
            if _api_value(info.xml, "show_string_as_hex", "showStringAsHex"):
                _api_value(info.xml, "append_line", "appendLine")(
                    _api_value(info.xml, "get_data_type", "getDataType")(info.type_),
                    None,
                    _api_value(buff, "to_hex", "toHex")(
                        False, buff.position - len_, len_
                    ),
                )
            else:
                _api_value(info.xml, "append_line", "appendLine")(
                    _api_value(info.xml, "get_data_type", "getDataType")(info.type_),
                    None,
                    value,
                )
        return value

    getUtfString = _deprecated_method(get_utf_string, "getUtfString", "get_utf_string")

    #
    # Get octet string value from DLMS data.
    #
    # buff
    # Received DLMS data.
    # info
    # Data info.
    # parsed octet string value.
    #
    @classmethod
    @_canonical_api(
        "getOctetString",
        "get_octet_string",
        "class",
        {"knownType": "known_type"},
        "method",
    )
    def get_octet_string(cls, settings, buff, info, known_type):
        # pylint: disable=too-many-nested-blocks,broad-except
        """Get octet string value from DLMS data. buff Received DLMS data. info Data info. parsed octet string value."""
        value = None
        if known_type:
            len_ = len(buff)
        else:
            len_ = _GXCommon.get_object_count(buff)
            #  If there is not enough data available.
            if len(buff) - buff.position < len_:
                info.complete = False
                return None
        tmp = bytearray(len_)
        buff.get(tmp)
        value = tmp
        if info.xml:
            if info.xml.comments and tmp:
                #  This might be a logical name.
                if len(tmp) == 6 and tmp[5] == 255:
                    _api_value(info.xml, "append_comment", "appendComment")(
                        cls.to_logical_name(tmp)
                    )
                else:
                    isString = True
                    #  Try to move octect string to DateTime, Date or time.
                    if len(tmp) == 12 or len(tmp) == 5 or len(tmp) == 4:
                        try:
                            type_ = None
                            if len(tmp) == 12:
                                type_ = DataType.DATETIME
                            elif len(tmp) == 5:
                                type_ = DataType.DATE
                            else:
                                type_ = DataType.TIME
                            dt = _GXCommon.change_type(settings, tmp, type_)
                            year = dt.value.year
                            if 1970 < year < 2100:
                                _api_value(info.xml, "append_comment", "appendComment")(
                                    str(dt)
                                )
                                isString = False
                        except Exception:
                            isString = True
                    if isString:
                        for it in tmp:
                            if it < 32 or it > 126:
                                isString = False
                                break
                        if isString:
                            _api_value(info.xml, "append_comment", "appendComment")(
                                str(tmp)
                            )
            _api_value(info.xml, "append_line", "appendLine")(
                _api_value(info.xml, "get_data_type", "getDataType")(info.type_),
                None,
                GXByteBuffer.hex(tmp, False),
            )
        return value

    getOctetString = _deprecated_method(
        get_octet_string, "getOctetString", "get_octet_string"
    )

    #
    # Get string value from DLMS data.
    #
    # buff
    # Received DLMS data.
    # info
    # Data info.
    # parsed string value.
    #
    @classmethod
    @_canonical_api(
        "getString", "get_string", "class", {"knownType": "known_type"}, "method"
    )
    def get_string(cls, buff, info, known_type):
        """Get string value from DLMS data. buff Received DLMS data. info Data info. parsed string value."""
        value = None
        if known_type:
            len_ = len(buff)
        else:
            len_ = _GXCommon.get_object_count(buff)
            #  If there is not enough data available.
            if len(buff) - buff.position < len_:
                info.complete = False
                return None
        if len_ > 0:
            value = _api_value(buff, "get_string", "getString")(buff.position, len_)
            buff.position += len_
        else:
            value = ""
        if info.xml:
            if _api_value(info.xml, "show_string_as_hex", "showStringAsHex"):
                _api_value(info.xml, "append_line", "appendLine")(
                    _api_value(info.xml, "get_data_type", "getDataType")(info.type_),
                    None,
                    _api_value(buff, "to_hex", "toHex")(
                        False, buff.position - len_, len_
                    ),
                )
            else:
                _api_value(info.xml, "append_line", "appendLine")(
                    _api_value(info.xml, "get_data_type", "getDataType")(info.type_),
                    None,
                    value,
                )
        return value

    getString = _deprecated_method(get_string, "getString", "get_string")

    #
    # Get UInt32 value from DLMS data.
    #
    # buff
    # Received DLMS data.
    # info
    # Data info.
    # parsed UInt32 value.
    #
    @classmethod
    @_canonical_api("getUInt32", "get_uint32", "class", {}, "method")
    def get_uint32(cls, buff, info):
        #  If there is not enough data available.
        """Get UInt32 value from DLMS data. buff Received DLMS data. info Data info. parsed UInt32 value."""
        if len(buff) - buff.position < 4:
            info.complete = False
            return None
        value = _api_value(buff, "get_uint32", "getUInt32")()
        if info.xml:
            _api_value(info.xml, "append_line", "appendLine")(
                _api_value(info.xml, "get_data_type", "getDataType")(info.type_),
                None,
                _api_value(info.xml, "integer_to_hex", "integerToHex")(value, 8),
            )
        return GXUInt32(value)

    getUInt32 = _deprecated_method(get_uint32, "getUInt32", "get_uint32")

    #
    # Get Int32 value from DLMS data.
    #
    # buff
    # Received DLMS data.
    # info
    # Data info.
    # parsed Int32 value.
    #
    @classmethod
    @_canonical_api("getInt32", "get_int32", "class", {}, "method")
    def get_int32(cls, buff, info):
        #  If there is not enough data available.
        """Get Int32 value from DLMS data. buff Received DLMS data. info Data info. parsed Int32 value."""
        if len(buff) - buff.position < 4:
            info.complete = False
            return None
        value = int(_api_value(buff, "get_int32", "getInt32")())
        if info.xml:
            _api_value(info.xml, "append_line", "appendLine")(
                _api_value(info.xml, "get_data_type", "getDataType")(info.type_),
                None,
                _api_value(info.xml, "integer_to_hex", "integerToHex")(value, 8),
            )
        return value

    getInt32 = _deprecated_method(get_int32, "getInt32", "get_int32")

    #
    # Get bit string value from DLMS data.
    #
    # buff
    # Received DLMS data.
    # info
    # Data info.
    # parsed bit string value.
    #
    @classmethod
    @_canonical_api("getBitString", "get_bit_string", "class", {}, "method")
    def get_bit_string(cls, buff, info):
        """Get bit string value from DLMS data. buff Received DLMS data. info Data info. parsed bit string value."""
        cnt = cls.get_object_count(buff)
        t = cnt
        t /= 8
        if cnt % 8 != 0:
            t += 1
        byteCnt = int(t)
        #  If there is not enough data available.
        if len(buff) - buff.position < byteCnt:
            info.complete = False
            return None
        sb = ""
        while cnt > 0:
            sb += cls.to_bit_string(_api_value(buff, "get_int8", "getInt8")(), cnt)
            cnt -= 8
        if info.xml:
            _api_value(info.xml, "append_line", "appendLine")(
                _api_value(info.xml, "get_data_type", "getDataType")(info.type_),
                None,
                sb,
            )
        return GXBitString(sb)

    getBitString = _deprecated_method(get_bit_string, "getBitString", "get_bit_string")

    #
    # Get boolean value from DLMS data.
    #
    # buff
    # Received DLMS data.
    # info
    # Data info.
    # parsed boolean value.
    #
    @classmethod
    @_canonical_api("getBoolean", "get_boolean", "class", {}, "method")
    def get_boolean(cls, buff, info):
        #  If there is not enough data available.
        """Get boolean value from DLMS data. buff Received DLMS data. info Data info. parsed boolean value."""
        if len(buff) - buff.position < 1:
            info.complete = False
            return None
        value = bool(_api_value(buff, "get_uint8", "getUInt8")() != 0)
        if info.xml:
            _api_value(info.xml, "append_line", "appendLine")(
                _api_value(info.xml, "get_data_type", "getDataType")(info.type_),
                None,
                str(value).lower(),
            )
        return value

    getBoolean = _deprecated_method(get_boolean, "getBoolean", "get_boolean")

    #
    # Get HDLC address from byte array.
    #
    # buff
    # byte array.
    # HDLC address.
    #
    @classmethod
    @_canonical_api("getHDLCAddress", "get_hdlc_address", "class", {}, "method")
    def get_hdlc_address(cls, buff):
        """Get HDLC address from byte array. buff byte array. HDLC address."""
        size = 0
        pos = buff.position
        while pos != len(buff):
            size += 1
            if _api_value(buff, "get_uint8", "getUInt8")(pos) & 0x1 == 1:
                break
            pos += 1
        if size == 1:
            ret = (_api_value(buff, "get_uint8", "getUInt8")() & 0xFE) >> 1
        elif size == 2:
            ret = _api_value(buff, "get_uint16", "getUInt16")()
            ret = ((ret & 0xFE) >> 1) | ((ret & 0xFE00) >> 2)
        elif size == 4:
            ret = _api_value(buff, "get_uint32", "getUInt32")()
            ret = (
                ((ret & 0xFE) >> 1)
                | ((ret & 0xFE00) >> 2)
                | ((ret & 0xFE0000) >> 3)
                | ((ret & 0xFE000000) >> 4)
            )
        else:
            raise ValueError("Wrong size.")
        return ret

    getHDLCAddress = _deprecated_method(
        get_hdlc_address, "getHDLCAddress", "get_hdlc_address"
    )

    #
    # Convert object to DLMS bytes.
    #
    # settings: DLMS settings.
    # buff: Byte buffer where data is write.
    # dataType: Data type.
    # value: Added Value.
    #
    @classmethod
    @_canonical_api("setData", "set_data", "class", {"dataType": "data_type"}, "method")
    def set_data(cls, settings, buff, data_type, value):
        """Convert object to DLMS bytes. settings: DLMS settings. buff: Byte buffer where data is write. dataType: Data type."""
        if data_type in (DataType.ARRAY, DataType.STRUCTURE) and isinstance(
            value, (GXByteBuffer, bytearray, bytes)
        ):
            #  If byte array is added do not add type.
            buff.set(value)
            return

        _api_value(buff, "set_uint8", "setUInt8")(data_type)
        if data_type == DataType.NONE:
            pass
        elif data_type in _DELTA_TYPES:
            _, _, width, signed = _DELTA_TYPES[data_type]
            number = int(value)
            raw = number.to_bytes(width, "big", signed=signed)
            buff.set(raw)
        elif data_type == DataType.BOOLEAN:
            if value:
                _api_value(buff, "set_uint8", "setUInt8")(1)
            else:
                _api_value(buff, "set_uint8", "setUInt8")(0)
        elif data_type == DataType.UINT8:
            _api_value(buff, "set_uint8", "setUInt8")(value)
        elif data_type in (DataType.INT8, DataType.ENUM):
            _api_value(buff, "set_int8", "setInt8")(value)
        elif data_type in (DataType.UINT16, DataType.INT16):
            _api_value(buff, "set_uint16", "setUInt16")(value)
        elif data_type in (DataType.UINT32, DataType.INT32):
            _api_value(buff, "set_uint32", "setUInt32")(value)
        elif data_type in (DataType.UINT64, DataType.INT64):
            _api_value(buff, "set_uint64", "setUInt64")(value)
        elif data_type == DataType.FLOAT32:
            _api_value(buff, "set_float", "setFloat")(value)
        elif data_type == DataType.FLOAT64:
            _api_value(buff, "set_double", "setDouble")(value)
        elif data_type == DataType.BITSTRING:
            cls.set_bit_string(buff, value, True)
        elif data_type == DataType.STRING:
            cls.set_string(buff, value)
        elif data_type == DataType.STRING_UTF8:
            cls.set_utf_string(buff, value)
        elif data_type == DataType.OCTET_STRING:
            if isinstance(value, GXDate):
                #  Add size
                _api_value(buff, "set_uint8", "setUInt8")(5)
                cls.set_date(buff, value)
            elif isinstance(value, GXTime):
                #  Add size
                _api_value(buff, "set_uint8", "setUInt8")(4)
                cls.set_time(buff, value)
            elif isinstance(value, (GXDateTime, datetime)):
                _api_value(buff, "set_uint8", "setUInt8")(12)
                cls.set_date_time(settings, buff, value)
            else:
                cls.set_octet_string(buff, value)
        elif data_type in (DataType.ARRAY, DataType.STRUCTURE):
            cls.set_array(settings, buff, value)
        elif data_type == DataType.BCD:
            cls.set_bcd(buff, value)
        elif data_type == DataType.COMPACT_ARRAY:
            #  Compact array is not work with python because we don't know data
            #  types of each element.
            raise ValueError("Invalid data type.")
        elif data_type == DataType.DATETIME:
            cls.set_date_time(settings, buff, value)
        elif data_type == DataType.DATE:
            cls.set_date(buff, value)
        elif data_type == DataType.TIME:
            cls.set_time(buff, value)
        else:
            raise ValueError("Invalid data type.")

    setData = _deprecated_method(set_data, "setData", "set_data")

    #
    # Convert time to DLMS bytes.
    #
    # buff
    # Byte buffer where data is write.
    # value
    # Added value.
    #
    @classmethod
    @_canonical_api("setTime", "set_time", "class", {}, "method")
    def set_time(cls, buff, value):
        """Convert time to DLMS bytes. buff Byte buffer where data is write. value Added value."""
        dt = _GXCommon.__getDateTime(value)
        #  Add time.
        if dt.skip & DateTimeSkips.HOUR != DateTimeSkips.NONE:
            _api_value(buff, "set_uint8", "setUInt8")(0xFF)
        else:
            _api_value(buff, "set_uint8", "setUInt8")(dt.value.hour)
        if dt.skip & DateTimeSkips.MINUTE != DateTimeSkips.NONE:
            _api_value(buff, "set_uint8", "setUInt8")(0xFF)
        else:
            _api_value(buff, "set_uint8", "setUInt8")(dt.value.minute)
        if dt.skip & DateTimeSkips.SECOND != DateTimeSkips.NONE:
            _api_value(buff, "set_uint8", "setUInt8")(0xFF)
        else:
            _api_value(buff, "set_uint8", "setUInt8")(dt.value.second)
        if dt.skip & DateTimeSkips.MILLISECOND != DateTimeSkips.NONE:
            #  Hundredth of seconds is not used.
            _api_value(buff, "set_uint8", "setUInt8")(0xFF)
        else:
            ms = dt.value.microsecond
            if ms != 0:
                ms /= 10000
            _api_value(buff, "set_uint8", "setUInt8")(int(ms))

    setTime = _deprecated_method(set_time, "setTime", "set_time")

    #
    # Convert date to DLMS bytes.
    #
    # buff
    # Byte buffer where data is write.
    # value
    # Added value.
    #
    @classmethod
    @_canonical_api("setDate", "set_date", "class", {}, "method")
    def set_date(cls, buff, value):
        """Convert date to DLMS bytes. buff Byte buffer where data is write. value Added value."""
        dt = _GXCommon.__getDateTime(value)
        #  Add year.
        if dt.skip & DateTimeSkips.YEAR != DateTimeSkips.NONE:
            _api_value(buff, "set_uint16", "setUInt16")(0xFFFF)
        else:
            _api_value(buff, "set_uint16", "setUInt16")(dt.value.year)
        #  Add month
        if dt.extra & DateTimeExtraInfo.DST_BEGIN != 0:
            _api_value(buff, "set_uint8", "setUInt8")(0xFE)
        elif dt.extra & DateTimeExtraInfo.DST_END != 0:
            _api_value(buff, "set_uint8", "setUInt8")(0xFD)
        elif dt.skip & DateTimeSkips.MONTH != 0:
            _api_value(buff, "set_uint8", "setUInt8")(0xFF)
        else:
            _api_value(buff, "set_uint8", "setUInt8")(dt.value.month)
        #  Add day
        if dt.extra & DateTimeExtraInfo.LAST_DAY2 != DateTimeSkips.NONE:
            _api_value(buff, "set_uint8", "setUInt8")(0xFD)
        elif dt.extra & DateTimeExtraInfo.LAST_DAY != DateTimeSkips.NONE:
            _api_value(buff, "set_uint8", "setUInt8")(0xFE)
        elif dt.skip & DateTimeSkips.DAY != DateTimeSkips.NONE:
            _api_value(buff, "set_uint8", "setUInt8")(0xFF)
        else:
            _api_value(buff, "set_uint8", "setUInt8")(dt.value.day)

        #  Day of week.
        if dt.skip & DateTimeSkips.DAY_OF_WEEK != DateTimeSkips.NONE:
            _api_value(buff, "set_uint8", "setUInt8")(0xFF)
        else:
            if _api_value(dt, "day_of_week", "dayOfWeek") == 0:
                _api_value(buff, "set_uint8", "setUInt8")(dt.value.weekday() + 1)
            else:
                _api_value(buff, "set_uint8", "setUInt8")(
                    _api_value(dt, "day_of_week", "dayOfWeek")
                )

    setDate = _deprecated_method(set_date, "setDate", "set_date")

    @classmethod
    def __getDateTime(cls, value):
        dt = None
        if value is None:
            return GXDateTime(datetime(1970, 1, 1))
        if isinstance(value, (GXDateTime)):
            dt = value
        elif isinstance(value, (datetime, str)):
            dt = GXDateTime(value)
            dt.skip |= DateTimeSkips.MILLISECOND
        else:
            raise ValueError("Invalid date format.")
        return dt

    #
    # Convert date time to DLMS bytes.
    #
    # buff
    # Byte buffer where data is write.
    # value
    # Added value.
    #
    @classmethod
    @_canonical_api("setDateTime", "set_date_time", "class", {}, "method")
    def set_date_time(cls, settings, buff, value):
        """Convert date time to DLMS bytes. buff Byte buffer where data is write. value Added value."""
        dt = cls.__getDateTime(value)
        skip = dt.skip
        if settings and _api_value(settings, "date_time_skips", "dateTimeSkips"):
            skip = skip or _api_value(settings, "date_time_skips", "dateTimeSkips")

        #  Add year.
        if skip & DateTimeSkips.YEAR != DateTimeSkips.NONE:
            _api_value(buff, "set_uint16", "setUInt16")(0xFFFF)
        else:
            _api_value(buff, "set_uint16", "setUInt16")(dt.value.year)
        #  Add month
        if dt.extra & DateTimeExtraInfo.DST_BEGIN != 0:
            _api_value(buff, "set_uint8", "setUInt8")(0xFD)
        elif dt.extra & DateTimeExtraInfo.DST_END != 0:
            _api_value(buff, "set_uint8", "setUInt8")(0xFE)
        elif skip & DateTimeSkips.MONTH != DateTimeSkips.NONE:
            _api_value(buff, "set_uint8", "setUInt8")(0xFF)
        else:
            _api_value(buff, "set_uint8", "setUInt8")(dt.value.month)

        #  Add day
        if dt.extra & DateTimeExtraInfo.LAST_DAY2 != DateTimeSkips.NONE:
            _api_value(buff, "set_uint8", "setUInt8")(0xFD)
        elif dt.extra & DateTimeExtraInfo.LAST_DAY != DateTimeSkips.NONE:
            _api_value(buff, "set_uint8", "setUInt8")(0xFE)
        elif skip & DateTimeSkips.DAY != DateTimeSkips.NONE:
            _api_value(buff, "set_uint8", "setUInt8")(0xFF)
        else:
            _api_value(buff, "set_uint8", "setUInt8")(dt.value.day)
        #  Day of week.
        if skip & DateTimeSkips.DAY_OF_WEEK != DateTimeSkips.NONE:
            _api_value(buff, "set_uint8", "setUInt8")(0xFF)
        else:
            if _api_value(dt, "day_of_week", "dayOfWeek") == 0:
                _api_value(buff, "set_uint8", "setUInt8")(dt.value.weekday() + 1)
            else:
                _api_value(buff, "set_uint8", "setUInt8")(
                    _api_value(dt, "day_of_week", "dayOfWeek")
                )
        #  Add time.
        if skip & DateTimeSkips.HOUR != DateTimeSkips.NONE:
            _api_value(buff, "set_uint8", "setUInt8")(0xFF)
        else:
            _api_value(buff, "set_uint8", "setUInt8")(dt.value.hour)
        if skip & DateTimeSkips.MINUTE != DateTimeSkips.NONE:
            _api_value(buff, "set_uint8", "setUInt8")(0xFF)
        else:
            _api_value(buff, "set_uint8", "setUInt8")(dt.value.minute)
        if skip & DateTimeSkips.SECOND != DateTimeSkips.NONE:
            _api_value(buff, "set_uint8", "setUInt8")(0xFF)
        else:
            _api_value(buff, "set_uint8", "setUInt8")(dt.value.second)
        if skip & DateTimeSkips.MILLISECOND != DateTimeSkips.NONE:
            #  Hundredth of seconds is not used.
            _api_value(buff, "set_uint8", "setUInt8")(0xFF)
        else:
            ms = dt.value.microsecond
            if ms != 0:
                ms /= 10000
            _api_value(buff, "set_uint8", "setUInt8")(int(ms))
        #  devitation not used.
        if skip & DateTimeSkips.DEVITATION != DateTimeSkips.NONE:
            _api_value(buff, "set_uint16", "setUInt16")(0x8000)
        else:
            #  Add devitation.
            d = int(dt.value.utcoffset().total_seconds() / 60)
            if not (
                settings
                and _api_value(settings, "use_utc2_normal_time", "useUtc2NormalTime")
            ):
                d = -d
            _api_value(buff, "set_uint16", "setUInt16")(d)
        #  Add clock_status
        if skip & DateTimeSkips.STATUS == DateTimeSkips.NONE:
            if (
                dt.value.dst()
                or dt.status & ClockStatus.DAYLIGHT_SAVE_ACTIVE != ClockStatus.OK
            ):
                _api_value(buff, "set_uint8", "setUInt8")(
                    dt.status | ClockStatus.DAYLIGHT_SAVE_ACTIVE
                )
            else:
                _api_value(buff, "set_uint8", "setUInt8")(dt.status)
        else:
            _api_value(buff, "set_uint8", "setUInt8")(0xFF)

    setDateTime = _deprecated_method(set_date_time, "setDateTime", "set_date_time")

    @classmethod
    @_canonical_api("setBcd", "set_bcd", "class", {}, "method")
    def set_bcd(cls, buff, value):
        """Update the configured bcd value."""
        _api_value(buff, "set_uint8", "setUInt8")(value)

    setBcd = _deprecated_method(set_bcd, "setBcd", "set_bcd")

    @classmethod
    @_canonical_api("setArray", "set_array", "class", {}, "method")
    def set_array(cls, settings, buff, value):
        """Update the configured array value."""
        if value:
            _GXCommon.set_object_count(len(value), buff)
            for it in value:
                cls.set_data(settings, buff, cls.get_dlms_data_type(it), it)
        else:
            _GXCommon.set_object_count(0, buff)

    setArray = _deprecated_method(set_array, "setArray", "set_array")

    @classmethod
    @_canonical_api("setOctetString", "set_octet_string", "class", {}, "method")
    def set_octet_string(cls, buff, value):
        """Update the configured octet string value."""
        if isinstance(value, str):
            tmp = GXByteBuffer.hex_to_bytes(value)
            _GXCommon.set_object_count(len(tmp), buff)
            buff.set(tmp)
        elif isinstance(value, GXByteBuffer):
            cls.set_object_count(len(value), buff)
            buff.set(value)
        elif isinstance(value, (bytearray, bytes, list, tuple)):
            value = bytes(value)
            cls.set_object_count(len(value), buff)
            buff.set(value)
        elif value is None:
            cls.set_object_count(0, buff)
        else:
            raise ValueError("Invalid data type.")

    setOctetString = _deprecated_method(
        set_octet_string, "setOctetString", "set_octet_string"
    )

    @classmethod
    @_canonical_api("setUtfString", "set_utf_string", "class", {}, "method")
    def set_utf_string(cls, buff, value):
        """Append counted UTF-8 text or already encoded octets without re-encoding."""
        if value:
            tmp = value.encode("utf-8") if isinstance(value, str) else bytes(value)
            _GXCommon.set_object_count(len(tmp), buff)
            buff.set(tmp)
        else:
            _api_value(buff, "set_uint8", "setUInt8")(0)

    setUtfString = _deprecated_method(set_utf_string, "setUtfString", "set_utf_string")

    @classmethod
    @_canonical_api("setString", "set_string", "class", {}, "method")
    def set_string(cls, buff, value):
        """Append counted text or raw octets using the encoded byte length."""
        if value:
            tmp = value.encode("utf-8") if isinstance(value, str) else bytes(value)
            _GXCommon.set_object_count(len(tmp), buff)
            buff.set(tmp)
        else:
            _api_value(buff, "set_uint8", "setUInt8")(0)

    setString = _deprecated_method(set_string, "setString", "set_string")

    @classmethod
    @_canonical_api(
        "setBitString", "set_bit_string", "class", {"addCount": "add_count"}, "method"
    )
    def set_bit_string(cls, buff, val1, add_count):
        """Update the configured bit string value."""
        value = val1
        if isinstance(value, GXBitString):
            value = value.value
        if isinstance(value, str):
            val = 0
            str_ = str(value)
            if add_count:
                _GXCommon.set_object_count(len(str_), buff)
            index = 7
            pos = 0
            while pos != len(str_):
                it = str_[pos]
                if it == "1":
                    val |= 1 << index
                elif it != "0":
                    raise ValueError("Not a bit string.")
                index -= 1
                if index == -1:
                    index = 7
                    _api_value(buff, "set_uint8", "setUInt8")(val)
                    val = 0
                pos += 1
            if index != 7:
                _api_value(buff, "set_uint8", "setUInt8")(val)
        elif isinstance(value, (bytearray, bytes)):
            _GXCommon.set_object_count(8 * len(value), buff)
            buff.set(value)
        elif isinstance(value, int):
            _GXCommon.set_object_count(8, buff)
            _api_value(buff, "set_uint8", "setUInt8")(value)
        elif value is None:
            _api_value(buff, "set_uint8", "setUInt8")(0)
        else:
            raise ValueError("BitString must give as string.")

    setBitString = _deprecated_method(set_bit_string, "setBitString", "set_bit_string")

    @classmethod
    @_canonical_api("getDataType", "get_data_type", "class", {}, "method")
    def get_data_type(cls, value):
        """Return the DLMS wire type of the requested attribute or value."""
        if value == DataType.NONE:
            ret = None
        elif value == DataType.OCTET_STRING:
            ret = bytes.__class__
        elif value == DataType.ENUM:
            ret = GXEnum.__class__
        elif value == DataType.INT8:
            ret = int.__class__
        elif value == DataType.INT16:
            ret = int.__class__
        elif value == DataType.INT32:
            ret = int.__class__
        elif value == DataType.INT64:
            ret = int.__class__
        elif value == DataType.UINT8:
            ret = GXUInt8.__class__
        elif value == DataType.UINT16:
            ret = GXUInt16.__class__
        elif value == DataType.UINT32:
            ret = GXUInt32.__class__
        elif value == DataType.UINT64:
            ret = GXUInt64.__class__
        elif value == DataType.TIME:
            ret = GXTime.__class__
        elif value == DataType.DATE:
            ret = GXDate.__class__
        elif value == DataType.DATETIME:
            ret = GXDateTime.__class__
        elif value == DataType.ARRAY:
            ret = list.__class__
        elif value == DataType.STRING:
            ret = str.__class__
        elif value == DataType.BOOLEAN:
            ret = bool.__class__
        elif value == DataType.FLOAT32:
            ret = GXFloat32.__class__
        elif value == DataType.FLOAT64:
            ret = GXFloat64.__class__
        elif value == DataType.BITSTRING:
            ret = GXBitString.__class__
        else:
            raise ValueError("Invalid value.")
        return ret

    getDataType = _deprecated_method(get_data_type, "getDataType", "get_data_type")

    @classmethod
    @_canonical_api("getDLMSDataType", "get_dlms_data_type", "class", {}, "method")
    def get_dlms_data_type(cls, value):
        # pylint: disable=undefined-variable
        """Determine the DLMS wire type represented by a Python value."""
        delta = next(
            (
                tag
                for tag, definition in _DELTA_TYPES.items()
                if isinstance(value, definition[0])
            ),
            None,
        )
        if delta is not None:
            ret = delta
        elif value is None:
            ret = DataType.NONE
        elif isinstance(value, (bytes, bytearray, GXByteBuffer)):
            ret = DataType.OCTET_STRING
        elif isinstance(value, (GXEnum)):
            ret = DataType.ENUM
        elif isinstance(value, (GXInt8)):
            ret = DataType.INT8
        elif isinstance(value, (GXInt16)):
            ret = DataType.INT16
        elif isinstance(value, (GXInt64)):
            ret = DataType.INT64
        elif isinstance(value, (GXUInt8)):
            ret = DataType.UINT8
        elif isinstance(value, (GXUInt16)):
            ret = DataType.UINT16
        elif isinstance(value, (GXUInt32)):
            ret = DataType.UINT32
        elif isinstance(value, (GXUInt64)):
            ret = DataType.UINT64
        elif isinstance(value, (bool)):
            ret = DataType.BOOLEAN
        elif isinstance(value, (GXInt32, int)):
            ret = DataType.INT32
        elif isinstance(value, (GXTime)):
            ret = DataType.TIME
        elif isinstance(value, (GXDate)):
            ret = DataType.DATE
        elif isinstance(value, (datetime, GXDateTime)):
            ret = DataType.DATETIME
        elif isinstance(value, (GXStructure)):
            ret = DataType.STRUCTURE
        elif isinstance(value, (GXArray, list)):
            ret = DataType.ARRAY
        elif isinstance(value, (str)):
            ret = DataType.STRING
        elif isinstance(value, (GXFloat64)):
            ret = DataType.FLOAT64
        elif isinstance(value, (GXFloat32, complex, float)):
            ret = DataType.FLOAT32
        elif isinstance(value, (GXBitString)):
            ret = DataType.BITSTRING
        else:
            ret = None
        if ret is None:
            # Python 2.7 uses unicode.
            # pylint: disable=undefined-variable
            try:
                if isinstance(value, (unicode)):
                    ret = DataType.STRING
            except Exception:
                ret = None
            if ret is None:
                raise ValueError("Invalid datatype " + type(value) + ".")
        return ret

    getDLMSDataType = _deprecated_method(
        get_dlms_data_type, "getDLMSDataType", "get_dlms_data_type"
    )

    @classmethod
    @_canonical_api("getDataTypeSize", "get_data_type_size", "class", {}, "method")
    def get_data_type_size(cls, type_):
        """Return the current data type size value."""
        size = -1
        if type_ == DataType.BCD:
            size = 1
        elif type_ == DataType.BOOLEAN:
            size = 1
        elif type_ == DataType.DATE:
            size = 5
        elif type_ == DataType.DATETIME:
            size = 12
        elif type_ == DataType.ENUM:
            size = 1
        elif type_ == DataType.FLOAT32:
            size = 4
        elif type_ == DataType.FLOAT64:
            size = 8
        elif type_ == DataType.INT16:
            size = 2
        elif type_ == DataType.INT32:
            size = 4
        elif type_ == DataType.INT64:
            size = 8
        elif type_ == DataType.INT8:
            size = 1
        elif type_ == DataType.NONE:
            size = 0
        elif type_ == DataType.TIME:
            size = 4
        elif type_ == DataType.UINT16:
            size = 2
        elif type_ == DataType.UINT32:
            size = 4
        elif type_ == DataType.UINT64:
            size = 8
        elif type_ == DataType.UINT8:
            size = 1
        return size

    getDataTypeSize = _deprecated_method(
        get_data_type_size, "getDataTypeSize", "get_data_type_size"
    )

    @classmethod
    @_canonical_api("toLogicalName", "to_logical_name", "class", {}, "method")
    def to_logical_name(cls, value):
        """Execute the to logical name operation using the supplied protocol state."""
        if isinstance(value, bytearray):
            if not value:
                value = bytearray(6)
            if len(value) == 6:
                return (
                    str(value[0])
                    + "."
                    + str(value[1])
                    + "."
                    + str(value[2])
                    + "."
                    + str(value[3])
                    + "."
                    + str(value[4])
                    + "."
                    + str(value[5])
                )
            raise ValueError("Invalid Logical name.")
        return str(value)

    toLogicalName = _deprecated_method(
        to_logical_name, "toLogicalName", "to_logical_name"
    )

    @classmethod
    @_canonical_api(
        "logicalNameToBytes", "logical_name_to_bytes", "class", {}, "method"
    )
    def logical_name_to_bytes(cls, value):
        """Execute the logical name to bytes operation using the supplied protocol state."""
        if not value:
            return bytearray(6)
        items = value.split(".")
        if len(items) != 6:
            raise ValueError("Invalid Logical name.")
        buff = bytearray(6)
        pos = 0
        for it in items:
            v = int(it)
            if v < 0 or v > 255:
                raise ValueError("Invalid Logical name.")
            buff[pos] = int(v)
            pos += 1
        return buff

    logicalNameToBytes = _deprecated_method(
        logical_name_to_bytes, "logicalNameToBytes", "logical_name_to_bytes"
    )

    @classmethod
    @_canonical_api(
        "getGeneralizedTime",
        "get_generalized_time",
        "class",
        {"dateString": "date_string"},
        "method",
    )
    def get_generalized_time(cls, date_string):
        """Return the current generalized time value."""
        year = int(date_string[0:4])
        month = int(date_string[4:6])
        day = int(date_string[6:8])
        hour = int(date_string[8:10])
        minute = int(date_string[10:12])
        second = 0
        # If UTC time.
        if date_string.endswith("Z"):
            if len(date_string) > 13:
                second = int(date_string[12:14])
            return datetime(
                year, month, day, hour, minute, second, 0, tzinfo=GXTimeZone(0)
            )

        if len(date_string) > 17:
            second = int(date_string[12:14])
        tz = date_string[len(date_string) - 4 :]
        return datetime(
            year, month, day, hour, minute, second, 0, tzinfo=GXTimeZone(tz)
        )

    getGeneralizedTime = _deprecated_method(
        get_generalized_time, "getGeneralizedTime", "get_generalized_time"
    )

    @classmethod
    @_canonical_api("generalizedTime", "generalized_time", "class", {}, "method")
    def generalized_time(cls, value):
        # Convert to UTC time.
        """Execute the generalized time operation using the supplied protocol state."""
        if isinstance(value, (GXDateTime)):
            value = value.value
        value = value.utctimetuple()
        sb = cls.integer_string(value.tm_year, 4)
        sb += cls.integer_string(value.tm_mon, 2)
        sb += cls.integer_string(value.tm_mday, 2)
        sb += cls.integer_string(value.tm_hour, 2)
        sb += cls.integer_string(value.tm_min, 2)
        sb += cls.integer_string(value.tm_sec, 2)
        # UTC time.
        sb += "Z"
        return sb

    generalizedTime = _deprecated_method(
        generalized_time, "generalizedTime", "generalized_time"
    )

    @classmethod
    @_canonical_api(
        "encryptManufacturer",
        "encrypt_manufacturer",
        "class",
        {"flagName": "flag_name"},
        "method",
    )
    def encrypt_manufacturer(cls, flag_name):
        """Execute the encrypt manufacturer operation using the supplied protocol state."""
        if len(flag_name) != 3:
            raise ValueError("Invalid Flag name.")
        value = (flag_name.charAt(0) - 0x40) & 0x1F
        value <<= 5
        value += (flag_name.charAt(0) - 0x40) & 0x1F
        value <<= 5
        value += (flag_name.charAt(0) - 0x40) & 0x1F
        return value

    encryptManufacturer = _deprecated_method(
        encrypt_manufacturer, "encryptManufacturer", "encrypt_manufacturer"
    )

    @classmethod
    @_canonical_api(
        "decryptManufacturer", "decrypt_manufacturer", "class", {}, "method"
    )
    def decrypt_manufacturer(cls, value):
        """Execute the decrypt manufacturer operation using the supplied protocol state."""
        tmp = value >> 8 | value << 8
        c = chr(((tmp & 0x1F) + 0x40))
        tmp = tmp >> 5
        c1 = chr(((tmp & 0x1F) + 0x40))
        tmp = tmp >> 5
        c2 = chr(((tmp & 0x1F) + 0x40))
        return "".join([c2, c1, c])

    decryptManufacturer = _deprecated_method(
        decrypt_manufacturer, "decryptManufacturer", "decrypt_manufacturer"
    )

    # Get serial number from the system title.
    @classmethod
    def __getSerialNumber(cls, st, isIdis):
        sn = 0
        if not isIdis:
            sn = st[3] << 8
            sn |= st[4]
        else:
            sn = st[4] & 0xF
        sn <<= 8
        sn |= st[5]
        sn <<= 8
        sn |= st[6]
        sn <<= 8
        sn |= st[7]
        return sn

    @classmethod
    @_canonical_api(
        "idisSystemTitleToString",
        "idis_system_title_to_string",
        "class",
        {"addComments": "add_comments"},
        "method",
    )
    def idis_system_title_to_string(cls, st, add_comments):
        """Execute the idis system title to string operation using the supplied protocol state."""
        if add_comments:
            sb = "IDIS system title:\n"
            sb += "Manufacturer Code: "
            sb += (
                _GXCommon.__getChar(st[0])
                + _GXCommon.__getChar(st[1])
                + _GXCommon.__getChar(st[2])
            )
            sb += "Device type: "
            if st[3] == 99:
                sb += "DC"
            elif st[3] == 100:
                sb += "IDIS package1 PLC single phase meter"
            elif st[3] == 101:
                sb += "IDIS package1 PLC polyphase meter"
            elif st[3] == 102:
                sb += "IDIS package2 IP single phase meter"
            elif st[3] == 103:
                sb += "IDIS package2 IP polyphase meter"

            sb += "\nFunction type: "
            ft = st[4] >> 4
            add = False
            if (ft & 0x1) != 0:
                sb += "Disconnector extension"
                add = True
            if (ft & 0x2) != 0:
                if add:
                    sb += ", "
                add = True
                sb += "Load Management extension"

            if (ft & 0x4) != 0:
                if add:
                    sb += ", "
                sb += "Multi Utility extension"
            # Serial number
            sb += "\nSerial number: "
            sb += str(cls.__getSerialNumber(st, True))
        else:
            sb = (
                _GXCommon.__getChar(st[0])
                + _GXCommon.__getChar(st[1])
                + _GXCommon.__getChar(st[2])
            )
            sb += str(cls.__getSerialNumber(st, True))
        return sb

    idisSystemTitleToString = _deprecated_method(
        idis_system_title_to_string,
        "idisSystemTitleToString",
        "idis_system_title_to_string",
    )

    @classmethod
    @_canonical_api(
        "dlmsSystemTitleToString",
        "dlms_system_title_to_string",
        "class",
        {"addComments": "add_comments"},
        "method",
    )
    def dlms_system_title_to_string(cls, st, add_comments):
        """Execute the dlms system title to string operation using the supplied protocol state."""
        if add_comments:
            sb = "DLMS system title:\n"
            sb += "Manufacturer Code: "
            sb += (
                _GXCommon.__getChar(st[0])
                + _GXCommon.__getChar(st[1])
                + _GXCommon.__getChar(st[2])
            )
            sb += "\nSerial number: "
            sb += str(cls.__getSerialNumber(st, False))
        else:
            sb = (
                _GXCommon.__getChar(st[0])
                + _GXCommon.__getChar(st[1])
                + _GXCommon.__getChar(st[2])
            )
            sb += str(cls.__getSerialNumber(st, False))
        return sb

    dlmsSystemTitleToString = _deprecated_method(
        dlms_system_title_to_string,
        "dlmsSystemTitleToString",
        "dlms_system_title_to_string",
    )

    @classmethod
    @_canonical_api(
        "uniSystemTitleToString",
        "uni_system_title_to_string",
        "class",
        {"addComments": "add_comments"},
        "method",
    )
    def uni_system_title_to_string(cls, st, add_comments):
        """Execute the uni system title to string operation using the supplied protocol state."""
        m = st[0] << 8 | st[1]
        if add_comments:
            sb = "UNI/TS system title:\n"
            sb += "Manufacturer: "
            sb += cls.decrypt_manufacturer(m)
            sb += "\nSerial number: "
            sb += GXByteBuffer.hex((st[7], st[6], st[5], st[4], st[3], st[2]), False)
        else:
            sb += cls.decrypt_manufacturer(m)
            sb += GXByteBuffer.hex((st[7], st[6], st[5], st[4], st[3], st[2]), False)
        return sb

    uniSystemTitleToString = _deprecated_method(
        uni_system_title_to_string,
        "uniSystemTitleToString",
        "uni_system_title_to_string",
    )

    @classmethod
    def __getChar(cls, ch):
        try:
            return str(chr(ch))
        except Exception:
            # If python 2.7 is used.
            # pylint: disable=undefined-variable
            return str(unichr(ch))

    @classmethod
    def __isT1(cls, value):
        return value > 98 and value < 104

    @classmethod
    def __isT2(cls, value):
        return (value & 0xF0) != 0

    @classmethod
    @_canonical_api(
        "systemTitleToString",
        "system_title_to_string",
        "class",
        {"addComments": "add_comments"},
        "method",
    )
    def system_title_to_string(cls, standard, st, add_comments):
        ###Conver system title to string.
        # pylint: disable=too-many-boolean-expressions
        """Execute the system title to string operation using the supplied protocol state."""
        if (
            standard == Standard.ITALY
            or not _GXCommon.__getChar(st[0]).isalpha()
            or not cls.__getChar(st[1]).isalpha()
            or not cls.__getChar(st[2]).isalpha()
        ):
            return cls.uni_system_title_to_string(st, add_comments)
        if standard == Standard.IDIS or (cls.__isT1(st[3]) and cls.__isT2(st[4])):
            return cls.idis_system_title_to_string(st, add_comments)
        return cls.dlms_system_title_to_string(st, add_comments)

    systemTitleToString = _deprecated_method(
        system_title_to_string, "systemTitleToString", "system_title_to_string"
    )

    # Reserved for internal use.
    @classmethod
    @_canonical_api("swapBits", "swap_bits", "class", {}, "method")
    def swap_bits(cls, value):
        """Reserved for internal use."""
        ret = 0
        pos = 0
        while pos != 8:
            ret = ret << 1 | value & 0x01
            value = value >> 1
            pos = pos + 1
        return ret

    swapBits = _deprecated_method(swap_bits, "swapBits", "swap_bits")

    # Get index of given char.
    @classmethod
    @_canonical_api("getIndex", "get_index", "class", {}, "method")
    def get_index(cls, ch):
        """Get index of given char."""
        if ch == "+":
            ret = 62
        elif ch == "/":
            ret = 63
        elif ch == "=":
            ret = 64
        elif ch < ":":
            ret = 52 + ord(ch) - ord("0")
        elif ch < "[":
            ret = ord(ch) - ord("A")
        elif ch < "{":
            ret = 26 + (ord(ch) - ord("a"))
        else:
            raise ValueError("fromBase64")
        return ret

    getIndex = _deprecated_method(get_index, "getIndex", "get_index")

    @classmethod
    @_canonical_api("fromBase64", "from_base64", "class", {}, "method")
    def from_base64(cls, value):
        """Convert Base64 string to byte array.

        Parameters:
            value: Base64 string.

        Returns:
            Converted byte array."""
        value = value.replace("\r\n", "").replace("\n", "")
        if len(value) % 4 != 0:
            raise ValueError("Invalid base64 input")
        len_ = (len(value) * 3) / 4
        pos = value.find("=")
        if pos > 0:
            len_ -= len(value) - pos
        decoded = bytearray()
        b = [0] * 4
        for pos in range(0, len(value) - 1, 4):
            inChars = value[pos : pos + 4]
            b[0] = cls.get_index(inChars[0])
            b[1] = cls.get_index(inChars[1])
            b[2] = cls.get_index(inChars[2])
            b[3] = cls.get_index(inChars[3])
            decoded.append(((b[0] << 2) | (b[1] >> 4)) & 0xFF)
            if b[2] < 64:
                decoded.append(((b[1] << 4) | (b[2] >> 2)) & 0xFF)
                if b[3] < 64:
                    decoded.append(((b[2] << 6) | b[3]) & 0xFF)
        return bytes(decoded)

    fromBase64 = _deprecated_method(from_base64, "fromBase64", "from_base64")

    __BASE_64_ARRAY = (
        "A",
        "B",
        "C",
        "D",
        "E",
        "F",
        "G",
        "H",
        "I",
        "J",
        "K",
        "L",
        "M",
        "N",
        "O",
        "P",
        "Q",
        "R",
        "S",
        "T",
        "U",
        "V",
        "W",
        "X",
        "Y",
        "Z",
        "a",
        "b",
        "c",
        "d",
        "e",
        "f",
        "g",
        "h",
        "i",
        "j",
        "k",
        "l",
        "m",
        "n",
        "o",
        "p",
        "q",
        "r",
        "s",
        "t",
        "u",
        "v",
        "w",
        "x",
        "y",
        "z",
        "0",
        "1",
        "2",
        "3",
        "4",
        "5",
        "6",
        "7",
        "8",
        "9",
        "+",
        "/",
        "=",
    )

    @classmethod
    @_canonical_api("toBase64", "to_base64", "class", {}, "method")
    def to_base64(cls, value):
        """Constructor.

        Parameters:
            pair: Private key or private/public key pair."""
        str_ = ""
        for pos in range(0, len(value), 3):
            b = (value[pos] & 0xFC) >> 2
            str_ += cls.__BASE_64_ARRAY[b]
            b = (value[pos] & 0x03) << 4
            if pos + 1 < len(value):
                b |= (value[pos + 1] & 0xF0) >> 4
                str_ += cls.__BASE_64_ARRAY[b]
                b = (value[pos + 1] & 0x0F) << 2
                if pos + 2 < len(value):
                    b |= (value[pos + 2] & 0xC0) >> 6
                    str_ += cls.__BASE_64_ARRAY[b]
                    b = value[pos + 2] & 0x3F
                    str_ += cls.__BASE_64_ARRAY[b]
                else:
                    str_ += cls.__BASE_64_ARRAY[b]
                    str_ += "="
            else:
                str_ += cls.__BASE_64_ARRAY[b]
                str_ += "=="
        return str_

    toBase64 = _deprecated_method(to_base64, "toBase64", "to_base64")
