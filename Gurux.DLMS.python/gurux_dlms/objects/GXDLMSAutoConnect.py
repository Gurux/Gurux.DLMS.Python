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
"""Public protocol APIs for GXDLMSAutoConnect; obsolete spellings remain compatible."""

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
from ..GXByteBuffer import GXByteBuffer
from ..enums import ObjectType, DataType
from .enums import AutoConnectMode
from ..internal._GXLocalizer import _GXLocalizer


# pylint: disable=too-many-instance-attributes
class GXDLMSAutoConnect(GXDLMSObject, IGXDLMSBase):
    """
    Online help:
    http://www.gurux.fi/Gurux.DLMS.Objects.GXDLMSAutoConnect
    """

    def __init__(self, ln="0.0.2.1.0.255", sn=0):
        """
        Constructor.

        ln : Logical Name of the object.
        sn : Short Name of the object.
        """
        GXDLMSObject.__init__(self, ObjectType.AUTO_CONNECT, ln, sn)
        self.mode = AutoConnectMode.NO_AUTO_DIALLING
        self.repetitions = 0
        self.repetition_delay = 0
        self.calling_window = []
        self.destinations = []
        self.version = 2

    #
    # Initiates the connection process.
    #
    # @param client
    #            DLMS client.
    # Action bytes.
    #
    def connect(self, client):
        """Construct the connection action using the supplied client and parameters."""
        return client.method(self.name(), self.object_type, 1, 0, DataType.INT8)

    @_canonical_api("getValues", "get_values", "instance", {}, "method")
    def get_values(self):
        """Return native COSEM attribute values in protocol index order."""
        return [
            self.logical_name,
            self.mode,
            self.repetitions,
            self.repetition_delay,
            self.calling_window,
            self.destinations,
        ]

    getValues = _deprecated_method(get_values, "getValues", "get_values")

    def invoke(self, settings, e):
        if e.index != 1:
            e.error = ErrorCode.READ_WRITE_DENIED

    #
    # Returns collection of attributes to read.  If attribute is static and
    # already read or device is returned HW error it is not returned.
    #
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
        #  Mode
        if all_ or self.can_read(2):
            attributes.append(2)
        #  Repetitions
        if all_ or self.can_read(3):
            attributes.append(3)
        #  RepetitionDelay
        if all_ or self.can_read(4):
            attributes.append(4)
        #  CallingWindow
        if all_ or self.can_read(5):
            attributes.append(5)
        #  Destinations
        if all_ or self.can_read(6):
            attributes.append(6)
        return attributes

    getAttributeIndexToRead = _deprecated_method(
        get_attribute_index_to_read,
        "getAttributeIndexToRead",
        "get_attribute_index_to_read",
    )

    #
    # Returns amount of attributes.
    #
    @_canonical_api(
        "getAttributeCount", "get_attribute_count", "instance", {}, "method"
    )
    def get_attribute_count(self):
        """Return the number of attributes supported by this object version."""
        return 6

    getAttributeCount = _deprecated_method(
        get_attribute_count, "getAttributeCount", "get_attribute_count"
    )

    #
    # Returns amount of methods.
    #
    @_canonical_api("getMethodCount", "get_method_count", "instance", {}, "method")
    def get_method_count(self):
        """Return the number of methods supported by this object version."""
        return 1

    getMethodCount = _deprecated_method(
        get_method_count, "getMethodCount", "get_method_count"
    )

    @_canonical_api("getNames", "get_names", "instance", {}, "method")
    def get_names(self):
        """Return display labels in COSEM attribute-index order."""
        return (
            _GXLocalizer.gettext("Logical name"),
            _GXLocalizer.gettext("Mode"),
            _GXLocalizer.gettext("Repetitions"),
            _GXLocalizer.gettext("Repetition delay"),
            _GXLocalizer.gettext("Calling window"),
            _GXLocalizer.gettext("Destinations"),
        )

    getNames = _deprecated_method(get_names, "getNames", "get_names")

    @_canonical_api("getMethodNames", "get_method_names", "instance", {}, "method")
    def get_method_names(self):
        """Return display labels in COSEM method-index order."""
        return (_GXLocalizer.gettext("Connect"),)

    getMethodNames = _deprecated_method(
        get_method_names, "getMethodNames", "get_method_names"
    )

    @_canonical_api("getDataType", "get_data_type", "instance", {}, "method")
    def get_data_type(self, index):
        """Return the DLMS wire type of the requested attribute or value."""
        if index == 1:
            ret = DataType.OCTET_STRING
        elif index == 2:
            ret = DataType.ENUM
        elif index == 3:
            ret = DataType.UINT8
        elif index == 4:
            ret = DataType.UINT16
        elif index == 5:
            ret = DataType.ARRAY
        elif index == 6:
            ret = DataType.ARRAY
        else:
            raise ValueError("getDataType failed. Invalid attribute index.")
        return ret

    getDataType = _deprecated_method(get_data_type, "getDataType", "get_data_type")

    #
    # Returns value of given attribute.
    #
    @_canonical_api("getValue", "get_value", "instance", {}, "method")
    def get_value(self, settings, e):
        # pylint: disable=bad-option-value,redefined-variable-type
        """Read the requested COSEM attribute and report invalid access in the event."""
        if e.index == 1:
            ret = _GXCommon.logical_name_to_bytes(self.logical_name)
        elif e.index == 2:
            ret = self.mode
        elif e.index == 3:
            ret = self.repetitions
        elif e.index == 4:
            ret = self.repetition_delay
        elif e.index == 5:
            data = GXByteBuffer()
            _api_value(data, "set_uint8", "setUInt8")(DataType.ARRAY)
            #  Add count
            _GXCommon.set_object_count(len(self.calling_window), data)
            for k, v in self.calling_window:
                _api_value(data, "set_uint8", "setUInt8")(DataType.STRUCTURE)
                #  Count
                _api_value(data, "set_uint8", "setUInt8")(2)
                #  Start time
                _GXCommon.set_data(settings, data, DataType.OCTET_STRING, k)
                #  End time
                _GXCommon.set_data(settings, data, DataType.OCTET_STRING, v)
            ret = data.array()
        elif e.index == 6:
            data = GXByteBuffer()
            _api_value(data, "set_uint8", "setUInt8")(DataType.ARRAY)
            if not self.destinations:
                #  Add count
                _GXCommon.set_object_count(0, data)
            else:
                #  Add count
                _GXCommon.set_object_count(len(self.destinations), data)
                #  destination
                for it in self.destinations:
                    _GXCommon.set_data(
                        settings, data, DataType.OCTET_STRING, _GXCommon.get_bytes(it)
                    )
            ret = data.array()
        else:
            ret = None
            e.error = ErrorCode.READ_WRITE_DENIED
        return ret

    getValue = _deprecated_method(get_value, "getValue", "get_value")

    #
    # Set value of given attribute.
    #
    @_canonical_api("setValue", "set_value", "instance", {}, "method")
    def set_value(self, settings, e):
        """Assign a decoded COSEM attribute and report invalid access in the event."""
        if e.index == 1:
            self.logical_name = _GXCommon.to_logical_name(e.value)
        elif e.index == 2:
            self.mode = e.value
        elif e.index == 3:
            self.repetitions = e.value
        elif e.index == 4:
            self.repetition_delay = e.value
        elif e.index == 5:
            self.calling_window = []
            if e.value:
                for item in e.value:
                    start = _GXCommon.change_type(settings, item[0], DataType.DATETIME)
                    end = _GXCommon.change_type(settings, item[1], DataType.DATETIME)
                    self.calling_window.append((start, end))
        elif e.index == 6:
            self.destinations = []
            if e.value:
                for item in e.value:
                    it = _GXCommon.change_type(settings, item, DataType.STRING)
                    self.destinations.append(it)
        else:
            e.error = ErrorCode.READ_WRITE_DENIED

    setValue = _deprecated_method(set_value, "setValue", "set_value")

    def load(self, reader):
        """Restore COSEM attributes from the supplied Gurux XML reader."""
        self.mode = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("Mode")
        self.repetitions = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("Repetitions")
        self.repetition_delay = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("RepetitionDelay")
        self.calling_window = []
        if _api_value(reader, "is_start_element", "isStartElement")(
            "CallingWindow", True
        ):
            while _api_value(reader, "is_start_element", "isStartElement")(
                "Item", True
            ):
                start = _api_value(
                    reader,
                    "read_element_content_as_date_time",
                    "readElementContentAsDateTime",
                )("Start")
                end = _api_value(
                    reader,
                    "read_element_content_as_date_time",
                    "readElementContentAsDateTime",
                )("End")
                self.calling_window.append((start, end))
            _api_value(reader, "read_end_element", "readEndElement")("CallingWindow")
        str_ = _api_value(
            reader, "read_element_content_as_string", "readElementContentAsString"
        )("Destinations", "")
        if str_:
            self.destinations = str_.split(";")

    def save(self, writer):
        """Write the current COSEM attributes to the supplied Gurux XML writer."""
        _api_value(writer, "write_element_string", "writeElementString")(
            "Mode", int(self.mode)
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "Repetitions", self.repetitions
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "RepetitionDelay", self.repetition_delay
        )
        if self.calling_window:
            _api_value(writer, "write_start_element", "writeStartElement")(
                "CallingWindow"
            )
            for k, v in self.calling_window:
                _api_value(writer, "write_start_element", "writeStartElement")("Item")
                _api_value(writer, "write_element_string", "writeElementString")(
                    "Start", k
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "End", v
                )
                _api_value(writer, "write_end_element", "writeEndElement")()
            _api_value(writer, "write_end_element", "writeEndElement")()
        if self.destinations:
            _api_value(writer, "write_element_string", "writeElementString")(
                "Destinations", ";".join(self.destinations)
            )

    calling_window, callingWindow = _migrated_attribute(
        "callingWindow", "calling_window"
    )
    logical_name, logicalName = _migrated_attribute("logicalName", "logical_name")
    repetition_delay, repetitionDelay = _migrated_attribute(
        "repetitionDelay", "repetition_delay"
    )
