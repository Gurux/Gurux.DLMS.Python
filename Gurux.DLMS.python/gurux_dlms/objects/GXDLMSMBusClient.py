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
"""Public protocol APIs for GXDLMSMBusClient; obsolete spellings remain compatible."""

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
from .enums import MBusEncryptionKeyStatus
from ..internal._GXLocalizer import _GXLocalizer


# pylint: disable=too-many-instance-attributes
class GXDLMSMBusClient(GXDLMSObject, IGXDLMSBase):
    """
    Online help:
    http://www.gurux.fi/Gurux.DLMS.Objects.GXDLMSMBusClient
    """

    def __init__(self, ln=None, sn=0):
        """
        Constructor.

        ln : Logical Name of the object.
        sn : Short Name of the object.
        """
        # pylint: disable=super-with-arguments
        self.configuration_extension = 0
        self.invocation_status = GXArray()
        super(GXDLMSMBusClient, self).__init__(ObjectType.MBUS_CLIENT, ln, sn)
        self.capture_definition = []
        self.m_bus_port_reference = None
        self.capture_period = 0
        self.primary_address = 0
        self.identification_number = 0
        self.manufacturer_id = 0
        self.data_header_version = 0
        self.device_type = 0
        self.access_number = 0
        self.status = 0
        self.alarm = 0
        self.configuration = 0
        self.encryption_key_status = MBusEncryptionKeyStatus.NO_ENCRYPTION_KEY
        self.version = 1

    @_canonical_api("slaveInstall", "slave_install", "instance", {}, "method")
    def slave_install(self, client):
        """Installs a slave device."""
        return client.method(self, 1, 0, DataType.INT8)

    slaveInstall = _deprecated_method(slave_install, "slaveInstall", "slave_install")

    @_canonical_api("slaveDeInstall", "slave_de_install", "instance", {}, "method")
    def slave_de_install(self, client):
        """De-installs a slave device."""
        return client.method(self, 2, 0, DataType.INT8)

    slaveDeInstall = _deprecated_method(
        slave_de_install, "slaveDeInstall", "slave_de_install"
    )

    def capture(self, client):
        """Captures values."""
        return client.method(self, 3, 0, DataType.INT8)

    @_canonical_api("resetAlarm", "reset_alarm", "instance", {}, "method")
    def reset_alarm(self, client):
        """Resets alarm state of the M-Bus slave device."""
        return client.method(self, 4, 0, DataType.INT8)

    resetAlarm = _deprecated_method(reset_alarm, "resetAlarm", "reset_alarm")

    @_canonical_api("synchronizeClock", "synchronize_clock", "instance", {}, "method")
    def synchronize_clock(self, client):
        """Synchronize the clock."""
        return client.method(self, 5, 0, DataType.INT8)

    synchronizeClock = _deprecated_method(
        synchronize_clock, "synchronizeClock", "synchronize_clock"
    )

    @_canonical_api("sendData", "send_data", "instance", {}, "method")
    def send_data(self, client, data):
        """Sends data to the M-Bus slave device."""
        bb = GXByteBuffer()
        _api_value(bb, "set_uint8", "setUInt8")(DataType.ARRAY)
        _api_value(bb, "set_uint8", "setUInt8")(DataType.STRUCTURE)
        _GXCommon.set_object_count(len(data), bb)
        for it in data:
            _api_value(bb, "set_uint8", "setUInt8")(DataType.STRUCTURE)
            _api_value(bb, "set_uint8", "setUInt8")(3)
            _api_value(bb, "set_uint8", "setUInt8")(DataType.OCTET_STRING)
            _GXCommon.set_object_count(it.DataInformation.Length, bb)
            bb.set(it.DataInformation)
            _api_value(bb, "set_uint8", "setUInt8")(DataType.OCTET_STRING)
            _GXCommon.set_object_count(it.ValueInformation.Length, bb)
            bb.set(it.ValueInformation)
            _GXCommon.set_data(None, bb, _GXCommon.get_dlms_data_type(it.Data), it.Data)
        return client.method(self, 6, bb, DataType.ARRAY)

    sendData = _deprecated_method(send_data, "sendData", "send_data")

    @_canonical_api(
        "setEncryptionKey",
        "set_encryption_key",
        "instance",
        {"encryptionKey": "encryption_key"},
        "method",
    )
    def set_encryption_key(self, client, encryption_key):
        """Sets the encryption key in the M-Bus client and enables encrypted communication with the M-Bus slave device."""
        bb = GXByteBuffer()
        _api_value(bb, "set_uint8", "setUInt8")(DataType.OCTET_STRING)
        if not encryption_key:
            _api_value(bb, "set_uint8", "setUInt8")(0)
        else:
            _GXCommon.set_object_count(encryption_key.Length, bb)
            bb.set(encryption_key)
        return client.method(self, 7, bb, DataType.ARRAY)

    setEncryptionKey = _deprecated_method(
        set_encryption_key, "setEncryptionKey", "set_encryption_key"
    )

    @_canonical_api(
        "transferKey",
        "transfer_key",
        "instance",
        {"encryptionKey": "encryption_key"},
        "method",
    )
    def transfer_key(self, client, encryption_key):
        """Transfers an encryption key to the M-Bus slave device."""
        bb = GXByteBuffer()
        _api_value(bb, "set_uint8", "setUInt8")(DataType.OCTET_STRING)
        if not encryption_key:
            _api_value(bb, "set_uint8", "setUInt8")(0)
        else:
            _GXCommon.set_object_count(encryption_key.Length, bb)
            bb.set(encryption_key)
        return client.method(self, 8, bb, DataType.ARRAY)

    transferKey = _deprecated_method(transfer_key, "transferKey", "transfer_key")

    def transfer_security_information(self, client, command):
        """Build a version 2 M-Bus SITP transfer request."""
        if self.version < 2 or not isinstance(command, (bytes, bytearray)):
            raise ValueError("Invalid M-Bus version or command.")
        return client.method(self, 9, command, DataType.OCTET_STRING)

    def invocations_reset(self, client, selection):
        """Reset all (0), successful (1), failed (2) or pending (3) invocations."""
        if self.version < 2 or selection not in (0, 1, 2, 3):
            raise ValueError("Invalid M-Bus version or selection.")
        return client.method(self, 10, selection, DataType.INT8)


    @_canonical_api("getValues", "get_values", "instance", {}, "method")
    def get_values(self):
        """Return native COSEM attribute values in protocol index order."""
        if self.version == 0:
            return [
                self.logical_name,
                self.m_bus_port_reference,
                self.capture_definition,
                self.capture_period,
                self.primary_address,
                self.identification_number,
                self.manufacturer_id,
                self.data_header_version,
                self.device_type,
                self.access_number,
                self.status,
                self.alarm,
            ]
        return [
            self.logical_name,
            self.m_bus_port_reference,
            self.capture_definition,
            self.capture_period,
            self.primary_address,
            self.identification_number,
            self.manufacturer_id,
            self.data_header_version,
            self.device_type,
            self.access_number,
            self.status,
            self.alarm,
            self.configuration,
            self.encryption_key_status,
        ] + ([
            self.configuration_extension,
            self.invocation_status,
        ] if self.version >= 2 else [])

    getValues = _deprecated_method(get_values, "getValues", "get_values")

    # Returns collection of attributes to read.  If attribute is static
    #      and
    # already read or device is returned HW error it is not returned.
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
        #  MBusPortReference
        if all_ or self.can_read(2):
            attributes.append(2)
        #  CaptureDefinition
        if all_ or self.can_read(3):
            attributes.append(3)
        #  CapturePeriod
        if all_ or self.can_read(4):
            attributes.append(4)
        #  PrimaryAddress
        if all_ or self.can_read(5):
            attributes.append(5)
        #  IdentificationNumber
        if all_ or self.can_read(6):
            attributes.append(6)
        #  ManufacturerID
        if all_ or self.can_read(7):
            attributes.append(7)
        #  Version
        if all_ or self.can_read(8):
            attributes.append(8)
        #  DeviceType
        if all_ or self.can_read(9):
            attributes.append(9)
        #  AccessNumber
        if all_ or self.can_read(10):
            attributes.append(10)
        #  Status
        if all_ or self.can_read(11):
            attributes.append(11)
        #  Alarm
        if all_ or self.can_read(12):
            attributes.append(12)
        if self.version != 0:
            #  Alarm
            if all_ or self.can_read(13):
                attributes.append(13)
            #  Alarm
            if all_ or self.can_read(14):
                attributes.append(14)
        if self.version >= 2:
            attributes.extend(i for i in range(15, 17) if all_ or self.can_read(i))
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
        if self.version >= 2:
            return 16
        if self.version != 0:
            return 14
        return 12

    getAttributeCount = _deprecated_method(
        get_attribute_count, "getAttributeCount", "get_attribute_count"
    )

    #
    # Returns amount of methods.
    #
    @_canonical_api("getMethodCount", "get_method_count", "instance", {}, "method")
    def get_method_count(self):
        """Return the number of methods supported by this object version."""
        if self.version >= 2:
            return 10
        return 8

    getMethodCount = _deprecated_method(
        get_method_count, "getMethodCount", "get_method_count"
    )

    @_canonical_api("getNames", "get_names", "instance", {}, "method")
    def get_names(self):
        """Return display labels in COSEM attribute-index order."""
        return (
            _GXLocalizer.gettext("Logical name"),
            _GXLocalizer.gettext("MBus port reference"),
            _GXLocalizer.gettext("Capture definition"),
            _GXLocalizer.gettext("Capture period"),
            _GXLocalizer.gettext("Primary address"),
            _GXLocalizer.gettext("Identification number"),
            _GXLocalizer.gettext("Manufacturer id"),
            _GXLocalizer.gettext("Version"),
            _GXLocalizer.gettext("Device type"),
            _GXLocalizer.gettext("Access number"),
            _GXLocalizer.gettext("Status"),
            _GXLocalizer.gettext("Alarm"),
        ) + ((_GXLocalizer.gettext("Configuration"), _GXLocalizer.gettext("Encryption key status")) if self.version else ()) + ((_GXLocalizer.gettext("Configuration extension"), _GXLocalizer.gettext("Invocation status")) if self.version >= 2 else ())

    getNames = _deprecated_method(get_names, "getNames", "get_names")

    @_canonical_api("getMethodNames", "get_method_names", "instance", {}, "method")
    def get_method_names(self):
        """Return display labels in COSEM method-index order."""
        return (
            _GXLocalizer.gettext("Slave install"),
            _GXLocalizer.gettext("Slave deinstall"),
            _GXLocalizer.gettext("Capture"),
            _GXLocalizer.gettext("Reset alarm"),
            _GXLocalizer.gettext("Synchronize clock"),
            _GXLocalizer.gettext("Data send"),
            _GXLocalizer.gettext("Set encryption key"),
            _GXLocalizer.gettext("Transfer key"),
        ) + ((
            _GXLocalizer.gettext("Transfer security information"),
            _GXLocalizer.gettext("Invocations reset"),
        ) if self.version >= 2 else ())

    getMethodNames = _deprecated_method(
        get_method_names, "getMethodNames", "get_method_names"
    )

    @_canonical_api("getDataType", "get_data_type", "instance", {}, "method")
    def get_data_type(self, index):
        """Return the DLMS wire type of the requested attribute or value."""
        if self.version >= 2:
            if index == 15:
                return DataType.UINT8
            if index == 16:
                return DataType.ARRAY
        if index == 1:
            ret = DataType.OCTET_STRING
        elif index == 2:
            ret = DataType.OCTET_STRING
        elif index == 3:
            ret = DataType.ARRAY
        elif index == 4:
            ret = DataType.UINT32
        elif index == 5:
            ret = DataType.UINT8
        elif index == 6:
            ret = DataType.UINT32
        elif index == 7:
            ret = DataType.UINT16
        elif index == 8:
            ret = DataType.UINT8
        elif index == 9:
            ret = DataType.UINT8
        elif index == 10:
            ret = DataType.UINT8
        elif index == 11:
            ret = DataType.UINT8
        elif index == 12:
            ret = DataType.UINT8
        elif index == 13:
            ret = DataType.UINT16
        elif index == 14:
            ret = DataType.ENUM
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
            if e.index == 15:
                return self.configuration_extension
            if e.index == 16:
                return self.invocation_status
        if e.index == 1:
            ret = _GXCommon.logical_name_to_bytes(self.logical_name)
        elif e.index == 2:
            ret = _GXCommon.logical_name_to_bytes(self.m_bus_port_reference)
        elif e.index == 3:
            buff = GXByteBuffer()
            _api_value(buff, "set_uint8", "setUInt8")(DataType.ARRAY)
            _GXCommon.set_object_count(len(self.capture_definition), buff)
            for k, v in self.capture_definition:
                _api_value(buff, "set_uint8", "setUInt8")(DataType.STRUCTURE)
                _api_value(buff, "set_uint8", "setUInt8")(2)
                _GXCommon.set_data(settings, buff, DataType.UINT8, k)
                if not v:
                    _GXCommon.set_data(settings, buff, DataType.OCTET_STRING, None)
                else:
                    _GXCommon.set_data(
                        settings, buff, DataType.OCTET_STRING, v.encode()
                    )
            ret = buff
        elif e.index == 4:
            ret = self.capture_period
        elif e.index == 5:
            ret = self.primary_address
        elif e.index == 6:
            ret = self.identification_number
        elif e.index == 7:
            ret = self.manufacturer_id
        elif e.index == 8:
            ret = self.data_header_version
        elif e.index == 9:
            ret = self.device_type
        elif e.index == 10:
            ret = self.access_number
        elif e.index == 11:
            ret = self.status
        elif e.index == 12:
            ret = self.alarm
        elif e.index == 13:
            ret = self.configuration
        elif e.index == 14:
            ret = self.encryption_key_status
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
            if e.index == 15:
                self.configuration_extension = int(e.value)
                return
            if e.index == 16:
                self.invocation_status = GXArray()
                self.invocation_status.extend(e.value or [])
                return
        if e.index == 1:
            self.logical_name = _GXCommon.to_logical_name(e.value)
        elif e.index == 2:
            self.m_bus_port_reference = _GXCommon.to_logical_name(e.value)
        elif e.index == 3:
            self.capture_definition = []
            if e.value:
                for it in e.value:
                    self.capture_definition.append(
                        (
                            _GXCommon.change_type(
                                settings, it[0], DataType.OCTET_STRING
                            ),
                            _GXCommon.change_type(
                                settings, it[1], DataType.OCTET_STRING
                            ),
                        )
                    )
        elif e.index == 4:
            self.capture_period = e.value
        elif e.index == 5:
            self.primary_address = e.value
        elif e.index == 6:
            self.identification_number = e.value
        elif e.index == 7:
            self.manufacturer_id = e.value
        elif e.index == 8:
            self.data_header_version = e.value
        elif e.index == 9:
            self.device_type = e.value
        elif e.index == 10:
            self.access_number = e.value
        elif e.index == 11:
            self.status = e.value
        elif e.index == 12:
            self.alarm = e.value
        elif e.index == 13:
            self.configuration = e.value
        elif e.index == 14:
            self.encryption_key_status = e.value
        else:
            e.error = ErrorCode.READ_WRITE_DENIED

    setValue = _deprecated_method(set_value, "setValue", "set_value")

    def load(self, reader):
        """Restore COSEM attributes from the supplied Gurux XML reader."""
        self.m_bus_port_reference = _api_value(
            reader, "read_element_content_as_string", "readElementContentAsString"
        )("MBusPortReference")
        self.capture_definition = []
        if _api_value(reader, "is_start_element", "isStartElement")(
            "CaptureDefinition", True
        ):
            while _api_value(reader, "is_start_element", "isStartElement")(
                "Item", True
            ):
                d = _api_value(
                    reader,
                    "read_element_content_as_string",
                    "readElementContentAsString",
                )("Data")
                v = _api_value(
                    reader,
                    "read_element_content_as_string",
                    "readElementContentAsString",
                )("Value")
                self.capture_definition.append((d, v))
            _api_value(reader, "read_end_element", "readEndElement")(
                "CaptureDefinition"
            )
        self.capture_period = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("CapturePeriod")
        self.primary_address = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("PrimaryAddress")
        self.identification_number = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("IdentificationNumber")
        self.manufacturer_id = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("ManufacturerID")
        self.data_header_version = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("DataHeaderVersion")
        self.device_type = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("DeviceType")
        self.access_number = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("AccessNumber")
        self.status = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("Status")
        self.alarm = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("Alarm")
        if self.version != 0:
            self.configuration = _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )("Configuration")
            self.encryption_key_status = MBusEncryptionKeyStatus(
                _api_value(
                    reader, "read_element_content_as_int", "readElementContentAsInt"
                )("EncryptionKeyStatus")
            )

    def save(self, writer):
        """Write the current COSEM attributes to the supplied Gurux XML writer."""
        _api_value(writer, "write_element_string", "writeElementString")(
            "MBusPortReference", self.m_bus_port_reference
        )
        _api_value(writer, "write_start_element", "writeStartElement")(
            "CaptureDefinition"
        )
        if self.capture_definition:
            for k, v in self.capture_definition:
                _api_value(writer, "write_start_element", "writeStartElement")("Item")
                _api_value(writer, "write_element_string", "writeElementString")(
                    "Data", k
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "Value", v
                )
                _api_value(writer, "write_end_element", "writeEndElement")()
        _api_value(writer, "write_end_element", "writeEndElement")()
        _api_value(writer, "write_element_string", "writeElementString")(
            "CapturePeriod", self.capture_period
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "PrimaryAddress", self.primary_address
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "IdentificationNumber", self.identification_number
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "ManufacturerID", self.manufacturer_id
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "DataHeaderVersion", self.data_header_version
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "DeviceType", self.device_type
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "AccessNumber", self.access_number
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "Status", self.status
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "Alarm", self.alarm
        )
        if self.version != 0:
            _api_value(writer, "write_element_string", "writeElementString")(
                "Configuration", self.configuration
            )
            _api_value(writer, "write_element_string", "writeElementString")(
                "EncryptionKeyStatus", self.encryption_key_status
            )

    access_number, accessNumber = _migrated_attribute("accessNumber", "access_number")
    capture_definition, captureDefinition = _migrated_attribute(
        "captureDefinition", "capture_definition"
    )
    capture_period, capturePeriod = _migrated_attribute(
        "capturePeriod", "capture_period"
    )
    data_header_version, dataHeaderVersion = _migrated_attribute(
        "dataHeaderVersion", "data_header_version"
    )
    device_type, deviceType = _migrated_attribute("deviceType", "device_type")
    encryption_key_status, encryptionKeyStatus = _migrated_attribute(
        "encryptionKeyStatus", "encryption_key_status"
    )
    identification_number, identificationNumber = _migrated_attribute(
        "identificationNumber", "identification_number"
    )
    logical_name, logicalName = _migrated_attribute("logicalName", "logical_name")
    m_bus_port_reference, mBusPortReference = _migrated_attribute(
        "mBusPortReference", "m_bus_port_reference"
    )
    manufacturer_id, manufacturerID = _migrated_attribute(
        "manufacturerID", "manufacturer_id"
    )
    primary_address, primaryAddress = _migrated_attribute(
        "primaryAddress", "primary_address"
    )
