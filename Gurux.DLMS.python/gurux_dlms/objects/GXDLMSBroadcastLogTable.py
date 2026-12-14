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
"""Public protocol APIs for GXDLMSBroadcastLogTable; obsolete spellings remain compatible."""

from .._api_migration import _canonical_api, _deprecated_property


class GXDLMSBroadcastLogTable:
    """
    Broadcast log table
    """

    __sourceAddress = None
    "Source address of a broadcast packet."

    __sequenceNumber = 0
    "The sequence number contained in the BC0 header"

    __validTime = None
    "Remaining time in minutes until when this entry in the broadcast log table is considered valid."

    @property
    @_canonical_api("sourceAddress", "source_address", "instance", {}, "fget")
    def source_address(self):
        """Source address of a broadcast packet."""
        return self.__sourceAddress

    @source_address.setter
    @_canonical_api("sourceAddress", "source_address", "instance", {}, "fset")
    def source_address(self, value):
        """Execute the source address operation using the supplied protocol state."""
        self.__sourceAddress = value

    sourceAddress = _deprecated_property(
        source_address, "sourceAddress", "source_address"
    )

    @property
    @_canonical_api("sequenceNumber", "sequence_number", "instance", {}, "fget")
    def sequence_number(self):
        """The sequence number contained in the BC0 header"""
        return self.__sequenceNumber

    @sequence_number.setter
    @_canonical_api("sequenceNumber", "sequence_number", "instance", {}, "fset")
    def sequence_number(self, value):
        """Execute the sequence number operation using the supplied protocol state."""
        self.__sequenceNumber = value

    sequenceNumber = _deprecated_property(
        sequence_number, "sequenceNumber", "sequence_number"
    )

    @property
    @_canonical_api("validTime", "valid_time", "instance", {}, "fget")
    def valid_time(self):
        """Remaining time in minutes until when this entry in the broadcast log table is considered valid."""
        return self.__validTime

    @valid_time.setter
    @_canonical_api("validTime", "valid_time", "instance", {}, "fset")
    def valid_time(self, value):
        """Execute the valid time operation using the supplied protocol state."""
        self.__validTime = value

    validTime = _deprecated_property(valid_time, "validTime", "valid_time")
