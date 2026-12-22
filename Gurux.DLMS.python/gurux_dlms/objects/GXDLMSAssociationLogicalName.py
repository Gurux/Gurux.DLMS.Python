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
"""Public protocol APIs for GXDLMSAssociationLogicalName; obsolete spellings remain compatible."""

from copy import copy, deepcopy

from ..GXDLMSConverter import GXDLMSConverter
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
from ..enums import DataType, ObjectType, Authentication
from .enums import AssociationStatus
from .GXDLMSObjectCollection import GXDLMSObjectCollection
from . import _xml_access_rights
from .GXApplicationContextName import GXApplicationContextName
from .GXxDLMSContextType import GXxDLMSContextType
from .GXAuthenticationMechanismName import GXAuthenticationMechanismName
from ..ValueEventArgs import ValueEventArgs
from ..GXSecure import GXSecure
from ..enums.Conformance import Conformance
from ..enums.AccessMode import AccessMode
from ..enums.MethodAccessMode import MethodAccessMode
from ..enums.AccessMode3 import AccessMode3
from ..enums.MethodAccessMode3 import MethodAccessMode3
from ..GXBitString import GXBitString
from ..internal._GXLocalizer import _GXLocalizer


# pylint: disable=too-many-instance-attributes,too-many-public-methods
class GXDLMSAssociationLogicalName(GXDLMSObject, IGXDLMSBase):
    """
    Online help:
    http://www.gurux.fi/Gurux.DLMS.Objects.GXDLMSAssociationLogicalName
    """

    def __init__(self, ln="0.0.40.0.0.255"):
        """
        Constructor.

        ln : Logical Name of the object.
        sn : Short Name of the object.
        """
        GXDLMSObject.__init__(self, ObjectType.ASSOCIATION_LOGICAL_NAME, ln)
        self.object_list = GXDLMSObjectCollection(self)
        self.application_context_name = GXApplicationContextName()
        self.x_dlms_context_info = GXxDLMSContextType()
        self.authentication_mechanism_name = GXAuthenticationMechanismName()
        self.user_list = []
        self.version = 2
        self.association_status = AssociationStatus.NON_ASSOCIATED
        self.client_sap = None
        self.server_sap = None
        self.secret = None
        self.security_setup_reference = None
        self.user_list = []
        self.current_user = None

    #
    # Updates secret.
    #
    # @param client
    # DLMS client.
    # Action bytes.
    #
    @_canonical_api("updateSecret", "update_secret", "instance", {}, "method")
    def update_secret(self, client):
        """Updates secret. DLMS client. Action bytes."""
        if self.authentication_mechanism_name.mechanism_id == Authentication.NONE:
            raise ValueError("Invalid authentication level in MechanismId.")
        if self.authentication_mechanism_name.mechanism_id == Authentication.HIGH_GMAC:
            raise ValueError("HighGMAC secret is updated using Security setup.")
        if self.authentication_mechanism_name.mechanism_id == Authentication.LOW:
            return client.write(self, 7)
        #  Action is used to update High authentication password.
        return client.method(self, 2, self.secret, DataType.OCTET_STRING)

    updateSecret = _deprecated_method(update_secret, "updateSecret", "update_secret")

    #
    # Add user to user list.
    #
    # @param client
    # DLMS client.
    # @param id
    # User ID.
    # @param name
    # User name.
    # Action bytes.
    #
    @_canonical_api("addUser", "add_user", "instance", {}, "method")
    def add_user(self, client, id_, name):
        """Add user to user list. DLMS client. User ID. User name. Action bytes."""
        data = GXByteBuffer()
        data.set_uint8(DataType.STRUCTURE)
        #  Add structure size.
        data.set_uint8(2)
        _GXCommon.set_data(None, data, DataType.UINT8, id_)
        _GXCommon.set_data(None, data, DataType.STRING, name)
        return client.method(self, 5, data.array(), DataType.STRUCTURE)

    addUser = _deprecated_method(add_user, "addUser", "add_user")

    #
    # Remove user from user list.
    #
    # @param client
    # DLMS client.
    # @param id
    # User ID.
    # @param name
    # User name.
    # Action bytes.
    #
    @_canonical_api("removeUser", "remove_user", "instance", {}, "method")
    def remove_user(self, client, id_, name):
        """Remove user from user list. DLMS client. User ID. User name. Action bytes."""
        data = GXByteBuffer()
        data.set_uint8(DataType.STRUCTURE)
        #  Add structure size.
        data.set_uint8(2)
        _GXCommon.set_data(None, data, DataType.UINT8, id_)
        _GXCommon.set_data(None, data, DataType.STRING, name)
        return client.method(self, 6, data.array(), DataType.STRUCTURE)

    removeUser = _deprecated_method(remove_user, "removeUser", "remove_user")

    @_canonical_api("getValues", "get_values", "instance", {}, "method")
    def get_values(self):
        """Return native COSEM attribute values in protocol index order."""
        return [
            self.logical_name,
            self.object_list,
            [self.client_sap, self.server_sap],
            self.application_context_name,
            self.x_dlms_context_info,
            self.authentication_mechanism_name,
            self.secret,
            self.association_status,
            self.security_setup_reference,
            self.user_list,
            self.current_user,
        ]

    getValues = _deprecated_method(get_values, "getValues", "get_values")

    def invoke(self, settings, e):
        # pylint: disable=bad-option-value,redefined-variable-type
        #  Check reply_to_HLS_authentication
        """Dispatch a COSEM method request and record unsupported access on the event."""
        if e.index == 1:
            serverChallenge = None
            clientChallenge = None
            ic = 0
            readSecret = []
            accept = True
            if settings.authentication == Authentication.HIGH_ECDSA:
                raise ValueError("ECDSA is not implemented.")
            if settings.authentication == Authentication.HIGH_GMAC:
                readSecret = settings.source_system_title
                bb = GXByteBuffer(e.parameters)
                bb.get_uint8()
                ic = bb.get_uint32()
            else:
                readSecret = self.secret
            serverChallenge = GXSecure.secure(
                settings,
                settings.cipher,
                ic,
                settings.server_to_client_challenge,
                readSecret,
            )
            clientChallenge = e.parameters
            accept = serverChallenge == clientChallenge
            if accept:
                if settings.authentication in (
                    Authentication.HIGH_GMAC,
                    Authentication.HIGH_ECDSA,
                ):
                    readSecret = settings.cipher.get_system_title()
                    ic = settings.cipher.invocation_counter
                    settings.cipher.invocation_counter += 1
                else:
                    readSecret = self.secret
                tmp = GXSecure.secure(
                    settings,
                    settings.cipher,
                    ic,
                    settings.get_client_to_server_challenge(),
                    readSecret,
                )
                self.association_status = AssociationStatus.ASSOCIATED
                return tmp
            self.association_status = AssociationStatus.NON_ASSOCIATED
            e.error = ErrorCode.READ_WRITE_DENIED
        elif e.index == 2:
            if not e.parameters:
                e.error = ErrorCode.READ_WRITE_DENIED
            else:
                self.secret = e.parameters
        elif e.index == 5:
            if not e.parameters:
                e.error = ErrorCode.READ_WRITE_DENIED
            else:
                self.user_list.append((e.parameters[0], str(e.parameters[1])))
        elif e.index == 6:
            tmp = e.parameters
            if not tmp:
                e.error = ErrorCode.READ_WRITE_DENIED
            else:
                id_ = tmp[0]
                name = str(tmp[1])
                for k, v in self.user_list:
                    if k == id_ and v == name:
                        self.user_list.remove(k)
                        break
        else:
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
        if all_ or not self.is_read(3):
            attributes.append(3)
        if all_ or not self.is_read(4):
            attributes.append(4)
        if all_ or not self.is_read(5):
            attributes.append(5)
        if all_ or not self.is_read(6):
            attributes.append(6)
        if all_ or not self.is_read(7):
            attributes.append(7)
        if all_ or not self.is_read(8):
            attributes.append(8)
        if self.version > 0 and (all_ or not self.is_read(9)):
            attributes.append(9)
        if self.version > 1:
            if all_ or not self.is_read(10):
                attributes.append(10)
            if all_ or not self.is_read(11):
                attributes.append(11)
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
        if self.version > 1:
            return 11
        if self.version > 0:
            return 9
        return 8

    getAttributeCount = _deprecated_method(
        get_attribute_count, "getAttributeCount", "get_attribute_count"
    )

    @_canonical_api("getMethodCount", "get_method_count", "instance", {}, "method")
    def get_method_count(self):
        """Return the number of methods supported by this object version."""
        if self.version > 1:
            return 6
        return 4

    getMethodCount = _deprecated_method(
        get_method_count, "getMethodCount", "get_method_count"
    )

    @_canonical_api("getObjects", "get_objects", "instance", {}, "method")
    def get_objects(self, settings, e):
        """Return the current objects value."""
        data = GXByteBuffer()
        if settings.index == 0:
            settings.set_count(len(self.object_list))
            data.set_uint8(DataType.ARRAY)
            _GXCommon.set_object_count(len(self.object_list), data)
        pos = 0
        for it in self.object_list:
            pos += 1
            if not pos <= settings.index:
                data.set_uint8(DataType.STRUCTURE)
                data.set_uint8(4)
                _GXCommon.set_data(
                    settings,
                    data,
                    DataType.UINT16,
                    it.object_type,
                )
                _GXCommon.set_data(settings, data, DataType.UINT8, it.version)
                _GXCommon.set_data(
                    settings,
                    data,
                    DataType.OCTET_STRING,
                    _GXCommon.logical_name_to_bytes(it.logical_name),
                )
                self.__getAccessRights(settings, it, e.server, data)
                settings.index = settings.index + 1
                if settings.is_server:
                    if not e.skip_max_pdu_size and len(data) >= settings.max_pdu_size:
                        break
        return data

    getObjects = _deprecated_method(get_objects, "getObjects", "get_objects")

    def __getAccessRights(self, settings, item, server, data):
        """Return the protocol representation of access rights."""
        data.set_uint8(DataType.STRUCTURE)
        data.set_uint8(2)
        if server is None:
            data.set_uint8(DataType.ARRAY)
            data.set_uint8(0)
            data.set_uint8(DataType.ARRAY)
            data.set_uint8(0)
        else:
            data.set_uint8(DataType.ARRAY)
            cnt = item.get_attribute_count()
            data.set_uint8(cnt)
            e = ValueEventArgs(server, item, 0, 0, None)
            pos = 0
            while pos != cnt:
                e.index = pos + 1
                m = _api_value(
                    server, "on_get_attribute_access", "onGetAttributeAccess"
                )(e)
                data.set_uint8(DataType.STRUCTURE)
                data.set_uint8(3)
                _GXCommon.set_data(settings, data, DataType.INT8, pos + 1)
                _GXCommon.set_data(settings, data, DataType.ENUM, m)
                _GXCommon.set_data(settings, data, DataType.NONE, None)
                pos += 1
            data.set_uint8(DataType.ARRAY)
            cnt = item.get_method_count()
            data.set_uint8(cnt)
            pos = 0
            while pos != cnt:
                e.index = pos + 1
                data.set_uint8(DataType.STRUCTURE)
                data.set_uint8(2)
                _GXCommon.set_data(settings, data, DataType.INT8, pos + 1)
                m = _api_value(server, "on_get_method_access", "onGetMethodAccess")(e)
                if self.version == 0:
                    _GXCommon.set_data(settings, data, DataType.BOOLEAN, m != 0)
                else:
                    _GXCommon.set_data(settings, data, DataType.ENUM, m)
                pos += 1

    @_canonical_api(
        "updateAccessRights", "update_access_rights", "instance", {}, "method"
    )
    def update_access_rights(self, obj, buff):
        """Execute the update access rights operation using the supplied protocol state."""
        if buff:
            for attributeAccess in buff[0]:
                id_ = attributeAccess[0]
                tmp = attributeAccess[1]
                if self.version < 3:
                    obj.set_access(id_, AccessMode(tmp))
                else:
                    obj.set_access(id_, AccessMode3(tmp))

            for methodAccess in buff[1]:
                id_ = methodAccess[0]
                tmp = 0
                if isinstance(methodAccess[1], bool):
                    if methodAccess[1]:
                        tmp = 1
                    else:
                        tmp = 0
                else:
                    tmp = methodAccess[1]
                if self.version < 3:
                    obj.set_method_access(id_, MethodAccessMode(tmp))
                else:
                    obj.set_method_access3(id_, MethodAccessMode3(tmp))

    updateAccessRights = _deprecated_method(
        update_access_rights, "updateAccessRights", "update_access_rights"
    )

    @_canonical_api("getUserList", "get_user_list", "instance", {}, "method")
    def get_user_list(self, settings):
        """Return the current user list value."""
        data = GXByteBuffer()
        if settings.index == 0:
            settings.set_count(len(self.user_list))
            data.set_uint8(DataType.ARRAY)
            _GXCommon.set_object_count(len(self.user_list), data)
        pos = 0
        for k, v in self.user_list:
            pos += 1
            if not pos <= settings.index:
                settings.index = settings.index + 1
                data.set_uint8(DataType.STRUCTURE)
                data.set_uint8(2)
                _GXCommon.set_data(settings, data, DataType.UINT8, k)
                _GXCommon.set_data(settings, data, DataType.STRING, v)
        return data

    getUserList = _deprecated_method(get_user_list, "getUserList", "get_user_list")

    @_canonical_api("getNames", "get_names", "instance", {}, "method")
    def get_names(self):
        """Return display labels in COSEM attribute-index order."""
        return (
            _GXLocalizer.gettext("Logical name"),
            _GXLocalizer.gettext("Object list"),
            _GXLocalizer.gettext("Associated partners id"),
            _GXLocalizer.gettext("Application context name"),
            _GXLocalizer.gettext("x dlms context info"),
            _GXLocalizer.gettext("Authentication mechanism name"),
            _GXLocalizer.gettext("Secret"),
            _GXLocalizer.gettext("Association status"),
        )

    getNames = _deprecated_method(get_names, "getNames", "get_names")

    @_canonical_api("getMethodNames", "get_method_names", "instance", {}, "method")
    def get_method_names(self):
        """Return display labels in COSEM method-index order."""
        return (
            _GXLocalizer.gettext("Reply to hls authentication"),
            _GXLocalizer.gettext("Change hls secret"),
            _GXLocalizer.gettext("Add object"),
            _GXLocalizer.gettext("Remove object"),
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
            ret = DataType.STRUCTURE
        elif index == 4:
            ret = DataType.STRUCTURE
        elif index == 5:
            ret = DataType.STRUCTURE
        elif index == 6:
            ret = DataType.STRUCTURE
        elif index == 7:
            ret = DataType.OCTET_STRING
        elif index == 8:
            ret = DataType.ENUM
        elif self.version > 0 and index == 9:
            ret = DataType.OCTET_STRING
        elif self.version > 1 and index == 10:
            ret = DataType.ARRAY
        elif self.version > 1 and index == 11:
            ret = DataType.STRUCTURE
        else:
            raise ValueError("getDataType failed. Invalid attribute index.")
        return ret

    getDataType = _deprecated_method(get_data_type, "getDataType", "get_data_type")

    @_canonical_api("getValue", "get_value", "instance", {}, "method")
    def get_value(self, settings, e):
        # pylint: disable=bad-option-value,redefined-variable-type
        """Read the requested COSEM attribute and report invalid access in the event."""
        if e.index == 1:
            ret = _GXCommon.logical_name_to_bytes(self.logical_name)
        elif e.index == 2:
            ret = self.get_objects(settings, e)
        elif e.index == 3:
            data = GXByteBuffer()
            data.set_uint8(DataType.STRUCTURE)
            data.set_uint8(2)
            data.set_uint8(DataType.INT8)
            data.set_uint8(self.client_sap)
            data.set_uint8(DataType.UINT16)
            data.set_uint16(self.server_sap)
            ret = data
        elif e.index == 4:
            data = GXByteBuffer()
            data.set_uint8(DataType.STRUCTURE)
            data.set_uint8(0x7)
            _GXCommon.set_data(
                settings,
                data,
                DataType.UINT8,
                self.application_context_name.joint_iso_ctt,
            )
            _GXCommon.set_data(
                settings, data, DataType.UINT8, self.application_context_name.country
            )
            _GXCommon.set_data(
                settings,
                data,
                DataType.UINT16,
                self.application_context_name.country_name,
            )
            _GXCommon.set_data(
                settings,
                data,
                DataType.UINT8,
                self.application_context_name.identified_organization,
            )
            _GXCommon.set_data(
                settings,
                data,
                DataType.UINT8,
                self.application_context_name.dlms_ua,
            )
            _GXCommon.set_data(
                settings,
                data,
                DataType.UINT8,
                self.application_context_name.application_context,
            )
            _GXCommon.set_data(
                settings,
                data,
                DataType.UINT8,
                self.application_context_name.context_id,
            )
            ret = data
        elif e.index == 5:
            data = GXByteBuffer()
            data.set_uint8(DataType.STRUCTURE)
            data.set_uint8(6)
            _GXCommon.set_data(
                settings,
                data,
                DataType.BITSTRING,
                GXBitString(self.x_dlms_context_info.conformance, 24),
            )
            _GXCommon.set_data(
                settings,
                data,
                DataType.UINT16,
                self.x_dlms_context_info.max_receive_pdu_size,
            )
            _GXCommon.set_data(
                settings,
                data,
                DataType.UINT16,
                self.x_dlms_context_info.max_send_pdu_size,
            )
            _GXCommon.set_data(
                settings,
                data,
                DataType.UINT8,
                self.x_dlms_context_info.dlms_version_number,
            )
            _GXCommon.set_data(
                settings,
                data,
                DataType.INT8,
                self.x_dlms_context_info.quality_of_service,
            )
            _GXCommon.set_data(
                settings,
                data,
                DataType.OCTET_STRING,
                self.x_dlms_context_info.cyphering_info,
            )
            ret = data
        elif e.index == 6:
            data = GXByteBuffer()
            data.set_uint8(DataType.STRUCTURE)
            data.set_uint8(0x7)
            _GXCommon.set_data(
                settings,
                data,
                DataType.UINT8,
                self.authentication_mechanism_name.joint_iso_ctt,
            )
            _GXCommon.set_data(
                settings,
                data,
                DataType.UINT8,
                self.authentication_mechanism_name.country,
            )
            _GXCommon.set_data(
                settings,
                data,
                DataType.UINT16,
                self.authentication_mechanism_name.country_name,
            )
            _GXCommon.set_data(
                settings,
                data,
                DataType.UINT8,
                self.authentication_mechanism_name.identified_organization,
            )
            _GXCommon.set_data(
                settings,
                data,
                DataType.UINT8,
                self.authentication_mechanism_name.dlms_ua,
            )
            _GXCommon.set_data(
                settings,
                data,
                DataType.UINT8,
                self.authentication_mechanism_name.authentication_mechanism_name,
            )
            _GXCommon.set_data(
                settings,
                data,
                DataType.UINT8,
                self.authentication_mechanism_name.mechanism_id,
            )
            ret = data
        elif e.index == 7:
            ret = self.secret
        elif e.index == 8:
            ret = self.association_status
        elif e.index == 9:
            ret = _GXCommon.logical_name_to_bytes(self.security_setup_reference)
        elif e.index == 10:
            ret = self.get_user_list(settings)
        elif e.index == 11:
            data = GXByteBuffer()
            data.set_uint8(DataType.STRUCTURE)
            data.set_uint8(2)
            if self.current_user is None:
                _GXCommon.set_data(settings, data, DataType.UINT8, 0)
                _GXCommon.set_data(settings, data, DataType.STRING, None)
            else:
                _GXCommon.set_data(settings, data, DataType.UINT8, self.current_user[0])
                _GXCommon.set_data(
                    settings, data, DataType.STRING, self.current_user[1]
                )
            ret = data
        else:
            ret = None
            e.error = ErrorCode.READ_WRITE_DENIED
        return ret

    getValue = _deprecated_method(get_value, "getValue", "get_value")

    @_canonical_api("updateObjectList", "update_object_list", "instance", {}, "method")
    def update_object_list(self, settings, target, value):
        # pylint: disable=import-outside-toplevel,unidiomatic-typecheck
        """Execute the update object list operation using the supplied protocol state."""
        from .._GXObjectFactory import _GXObjectFactory

        target.clear()
        if value:
            for item in value:
                type_ = item[0]
                version = item[1]
                ln = _GXCommon.to_logical_name(item[2])
                obj = settings.objects.find_by_ln(type_, ln)
                if obj is None:
                    obj = _GXObjectFactory.create_object(type_)
                    obj.logical_name = ln
                    obj.version = version
                if type(obj) != GXDLMSObject:
                    self.update_access_rights(obj, item[3])
                    target.append(obj)

    updateObjectList = _deprecated_method(
        update_object_list, "updateObjectList", "update_object_list"
    )

    @_canonical_api(
        "updateApplicationContextName",
        "update_application_context_name",
        "instance",
        {},
        "method",
    )
    def update_application_context_name(self, value):
        """Execute the update application context name operation using the supplied protocol state."""
        if isinstance(value, bytearray):
            buff = GXByteBuffer(value)
            if buff.get_uint8(0) == 0x60:
                self.application_context_name.joint_iso_ctt = 0
                self.application_context_name.country = 0
                self.application_context_name.country_name = 0
                buff.position = buff.position + 3
                self.application_context_name.identified_organization = buff.get_uint8()
                self.application_context_name.dlms_ua = buff.get_uint8()
                self.application_context_name.application_context = buff.get_uint8()
                self.application_context_name.context_id = buff.get_uint8()
            else:
                if buff.get_uint8() != 2 and buff.get_uint8() != 7:
                    raise ValueError()
                if buff.get_uint8() != 0x11:
                    raise ValueError()
                self.application_context_name.joint_iso_ctt = buff.get_uint8()
                if buff.get_uint8() != 0x11:
                    raise ValueError()
                self.application_context_name.country = buff.get_uint8()
                if buff.get_uint8() != 0x12:
                    raise ValueError()
                self.application_context_name.country_name = buff.get_uint16()
                if buff.get_uint8() != 0x11:
                    raise ValueError()
                self.application_context_name.identified_organization = buff.get_uint8()
                if buff.get_uint8() != 0x11:
                    raise ValueError()
                self.application_context_name.dlms_ua = buff.get_uint8()
                if buff.get_uint8() != 0x11:
                    raise ValueError()
                self.application_context_name.application_context = buff.get_uint8()
                if buff.get_uint8() != 0x11:
                    raise ValueError()
                self.application_context_name.context_id = buff.get_uint8()
        else:
            if value:
                self.application_context_name.joint_iso_ctt = value[0]
                self.application_context_name.country = value[1]
                self.application_context_name.country_name = value[2]
                self.application_context_name.identified_organization = value[3]
                self.application_context_name.dlms_ua = value[4]
                self.application_context_name.application_context = value[5]
                self.application_context_name.context_id = value[6]

    updateApplicationContextName = _deprecated_method(
        update_application_context_name,
        "updateApplicationContextName",
        "update_application_context_name",
    )

    @_canonical_api(
        "updateAuthenticationMechanismName",
        "update_authentication_mechanism_name",
        "instance",
        {},
        "method",
    )
    def update_authentication_mechanism_name(self, value):
        """Execute the update authentication mechanism name operation using the supplied protocol state."""
        if value:
            if isinstance(value, bytearray):
                buff = GXByteBuffer(value)
                if buff.get_uint8(0) == 0x60:
                    self.authentication_mechanism_name.joint_iso_ctt = 0
                    self.authentication_mechanism_name.country = 0
                    self.authentication_mechanism_name.country_name = 0
                    buff.position = buff.position + 3
                    self.authentication_mechanism_name.identified_organization = (
                        buff.get_uint8()
                    )
                    self.authentication_mechanism_name.dlms_ua = buff.get_uint8()
                    self.authentication_mechanism_name.authentication_mechanism_name = (
                        buff.get_uint8()
                    )
                    self.authentication_mechanism_name.mechanism_id = buff.get_uint8()
                else:
                    if buff.get_uint8() != 2 and buff.get_uint8() != 7:
                        raise ValueError()
                    if buff.get_uint8() != 0x11:
                        raise ValueError()
                    self.authentication_mechanism_name.joint_iso_ctt = buff.get_uint8()
                    if buff.get_uint8() != 0x11:
                        raise ValueError()
                    self.authentication_mechanism_name.country = buff.get_uint8()
                    if buff.get_uint8() != 0x12:
                        raise ValueError()
                    self.authentication_mechanism_name.country_name = buff.get_uint16()
                    if buff.get_uint8() != 0x11:
                        raise ValueError()
                    self.authentication_mechanism_name.identified_organization = (
                        buff.get_uint8()
                    )
                    if buff.get_uint8() != 0x11:
                        raise ValueError()
                    self.authentication_mechanism_name.dlms_ua = buff.get_uint8()
                    if buff.get_uint8() != 0x11:
                        raise ValueError()
                    self.authentication_mechanism_name.authentication_mechanism_name = (
                        buff.get_uint8()
                    )
                    if buff.get_uint8() != 0x11:
                        raise ValueError()
                    self.authentication_mechanism_name.mechanism_id = buff.get_uint8()
            else:
                if value:
                    self.authentication_mechanism_name.joint_iso_ctt = value[0]
                    self.authentication_mechanism_name.country = value[1]
                    self.authentication_mechanism_name.country_name = value[2]
                    self.authentication_mechanism_name.identified_organization = value[
                        3
                    ]
                    self.authentication_mechanism_name.dlms_ua = value[4]
                    self.authentication_mechanism_name.authentication_mechanism_name = (
                        value[5]
                    )
                    self.authentication_mechanism_name.mechanism_id = value[6]

    updateAuthenticationMechanismName = _deprecated_method(
        update_authentication_mechanism_name,
        "updateAuthenticationMechanismName",
        "update_authentication_mechanism_name",
    )

    @_canonical_api("setValue", "set_value", "instance", {}, "method")
    def set_value(self, settings, e):
        """Assign a decoded COSEM attribute and report invalid access in the event."""
        if e.index == 1:
            self.logical_name = _GXCommon.to_logical_name(e.value)
        elif e.index == 2:
            self.update_object_list(settings, self.object_list, e.value)
        elif e.index == 3:
            if e.value:
                self.client_sap = e.value[0]
                self.server_sap = e.value[1]
        elif e.index == 4:
            self.update_application_context_name(e.value)
        elif e.index == 5:
            if e.value:
                self.x_dlms_context_info.conformance = Conformance(
                    e.value[0].to_integer()
                )
                self.x_dlms_context_info.max_receive_pdu_size = e.value[1]
                self.x_dlms_context_info.max_send_pdu_size = e.value[2]
                self.x_dlms_context_info.dlms_version_number = e.value[3]
                self.x_dlms_context_info.quality_of_service = e.value[4]
                self.x_dlms_context_info.cyphering_info = e.value[5]
        elif e.index == 6:
            self.update_authentication_mechanism_name(e.value)
        elif e.index == 7:
            self.secret = e.value
        elif e.index == 8:
            # pylint: disable=bad-option-value,redefined-variable-type
            if e.value is None:
                self.association_status = AssociationStatus.NON_ASSOCIATED
            else:
                self.association_status = e.value
        elif e.index == 9:
            self.security_setup_reference = _GXCommon.to_logical_name(e.value)
        elif e.index == 10:
            self.user_list = []
            if e.value:
                for tmp in e.value:
                    item = tmp
                    self.user_list.append((int(item[0]), str(item[1])))
        elif e.index == 11:
            if e.value:
                tmp = e.value
                self.current_user = (tmp[0], str(tmp[1]))
            else:
                self.current_user = None
        else:
            e.error = ErrorCode.READ_WRITE_DENIED

    setValue = _deprecated_method(set_value, "setValue", "set_value")

    def load(self, reader):
        """Restore COSEM attributes from the supplied Gurux XML reader."""
        # pylint: disable=import-outside-toplevel
        from .._GXObjectFactory import _GXObjectFactory

        self.object_list.clear()
        if reader.name() == "ObjectList":
            entries = reader.current_element
            for node in entries:
                if not node.tag.startswith("GXDLMS") or not node.findtext("LN"):
                    raise ValueError("Invalid association object reference.")
                kind = GXDLMSConverter.value_of_object_type(node.tag[6:])
                obj = _GXObjectFactory.create_object(kind)
                obj.logical_name = node.findtext("LN")
                obj.version = int(node.findtext("Version", "0"))
                for field in _xml_access_rights.ACCESS_FIELDS:
                    text = node.findtext(field)
                    if text:
                        _xml_access_rights.read_access_rights(obj, field, text)
                self.object_list.append(obj)
            for _ in entries.iter():
                if reader.is_eof():
                    return
                reader.get_next()
        self.client_sap = reader.read_element_content_as_int("ClientSAP")
        self.server_sap = reader.read_element_content_as_int("ServerSAP")
        if reader.is_start_element("ApplicationContextName", True):
            self.application_context_name.joint_iso_ctt = (
                reader.read_element_content_as_int("JointIsoCtt")
            )
            self.application_context_name.country = reader.read_element_content_as_int(
                "Country"
            )
            self.application_context_name.country_name = (
                reader.read_element_content_as_int("CountryName")
            )
            self.application_context_name.identified_organization = (
                reader.read_element_content_as_int("IdentifiedOrganization")
            )
            self.application_context_name.dlms_ua = reader.read_element_content_as_int(
                "DlmsUA"
            )
            self.application_context_name.application_context = (
                reader.read_element_content_as_int("ApplicationContext")
            )
            self.application_context_name.context_id = (
                reader.read_element_content_as_int("ContextId")
            )
            reader.read_end_element("ApplicationContextName")
        if reader.is_start_element("XDLMSContextInfo", True):
            self.x_dlms_context_info.conformance = Conformance(
                reader.read_element_content_as_int("Conformance")
            )
            self.x_dlms_context_info.max_receive_pdu_size = (
                reader.read_element_content_as_int("MaxReceivePduSize")
            )
            self.x_dlms_context_info.max_send_pdu_size = (
                reader.read_element_content_as_int("MaxSendPduSize")
            )
            self.x_dlms_context_info.dlms_version_number = (
                reader.read_element_content_as_int("DlmsVersionNumber")
            )
            self.x_dlms_context_info.quality_of_service = (
                reader.read_element_content_as_int("QualityOfService")
            )
            self.x_dlms_context_info.cyphering_info = GXByteBuffer.hex_to_bytes(
                reader.read_element_content_as_string("CypheringInfo")
            )
            reader.read_end_element("XDLMSContextInfo")
        if reader.is_start_element("AuthenticationMechanismName", True):
            self.authentication_mechanism_name.joint_iso_ctt = (
                reader.read_element_content_as_int("JointIsoCtt")
            )
            self.authentication_mechanism_name.country = (
                reader.read_element_content_as_int("Country")
            )
            self.authentication_mechanism_name.country_name = (
                reader.read_element_content_as_int("CountryName")
            )
            self.authentication_mechanism_name.identified_organization = (
                reader.read_element_content_as_int("IdentifiedOrganization")
            )
            self.authentication_mechanism_name.dlms_ua = (
                reader.read_element_content_as_int("DlmsUA")
            )
            self.authentication_mechanism_name.authentication_mechanism_name = (
                reader.read_element_content_as_int("AuthenticationMechanismName")
            )
            self.authentication_mechanism_name.mechanism_id = (
                reader.read_element_content_as_int("MechanismId")
            )
            reader.read_end_element("AuthenticationMechanismName")
        str_ = reader.read_element_content_as_string("Secret")
        if str_ is None:
            self.secret = None
        else:
            self.secret = GXByteBuffer.hex_to_bytes(str_)
        self.association_status = reader.read_element_content_as_int(
            "AssociationStatus"
        )
        self.security_setup_reference = reader.read_element_content_as_string(
            "SecuritySetupReference"
        )

    def post_load(self, reader):
        """Resolve forward references without changing another association's rights."""
        for index, entry in enumerate(self.object_list):
            target = reader.objects.find_by_ln(entry.object_type, entry.logical_name)
            if target is None:
                continue
            if target is self:
                self.object_list[index] = self
                continue
            obj = copy(target)
            obj.parent = self.object_list
            obj.attributes = deepcopy(target.attributes)
            obj.method_attributes = deepcopy(target.method_attributes)
            for attr in entry.attributes:
                obj.set_access(attr.index, attr.access)
                obj.set_access3(attr.index, attr.access3)
            for method in entry.method_attributes:
                obj.set_method_access(method.index, method.method_access)
                obj.set_method_access3(method.index, method.method_access3)
            self.object_list[index] = obj

    def save(self, writer):
        """Write the current COSEM attributes to the supplied Gurux XML writer."""
        if self.object_list:
            writer.write_start_element("ObjectList")
            for obj in self.object_list:
                writer.write_start_element(
                    "GXDLMS" + GXDLMSConverter.object_type_to_string(obj.object_type)
                )
                writer.write_element_string("LN", obj.logical_name)
                if obj is not self:
                    if obj.version:
                        writer.write_element_string("Version", obj.version)
                    _xml_access_rights.write_access_rights(
                        writer.get_target(), obj, self.version
                    )
                writer.write_end_element()
            writer.write_end_element()
        writer.write_element_string("ClientSAP", self.client_sap)
        writer.write_element_string("ServerSAP", self.server_sap)
        if self.application_context_name:
            writer.write_start_element("ApplicationContextName")
            writer.write_element_string(
                "JointIsoCtt",
                self.application_context_name.joint_iso_ctt,
            )
            writer.write_element_string(
                "Country", self.application_context_name.country
            )
            writer.write_element_string(
                "CountryName",
                self.application_context_name.country_name,
            )
            writer.write_element_string(
                "IdentifiedOrganization",
                self.application_context_name.identified_organization,
            )
            writer.write_element_string("DlmsUA", self.application_context_name.dlms_ua)
            writer.write_element_string(
                "ApplicationContext",
                self.application_context_name.application_context,
            )
            writer.write_element_string(
                "ContextId",
                int(self.application_context_name.context_id),
            )
            writer.write_end_element()
        if self.x_dlms_context_info:
            writer.write_start_element("XDLMSContextInfo")
            writer.write_element_string(
                "Conformance", int(self.x_dlms_context_info.conformance)
            )
            writer.write_element_string(
                "MaxReceivePduSize",
                self.x_dlms_context_info.max_receive_pdu_size,
            )
            writer.write_element_string(
                "MaxSendPduSize",
                self.x_dlms_context_info.max_send_pdu_size,
            )
            writer.write_element_string(
                "DlmsVersionNumber",
                self.x_dlms_context_info.dlms_version_number,
            )
            writer.write_element_string(
                "QualityOfService",
                self.x_dlms_context_info.quality_of_service,
            )
            writer.write_element_string(
                "CypheringInfo",
                GXByteBuffer.hex(self.x_dlms_context_info.cyphering_info),
            )
            writer.write_end_element()
        if self.authentication_mechanism_name:
            writer.write_start_element("AuthenticationMechanismName")
            writer.write_element_string(
                "JointIsoCtt",
                self.authentication_mechanism_name.joint_iso_ctt,
            )
            writer.write_element_string(
                "Country", self.authentication_mechanism_name.country
            )
            writer.write_element_string(
                "CountryName",
                self.authentication_mechanism_name.country_name,
            )
            writer.write_element_string(
                "IdentifiedOrganization",
                self.authentication_mechanism_name.identified_organization,
            )
            writer.write_element_string(
                "DlmsUA",
                self.authentication_mechanism_name.dlms_ua,
            )
            writer.write_element_string(
                "AuthenticationMechanismName",
                self.authentication_mechanism_name.authentication_mechanism_name,
            )
            writer.write_element_string(
                "MechanismId",
                int(self.authentication_mechanism_name.mechanism_id),
            )
            writer.write_end_element()
        writer.write_element_string("Secret", GXByteBuffer.hex(self.secret))
        writer.write_element_string("AssociationStatus", int(self.association_status))
        writer.write_element_string(
            "SecuritySetupReference", self.security_setup_reference
        )

    application_context_name, applicationContextName = _migrated_attribute(
        "applicationContextName", "application_context_name"
    )
    association_status, associationStatus = _migrated_attribute(
        "associationStatus", "association_status"
    )
    authentication_mechanism_name, authenticationMechanismName = _migrated_attribute(
        "authenticationMechanismName", "authentication_mechanism_name"
    )
    client_sap, clientSAP = _migrated_attribute("clientSAP", "client_sap")
    current_user, currentUser = _migrated_attribute("currentUser", "current_user")
    logical_name, logicalName = _migrated_attribute("logicalName", "logical_name")
    object_list, objectList = _migrated_attribute("objectList", "object_list")
    security_setup_reference, securitySetupReference = _migrated_attribute(
        "securitySetupReference", "security_setup_reference"
    )
    server_sap, serverSAP = _migrated_attribute("serverSAP", "server_sap")
    user_list, userList = _migrated_attribute("userList", "user_list")
    x_dlms_context_info, xDLMSContextInfo = _migrated_attribute(
        "xDLMSContextInfo", "x_dlms_context_info"
    )
