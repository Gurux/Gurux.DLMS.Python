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
"""Public protocol APIs for GXDLMSWeekProfile; obsolete spellings remain compatible."""

from ..GXByteBuffer import GXByteBuffer


###Python 2 requires this
# pylint: disable=bad-option-value,old-style-class
class GXDLMSWeekProfile:
    # pylint: disable=too-many-instance-attributes,too-few-public-methods
    def __init__(self):
        """Constructor."""
        self.name = None
        self.monday = 0
        self.tuesday = 0
        self.wednesday = 0
        self.thursday = 0
        self.friday = 0
        self.saturday = 0
        self.sunday = 0

    def __str__(self):
        """Return the existing textual representation of this protocol value."""
        if GXByteBuffer.is_ascii_string(self.name):
            tmp = self.name.decode("utf-8")
        else:
            tmp = GXByteBuffer.hex(self.name)
        return (
            tmp
            + " "
            + str(self.monday)
            + " "
            + str(self.tuesday)
            + " "
            + str(self.wednesday)
            + " "
            + str(self.thursday)
            + " "
            + str(self.friday)
            + " "
            + str(self.saturday)
            + " "
            + str(self.sunday)
        )
