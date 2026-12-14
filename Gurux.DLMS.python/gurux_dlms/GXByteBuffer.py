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
"""Public protocol APIs for GXByteBuffer; obsolete spellings remain compatible."""

from ._api_migration import _canonical_api, _deprecated_method, _keyword_aliases

import sys
import struct
from .GXDLMSInsufficientDataException import GXDLMSInsufficientDataException

# pylint: disable=import-error, no-name-in-module
if sys.version_info < (3, 0):
    __base = object
else:
    from collections.abc import Sequence

    __base = Sequence


# pylint: disable=too-many-public-methods,useless-object-inheritance
class GXByteBuffer(__base):
    """
    Byte array class is used to save received bytes.
    """

    __HEX_ARRAY = "0123456789ABCDEFGH"
    __NIBBLE = 4
    __LOW_BYTE_PART = 0x0F
    __ARRAY_CAPACITY = 10

    def __init__(self, value=None):
        """
        Constructor.
        value: Buffer or capacity.
        """
        self._data = bytearray()
        self.__size = 0
        self.__position = 0
        if isinstance(value, (bytearray, bytes)):
            self.set_capacity(len(value))
            self.set(value)
        elif isinstance(value, GXByteBuffer):
            self.set_capacity(value.size - value.position)
            self.set(value)
        elif isinstance(value, int):
            self.set_capacity(value)
        elif isinstance(value, str):
            self.set_hex_string(value)
        else:
            self.set_capacity(0)

    def clear(self):
        """
        Clear buffer but do not release memory.
        """
        self.position = 0
        self.size = 0

    #
    #      Buffer capacity.
    #
    # Buffer capacity.
    #
    @_canonical_api("getCapacity", "get_capacity", "instance", {}, "method")
    def get_capacity(self):
        """Buffer capacity. Buffer capacity."""
        if not self._data:
            return 0
        return len(self._data)

    getCapacity = _deprecated_method(get_capacity, "getCapacity", "get_capacity")

    #
    #      Allocate new size for the array in bytes.
    #
    #      @param capacity
    #                 Buffer capacity.
    #
    @_canonical_api("setCapacity", "set_capacity", "instance", {}, "method")
    def set_capacity(self, capacity):
        """Allocate new size for the array in bytes. Buffer capacity."""
        if capacity == 0:
            self._data = bytearray()
            self.__size = 0
            self.__position = 0
        else:
            if not self._data:
                self._data = bytearray(capacity)
            else:
                tmp = self._data
                self._data = bytearray(capacity)
                if self.size < capacity:
                    self._data[0 : self.size] = tmp
                else:
                    self._data[0:capacity] = self._data
                    self.__size = capacity

    setCapacity = _deprecated_method(set_capacity, "setCapacity", "set_capacity")

    capacity = property(get_capacity, set_capacity)
    """Buffer capacity."""

    @_canonical_api("getPosition", "get_position", "instance", {}, "method")
    def get_position(self):
        """Return the current position value."""
        return self.__position

    getPosition = _deprecated_method(get_position, "getPosition", "get_position")

    @_canonical_api("setPosition", "set_position", "instance", {}, "method")
    def set_position(self, value):
        """Update the configured position value."""
        if value < 0 or value > len(self):
            raise ValueError("position")
        self.__position = value

    setPosition = _deprecated_method(set_position, "setPosition", "set_position")

    position = property(get_position, set_position)
    """Buffer position."""

    @_canonical_api("getSize", "get_size", "instance", {}, "method")
    def get_size(self):
        """Return the current size value."""
        return self.__size

    getSize = _deprecated_method(get_size, "getSize", "get_size")

    def setsize(self, value):
        if value < 0 or value > self.capacity:
            raise ValueError("size")
        self.__size = value
        if self.__position > self.__size:
            self.__position = self.__size

    size = property(get_size, setsize)
    """Buffer size."""

    def __len__(self):
        """Buffer size."""
        return self.__size

    def __getitem__(self, i):
        return self._data[i]

    def available(self):
        """Amount of non read bytes in the buffer."""
        return self.size - self.position

    #
    # Get buffer data as byte array.
    #
    def array(self):
        """Return the used portion of the buffer as a mutable byte array."""
        return self.sub_array(0, self.size)

    #
    #      Returns sub array from byte buffer.
    #
    #      @param index
    #                 Start index.
    #      @param count
    #                 Byte count.
    # Sub array.
    #
    @_canonical_api("subArray", "sub_array", "instance", {}, "method")
    def sub_array(self, index, count):
        """Returns sub array from byte buffer. Start index. Byte count. Sub array."""
        if count != 0:
            tmp = bytearray(count)
            tmp[0:count] = self._data[index : index + count]
            return tmp
        return bytearray(0)

    subArray = _deprecated_method(sub_array, "subArray", "sub_array")

    #
    #      Move content from source to destination.
    #
    #      @param srcPos
    #                 Source position.
    #      @param destPos
    #                 Destination position.
    #      @param count
    #                 Item count.
    #
    @_keyword_aliases({"srcPos": "src_pos", "destPos": "dest_pos"})
    def move(self, src_pos, dest_pos, count):
        """Move content from source to destination. Source position. Destination position. Item count."""
        if count < 0:
            raise ValueError("count")
        if count != 0:
            self._data[dest_pos : dest_pos + count] = self._data[
                src_pos : src_pos + count
            ]
            self.size = dest_pos + count
            if self.position > self.size:
                self.position = self.size

    #
    #      Remove handled bytes.  This can be used in debugging to remove
    #      handled
    #      bytes.
    #
    def trim(self):
        if self.size == self.position:
            self.size = 0
        else:
            self.move(self.position, 0, self.size - self.position)
        self.position = 0

    #
    #      Push the given byte into this buffer at the current position, and
    #      then
    #      increments the position.
    #
    #      @param item
    #                 The byte to be added.
    #
    @_canonical_api("setUInt8", "set_uint8", "instance", {}, "method")
    def set_uint8(self, item, index=None):
        """Push the given byte into this buffer at the current position, and then increments the position. The byte to be added."""
        if index is None:
            self.set_uint8(item, self.size)
            self.size += 1
        else:
            if index >= self.capacity:
                self.capacity = index + self.__ARRAY_CAPACITY
            self._data[index] = item & 0xFF

    setUInt8 = _deprecated_method(set_uint8, "setUInt8", "set_uint8")

    #
    #      Push the given byte into this buffer at the current position, and
    #      then
    #      increments the position.
    #
    #      @param item
    #                 The byte to be added.
    #
    @_canonical_api("setInt8", "set_int8", "instance", {}, "method")
    def set_int8(self, item, index=None):
        """Push the given byte into this buffer at the current position, and then increments the position. The byte to be added."""
        self.set_uint8(item, index)

    setInt8 = _deprecated_method(set_int8, "setInt8", "set_int8")

    @_canonical_api("setUInt16", "set_uint16", "instance", {}, "method")
    def set_uint16(self, item, index=None):
        """Update the configured uint16 value."""
        if index is None:
            self.set_uint16(item, self.size)
            self.size += 2
        else:
            if index + 2 >= self.capacity:
                self.capacity = index + self.__ARRAY_CAPACITY
            self._data[index] = int(((item >> 8) & 0xFF))
            self._data[index + 1] = int((item & 0xFF))

    setUInt16 = _deprecated_method(set_uint16, "setUInt16", "set_uint16")

    @_canonical_api("setUInt32", "set_uint32", "instance", {}, "method")
    def set_uint32(self, item, index=None):
        """Update the configured uint32 value."""
        if index is None:
            self.set_uint32(item, self.size)
            self.size += 4
        else:
            if index + 4 >= self.capacity:
                self.capacity = index + self.__ARRAY_CAPACITY
            self._data[index] = int(((item >> 24) & 0xFF))
            self._data[index + 1] = int(((item >> 16) & 0xFF))
            self._data[index + 2] = int(((item >> 8) & 0xFF))
            self._data[index + 3] = int((item & 0xFF))

    setUInt32 = _deprecated_method(set_uint32, "setUInt32", "set_uint32")

    @_canonical_api("setUInt64", "set_uint64", "instance", {}, "method")
    def set_uint64(self, item, index=None):
        """Update the configured uint64 value."""
        if index is None:
            self.set_uint64(item, self.size)
            self.size += 8
        else:
            if index + 8 >= self.capacity:
                self.capacity = index + self.__ARRAY_CAPACITY
            self._data[self.size] = int(((item >> 56) & 0xFF))
            self._data[self.size + 1] = int(((item >> 48) & 0xFF))
            self._data[self.size + 2] = int(((item >> 40) & 0xFF))
            self._data[self.size + 3] = int(((item >> 32) & 0xFF))
            self._data[self.size + 4] = int(((item >> 24) & 0xFF))
            self._data[self.size + 5] = int(((item >> 16) & 0xFF))
            self._data[self.size + 6] = int(((item >> 8) & 0xFF))
            self._data[self.size + 7] = int((item & 0xFF))

    setUInt64 = _deprecated_method(set_uint64, "setUInt64", "set_uint64")

    @_canonical_api("setFloat", "set_float", "instance", {}, "method")
    def set_float(self, value, index=None):
        """Update the configured float value."""
        if index is None:
            self.set_float(value, self.size)
            self.size += 4
        else:
            if index + 4 >= self.capacity:
                self.capacity = index + self.__ARRAY_CAPACITY
            tmp = struct.pack("f", value)
            self._data[self.size] = tmp[3]
            self._data[self.size + 1] = tmp[2]
            self._data[self.size + 2] = tmp[1]
            self._data[self.size + 3] = tmp[0]

    setFloat = _deprecated_method(set_float, "setFloat", "set_float")

    @_canonical_api("setDouble", "set_double", "instance", {}, "method")
    def set_double(self, value, index=None):
        """Update the configured double value."""
        if index is None:
            self.set_double(value, self.size)
            self.size += 8
        else:
            if index + 8 >= self.capacity:
                self.capacity = index + self.__ARRAY_CAPACITY
            tmp = struct.pack("d", value)
            # Swap bytes.
            self._data[self.size] = tmp[7]
            self._data[self.size + 1] = tmp[6]
            self._data[self.size + 2] = tmp[5]
            self._data[self.size + 3] = tmp[4]
            self._data[self.size + 4] = tmp[3]
            self._data[self.size + 5] = tmp[2]
            self._data[self.size + 6] = tmp[1]
            self._data[self.size + 7] = tmp[0]

    setDouble = _deprecated_method(set_double, "setDouble", "set_double")

    @_canonical_api("getUInt8", "get_uint8", "instance", {}, "method")
    def get_uint8(self, index=None):
        """Return the current uint8 value."""
        readIndex = self.position if index is None else index
        if readIndex + 1 > self.size:
            raise GXDLMSInsufficientDataException(1, self.size - readIndex)
        if index is None:
            index = self.position
            value = self._data[index] & 0xFF
            value = value % 2**8
            self.position += 1
            return value
        value = self._data[index] & 0xFF
        value = value % 2**8
        return value

    getUInt8 = _deprecated_method(get_uint8, "getUInt8", "get_uint8")

    @_canonical_api("getInt8", "get_int8", "instance", {}, "method")
    def get_int8(self, index=None):
        """Return the current int8 value."""
        readIndex = self.position if index is None else index
        if readIndex + 1 > self.size:
            raise GXDLMSInsufficientDataException(1, self.size - readIndex)
        if index is None:
            index = self.position
            value = self._data[index]
            value = (value + 2**7) % 2**8 - 2**7
            self.position += 1
            return value
        value = self._data[index]
        value = (value + 2**7) % 2**8 - 2**7
        return value

    getInt8 = _deprecated_method(get_int8, "getInt8", "get_int8")

    @_canonical_api("getUInt16", "get_uint16", "instance", {}, "method")
    def get_uint16(self, index=None):
        """Return the current uint16 value."""
        readIndex = self.position if index is None else index
        if readIndex + 2 > self.size:
            raise GXDLMSInsufficientDataException(2, self.size - readIndex)
        if index is None:
            index = self.position
            value = ((self._data[index] & 0xFF) << 8) | (self._data[index + 1] & 0xFF)
            value = value % 2**16
            self.position += 2
            return value
        value = ((self._data[index] & 0xFF) << 8) | (self._data[index + 1] & 0xFF)
        value = value % 2**16
        return value

    getUInt16 = _deprecated_method(get_uint16, "getUInt16", "get_uint16")

    @_canonical_api("getInt16", "get_int16", "instance", {}, "method")
    def get_int16(self):
        """Return the current int16 value."""
        return (self.get_uint16() + 2**15) % 2**16 - 2**15

    getInt16 = _deprecated_method(get_int16, "getInt16", "get_int16")

    @_canonical_api("getInt32", "get_int32", "instance", {}, "method")
    def get_int32(self, index=None):
        """Return the current int32 value."""
        readIndex = self.position if index is None else index
        if readIndex + 4 > self.size:
            raise GXDLMSInsufficientDataException(4, self.size - readIndex)
        if index is None:
            index = self.position
            value = (
                (self._data[index] & 0xFF) << 24
                | (self._data[index + 1] & 0xFF) << 16
                | (self._data[index + 2] & 0xFF) << 8
                | (self._data[index + 3] & 0xFF)
            )
            value = (value + 2**31) % 2**32 - 2**31
            self.position += 4
            return value

        value = (
            (self._data[index] & 0xFF) << 24
            | (self._data[index + 1] & 0xFF) << 16
            | (self._data[index + 2] & 0xFF) << 8
            | (self._data[index + 3] & 0xFF)
        )
        value = (value + 2**31) % 2**32 - 2**31
        return value

    getInt32 = _deprecated_method(get_int32, "getInt32", "get_int32")

    @_canonical_api("getUInt32", "get_uint32", "instance", {}, "method")
    def get_uint32(self, index=None):
        """Return the current uint32 value."""
        readIndex = self.position if index is None else index
        if readIndex + 4 > self.size:
            raise GXDLMSInsufficientDataException(4, self.size - readIndex)
        if index is None:
            index = self.position
            self.position += 4
        value = self._data[index] & 0xFF
        value = value << 24
        value |= (self._data[index + 1] & 0xFF) << 16
        value |= (self._data[index + 2] & 0xFF) << 8
        value |= self._data[index + 3] & 0xFF
        value = value % 2**32
        return value

    getUInt32 = _deprecated_method(get_uint32, "getUInt32", "get_uint32")

    @_canonical_api("getFloat", "get_float", "instance", {}, "method")
    def get_float(self):
        """Return the current float value."""
        tmp = bytearray(4)
        self.get(tmp)
        # Swap bytes.
        tmp2 = tmp[0]
        tmp[0] = tmp[3]
        tmp[3] = tmp2
        tmp2 = tmp[1]
        tmp[1] = tmp[2]
        tmp[2] = tmp2
        return struct.unpack("f", tmp)[0]

    getFloat = _deprecated_method(get_float, "getFloat", "get_float")

    @_canonical_api("getDouble", "get_double", "instance", {}, "method")
    def get_double(self):
        """Return the current double value."""
        tmp = bytearray(8)
        self.get(tmp)
        # Swap bytes.
        tmp2 = tmp[0]
        tmp[0] = tmp[7]
        tmp[7] = tmp2
        tmp2 = tmp[1]
        tmp[1] = tmp[6]
        tmp[6] = tmp2
        tmp2 = tmp[2]
        tmp[2] = tmp[5]
        tmp[5] = tmp2
        tmp2 = tmp[3]
        tmp[3] = tmp[4]
        tmp[4] = tmp2
        return struct.unpack("d", tmp)[0]

    getDouble = _deprecated_method(get_double, "getDouble", "get_double")

    @_canonical_api("getInt64", "get_int64", "instance", {}, "method")
    def get_int64(self, index=None):
        """Return the current int64 value."""
        readIndex = self.position if index is None else index
        if readIndex + 8 > self.size:
            raise GXDLMSInsufficientDataException(8, self.size - readIndex)
        if index is None:
            index = self.position
            self.position += 8
        value = ((self._data[index] & 0xFF)) << 56
        value |= ((self._data[index + 1] & 0xFF)) << 48
        value |= ((self._data[index + 2] & 0xFF)) << 40
        value |= ((self._data[index + 3] & 0xFF)) << 32
        value |= ((self._data[index + 4] & 0xFF)) << 24
        value |= (self._data[index + 5] & 0xFF) << 16
        value |= (self._data[index + 6] & 0xFF) << 8
        value |= self._data[index + 7] & 0xFF
        value = (value + 2**63) % 2**64 - 2**63
        return value

    getInt64 = _deprecated_method(get_int64, "getInt64", "get_int64")

    @_canonical_api("getUInt64", "get_uint64", "instance", {}, "method")
    def get_uint64(self, index=None):
        """Return the current uint64 value."""
        value = self.get_int64(index)
        return value % 2**64

    getUInt64 = _deprecated_method(get_uint64, "getUInt64", "get_uint64")

    #
    #      Check is byte buffer ASCII string.
    #
    #      @param value
    #                 Byte array.
    # Is ASCII string.
    #
    @classmethod
    @_canonical_api("isAsciiString", "is_ascii_string", "class", {}, "method")
    def is_ascii_string(cls, value):
        # pylint: disable=too-many-boolean-expressions
        """Check is byte buffer ASCII string. Byte array. Is ASCII string."""
        if value:
            for it in value:
                if (
                    (it < 32 or it > 127)
                    and it != "\r"
                    and it != "\n"
                    and it != "\t"
                    and it != 0
                ):
                    return False
        return True

    isAsciiString = _deprecated_method(
        is_ascii_string, "isAsciiString", "is_ascii_string"
    )

    @_canonical_api("getString", "get_string", "instance", {}, "method")
    def get_string(self, index, count=None):
        """Return the current string value."""
        if index is None and count is None:
            tmp = self._data[0 : self.size]
            if self.is_ascii_string(tmp):
                str_ = tmp.decode("utf-8").rstrip("\x00")
            else:
                str_ = self.hex(tmp)
            self.position += count
            return str_

        if index + count > self.size:
            raise GXDLMSInsufficientDataException(count, self.size - index)
        tmp = self._data[index : index + count]
        if self.is_ascii_string(tmp):
            return tmp.decode("utf-8").rstrip("\x00")
        return self.hex(tmp)

    getString = _deprecated_method(get_string, "getString", "get_string")

    def set(self, value, index=None, count=None):
        # pylint: disable=protected-access
        if isinstance(value, str):
            value = value.encode()
        if value:
            if index is None:
                if isinstance(value, GXByteBuffer):
                    index = value.position
                else:
                    index = 0
            if count is None:
                count = len(value) - index
            if isinstance(value, GXByteBuffer):
                self.set(value._data, index, count)
                value.position = index + count
            elif value and count != 0:
                if self.size + count > self.capacity:
                    self.capacity = self.size + count + self.__ARRAY_CAPACITY
                self._data[self.size : self.size + count] = value[index : index + count]
                self.size += count

    def get(self, target):
        len1 = len(target)
        if self.size - self.position < len1:
            raise GXDLMSInsufficientDataException(len1, self.size - self.position)
        index = 0
        for index in range(0, len1):
            target[index] = self._data[self.position]
            self.position = self.position + 1

    #
    #      Compares, whether two given arrays are similar starting from current
    #      position.
    #
    #      @param arr
    #                 Array to compare.
    # True, if arrays are similar.  False, if the arrays differ.
    #
    def compare(self, arr):
        len1 = len(arr)
        if not arr or (self.size - self.position < len1):
            return False
        bytes_ = bytearray(len1)
        self.get(bytes_)
        ret = arr == bytes_
        if not ret:
            self.position -= len1
        return ret

    #
    #      Reverses the order of the given array.
    #
    def reverse(self):
        first = self.position
        last = self.size - 1
        tmp = int()
        while last > first:
            tmp = self._data[last]
            self._data[last] = self._data[first]
            self._data[first] = tmp
            last -= 1
            first += 1

    #
    #      Push the given hex string as byte array into this buffer at the
    #      current
    #      position, and then increments the position.
    #
    #      @param value
    #                 Byte array to add.
    #      @param index
    #                 Byte index.
    #      @param count
    #                 Byte count.
    #
    @_canonical_api("setHexString", "set_hex_string", "instance", {}, "method")
    def set_hex_string(self, value, index=0, count=None):
        """Push the given hex string as byte array into this buffer at the current position, and then increments the position. Byte array to add. Byte index. Byte count."""
        tmp = self.hex_to_bytes(value)
        if count is None:
            count = len(tmp)
        self.set(tmp, index, count)

    setHexString = _deprecated_method(set_hex_string, "setHexString", "set_hex_string")

    def __str__(self):
        return self.hex(self._data, True, 0, self.size)

    #
    #      Get remaining data.
    #
    # Remaining data as byte array.
    #
    def remaining(self):
        """Return a mutable byte array containing the unread portion of the buffer."""
        return self.sub_array(self.position, self.size - self.position)

    #
    #      Get remaining data as a hex string.
    #
    #      @param addSpace
    #                 Add space between bytes.
    # Remaining data as a hex string.
    #
    @_canonical_api(
        "remainingHexString",
        "remaining_hex_string",
        "instance",
        {"addSpace": "add_space"},
        "method",
    )
    def remaining_hex_string(self, add_space=True):
        """Get remaining data as a hex string. Add space between bytes. Remaining data as a hex string."""
        return self.hex(self._data, add_space, self.position, self.size - self.position)

    remainingHexString = _deprecated_method(
        remaining_hex_string, "remainingHexString", "remaining_hex_string"
    )

    #
    #      Get data as hex string.
    #
    #      @param addSpace
    #                 Add space between bytes.
    #      @param index
    #                 Byte index.
    #      @param count
    #                 Byte count.
    # Data as hex string.
    #
    @_canonical_api("toHex", "to_hex", "instance", {"addSpace": "add_space"}, "method")
    def to_hex(self, add_space=True, index=0, count=None):
        """Get data as hex string. Add space between bytes. Byte index. Byte count. Data as hex string."""
        if count is None:
            count = len(self) - index
        return self.hex(self._data, add_space, index, count)

    toHex = _deprecated_method(to_hex, "toHex", "to_hex")

    # Convert char hex value to byte value.
    @classmethod
    def ___getValue(cls, c):
        # Id char.
        if c.islower():
            c = c.upper()
        pos = GXByteBuffer.__HEX_ARRAY.find(c)
        if pos == -1:
            raise Exception("Invalid hex string")
        return pos

    @classmethod
    @_canonical_api("hexToBytes", "hex_to_bytes", "class", {}, "method")
    def hex_to_bytes(cls, value):
        """Convert string to byte array.
        value: Hex string.
        Returns byte array."""
        buff = bytearray()
        if value:
            lastValue = -1
            for ch in value:
                if ch != " " and ch != "-":
                    if lastValue == -1:
                        lastValue = GXByteBuffer.___getValue(ch)
                    elif lastValue != -1:
                        buff.append(
                            lastValue << GXByteBuffer.__NIBBLE
                            | GXByteBuffer.___getValue(ch)
                        )
                        lastValue = -1
                elif lastValue != -1:
                    buff.append(GXByteBuffer.___getValue(ch))
                    lastValue = -1
        return buff

    hexToBytes = _deprecated_method(hex_to_bytes, "hexToBytes", "hex_to_bytes")

    @classmethod
    @_keyword_aliases({"addSpace": "add_space"})
    def hex(cls, value, add_space=True, index=0, count=None):
        """Convert byte array to hex string."""
        # Return empty string if array is empty.
        if not value:
            return ""
        hexChars = ""
        # Python 2.7 handles bytes as a string array. It's changed to bytearray.
        if sys.version_info < (3, 0) and not isinstance(value, bytearray):
            value = bytearray(value)
        if count is None:
            count = len(value)
        for it in value[index : index + count]:
            hexChars += GXByteBuffer.__HEX_ARRAY[it >> GXByteBuffer.__NIBBLE]
            hexChars += GXByteBuffer.__HEX_ARRAY[it & GXByteBuffer.__LOW_BYTE_PART]
            if add_space:
                hexChars += " "
        return hexChars.strip()
