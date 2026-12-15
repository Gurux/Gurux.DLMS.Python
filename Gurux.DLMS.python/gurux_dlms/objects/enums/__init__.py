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
"""Public enumeration values used by COSEM object attributes."""

import sys as _sys

from .AccountCreditStatus import AccountCreditStatus
from .AccountStatus import AccountStatus
from .AddressConfigMode import AddressConfigMode
from .AddressState import AddressState
from .ApplicationContextName import ApplicationContextName
from .AssociationStatus import AssociationStatus
from .AutoAnswerMode import AutoAnswerMode
from .AutoAnswerStatus import AutoAnswerStatus
from .AutoConnectMode import AutoConnectMode
from .BaudRate import BaudRate
from .CertificateEntity import CertificateEntity
from .CertificateIdentificationType import CertificateIdentificationType
from .CertificateType import CertificateType
from .ChargeType import ChargeType
from .ClockBase import ClockBase
from .ControlMode import ControlMode
from .ControlState import ControlState
from .CreditCollectionConfiguration import CreditCollectionConfiguration
from .CreditConfiguration import CreditConfiguration
from .CreditStatus import CreditStatus
from .CreditType import CreditType
from .Currency import Currency
from .GlobalKeyType import GlobalKeyType
from .GsmCircuitSwitchStatus import GsmCircuitSwitchStatus
from .GsmPacketSwitchStatus import GsmPacketSwitchStatus
from .GsmStatus import GsmStatus
from .IecTwistedPairSetupMode import IecTwistedPairSetupMode
from .ImageTransferredBlocksStatus import ImageTransferredBlocksStatus
from .ImageTransferStatus import ImageTransferStatus
from .Ip4SetupIpOptionType import Ip4SetupIpOptionType
from .LocalPortResponseTime import LocalPortResponseTime
from .MessageType import MessageType
from .OpticalProtocolMode import OpticalProtocolMode
from .PaymentMode import PaymentMode
from .PppAuthenticationType import PppAuthenticationType
from .PppSetupIPCPOptionType import PppSetupIPCPOptionType
from .PppSetupLcpOptionType import PppSetupLcpOptionType
from .ScriptActionType import ScriptActionType
from .SecurityPolicy import SecurityPolicy
from .SecurityPolicy0 import SecurityPolicy0
from .SecuritySuite import SecuritySuite
from .ServiceType import ServiceType
from .SingleActionScheduleType import SingleActionScheduleType
from .SortMethod import SortMethod
from .TokenDelivery import TokenDelivery
from .TokenStatusCode import TokenStatusCode
from .MBusEncryptionKeyStatus import MBusEncryptionKeyStatus
from .Weekdays import Weekdays
from .MacState import MacState
from .ChargeConfiguration import ChargeConfiguration
from .NtpAuthenticationMethod import NtpAuthenticationMethod
from .Modulation import Modulation
from .GainResolution import GainResolution
from .DeviceType import DeviceType
from .PushOperationMethod import PushOperationMethod
from .ProtectionType import ProtectionType
from .DataProtectionIdentifiedKeyType import DataProtectionIdentifiedKeyType
from .DataProtectionWrappedKeyType import DataProtectionWrappedKeyType
from .LteCoverageEnhancement import LteCoverageEnhancement

from .capture_method import CaptureMethod
from .delta_electrical_phase import DeltaElectricalPhase
from .hsplc_encryption_mode import HsplcEncryptionMode
from .hsplc_ip_header_compression import HsplcIpHeaderCompression
from .hybrid_plc_media_type import HybridPlcMediaType
from .initiator_electrical_phase import InitiatorElectricalPhase
from .iso_iec14908_module_state import IsoIec14908ModuleState
from .iso_iec14908_signal_quality import IsoIec14908SignalQuality
from .lo_ra_wan_class import LoRaWanClass
from .lo_ra_wan_multicast_class import LoRaWanMulticastClass
from .lo_ra_wan_region import LoRaWanRegion
from .lo_ra_wan_state import LoRaWanState
from .m_bus_data_header_type import MBusDataHeaderType
from .m_bus_device_type import MBusDeviceType
from .m_bus_link_status import MBusLinkStatus
from .m_bus_port_communication_state import MBusPortCommunicationState
from .measurement_trigger_origin import MeasurementTriggerOrigin
from .repeater import Repeater
from .required_protection import RequiredProtection
from .rpl_mode_of_operation import RplModeOfOperation
from .schc_compression_action import SchcCompressionAction
from .schc_direction import SchcDirection
from .schc_field_id import SchcFieldId
from .schc_matching_operator import SchcMatchingOperator
from .schc_rcs_algorithm import SchcRcsAlgorithm
from .schc_reliability_mode import SchcReliabilityMode
from .schc_rule_id_scheme import SchcRuleIdScheme
from .sensor_output_type import SensorOutputType
from .sensor_sealing_method import SensorSealingMethod
from .transport_mode import TransportMode
from .wi_sun_channel_function import WiSunChannelFunction
from .wi_sun_join_state import WiSunJoinState
from .wi_sun_neighbour_type import WiSunNeighbourType
from .wi_sun_routing_method import WiSunRoutingMethod
from .default_tariff_band import DefaultTariffBand
from .weekly_activation import WeeklyActivation

# Preserve the conventional public module spelling on case-sensitive systems.

_sys.modules[__name__ + ".Repeater"] = _sys.modules[__name__ + ".repeater"]
