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
"""Public protocol APIs for GXDLMSDisconnectControl; obsolete spellings remain compatible."""

from .._api_migration import (
    _api_value,
    _canonical_api,
    _deprecated_method,
    _migrated_attribute,
)

from .GXDLMSObject import GXDLMSObject
from .IGXDLMSBase import IGXDLMSBase
from ..enums import ErrorCode
from ..internal._GXCommon import _GXCommon
from ..enums import ObjectType, DataType
from .enums import ControlState, ControlMode
from ..internal._GXLocalizer import _GXLocalizer


# pylint: disable=too-many-instance-attributes
class GXDLMSDisconnectControl(GXDLMSObject, IGXDLMSBase):
    """
    Online help:
    http://www.gurux.fi/Gurux.DLMS.Objects.GXDLMSDisconnectControl
    """

    def __init__(self, ln=None, sn=0):
        """
        Constructor.

        ln : Logical Name of the object.
        sn : Short Name of the object.
        """
        GXDLMSObject.__init__(self, ObjectType.DISCONNECT_CONTROL, ln, sn)
        self.control_state = ControlState.DISCONNECTED
        self.control_mode = ControlMode.NONE
        self.output_state = False
        self.version = 1

    #
    # Forces the disconnect control object into 'disconnected' state if
    #      remote
    # disconnection is enabled.
    #
    @_canonical_api("remoteDisconnect", "remote_disconnect", "instance", {}, "method")
    def remote_disconnect(self, client):
        """Forces the disconnect control object into 'disconnected' state if remote disconnection is enabled."""
        return client.method(self, 1, int(0), DataType.INT8)

    remoteDisconnect = _deprecated_method(
        remote_disconnect, "remoteDisconnect", "remote_disconnect"
    )

    #
    # Forces the disconnect control object into the
    #      'ready_for_reconnection'
    # state if a direct remote reconnection is disabled.
    #
    @_canonical_api("remoteReconnect", "remote_reconnect", "instance", {}, "method")
    def remote_reconnect(self, client):
        """Forces the disconnect control object into the 'ready_for_reconnection' state if a direct remote reconnection is disabled."""
        return client.method(self, 2, int(0), DataType.INT8)

    remoteReconnect = _deprecated_method(
        remote_reconnect, "remoteReconnect", "remote_reconnect"
    )

    def manual_disconnect(self, client):
        """Build the version 2 manual disconnect request."""
        if self.version < 2:
            raise ValueError("Manual actions require Disconnect Control version 2.")
        return client.method(self, 3, int(0), DataType.INT8)

    def manual_reconnect(self, client):
        """Build the version 2 manual reconnect request."""
        if self.version < 2:
            raise ValueError("Manual actions require Disconnect Control version 2.")
        return client.method(self, 4, int(0), DataType.INT8)

    @_canonical_api("getValues", "get_values", "instance", {}, "method")
    def get_values(self):
        """Return native COSEM attribute values in protocol index order."""
        return [
            self.logical_name,
            self.output_state,
            self.control_state,
            self.control_mode,
        ]

    getValues = _deprecated_method(get_values, "getValues", "get_values")

    @_canonical_api(
        "getAttributeIndexToRead",
        "get_attribute_index_to_read",
        "instance",
        {},
        "method",
    )
    def get_attribute_index_to_read(self, all_):
        """Select readable attributes using the access flags and prior read state."""
        attributes = []
        #  LN is static and read only once.
        if all_ or not self.logical_name:
            attributes.append(1)
        #  OutputState
        if all_ or self.can_read(2):
            attributes.append(2)
        #  ControlState
        if all_ or self.can_read(3):
            attributes.append(3)
        #  ControlMode
        if all_ or self.can_read(4):
            attributes.append(4)
        return attributes

    getAttributeIndexToRead = _deprecated_method(
        get_attribute_index_to_read,
        "getAttributeIndexToRead",
        "get_attribute_index_to_read",
    )

    @_canonical_api(
        "getAttributeCount", "get_attribute_count", "instance", {}, "method"
    )
    def get_attribute_count(self):
        """Return the number of attributes supported by this object version."""
        return 4

    getAttributeCount = _deprecated_method(
        get_attribute_count, "getAttributeCount", "get_attribute_count"
    )

    @_canonical_api("getMethodCount", "get_method_count", "instance", {}, "method")
    def get_method_count(self):
        """Return the number of methods supported by this object version."""
        return 4 if self.version >= 2 else 2

    getMethodCount = _deprecated_method(
        get_method_count, "getMethodCount", "get_method_count"
    )

    @_canonical_api("getNames", "get_names", "instance", {}, "method")
    def get_names(self):
        """Return display labels in COSEM attribute-index order."""
        return (
            _GXLocalizer.gettext("Logical name"),
            _GXLocalizer.gettext("Output state"),
            _GXLocalizer.gettext("Control state"),
            _GXLocalizer.gettext("Control mode"),
        )

    getNames = _deprecated_method(get_names, "getNames", "get_names")

    @_canonical_api("getMethodNames", "get_method_names", "instance", {}, "method")
    def get_method_names(self):
        """Return display labels in COSEM method-index order."""
        return (
            _GXLocalizer.gettext("Remote disconnect"),
            _GXLocalizer.gettext("Remote reconnect"),
        ) + ((_GXLocalizer.gettext("Manual disconnect"),
              _GXLocalizer.gettext("Manual reconnect")) if self.version >= 2 else ())

    getMethodNames = _deprecated_method(
        get_method_names, "getMethodNames", "get_method_names"
    )

    @_canonical_api("getDataType", "get_data_type", "instance", {}, "method")
    def get_data_type(self, index):
        """Return the DLMS wire type of the requested attribute or value."""
        if index == 1:
            ret = DataType.OCTET_STRING
        elif index == 2:
            ret = DataType.BOOLEAN
        elif index == 3:
            ret = DataType.ENUM
        elif index == 4:
            ret = DataType.ENUM
        else:
            raise ValueError("getDataType failed. Invalid attribute index.")
        return ret

    getDataType = _deprecated_method(get_data_type, "getDataType", "get_data_type")

    @_canonical_api("getValue", "get_value", "instance", {}, "method")
    def get_value(self, settings, e):
        """Read the requested COSEM attribute and report invalid access in the event."""
        if e.index == 1:
            return _GXCommon.logical_name_to_bytes(self.logical_name)
        if e.index == 2:
            return self.output_state
        if e.index == 3:
            return self.control_state
        if e.index == 4:
            return self.control_mode
        e.error = ErrorCode.READ_WRITE_DENIED
        return None

    getValue = _deprecated_method(get_value, "getValue", "get_value")

    @_canonical_api("setValue", "set_value", "instance", {}, "method")
    def set_value(self, settings, e):
        """Assign a decoded COSEM attribute and report invalid access in the event."""
        if e.index == 1:
            self.logical_name = _GXCommon.to_logical_name(e.value)
        elif e.index == 2:
            if e.value is None:
                self.output_state = False
            else:
                self.output_state = e.value
        elif e.index == 3:
            # pylint: disable=bad-option-value,redefined-variable-type
            if e.value is None:
                self.control_state = ControlState.DISCONNECTED
            else:
                self.control_state = e.value
        elif e.index == 4:
            # pylint: disable=bad-option-value,redefined-variable-type
            if e.value is None:
                self.control_mode = ControlMode.NONE
            else:
                self.control_mode = e.value
        else:
            e.error = ErrorCode.READ_WRITE_DENIED

    setValue = _deprecated_method(set_value, "setValue", "set_value")

    def load(self, reader):
        """Restore COSEM attributes from the supplied Gurux XML reader."""
        self.output_state = (
            _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )("OutputState")
            != 0
        )
        self.control_state = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("ControlState")
        self.control_mode = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("ControlMode")

    def save(self, writer):
        """Write the current COSEM attributes to the supplied Gurux XML writer."""
        _api_value(writer, "write_element_string", "writeElementString")(
            "OutputState", self.output_state
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "ControlState", int(self.control_state)
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "ControlMode", int(self.control_mode)
        )

    control_mode, controlMode = _migrated_attribute("controlMode", "control_mode")
    control_state, controlState = _migrated_attribute("controlState", "control_state")
    logical_name, logicalName = _migrated_attribute("logicalName", "logical_name")
    output_state, outputState = _migrated_attribute("outputState", "output_state")

    def invoke(self, settings, e):
        """Apply the version 2 state machine without performing hardware I/O."""
        if self.version < 2 or e.index not in (1, 2, 3, 4):
            e.error = ErrorCode.READ_WRITE_DENIED
            return
        mode, state = self.control_mode, self.control_state
        if not mode:
            state = 1
        elif e.index == 1:
            state = 0
        elif e.index == 2 and state == 0:
            state = 1 if mode in (2, 4, 7) else 2
        elif e.index == 2 and state == 2 and mode == 7:
            state = 1
        elif e.index == 3 and state == 1 and mode in (1, 2, 5):
            state = 2
        elif e.index == 4 and state == 2:
            state = 1
        self.control_state = ControlState(state)
        self.output_state = state == 1
