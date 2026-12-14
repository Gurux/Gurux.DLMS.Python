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
"""Convert COSEM class IDs, values, OBIS metadata and certificate identifiers."""

from ._api_migration import _api_slot, _api_value, _canonical_api, _deprecated_method


from .internal._GXLocalizer import _GXLocalizer

from pkgutil import get_data

from .enums import Standard, ObjectType, DataType
from .GXStandardObisCodeCollection import GXStandardObisCodeCollection
from .GXStandardObisCode import GXStandardObisCode
from .internal._GXCommon import _GXCommon
from .GXEnum import GXEnum
from .GXInt8 import GXInt8
from .GXInt16 import GXInt16
from .GXInt32 import GXInt32
from .GXInt64 import GXInt64
from .GXUInt8 import GXUInt8
from .GXUInt16 import GXUInt16
from .GXUInt32 import GXUInt32
from .GXUInt64 import GXUInt64
from .GXDate import GXDate
from .GXDateTime import GXDateTime
from .GXTime import GXTime
from .GXByteBuffer import GXByteBuffer
from .manufacturersettings.GXObisCode import GXObisCode
from .objects.enums.CertificateType import CertificateType


###Python 2 requires this
# pylint: disable=bad-option-value,old-style-class
class GXDLMSConverter:
    """Convert protocol values and describe COSEM interface classes."""

    #
    # Constructor.
    #
    # value: Used standard.
    #
    def __init__(self, value=Standard.DLMS):
        self.standard = value
        # Collection of standard OBIS codes.
        self.codes = GXStandardObisCodeCollection()

    #
    # Get OBIS code description.
    #
    # @param logicalName
    # Logical name (OBIS code).
    # @param type
    # Object type.
    # @param description
    # Description filter.
    # Array of descriptions that match given OBIS code.
    #
    @_canonical_api(
        "getDescription",
        "get_description",
        "instance",
        {"logicalName": "logical_name"},
        "method",
    )
    def get_description(self, logical_name, type_=ObjectType.NONE, description=None):
        """Get OBIS code description. Logical name (OBIS code). Object type. Description filter. Array of descriptions that match given OBIS code."""
        if not self.codes:
            self.__readStandardObisInfo(self.standard, self.codes)
        list_ = []
        all_ = not logical_name
        for it in self.codes.find(logical_name, type_):
            if description and not it.description.lower().contains(description.lower()):
                continue
            if all_:
                list_.append(
                    "A="
                    + it.getOBIS()[0]
                    + ", B="
                    + it.getOBIS()[1]
                    + ", C="
                    + it.getOBIS()[2]
                    + ", D="
                    + it.getOBIS()[3]
                    + ", E="
                    + it.getOBIS()[4]
                    + ", F="
                    + it.getOBIS()[5]
                    + "\r\n"
                    + it.description
                )
            else:
                list_.append(it.description)
        return list_

    getDescription = _deprecated_method(
        get_description, "getDescription", "get_description"
    )

    # pylint: disable=too-many-boolean-expressions
    @classmethod
    def __updateOBISCodeInfo(cls, codes, it, standard):
        """Apply matching OBIS descriptions and data-type information to an object."""
        ln = _api_value(it, "logical_name", "logicalName")
        list_ = codes.find(ln, _api_value(it, "object_type", "objectType"))
        code_ = list_[0]
        if code_:
            if not it.description:
                it.description = code_.description
            # Update data type from DLMS standard.
            if standard != Standard.DLMS:
                d = list_[len(list_) - 1]
                _api_slot(code_, "data_type", "dataType").value = _api_value(
                    d, "data_type", "dataType"
                )
            if not _api_value(code_, "ui_data_type", "uiDataType"):
                if "10" in _api_value(code_, "data_type", "dataType"):
                    _api_slot(code_, "ui_data_type", "uiDataType").value = "10"
                elif "25" in _api_value(
                    code_, "data_type", "dataType"
                ) or "26" in _api_value(code_, "data_type", "dataType"):
                    _api_slot(code_, "ui_data_type", "uiDataType").value = "25"
                elif "9" in _api_value(code_, "data_type", "dataType"):
                    if (
                        GXStandardObisCodeCollection.equals_mask2(
                            "0.0-64.96.7.10-14.255", ln
                        )
                        or GXStandardObisCodeCollection.equals_mask2(
                            "0.0-64.0.1.5.0-99,255", ln
                        )
                        or GXStandardObisCodeCollection.equals_mask2(
                            "0.0-64.0.1.2.0-99,255", ln
                        )
                        or GXStandardObisCodeCollection.equals_mask2(
                            "1.0-64.0.1.2.0-99,255", ln
                        )
                        or GXStandardObisCodeCollection.equals_mask2(
                            "1.0-64.0.1.5.0-99,255", ln
                        )
                        or GXStandardObisCodeCollection.equals_mask2(
                            "1.0-64.0.9.0.255", ln
                        )
                        or GXStandardObisCodeCollection.equals_mask2(
                            "1.0-64.0.9.6.255", ln
                        )
                        or GXStandardObisCodeCollection.equals_mask2(
                            "1.0-64.0.9.7.255", ln
                        )
                        or GXStandardObisCodeCollection.equals_mask2(
                            "1.0-64.0.9.13.255", ln
                        )
                        or GXStandardObisCodeCollection.equals_mask2(
                            "1.0-64.0.9.14.255", ln
                        )
                        or GXStandardObisCodeCollection.equals_mask2(
                            "1.0-64.0.9.15.255", ln
                        )
                    ):
                        _api_slot(code_, "ui_data_type", "uiDataType").value = "25"
                    # Local time
                    elif GXStandardObisCodeCollection.equals_mask2(
                        "1.0-64.0.9.1.255", ln
                    ):
                        _api_slot(code_, "ui_data_type", "uiDataType").value = "27"
                    # Local date
                    elif GXStandardObisCodeCollection.equals_mask2(
                        "1.0-64.0.9.2.255", ln
                    ):
                        _api_slot(code_, "ui_data_type", "uiDataType").value = "26"
                    # Active firmware identifier
                    elif GXStandardObisCodeCollection.equals_mask2("1.0.0.2.0.255", ln):
                        _api_slot(code_, "ui_data_type", "uiDataType").value = "10"
                # Unix time
                elif _api_value(
                    it, "object_type", "objectType"
                ) == ObjectType.DATA and GXStandardObisCodeCollection.equals_mask2(
                    "0.0.1.1.0.255", _api_value(it, "logical_name", "logicalName")
                ):
                    _api_slot(code_, "ui_data_type", "uiDataType").value = "25"

            if (
                not _api_value(code_, "data_type", "dataType") == "*"
                and not _api_value(code_, "data_type", "dataType") == ""
                and "," not in _api_value(code_, "data_type", "dataType")
            ):
                tp = int(_api_value(code_, "data_type", "dataType"))
                if _api_value(it, "object_type", "objectType") in (
                    ObjectType.DATA,
                    ObjectType.REGISTER,
                    ObjectType.REGISTER_ACTIVATION,
                    ObjectType.EXTENDED_REGISTER,
                ):
                    _api_value(it, "set_data_type", "setDataType")(2, tp)
            if _api_value(code_, "ui_data_type", "uiDataType"):
                tp = int(_api_value(code_, "ui_data_type", "uiDataType"))
                if _api_value(it, "object_type", "objectType") in (
                    ObjectType.DATA,
                    ObjectType.REGISTER,
                    ObjectType.REGISTER_ACTIVATION,
                    ObjectType.EXTENDED_REGISTER,
                ):
                    _api_value(it, "set_ui_data_type", "setUIDataType")(2, tp)
        else:
            print(
                "Unknown OBIS Code: "
                + _api_value(it, "logical_name", "logicalName")
                + " Type: "
                + _api_value(it, "object_type", "objectType")
            )

    @_canonical_api(
        "updateOBISCodeInformation",
        "update_obis_code_information",
        "instance",
        {},
        "method",
    )
    def update_obis_code_information(self, objects):
        """Execute the update obiscode information operation using the supplied protocol state."""
        if not self.codes:
            self.__readStandardObisInfo(self.standard, self.codes)
        if isinstance(objects, list):
            for it in objects:
                self.__updateOBISCodeInfo(self.codes, it, self.standard)
        else:
            self.__updateOBISCodeInfo(self.codes, objects, self.standard)

    updateOBISCodeInformation = _deprecated_method(
        update_obis_code_information,
        "updateOBISCodeInformation",
        "update_obis_code_information",
    )

    @classmethod
    def __load(cls, name):
        return get_data(__package__, name).decode("utf-8")

    @classmethod
    def __getObjects(cls, standard):
        """Load the OBIS definitions belonging to the selected standard."""
        codes = []
        str_ = ""
        if standard == Standard.ITALY:
            str_ = cls.__load("Italy.txt")
        elif standard == Standard.INDIA:
            str_ = cls.__load("India.txt")
        elif standard == Standard.SAUDI_ARABIA:
            str_ = cls.__load("SaudiArabia.txt")
        elif standard == Standard.SPAIN:
            str_ = cls.__load("Spain.txt")
        if not str_:
            return None
        str_ = str_.replace("\n", "\r")
        rows = str_.split("\r")
        for it in rows:
            if it and not it.startswith("#"):
                items = it.split(";")
                if len(items) > 1:
                    ot = int(items[0])
                    ln = _GXCommon.to_logical_name(
                        _GXCommon.logical_name_to_bytes(items[1])
                    )
                    version = int(items[2])
                    desc = items[3]
                    code_ = GXObisCode(ln, ot, 0, desc)
                    code_.version = version
                    if len(items) > 4:
                        _api_slot(code_, "ui_data_type", "uiDataType").value = items[4]
                    codes.append(code_)
        return codes

    @classmethod
    def __readStandardObisInfo(cls, standard, codes):
        """Populate the OBIS collection using packaged standard definitions."""
        if standard != Standard.DLMS:
            for it in GXDLMSConverter.__getObjects(standard):
                tmp = GXStandardObisCode(
                    _api_value(it, "logical_name", "logicalName").split(".")
                )
                tmp.interfaces = str(_api_value(it, "object_type", "objectType"))
                tmp.description = it.description
                _api_slot(tmp, "ui_data_type", "uiDataType").value = _api_value(
                    it, "ui_data_type", "uiDataType"
                )
                codes.append(tmp)

        str_ = cls.__load("OBISCodes.txt")
        str_ = str_.replace("\n", "\r")
        rows = str_.split("\r")
        for it in rows:
            if it and not it.startswith("#"):
                items = it.split(";")
                obis = items[0].split(".")
                try:
                    code_ = GXStandardObisCode(
                        obis,
                        str(items[3])
                        + "; "
                        + str(items[4])
                        + "; "
                        + str(items[5])
                        + "; "
                        + str(items[6])
                        + "; "
                        + str(items[7]),
                        str(items[1]),
                        str(items[2]),
                    )
                    codes.append(code_)
                except UnicodeEncodeError:
                    pass

    @classmethod
    @_canonical_api("changeType", "change_type", "class", {}, "method")
    def change_type(cls, value, type_):
        """Execute the change type operation using the supplied protocol state."""
        if _GXCommon.get_dlms_data_type(value) == type_:
            return value
        if type_ == DataType.ARRAY:
            raise ValueError(_GXLocalizer.gettext("Can't change array types."))
        if type_ == DataType.BCD:
            ret = int(value)
        elif type_ == DataType.BOOLEAN:
            ret = bool(int(value))
        elif type_ == DataType.COMPACT_ARRAY:
            raise ValueError(_GXLocalizer.gettext("Can't change compact array types."))
        elif type_ == DataType.DATE:
            ret = GXDate(value)
        elif type_ == DataType.DATETIME:
            ret = GXDateTime(value)
        elif type_ == DataType.ENUM:
            ret = GXEnum(value)
        elif type_ == DataType.FLOAT32:
            ret = float(value)
        elif type_ == DataType.FLOAT64:
            ret = float(value)
        elif type_ == DataType.INT16:
            ret = GXInt16(value)
        elif type_ == DataType.INT32:
            ret = GXInt32(value)
        elif type_ == DataType.INT64:
            ret = GXInt64(value)
        elif type_ == DataType.INT8:
            ret = GXInt8(value)
        elif type_ == DataType.NONE:
            ret = None
        elif type_ == DataType.OCTET_STRING:
            if isinstance(value, str):
                ret = GXByteBuffer.hex_to_bytes(str(value))
            else:
                raise ValueError(
                    _GXLocalizer.gettext("Can't change octect string type.")
                )
        elif type_ == DataType.STRING:
            ret = str(value)
        elif type_ == DataType.BITSTRING:
            ret = str(value)
        elif type_ == DataType.STRING_UTF8:
            ret = str(value)
        elif type_ == DataType.STRUCTURE:
            raise ValueError(_GXLocalizer.gettext("Can't change structure types."))
        elif type_ == DataType.TIME:
            ret = GXTime(value)
        elif type_ == DataType.UINT16:
            ret = GXUInt16(value)
        elif type_ == DataType.UINT32:
            ret = GXUInt32(value)
        elif type_ == DataType.UINT64:
            ret = GXUInt64(value)
        elif type_ == DataType.UINT8:
            ret = GXUInt8(value)
        else:
            raise ValueError(_GXLocalizer.gettext("Invalid data type."))
        return ret

    changeType = _deprecated_method(change_type, "changeType", "change_type")

    @classmethod
    @_canonical_api(
        "objectTypeToString", "object_type_to_string", "class", {}, "method"
    )
    def object_type_to_string(cls, ot):
        """Return the XML type name for a numeric COSEM class identifier."""
        from .objects._cosem_registry import object_type_to_string

        name = object_type_to_string(ot)
        if name is not None:
            return name
        if ot == ObjectType.ACTION_SCHEDULE:
            ret = "ActionSchedule"
        elif ot == ObjectType.ACTIVITY_CALENDAR:
            ret = "ActivityCalendar"
        elif ot == ObjectType.ASSOCIATION_LOGICAL_NAME:
            ret = "AssociationLogicalName"
        elif ot == ObjectType.ASSOCIATION_SHORT_NAME:
            ret = "AssociationShortName"
        elif ot == ObjectType.AUTO_ANSWER:
            ret = "AutoAnswer"
        elif ot == ObjectType.AUTO_CONNECT:
            ret = "AutoConnect"
        elif ot == ObjectType.CLOCK:
            ret = "Clock"
        elif ot == ObjectType.DATA:
            ret = "Data"
        elif ot == ObjectType.DEMAND_REGISTER:
            ret = "DemandRegister"
        elif ot == ObjectType.MAC_ADDRESS_SETUP:
            ret = "MacAddressSetup"
        elif ot == ObjectType.EXTENDED_REGISTER:
            ret = "ExtendedRegister"
        elif ot == ObjectType.GPRS_SETUP:
            ret = "GprsSetup"
        elif ot == ObjectType.SECURITY_SETUP:
            ret = "SecuritySetup"
        elif ot == ObjectType.IEC_HDLC_SETUP:
            ret = "IecHdlcSetup"
        elif ot == ObjectType.IEC_LOCAL_PORT_SETUP:
            ret = "IecLocalPortSetup"
        elif ot == ObjectType.IEC_TWISTED_PAIR_SETUP:
            ret = "IEC_TWISTED_PAIR_SETUP"
        elif ot == ObjectType.IP4_SETUP:
            ret = "Ip4Setup"
        elif ot == ObjectType.MBUS_SLAVE_PORT_SETUP:
            ret = "MBusSlavePortSetup"
        elif ot == ObjectType.IMAGE_TRANSFER:
            ret = "ImageTransfer"
        elif ot == ObjectType.DISCONNECT_CONTROL:
            ret = "DisconnectControl"
        elif ot == ObjectType.LIMITER:
            ret = "Limiter"
        elif ot == ObjectType.MBUS_CLIENT:
            ret = "MBusClient"
        elif ot == ObjectType.MODEM_CONFIGURATION:
            ret = "ModemConfiguration"
        elif ot == ObjectType.PPP_SETUP:
            ret = "PppSetup"
        elif ot == ObjectType.PROFILE_GENERIC:
            ret = "ProfileGeneric"
        elif ot == ObjectType.REGISTER:
            ret = "Register"
        elif ot == ObjectType.REGISTER_ACTIVATION:
            ret = "RegisterActivation"
        elif ot == ObjectType.REGISTER_MONITOR:
            ret = "RegisterMonitor"
        elif ot == ObjectType.REGISTER_TABLE:
            ret = "RegisterTable"
        elif ot == ObjectType.DATA_PROTECTION:
            ret = "DataProtection"
        elif ot == ObjectType.WIRELESS_MODE_Q_CHANNEL:
            ret = "WirelessModeQchannel"
        elif ot == ObjectType.ZIG_BEE_SAS_STARTUP:
            ret = "ZigBeeSasStartup"
        elif ot == ObjectType.ZIG_BEE_SAS_JOIN:
            ret = "ZigBeeSasJoin"
        elif ot == ObjectType.ZIG_BEE_SAS_APS_FRAGMENTATION:
            ret = "ZigBeeSasApsFragmentation"
        elif ot == ObjectType.ZIG_BEE_NETWORK_CONTROL:
            ret = "ZigBeeNetworkControl"
        elif ot == ObjectType.SAP_ASSIGNMENT:
            ret = "SapAssignment"
        elif ot == ObjectType.SCHEDULE:
            ret = "Schedule"
        elif ot == ObjectType.SCRIPT_TABLE:
            ret = "ScriptTable"
        elif ot == ObjectType.SMTP_SETUP:
            ret = "SmtpSetup"
        elif ot == ObjectType.SPECIAL_DAYS_TABLE:
            ret = "SpecialDaysTable"
        elif ot == ObjectType.STATUS_MAPPING:
            ret = "StatusMapping"
        elif ot == ObjectType.TCP_UDP_SETUP:
            ret = "TcpUdpSetup"
        elif ot == ObjectType.UTILITY_TABLES:
            ret = "UtilityTables"
        elif ot == ObjectType.MBUS_MASTER_PORT_SETUP:
            ret = "MBusMasterPortSetup"
        elif ot == ObjectType.PUSH_SETUP:
            ret = "PushSetup"
        elif ot == ObjectType.ACCOUNT:
            ret = "Account"
        elif ot == ObjectType.CREDIT:
            ret = "Credit"
        elif ot == ObjectType.CHARGE:
            ret = "Charge"
        elif ot == ObjectType.PARAMETER_MONITOR:
            ret = "ParameterMonitor"
        elif ot == ObjectType.TOKEN_GATEWAY:
            ret = "Token"
        elif ot == ObjectType.IEC_6205541_ATTRIBUTES:
            ret = "IEC6205541Attributes"
        elif ot == ObjectType.ARRAY_MANAGER:
            ret = "ArrayManager"
        elif ot == ObjectType.GSM_DIAGNOSTIC:
            ret = "GSMDiagnostic"
        elif ot == ObjectType.COMPACT_DATA:
            ret = "CompactData"
        elif ot == ObjectType.IP6_SETUP:
            ret = "Ip6Setup"
        elif ot == ObjectType.LLC_SSCS_SETUP:
            ret = "LlcSscsSetup"
        elif ot == ObjectType.PRIME_NB_OFDM_PLC_PHYSICAL_LAYER_COUNTERS:
            ret = "PrimeNbOfdmPlcPhysicalLayerCounters"
        elif ot == ObjectType.PRIME_NB_OFDM_PLC_MAC_SETUP:
            ret = "PrimeNbOfdmPlcMacSetup"
        elif ot == ObjectType.PRIME_NB_OFDM_PLC_MAC_FUNCTIONAL_PARAMETERS:
            ret = "PrimeNbOfdmPlcMacFunctionalParameters"
        elif ot == ObjectType.PRIME_NB_OFDM_PLC_MAC_COUNTERS:
            ret = "PrimeNbOfdmPlcMacCounters"
        elif ot == ObjectType.PRIME_NB_OFDM_PLC_MAC_NETWORK_ADMINISTRATION_DATA:
            ret = "PrimeNbOfdmPlcMacNetworkAdministrationData"
        elif ot == ObjectType.PRIME_NB_OFDM_PLC_APPLICATIONS_IDENTIFICATION:
            ret = "PrimeNbOfdmPlcApplicationsIdentification"
        elif ot == ObjectType.NTP_SETUP:
            ret = "NtpSetup"
        elif ot == ObjectType.FUNCTION_CONTROL:
            ret = "FunctionControl"
        elif ot == ObjectType.SFSK_PHY_MAC_SETUP:
            ret = "SFSKPhyMacSetUp"
        elif ot == ObjectType.SFSK_ACTIVE_INITIATOR:
            ret = "SFSKActiveInitiator"
        elif ot == ObjectType.SFSK_MAC_SYNCHRONIZATION_TIMEOUTS:
            ret = "SFSKMacSynchronizationTimeouts"
        elif ot == ObjectType.SFSK_MAC_COUNTERS:
            ret = "SFSKMacCounters"
        elif ot == ObjectType.IEC_61334_4_32_LLC_SETUP:
            ret = "Iec61334_4_32LlcSetup"
        elif ot == ObjectType.S_FSK_REPORTING_SYSTEM_LIST:
            ret = "SFSKReportingSystemList"
        elif ot == ObjectType.ARBITRATOR:
            ret = "Arbitrator"
        elif ot == ObjectType.G3_PLC_MAC_SETUP:
            ret = "G3PlcMacSetup"
        elif ot == ObjectType.G3_PLC_MAC_LAYER_COUNTERS:
            ret = "G3PlcMacLayerCounters"
        elif ot == ObjectType.G3_PLC6_LO_WPAN:
            ret = "G3Plc6LoWPan"
        elif ot == ObjectType.COMMUNICATION_PORT_PROTECTION:
            ret = "CommunicationPortProtection"
        elif ot == ObjectType.LTE_MONITORING:
            ret = "GXDLMSLteMonitoring"
        elif ot == ObjectType.COAP_SETUP:
            ret = "CoAPSetup"
        elif ot == ObjectType.COAP_DIAGNOSTIC:
            ret = "CoAPDiagnostic"
        elif ot == ObjectType.G3_PLC_HYBRID_RF_MAC_LAYER_COUNTERS:
            ret = "G3PlcHybridRfMacLayerCounters"
        elif ot == ObjectType.G3_PLC_HYBRID_RF_MAC_SETUP:
            ret = "G3PlcHybridRfMacSetup"
        elif ot == ObjectType.G3_PLC_HYBRID_6LOWPAN_ADAPTATION_LAYER_SETUP:
            ret = "G3PlcHybrid6LoWPANAdaptationLayerSetup"
        elif ot == ObjectType.TARIFF_PLAN:
            ret = "TariffPlan"
        else:
            ret = "ManufactureSpesific."
        return ret

    @classmethod
    @_canonical_api("valueOfObjectType", "value_of_object_type", "class", {}, "method")
    def value_of_object_type(cls, value):
        """Resolve an XML type name to its COSEM class identifier."""
        from .objects._cosem_registry import value_of_object_type

        object_type = value_of_object_type(value)
        if object_type is not None:
            return ObjectType(object_type)
        if value == "ActionSchedule":
            ot = ObjectType.ACTION_SCHEDULE
        elif value == "ActivityCalendar":
            ot = ObjectType.ACTIVITY_CALENDAR
        elif value == "AssociationLogicalName":
            ot = ObjectType.ASSOCIATION_LOGICAL_NAME
        elif value == "AssociationShortName":
            ot = ObjectType.ASSOCIATION_SHORT_NAME
        elif value == "AutoAnswer":
            ot = ObjectType.AUTO_ANSWER
        elif value == "AutoConnect":
            ot = ObjectType.AUTO_CONNECT
        elif value == "Clock":
            ot = ObjectType.CLOCK
        elif value == "Data":
            ot = ObjectType.DATA
        elif value == "DemandRegister":
            ot = ObjectType.DEMAND_REGISTER
        elif value == "MacAddressSetup":
            ot = ObjectType.MAC_ADDRESS_SETUP
        elif value == "ExtendedRegister":
            ot = ObjectType.EXTENDED_REGISTER
        elif value == "GprsSetup":
            ot = ObjectType.GPRS_SETUP
        elif value == "SecuritySetup":
            ot = ObjectType.SECURITY_SETUP
        elif value in ("IecHdlcSetup", "HdlcSetup"):
            ot = ObjectType.IEC_HDLC_SETUP
        elif value in (
            "IecLocalPortSetup",
            "IecOpticalPortSetup",
            "IECOpticalPortSetup",
        ):
            ot = ObjectType.IEC_LOCAL_PORT_SETUP
        elif value == "IEC_TWISTED_PAIR_SETUP":
            ot = ObjectType.IEC_TWISTED_PAIR_SETUP
        elif value == "Ip4Setup":
            ot = ObjectType.IP4_SETUP
        elif value == "MBusSlavePortSetup":
            ot = ObjectType.MBUS_SLAVE_PORT_SETUP
        elif value == "ImageTransfer":
            ot = ObjectType.IMAGE_TRANSFER
        elif value == "DisconnectControl":
            ot = ObjectType.DISCONNECT_CONTROL
        elif value == "Limiter":
            ot = ObjectType.LIMITER
        elif value == "MBusClient":
            ot = ObjectType.MBUS_CLIENT
        elif value == "ModemConfiguration":
            ot = ObjectType.MODEM_CONFIGURATION
        elif value == "PppSetup":
            ot = ObjectType.PPP_SETUP
        elif value == "ProfileGeneric":
            ot = ObjectType.PROFILE_GENERIC
        elif value == "Register":
            ot = ObjectType.REGISTER
        elif value == "RegisterActivation":
            ot = ObjectType.REGISTER_ACTIVATION
        elif value == "RegisterMonitor":
            ot = ObjectType.REGISTER_MONITOR
        elif value == "RegisterTable":
            ot = ObjectType.REGISTER_TABLE
        elif value == "DataProtection":
            ot = ObjectType.DATA_PROTECTION
        elif value == "WirelessModeQchannel":
            ot = ObjectType.WIRELESS_MODE_Q_CHANNEL
        elif value == "ZigBeeSasStartup":
            ot = ObjectType.ZIG_BEE_SAS_STARTUP
        elif value == "ZigBeeSasJoin":
            ot = ObjectType.ZIG_BEE_SAS_JOIN
        elif value == "ZigBeeSasApsFragmentation":
            ot = ObjectType.ZIG_BEE_SAS_APS_FRAGMENTATION
        elif value == "ZigBeeNetworkControl":
            ot = ObjectType.ZIG_BEE_NETWORK_CONTROL
        elif value == "SapAssignment":
            ot = ObjectType.SAP_ASSIGNMENT
        elif value == "Schedule":
            ot = ObjectType.SCHEDULE
        elif value == "ScriptTable":
            ot = ObjectType.SCRIPT_TABLE
        elif value == "SMTPSetup":
            ot = ObjectType.SMTP_SETUP
        elif value == "SpecialDaysTable":
            ot = ObjectType.SPECIAL_DAYS_TABLE
        elif value == "StatusMapping":
            ot = ObjectType.STATUS_MAPPING
        elif value == "TcpUdpSetup":
            ot = ObjectType.TCP_UDP_SETUP
        elif value == "UtilityTables":
            ot = ObjectType.UTILITY_TABLES
        elif value == "MBusMasterPortSetup":
            ot = ObjectType.MBUS_MASTER_PORT_SETUP
        elif value == "PushSetup":
            ot = ObjectType.PUSH_SETUP
        elif value == "Account":
            ot = ObjectType.ACCOUNT
        elif value == "Credit":
            ot = ObjectType.CREDIT
        elif value == "Charge":
            ot = ObjectType.CHARGE
        elif value == "ParameterMonitor":
            ot = ObjectType.PARAMETER_MONITOR
        elif value in ("Token", "TokenGateway"):
            ot = ObjectType.TOKEN_GATEWAY
        elif value == "IEC6205541Attributes":
            ot = ObjectType.IEC_6205541_ATTRIBUTES
        elif value == "ArrayManager":
            ot = ObjectType.ARRAY_MANAGER
        elif value == "GSMDiagnostic":
            ot = ObjectType.GSM_DIAGNOSTIC
        elif value == "CompactData":
            ot = ObjectType.COMPACT_DATA
        elif value == "Ip6Setup":
            ot = ObjectType.IP6_SETUP
        elif value == "LlcSscsSetup":
            ot = ObjectType.LLC_SSCS_SETUP
        elif value == "PrimeNbOfdmPlcPhysicalLayerCounters":
            ot = ObjectType.PRIME_NB_OFDM_PLC_PHYSICAL_LAYER_COUNTERS
        elif value == "PrimeNbOfdmPlcMacSetup":
            ot = ObjectType.PRIME_NB_OFDM_PLC_MAC_SETUP
        elif value == "PrimeNbOfdmPlcMacFunctionalParameters":
            ot = ObjectType.PRIME_NB_OFDM_PLC_MAC_FUNCTIONAL_PARAMETERS
        elif value == "PrimeNbOfdmPlcMacCounters":
            ot = ObjectType.PRIME_NB_OFDM_PLC_MAC_COUNTERS
        elif value == "PrimeNbOfdmPlcMacNetworkAdministrationData":
            ot = ObjectType.PRIME_NB_OFDM_PLC_MAC_NETWORK_ADMINISTRATION_DATA
        elif value == "PrimeNbOfdmPlcApplicationsIdentification":
            ot = ObjectType.PRIME_NB_OFDM_PLC_APPLICATIONS_IDENTIFICATION
        elif value == "NtpSetup":
            ot = ObjectType.NTP_SETUP
        elif value == "FunctionControl":
            ot = ObjectType.FUNCTION_CONTROL
        elif value == "SFSKPhyMacSetUp":
            ot = ObjectType.SFSK_PHY_MAC_SETUP
        elif value == "SFSKActiveInitiator":
            ot = ObjectType.SFSK_ACTIVE_INITIATOR
        elif value == "SFSKMacSynchronizationTimeouts":
            ot = ObjectType.SFSK_MAC_SYNCHRONIZATION_TIMEOUTS
        elif value == "SFSKMacCounters":
            ot = ObjectType.SFSK_MAC_COUNTERS
        elif value == "Iec61334_4_32LlcSetup":
            ot = ObjectType.IEC_61334_4_32_LLC_SETUP
        elif value == "SFSKReportingSystemList":
            ot = ObjectType.S_FSK_REPORTING_SYSTEM_LIST
        elif value == "Arbitrator":
            ot = ObjectType.ARBITRATOR
        elif value == "G3PlcMacSetup":
            ot = ObjectType.G3_PLC_MAC_SETUP
        elif value == "G3PlcMacLayerCounters":
            ot = ObjectType.G3_PLC_MAC_LAYER_COUNTERS
        elif value == "G3Plc6LoWPan":
            ot = ObjectType.G3_PLC6_LO_WPAN
        elif value == "CommunicationPortProtection":
            ot = ObjectType.COMMUNICATION_PORT_PROTECTION
        elif value == "GXDLMSLteMonitoring":
            ot = ObjectType.LTE_MONITORING
        elif value == "CoAPSetup":
            ot = ObjectType.COAP_SETUP
        elif value == "CoAPDiagnostic":
            ot = ObjectType.COAP_DIAGNOSTIC
        elif value == "G3PlcHybridRfMacLayerCounters":
            ot = ObjectType.G3_PLC_HYBRID_RF_MAC_LAYER_COUNTERS
        elif value == "G3PlcHybridRfMacSetup":
            ot = ObjectType.G3_PLC_HYBRID_RF_MAC_SETUP
        elif value == "G3PlcHybrid6LoWPANAdaptationLayerSetup":
            ot = ObjectType.G3_PLC_HYBRID_6LOWPAN_ADAPTATION_LAYER_SETUP
        elif value == "TariffPlan":
            ot = ObjectType.TARIFF_PLAN
        else:
            ot = ObjectType.NONE
        return ot

    @classmethod
    @_canonical_api("dataTypeToString", "data_type_to_string", "class", {}, "method")
    def data_type_to_string(cls, ot):
        """Execute the data type to string operation using the supplied protocol state."""
        match ot:
            case DataType.ARRAY:
                return "Array"
            case DataType.BCD:
                return "Bcd"
            case DataType.BITSTRING:
                return "BitString"
            case DataType.BOOLEAN:
                return "Boolean"
            case DataType.COMPACT_ARRAY:
                return "CompactArray"
            case DataType.DATE:
                return "Date"
            case DataType.DATETIME:
                return "DateTime"
            case DataType.ENUM:
                return "Enum"
            case DataType.FLOAT32:
                return "Float32"
            case DataType.FLOAT64:
                return "Float64"
            case DataType.INT16:
                return "Int16"
            case DataType.INT32:
                return "Int32"
            case DataType.INT64:
                return "Int64"
            case DataType.INT8:
                return "Int8"
            case DataType.NONE:
                return "None"
            case DataType.OCTET_STRING:
                return "Octet-string"
            case DataType.STRING:
                return "String"
            case DataType.STRING_UTF8:
                return "String UTF8"
            case DataType.STRUCTURE:
                return "Structure"
            case DataType.TIME:
                return "Time"
            case DataType.UINT16:
                return "UInt16"
            case DataType.UINT32:
                return "UInt32"
            case DataType.UINT64:
                return "UInt64"
            case DataType.UINT8:
                return "UInt8"
            case _:
                raise ValueError(_GXLocalizer.gettext("Unknown DataType"))

    dataTypeToString = _deprecated_method(
        data_type_to_string, "dataTypeToString", "data_type_to_string"
    )

    # pylint: disable=import-outside-toplevel
    @classmethod
    @_canonical_api(
        "systemTitleToString",
        "system_title_to_string",
        "class",
        {"addComments": "add_comments"},
        "method",
    )
    def system_title_to_string(cls, standard, st, add_comments):
        """Convert system title to string."""
        return _GXCommon.system_title_to_string(standard, st, add_comments)

    systemTitleToString = _deprecated_method(
        system_title_to_string, "systemTitleToString", "system_title_to_string"
    )

    # pylint: disable=import-outside-toplevel
    @classmethod
    @_canonical_api(
        "keyUsageToCertificateType",
        "key_usage_to_certificate_type",
        "class",
        {},
        "method",
    )
    def key_usage_to_certificate_type(cls, value):
        """Convert key usage to certificate type."""
        from .asn.enums.KeyUsage import KeyUsage

        if value == KeyUsage.DIGITAL_SIGNATURE:
            return CertificateType.DIGITAL_SIGNATURE
        if value == KeyUsage.KEY_AGREEMENT:
            return CertificateType.KEY_AGREEMENT
        if value == KeyUsage.DIGITAL_SIGNATURE | KeyUsage.KEY_AGREEMENT:
            return CertificateType.TLS
        raise ValueError(_GXLocalizer.gettext("Unknown KeyUsage value"))

    keyUsageToCertificateType = _deprecated_method(
        key_usage_to_certificate_type,
        "keyUsageToCertificateType",
        "key_usage_to_certificate_type",
    )

    # pylint: disable=import-outside-toplevel
    @classmethod
    @_canonical_api(
        "CertificateTypeToKeyUsage",
        "certificate_type_to_key_usage",
        "class",
        {},
        "method",
    )
    def certificate_type_to_key_usage(cls, value):
        """Execute the certificate type to key usage operation using the supplied protocol state."""
        from .asn.enums.KeyUsage import KeyUsage

        if value == CertificateType.DIGITAL_SIGNATURE:
            return KeyUsage.DIGITAL_SIGNATURE
        if value == CertificateType.KEY_AGREEMENT:
            return KeyUsage.KEY_AGREEMENT
        if value == CertificateType.TLS:
            return KeyUsage.DIGITAL_SIGNATURE | KeyUsage.KEY_AGREEMENT
        raise ValueError(_GXLocalizer.gettext("Unknown CertificateType value"))

    CertificateTypeToKeyUsage = _deprecated_method(
        certificate_type_to_key_usage,
        "CertificateTypeToKeyUsage",
        "certificate_type_to_key_usage",
    )

    @classmethod
    def objectTypeToString(cls, ot):
        """Deprecated: use object_type_to_string with the same class ID."""
        import warnings

        warnings.warn(
            "Use object_type_to_string instead.", DeprecationWarning, stacklevel=2
        )
        return cls.object_type_to_string(ot)

    objectTypeToString.__func__.__deprecated__ = (
        "objectTypeToString is obsolete; use object_type_to_string instead."
    )

    @classmethod
    def valueOfObjectType(cls, value):
        """Deprecated: use value_of_object_type with the same XML name."""
        import warnings

        warnings.warn(
            "Use value_of_object_type instead.", DeprecationWarning, stacklevel=2
        )
        return cls.value_of_object_type(value)

    valueOfObjectType.__func__.__deprecated__ = (
        "valueOfObjectType is obsolete; use value_of_object_type instead."
    )
