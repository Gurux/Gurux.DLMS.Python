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
"""Public protocol APIs for GXDLMSModemConfiguration; obsolete spellings remain compatible."""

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
from .enums import BaudRate
from .GXDLMSModemInitialisation import GXDLMSModemInitialisation
from ..internal._GXLocalizer import _GXLocalizer


# pylint: disable=too-many-instance-attributes
class GXDLMSModemConfiguration(GXDLMSObject, IGXDLMSBase):
    """
    Online help:
    http://www.gurux.fi/Gurux.DLMS.Objects.GXDLMSModemConfiguration
    """

    #
    # Constructor.
    #
    # @param ln
    # Logical Name of the object.
    # @param sn
    # Short Name of the object.
    #
    def __init__(self, ln=None, sn=0):
        # pylint: disable=super-with-arguments
        """Initialize independent protocol state using the supplied configuration."""
        super(GXDLMSModemConfiguration, self).__init__(
            ObjectType.MODEM_CONFIGURATION, ln, sn
        )
        self.initialisation_strings = []
        self.communication_speed = BaudRate.BAUDRATE_300
        self.modem_profile = self.defult_profiles()

    @classmethod
    @_canonical_api("defultProfiles", "defult_profiles", "class", {}, "method")
    def defult_profiles(cls):
        """Execute the defult profiles operation using the supplied protocol state."""
        return [
            "OK",
            "CONNECT",
            "RING",
            "NO CARRIER",
            "ERROR",
            "CONNECT 1200",
            "NO DIAL TONE",
            "BUSY",
            "NO ANSWER",
            "CONNECT 600",
            "CONNECT 2400",
            "CONNECT 4800",
            "CONNECT 9600",
            "CONNECT 14 400",
            "CONNECT 28 800",
            "CONNECT 33 600",
            "CONNECT 56 000",
        ]

    defultProfiles = _deprecated_method(
        defult_profiles, "defultProfiles", "defult_profiles"
    )

    @_canonical_api("getValues", "get_values", "instance", {}, "method")
    def get_values(self):
        """Return native COSEM attribute values in protocol index order."""
        return [
            self.logical_name,
            self.communication_speed,
            self.initialisation_strings,
            self.modem_profile,
        ]

    getValues = _deprecated_method(get_values, "getValues", "get_values")

    #
    # Returns collection of attributes to read.  If attribute is static
    # and already read or device is returned HW error it is not returned.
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
        #  CommunicationSpeed
        if all_ or not self.is_read(2):
            attributes.append(2)
        #  InitialisationStrings
        if all_ or not self.is_read(3):
            attributes.append(3)
        #  ModemProfile
        if all_ or not self.is_read(4):
            attributes.append(4)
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
        return 4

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
            _GXLocalizer.gettext("Communication speed"),
            _GXLocalizer.gettext("Initialisation strings"),
            _GXLocalizer.gettext("Modem profile"),
        )

    getNames = _deprecated_method(get_names, "getNames", "get_names")

    @_canonical_api("getDataType", "get_data_type", "instance", {}, "method")
    def get_data_type(self, index):
        """Return the DLMS wire type of the requested attribute or value."""
        if index == 1:
            return DataType.OCTET_STRING
        if index == 2:
            return DataType.ENUM
        if index == 3:
            return DataType.ARRAY
        if index == 4:
            return DataType.ARRAY
        raise ValueError("getDataType failed. Invalid attribute index.")

    getDataType = _deprecated_method(get_data_type, "getDataType", "get_data_type")

    #
    # Returns value of given attribute.
    #
    @_canonical_api("getValue", "get_value", "instance", {}, "method")
    def get_value(self, settings, e):
        """Read the requested COSEM attribute and report invalid access in the event."""
        if e.index == 1:
            return _GXCommon.logical_name_to_bytes(self.logical_name)
        if e.index == 2:
            return self.communication_speed
        if e.index == 3:
            data = GXByteBuffer()
            _api_value(data, "set_uint8", "setUInt8")(DataType.ARRAY)
            #  Add count
            cnt = 0
            if self.initialisation_strings:
                cnt = len(self.initialisation_strings)
            _GXCommon.set_object_count(cnt, data)
            if cnt != 0:
                for it in self.initialisation_strings:
                    _api_value(data, "set_uint8", "setUInt8")(DataType.STRUCTURE)
                    _api_value(data, "set_uint8", "setUInt8")(3)
                    #  Count
                    _GXCommon.set_data(
                        settings,
                        data,
                        DataType.OCTET_STRING,
                        _GXCommon.get_bytes(it.request),
                    )
                    _GXCommon.set_data(
                        settings,
                        data,
                        DataType.OCTET_STRING,
                        _GXCommon.get_bytes(it.response),
                    )
                    _GXCommon.set_data(settings, data, DataType.UINT16, it.delay)
            return data
        if e.index == 4:
            data = GXByteBuffer()
            _api_value(data, "set_uint8", "setUInt8")(DataType.ARRAY)
            #  Add count
            cnt = len(self.modem_profile)
            _GXCommon.set_object_count(cnt, data)
            if cnt != 0:
                for it in self.modem_profile:
                    _GXCommon.set_data(
                        settings, data, DataType.OCTET_STRING, _GXCommon.get_bytes(it)
                    )
            return data
        e.error = ErrorCode.READ_WRITE_DENIED
        return None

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
            self.communication_speed = e.value
        elif e.index == 3:
            self.initialisation_strings = []
            if e.value:
                for it in e.value:
                    item = GXDLMSModemInitialisation()
                    item.request = it[0].decode("utf-8")
                    item.response = it[1].decode("utf-8")
                    if len(it) == 3:
                        item.delay = it[2]
                    self.initialisation_strings.append(item)
        elif e.index == 4:
            self.modem_profile = []
            if e.value:
                for it in e.value:
                    self.modem_profile.append(it.decode("utf-8"))
        else:
            e.error = ErrorCode.READ_WRITE_DENIED

    setValue = _deprecated_method(set_value, "setValue", "set_value")

    def load(self, reader):
        """Restore COSEM attributes from the supplied Gurux XML reader."""
        self.communication_speed = BaudRate(
            _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )("CommunicationSpeed")
        )
        if _api_value(reader, "is_start_element", "isStartElement")(
            "InitialisationStrings", True
        ):
            while _api_value(reader, "is_start_element", "isStartElement")(
                "Initialisation", True
            ):
                it = GXDLMSModemInitialisation()
                it.request = _api_value(
                    reader,
                    "read_element_content_as_string",
                    "readElementContentAsString",
                )("Request")
                it.response = _api_value(
                    reader,
                    "read_element_content_as_string",
                    "readElementContentAsString",
                )("Response")
                it.delay = _api_value(
                    reader, "read_element_content_as_int", "readElementContentAsInt"
                )("Delay")
            _api_value(reader, "read_end_element", "readEndElement")(
                "InitialisationStrings"
            )
        self.modem_profile = (_api_value(
            reader, "read_element_content_as_string", "readElementContentAsString"
        )("ModemProfile", "") or "").split(";")

    def save(self, writer):
        """Write the current COSEM attributes to the supplied Gurux XML writer."""
        _api_value(writer, "write_element_string", "writeElementString")(
            "CommunicationSpeed", int(self.communication_speed)
        )
        _api_value(writer, "write_start_element", "writeStartElement")(
            "InitialisationStrings"
        )
        if self.initialisation_strings:
            for it in self.initialisation_strings:
                _api_value(writer, "write_start_element", "writeStartElement")(
                    "Initialisation"
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "Request", it.request
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "Response", it.response
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "Delay", it.delay
                )
                _api_value(writer, "write_end_element", "writeEndElement")()
        _api_value(writer, "write_end_element", "writeEndElement")()
        if self.modem_profile:
            _api_value(writer, "write_element_string", "writeElementString")(
                "ModemProfile", ";".join(self.modem_profile)
            )

    communication_speed, communicationSpeed = _migrated_attribute(
        "communicationSpeed", "communication_speed"
    )
    initialisation_strings, initialisationStrings = _migrated_attribute(
        "initialisationStrings", "initialisation_strings"
    )
    logical_name, logicalName = _migrated_attribute("logicalName", "logical_name")
    modem_profile, modemProfile = _migrated_attribute("modemProfile", "modem_profile")
