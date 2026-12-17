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
"""Public protocol APIs for GXDLMSNotify; obsolete spellings remain compatible."""

from ._api_migration import (
    _api_slot,
    _api_value,
    _canonical_api,
    _deprecated_method,
    _deprecated_property,
    _keyword_aliases,
)


from .GXDLMSSettings import GXDLMSSettings
from .ValueEventArgs import ValueEventArgs
from .GXDateTime import GXDateTime
from .internal._GXCommon import _GXCommon
from .enums.Command import Command
from .GXDLMS import GXDLMS
from .GXDLMSLNParameters import GXDLMSLNParameters
from .GXByteBuffer import GXByteBuffer
from .GXDLMSSNParameters import GXDLMSSNParameters
from .VariableAccessSpecification import VariableAccessSpecification
from .enums.DataType import DataType
from .enums.Conformance import Conformance


# pylint: disable=bad-option-value,useless-object-inheritance,too-many-public-methods
class GXDLMSNotify(object):
    """This class is used to send data notify and push messages to the clients."""

    #
    # Constructor.
    #
    # @param useLogicalNameReferencing
    #            Is Logical Name referencing used.
    # @param clientAddress
    #            Server address.
    # @param serverAddress
    #            Client address.
    # @param interfaceType
    #            Object type.
    #
    @_keyword_aliases(
        {
            "useLogicalNameReferencing": "use_logical_name_referencing",
            "clientAddress": "client_address",
            "serverAddress": "server_address",
            "interfaceType": "interface_type",
        }
    )
    def __init__(
        self,
        use_logical_name_referencing,
        client_address,
        server_address,
        interface_type,
    ):
        # DLMS settings.
        """Initialize GXDLMSNotify with the supplied configuration."""
        self.settings = GXDLMSSettings(True, None)
        self.use_logical_name_referencing = use_logical_name_referencing
        _api_slot(self.settings, "client_address", "clientAddress").value = (
            client_address
        )
        _api_slot(self.settings, "server_address", "serverAddress").value = (
            server_address
        )
        _api_slot(self.settings, "interface_type", "interfaceType").value = (
            interface_type
        )

    @_canonical_api("getConformance", "get_conformance", "instance", {}, "method")
    def get_conformance(self):
        """What kind of services are used."""
        return _api_value(
            self.settings, "negotiated_conformance", "negotiatedConformance"
        )

    getConformance = _deprecated_method(
        get_conformance, "getConformance", "get_conformance"
    )

    @_canonical_api("setConformance", "set_conformance", "instance", {}, "method")
    def set_conformance(self, value):
        """What kind of services are used."""
        _api_slot(
            self.settings, "negotiated_conformance", "negotiatedConformance"
        ).value = value

    setConformance = _deprecated_method(
        set_conformance, "setConformance", "set_conformance"
    )

    # What kind of services are used.
    conformance = property(get_conformance, set_conformance)

    #
    # @param value
    #            Cipher interface that is used to cipher PDU.
    #
    @_canonical_api("setCipher", "set_cipher", "instance", {}, "method")
    def set_cipher(self, value):
        """Cipher interface that is used to cipher PDU."""
        self.settings.cipher = value

    setCipher = _deprecated_method(set_cipher, "setCipher", "set_cipher")

    @_canonical_api("getObjects", "get_objects", "instance", {}, "method")
    def get_objects(self):
        """Return the current objects value."""
        return self.settings.objects

    getObjects = _deprecated_method(get_objects, "getObjects", "get_objects")

    # Get list of meter's objects.
    objects = property(get_objects)

    #
    # Information from the connection size that server can
    #      handle.
    #
    @property
    def limits(self):
        """Obsolete. Use hdlcSettings instead."""
        return self.settings.hdlc

    #
    # HDLC framing settings.
    #
    @property
    @_canonical_api("hdlcSettings", "hdlc_settings", "instance", {}, "fget")
    def hdlc_settings(self):
        """HDLC framing settings."""
        return self.settings.hdlc

    hdlcSettings = _deprecated_property(hdlc_settings, "hdlcSettings", "hdlc_settings")

    @_canonical_api(
        "getMaxReceivePDUSize", "get_max_receive_pdu_size", "instance", {}, "method"
    )
    def get_max_receive_pdu_size(self):
        """Return the current max receive pdusize value."""
        return _api_value(self.settings, "max_pdu_size", "maxPduSize")

    getMaxReceivePDUSize = _deprecated_method(
        get_max_receive_pdu_size, "getMaxReceivePDUSize", "get_max_receive_pdu_size"
    )

    @_canonical_api(
        "setMaxReceivePDUSize", "set_max_receive_pdu_size", "instance", {}, "method"
    )
    def set_max_receive_pdu_size(self, value):
        """Update the configured max receive pdusize value."""
        _api_slot(self.settings, "max_pdu_size", "maxPduSize").value = value

    setMaxReceivePDUSize = _deprecated_method(
        set_max_receive_pdu_size, "setMaxReceivePDUSize", "set_max_receive_pdu_size"
    )

    #
    # Retrieves the maximum size of received PDU.  PDU size tells maximum size
    # of PDU packet.  Value can be from 0 to 0xFFFF.  By default the value is
    # 0xFFFF.
    #
    # @see GXDLMSClient#clientAddress
    # @see GXDLMSClient#serverAddress
    # @see GXDLMSClient#useLogicalNameReferencing
    # Maximum size of received PDU.
    #
    max_receive_pdu_size = property(get_max_receive_pdu_size, set_max_receive_pdu_size)

    maxReceivePDUSize = _deprecated_property(
        max_receive_pdu_size, "maxReceivePDUSize", "max_receive_pdu_size"
    )

    @_canonical_api(
        "getUseLogicalNameReferencing",
        "get_use_logical_name_referencing",
        "instance",
        {},
        "method",
    )
    def get_use_logical_name_referencing(self):
        """Return the current use logical name referencing value."""
        return _api_value(
            self.settings,
            "get_use_logical_name_referencing",
            "getUseLogicalNameReferencing",
        )()

    getUseLogicalNameReferencing = _deprecated_method(
        get_use_logical_name_referencing,
        "getUseLogicalNameReferencing",
        "get_use_logical_name_referencing",
    )

    @_canonical_api(
        "setUseLogicalNameReferencing",
        "set_use_logical_name_referencing",
        "instance",
        {},
        "method",
    )
    def set_use_logical_name_referencing(self, value):
        """Update the configured use logical name referencing value."""
        _api_value(
            self.settings,
            "set_use_logical_name_referencing",
            "setUseLogicalNameReferencing",
        )(value)

    setUseLogicalNameReferencing = _deprecated_method(
        set_use_logical_name_referencing,
        "setUseLogicalNameReferencing",
        "set_use_logical_name_referencing",
    )

    #
    # Determines, whether Logical, or Short name, referencing is used.
    # Referencing depends on the device to communicate with.  Normally, a
    # device
    # supports only either Logical or Short name referencing.  The referencing
    # is defined by the device manufacturer.  If the referencing is wrong, the
    # SNMR message will fail.
    #
    # Is Logical Name referencing used.
    #
    use_logical_name_referencing = property(
        get_use_logical_name_referencing, set_use_logical_name_referencing
    )

    useLogicalNameReferencing = _deprecated_property(
        use_logical_name_referencing,
        "useLogicalNameReferencing",
        "use_logical_name_referencing",
    )

    @_canonical_api("getPriority", "get_priority", "instance", {}, "method")
    def get_priority(self):
        """Return the current priority value."""
        return self.settings.priority

    getPriority = _deprecated_method(get_priority, "getPriority", "get_priority")

    @_canonical_api("setPriority", "set_priority", "instance", {}, "method")
    def set_priority(self, value):
        """Update the configured priority value."""
        self.settings.priority = value

    setPriority = _deprecated_method(set_priority, "setPriority", "set_priority")

    #
    # Used Priority.
    #
    priority = property(get_priority, set_priority)

    @_canonical_api("getServiceClass", "get_service_class", "instance", {}, "method")
    def get_service_class(self):
        """Return the current service class value."""
        return _api_value(self.settings, "service_class", "serviceClass")

    getServiceClass = _deprecated_method(
        get_service_class, "getServiceClass", "get_service_class"
    )

    @_canonical_api("setServiceClass", "set_service_class", "instance", {}, "method")
    def set_service_class(self, value):
        """Update the configured service class value."""
        _api_slot(self.settings, "service_class", "serviceClass").value = value

    setServiceClass = _deprecated_method(
        set_service_class, "setServiceClass", "set_service_class"
    )

    #
    # Used service class.
    #
    service_class = property(get_service_class, set_service_class)

    serviceClass = _deprecated_property(service_class, "serviceClass", "service_class")

    @_canonical_api("getInvokeID", "get_invoke_id", "instance", {}, "method")
    def get_invoke_id(self):
        """Return the current invoke id value."""
        return _api_value(self.settings, "invoke_id", "invokeId")

    getInvokeID = _deprecated_method(get_invoke_id, "getInvokeID", "get_invoke_id")

    @_canonical_api("setInvokeID", "set_invoke_id", "instance", {}, "method")
    def set_invoke_id(self, value):
        """Update the configured invoke id value."""
        _api_slot(self.settings, "invoke_id", "invokeID").value = value

    setInvokeID = _deprecated_method(set_invoke_id, "setInvokeID", "set_invoke_id")

    #
    # Invoke ID.
    #
    invoke_id = property(get_invoke_id, set_invoke_id)

    invokeID = _deprecated_property(invoke_id, "invokeID", "invoke_id")

    #
    # Removes the HDLC frame from the packet, and returns COSEM data only.
    #
    # @param reply
    #            The received data from the device.
    # @param data
    #            Information from the received data.
    # Is frame complete.
    #
    @_canonical_api("getData", "get_data", "instance", {}, "method")
    def get_data(self, reply, data):
        """Removes the HDLC frame from the packet, and returns COSEM data only. The received data from the device. Information from the received data. Is frame complete."""
        return GXDLMS.get_data(self.settings, reply, data, None)

    getData = _deprecated_method(get_data, "getData", "get_data")

    #
    # Add value of COSEM object to byte buffer.  AddData method can be used
    # with
    # GetDataNotificationMessage -method.  DLMS specification do not specify
    # the
    # structure of Data-Notification body.  So each manufacture can sent
    # different data.
    #
    # @param obj
    #            COSEM object.
    # @param index
    #            Attribute index.
    # @param buff
    #            Byte buffer.
    #
    @_canonical_api("addData", "add_data", "instance", {}, "method")
    def add_data(self, obj, index, buff):
        """Add value of COSEM object to byte buffer.  AddData method can be used with GetDataNotificationMessage -method.  DLMS specification do not specify the structure of Data-Notification body.  So each manufacture can sent different data. COSEM object. Attribute index. Byte buffer."""
        dt = None
        e = ValueEventArgs(self.settings, obj, index, 0, None)
        value = _api_value(obj, "get_value", "getValue")(self.settings, e)
        dt = _api_value(obj, "get_data_type", "getDataType")(index)
        if dt == DataType.NONE and value:
            dt = _GXCommon.get_dlms_data_type(value)
        _GXCommon.set_data(self.settings, buff, dt, value)

    addData = _deprecated_method(add_data, "addData", "add_data")

    #
    # Generates data notification message.
    #
    # @param time
    #            Date time.  Set Date(0) if not added.
    # @param data
    #            Notification body.
    # Generated data notification message(s).
    #
    @_canonical_api(
        "generateDataNotificationMessages",
        "generate_data_notification_messages",
        "instance",
        {},
        "method",
    )
    def generate_data_notification_messages(self, time, data):
        """Generates data notification message. Date time.  Set Date(0) if not added. Notification body. Generated data notification message(s)."""
        reply = None
        if self.use_logical_name_referencing:
            p = GXDLMSLNParameters(
                self.settings, 0, Command.DATA_NOTIFICATION, 0, None, data, 0xFF
            )
            if time is None:
                p.time = None
            else:
                p.time = GXDateTime(time)
            reply = GXDLMS.get_ln_messages(p)
        else:
            p2 = GXDLMSSNParameters(
                self.settings, Command.DATA_NOTIFICATION, 1, 0, data, None
            )
            reply = GXDLMS.get_sn_messages(p2)
        if (
            _api_value(self.settings, "negotiated_conformance", "negotiatedConformance")
            & Conformance.GENERAL_BLOCK_TRANSFER
            == 0
            and len(reply) != 1
        ):
            raise ValueError("Data is not fit to one PDU. Use general block transfer.")
        return reply

    generateDataNotificationMessages = _deprecated_method(
        generate_data_notification_messages,
        "generateDataNotificationMessages",
        "generate_data_notification_messages",
    )

    #
    # Generates push setup message.
    #
    # @param date
    #            Date time.  Set to null or Date(0) if not used.
    # @param push
    #            Target Push object.
    # Generated data notification message(s).
    #
    @_canonical_api(
        "generatePushSetupMessages",
        "generate_push_setup_messages",
        "instance",
        {},
        "method",
    )
    def generate_push_setup_messages(self, date, push):
        """Generates push setup message. Date time.  Set to null or Date(0) if not used. Target Push object. Generated data notification message(s)."""
        if push is None:
            raise ValueError("push")
        buff = GXByteBuffer()
        _api_value(buff, "set_uint8", "setUInt8")(DataType.STRUCTURE)
        _GXCommon.set_object_count(
            len(_api_value(push, "push_object_list", "pushObjectList")), buff
        )
        for k, v in _api_value(push, "push_object_list", "pushObjectList"):
            if _api_value(v, "attribute_index", "attributeIndex") == 0:
                _api_value(buff, "set_uint8", "setUInt8")(DataType.STRUCTURE)
                count = _api_value(k, "get_attribute_count", "getAttributeCount")()
                _GXCommon.set_object_count(count, buff)
                for index in range(1, count):
                    self.add_data(k, index, buff)
            else:
                self.add_data(
                    k, _api_value(v, "attribute_index", "attributeIndex"), buff
                )
        if push.version >= 2 and push.push_operation_method == 2:
            return push._confirmed_frames(self.settings, date, buff.array())
        from .enums.ServiceClass import ServiceClass
        previous = self.settings.service_class
        try:
            self.settings.service_class = ServiceClass.UN_CONFIRMED
            return self.generate_data_notification_messages(date, buff)
        finally:
            self.settings.service_class = previous

    def retry_push(self, push, timeout_seconds):
        """Poll from the original transport loop and send any returned frames."""
        return push._confirmed_frames(self.settings, timeout=timeout_seconds)

    generatePushSetupMessages = _deprecated_method(
        generate_push_setup_messages,
        "generatePushSetupMessages",
        "generate_push_setup_messages",
    )

    @_canonical_api("generateReport", "generate_report", "instance", {}, "method")
    def generate_report(self, time, list_):
        # pylint: disable=bad-option-value,redefined-variable-type
        """Execute the generate report operation using the supplied protocol state."""
        if not list_:
            raise ValueError("list")
        if self.use_logical_name_referencing and len(list_) != 1:
            raise ValueError(
                "Only one object can send with Event Notification request."
            )
        buff = GXByteBuffer()
        reply = None
        if self.use_logical_name_referencing:
            for k, v in list_:
                _api_value(buff, "set_uint16", "setUInt16")(
                    _api_value(k, "object_type", "objectType")
                )
                buff.set(
                    _GXCommon.logical_name_to_bytes(
                        _api_value(k, "logical_name", "logicalName")
                    )
                )
                _api_value(buff, "set_uint8", "setUInt8")(v)
                self.add_data(k, v, buff)
            p = GXDLMSLNParameters(
                self.settings, 0, Command.EVENT_NOTIFICATION, 0, None, buff, 0xFF
            )
            p.time = time
            reply = GXDLMS.get_ln_messages(p)
        else:
            p = GXDLMSSNParameters(
                self.settings, Command.INFORMATION_REPORT, len(list_), 0xFF, None, buff
            )
            for k, v in list_:
                _api_value(buff, "set_uint8", "setUInt8")(
                    VariableAccessSpecification.VARIABLE_NAME
                )
                sn = _api_value(k, "short_name", "shortName")
                sn += (v - 1) * 8
                _api_value(buff, "set_uint16", "setUInt16")(sn)
            _GXCommon.set_object_count(len(list_), buff)
            for k, v in list_:
                self.add_data(k, v, buff)
            reply = GXDLMS.get_sn_messages(p)
        return reply

    generateReport = _deprecated_method(
        generate_report, "generateReport", "generate_report"
    )
