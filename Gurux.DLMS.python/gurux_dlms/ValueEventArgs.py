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
"""Public protocol APIs for ValueEventArgs; obsolete spellings remain compatible."""

from ._api_migration import _keyword_aliases, _migrated_attribute

from .enums import ErrorCode, DataType
from .GXDLMSSettings import GXDLMSSettings


# pylint: disable=bad-option-value,old-style-class,too-few-public-methods,too-many-instance-attributes
class ValueEventArgs:
    #
    # Constructor.
    #
    # @param s
    #            DLMS settings.
    # @param eventTarget
    #            Event target.
    # @param eventIndex
    #            Event index.
    # @param readSelector
    #            Optional read event selector.
    # @param forParameters
    #            Optional parameters.
    # pylint: disable=too-many-arguments
    """Protocol state and operations for ValueEventArgs."""

    @_keyword_aliases(
        {
            "eventTarget": "event_target",
            "eventIndex": "event_index",
            "readSelector": "read_selector",
            "forParameters": "for_parameters",
        }
    )
    def __init__(
        self, s, event_target, event_index, read_selector=0, for_parameters=None
    ):
        """Initialize ValueEventArgs with the supplied configuration."""
        if isinstance(s, GXDLMSSettings):
            self.settings = s
        else:
            self.settings = s.settings
        # Data type of the value.
        self.data_type = DataType.NONE
        # Target DLMS object
        self.target = event_target
        # Attribute index.
        self.index = event_index
        # Optional selector.
        self.selector = read_selector
        # Optional parameters.
        self.parameters = for_parameters
        # Object value.
        self.event_value = None
        # Is request handled.
        self.handled = False
        # Occurred error.
        self.error = ErrorCode.OK
        # Is action.  This is reserved for internal use.
        self.action = False
        # Is value max PDU size skipped when converting data to bytes.
        self.skip_max_pdu_size = False
        # Is reply handled as byte array or octect string.
        self.byte_array = False
        # Row to PDU is used with Profile Generic to tell how many rows are fit
        # to
        # one PDU.
        self.row_to_pdu = 0
        # Rows begin index.
        self.row_begin_index = 0
        # Rows end index.
        self.row_end_index = 0
        # DLMS server.
        self.server = None if isinstance(s, GXDLMSSettings) else s
        # Invoke ID.
        self.invoke_id = 0
        self.row_end_index = 0
        self.row_begin_index = 0

    byte_array, byteArray = _migrated_attribute("byteArray", "byte_array")
    data_type, dataType = _migrated_attribute("dataType", "data_type")
    event_value, eventValue = _migrated_attribute("eventValue", "event_value")
    invoke_id, invokeId = _migrated_attribute("invokeId", "invoke_id")
    row_begin_index, rowBeginIndex = _migrated_attribute(
        "rowBeginIndex", "row_begin_index"
    )
    row_end_index, rowEndIndex = _migrated_attribute("rowEndIndex", "row_end_index")
    row_to_pdu, rowToPdu = _migrated_attribute("rowToPdu", "row_to_pdu")
    skip_max_pdu_size, skipMaxPduSize = _migrated_attribute(
        "skipMaxPduSize", "skip_max_pdu_size"
    )
    # COSEM objects and the command handlers exchange the value through this name.
    value = property(lambda self: self.event_value, lambda self, value: setattr(self, 'event_value', value))
