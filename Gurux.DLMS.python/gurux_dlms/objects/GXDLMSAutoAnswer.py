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
"""Public protocol APIs for GXDLMSAutoAnswer; obsolete spellings remain compatible."""

from .._api_migration import (
    _api_value,
    _canonical_api,
    _deprecated_method,
    _migrated_attribute,
)

from .GXDLMSObject import GXDLMSObject
from .IGXDLMSBase import IGXDLMSBase
from ..GXArray import GXArray
from ..enums import ErrorCode
from ..internal._GXCommon import _GXCommon
from ..GXByteBuffer import GXByteBuffer
from ..enums import ObjectType, DataType
from .enums import AutoAnswerMode, AutoAnswerStatus
from ..internal._GXLocalizer import _GXLocalizer


# pylint: disable=too-many-instance-attributes
class GXDLMSAutoAnswer(GXDLMSObject, IGXDLMSBase):
    """
    Online help:
    http://www.gurux.fi/Gurux.DLMS.Objects.GXDLMSAutoAnswer
    """

    def __init__(self, ln="0.0.2.2.0.255", sn=0):
        """
        Constructor.

        ln : Logical Name of the object.
        sn : Short Name of the object.
        """
        self.allowed_callers = GXArray()
        GXDLMSObject.__init__(self, ObjectType.AUTO_ANSWER, ln, sn)
        self.listening_window = []
        self.mode = AutoAnswerMode.NONE
        self.status = AutoAnswerStatus.INACTIVE
        self.number_of_calls = 0
        self.number_of_rings_in_listening_window = 0
        self.number_of_rings_out_listening_window = 0

    @_canonical_api("getValues", "get_values", "instance", {}, "method")
    def get_values(self):
        """Return native COSEM attribute values in protocol index order."""
        return [
            self.logical_name,
            self.mode,
            self.listening_window,
            self.status,
            self.number_of_calls,
            [
                self.number_of_rings_in_listening_window,
                self.number_of_rings_out_listening_window,
            ],
        ] + ([
            self.allowed_callers,
        ] if self.version >= 2 else [])

    getValues = _deprecated_method(get_values, "getValues", "get_values")

    #
    # Returns collection of attributes to read.  If attribute is static
    #      and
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
        #  Mode is static and read only once.
        if all_ or not self.is_read(2):
            attributes.append(2)
        #  ListeningWindow is static and read only once.
        if all_ or not self.is_read(3):
            attributes.append(3)
        #  Status is not static.
        if all_ or self.can_read(4):
            attributes.append(4)
        #  NumberOfCalls is static and read only once.
        if all_ or not self.is_read(5):
            attributes.append(5)
        #  NumberOfRingsInListeningWindow is static and read only once.
        if all_ or not self.is_read(6):
            attributes.append(6)
        if self.version >= 2:
            attributes.extend(i for i in range(7, 8) if all_ or self.can_read(i))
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
        if self.version > 1:
            return 7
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
        return 0

    getMethodCount = _deprecated_method(
        get_method_count, "getMethodCount", "get_method_count"
    )

    @_canonical_api("getNames", "get_names", "instance", {}, "method")
    def get_names(self):
        """Return display labels in COSEM attribute-index order."""
        return (
            _GXLocalizer.gettext("Logical name"),
            _GXLocalizer.gettext("Mode"),
            _GXLocalizer.gettext("Listening window"),
            _GXLocalizer.gettext("Status"),
            _GXLocalizer.gettext("Number of calls"),
            _GXLocalizer.gettext("Number of rings in listening window"),
            _GXLocalizer.gettext("Allowed callers"),
        )

    getNames = _deprecated_method(get_names, "getNames", "get_names")

    @_canonical_api("getDataType", "get_data_type", "instance", {}, "method")
    def get_data_type(self, index):
        """Return the DLMS wire type of the requested attribute or value."""
        if index == 1:
            ret = DataType.OCTET_STRING
        elif index == 2:
            ret = DataType.ENUM
        elif index == 3:
            ret = DataType.ARRAY
        elif index == 4:
            ret = DataType.ENUM
        elif index == 5:
            ret = DataType.UINT8
        elif index == 6:
            ret = DataType.ARRAY
        elif self.version > 1 and index == 7:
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
        if self.version >= 2:
            if e.index == 7:
                return self.allowed_callers
        if e.index == 1:
            ret = _GXCommon.logical_name_to_bytes(self.logical_name)
        elif e.index == 2:
            ret = self.mode
        elif e.index == 3:
            cnt = len(self.listening_window)
            buff = GXByteBuffer()
            _api_value(buff, "set_uint8", "setUInt8")(DataType.ARRAY)
            #  Add count
            _GXCommon.set_object_count(cnt, buff)
            if cnt != 0:
                for it in self.listening_window:
                    _api_value(buff, "set_uint8", "setUInt8")(DataType.STRUCTURE)
                    #  Count
                    _api_value(buff, "set_uint8", "setUInt8")(2)
                    #  Start time
                    _GXCommon.set_data(settings, buff, DataType.OCTET_STRING, it[0])
                    #  End time
                    _GXCommon.set_data(settings, buff, DataType.OCTET_STRING, it[1])
            ret = buff.array()
        elif e.index == 4:
            ret = self.status
        elif e.index == 5:
            ret = self.number_of_calls
        elif e.index == 6:
            buff = GXByteBuffer()
            _api_value(buff, "set_uint8", "setUInt8")(DataType.STRUCTURE)
            _GXCommon.set_object_count(2, buff)
            _GXCommon.set_data(
                settings, buff, DataType.UINT8, self.number_of_rings_in_listening_window
            )
            _GXCommon.set_data(
                settings,
                buff,
                DataType.UINT8,
                self.number_of_rings_out_listening_window,
            )
            ret = buff.array()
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
        if self.version >= 2:
            if e.index == 7:
                self.allowed_callers = GXArray()
                self.allowed_callers.extend(e.value or [])
                return
        if e.index == 1:
            self.logical_name = _GXCommon.to_logical_name(e.value)
        elif e.index == 2:
            self.mode = e.value
        elif e.index == 3:
            self.listening_window = []
            if e.value:
                for item in e.value:
                    start = _GXCommon.change_type(settings, item[0], DataType.DATETIME)
                    end = _GXCommon.change_type(settings, item[1], DataType.DATETIME)
                    self.listening_window.append((start, end))
        elif e.index == 4:
            self.status = e.value
        elif e.index == 5:
            self.number_of_calls = e.value
        elif e.index == 6:
            self.number_of_rings_in_listening_window = 0
            self.number_of_rings_out_listening_window = 0
            if e.value:
                self.number_of_rings_in_listening_window = e.value[0]
                self.number_of_rings_out_listening_window = e.value[1]
        else:
            e.error = ErrorCode.READ_WRITE_DENIED

    setValue = _deprecated_method(set_value, "setValue", "set_value")

    def load(self, reader):
        """Restore COSEM attributes from the supplied Gurux XML reader."""
        self.mode = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("Mode")
        self.listening_window = []
        if _api_value(reader, "is_start_element", "isStartElement")(
            "ListeningWindow", True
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
                self.listening_window.append((start, end))
            _api_value(reader, "read_end_element", "readEndElement")("ListeningWindow")
        self.status = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("Status")
        self.number_of_calls = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("NumberOfCalls")
        self.number_of_rings_in_listening_window = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("NumberOfRingsInListeningWindow")
        self.number_of_rings_out_listening_window = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("NumberOfRingsOutListeningWindow")

    def save(self, writer):
        """Write the current COSEM attributes to the supplied Gurux XML writer."""
        _api_value(writer, "write_element_string", "writeElementString")(
            "Mode", int(self.mode)
        )
        _api_value(writer, "write_start_element", "writeStartElement")(
            "ListeningWindow"
        )
        if self.listening_window:
            for k, v in self.listening_window:
                _api_value(writer, "write_start_element", "writeStartElement")("Item")
                _api_value(writer, "write_element_string", "writeElementString")(
                    "Start", k
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "End", v
                )
                _api_value(writer, "write_end_element", "writeEndElement")()
        _api_value(writer, "write_end_element", "writeEndElement")()
        _api_value(writer, "write_element_string", "writeElementString")(
            "Status", int(self.status)
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "NumberOfCalls", self.number_of_calls
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "NumberOfRingsInListeningWindow", self.number_of_rings_in_listening_window
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "NumberOfRingsOutListeningWindow", self.number_of_rings_out_listening_window
        )

    listening_window, listeningWindow = _migrated_attribute(
        "listeningWindow", "listening_window"
    )
    logical_name, logicalName = _migrated_attribute("logicalName", "logical_name")
    number_of_calls, numberOfCalls = _migrated_attribute(
        "numberOfCalls", "number_of_calls"
    )
    number_of_rings_in_listening_window, numberOfRingsInListeningWindow = (
        _migrated_attribute(
            "numberOfRingsInListeningWindow", "number_of_rings_in_listening_window"
        )
    )
    number_of_rings_out_listening_window, numberOfRingsOutListeningWindow = (
        _migrated_attribute(
            "numberOfRingsOutListeningWindow", "number_of_rings_out_listening_window"
        )
    )
