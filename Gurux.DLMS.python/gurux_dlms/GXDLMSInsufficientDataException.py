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
"""Public protocol APIs for GXDLMSInsufficientDataException; obsolete spellings remain compatible."""

from ._api_migration import _keyword_aliases, _migrated_attribute


class GXDLMSInsufficientDataException(Exception):
    """The available data is shorter than required for parsing."""

    @_keyword_aliases(
        {"expectedLength": "expected_length", "actualLength": "actual_length"}
    )
    def __init__(self, expected_length, actual_length):
        """Initialize GXDLMSInsufficientDataException with the supplied configuration."""
        super().__init__(
            f"Insufficient data. Expected {expected_length} bytes, "
            f"but only {actual_length} bytes are available."
        )
        self.expected_length = expected_length
        self.actual_length = actual_length

    actual_length, actualLength = _migrated_attribute("actualLength", "actual_length")
    expected_length, expectedLength = _migrated_attribute(
        "expectedLength", "expected_length"
    )
