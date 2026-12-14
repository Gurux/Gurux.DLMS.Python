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
from .enums.MaximumStringLength import MaximumStringLength


class GXV44CompressionOptions:
    """V.44 dictionary and coding parameters."""

    def __init__(self):
        self.default_codeword_size = 6
        self.default_ordinal_size = 7
        self.max_codewords = 1024
        self.maximum_string_length = MaximumStringLength.VALUE_255
        self.history_limit = 3072

    @property
    def default_codeword_size(self):
        return self._codeword_size

    @default_codeword_size.setter
    def default_codeword_size(self, value):
        if not 6 <= value <= 120:
            raise ValueError("Codeword size must be between 6 and 120.")
        self._codeword_size = value

    @property
    def default_ordinal_size(self):
        return self._ordinal_size

    @default_ordinal_size.setter
    def default_ordinal_size(self, value):
        if not 7 <= value <= 8:
            raise ValueError("Ordinal size must be 7 or 8.")
        self._ordinal_size = value
