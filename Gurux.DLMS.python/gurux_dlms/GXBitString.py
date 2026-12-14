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
"""Public protocol APIs for GXBitString; obsolete spellings remain compatible."""

from ._api_migration import _canonical_api, _deprecated_method, _deprecated_property


class GXBitString:
    # pylint: disable=import-outside-toplevel
    """Protocol state and operations for GXBitString."""

    def __init__(self, value=None, pad_count=None):
        """Initialize independent protocol state using the supplied configuration."""
        from .internal._GXCommon import _GXCommon

        self.__padBits = 0
        self.value = bytearray()

        if isinstance(value, str):
            self.pad_bits = 8 - (len(value) % 8)
            if self.pad_bits == 8:
                self.pad_bits = 0
            bit_str = value + "0" * self.pad_bits
            self.value = bytearray(
                int(bit_str[i : i + 8], 2) for i in range(0, len(bit_str), 8)
            )

        elif isinstance(value, (bytes, bytearray)) and pad_count is not None:
            if pad_count < 0 or pad_count > 7:
                raise ValueError("PadCount must be in the range 0 to 7")
            self.value = bytearray(value)
            self.pad_bits = pad_count

        elif isinstance(value, (bytes, bytearray)):
            if len(value) == 0:
                raise ValueError("value cannot be empty")
            self.pad_bits = value[0]
            if self.pad_bits < 0 or self.pad_bits > 7:
                raise ValueError("PadCount must be in the range 0 to 7")
            self.value = bytearray(value[1:])

        elif isinstance(value, int) and pad_count is not None:
            self.pad_bits = pad_count % 8
            length = (pad_count // 8) + (1 if self.pad_bits else 0)
            self.value = bytearray()
            for _ in range(length):
                self.value.append(_GXCommon.swap_bits(value & 0xFF))
                value >>= 8

    @property
    @_canonical_api("padBits", "pad_bits_legacy", "instance", {}, "fget")
    def pad_bits_legacy(self):
        """Number of extra bits at the end of the string."""
        return self.__padBits

    padBits = _deprecated_property(pad_bits_legacy, "padBits", "pad_bits_legacy")

    @property
    def length(self):
        return 0 if not self.value else (8 * len(self.value)) - self.pad_bits

    def __str__(self):
        """Return the existing textual representation of this protocol value."""
        return self.to_string(False)

    # pylint: disable=import-outside-toplevel
    @_canonical_api("toString", "to_string", "instance", {}, "method")
    def to_string(self, show_bits=False):
        """Execute the to string operation using the supplied protocol state."""
        from .internal._GXCommon import _GXCommon

        if not self.value:
            return ""
        bits = "".join(_GXCommon.to_bit_string(byte, 8) for byte in self.value)
        bits = bits[: len(bits) - self.pad_bits]

        return f"{len(bits)} bit {bits}" if show_bits else bits

    toString = _deprecated_method(to_string, "toString", "to_string")

    @_canonical_api("toInteger", "to_integer", "instance", {}, "method")
    def to_integer(self):
        """Execute the to integer operation using the supplied protocol state."""
        from .internal._GXCommon import _GXCommon

        result = 0
        pos = 0
        for byte in self.value:
            result |= _GXCommon.swap_bits(byte) << pos
            pos += 8
        return result

    toInteger = _deprecated_method(to_integer, "toInteger", "to_integer")
