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
"""Public protocol APIs for GXDLMSSecureNotify; obsolete spellings remain compatible."""

from .._api_migration import _keyword_aliases

from ..GXDLMSNotify import GXDLMSNotify
from ..GXCiphering import GXCiphering


#  This class is used to send data notify and push messages to the clients.
#
class GXDLMSSecureNotify(GXDLMSNotify):
    #
    #      * Constructor.
    #      *
    #      * @param useLogicalNameReferencing
    #      *            Is Logical Name referencing used.
    #      * @param clientAddress
    #      *            Server address.
    #      * @param serverAddress
    #      *            Client address.
    #      * @param interfaceType
    #      *            Object type.
    #
    """Protocol state and operations for GXDLMSSecureNotify."""

    @_keyword_aliases(
        {
            "useLogicalNameReferencing": "use_logical_name_referencing",
            "clientAddress": "client_address",
            "serverAddress": "server_address",
            "interfaceType": "interface_type",
        }
    )
    def __init__(
        self,
        use_logical_name_referencing,
        client_address,
        server_address,
        interface_type,
    ):
        # pylint:disable=super-with-arguments
        """Initialize GXDLMSSecureNotify with the supplied configuration."""
        super(GXDLMSSecureNotify, self).__init__(
            use_logical_name_referencing, client_address, server_address, interface_type
        )
        self.settings.register_cipher(GXCiphering("ABCDEFGH".encode()))

    def __getCiphering(self):
        return self.settings.cipher

    # Ciphering.
    ciphering = property(__getCiphering)
