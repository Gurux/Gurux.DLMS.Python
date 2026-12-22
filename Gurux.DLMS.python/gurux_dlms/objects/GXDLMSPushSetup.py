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

import datetime
import math
import time

from .._api_migration import (
    _canonical_api,
    _deprecated_method,
    _migrated_attribute,
)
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
        # pylint: disable=too-many-boolean-expressions
        if (
            not state
            or not reply.complete
            or reply.error
            or reply.more_data
            or reply.command != Command.DATA_NOTIFICATION_CONFIRM
            or (reply.invoke_id & 0x40FFFFFF) != (state["id"] & 0x40FFFFFF)
            or (state["protected"] and not reply.ciphered_command)
        ):
            return False
        self.last_confirmation_date_time = GXDateTime(datetime.datetime.now())
        self._pending_push = None
        return True

    def _confirmed_frames(self, settings, date=None, body=None, timeout=0):
        # pylint: disable=import-outside-toplevel
        from ..GXDLMS import GXDLMS
        from ..GXDLMSLNParameters import GXDLMSLNParameters

        state = self._pending_push
        protected = bool(settings.cipher and settings.cipher.security)
        if body is not None:
            if state or not settings.get_use_logical_name_referencing():
                raise ValueError("Confirmed push pending or logical names disabled.")
            flags = 0xC0000000 if settings.priority == Priority.HIGH else 0x40000000
            state = dict(
                id=flags | (settings.long_invoke_id & 0xFFFFFF),
                date=date,
                body=bytes(body),
                protected=protected,
                retries=0,
            )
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
            if time.monotonic() - state["start"] < timeout + math.ceil(
                min(delay.max, wait)
            ):
                return []
            if protected != state["protected"]:
                raise ValueError("Push protection changed.")
        p = GXDLMSLNParameters(
            settings,
            state["id"],
            Command.DATA_NOTIFICATION,
            0,
            None,
            GXByteBuffer(state["body"]),
            0xFF,
        )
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
                v.attribute_index,
                v.data_index,
            )
            objects.append((k, co))
            if v.attribute_index == 0:
                tmp = values[pos]
                index = 1
                while index <= k.get_attribute_count():
                    client.update_value(k, index, tmp[index - 1])
                    index = 1 + index
            else:
                client.update_value(k, v.attribute_index, values[pos])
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
        buff.set_uint8(DataType.ARRAY)
        _GXCommon.set_object_count(len(self.push_object_list), buff)
        for k, v in self.push_object_list:
            buff.set_uint8(DataType.STRUCTURE)
            if self.version < 1:
                buff.set_uint8(4)
                _GXCommon.set_data(
                    None,
                    buff,
                    DataType.UINT16,
                    k.object_type,
                )
                _GXCommon.set_data(
                    None,
                    buff,
                    DataType.OCTET_STRING,
                    _GXCommon.logical_name_to_bytes(k.logical_name),
                )
                _GXCommon.set_data(
                    settings,
                    buff,
                    DataType.INT8,
                    v.attribute_index,
                )
                _GXCommon.set_data(
                    settings,
                    buff,
                    DataType.UINT16,
                    v.data_index,
                )
            else:
                buff.set_uint8(5 if self.version == 1 else 6)
                _GXCommon.set_data(
                    settings,
                    buff,
                    DataType.UINT16,
                    k.object_type,
                )
                _GXCommon.set_data(
                    settings,
                    buff,
                    DataType.OCTET_STRING,
                    _GXCommon.logical_name_to_bytes(k.logical_name),
                )
                _GXCommon.set_data(
                    settings,
                    buff,
                    DataType.INT8,
                    v.attribute_index,
                )
                _GXCommon.set_data(
                    settings,
                    buff,
                    DataType.UINT16,
                    v.data_index,
                )
                # restriction_element
                buff.set_uint8(DataType.STRUCTURE)
                buff.set_uint8(2)
                _GXCommon.set_data(settings, buff, DataType.ENUM, v.restriction.type)
                if v.restriction.type == RestrictionType.NONE:
                    _GXCommon.set_data(settings, buff, DataType.NONE, None)
                elif v.restriction.type == RestrictionType.DATE:
                    buff.set_uint8(DataType.STRUCTURE)
                    buff.set_uint8(2)
                    _GXCommon.set_data(
                        settings, buff, DataType.OCTET_STRING, v.restriction.from_
                    )
                    _GXCommon.set_data(
                        settings, buff, DataType.OCTET_STRING, v.restriction.to
                    )
                elif v.restriction.type == RestrictionType.ENTRY:
                    buff.set_uint8(DataType.STRUCTURE)
                    buff.set_uint8(2)
                    _GXCommon.set_data(
                        settings,
                        buff,
                        DataType.UINT32 if self.version >= 3 else DataType.UINT16,
                        v.restriction.from_,
                    )
                    _GXCommon.set_data(
                        settings,
                        buff,
                        DataType.UINT32 if self.version >= 3 else DataType.UINT16,
                        v.restriction.to,
                    )
                if self.version > 1:
                    if v.columns:
                        buff.set_uint8(DataType.ARRAY)
                        _GXCommon.set_object_count(len(v.columns), buff)
                        for k2, v2 in v.columns:
                            buff.set_uint8(DataType.STRUCTURE)
                            buff.set_uint8(4)
                            _GXCommon.set_data(
                                settings,
                                buff,
                                DataType.UINT16,
                                k2.object_type,
                            )
                            _GXCommon.set_data(
                                settings,
                                buff,
                                DataType.OCTET_STRING,
                                _GXCommon.logical_name_to_bytes(k2.logical_name),
                            )
                            _GXCommon.set_data(
                                settings,
                                buff,
                                DataType.INT8,
                                v2.attribute_index,
                            )
                            _GXCommon.set_data(
                                settings,
                                buff,
                                DataType.UINT16,
                                v2.data_index,
                            )
                    else:
                        buff.set_uint8(DataType.ARRAY)
                        buff.set_uint8(0)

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
            buff.set_uint8(DataType.STRUCTURE)
            buff.set_uint8(3)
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
            buff.set_uint8(DataType.ARRAY)
            _GXCommon.set_object_count(len(self.communication_window), buff)
            for k, v in self.communication_window:
                buff.set_uint8(DataType.STRUCTURE)
                buff.set_uint8(2)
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
                buff.set_uint8(DataType.STRUCTURE)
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
                ret = _GXCommon.logical_name_to_bytes(self.port_reference.logical_name)
            else:
                ret = None
        elif e.index == 9:
            ret = self.push_client_sap
        elif e.index == 10:
            buff.set_uint8(DataType.ARRAY)
            _GXCommon.set_object_count(len(self.push_protection_parameters), buff)
            for it in self.push_protection_parameters:
                buff.set_uint8(DataType.STRUCTURE)
                buff.set_uint8(2)
                _GXCommon.set_data(
                    None,
                    buff,
                    DataType.ENUM,
                    it.protection_type,
                )
                buff.set_uint8(DataType.STRUCTURE)
                buff.set_uint8(5)
                _GXCommon.set_data(
                    settings,
                    buff,
                    DataType.OCTET_STRING,
                    it.transaction_id,
                )
                _GXCommon.set_data(
                    settings,
                    buff,
                    DataType.OCTET_STRING,
                    it.originator_system_title,
                )
                _GXCommon.set_data(
                    settings,
                    buff,
                    DataType.OCTET_STRING,
                    it.recipient_system_title,
                )
                _GXCommon.set_data(
                    settings,
                    buff,
                    DataType.OCTET_STRING,
                    it.other_information,
                )
                buff.set_uint8(DataType.STRUCTURE)
                buff.set_uint8(2)
                _GXCommon.set_data(
                    settings,
                    buff,
                    DataType.ENUM,
                    it.key_info.data_protection_key_type,
                )
                buff.set_uint8(DataType.STRUCTURE)
                if (
                    it.key_info.data_protection_key_type
                    == DataProtectionKeyType.IDENTIFIED
                ):
                    buff.set_uint8(1)
                    _GXCommon.set_data(
                        settings,
                        buff,
                        DataType.ENUM,
                        it.key_info.identified_key.key_type,
                    )
                elif (
                    it.key_info.data_protection_key_type
                    == DataProtectionKeyType.WRAPPED
                ):
                    buff.set_uint8(2)
                    _GXCommon.set_data(
                        settings,
                        buff,
                        DataType.ENUM,
                        it.key_info.wrapped_key.key_type,
                    )
                    _GXCommon.set_data(
                        settings,
                        buff,
                        DataType.OCTET_STRING,
                        it.key_info.wrapped_key.key,
                    )
                elif (
                    it.key_info.data_protection_key_type == DataProtectionKeyType.AGREED
                ):
                    buff.set_uint8(2)
                    _GXCommon.set_data(
                        settings,
                        buff,
                        DataType.OCTET_STRING,
                        it.key_info.agreed_key.parameters,
                    )
                    _GXCommon.set_data(
                        settings,
                        buff,
                        DataType.OCTET_STRING,
                        it.key_info.agreed_key.data,
                    )
            ret = buff
        elif e.index == 11:
            ret = self.push_operation_method
        elif e.index == 12:
            buff.set_uint8(DataType.STRUCTURE)
            _GXCommon.set_object_count(2, buff)
            _GXCommon.set_data(
                settings,
                buff,
                DataType.DATETIME,
                self.confirmation_parameters.start_date,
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
                obj = settings.objects.find_by_ln(type_, ln)
                if not obj:
                    obj = _GXObjectFactory.create_object(type_)
                    obj.logical_name = ln
                co = GXDLMSCaptureObject()
                co.attribute_index = it[2]
                co.data_index = it[3]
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
                        obj = settings.objects.find_by_ln(tp, ln)
                        if obj is None:
                            obj = _GXObjectFactory.create_object(tp)
                            obj.logical_name = ln
                        co.columns.append((obj, GXDLMSCaptureObject(c[2], c[3])))

    def __getPushProtectionParameters(self, e):
        """Return the protocol representation of push protection parameters."""
        self.push_protection_parameters.clear()
        if e.value:
            for it in e.value:
                p = GXPushProtectionParameters()
                p.protection_type = ProtectionType(int(it[0]))
                options = it[1]
                p.transaction_id = options[0]
                p.originator_system_title = options[1]
                p.recipient_system_title = options[2]
                p.other_information = options[3]
                keyInfo = options[4]
                p.key_info.data_protection_key_type = DataProtectionKeyType(
                    int(keyInfo[0])
                )
                data = keyInfo[1]
                if (
                    p.key_info.data_protection_key_type
                    == DataProtectionKeyType.IDENTIFIED
                ):
                    p.key_info.identified_key.key_type = (
                        DataProtectionIdentifiedKeyType(int(data[0]))
                    )
                elif (
                    p.key_info.data_protection_key_type == DataProtectionKeyType.WRAPPED
                ):
                    p.key_info.wrapped_key.key_type = DataProtectionWrappedKeyType(
                        int(data[0])
                    )
                    p.key_info.wrapped_key.key = data[1]
                elif (
                    p.key_info.data_protection_key_type == DataProtectionKeyType.AGREED
                ):
                    p.key_info.agreed_key.parameters = data[0]
                    p.key_info.agreed_key.data = data[1]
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
                self.port_reference = settings.objects.find_by_ln(ObjectType.NONE, ln)
        elif self.version > 0 and e.index == 9:
            self.push_client_sap = e.value
        elif self.version > 0 and e.index == 10:
            self.__getPushProtectionParameters(e)
        elif self.version > 0 and e.index == 11:
            self.push_operation_method = PushOperationMethod(e.value)
        elif self.version > 0 and e.index == 12:
            if e.value:
                self.confirmation_parameters.start_date = e.value[0]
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
        if reader.is_start_element("ObjectList", True):
            while reader.is_start_element("Item", True):
                ot = ObjectType(reader.read_element_content_as_int("ObjectType"))
                ln = reader.read_element_content_as_string("LN")
                ai = reader.read_element_content_as_int("AI")
                di = reader.read_element_content_as_int("DI")
                reader.read_end_element("ObjectList")
                co = GXDLMSCaptureObject(ai, di)
                obj = reader.objects.find_by_ln(ot, ln)
                if not obj:
                    obj = _GXObjectFactory.create_object(ot)
                    obj.logical_name = ln
                self.push_object_list.append((obj, co))
            reader.read_end_element("ObjectList")
        self.service = ServiceType(reader.read_element_content_as_int("Service"))
        self.destination = reader.read_element_content_as_string("Destination")
        self.message = MessageType(reader.read_element_content_as_int("Message"))
        self.communication_window = []
        if reader.is_start_element("CommunicationWindow", True):
            while reader.is_start_element("Item", True):
                start = reader.read_element_content_as_date_time("Start")
                end = reader.read_element_content_as_date_time("End")
                self.communication_window.append((start, end))
            reader.read_end_element("CommunicationWindow")
        self.randomisation_start_interval = reader.read_element_content_as_int(
            "RandomisationStartInterval"
        )
        self.number_of_retries = reader.read_element_content_as_int("NumberOfRetries")
        if self.version < 2:
            self.repetition_delay = reader.read_element_content_as_int(
                "RepetitionDelay"
            )
        else:
            if reader.is_start_element("RepetitionDelay", True):
                self.repetition_delay2.min = reader.read_element_content_as_int("Min")
                self.repetition_delay2.exponent = reader.read_element_content_as_int(
                    "Exponent"
                )
                self.repetition_delay2.max = reader.read_element_content_as_int("Max")
            reader.read_end_element("RepetitionDelay")
        if self.version > 0:
            ln = reader.read_element_content_as_string("PortReference")
            self.port_reference = reader.objects.find_by_ln(ObjectType.NONE, ln)
            if self.port_reference is None:
                self.port_reference = _GXObjectFactory.create_object(
                    ObjectType.IEC_HDLC_SETUP
                )
                self.port_reference.logical_name = ln
            self.push_client_sap = reader.read_element_content_as_int("PushClientSAP")
            if reader.is_start_element("PushProtectionParameters", True):
                self.push_protection_parameters.clear()
                while reader.is_start_element("Item", True):
                    it = GXPushProtectionParameters()
                    it.protection_type = ProtectionType(
                        reader.read_element_content_as_int("ProtectionType")
                    )
                    it.transaction_id = GXByteBuffer.hex_to_bytes(
                        reader.read_element_content_as_string("TransactionId")
                    )
                    it.originator_system_title = GXByteBuffer.hex_to_bytes(
                        reader.read_element_content_as_string("OriginatorSystemTitle")
                    )
                    it.recipient_system_title = GXByteBuffer.hex_to_bytes(
                        reader.read_element_content_as_string("RecipientSystemTitle")
                    )
                    it.other_information = GXByteBuffer.hex_to_bytes(
                        reader.read_element_content_as_string("OtherInformation")
                    )
                    it.key_info.data_protection_key_type = DataProtectionKeyType(
                        reader.read_element_content_as_int("DataProtectionKeyType")
                    )
                    it.key_info.identified_key.key_type = (
                        DataProtectionIdentifiedKeyType(
                            reader.read_element_content_as_int("IdentifiedKey")
                        )
                    )
                    it.key_info.wrapped_key.key_type = DataProtectionWrappedKeyType(
                        reader.read_element_content_as_int("WrappedKeyType")
                    )
                    it.key_info.wrapped_key.key = GXByteBuffer.hex_to_bytes(
                        reader.read_element_content_as_string("WrappedKey")
                    )
                    it.key_info.agreed_key.parameters = GXByteBuffer.hex_to_bytes(
                        reader.read_element_content_as_string("WrappedKeyParameters")
                    )
                    it.key_info.agreed_key.data = GXByteBuffer.hex_to_bytes(
                        reader.read_element_content_as_string("AgreedKeyData")
                    )
                    self.push_protection_parameters.append(it)
                reader.read_end_element("PushProtectionParameters")
            if self.version > 1:
                self.push_operation_method = PushOperationMethod(
                    reader.read_element_content_as_int("PushOperationMethod")
                )
                self.confirmation_parameters.start_date = (
                    reader.read_element_content_as_date_time(
                        "ConfirmationParametersStartDate"
                    )
                )
                self.confirmation_parameters.interval = (
                    reader.read_element_content_as_int("ConfirmationParametersInterval")
                )
                self.last_confirmation_date_time = (
                    reader.read_element_content_as_date_time("LastConfirmationDateTime")
                )

    def save(self, writer):
        """Write the current COSEM attributes to the supplied Gurux XML writer."""
        if self.push_object_list:
            writer.write_start_element("ObjectList")
            for k, v in self.push_object_list:
                writer.write_start_element("Item")
                writer.write_element_string("ObjectType", int(k.object_type))
                writer.write_element_string("LN", k.logical_name)
                writer.write_element_string("AI", v.attribute_index)
                writer.write_element_string("DI", v.data_index)
                writer.write_end_element()
            writer.write_end_element()
        writer.write_element_string("Service", int(self.service))
        writer.write_element_string("Destination", self.destination)
        writer.write_element_string("Message", int(self.message))
        writer.write_start_element("CommunicationWindow")
        if self.communication_window:
            for k, v in self.communication_window:
                writer.write_start_element("Item")
                writer.write_element_string("Start", k)
                writer.write_element_string("End", v)
                writer.write_end_element()
        writer.write_end_element()
        writer.write_element_string(
            "RandomisationStartInterval", self.randomisation_start_interval
        )
        writer.write_element_string("NumberOfRetries", self.number_of_retries)
        if self.version < 2:
            writer.write_element_string("RepetitionDelay", self.repetition_delay)
        else:
            writer.write_start_element("RepetitionDelay")
            writer.write_element_string("Min", self.repetition_delay2.min)
            writer.write_element_string("Exponent", self.repetition_delay2.exponent)
            writer.write_element_string("Max", self.repetition_delay2.max)
            writer.write_end_element()
        if self.version > 0:
            if self.port_reference:
                writer.write_element_string(
                    "PortReference",
                    self.port_reference.logical_name,
                )
            writer.write_element_string("PushClientSAP", self.push_client_sap)
            if self.push_protection_parameters:
                writer.write_start_element("PushProtectionParameters")
                for it in self.push_protection_parameters:
                    writer.write_start_element("Item")
                    writer.write_element_string(
                        "ProtectionType",
                        int(it.protection_type),
                    )
                    writer.write_element_string(
                        "TransactionId",
                        GXByteBuffer.hex(it.transaction_id, False),
                    )
                    writer.write_element_string(
                        "OriginatorSystemTitle",
                        GXByteBuffer.hex(
                            it.originator_system_title,
                            False,
                        ),
                    )
                    writer.write_element_string(
                        "RecipientSystemTitle",
                        GXByteBuffer.hex(
                            it.recipient_system_title,
                            False,
                        ),
                    )
                    writer.write_element_string(
                        "OtherInformation",
                        GXByteBuffer.hex(
                            it.other_information,
                            False,
                        ),
                    )
                    writer.write_element_string(
                        "DataProtectionKeyType",
                        int(it.key_info.data_protection_key_type),
                    )
                    writer.write_element_string(
                        "IdentifiedKey",
                        int(it.key_info.identified_key.key_type),
                    )
                    writer.write_element_string(
                        "WrappedKeyType",
                        int(it.key_info.wrapped_key.key_type),
                    )
                    writer.write_element_string(
                        "WrappedKey",
                        GXByteBuffer.hex(
                            it.key_info.wrapped_key.key,
                            False,
                        ),
                    )
                    writer.write_element_string(
                        "WrappedKeyParameters",
                        GXByteBuffer.hex(
                            it.key_info.agreed_key.parameters,
                            False,
                        ),
                    )
                    writer.write_element_string(
                        "AgreedKeyData",
                        GXByteBuffer.hex(
                            it.key_info.agreed_key.data,
                            False,
                        ),
                    )
                    writer.write_end_element()
                writer.write_end_element()
            if self.version > 1:
                writer.write_element_string(
                    "PushOperationMethod", int(self.push_operation_method)
                )
                writer.write_element_string(
                    "ConfirmationParametersStartDate",
                    self.confirmation_parameters.start_date,
                )
                writer.write_element_string(
                    "ConfirmationParametersInterval",
                    self.confirmation_parameters.interval,
                )
                writer.write_element_string(
                    "LastConfirmationDateTime", self.last_confirmation_date_time
                )

    @_canonical_api("postLoad", "post_load", "instance", {}, "method")
    def post_load(self, reader):
        """Resolve object references after loading a COSEM collection from XML."""
        target = None
        # Update port reference.
        if self.port_reference:
            target = reader.objects.find_by_ln(
                ObjectType.NONE,
                self.port_reference.logical_name,
            )
        if target and target != self.port_reference:
            self.port_reference = target
        # Upload object list after load.
        if self.push_object_list:
            objects = []
            for obj, co in self.push_object_list:
                target = reader.objects.find_by_ln(
                    obj.object_type,
                    obj.logical_name,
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
