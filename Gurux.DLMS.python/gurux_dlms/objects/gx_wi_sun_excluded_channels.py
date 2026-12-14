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
"""Typed fields for the GXWiSunExcludedChannels COSEM structure."""

from ..internal._GXLocalizer import _GXLocalizer

from ._cosem_support import _CosemStructure, _alias
from ..enums import DataType
from .gx_wi_sun_channel_range import GXWiSunChannelRange


class GXWiSunExcludedChannels(_CosemStructure):
    """Mutable protocol record; fields follow the .NET reference wire order."""

    _FIELDS = (
        ("mask", "Mask", DataType.BITSTRING),
        ("ranges", "Ranges", ("array", GXWiSunChannelRange)),
    )
    """Ordered field names, XML tags and AXDR type descriptors."""

    def __init__(self) -> None:
        """Initialize an independent record with the protocol defaults."""
        self.mask = None
        self.ranges = None

    _CHOICE = True
    """The value is null-data, a bit string, or a range-list structure."""

    def to_value(self, version=1):
        """Encode the selected exclusion alternative without losing bit length.

        Raises ValueError if both alternatives are set or more than 127 ranges
        are present. An empty range list remains distinct from null-data.
        """
        from ._cosem_support import _native, _structure

        if self.mask is not None and self.ranges is not None:
            raise ValueError(
                _GXLocalizer.gettext(
                    "Only one excluded-channel alternative may be set."
                )
            )
        if self.mask is not None:
            return _native(DataType.BITSTRING, self.mask)
        if self.ranges is None:
            return None
        if len(self.ranges) > 127:
            raise ValueError(_GXLocalizer.gettext("Too many excluded-channel ranges."))
        return _structure(
            [
                _native(DataType.INT8, len(self.ranges)),
                _native(("array", GXWiSunChannelRange), self.ranges),
            ]
        )

    @classmethod
    def from_value(cls, value, settings=None):
        """Restore the selected alternative and validate its declared range count."""
        from ._cosem_support import _convert
        from ..GXBitString import GXBitString

        result = cls()
        if isinstance(value, (str, GXBitString)):
            result.mask = _convert(DataType.BITSTRING, value)
        elif value is not None:
            fields = _convert(
                ("structure", (DataType.INT8, ("array", GXWiSunChannelRange))),
                value,
                settings,
            )
            if fields[0] != len(fields[1]):
                raise ValueError(
                    _GXLocalizer.gettext("Excluded-channel range count does not match.")
                )
            result.ranges = fields[1]
        return result
