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
"""Public protocol APIs for GXTokenGatewayConfiguration; obsolete spellings remain compatible."""

from .._api_migration import _migrated_attribute


# pylint: disable=too-few-public-methods
class GXTokenGatewayConfiguration:
    """
    Online help:
    http://www.gurux.fi/Gurux.DLMS.Objects.GXDLMSAccount
    """

    # Constructor.
    def __init__(self):
        # Credit reference.
        """Initialize independent protocol state using the supplied configuration."""
        self.credit_reference = None
        # Token proportion.
        self.token_proportion = 0

    credit_reference, creditReference = _migrated_attribute(
        "creditReference", "credit_reference"
    )
    token_proportion, tokenProportion = _migrated_attribute(
        "tokenProportion", "token_proportion"
    )
