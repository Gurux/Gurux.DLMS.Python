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
"""Public protocol APIs for GXAuthentication; obsolete spellings remain compatible."""

from .._api_migration import _keyword_aliases, _migrated_attribute

from ..enums import Authentication


# pylint: disable=too-few-public-methods
class GXAuthentication:
    """
    Authentication class is used to give authentication information to the server.
    """

    @_keyword_aliases({"forType": "for_type", "forClientAddress": "for_client_address"})
    def __init__(self, for_type=Authentication.NONE, pw=None, for_client_address=0):
        """Constructor.
        for_type: Authentication type
        pw: Used password.
        for_client_address: Client Id."""

        self.type_ = for_type
        if pw:
            self.password = pw[0:]
        self.client_address = for_client_address

    def __str__(self):
        return str(self.type_)

    client_address, clientAddress = _migrated_attribute(
        "clientAddress", "client_address"
    )
