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
"""Public protocol APIs for GXDLMSLNParameters; obsolete spellings remain compatible."""

from ._api_migration import _api_slot, _api_value, _keyword_aliases, _migrated_attribute


from .enums.Command import Command
from .GetCommandType import GetCommandType


#
#  LN Parameters
# pylint: disable=too-many-instance-attributes, too-many-arguments, too-few-public-methods
class GXDLMSLNParameters:
    #
    # Constructor.
    #
    # forSettings: DLMS settings.
    # forInvokeId: Invoke ID.
    # forCommand: Command.
    # forCommandType: Command type.
    # forAttributeDescriptor: Attribute descriptor.
    # forData: Data.
    """Protocol state and operations for GXDLMSLNParameters."""

    @_keyword_aliases(
        {
            "forSettings": "for_settings",
            "forInvokeId": "for_invoke_id",
            "forCommand": "for_command",
            "forCommandType": "for_command_type",
            "forAttributeDescriptor": "for_attribute_descriptor",
            "forData": "for_data",
            "forStatus": "for_status",
        }
    )
    def __init__(
        self,
        for_settings,
        for_invoke_id,
        for_command,
        for_command_type,
        for_attribute_descriptor,
        for_data,
        for_status,
    ):
        # DLMS settings.
        """Initialize GXDLMSLNParameters with the supplied configuration."""
        self.settings = for_settings
        self.invoke_id = for_invoke_id
        self.block_index = _api_value(self.settings, "block_index", "blockIndex")
        self.block_number_ack = _api_value(
            self.settings, "block_number_ack", "blockNumberAck"
        )
        # DLMS Command.
        self.command = for_command
        # Request type.
        self.request_type = for_command_type
        # Attribute descriptor.
        self.attribute_descriptor = for_attribute_descriptor
        # Data.
        self.data = for_data
        # Send date and time.  This is used in Data notification messages.
        self.time = None
        # Reply status.
        self.status = for_status
        # Are there more data to send or more data to receive.
        self.multiple_blocks = for_settings.count != for_settings.index
        # Is this last block in send.
        self.last_block = for_settings.count == for_settings.index
        self.gbt_window_size = 1
        # Is GBT streaming used.
        self.streaming = False
        if self.settings:
            self.settings.command = for_command
            if (
                for_command == Command.GET_REQUEST
                and for_command_type != GetCommandType.NEXT_DATA_BLOCK
            ):
                _api_slot(self.settings, "command_type", "commandType").value = (
                    for_command_type
                )

    attribute_descriptor, attributeDescriptor = _migrated_attribute(
        "attributeDescriptor", "attribute_descriptor"
    )
    block_index, blockIndex = _migrated_attribute("blockIndex", "block_index")
    block_number_ack, blockNumberAck = _migrated_attribute(
        "blockNumberAck", "block_number_ack"
    )
    gbt_window_size, gbtWindowSize = _migrated_attribute(
        "gbtWindowSize", "gbt_window_size"
    )
    invoke_id, invokeId = _migrated_attribute("invokeId", "invoke_id")
    last_block, lastBlock = _migrated_attribute("lastBlock", "last_block")
    multiple_blocks, multipleBlocks = _migrated_attribute(
        "multipleBlocks", "multiple_blocks"
    )
    request_type, requestType = _migrated_attribute("requestType", "request_type")
