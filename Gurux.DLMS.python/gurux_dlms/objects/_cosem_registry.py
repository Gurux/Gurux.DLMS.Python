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
"""Lazy registrations for additional COSEM objects and their XML names."""

from .._api_migration import _api_slot

from importlib import import_module

_OBJECTS = {
    68: ("gxdlms_arbitrator", "GXDLMSArbitrator", "Arbitrator"),
    170: ("gxdlms_attestation", "GXDLMSAttestation", "Attestation"),
    153: ("gxdlms_co_ap_diagnostic", "GXDLMSCoAPDiagnostic", "CoAPDiagnostic"),
    152: ("gxdlms_co_ap_setup", "GXDLMSCoAPSetup", "CoAPSetup"),
    62: ("gxdlms_compact_data", "GXDLMSCompactData", "CompactData"),
    30: ("gxdlms_data_protection", "GXDLMSDataProtection", "DataProtection"),
    162: (
        "gxdlmsg3_plc_hybrid6_lo_wpan_adaptation_layer_setup",
        "GXDLMSG3PlcHybrid6LoWPANAdaptationLayerSetup",
        "G3PlcHybrid6LoWPANAdaptationLayerSetup",
    ),
    160: (
        "gxdlmsg3_plc_hybrid_rf_mac_layer_counters",
        "GXDLMSG3PlcHybridRfMacLayerCounters",
        "G3PlcHybridRfMacLayerCounters",
    ),
    161: (
        "gxdlmsg3_plc_hybrid_rf_mac_setup",
        "GXDLMSG3PlcHybridRfMacSetup",
        "G3PlcHybridRfMacSetup",
    ),
    141: ("gxdlms_hsplc_cpas_setup", "GXDLMSHsplcCpasSetup", "HsplcCpasSetup"),
    143: (
        "gxdlms_hsplc_hdlc_ssas_setup",
        "GXDLMSHsplcHdlcSsasSetup",
        "HsplcHdlcSsasSetup",
    ),
    142: ("gxdlms_hsplc_ip_ssas_setup", "GXDLMSHsplcIpSsasSetup", "HsplcIpSsasSetup"),
    140: ("gxdlms_hsplc_mac_setup", "GXDLMSHsplcMacSetup", "HsplcMacSetup"),
    55: (
        "gxdlms_iec61334432_llc_setup",
        "GXDLMSIec61334432LlcSetup",
        "Iec61334_4_32LlcSetup",
    ),
    116: (
        "gxdlmsiec6205541_attributes",
        "GXDLMSIEC6205541Attributes",
        "IEC6205541Attributes",
    ),
    57: (
        "gxdlms_iec8802_llc_type1_setup",
        "GXDLMSIec8802LlcType1Setup",
        "Iec8802LlcType1Setup",
    ),
    58: (
        "gxdlms_iec8802_llc_type2_setup",
        "GXDLMSIec8802LlcType2Setup",
        "Iec8802LlcType2Setup",
    ),
    59: (
        "gxdlms_iec8802_llc_type3_setup",
        "GXDLMSIec8802LlcType3Setup",
        "Iec8802LlcType3Setup",
    ),
    133: (
        "gxdlms_iso_iec14908_diagnostic",
        "GXDLMSIsoIec14908Diagnostic",
        "IsoIec14908Diagnostic",
    ),
    130: (
        "gxdlms_iso_iec14908_identification",
        "GXDLMSIsoIec14908Identification",
        "IsoIec14908Identification",
    ),
    131: (
        "gxdlms_iso_iec14908_protocol_setup",
        "GXDLMSIsoIec14908ProtocolSetup",
        "IsoIec14908ProtocolSetup",
    ),
    132: ("gxdlms_iso_iec14908_status", "GXDLMSIsoIec14908Status", "IsoIec14908Status"),
    129: (
        "gxdlms_lo_ra_wan_diagnostic",
        "GXDLMSLoRaWanDiagnostic",
        "LoRaWanDiagnostic",
    ),
    128: ("gxdlms_lo_ra_wan_setup", "GXDLMSLoRaWanSetup", "LoRaWanSetup"),
    77: ("gxdlmsm_bus_diagnostic", "GXDLMSMBusDiagnostic", "MBusDiagnostic"),
    76: ("gxdlmsm_bus_port_setup", "GXDLMSMBusPortSetup", "MBusPortSetup"),
    66: (
        "gxdlms_measurement_data_monitoring",
        "GXDLMSMeasurementDataMonitoring",
        "MeasurementDataMonitoring",
    ),
    98: ("gxdlms_mpl_diagnostic", "GXDLMSMplDiagnostic", "MplDiagnostic"),
    61: ("gxdlms_register_table", "GXDLMSRegisterTable", "RegisterTable"),
    97: ("gxdlms_rpl_diagnostic", "GXDLMSRplDiagnostic", "RplDiagnostic"),
    127: (
        "gxdlms_schc_lpwan_diagnostic",
        "GXDLMSSchcLpwanDiagnostic",
        "SchcLpwanDiagnostic",
    ),
    126: ("gxdlms_schc_lpwan_setup", "GXDLMSSchcLpwanSetup", "SchcLpwanSetup"),
    67: ("gxdlms_sensor_manager", "GXDLMSSensorManager", "SensorManager"),
    51: (
        "gxdlmssfsk_active_initiator",
        "GXDLMSSFSKActiveInitiator",
        "SFSKActiveInitiator",
    ),
    53: ("gxdlmssfsk_mac_counters", "GXDLMSSFSKMacCounters", "SFSKMacCounters"),
    52: (
        "gxdlmssfsk_mac_synchronization_timeouts",
        "GXDLMSSFSKMacSynchronizationTimeouts",
        "SFSKMacSynchronizationTimeouts",
    ),
    50: ("gxdlmssfsk_phy_mac_set_up", "GXDLMSSFSKPhyMacSetUp", "SFSKPhyMacSetUp"),
    56: (
        "gxdlmssfsk_reporting_system_list",
        "GXDLMSSFSKReportingSystemList",
        "SFSKReportingSystemList",
    ),
    46: ("gxdlms_smtp_setup", "GXDLMSSmtpSetup", "SmtpSetup"),
    73: (
        "gxdlms_wireless_mode_qchannel",
        "GXDLMSWirelessModeQchannel",
        "WirelessModeQchannel",
    ),
    96: ("gxdlms_wi_sun_diagnostic", "GXDLMSWiSunDiagnostic", "WiSunDiagnostic"),
    95: ("gxdlms_wi_sun_setup", "GXDLMSWiSunSetup", "WiSunSetup"),
    104: (
        "gxdlms_zig_bee_network_control",
        "GXDLMSZigBeeNetworkControl",
        "ZigBeeNetworkControl",
    ),
    103: (
        "gxdlms_zig_bee_sas_aps_fragmentation",
        "GXDLMSZigBeeSasApsFragmentation",
        "ZigBeeSasApsFragmentation",
    ),
    102: ("gxdlms_zig_bee_sas_join", "GXDLMSZigBeeSasJoin", "ZigBeeSasJoin"),
    101: ("gxdlms_zig_bee_sas_startup", "GXDLMSZigBeeSasStartup", "ZigBeeSasStartup"),
    105: (
        "gxdlms_zig_bee_tunnel_setup",
        "GXDLMSZigBeeTunnelSetup",
        "ZigBeeTunnelSetup",
    ),
    8192: ("gxdlms_tariff_plan", "GXDLMSTariffPlan", "TariffPlan"),
}
"""Class ID to module, class name and .NET XML type name."""


def create_object(object_type):
    """Construct an additional object, or return None for an unregistered ID."""
    entry = _OBJECTS.get(object_type)
    if entry is None:
        return None
    module, name, _ = entry
    result = getattr(import_module("gurux_dlms.objects." + module), name)()
    _api_slot(result, "object_type", "objectType").value = object_type
    return result


def object_type_to_string(object_type):
    """Return a registered XML name, or None when the existing converter owns it."""
    entry = _OBJECTS.get(object_type)
    return entry[2] if entry else None


def value_of_object_type(value):
    """Return the ID of a registered XML name, or None when it is unknown."""
    for key, entry in _OBJECTS.items():
        if entry[2] == value:
            return key
    return None
