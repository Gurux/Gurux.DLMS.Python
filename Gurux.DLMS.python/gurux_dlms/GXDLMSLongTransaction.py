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
"""Public protocol APIs for GXDLMSLongTransaction; obsolete spellings remain compatible."""

from ._api_migration import _keyword_aliases

from .GXByteBuffer import GXByteBuffer


# Long get or set information is saved here.
#
class GXDLMSLongTransaction:
    # pylint: disable=too-few-public-methods
    #
    # Constructor.
    #
    # @param forTargets
    #            Targets.
    # @param forCommand
    #            Command.
    # @param forData
    #            Data.
    #
    """Protocol state and operations for GXDLMSLongTransaction."""

    @_keyword_aliases(
        {
            "forTargets": "for_targets",
            "forCommand": "for_command",
            "forData": "for_data",
        }
    )
    def __init__(self, for_targets, for_command, for_data=None):
        # Targets.
        """Initialize GXDLMSLongTransaction with the supplied configuration."""
        self.targets = for_targets
        self.sign_response = False
        self.signed_request = False
        # Executed command.
        self.command = for_command
        # Extra data from PDU.
        self.data = GXByteBuffer()
        if for_data:
            self.data.set(for_data)
