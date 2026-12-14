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
"""Public protocol APIs for GXReplyData; obsolete spellings remain compatible."""

from ._api_migration import (
    _canonical_api,
    _deprecated_method,
    _keyword_aliases,
    _migrated_attribute,
)

from .GXByteBuffer import GXByteBuffer
from .enums import DataType, RequestTypes, Command
from .GXDLMSException import GXDLMSException


# pylint: disable=bad-option-value,old-style-class,too-few-public-methods,too-many-instance-attributes
class GXReplyData:
    #
    #      Constructor.
    #
    #      @param more
    #                 Is more data available.
    #      @param cmd
    #                 Received command.
    #      @param buff
    #                 Received data.
    #      @param forComplete
    #                 Is frame complete.
    #      @param err
    #                 Received error ID.
    # pylint: disable=too-many-arguments
    """Protocol state and operations for GXReplyData."""

    @_keyword_aliases({"forComplete": "for_complete"})
    def __init__(
        self,
        more=RequestTypes.NONE,
        cmd=Command.NONE,
        buff=None,
        for_complete=False,
        err=0,
    ):
        # Is more data available.
        """Initialize GXReplyData with the supplied configuration."""
        self.more_data = more
        # Received command.
        self.command = cmd
        # Received data.
        self.data = buff
        if not self.data:
            self.data = GXByteBuffer()
        # Is frame complete.
        self.complete = for_complete
        # Received error.
        self.error = err
        self.value = None
        # Is received frame echo.
        self.echo = False
        # Received command type.
        self.command_type = 0
        # HDLC frame ID.
        self.frame_id = 0
        # Read value.
        self.data_value = None
        # Expected count of element in the array.
        self.total_count = 0
        # Last read position.  This is used in peek to solve how far data
        # is read.
        self.read_position = 0
        # Packet length.
        self.packet_length = 0
        # Try get value.
        self.peek = False
        # Cipher index is position where data is decrypted.
        self.cipher_index = 0
        # Data notification date time.
        self.time = None
        # XML settings.
        self.xml = None
        # Invoke ID.
        self.invoke_id = 0
        # GBT block number.
        self.block_number = 0
        # GBT block number ACK.
        self.block_number_ack = 0
        # Is GBT streaming in use.
        self.streaming = False
        # GBT Window size.  This is for internal use.
        self.gbt_window_size = 0
        # Client address of the notification message.  Notification
        # message sets
        # this.
        self.target_address = 0
        # Server address of the notification message.  Notification
        # message sets
        # this.
        self.source_address = 0
        # Gateway information.
        self.gateway = None
        # Data type.
        self.value_type = DataType.NONE
        self.ciphered_command = Command.NONE

    def clear(self):
        """ "
        Reset data values to default.
        """
        self.more_data = RequestTypes.NONE
        self.command = Command.NONE
        self.command_type = 0
        self.data.capacity = 0
        self.complete = False
        self.error = 0
        self.total_count = 0
        self.data_value = None
        self.read_position = 0
        self.packet_length = 0
        self.value_type = DataType.NONE
        self.cipher_index = 0
        self.ciphered_command = 0
        self.time = None
        if self.xml:
            self.xml.xml = ""
        self.invoke_id = 0
        self.value = None

    @_canonical_api("isMoreData", "is_more_data", "instance", {}, "method")
    def is_more_data(self):
        """Is more data available."""
        return self.more_data != RequestTypes.NONE and self.error == 0

    isMoreData = _deprecated_method(is_more_data, "isMoreData", "is_more_data")

    #
    # Is notify message.
    #
    @_canonical_api("isNotify", "is_notify", "instance", {}, "method")
    def is_notify(self):
        """Report whether notify."""
        return self.command in (
            Command.EVENT_NOTIFICATION,
            Command.DATA_NOTIFICATION,
            Command.INFORMATION_REPORT,
        )

    isNotify = _deprecated_method(is_notify, "isNotify", "is_notify")

    #
    #      Is frame complete.
    #
    # Returns true if frame is complete or false if bytes is
    #      missing.
    #
    @_canonical_api("isComplete", "is_complete", "instance", {}, "method")
    def is_complete(self):
        """Is frame complete. Returns true if frame is complete or false if bytes is missing."""
        return self.complete

    isComplete = _deprecated_method(is_complete, "isComplete", "is_complete")

    #
    #      Get Received error.  Value is zero if no error has occurred.
    #
    # Received error.
    #
    @_canonical_api("getError", "get_error", "instance", {}, "method")
    def get_error(self):
        """Get Received error.  Value is zero if no error has occurred. Received error."""
        return self.error

    getError = _deprecated_method(get_error, "getError", "get_error")

    @_canonical_api("getErrorMessage", "get_error_message", "instance", {}, "method")
    def get_error_message(self):
        """Return the current error message value."""
        return GXDLMSException.get_description(self.error)

    getErrorMessage = _deprecated_method(
        get_error_message, "getErrorMessage", "get_error_message"
    )

    #
    #      Get total count of element in the array.  If this method is used
    #      peek must
    #      be set true.
    #
    # Count of element in the array.
    #      @see #setPeek
    #      @see #getCount
    #
    @_canonical_api("getTotalCount", "get_total_count", "instance", {}, "method")
    def get_total_count(self):
        """Get total count of element in the array.  If this method is used peek must be set true. Count of element in the array."""
        return self.total_count

    getTotalCount = _deprecated_method(
        get_total_count, "getTotalCount", "get_total_count"
    )

    #
    #      Get count of read elements.  If this method is used peek must be set
    #      true.
    #
    # Count of read elements.
    #      @see #setPeek
    #      @see #getTotalCount
    #
    @_canonical_api("getCount", "get_count", "instance", {}, "method")
    def get_count(self):
        """Get count of read elements.  If this method is used peek must be set true. Count of read elements."""
        if isinstance(self.data_value, list):
            return len(self.data_value)
        return 0

    getCount = _deprecated_method(get_count, "getCount", "get_count")

    #
    # Is GBT streaming.
    #
    @_canonical_api("isStreaming", "is_streaming", "instance", {}, "method")
    def is_streaming(self):
        """Report whether streaming."""
        return (
            (self.more_data & RequestTypes.FRAME) == 0
            and self.streaming
            and (self.block_number_ack * self.gbt_window_size) + 1 > self.block_number
        )

    isStreaming = _deprecated_method(is_streaming, "isStreaming", "is_streaming")

    def __str__(self):
        if self.xml:
            return str(self.xml)
        if self.data is None:
            return ""
        return str(self.data)

    block_number, blockNumber = _migrated_attribute("blockNumber", "block_number")
    block_number_ack, blockNumberAck = _migrated_attribute(
        "blockNumberAck", "block_number_ack"
    )
    cipher_index, cipherIndex = _migrated_attribute("cipherIndex", "cipher_index")
    ciphered_command, cipheredCommand = _migrated_attribute(
        "cipheredCommand", "ciphered_command"
    )
    command_type, commandType = _migrated_attribute("commandType", "command_type")
    data_value, dataValue = _migrated_attribute("dataValue", "data_value")
    frame_id, frameId = _migrated_attribute("frameId", "frame_id")
    gbt_window_size, gbtWindowSize = _migrated_attribute(
        "gbtWindowSize", "gbt_window_size"
    )
    invoke_id, invokeId = _migrated_attribute("invokeId", "invoke_id")
    more_data, moreData = _migrated_attribute("moreData", "more_data")
    packet_length, packetLength = _migrated_attribute("packetLength", "packet_length")
    read_position, readPosition = _migrated_attribute("readPosition", "read_position")
    source_address, sourceAddress = _migrated_attribute(
        "sourceAddress", "source_address"
    )
    target_address, targetAddress = _migrated_attribute(
        "targetAddress", "target_address"
    )
    total_count, totalCount = _migrated_attribute("totalCount", "total_count")
    value_type, valueType = _migrated_attribute("valueType", "value_type")
