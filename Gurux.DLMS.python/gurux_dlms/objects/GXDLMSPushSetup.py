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
"""Public protocol APIs for GXDLMSPushSetup; obsolete spellings remain compatible."""

from .._api_migration import (
    _api_slot,
    _api_value,
    _canonical_api,
    _deprecated_method,
    _migrated_attribute,
)


import datetime
import math
import time
from ..GXDateTime import GXDateTime
from ..enums import Command, Priority
from .GXDLMSObject import GXDLMSObject
from .IGXDLMSBase import IGXDLMSBase
from ..enums import ErrorCode
from ..internal._GXCommon import _GXCommon
from ..GXByteBuffer import GXByteBuffer
from ..enums import ObjectType, DataType
from .enums import ServiceType, MessageType
from .GXDLMSCaptureObject import GXDLMSCaptureObject
from .GXRepetitionDelay import GXRepetitionDelay
from .GXPushConfirmationParameter import GXPushConfirmationParameter
from .GXPushProtectionParameters import GXPushProtectionParameters

from .enums.PushOperationMethod import PushOperationMethod
from .enums.DataProtectionKeyType import DataProtectionKeyType
from .enums.RestrictionType import RestrictionType
from .enums.ProtectionType import ProtectionType
from .enums.DataProtectionIdentifiedKeyType import DataProtectionIdentifiedKeyType
from .enums.DataProtectionWrappedKeyType import DataProtectionWrappedKeyType
from ..internal._GXLocalizer import _GXLocalizer


