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
"""Public protocol APIs for GXDLMSImageActivateInfo; obsolete spellings remain compatible."""

from ..GXByteBuffer import GXByteBuffer


###Python 2 requires this
# pylint: disable=bad-option-value,old-style-class,too-few-public-methods
class GXDLMSImageActivateInfo:
    def __init__(self, size=0, identification=None, signature=None):
        """
        Constructor.

        size: Size.
        identification: Identification.
        signature: Signature.
        """
        self.size = size
        self.identification = identification
        self.signature = signature

    def __str__(self):
        """Return the existing textual representation of this protocol value."""
        sb = ""
        if GXByteBuffer.is_ascii_string(self.identification):
            sb += str(self.identification)
        else:
            sb += GXByteBuffer.hex(self.identification, True)
        sb += " "
        if GXByteBuffer.is_ascii_string(self.signature):
            sb += str(self.signature)
        else:
            sb += GXByteBuffer.hex(self.signature, True)
        sb += " "
        sb += str(self.size)
        return sb
