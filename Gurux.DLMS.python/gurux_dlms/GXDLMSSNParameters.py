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
"""Public protocol APIs for GXDLMSSNParameters; obsolete spellings remain compatible."""

from ._api_migration import _keyword_aliases, _migrated_attribute


# pylint: disable=too-many-instance-attributes,too-few-public-methods
class GXDLMSSNParameters:
    #
    # Constructor.
    #
    # @param forSettings
    #            DLMS settings.
    # @param forCommand
    #            Command.
    # @param forCommandType
    #            Command type.
    # @param forAttributeDescriptor
    # @param forData
    #            Attribute descriptor
    # Generated messages.
    #
    """Protocol state and operations for GXDLMSSNParameters."""

    @_keyword_aliases(
        {
            "forSettings": "for_settings",
            "forCommand": "for_command",
            "forCount": "for_count",
            "forCommandType": "for_command_type",
            "forAttributeDescriptor": "for_attribute_descriptor",
            "forData": "for_data",
        }
    )

    # pylint: disable=too-many-positional-arguments, too-many-arguments
    def __init__(
        self,
        for_settings,
        for_command,
        for_count,
        for_command_type,
        for_attribute_descriptor,
        for_data,
    ):
        # DLMS settings.
        """Initialize GXDLMSSNParameters with the supplied configuration."""
        self.settings = for_settings
        # Block index.
        self.block_index = self.settings.block_index
        # DLMS Command.
        self.command = for_command
        # Item Count.
        self.count = for_count
        # Request type.
        self.request_type = for_command_type
        # Attribute descriptor.
        self.attribute_descriptor = for_attribute_descriptor
        # Data.
        self.data = for_data
        # Are there more data to send or more data to receive.
        self.multiple_blocks = False
        # Send date and time. This is used in Data notification messages.
        self.time = None

    attribute_descriptor, attributeDescriptor = _migrated_attribute(
        "attributeDescriptor", "attribute_descriptor"
    )
    block_index, blockIndex = _migrated_attribute("blockIndex", "block_index")
    multiple_blocks, multipleBlocks = _migrated_attribute(
        "multipleBlocks", "multiple_blocks"
    )
    request_type, requestType = _migrated_attribute("requestType", "request_type")
