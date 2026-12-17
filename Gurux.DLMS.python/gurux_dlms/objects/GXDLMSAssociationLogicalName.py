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
from ..enums import DataType, ObjectType, Authentication
from .enums import AssociationStatus
from .GXDLMSObjectCollection import GXDLMSObjectCollection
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
        if (
            _api_value(
                self.authentication_mechanism_name, "mechanism_id", "mechanismId"
            )
            == Authentication.NONE
        ):
            raise ValueError("Invalid authentication level in MechanismId.")
        if (
            _api_value(
                self.authentication_mechanism_name, "mechanism_id", "mechanismId"
            )
            == Authentication.HIGH_GMAC
        ):
            raise ValueError("HighGMAC secret is updated using Security setup.")
        if (
            _api_value(
                self.authentication_mechanism_name, "mechanism_id", "mechanismId"
            )
            == Authentication.LOW
        ):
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
        _api_value(data, "set_uint8", "setUInt8")(DataType.STRUCTURE)
        #  Add structure size.
        _api_value(data, "set_uint8", "setUInt8")(2)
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
        _api_value(data, "set_uint8", "setUInt8")(DataType.STRUCTURE)
        #  Add structure size.
        _api_value(data, "set_uint8", "setUInt8")(2)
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
                _api_value(settings, "server_to_client_challenge", "stoCChallenge"),
                readSecret,
            )
            clientChallenge = e.parameters
            accept = serverChallenge == clientChallenge
            if accept:
                if settings.authentication in (
                    Authentication.HIGH_GMAC,
                    Authentication.HIGH_ECDSA,
                ):
                    readSecret = _api_value(
                        settings.cipher, "get_system_title", "getSystemTitle"
                    )()
                    ic = _api_value(
                        settings.cipher, "invocation_counter", "invocationCounter"
                    )
                    settings.cipher.invocation_counter += 1
                else:
                    readSecret = self.secret
                tmp = GXSecure.secure(
                    settings,
                    settings.cipher,
                    ic,
                    _api_value(settings, "get_client_to_server_challenge", "getCtoSChallenge")(),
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
            _api_value(settings, "set_count", "setCount")(len(self.object_list))
            _api_value(data, "set_uint8", "setUInt8")(DataType.ARRAY)
            _GXCommon.set_object_count(len(self.object_list), data)
        pos = 0
        for it in self.object_list:
            pos += 1
            if not pos <= settings.index:
                _api_value(data, "set_uint8", "setUInt8")(DataType.STRUCTURE)
                _api_value(data, "set_uint8", "setUInt8")(4)
                _GXCommon.set_data(
                    settings,
                    data,
                    DataType.UINT16,
                    _api_value(it, "object_type", "objectType"),
                )
                _GXCommon.set_data(settings, data, DataType.UINT8, it.version)
                _GXCommon.set_data(
                    settings,
                    data,
                    DataType.OCTET_STRING,
                    _GXCommon.logical_name_to_bytes(
                        _api_value(it, "logical_name", "logicalName")
                    ),
                )
                self.__getAccessRights(settings, it, e.server, data)
                settings.index = settings.index + 1
                if _api_value(settings, "is_server", "isServer"):
                    if not e.skip_max_pdu_size and len(data) >= _api_value(
                        settings, "max_pdu_size", "maxPduSize"
                    ):
                        break
        return data

    getObjects = _deprecated_method(get_objects, "getObjects", "get_objects")

    def __getAccessRights(self, settings, item, server, data):
        """Return the protocol representation of access rights."""
        _api_value(data, "set_uint8", "setUInt8")(DataType.STRUCTURE)
        _api_value(data, "set_uint8", "setUInt8")(2)
        if server is None:
            _api_value(data, "set_uint8", "setUInt8")(DataType.ARRAY)
            _api_value(data, "set_uint8", "setUInt8")(0)
            _api_value(data, "set_uint8", "setUInt8")(DataType.ARRAY)
            _api_value(data, "set_uint8", "setUInt8")(0)
        else:
            _api_value(data, "set_uint8", "setUInt8")(DataType.ARRAY)
            cnt = _api_value(item, "get_attribute_count", "getAttributeCount")()
            _api_value(data, "set_uint8", "setUInt8")(cnt)
            e = ValueEventArgs(server, item, 0, 0, None)
            pos = 0
            while pos != cnt:
                e.index = pos + 1
                m = _api_value(
                    server, "on_get_attribute_access", "onGetAttributeAccess"
                )(e)
                _api_value(data, "set_uint8", "setUInt8")(DataType.STRUCTURE)
                _api_value(data, "set_uint8", "setUInt8")(3)
                _GXCommon.set_data(settings, data, DataType.INT8, pos + 1)
                _GXCommon.set_data(settings, data, DataType.ENUM, m)
                _GXCommon.set_data(settings, data, DataType.NONE, None)
                pos += 1
            _api_value(data, "set_uint8", "setUInt8")(DataType.ARRAY)
            cnt = _api_value(item, "get_method_count", "getMethodCount")()
            _api_value(data, "set_uint8", "setUInt8")(cnt)
            pos = 0
            while pos != cnt:
                e.index = pos + 1
                _api_value(data, "set_uint8", "setUInt8")(DataType.STRUCTURE)
                _api_value(data, "set_uint8", "setUInt8")(2)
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
                    _api_value(obj, "set_access", "setAccess")(id_, AccessMode(tmp))
                else:
                    _api_value(obj, "set_access", "setAccess")(id_, AccessMode3(tmp))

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
                    _api_value(obj, "set_method_access", "setMethodAccess")(
                        id_, MethodAccessMode(tmp)
                    )
                else:
                    _api_value(obj, "set_method_access3", "setMethodAccess3")(
                        id_, MethodAccessMode3(tmp)
                    )

    updateAccessRights = _deprecated_method(
        update_access_rights, "updateAccessRights", "update_access_rights"
    )

    @_canonical_api("getUserList", "get_user_list", "instance", {}, "method")
    def get_user_list(self, settings):
        """Return the current user list value."""
        data = GXByteBuffer()
        if settings.index == 0:
            _api_value(settings, "set_count", "setCount")(len(self.user_list))
            _api_value(data, "set_uint8", "setUInt8")(DataType.ARRAY)
            _GXCommon.set_object_count(len(self.user_list), data)
        pos = 0
        for k, v in self.user_list:
            pos += 1
            if not pos <= settings.index:
                settings.index = settings.index + 1
                _api_value(data, "set_uint8", "setUInt8")(DataType.STRUCTURE)
                _api_value(data, "set_uint8", "setUInt8")(2)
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
            _api_value(data, "set_uint8", "setUInt8")(DataType.STRUCTURE)
            _api_value(data, "set_uint8", "setUInt8")(2)
            _api_value(data, "set_uint8", "setUInt8")(DataType.INT8)
            _api_value(data, "set_uint8", "setUInt8")(self.client_sap)
            _api_value(data, "set_uint8", "setUInt8")(DataType.UINT16)
            _api_value(data, "set_uint16", "setUInt16")(self.server_sap)
            ret = data
        elif e.index == 4:
            data = GXByteBuffer()
            _api_value(data, "set_uint8", "setUInt8")(DataType.STRUCTURE)
            _api_value(data, "set_uint8", "setUInt8")(0x7)
            _GXCommon.set_data(
                settings,
                data,
                DataType.UINT8,
                _api_value(
                    self.application_context_name, "joint_iso_ctt", "jointIsoCtt"
                ),
            )
            _GXCommon.set_data(
                settings, data, DataType.UINT8, self.application_context_name.country
            )
            _GXCommon.set_data(
                settings,
                data,
                DataType.UINT16,
                _api_value(
                    self.application_context_name, "country_name", "countryName"
                ),
            )
            _GXCommon.set_data(
                settings,
                data,
                DataType.UINT8,
                _api_value(
                    self.application_context_name,
                    "identified_organization",
                    "identifiedOrganization",
                ),
            )
            _GXCommon.set_data(
                settings,
                data,
                DataType.UINT8,
                _api_value(self.application_context_name, "dlms_ua", "dlmsUA"),
            )
            _GXCommon.set_data(
                settings,
                data,
                DataType.UINT8,
                _api_value(
                    self.application_context_name,
                    "application_context",
                    "applicationContext",
                ),
            )
            _GXCommon.set_data(
                settings,
                data,
                DataType.UINT8,
                _api_value(self.application_context_name, "context_id", "contextId"),
            )
            ret = data
        elif e.index == 5:
            data = GXByteBuffer()
            _api_value(data, "set_uint8", "setUInt8")(DataType.STRUCTURE)
            _api_value(data, "set_uint8", "setUInt8")(6)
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
                _api_value(
                    self.x_dlms_context_info,
                    "max_receive_pdu_size",
                    "maxReceivePduSize",
                ),
            )
            _GXCommon.set_data(
                settings,
                data,
                DataType.UINT16,
                _api_value(
                    self.x_dlms_context_info, "max_send_pdu_size", "maxSendPduSize"
                ),
            )
            _GXCommon.set_data(
                settings,
                data,
                DataType.UINT8,
                _api_value(
                    self.x_dlms_context_info, "dlms_version_number", "dlmsVersionNumber"
                ),
            )
            _GXCommon.set_data(
                settings,
                data,
                DataType.INT8,
                _api_value(
                    self.x_dlms_context_info, "quality_of_service", "qualityOfService"
                ),
            )
            _GXCommon.set_data(
                settings,
                data,
                DataType.OCTET_STRING,
                _api_value(self.x_dlms_context_info, "cyphering_info", "cypheringInfo"),
            )
            ret = data
        elif e.index == 6:
            data = GXByteBuffer()
            _api_value(data, "set_uint8", "setUInt8")(DataType.STRUCTURE)
            _api_value(data, "set_uint8", "setUInt8")(0x7)
            _GXCommon.set_data(
                settings,
                data,
                DataType.UINT8,
                _api_value(
                    self.authentication_mechanism_name, "joint_iso_ctt", "jointIsoCtt"
                ),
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
                _api_value(
                    self.authentication_mechanism_name, "country_name", "countryName"
                ),
            )
            _GXCommon.set_data(
                settings,
                data,
                DataType.UINT8,
                _api_value(
                    self.authentication_mechanism_name,
                    "identified_organization",
                    "identifiedOrganization",
                ),
            )
            _GXCommon.set_data(
                settings,
                data,
                DataType.UINT8,
                _api_value(self.authentication_mechanism_name, "dlms_ua", "dlmsUA"),
            )
            _GXCommon.set_data(
                settings,
                data,
                DataType.UINT8,
                _api_value(
                    self.authentication_mechanism_name,
                    "authentication_mechanism_name",
                    "authenticationMechanismName",
                ),
            )
            _GXCommon.set_data(
                settings,
                data,
                DataType.UINT8,
                _api_value(
                    self.authentication_mechanism_name, "mechanism_id", "mechanismId"
                ),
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
            _api_value(data, "set_uint8", "setUInt8")(DataType.STRUCTURE)
            _api_value(data, "set_uint8", "setUInt8")(2)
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
                obj = _api_value(settings.objects, "find_by_ln", "findByLN")(type_, ln)
                if obj is None:
                    obj = _GXObjectFactory.create_object(type_)
                    _api_slot(obj, "logical_name", "logicalName").value = ln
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
            if _api_value(buff, "get_uint8", "getUInt8")(0) == 0x60:
                _api_slot(
                    self.application_context_name, "joint_iso_ctt", "jointIsoCtt"
                ).value = 0
                self.application_context_name.country = 0
                _api_slot(
                    self.application_context_name, "country_name", "countryName"
                ).value = 0
                buff.position = buff.position + 3
                _api_slot(
                    self.application_context_name,
                    "identified_organization",
                    "identifiedOrganization",
                ).value = _api_value(buff, "get_uint8", "getUInt8")()
                _api_slot(self.application_context_name, "dlms_ua", "dlmsUA").value = (
                    _api_value(buff, "get_uint8", "getUInt8")()
                )
                _api_slot(
                    self.application_context_name,
                    "application_context",
                    "applicationContext",
                ).value = _api_value(buff, "get_uint8", "getUInt8")()
                _api_slot(
                    self.application_context_name, "context_id", "contextId"
                ).value = _api_value(buff, "get_uint8", "getUInt8")()
            else:
                if (
                    _api_value(buff, "get_uint8", "getUInt8")() != 2
                    and _api_value(buff, "get_uint8", "getUInt8")() != 7
                ):
                    raise ValueError()
                if _api_value(buff, "get_uint8", "getUInt8")() != 0x11:
                    raise ValueError()
                _api_slot(
                    self.application_context_name, "joint_iso_ctt", "jointIsoCtt"
                ).value = _api_value(buff, "get_uint8", "getUInt8")()
                if _api_value(buff, "get_uint8", "getUInt8")() != 0x11:
                    raise ValueError()
                self.application_context_name.country = _api_value(
                    buff, "get_uint8", "getUInt8"
                )()
                if _api_value(buff, "get_uint8", "getUInt8")() != 0x12:
                    raise ValueError()
                _api_slot(
                    self.application_context_name, "country_name", "countryName"
                ).value = _api_value(buff, "get_uint16", "getUInt16")()
                if _api_value(buff, "get_uint8", "getUInt8")() != 0x11:
                    raise ValueError()
                _api_slot(
                    self.application_context_name,
                    "identified_organization",
                    "identifiedOrganization",
                ).value = _api_value(buff, "get_uint8", "getUInt8")()
                if _api_value(buff, "get_uint8", "getUInt8")() != 0x11:
                    raise ValueError()
                _api_slot(self.application_context_name, "dlms_ua", "dlmsUA").value = (
                    _api_value(buff, "get_uint8", "getUInt8")()
                )
                if _api_value(buff, "get_uint8", "getUInt8")() != 0x11:
                    raise ValueError()
                _api_slot(
                    self.application_context_name,
                    "application_context",
                    "applicationContext",
                ).value = _api_value(buff, "get_uint8", "getUInt8")()
                if _api_value(buff, "get_uint8", "getUInt8")() != 0x11:
                    raise ValueError()
                _api_slot(
                    self.application_context_name, "context_id", "contextId"
                ).value = _api_value(buff, "get_uint8", "getUInt8")()
        else:
            if value:
                _api_slot(
                    self.application_context_name, "joint_iso_ctt", "jointIsoCtt"
                ).value = value[0]
                self.application_context_name.country = value[1]
                _api_slot(
                    self.application_context_name, "country_name", "countryName"
                ).value = value[2]
                _api_slot(
                    self.application_context_name,
                    "identified_organization",
                    "identifiedOrganization",
                ).value = value[3]
                _api_slot(self.application_context_name, "dlms_ua", "dlmsUA").value = (
                    value[4]
                )
                _api_slot(
                    self.application_context_name,
                    "application_context",
                    "applicationContext",
                ).value = value[5]
                _api_slot(
                    self.application_context_name, "context_id", "contextId"
                ).value = value[6]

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
                if _api_value(buff, "get_uint8", "getUInt8")(0) == 0x60:
                    _api_slot(
                        self.authentication_mechanism_name,
                        "joint_iso_ctt",
                        "jointIsoCtt",
                    ).value = 0
                    self.authentication_mechanism_name.country = 0
                    _api_slot(
                        self.authentication_mechanism_name,
                        "country_name",
                        "countryName",
                    ).value = 0
                    buff.position = buff.position + 3
                    _api_slot(
                        self.authentication_mechanism_name,
                        "identified_organization",
                        "identifiedOrganization",
                    ).value = _api_value(buff, "get_uint8", "getUInt8")()
                    _api_slot(
                        self.authentication_mechanism_name, "dlms_ua", "dlmsUA"
                    ).value = _api_value(buff, "get_uint8", "getUInt8")()
                    _api_slot(
                        self.authentication_mechanism_name,
                        "authentication_mechanism_name",
                        "authenticationMechanismName",
                    ).value = _api_value(buff, "get_uint8", "getUInt8")()
                    _api_slot(
                        self.authentication_mechanism_name,
                        "mechanism_id",
                        "mechanismId",
                    ).value = _api_value(buff, "get_uint8", "getUInt8")()
                else:
                    if (
                        _api_value(buff, "get_uint8", "getUInt8")() != 2
                        and _api_value(buff, "get_uint8", "getUInt8")() != 7
                    ):
                        raise ValueError()
                    if _api_value(buff, "get_uint8", "getUInt8")() != 0x11:
                        raise ValueError()
                    _api_slot(
                        self.authentication_mechanism_name,
                        "joint_iso_ctt",
                        "jointIsoCtt",
                    ).value = _api_value(buff, "get_uint8", "getUInt8")()
                    if _api_value(buff, "get_uint8", "getUInt8")() != 0x11:
                        raise ValueError()
                    self.authentication_mechanism_name.country = _api_value(
                        buff, "get_uint8", "getUInt8"
                    )()
                    if _api_value(buff, "get_uint8", "getUInt8")() != 0x12:
                        raise ValueError()
                    _api_slot(
                        self.authentication_mechanism_name,
                        "country_name",
                        "countryName",
                    ).value = _api_value(buff, "get_uint16", "getUInt16")()
                    if _api_value(buff, "get_uint8", "getUInt8")() != 0x11:
                        raise ValueError()
                    _api_slot(
                        self.authentication_mechanism_name,
                        "identified_organization",
                        "identifiedOrganization",
                    ).value = _api_value(buff, "get_uint8", "getUInt8")()
                    if _api_value(buff, "get_uint8", "getUInt8")() != 0x11:
                        raise ValueError()
                    _api_slot(
                        self.authentication_mechanism_name, "dlms_ua", "dlmsUA"
                    ).value = _api_value(buff, "get_uint8", "getUInt8")()
                    if _api_value(buff, "get_uint8", "getUInt8")() != 0x11:
                        raise ValueError()
                    _api_slot(
                        self.authentication_mechanism_name,
                        "authentication_mechanism_name",
                        "authenticationMechanismName",
                    ).value = _api_value(buff, "get_uint8", "getUInt8")()
                    if _api_value(buff, "get_uint8", "getUInt8")() != 0x11:
                        raise ValueError()
                    _api_slot(
                        self.authentication_mechanism_name,
                        "mechanism_id",
                        "mechanismId",
                    ).value = _api_value(buff, "get_uint8", "getUInt8")()
            else:
                if value:
                    _api_slot(
                        self.authentication_mechanism_name,
                        "joint_iso_ctt",
                        "jointIsoCtt",
                    ).value = value[0]
                    self.authentication_mechanism_name.country = value[1]
                    _api_slot(
                        self.authentication_mechanism_name,
                        "country_name",
                        "countryName",
                    ).value = value[2]
                    _api_slot(
                        self.authentication_mechanism_name,
                        "identified_organization",
                        "identifiedOrganization",
                    ).value = value[3]
                    _api_slot(
                        self.authentication_mechanism_name, "dlms_ua", "dlmsUA"
                    ).value = value[4]
                    _api_slot(
                        self.authentication_mechanism_name,
                        "authentication_mechanism_name",
                        "authenticationMechanismName",
                    ).value = value[5]
                    _api_slot(
                        self.authentication_mechanism_name,
                        "mechanism_id",
                        "mechanismId",
                    ).value = value[6]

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
                    _api_value(e.value[0], "to_integer", "toInteger")()
                )
                _api_slot(
                    self.x_dlms_context_info,
                    "max_receive_pdu_size",
                    "maxReceivePduSize",
                ).value = e.value[1]
                _api_slot(
                    self.x_dlms_context_info, "max_send_pdu_size", "maxSendPduSize"
                ).value = e.value[2]
                _api_slot(
                    self.x_dlms_context_info, "dlms_version_number", "dlmsVersionNumber"
                ).value = e.value[3]
                _api_slot(
                    self.x_dlms_context_info, "quality_of_service", "qualityOfService"
                ).value = e.value[4]
                _api_slot(
                    self.x_dlms_context_info, "cyphering_info", "cypheringInfo"
                ).value = e.value[5]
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
        # Association access entries belong to this association only.
        self._xml_object_list = None
        if reader.name() == "ObjectList":
            self._xml_object_list = reader.current_element
            for _ in self._xml_object_list.iter():
                if reader.is_eof():
                    return
                reader.get_next()
        self.client_sap = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("ClientSAP")
        self.server_sap = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("ServerSAP")
        if _api_value(reader, "is_start_element", "isStartElement")(
            "ApplicationContextName", True
        ):
            _api_slot(
                self.application_context_name, "joint_iso_ctt", "jointIsoCtt"
            ).value = _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )(
                "JointIsoCtt"
            )
            self.application_context_name.country = _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )("Country")
            _api_slot(
                self.application_context_name, "country_name", "countryName"
            ).value = _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )(
                "CountryName"
            )
            _api_slot(
                self.application_context_name,
                "identified_organization",
                "identifiedOrganization",
            ).value = _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )(
                "IdentifiedOrganization"
            )
            _api_slot(self.application_context_name, "dlms_ua", "dlmsUA").value = (
                _api_value(
                    reader, "read_element_content_as_int", "readElementContentAsInt"
                )("DlmsUA")
            )
            _api_slot(
                self.application_context_name,
                "application_context",
                "applicationContext",
            ).value = _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )(
                "ApplicationContext"
            )
            _api_slot(
                self.application_context_name, "context_id", "contextId"
            ).value = _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )(
                "ContextId"
            )
            _api_value(reader, "read_end_element", "readEndElement")(
                "ApplicationContextName"
            )
        if _api_value(reader, "is_start_element", "isStartElement")(
            "XDLMSContextInfo", True
        ):
            self.x_dlms_context_info.conformance = Conformance(
                _api_value(
                    reader, "read_element_content_as_int", "readElementContentAsInt"
                )("Conformance")
            )
            _api_slot(
                self.x_dlms_context_info, "max_receive_pdu_size", "maxReceivePduSize"
            ).value = _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )(
                "MaxReceivePduSize"
            )
            _api_slot(
                self.x_dlms_context_info, "max_send_pdu_size", "maxSendPduSize"
            ).value = _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )(
                "MaxSendPduSize"
            )
            _api_slot(
                self.x_dlms_context_info, "dlms_version_number", "dlmsVersionNumber"
            ).value = _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )(
                "DlmsVersionNumber"
            )
            _api_slot(
                self.x_dlms_context_info, "quality_of_service", "qualityOfService"
            ).value = _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )(
                "QualityOfService"
            )
            _api_slot(
                self.x_dlms_context_info, "cyphering_info", "cypheringInfo"
            ).value = GXByteBuffer.hex_to_bytes(
                _api_value(
                    reader,
                    "read_element_content_as_string",
                    "readElementContentAsString",
                )("CypheringInfo")
            )
            _api_value(reader, "read_end_element", "readEndElement")("XDLMSContextInfo")
        if _api_value(reader, "is_start_element", "isStartElement")(
            "AuthenticationMechanismName", True
        ):
            self.authentication_mechanism_name.joint_iso_ctt = _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )("JointIsoCtt")
            self.authentication_mechanism_name.country = _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )("Country")
            _api_slot(
                self.authentication_mechanism_name, "country_name", "countryName"
            ).value = _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )(
                "CountryName"
            )
            _api_slot(
                self.authentication_mechanism_name,
                "identified_organization",
                "identifiedOrganization",
            ).value = _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )(
                "IdentifiedOrganization"
            )
            _api_slot(self.authentication_mechanism_name, "dlms_ua", "dlmsUA").value = (
                _api_value(
                    reader, "read_element_content_as_int", "readElementContentAsInt"
                )("DlmsUA")
            )
            _api_slot(
                self.authentication_mechanism_name,
                "authentication_mechanism_name",
                "authenticationMechanismName",
            ).value = _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )(
                "AuthenticationMechanismName"
            )
            _api_slot(
                self.authentication_mechanism_name, "mechanism_id", "mechanismId"
            ).value = _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )(
                "MechanismId"
            )
            _api_value(reader, "read_end_element", "readEndElement")(
                "AuthenticationMechanismName"
            )
        str_ = _api_value(
            reader, "read_element_content_as_string", "readElementContentAsString"
        )("Secret")
        if str_ is None:
            self.secret = None
        else:
            self.secret = GXByteBuffer.hex_to_bytes(str_)
        self.association_status = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("AssociationStatus")
        self.security_setup_reference = _api_value(
            reader, "read_element_content_as_string", "readElementContentAsString"
        )("SecuritySetupReference")

    def save(self, writer):
        """Write the current COSEM attributes to the supplied Gurux XML writer."""
        if getattr(self, "_xml_object_list", None) is not None:
            writer.get_target().append(self._xml_object_list)
        _api_value(writer, "write_element_string", "writeElementString")(
            "ClientSAP", self.client_sap
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "ServerSAP", self.server_sap
        )
        if self.application_context_name:
            _api_value(writer, "write_start_element", "writeStartElement")(
                "ApplicationContextName"
            )
            _api_value(writer, "write_element_string", "writeElementString")(
                "JointIsoCtt",
                _api_value(
                    self.application_context_name, "joint_iso_ctt", "jointIsoCtt"
                ),
            )
            _api_value(writer, "write_element_string", "writeElementString")(
                "Country", self.application_context_name.country
            )
            _api_value(writer, "write_element_string", "writeElementString")(
                "CountryName",
                _api_value(
                    self.application_context_name, "country_name", "countryName"
                ),
            )
            _api_value(writer, "write_element_string", "writeElementString")(
                "IdentifiedOrganization",
                _api_value(
                    self.application_context_name,
                    "identified_organization",
                    "identifiedOrganization",
                ),
            )
            _api_value(writer, "write_element_string", "writeElementString")(
                "DlmsUA", _api_value(self.application_context_name, "dlms_ua", "dlmsUA")
            )
            _api_value(writer, "write_element_string", "writeElementString")(
                "ApplicationContext",
                _api_value(
                    self.application_context_name,
                    "application_context",
                    "applicationContext",
                ),
            )
            _api_value(writer, "write_element_string", "writeElementString")(
                "ContextId",
                int(
                    _api_value(self.application_context_name, "context_id", "contextId")
                ),
            )
            _api_value(writer, "write_end_element", "writeEndElement")()
        if self.x_dlms_context_info:
            _api_value(writer, "write_start_element", "writeStartElement")(
                "XDLMSContextInfo"
            )
            _api_value(writer, "write_element_string", "writeElementString")(
                "Conformance", int(self.x_dlms_context_info.conformance)
            )
            _api_value(writer, "write_element_string", "writeElementString")(
                "MaxReceivePduSize",
                _api_value(
                    self.x_dlms_context_info,
                    "max_receive_pdu_size",
                    "maxReceivePduSize",
                ),
            )
            _api_value(writer, "write_element_string", "writeElementString")(
                "MaxSendPduSize",
                _api_value(
                    self.x_dlms_context_info, "max_send_pdu_size", "maxSendPduSize"
                ),
            )
            _api_value(writer, "write_element_string", "writeElementString")(
                "DlmsVersionNumber",
                _api_value(
                    self.x_dlms_context_info, "dlms_version_number", "dlmsVersionNumber"
                ),
            )
            _api_value(writer, "write_element_string", "writeElementString")(
                "QualityOfService",
                _api_value(
                    self.x_dlms_context_info, "quality_of_service", "qualityOfService"
                ),
            )
            _api_value(writer, "write_element_string", "writeElementString")(
                "CypheringInfo",
                GXByteBuffer.hex(
                    _api_value(
                        self.x_dlms_context_info, "cyphering_info", "cypheringInfo"
                    )
                ),
            )
            _api_value(writer, "write_end_element", "writeEndElement")()
        if self.authentication_mechanism_name:
            _api_value(writer, "write_start_element", "writeStartElement")(
                "AuthenticationMechanismName"
            )
            _api_value(writer, "write_element_string", "writeElementString")(
                "JointIsoCtt",
                _api_value(
                    self.authentication_mechanism_name, "joint_iso_ctt", "jointIsoCtt"
                ),
            )
            _api_value(writer, "write_element_string", "writeElementString")(
                "Country", self.authentication_mechanism_name.country
            )
            _api_value(writer, "write_element_string", "writeElementString")(
                "CountryName",
                _api_value(
                    self.authentication_mechanism_name, "country_name", "countryName"
                ),
            )
            _api_value(writer, "write_element_string", "writeElementString")(
                "IdentifiedOrganization",
                _api_value(
                    self.authentication_mechanism_name,
                    "identified_organization",
                    "identifiedOrganization",
                ),
            )
            _api_value(writer, "write_element_string", "writeElementString")(
                "DlmsUA",
                _api_value(self.authentication_mechanism_name, "dlms_ua", "dlmsUA"),
            )
            _api_value(writer, "write_element_string", "writeElementString")(
                "AuthenticationMechanismName",
                _api_value(
                    self.authentication_mechanism_name,
                    "authentication_mechanism_name",
                    "authenticationMechanismName",
                ),
            )
            _api_value(writer, "write_element_string", "writeElementString")(
                "MechanismId",
                int(
                    _api_value(
                        self.authentication_mechanism_name,
                        "mechanism_id",
                        "mechanismId",
                    )
                ),
            )
            _api_value(writer, "write_end_element", "writeEndElement")()
        _api_value(writer, "write_element_string", "writeElementString")(
            "Secret", GXByteBuffer.hex(self.secret)
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "AssociationStatus", int(self.association_status)
        )
        _api_value(writer, "write_element_string", "writeElementString")(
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
