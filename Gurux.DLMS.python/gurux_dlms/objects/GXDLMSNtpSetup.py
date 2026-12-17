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
"""Public protocol APIs for GXDLMSNtpSetup; obsolete spellings remain compatible."""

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
from .enums.NtpAuthenticationMethod import NtpAuthenticationMethod
from ..GXByteBuffer import GXByteBuffer
from ..internal._GXLocalizer import _GXLocalizer


# pylint: disable=too-many-instance-attributes
class GXDLMSNtpSetup(GXDLMSObject, IGXDLMSBase):
    """
    Online help:
    http://www.gurux.fi/Gurux.DLMS.Objects.GXDLMSNtpSetup
    """

    def __init__(self, ln="0.0.25.10.0.255", sn=0):
        """
        Constructor.

        ln : Logical Name of the object.
        sn : Short Name of the object.
        """
        GXDLMSObject.__init__(self, ObjectType.NTP_SETUP, ln, sn)
        self.value = None
        # Is NTP time synchronisation active.
        self.activated = False
        # NTP server address.
        self.server_address = None
        # UDP port related to this protocol.
        self.port = 123
        # Authentication method.
        self.authentication = NtpAuthenticationMethod.NO_SECURITY
        # Symmetric keys for authentication.
        self.keys = {}
        # Client key (NTP server public key).
        self.client_key = None

    @_canonical_api("getValues", "get_values", "instance", {}, "method")
    def get_values(self):
        """Return native COSEM attribute values in protocol index order."""
        return [
            self.logical_name,
            self.activated,
            self.server_address,
            self.port,
            self.authentication,
            self.keys,
            self.client_key,
        ]

    getValues = _deprecated_method(get_values, "getValues", "get_values")

    # Synchronizes the time of the DLMS server with the NTP server.
    # client: DLMS client.
    # Returns Action bytes.
    def synchronize(self, client):
        return client.method(self, 1, 0, DataType.INT8)

    # Adds a new symmetric authentication key to authentication key array.
    # client: DLMS client.
    # id_: Authentication key Id.
    # authentication Key.
    # Returns Action bytes.
    @_canonical_api(
        "addAuthenticationKey", "add_authentication_key", "instance", {}, "method"
    )
    def add_authentication_key(self, client, id_, key):
        """Adds a new symmetric authentication key to authentication key array. client: DLMS client. id_: Authentication key Id. authentication Key. Returns Action bytes."""
        bb = GXByteBuffer()
        _api_value(bb, "set_uint8", "setUInt8")(DataType.STRUCTURE)
        _api_value(bb, "set_uint8", "setUInt8")(2)
        _api_value(bb, "set_uint8", "setUInt8")(DataType.UINT32)
        _api_value(bb, "set_uint32", "setUInt32")(id_)
        _api_value(bb, "set_uint8", "setUInt8")(DataType.OCTET_STRING)
        _GXCommon.set_object_count(key.length, bb)
        bb.set(key)
        return client.method(self, 2, bb.array(), DataType.STRUCTURE)

    addAuthenticationKey = _deprecated_method(
        add_authentication_key, "addAuthenticationKey", "add_authentication_key"
    )

    # Remove symmetric authentication key.
    # client: DLMS client.
    # id_: Authentication key Id.
    # Returns Action bytes.
    @_canonical_api(
        "deleteAuthenticationKey", "delete_authentication_key", "instance", {}, "method"
    )
    def delete_authentication_key(self, client, id_):
        """Remove symmetric authentication key. client: DLMS client. id_: Authentication key Id. Returns Action bytes."""
        return client.method(self, 3, id_, DataType.INT8)

    deleteAuthenticationKey = _deprecated_method(
        delete_authentication_key,
        "deleteAuthenticationKey",
        "delete_authentication_key",
    )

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
        #  Activated
        if all_ or self.can_read(2):
            attributes.append(2)
        # ServerAddress
        if all_ or self.can_read(3):
            attributes.append(3)
        # Port
        if all_ or self.can_read(4):
            attributes.append(4)
        # Authentication
        if all_ or self.can_read(5):
            attributes.append(5)
        # Keys
        if all_ or self.can_read(6):
            attributes.append(6)
        # ClientKey
        if all_ or self.can_read(7):
            attributes.append(7)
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
        return 7

    getAttributeCount = _deprecated_method(
        get_attribute_count, "getAttributeCount", "get_attribute_count"
    )

    #
    # Returns amount of methods.
    #
    @_canonical_api("getMethodCount", "get_method_count", "instance", {}, "method")
    def get_method_count(self):
        """Return the number of methods supported by this object version."""
        return 3

    getMethodCount = _deprecated_method(
        get_method_count, "getMethodCount", "get_method_count"
    )

    @_canonical_api("getUIDataType", "get_ui_data_type", "instance", {}, "method")
    def get_ui_data_type(self, index):
        """Return the display conversion type configured for an attribute."""
        if index == 3:
            return DataType.STRING
        # pylint:disable=super-with-arguments
        return super(GXDLMSNtpSetup, self).get_ui_data_type(index)

    getUIDataType = _deprecated_method(
        get_ui_data_type, "getUIDataType", "get_ui_data_type"
    )

    @_canonical_api("getNames", "get_names", "instance", {}, "method")
    def get_names(self):
        """Return display labels in COSEM attribute-index order."""
        return (
            _GXLocalizer.gettext("Logical name"),
            _GXLocalizer.gettext("Activated"),
            _GXLocalizer.gettext("Server address"),
            _GXLocalizer.gettext("Port"),
            _GXLocalizer.gettext("Authentication"),
            _GXLocalizer.gettext("Keys"),
            _GXLocalizer.gettext("Client key"),
        )

    getNames = _deprecated_method(get_names, "getNames", "get_names")

    @_canonical_api("getMethodNames", "get_method_names", "instance", {}, "method")
    def get_method_names(self):
        """Return display labels in COSEM method-index order."""
        return (
            _GXLocalizer.gettext("Synchronize"),
            _GXLocalizer.gettext("Add authentication key"),
            _GXLocalizer.gettext("Delete authentication key"),
        )

    getMethodNames = _deprecated_method(
        get_method_names, "getMethodNames", "get_method_names"
    )

    @_canonical_api("getDataType", "get_data_type", "instance", {}, "method")
    def get_data_type(self, index):
        """Return the DLMS wire type of the requested attribute or value."""
        if index == 1:
            dt = DataType.OCTET_STRING
        elif index == 2:
            dt = DataType.BOOLEAN
        elif index == 3:
            dt = DataType.OCTET_STRING
        elif index == 4:
            dt = DataType.UINT16
        elif index == 5:
            dt = DataType.ENUM
        elif index == 6:
            dt = DataType.ARRAY
        elif index == 7:
            dt = DataType.OCTET_STRING
        else:
            raise ValueError("getDataType failed. Invalid attribute index.")
        return dt

    getDataType = _deprecated_method(get_data_type, "getDataType", "get_data_type")

    #
    # Returns value of given attribute.
    #
    @_canonical_api("getValue", "get_value", "instance", {}, "method")
    def get_value(self, settings, e):
        """Read the requested COSEM attribute and report invalid access in the event."""
        if e.index == 1:
            ret = _GXCommon.logical_name_to_bytes(self.logical_name)
        elif e.index == 2:
            ret = self.activated
        elif e.index == 3:
            ret = self.server_address
        elif e.index == 4:
            ret = self.port
        elif e.index == 5:
            ret = self.authentication
        elif e.index == 6:
            bb = GXByteBuffer()
            _api_value(bb, "set_uint8", "setUInt8")(DataType.ARRAY)
            # Add count
            _GXCommon.set_object_count(len(self.keys), bb)
            for key_id, key in self.keys.items():
                _api_value(bb, "set_uint8", "setUInt8")(DataType.STRUCTURE)
                # Count
                _api_value(bb, "set_uint8", "setUInt8")(2)
                _api_value(bb, "set_uint8", "setUInt8")(DataType.UINT32)
                _api_value(bb, "set_uint32", "setUInt32")(key_id)
                _api_value(bb, "set_uint8", "setUInt8")(DataType.OCTET_STRING)
                _GXCommon.set_object_count(len(key), bb)
                bb.set(key)
            ret = bb.array()
        elif e.index == 7:
            ret = self.client_key
        else:
            e.error = ErrorCode.READ_WRITE_DENIED
            ret = None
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
            self.activated = e.value
        elif e.index == 3:
            if isinstance(e.value, bytearray):
                self.server_address = str(e.value)
            elif isinstance(e.value, str):
                self.server_address = e.value
            else:
                self.server_address = None
        elif e.index == 4:
            self.port = e.value
        elif e.index == 5:
            self.authentication = NtpAuthenticationMethod(e.value)
        elif e.index == 6:
            self.keys.clear()
            if e.value:
                for it in e.value:
                    self.keys[it[0]] = it[1]
        elif e.index == 7:
            self.client_key = e.value
        else:
            e.error = ErrorCode.READ_WRITE_DENIED

    setValue = _deprecated_method(set_value, "setValue", "set_value")

    def load(self, reader):
        """Restore COSEM attributes from the supplied Gurux XML reader."""
        self.activated = (
            _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )("Activated", 1)
            != 0
        )
        self.server_address = _api_value(
            reader, "read_element_content_as_string", "readElementContentAsString"
        )("ServerAddress", None)
        self.port = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("Port", 0)
        self.authentication = NtpAuthenticationMethod(
            _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )("Authentication", 0)
        )
        self.keys.clear()
        if _api_value(reader, "is_start_element", "isStartElement")("Keys", True):
            while _api_value(reader, "is_start_element", "isStartElement")(
                "Item", True
            ):
                id_ = _api_value(
                    reader, "read_element_content_as_long", "readElementContentAsLong"
                )("ID")
                key = GXByteBuffer.hex_to_bytes(
                    _api_value(
                        reader,
                        "read_element_content_as_string",
                        "readElementContentAsString",
                    )("Key")
                )
                self.keys[id_] = key
        self.client_key = GXByteBuffer.hex_to_bytes(
            _api_value(
                reader, "read_element_content_as_string", "readElementContentAsString"
            )("ClientKey", None)
        )

    def save(self, writer):
        """Write the current COSEM attributes to the supplied Gurux XML writer."""
        _api_value(writer, "write_element_string", "writeElementString")(
            "Activated", self.activated
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "ServerAddress", self.server_address
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "Port", self.port
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "Authentication", int(self.authentication)
        )
        _api_value(writer, "write_start_element", "writeStartElement")("Keys")
        for key_id, key in self.keys.items():
            _api_value(writer, "write_start_element", "writeStartElement")("Item")
            _api_value(writer, "write_element_string", "writeElementString")(
                "ID", str(key_id)
            )
            _api_value(writer, "write_element_string", "writeElementString")(
                "Key", GXByteBuffer.hex(key, False)
            )
            _api_value(writer, "write_end_element", "writeEndElement")()
        _api_value(writer, "write_end_element", "writeEndElement")()
        # Keys
        _api_value(writer, "write_element_string", "writeElementString")(
            "ClientKey", GXByteBuffer.hex(self.client_key, False)
        )

    client_key, clientKey = _migrated_attribute("clientKey", "client_key")
    logical_name, logicalName = _migrated_attribute("logicalName", "logical_name")
    server_address, serverAddress = _migrated_attribute(
        "serverAddress", "server_address"
    )
