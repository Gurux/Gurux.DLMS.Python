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
"""Public protocol APIs for GXDLMSAccessItem; obsolete spellings remain compatible."""

from ._api_migration import _keyword_aliases

from .enums.AccessServiceCommandType import AccessServiceCommandType


#
# Access item is used to generate Access Service message.
#
class GXDLMSAccessItem:
    # pylint: disable=too-few-public-methods

    #
    # Constructor.
    #
    # @param commandType
    #            Command to execute.
    # @param targetObject
    #            COSEM target object.
    # @param attributeIndex
    #            Attribute index.
    #
    """Protocol state and operations for GXDLMSAccessItem."""

    @_keyword_aliases(
        {
            "commandType": "command_type",
            "targetObject": "target_object",
            "attributeIndex": "attribute_index",
        }
    )
    def __init__(self, command_type, target_object, attribute_index):
        """Initialize GXDLMSAccessItem with the supplied configuration."""
        if command_type == AccessServiceCommandType.GET:
            self.command = 1
        elif command_type == AccessServiceCommandType.SET:
            self.command = 2
        elif command_type == AccessServiceCommandType.ACTION:
            self.command = 3
        self.target = target_object
        self.index = attribute_index
