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
"""Public protocol APIs for GXDLMSAssociationShortName; obsolete spellings remain compatible."""

from .._api_migration import (
    _api_slot,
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
from ..enums import ObjectType, DataType, AccessMode, MethodAccessMode, Authentication
from .GXDLMSObjectCollection import GXDLMSObjectCollection
from ..GXSecure import GXSecure
from ..ConnectionState import ConnectionState
from ..internal._GXLocalizer import _GXLocalizer


# pylint: disable=too-many-instance-attributes
class GXDLMSAssociationShortName(GXDLMSObject, IGXDLMSBase):
    """
    Online help:
    http://www.gurux.fi/Gurux.DLMS.Objects.GXDLMSAssociationShortName
    """

    def __init__(self, ln="0.0.40.0.0.255", sn=0xFA00):
        """
        Constructor.

        ln : Logical Name of the object.
        sn : Short Name of the object.
        """
        GXDLMSObject.__init__(self, ObjectType.ASSOCIATION_SHORT_NAME, ln, sn)
        self.secret = bytearray()
        self.object_list = GXDLMSObjectCollection(self)
        self.version = 2
        self.security_setup_reference = None

    @_canonical_api("getValues", "get_values", "instance", {}, "method")
    def get_values(self):
        """Return native COSEM attribute values in protocol index order."""
        return [
            self.logical_name,
            self.object_list,
            None,
            self.security_setup_reference,
        ]

    getValues = _deprecated_method(get_values, "getValues", "get_values")

    #
    # Invokes method.
    # @param index Method index.
    #
    def invoke(self, settings, e):
        #  Check reply_to_HLS_authentication
        """Dispatch a COSEM method request and record unsupported access on the event."""
        if e.index == 8:
            serverChallenge = None
            clientChallenge = None
            ic = 0
            readSecret = []
            accept = False
            if settings.authentication == Authentication.HIGH_ECDSA:
                accept = False
            else:
                if settings.authentication == Authentication.HIGH_GMAC:
                    readSecret = _api_value(
                        settings, "source_system_title", "sourceSystemTitle"
                    )
                    bb = GXByteBuffer(e.parameters)
                    _api_value(bb, "get_uint8", "getUInt8")()
                    ic = _api_value(bb, "get_uint32", "getUInt32")()
                else:
                    readSecret = self.secret
                serverChallenge = GXSecure.secure(
                    settings,
                    settings.cipher,
                    ic,
                    _api_value(settings, "get_server_to_client_challenge", "getStoCChallenge")(),
                    readSecret,
                )
                clientChallenge = int(e.parameters)
                accept = serverChallenge == clientChallenge
            if accept:
                if settings.authentication == Authentication.HIGH_GMAC:
                    readSecret = _api_value(
                        settings.cipher, "get_system_title", "getSystemTitle"
                    )()
                    ic = _api_value(
                        settings.cipher, "invocation_counter", "invocationCounter"
                    )
                else:
                    readSecret = self.secret
                settings.setConnected(settings.connected | ConnectionState.DLMS)
                return GXSecure.secure(
                    settings,
                    settings.cipher,
                    ic,
                    _api_value(settings, "get_client_to_server_challenge", "getCtoSChallenge")(),
                    readSecret,
                )
        else:
            settings.setConnected(settings.connected & ~ConnectionState.DLMS)
            e.error = ErrorCode.READ_WRITE_DENIED
        return None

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
        if all_ or not self.logical_name:
            attributes.append(1)
        if all_ or not self.is_read(2):
            attributes.append(2)
        if self.version > 1:
            if all_ or not self.is_read(3):
                attributes.append(3)
            if all_ or not self.is_read(4):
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
        if self.version < 2:
            return 2
        return 4

    getAttributeCount = _deprecated_method(
        get_attribute_count, "getAttributeCount", "get_attribute_count"
    )

    @_canonical_api("getMethodCount", "get_method_count", "instance", {}, "method")
    def get_method_count(self):
        """Return the number of methods supported by this object version."""
        return 8

    getMethodCount = _deprecated_method(
        get_method_count, "getMethodCount", "get_method_count"
    )

    @classmethod
    def __getAccessRights_(cls, settings, item, data):
        """Return the protocol representation of access rights."""
        _api_value(data, "set_uint8", "setUInt8")(DataType.STRUCTURE)
        _api_value(data, "set_uint8", "setUInt8")(3)
        _GXCommon.set_data(
            settings, data, DataType.UINT16, _api_value(item, "short_name", "shortName")
        )
        _api_value(data, "set_uint8", "setUInt8")(DataType.ARRAY)
        _api_value(data, "set_uint8", "setUInt8")(len(item.attributes))
        for att in item.attributes:
            _api_value(data, "set_uint8", "setUInt8")(DataType.STRUCTURE)
            _api_value(data, "set_uint8", "setUInt8")(3)
            _GXCommon.set_data(settings, data, DataType.INT8, att.index)
            _GXCommon.set_data(settings, data, DataType.ENUM, att.access.value)
            _GXCommon.set_data(settings, data, DataType.NONE, None)
        _api_value(data, "set_uint8", "setUInt8")(DataType.ARRAY)
        _api_value(data, "set_uint8", "setUInt8")(
            len(_api_value(item, "method_attributes", "methodAttributes"))
        )
        for it in _api_value(item, "method_attributes", "methodAttributes"):
            _api_value(data, "set_uint8", "setUInt8")(DataType.STRUCTURE)
            _api_value(data, "set_uint8", "setUInt8")(2)
            _GXCommon.set_data(settings, data, DataType.INT8, it.index)
            _GXCommon.set_data(
                settings,
                data,
                DataType.ENUM,
                _api_value(it, "get_method_access", "getMethodAccess")().value,
            )

    @_canonical_api("getNames", "get_names", "instance", {}, "method")
    def get_names(self):
        """Return display labels in COSEM attribute-index order."""
        return (
            _GXLocalizer.gettext("Logical name"),
            _GXLocalizer.gettext("Object list"),
        )

    getNames = _deprecated_method(get_names, "getNames", "get_names")

    @_canonical_api("getMethodNames", "get_method_names", "instance", {}, "method")
    def get_method_names(self):
        """Return display labels in COSEM method-index order."""
        return (
            _GXLocalizer.gettext("Getlist by classid"),
            _GXLocalizer.gettext("Getobj by logicalname"),
            _GXLocalizer.gettext("Read by logicalname"),
            _GXLocalizer.gettext("Get attributes&services"),
            _GXLocalizer.gettext("Change lls secret"),
            _GXLocalizer.gettext("Change hls secret"),
            _GXLocalizer.gettext("Get hls challenge"),
            _GXLocalizer.gettext("Reply to hls challenge"),
            _GXLocalizer.gettext("Add user"),
            _GXLocalizer.gettext("Remove user"),
        )

    getMethodNames = _deprecated_method(
        get_method_names, "getMethodNames", "get_method_names"
    )

    @_canonical_api("getDataType", "get_data_type", "instance", {}, "method")
    def get_data_type(self, index):
        """Return the DLMS wire type of the requested attribute or value."""
        if index == 1:
            ret = DataType.OCTET_STRING
        elif index == 2:
            ret = DataType.ARRAY
        elif index == 3:
            ret = DataType.ARRAY
        elif index == 4:
            return DataType.OCTET_STRING
        else:
            raise ValueError("getDataType failed. Invalid attribute index.")
        return ret

    getDataType = _deprecated_method(get_data_type, "getDataType", "get_data_type")

    @_canonical_api("getObjects", "get_objects", "instance", {}, "method")
    def get_objects(self, settings, e):
        """Return the current objects value."""
        bb = GXByteBuffer()
        cnt = len(self.object_list)
        if settings.index == 0:
            _api_value(settings, "set_count", "setCount")(cnt)
            _api_value(bb, "set_uint8", "setUInt8")(DataType.ARRAY)
            _GXCommon.set_object_count(cnt, bb)
        pos = 0
        if cnt != 0:
            for it in self.object_list:
                pos += 1
                if not pos <= settings.index:
                    _api_value(bb, "set_uint8", "setUInt8")(DataType.STRUCTURE)
                    _api_value(bb, "set_uint8", "setUInt8")(4)
                    _GXCommon.set_data(
                        settings,
                        bb,
                        DataType.INT16,
                        _api_value(it, "short_name", "shortName"),
                    )
                    _GXCommon.set_data(
                        settings,
                        bb,
                        DataType.UINT16,
                        _api_value(it, "object_type", "objectType"),
                    )
                    _GXCommon.set_data(settings, bb, DataType.UINT8, 0)
                    _GXCommon.set_data(
                        settings,
                        bb,
                        DataType.OCTET_STRING,
                        _GXCommon.logical_name_to_bytes(
                            _api_value(it, "logical_name", "logicalName")
                        ),
                    )
                    settings.index = settings.index + 1
                    if _api_value(settings, "is_server", "isServer"):
                        if not e.isSkipMaxPduSize() and len(bb) >= _api_value(
                            settings, "max_pdu_size", "maxPduSize"
                        ):
                            break
        return bb.array()

    getObjects = _deprecated_method(get_objects, "getObjects", "get_objects")

    @_canonical_api("getValue", "get_value", "instance", {}, "method")
    def get_value(self, settings, e):
        """Read the requested COSEM attribute and report invalid access in the event."""
        ret = None
        bb = GXByteBuffer()
        if e.index == 1:
            ret = _GXCommon.logical_name_to_bytes(self.logical_name)
        elif e.index == 2:
            ret = self.get_objects(settings, e)
        elif e.index == 3:
            lnExists = self.object_list.findBySN(self.short_name) is not None
            cnt = len(self.object_list)
            if not lnExists:
                cnt += 1
            _api_value(bb, "set_uint8", "setUInt8")(DataType.ARRAY)
            _GXCommon.set_object_count(cnt, bb)
            for it in self.object_list:
                self.__getAccessRights_(settings, it, bb)
            if not lnExists:
                self.__getAccessRights_(settings, self, bb)
            ret = bb.array()
        elif e.index == 4:
            ret = _GXCommon.get_bytes(self.security_setup_reference)
        else:
            e.error = ErrorCode.READ_WRITE_DENIED
        return ret

    getValue = _deprecated_method(get_value, "getValue", "get_value")

    @_canonical_api(
        "updateAccessRights", "update_access_rights", "instance", {}, "method"
    )
    def update_access_rights(self, buff):
        """Execute the update access rights operation using the supplied protocol state."""
        for access in buff:
            sn = access[0]
            obj = self.object_list.findBySN(sn)
            if obj:
                for attributeAccess in access[1]:
                    id1 = attributeAccess[0]
                    mode1 = AccessMode(attributeAccess[1])
                    _api_value(obj, "set_access", "setAccess")(id1, mode1)
                for methodAccess in access[2]:
                    id2 = methodAccess[0]
                    mode2 = MethodAccessMode(methodAccess[1])
                    _api_value(obj, "set_method_access", "setMethodAccess")(id2, mode2)

    updateAccessRights = _deprecated_method(
        update_access_rights, "updateAccessRights", "update_access_rights"
    )

    @_canonical_api("setValue", "set_value", "instance", {}, "method")
    def set_value(self, settings, e):
        """Assign a decoded COSEM attribute and report invalid access in the event."""
        if e.index == 1:
            self.logical_name = _GXCommon.to_logical_name(e.value)
        elif e.index == 2:
            # pylint: disable=import-outside-toplevel
            from .._GXObjectFactory import _GXObjectFactory

            self.object_list.clear()
            if e.value:
                for item in e.value:
                    sn = item[0]
                    ot = item[1]
                    version = item[2]
                    ln = _GXCommon.to_logical_name(item[3])
                    obj = _GXObjectFactory.create_object(ot)
                    _api_slot(obj, "logical_name", "logicalName").value = ln
                    _api_slot(obj, "short_name", "shortName").value = sn
                    obj.version = version
                    self.object_list.append(obj)
        elif e.index == 3:
            if e.value is None:
                for it in self.object_list:
                    pos = 1
                    while (
                        pos
                        != _api_value(it, "get_attribute_count", "getAttributeCount")()
                    ):
                        _api_value(it, "set_access", "setAccess")(
                            pos, AccessMode.NO_ACCESS
                        )
                        pos += 1
            else:
                self.update_access_rights(e.value)
        elif e.index == 4:
            self.security_setup_reference = e.value
        else:
            e.error = ErrorCode.READ_WRITE_DENIED

    setValue = _deprecated_method(set_value, "setValue", "set_value")

    def load(self, reader):
        """Restore COSEM attributes from the supplied Gurux XML reader."""
        str_ = _api_value(
            reader, "read_element_content_as_string", "readElementContentAsString"
        )("Secret")
        if str_ is None:
            self.secret = None
        else:
            self.secret = GXByteBuffer.hex_to_bytes(str_)
        self.security_setup_reference = _api_value(
            reader, "read_element_content_as_string", "readElementContentAsString"
        )("SecuritySetupReference")

    def save(self, writer):
        """Write the current COSEM attributes to the supplied Gurux XML writer."""
        _api_value(writer, "write_element_string", "writeElementString")(
            "Secret", GXByteBuffer.hex(self.secret)
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "SecuritySetupReference", self.security_setup_reference
        )

    logical_name, logicalName = _migrated_attribute("logicalName", "logical_name")
    object_list, objectList = _migrated_attribute("objectList", "object_list")
    security_setup_reference, securitySetupReference = _migrated_attribute(
        "securitySetupReference", "security_setup_reference"
    )