# pylint: disable=too-many-instance-attributes
class GXDLMSPushSetup(GXDLMSObject, IGXDLMSBase):
    """
    Online help:
    http://www.gurux.fi/Gurux.DLMS.Objects.GXDLMSPushSetup
    """

    def __init__(self, ln="0.7.25.9.0.255", sn=0):
        """
        Constructor.

        ln : Logical Name of the object.
        sn : Short Name of the object.
        """
        # pylint: disable=super-with-arguments
        super(GXDLMSPushSetup, self).__init__(ObjectType.PUSH_SETUP, ln, sn)
        self.version = 2
        self.push_object_list = []
        self.communication_window = []
        self.repetition_delay2 = GXRepetitionDelay()
        self.confirmation_parameters = GXPushConfirmationParameter()
        self.service = ServiceType.TCP
        self.message = MessageType.COSEM_APDU
        self.destination = None
        self.randomisation_start_interval = 0
        self.number_of_retries = 0
        self.repetition_delay = 0
        self.port_reference = None
        self.push_client_sap = 0
        self.push_protection_parameters = []
        self.push_operation_method = PushOperationMethod.UNCONFIRMED_FAILURE
        self.confirmation_parameters = GXPushConfirmationParameter()
        self._pending_push = None
        self.last_confirmation_date_time = None

    @property
    def confirmation_pending(self):
        return self._pending_push is not None

    def handle_push_confirmation(self, reply):
        """Complete a pending confirmed push once, on its own transport."""
        state = self._pending_push
        if (not state or not reply.complete or reply.error or reply.more_data
                or reply.command != Command.DATA_NOTIFICATION_CONFIRM
                or (reply.invoke_id & 0x40FFFFFF) != (state["id"] & 0x40FFFFFF)
                or (state["protected"] and not reply.ciphered_command)):
            return False
        self.last_confirmation_date_time = GXDateTime(datetime.datetime.now())
        self._pending_push = None
        return True

    def _confirmed_frames(self, settings, date=None, body=None, timeout=0):
        from ..GXDLMS import GXDLMS
        from ..GXDLMSLNParameters import GXDLMSLNParameters

        state = self._pending_push
        protected = bool(settings.cipher and settings.cipher.security)
        if body is not None:
            if state or not settings.get_use_logical_name_referencing():
                raise ValueError("Confirmed push pending or logical names disabled.")
            flags = 0xC0000000 if settings.priority == Priority.HIGH else 0x40000000
            state = dict(id=flags | (settings.long_invoke_id & 0xFFFFFF),
                         date=date, body=bytes(body), protected=protected, retries=0)
        else:
            if not state or time.monotonic() - state["start"] < timeout:
                return []
            if state["retries"] >= self.number_of_retries:
                self._pending_push = None
                return []
            delay = self.repetition_delay2
            wait = float(delay.min)
            for _ in range(state["retries"]):
                wait = min(delay.max, wait * delay.exponent / 100)
            if time.monotonic() - state["start"] < timeout + math.ceil(min(delay.max, wait)):
                return []
            if protected != state["protected"]:
                raise ValueError("Push protection changed.")
        p = GXDLMSLNParameters(settings, state["id"], Command.DATA_NOTIFICATION,
                               0, None, GXByteBuffer(state["body"]), 0xFF)
        p.time = GXDateTime(state["date"]) if state["date"] is not None else None
        frames = GXDLMS.get_ln_messages(p)
        if body is None:
            state["retries"] += 1
        else:
            settings.long_invoke_id = (settings.long_invoke_id + 1) & 0xFFFFFF
        state["start"] = time.monotonic()
        self._pending_push = state
        return frames

    @_canonical_api("getValues", "get_values", "instance", {}, "method")
    def get_values(self):
        """Return native COSEM attribute values in protocol index order."""
        if self.version == 0:
            return [
                self.logical_name,
                self.push_object_list,
                (self.service, self.destination, self.message),
                self.communication_window,
                self.randomisation_start_interval,
                self.number_of_retries,
                self.repetition_delay,
            ]
        if self.version == 0:
            return [
                self.logical_name,
                self.push_object_list,
                (self.service, self.destination, self.message),
                self.communication_window,
                self.randomisation_start_interval,
                self.number_of_retries,
                self.repetition_delay,
                self.port_reference,
                self.push_client_sap,
                self.push_protection_parameters,
                self.push_operation_method,
                self.confirmation_parameters,
                self.last_confirmation_date_time,
            ]
        return [
            self.logical_name,
            self.push_object_list,
            (self.service, self.destination, self.message),
            self.communication_window,
            self.randomisation_start_interval,
            self.number_of_retries,
            self.repetition_delay2,
            self.port_reference,
            self.push_client_sap,
            self.push_protection_parameters,
            self.push_operation_method,
            self.confirmation_parameters,
            self.last_confirmation_date_time,
        ]

    getValues = _deprecated_method(get_values, "getValues", "get_values")

    @_canonical_api("getPushValues", "get_push_values", "instance", {}, "method")
    def get_push_values(self, client, values):
        """Get received objects from push message.

        values: Received values.
        Returns clone of captured COSEM objects."""
        if len(values) != len(self.push_object_list):
            raise ValueError("Size of the push object list is different than values.")
        pos = 0
        objects = []
        for k, v in self.push_object_list:
            co = GXDLMSCaptureObject(
                _api_value(v, "attribute_index", "attributeIndex"),
                _api_value(v, "data_index", "dataIndex"),
            )
            objects.append((k, co))
            if _api_value(v, "attribute_index", "attributeIndex") == 0:
                tmp = values[pos]
                index = 1
                while (
                    index <= _api_value(k, "get_attribute_count", "getAttributeCount")()
                ):
                    _api_value(client, "update_value", "updateValue")(
                        k, index, tmp[index - 1]
                    )
                    index = 1 + index
            else:
                _api_value(client, "update_value", "updateValue")(
                    k, _api_value(v, "attribute_index", "attributeIndex"), values[pos]
                )
            pos = 1 + pos

    getPushValues = _deprecated_method(
        get_push_values, "getPushValues", "get_push_values"
    )

    def invoke(self, settings, e):
        if e.index != 1:
            e.error = ErrorCode.READ_WRITE_DENIED

    #
    # Activates the push process.
    #
    def activate(self, client):
        return client.method(self, 1, 0, DataType.INT8)

    #
    # Reset the push process.
    #
    def reset(self, client):
        return client.method(self, 2, 0, DataType.INT8)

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
        #  PushObjectList
        if all_ or self.can_read(2):
            attributes.append(2)
        #  SendDestinationAndMethod
        if all_ or self.can_read(3):
            attributes.append(3)
        #  CommunicationWindow
        if all_ or self.can_read(4):
            attributes.append(4)
        #  RandomisationStartInterval
        if all_ or self.can_read(5):
            attributes.append(5)
        #  NumberOfRetries
        if all_ or self.can_read(6):
            attributes.append(6)
        # RepetitionDelay
        if all_ or self.can_read(7):
            attributes.append(7)
        if self.version > 0:
            # PortReference
            if all_ or self.can_read(8):
                attributes.append(8)
            # PushClientSAP
            if all_ or self.can_read(9):
                attributes.append(9)
            # PushProtectionParameters
            if all_ or self.can_read(10):
                attributes.append(10)
            if self.version > 1:
                # PushOperationMethod
                if all_ or self.can_read(11):
                    attributes.append(11)
                # ConfirmationParameters
                if all_ or self.can_read(12):
                    attributes.append(12)
                # LastConfirmationDateTime
                if all_ or self.can_read(13):
                    attributes.append(13)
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
        if self.version == 0:
            return 7
        if self.version == 1:
            return 10
        return 13

    getAttributeCount = _deprecated_method(
        get_attribute_count, "getAttributeCount", "get_attribute_count"
    )

    #
    # Returns amount of methods.
    #
    @_canonical_api("getMethodCount", "get_method_count", "instance", {}, "method")
    def get_method_count(self):
        """Return the number of methods supported by this object version."""
        if self.version < 2:
            return 1
        return 2

    getMethodCount = _deprecated_method(
        get_method_count, "getMethodCount", "get_method_count"
    )

    @_canonical_api("getNames", "get_names", "instance", {}, "method")
    def get_names(self):
        """Return display labels in COSEM attribute-index order."""
        return (
            _GXLocalizer.gettext("Logical name"),
            _GXLocalizer.gettext("Object list"),
            _GXLocalizer.gettext("Send destination and method"),
            _GXLocalizer.gettext("Communication window"),
            _GXLocalizer.gettext("Randomisation start interval"),
            _GXLocalizer.gettext("Number of retries"),
            _GXLocalizer.gettext("Repetition delay"),
            _GXLocalizer.gettext("Port reference"),
            _GXLocalizer.gettext("Push client sap"),
            _GXLocalizer.gettext("Push protection parameters"),
            _GXLocalizer.gettext("Push operation method"),
            _GXLocalizer.gettext("Confirmation parameters"),
            _GXLocalizer.gettext("Last confirmation date time"),
        )

    getNames = _deprecated_method(get_names, "getNames", "get_names")

    #
    # Returns method names.
    #
    @_canonical_api("getMethodNames", "get_method_names", "instance", {}, "method")
    def get_method_names(self):
        """Return display labels in COSEM method-index order."""
        if self.version < 2:
            return (_GXLocalizer.gettext("Push"),)
        return (_GXLocalizer.gettext("Push"), _GXLocalizer.gettext("Reset"))

    getMethodNames = _deprecated_method(
        get_method_names, "getMethodNames", "get_method_names"
    )

    @_canonical_api("getDataType", "get_data_type", "instance", {}, "method")
    def get_data_type(self, index):
        """Return the DLMS wire type of the requested attribute or value."""
        ret = None
        if index == 1:
            ret = DataType.OCTET_STRING
        elif index == 2:
            ret = DataType.ARRAY
        elif index == 3:
            ret = DataType.STRUCTURE
        elif index == 4:
            ret = DataType.ARRAY
        elif index == 5:
            ret = DataType.UINT16
        elif index == 6:
            ret = DataType.UINT8
        elif index == 7:
            if self.version < 2:
                ret = DataType.UINT16
            else:
                ret = DataType.STRUCTURE
        elif self.version > 0:
            # PortReference
            if index == 8:
                ret = DataType.OCTET_STRING
            # PushClientSAP
            elif index == 9:
                ret = DataType.INT8
            # PushProtectionParameters
            elif index == 10:
                return DataType.ARRAY
            elif self.version > 1:
                # PushOperationMethod
                if index == 11:
                    ret = DataType.ENUM
                # ConfirmationParameters
                if index == 12:
                    ret = DataType.STRUCTURE
                # LastConfirmationDateTime
                if index == 13:
                    ret = DataType.DATETIME
        if ret is None:
            raise ValueError("getDataType failed. Invalid attribute index.")
        return ret

    getDataType = _deprecated_method(get_data_type, "getDataType", "get_data_type")

    def __getPushObjectList(self, settings):
        """Return the protocol representation of push object list."""
        buff = GXByteBuffer()
        _api_value(buff, "set_uint8", "setUInt8")(DataType.ARRAY)
        _GXCommon.set_object_count(len(self.push_object_list), buff)
        for k, v in self.push_object_list:
            _api_value(buff, "set_uint8", "setUInt8")(DataType.STRUCTURE)
            if self.version < 1:
                _api_value(buff, "set_uint8", "setUInt8")(4)
                _GXCommon.set_data(
                    None,
                    buff,
                    DataType.UINT16,
                    _api_value(k, "object_type", "objectType"),
                )
                _GXCommon.set_data(
                    None,
                    buff,
                    DataType.OCTET_STRING,
                    _GXCommon.logical_name_to_bytes(
                        _api_value(k, "logical_name", "logicalName")
                    ),
                )
                _GXCommon.set_data(
                    settings,
                    buff,
                    DataType.INT8,
                    _api_value(v, "attribute_index", "attributeIndex"),
                )
                _GXCommon.set_data(
                    settings,
                    buff,
                    DataType.UINT16,
                    _api_value(v, "data_index", "dataIndex"),
                )
            else:
                _api_value(buff, "set_uint8", "setUInt8")(5 if self.version == 1 else 6)
                _GXCommon.set_data(
                    settings,
                    buff,
                    DataType.UINT16,
                    _api_value(k, "object_type", "objectType"),
                )
                _GXCommon.set_data(
                    settings,
                    buff,
                    DataType.OCTET_STRING,
                    _GXCommon.logical_name_to_bytes(
                        _api_value(k, "logical_name", "logicalName")
                    ),
                )
                _GXCommon.set_data(
                    settings,
                    buff,
                    DataType.INT8,
                    _api_value(v, "attribute_index", "attributeIndex"),
                )
                _GXCommon.set_data(
                    settings,
                    buff,
                    DataType.UINT16,
                    _api_value(v, "data_index", "dataIndex"),
                )
                # restriction_element
                _api_value(buff, "set_uint8", "setUInt8")(DataType.STRUCTURE)
                _api_value(buff, "set_uint8", "setUInt8")(2)
                _GXCommon.set_data(settings, buff, DataType.ENUM, v.restriction.type)
                if v.restriction.type == RestrictionType.NONE:
                    _GXCommon.set_data(settings, buff, DataType.NONE, None)
                elif v.restriction.type == RestrictionType.DATE:
                    _api_value(buff, "set_uint8", "setUInt8")(DataType.STRUCTURE)
                    _api_value(buff, "set_uint8", "setUInt8")(2)
                    _GXCommon.set_data(
                        settings, buff, DataType.OCTET_STRING, v.restriction.from_
                    )
                    _GXCommon.set_data(
                        settings, buff, DataType.OCTET_STRING, v.restriction.to
                    )
                elif v.restriction.type == RestrictionType.ENTRY:
                    _api_value(buff, "set_uint8", "setUInt8")(DataType.STRUCTURE)
                    _api_value(buff, "set_uint8", "setUInt8")(2)
                    _GXCommon.set_data(
                        settings, buff, DataType.UINT32 if self.version >= 3 else DataType.UINT16, v.restriction.from_
                    )
                    _GXCommon.set_data(
                        settings, buff, DataType.UINT32 if self.version >= 3 else DataType.UINT16, v.restriction.to
                    )
                if self.version > 1:
                    if v.columns:
                        _api_value(buff, "set_uint8", "setUInt8")(DataType.ARRAY)
                        _GXCommon.set_object_count(len(v.columns), buff)
                        for k2, v2 in v.columns:
                            _api_value(buff, "set_uint8", "setUInt8")(
                                DataType.STRUCTURE
                            )
                            _api_value(buff, "set_uint8", "setUInt8")(4)
                            _GXCommon.set_data(
                                settings,
                                buff,
                                DataType.UINT16,
                                _api_value(k2, "object_type", "objectType"),
                            )
                            _GXCommon.set_data(
                                settings,
                                buff,
                                DataType.OCTET_STRING,
                                _GXCommon.logical_name_to_bytes(
                                    _api_value(k2, "logical_name", "logicalName")
                                ),
                            )
                            _GXCommon.set_data(
                                settings,
                                buff,
                                DataType.INT8,
                                _api_value(v2, "attribute_index", "attributeIndex"),
                            )
                            _GXCommon.set_data(
                                settings,
                                buff,
                                DataType.UINT16,
                                _api_value(v2, "data_index", "dataIndex"),
                            )
                    else:
                        _api_value(buff, "set_uint8", "setUInt8")(DataType.ARRAY)
                        _api_value(buff, "set_uint8", "setUInt8")(0)

        return buff

    #
    # Returns value of given attribute.
    #
    @_canonical_api("getValue", "get_value", "instance", {}, "method")
    def get_value(self, settings, e):
        # pylint: disable=bad-option-value,redefined-variable-type
        """Read the requested COSEM attribute and report invalid access in the event."""
        buff = GXByteBuffer()
        if e.index == 1:
            ret = _GXCommon.logical_name_to_bytes(self.logical_name)
        elif e.index == 2:
            ret = self.__getPushObjectList(settings)
        elif e.index == 3:
            _api_value(buff, "set_uint8", "setUInt8")(DataType.STRUCTURE)
            _api_value(buff, "set_uint8", "setUInt8")(3)
            _GXCommon.set_data(settings, buff, DataType.ENUM, self.service)
            if self.destination:
                _GXCommon.set_data(
                    settings, buff, DataType.OCTET_STRING, self.destination.encode()
                )
            else:
                _GXCommon.set_data(settings, buff, DataType.OCTET_STRING, None)
            _GXCommon.set_data(settings, buff, DataType.ENUM, self.message)
            ret = buff
        elif e.index == 4:
            _api_value(buff, "set_uint8", "setUInt8")(DataType.ARRAY)
            _GXCommon.set_object_count(len(self.communication_window), buff)
            for k, v in self.communication_window:
                _api_value(buff, "set_uint8", "setUInt8")(DataType.STRUCTURE)
                _api_value(buff, "set_uint8", "setUInt8")(2)
                _GXCommon.set_data(settings, buff, DataType.OCTET_STRING, k)
                _GXCommon.set_data(settings, buff, DataType.OCTET_STRING, v)
            return buff
        elif e.index == 5:
            ret = self.randomisation_start_interval
        elif e.index == 6:
            ret = self.number_of_retries
        elif e.index == 7:
            if self.version < 2:
                ret = self.repetition_delay
            else:
                _api_value(buff, "set_uint8", "setUInt8")(DataType.STRUCTURE)
                _GXCommon.set_object_count(3, buff)
                _GXCommon.set_data(
                    None, buff, DataType.UINT16, self.repetition_delay2.min
                )
                _GXCommon.set_data(
                    None, buff, DataType.UINT16, self.repetition_delay2.exponent
                )
                _GXCommon.set_data(
                    None, buff, DataType.UINT16, self.repetition_delay2.max
                )
                ret = buff.array()
        elif e.index == 8:
            if self.port_reference:
                ret = _GXCommon.logical_name_to_bytes(
                    _api_value(self.port_reference, "logical_name", "logicalName")
                )
            else:
                ret = None
        elif e.index == 9:
            ret = self.push_client_sap
        elif e.index == 10:
            _api_value(buff, "set_uint8", "setUInt8")(DataType.ARRAY)
            _GXCommon.set_object_count(len(self.push_protection_parameters), buff)
            for it in self.push_protection_parameters:
                _api_value(buff, "set_uint8", "setUInt8")(DataType.STRUCTURE)
                _api_value(buff, "set_uint8", "setUInt8")(2)
                _GXCommon.set_data(
                    None,
                    buff,
                    DataType.ENUM,
                    _api_value(it, "protection_type", "protectionType"),
                )
                _api_value(buff, "set_uint8", "setUInt8")(DataType.STRUCTURE)
                _api_value(buff, "set_uint8", "setUInt8")(5)
                _GXCommon.set_data(
                    settings,
                    buff,
                    DataType.OCTET_STRING,
                    _api_value(it, "transaction_id", "transactionId"),
                )
                _GXCommon.set_data(
                    settings,
                    buff,
                    DataType.OCTET_STRING,
                    _api_value(it, "originator_system_title", "originatorSystemTitle"),
                )
                _GXCommon.set_data(
                    settings,
                    buff,
                    DataType.OCTET_STRING,
                    _api_value(it, "recipient_system_title", "recipientSystemTitle"),
                )
                _GXCommon.set_data(
                    settings,
                    buff,
                    DataType.OCTET_STRING,
                    _api_value(it, "other_information", "otherInformation"),
                )
                _api_value(buff, "set_uint8", "setUInt8")(DataType.STRUCTURE)
                _api_value(buff, "set_uint8", "setUInt8")(2)
                _GXCommon.set_data(
                    settings,
                    buff,
                    DataType.ENUM,
                    _api_value(
                        _api_value(it, "key_info", "keyInfo"),
                        "data_protection_key_type",
                        "dataProtectionKeyType",
                    ),
                )
                _api_value(buff, "set_uint8", "setUInt8")(DataType.STRUCTURE)
                if (
                    _api_value(
                        _api_value(it, "key_info", "keyInfo"),
                        "data_protection_key_type",
                        "dataProtectionKeyType",
                    )
                    == DataProtectionKeyType.IDENTIFIED
                ):
                    _api_value(buff, "set_uint8", "setUInt8")(1)
                    _GXCommon.set_data(
                        settings,
                        buff,
                        DataType.ENUM,
                        _api_value(
                            _api_value(
                                _api_value(it, "key_info", "keyInfo"),
                                "identified_key",
                                "identifiedKey",
                            ),
                            "key_type",
                            "keyType",
                        ),
                    )
                elif (
                    _api_value(
                        _api_value(it, "key_info", "keyInfo"),
                        "data_protection_key_type",
                        "dataProtectionKeyType",
                    )
                    == DataProtectionKeyType.WRAPPED
                ):
                    _api_value(buff, "set_uint8", "setUInt8")(2)
                    _GXCommon.set_data(
                        settings,
                        buff,
                        DataType.ENUM,
                        _api_value(
                            _api_value(
                                _api_value(it, "key_info", "keyInfo"),
                                "wrapped_key",
                                "wrappedKey",
                            ),
                            "key_type",
                            "keyType",
                        ),
                    )
                    _GXCommon.set_data(
                        settings,
                        buff,
                        DataType.OCTET_STRING,
                        _api_value(
                            _api_value(it, "key_info", "keyInfo"),
                            "wrapped_key",
                            "wrappedKey",
                        ).key,
                    )
                elif (
                    _api_value(
                        _api_value(it, "key_info", "keyInfo"),
                        "data_protection_key_type",
                        "dataProtectionKeyType",
                    )
                    == DataProtectionKeyType.AGREED
                ):
                    _api_value(buff, "set_uint8", "setUInt8")(2)
                    _GXCommon.set_data(
                        settings,
                        buff,
                        DataType.OCTET_STRING,
                        _api_value(
                            _api_value(it, "key_info", "keyInfo"),
                            "agreed_key",
                            "agreedKey",
                        ).parameters,
                    )
                    _GXCommon.set_data(
                        settings,
                        buff,
                        DataType.OCTET_STRING,
                        _api_value(
                            _api_value(it, "key_info", "keyInfo"),
                            "agreed_key",
                            "agreedKey",
                        ).data,
                    )
            ret = buff
        elif e.index == 11:
            ret = self.push_operation_method
        elif e.index == 12:
            _api_value(buff, "set_uint8", "setUInt8")(DataType.STRUCTURE)
            _GXCommon.set_object_count(2, buff)
            _GXCommon.set_data(
                settings,
                buff,
                DataType.DATETIME,
                _api_value(self.confirmation_parameters, "start_date", "startDate"),
            )
            _GXCommon.set_data(
                settings, buff, DataType.UINT32, self.confirmation_parameters.interval
            )
            ret = buff.array()
        elif e.index == 13:
            ret = self.last_confirmation_date_time
        else:
            ret = None
            e.error = ErrorCode.READ_WRITE_DENIED
        return ret

    getValue = _deprecated_method(get_value, "getValue", "get_value")

    def __setPushObject(self, settings, e):
        # pylint: disable=import-outside-toplevel
        """Update the stored push object protocol state."""
        from .._GXObjectFactory import _GXObjectFactory

        self.push_object_list = []
        if e.value:
            for it in e.value:
                type_ = it[0]
                ln = _GXCommon.to_logical_name(it[1])
                obj = _api_value(settings.objects, "find_by_ln", "findByLN")(type_, ln)
                if not obj:
                    obj = _GXObjectFactory.create_object(type_)
                    _api_slot(obj, "logical_name", "logicalName").value = ln
                co = GXDLMSCaptureObject()
                _api_slot(co, "attribute_index", "attributeIndex").value = it[2]
                _api_slot(co, "data_index", "dataIndex").value = it[3]
                self.push_object_list.append((obj, co))
                if self.version >= 1:
                    restriction = it[4]
                    co.restriction.type = RestrictionType(restriction[0])
                    if co.restriction.type == RestrictionType.NONE:
                        pass
                    elif co.restriction.type in (
                        RestrictionType.DATE,
                        RestrictionType.ENTRY,
                    ):
                        co.restriction.from_, co.restriction.to = restriction[1]
                    else:
                        raise ValueError("Invalid restriction type.")
                if self.version >= 2:
                    for c in it[5]:
                        tp = ObjectType(c[0])
                        ln = _GXCommon.to_logical_name(c[1])
                        obj = _api_value(settings.objects, "find_by_ln", "findByLN")(
                            tp, ln
                        )
                        if obj is None:
                            obj = _GXObjectFactory.create_object(tp)
                            _api_slot(obj, "logical_name", "logicalName").value = ln
                        co.columns.append((obj, GXDLMSCaptureObject(c[2], c[3])))

    def __getPushProtectionParameters(self, e):
        """Return the protocol representation of push protection parameters."""
        self.push_protection_parameters.clear()
        if e.value:
            for it in e.value:
                p = GXPushProtectionParameters()
                _api_slot(p, "protection_type", "protectionType").value = (
                    ProtectionType(int(it[0]))
                )
                options = it[1]
                _api_slot(p, "transaction_id", "transactionId").value = options[0]
                _api_slot(
                    p, "originator_system_title", "originatorSystemTitle"
                ).value = options[1]
                _api_slot(p, "recipient_system_title", "recipientSystemTitle").value = (
                    options[2]
                )
                _api_slot(p, "other_information", "otherInformation").value = options[3]
                keyInfo = options[4]
                _api_slot(
                    _api_value(p, "key_info", "keyInfo"),
                    "data_protection_key_type",
                    "dataProtectionKeyType",
                ).value = DataProtectionKeyType(int(keyInfo[0]))
                data = keyInfo[1]
                if (
                    _api_value(
                        _api_value(p, "key_info", "keyInfo"),
                        "data_protection_key_type",
                        "dataProtectionKeyType",
                    )
                    == DataProtectionKeyType.IDENTIFIED
                ):
                    _api_slot(
                        _api_value(
                            _api_value(p, "key_info", "keyInfo"),
                            "identified_key",
                            "identifiedKey",
                        ),
                        "key_type",
                        "keyType",
                    ).value = DataProtectionIdentifiedKeyType(int(data[0]))
                elif (
                    _api_value(
                        _api_value(p, "key_info", "keyInfo"),
                        "data_protection_key_type",
                        "dataProtectionKeyType",
                    )
                    == DataProtectionKeyType.WRAPPED
                ):
                    _api_slot(
                        _api_value(
                            _api_value(p, "key_info", "keyInfo"),
                            "wrapped_key",
                            "wrappedKey",
                        ),
                        "key_type",
                        "keyType",
                    ).value = DataProtectionWrappedKeyType(int(data[0]))
                    _api_value(
                        _api_value(p, "key_info", "keyInfo"),
                        "wrapped_key",
                        "wrappedKey",
                    ).key = data[1]
                elif (
                    _api_value(
                        _api_value(p, "key_info", "keyInfo"),
                        "data_protection_key_type",
                        "dataProtectionKeyType",
                    )
                    == DataProtectionKeyType.AGREED
                ):
                    _api_value(
                        _api_value(p, "key_info", "keyInfo"), "agreed_key", "agreedKey"
                    ).parameters = data[0]
                    _api_value(
                        _api_value(p, "key_info", "keyInfo"), "agreed_key", "agreedKey"
                    ).data = data[1]
                self.push_protection_parameters.append(p)

    @_canonical_api("setValue", "set_value", "instance", {}, "method")
    def set_value(self, settings, e):
        """Assign a decoded COSEM attribute and report invalid access in the event."""
        if e.index == 1:
            self.logical_name = _GXCommon.to_logical_name(e.value)
        elif e.index == 2:
            self.__setPushObject(settings, e)
        elif e.index == 3:
            # pylint: disable=broad-except
            if e.value:
                self.service = ServiceType(e.value[0])
                try:
                    if self.service == ServiceType.HDLC:
                        self.destination = _GXCommon.to_logical_name(e.value[1])
                    else:
                        # If destination is not ASCII string.
                        if e.value[1] and not GXByteBuffer.is_ascii_string(e.value[1]):
                            self.destination = GXByteBuffer.to_hex(self.destination)
                        else:
                            self.destination = e.value[1].decode()
                except Exception:
                    self.destination = GXByteBuffer.hex(e.value[1])
                self.message = e.value[2]
        elif e.index == 4:
            self.communication_window = []
            if e.value:
                for it in e.value:
                    start = _GXCommon.change_type(settings, it[0], DataType.DATETIME)
                    end = _GXCommon.change_type(settings, it[1], DataType.DATETIME)
                    self.communication_window.append((start, end))
        elif e.index == 5:
            self.randomisation_start_interval = e.value
        elif e.index == 6:
            self.number_of_retries = e.value
        elif e.index == 7:
            if self.version < 2:
                self.repetition_delay = e.value
            else:
                if e.value:
                    self.repetition_delay2.min = e.value[0]
                    self.repetition_delay2.exponent = e.value[1]
                    self.repetition_delay2.max = e.value[2]
        elif self.version > 0 and e.index == 8:
            self.port_reference = None
            if e.value:
                ln = _GXCommon.to_logical_name(e.value)
                self.port_reference = _api_value(
                    settings.objects, "find_by_ln", "findByLN"
                )(ObjectType.NONE, ln)
        elif self.version > 0 and e.index == 9:
            self.push_client_sap = e.value
        elif self.version > 0 and e.index == 10:
            self.__getPushProtectionParameters(e)
        elif self.version > 0 and e.index == 11:
            self.push_operation_method = PushOperationMethod(e.value)
        elif self.version > 0 and e.index == 12:
            if e.value:
                _api_slot(
                    self.confirmation_parameters, "start_date", "startDate"
                ).value = e.value[0]
                self.confirmation_parameters.interval = e.value[1]
            else:
                e.error = ErrorCode.READ_WRITE_DENIED
        elif self.version > 0 and e.index == 13:
            self.last_confirmation_date_time = e.value
        else:
            e.error = ErrorCode.READ_WRITE_DENIED

    setValue = _deprecated_method(set_value, "setValue", "set_value")

    # pylint: disable=import-outside-toplevel
    def load(self, reader):
        """Restore COSEM attributes from the supplied Gurux XML reader."""
        from .._GXObjectFactory import _GXObjectFactory

        self.push_object_list = []
        if _api_value(reader, "is_start_element", "isStartElement")("ObjectList", True):
            while _api_value(reader, "is_start_element", "isStartElement")(
                "Item", True
            ):
                ot = ObjectType(
                    _api_value(
                        reader, "read_element_content_as_int", "readElementContentAsInt"
                    )("ObjectType")
                )
                ln = _api_value(
                    reader,
                    "read_element_content_as_string",
                    "readElementContentAsString",
                )("LN")
                ai = _api_value(
                    reader, "read_element_content_as_int", "readElementContentAsInt"
                )("AI")
                di = _api_value(
                    reader, "read_element_content_as_int", "readElementContentAsInt"
                )("DI")
                _api_value(reader, "read_end_element", "readEndElement")("ObjectList")
                co = GXDLMSCaptureObject(ai, di)
                obj = _api_value(reader.objects, "find_by_ln", "findByLN")(ot, ln)
                if not obj:
                    obj = _GXObjectFactory.create_object(ot)
                    _api_slot(obj, "logical_name", "logicalName").value = ln
                self.push_object_list.append((obj, co))
            _api_value(reader, "read_end_element", "readEndElement")("ObjectList")
        self.service = ServiceType(
            _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )("Service")
        )
        self.destination = _api_value(
            reader, "read_element_content_as_string", "readElementContentAsString"
        )("Destination")
        self.message = MessageType(
            _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )("Message")
        )
        self.communication_window = []
        if _api_value(reader, "is_start_element", "isStartElement")(
            "CommunicationWindow", True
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
                self.communication_window.append((start, end))
            _api_value(reader, "read_end_element", "readEndElement")(
                "CommunicationWindow"
            )
        self.randomisation_start_interval = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("RandomisationStartInterval")
        self.number_of_retries = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("NumberOfRetries")
        if self.version < 2:
            self.repetition_delay = _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )("RepetitionDelay")
        else:
            if _api_value(reader, "is_start_element", "isStartElement")(
                "RepetitionDelay", True
            ):
                self.repetition_delay2.min = _api_value(
                    reader, "read_element_content_as_int", "readElementContentAsInt"
                )("Min")
                self.repetition_delay2.exponent = _api_value(
                    reader, "read_element_content_as_int", "readElementContentAsInt"
                )("Exponent")
                self.repetition_delay2.max = _api_value(
                    reader, "read_element_content_as_int", "readElementContentAsInt"
                )("Max")
            _api_value(reader, "read_end_element", "readEndElement")("RepetitionDelay")
        if self.version > 0:
            ln = _api_value(
                reader, "read_element_content_as_string", "readElementContentAsString"
            )("PortReference")
            self.port_reference = _api_value(reader.objects, "find_by_ln", "findByLN")(
                ObjectType.NONE, ln
            )
            if self.port_reference is None:
                self.port_reference = _GXObjectFactory.create_object(
                    ObjectType.IEC_HDLC_SETUP
                )
                _api_slot(self.port_reference, "logical_name", "logicalName").value = ln
            self.push_client_sap = _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )("PushClientSAP")
            if _api_value(reader, "is_start_element", "isStartElement")(
                "PushProtectionParameters", True
            ):
                self.push_protection_parameters.clear()
                while _api_value(reader, "is_start_element", "isStartElement")(
                    "Item", True
                ):
                    it = GXPushProtectionParameters()
                    _api_slot(it, "protection_type", "protectionType").value = (
                        ProtectionType(
                            _api_value(
                                reader,
                                "read_element_content_as_int",
                                "readElementContentAsInt",
                            )("ProtectionType")
                        )
                    )
                    _api_slot(it, "transaction_id", "transactionId").value = (
                        GXByteBuffer.hex_to_bytes(
                            _api_value(
                                reader,
                                "read_element_content_as_string",
                                "readElementContentAsString",
                            )("TransactionId")
                        )
                    )
                    _api_slot(
                        it, "originator_system_title", "originatorSystemTitle"
                    ).value = GXByteBuffer.hex_to_bytes(
                        _api_value(
                            reader,
                            "read_element_content_as_string",
                            "readElementContentAsString",
                        )("OriginatorSystemTitle")
                    )
                    _api_slot(
                        it, "recipient_system_title", "recipientSystemTitle"
                    ).value = GXByteBuffer.hex_to_bytes(
                        _api_value(
                            reader,
                            "read_element_content_as_string",
                            "readElementContentAsString",
                        )("RecipientSystemTitle")
                    )
                    _api_slot(it, "other_information", "otherInformation").value = (
                        GXByteBuffer.hex_to_bytes(
                            _api_value(
                                reader,
                                "read_element_content_as_string",
                                "readElementContentAsString",
                            )("OtherInformation")
                        )
                    )
                    _api_slot(
                        _api_value(it, "key_info", "keyInfo"),
                        "data_protection_key_type",
                        "dataProtectionKeyType",
                    ).value = DataProtectionKeyType(
                        _api_value(
                            reader,
                            "read_element_content_as_int",
                            "readElementContentAsInt",
                        )("DataProtectionKeyType")
                    )
                    _api_slot(
                        _api_value(
                            _api_value(it, "key_info", "keyInfo"),
                            "identified_key",
                            "identifiedKey",
                        ),
                        "key_type",
                        "keyType",
                    ).value = DataProtectionIdentifiedKeyType(
                        _api_value(
                            reader,
                            "read_element_content_as_int",
                            "readElementContentAsInt",
                        )("IdentifiedKey")
                    )
                    _api_slot(
                        _api_value(
                            _api_value(it, "key_info", "keyInfo"),
                            "wrapped_key",
                            "wrappedKey",
                        ),
                        "key_type",
                        "keyType",
                    ).value = DataProtectionWrappedKeyType(
                        _api_value(
                            reader,
                            "read_element_content_as_int",
                            "readElementContentAsInt",
                        )("WrappedKeyType")
                    )
                    _api_value(
                        _api_value(it, "key_info", "keyInfo"),
                        "wrapped_key",
                        "wrappedKey",
                    ).key = GXByteBuffer.hex_to_bytes(
                        _api_value(
                            reader,
                            "read_element_content_as_string",
                            "readElementContentAsString",
                        )("WrappedKey")
                    )
                    _api_value(
                        _api_value(it, "key_info", "keyInfo"), "agreed_key", "agreedKey"
                    ).parameters = GXByteBuffer.hex_to_bytes(
                        _api_value(
                            reader,
                            "read_element_content_as_string",
                            "readElementContentAsString",
                        )("WrappedKeyParameters")
                    )
                    _api_value(
                        _api_value(it, "key_info", "keyInfo"), "agreed_key", "agreedKey"
                    ).data = GXByteBuffer.hex_to_bytes(
                        _api_value(
                            reader,
                            "read_element_content_as_string",
                            "readElementContentAsString",
                        )("AgreedKeyData")
                    )
                    self.push_protection_parameters.append(it)
                _api_value(reader, "read_end_element", "readEndElement")(
                    "PushProtectionParameters"
                )
            if self.version > 1:
                self.push_operation_method = PushOperationMethod(
                    _api_value(
                        reader, "read_element_content_as_int", "readElementContentAsInt"
                    )("PushOperationMethod")
                )
                _api_slot(
                    self.confirmation_parameters, "start_date", "startDate"
                ).value = _api_value(
                    reader,
                    "read_element_content_as_date_time",
                    "readElementContentAsDateTime",
                )(
                    "ConfirmationParametersStartDate"
                )
                self.confirmation_parameters.interval = _api_value(
                    reader, "read_element_content_as_int", "readElementContentAsInt"
                )("ConfirmationParametersInterval")
                self.last_confirmation_date_time = _api_value(
                    reader,
                    "read_element_content_as_date_time",
                    "readElementContentAsDateTime",
                )("LastConfirmationDateTime")

    def save(self, writer):
        """Write the current COSEM attributes to the supplied Gurux XML writer."""
        if self.push_object_list:
            _api_value(writer, "write_start_element", "writeStartElement")("ObjectList")
            for k, v in self.push_object_list:
                _api_value(writer, "write_start_element", "writeStartElement")("Item")
                _api_value(writer, "write_element_string", "writeElementString")(
                    "ObjectType", int(_api_value(k, "object_type", "objectType"))
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "LN", _api_value(k, "logical_name", "logicalName")
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "AI", _api_value(v, "attribute_index", "attributeIndex")
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "DI", _api_value(v, "data_index", "dataIndex")
                )
                _api_value(writer, "write_end_element", "writeEndElement")()
            _api_value(writer, "write_end_element", "writeEndElement")()
        _api_value(writer, "write_element_string", "writeElementString")(
            "Service", int(self.service)
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "Destination", self.destination
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "Message", int(self.message)
        )
        _api_value(writer, "write_start_element", "writeStartElement")(
            "CommunicationWindow"
        )
        if self.communication_window:
            for k, v in self.communication_window:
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
            "RandomisationStartInterval", self.randomisation_start_interval
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "NumberOfRetries", self.number_of_retries
        )
        if self.version < 2:
            _api_value(writer, "write_element_string", "writeElementString")(
                "RepetitionDelay", self.repetition_delay
            )
        else:
            _api_value(writer, "write_start_element", "writeStartElement")(
                "RepetitionDelay"
            )
            _api_value(writer, "write_element_string", "writeElementString")(
                "Min", self.repetition_delay2.min
            )
            _api_value(writer, "write_element_string", "writeElementString")(
                "Exponent", self.repetition_delay2.exponent
            )
            _api_value(writer, "write_element_string", "writeElementString")(
                "Max", self.repetition_delay2.max
            )
            _api_value(writer, "write_end_element", "writeEndElement")()
        if self.version > 0:
            if self.port_reference:
                _api_value(writer, "write_element_string", "writeElementString")(
                    "PortReference",
                    _api_value(self.port_reference, "logical_name", "logicalName"),
                )
            _api_value(writer, "write_element_string", "writeElementString")(
                "PushClientSAP", self.push_client_sap
            )
            if self.push_protection_parameters:
                _api_value(writer, "write_start_element", "writeStartElement")(
                    "PushProtectionParameters"
                )
                for it in self.push_protection_parameters:
                    _api_value(writer, "write_start_element", "writeStartElement")(
                        "Item"
                    )
                    _api_value(writer, "write_element_string", "writeElementString")(
                        "ProtectionType",
                        int(_api_value(it, "protection_type", "protectionType")),
                    )
                    _api_value(writer, "write_element_string", "writeElementString")(
                        "TransactionId",
                        GXByteBuffer.hex(
                            _api_value(it, "transaction_id", "transactionId"), False
                        ),
                    )
                    _api_value(writer, "write_element_string", "writeElementString")(
                        "OriginatorSystemTitle",
                        GXByteBuffer.hex(
                            _api_value(
                                it, "originator_system_title", "originatorSystemTitle"
                            ),
                            False,
                        ),
                    )
                    _api_value(writer, "write_element_string", "writeElementString")(
                        "RecipientSystemTitle",
                        GXByteBuffer.hex(
                            _api_value(
                                it, "recipient_system_title", "recipientSystemTitle"
                            ),
                            False,
                        ),
                    )
                    _api_value(writer, "write_element_string", "writeElementString")(
                        "OtherInformation",
                        GXByteBuffer.hex(
                            _api_value(it, "other_information", "otherInformation"),
                            False,
                        ),
                    )
                    _api_value(writer, "write_element_string", "writeElementString")(
                        "DataProtectionKeyType",
                        int(
                            _api_value(
                                _api_value(it, "key_info", "keyInfo"),
                                "data_protection_key_type",
                                "dataProtectionKeyType",
                            )
                        ),
                    )
                    _api_value(writer, "write_element_string", "writeElementString")(
                        "IdentifiedKey",
                        int(
                            _api_value(
                                _api_value(
                                    _api_value(it, "key_info", "keyInfo"),
                                    "identified_key",
                                    "identifiedKey",
                                ),
                                "key_type",
                                "keyType",
                            )
                        ),
                    )
                    _api_value(writer, "write_element_string", "writeElementString")(
                        "WrappedKeyType",
                        int(
                            _api_value(
                                _api_value(
                                    _api_value(it, "key_info", "keyInfo"),
                                    "wrapped_key",
                                    "wrappedKey",
                                ),
                                "key_type",
                                "keyType",
                            )
                        ),
                    )
                    _api_value(writer, "write_element_string", "writeElementString")(
                        "WrappedKey",
                        GXByteBuffer.hex(
                            _api_value(
                                _api_value(it, "key_info", "keyInfo"),
                                "wrapped_key",
                                "wrappedKey",
                            ).key,
                            False,
                        ),
                    )
                    _api_value(writer, "write_element_string", "writeElementString")(
                        "WrappedKeyParameters",
                        GXByteBuffer.hex(
                            _api_value(
                                _api_value(it, "key_info", "keyInfo"),
                                "agreed_key",
                                "agreedKey",
                            ).parameters,
                            False,
                        ),
                    )
                    _api_value(writer, "write_element_string", "writeElementString")(
                        "AgreedKeyData",
                        GXByteBuffer.hex(
                            _api_value(
                                _api_value(it, "key_info", "keyInfo"),
                                "agreed_key",
                                "agreedKey",
                            ).data,
                            False,
                        ),
                    )
                    _api_value(writer, "write_end_element", "writeEndElement")()
                _api_value(writer, "write_end_element", "writeEndElement")()
            if self.version > 1:
                _api_value(writer, "write_element_string", "writeElementString")(
                    "PushOperationMethod", int(self.push_operation_method)
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "ConfirmationParametersStartDate",
                    _api_value(self.confirmation_parameters, "start_date", "startDate"),
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "ConfirmationParametersInterval",
                    self.confirmation_parameters.interval,
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "LastConfirmationDateTime", self.last_confirmation_date_time
                )

    @_canonical_api("postLoad", "post_load", "instance", {}, "method")
    def post_load(self, reader):
        """Resolve object references after loading a COSEM collection from XML."""
        target = None
        # Update port reference.
        if self.port_reference:
            target = _api_value(reader.objects, "find_by_ln", "findByLN")(
                ObjectType.NONE,
                _api_value(self.port_reference, "logical_name", "logicalName"),
            )
        if target and target != self.port_reference:
            self.port_reference = target
        # Upload object list after load.
        if self.push_object_list:
            objects = []
            for obj, co in self.push_object_list:
                target = _api_value(reader.objects, "find_by_ln", "findByLN")(
                    _api_value(obj, "object_type", "objectType"),
                    _api_value(obj, "logical_name", "logicalName"),
                )
                if target and target != obj:
                    obj = target
                objects.append((obj, co))
            self.push_object_list.clear()
            self.push_object_list.extend(objects)

    postLoad = _deprecated_method(post_load, "postLoad", "post_load")

    communication_window, communicationWindow = _migrated_attribute(
        "communicationWindow", "communication_window"
    )
    confirmation_parameters, confirmationParameters = _migrated_attribute(
        "confirmationParameters", "confirmation_parameters"
    )
    last_confirmation_date_time, lastConfirmationDateTime = _migrated_attribute(
        "lastConfirmationDateTime", "last_confirmation_date_time"
    )
    logical_name, logicalName = _migrated_attribute("logicalName", "logical_name")
    number_of_retries, numberOfRetries = _migrated_attribute(
        "numberOfRetries", "number_of_retries"
    )
    port_reference, portReference = _migrated_attribute(
        "portReference", "port_reference"
    )
    push_client_sap, pushClientSAP = _migrated_attribute(
        "pushClientSAP", "push_client_sap"
    )
    push_object_list, pushObjectList = _migrated_attribute(
        "pushObjectList", "push_object_list"
    )
    push_operation_method, pushOperationMethod = _migrated_attribute(
        "pushOperationMethod", "push_operation_method"
    )
    push_protection_parameters, pushProtectionParameters = _migrated_attribute(
        "pushProtectionParameters", "push_protection_parameters"
    )
    randomisation_start_interval, randomisationStartInterval = _migrated_attribute(
        "randomisationStartInterval", "randomisation_start_interval"
    )
    repetition_delay, repetitionDelay = _migrated_attribute(
        "repetitionDelay", "repetition_delay"
    )
    repetition_delay2, repetitionDelay2 = _migrated_attribute(
        "repetitionDelay2", "repetition_delay2"
    )
