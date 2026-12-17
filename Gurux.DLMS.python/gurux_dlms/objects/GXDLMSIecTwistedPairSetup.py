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
"""Public protocol APIs for GXDLMSIecTwistedPairSetup; obsolete spellings remain compatible."""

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
from .enums import IecTwistedPairSetupMode, BaudRate
from ..internal._GXLocalizer import _GXLocalizer
from ..GXUInt8 import GXUInt8


# pylint: disable=too-many-instance-attributes
class GXDLMSIecTwistedPairSetup(GXDLMSObject, IGXDLMSBase):
    """
    Online help:
    http://www.gurux.fi/Gurux.DLMS.Objects.GXDLMSIecTwistedPairSetup
    """

    def __init__(self, ln=None, sn=0):
        """
        Constructor.

        ln : Logical Name of the object.
        sn : Short Name of the object.
        """
        GXDLMSObject.__init__(self, ObjectType.IEC_TWISTED_PAIR_SETUP, ln, sn)
        # Working mode.
        self.mode = IecTwistedPairSetupMode.INACTIVE
        # Communication speed.
        self.speed = BaudRate.BAUDRATE_9600
        # List of Primary Station Addresses.
        self.primary_addresses = []
        # List of the TAB(i) for which the real equipment has been programmed
        # in the case of forgotten station call.
        self.tabis = []

    @_canonical_api("getValues", "get_values", "instance", {}, "method")
    def get_values(self):
        """Return native COSEM attribute values in protocol index order."""
        return [
            self.logical_name,
            self.mode,
            self.speed,
            self.primary_addresses,
            self.tabis,
        ]

    getValues = _deprecated_method(get_values, "getValues", "get_values")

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
        #  Speed
        if all_ or self.can_read(3):
            attributes.append(3)
        #  PrimaryAddresses
        if all_ or self.can_read(4):
            attributes.append(4)
        #  Tabis
        if all_ or self.can_read(5):
            attributes.append(5)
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
        return 5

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
            _GXLocalizer.gettext("Speed"),
            _GXLocalizer.gettext("Primary addresses"),
            _GXLocalizer.gettext("Tabis"),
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
            return DataType.ENUM
        if index == 4:
            return DataType.ARRAY
        if index == 5:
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
            return self.mode
        if e.index == 3:
            return self.speed
        if e.index in (4, 5):
            return [
                GXUInt8(it)
                for it in (self.primary_addresses if e.index == 4 else self.tabis)
            ]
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
            self.mode = IecTwistedPairSetupMode(e.value)
        elif e.index == 3:
            self.speed = BaudRate(e.value)
        elif e.index == 4:
            self.primary_addresses = []
            for it in e.value or ():
                self.primary_addresses.append(it)
        elif e.index == 5:
            self.tabis = []
            for it in e.value or ():
                self.tabis.append(it)
        else:
            e.error = ErrorCode.READ_WRITE_DENIED

    setValue = _deprecated_method(set_value, "setValue", "set_value")

    def load(self, reader):
        """Restore COSEM attributes from the supplied Gurux XML reader."""
        self.mode = IecTwistedPairSetupMode(
            _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )("Mode")
        )
        self.speed = BaudRate(
            _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )("Speed")
        )
        self.primary_addresses = GXByteBuffer.hex_to_bytes(
            _api_value(
                reader, "read_element_content_as_string", "readElementContentAsString"
            )("PrimaryAddresses")
        )
        self.tabis = GXByteBuffer.hex_to_bytes(
            _api_value(
                reader, "read_element_content_as_string", "readElementContentAsString"
            )("Tabis")
        )

    def save(self, writer):
        """Write the current COSEM attributes to the supplied Gurux XML writer."""
        _api_value(writer, "write_element_string", "writeElementString")(
            "Mode", self.mode
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "Speed", self.speed
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "PrimaryAddresses", GXByteBuffer.hex(self.primary_addresses)
        )
        if self.tabis:
            _api_value(writer, "write_element_string", "writeElementString")(
                "Tabis", GXByteBuffer.hex(self.tabis)
            )

    logical_name, logicalName = _migrated_attribute("logicalName", "logical_name")
    primary_addresses, primaryAddresses = _migrated_attribute(
        "primaryAddresses", "primary_addresses"
    )
