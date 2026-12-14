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
"""COSEM interface class 161: G3PlcHybridRfMacSetup."""

from .._api_migration import _api_slot, _api_value, _canonical_api


from ..internal._GXLocalizer import _GXLocalizer

from ._cosem_support import _CosemObject, _alias, _legacy
from .GXDLMSObject import GXDLMSObject
from ..enums import DataType, ObjectType
from ..enums import ErrorCode
from ._cosem_support import _convert, _encode
from .gxdlms_hybrid_rf_pos_entry import GXDLMSHybridRfPosEntry


class GXDLMSG3PlcHybridRfMacSetup(_CosemObject):
    """Implement G3PlcHybridRfMacSetup attributes and protocol serialization.

    Fields use snake_case; camelCase properties delegate with a
    DeprecationWarning. See the migration guide for interface aliases.
    """

    _ATTRIBUTES = (
        ("mac_max_be_rf", "MacMaxBeRf", DataType.UINT8),
        ("mac_max_csma_backoffs_rf", "MacMaxCsmaBackoffsRf", DataType.UINT8),
        ("mac_max_frame_retries_rf", "MacMaxFrameRetriesRf", DataType.UINT8),
        ("mac_min_be_rf", "MacMinBeRf", DataType.UINT8),
        ("mac_frame_counter_rf", "MacFrameCounterRf", DataType.UINT32),
        ("mac_duplicate_detection_ttl_rf", "MacDuplicateDetectionTtlRf", DataType.NONE),
        ("mac_pos_table_rf", "MacPosTableRf", ("array", GXDLMSHybridRfPosEntry)),
        ("mac_operating_mode_rf", "MacOperatingModeRf", DataType.UINT8),
        ("mac_channel_number_rf", "MacChannelNumberRf", DataType.UINT16),
        ("mac_duty_cycle_usage_rf", "MacDutyCycleUsageRf", DataType.UINT8),
        ("mac_duty_cycle_period_rf", "MacDutyCyclePeriodRf", DataType.UINT16),
        ("mac_duty_cycle_limit_rf", "MacDutyCycleLimitRf", DataType.UINT16),
        ("mac_duty_cycle_threshold_rf", "MacDutyCycleThresholdRf", DataType.UINT8),
        ("mac_disable_phy_rf", "MacDisablePhyRf", DataType.BOOLEAN),
        ("mac_frequency_band_rf", "MacFrequencyBandRf", DataType.ENUM),
        ("mac_transmit_atten_rf", "MacTransmitAttenRf", DataType.UINT8),
        ("mac_adaptive_power_step_rf", "MacAdaptivePowerStepRf", DataType.UINT8),
        (
            "mac_adaptive_power_high_bound_rf",
            "MacAdaptivePowerHighBoundRf",
            DataType.UINT8,
        ),
        (
            "mac_adaptive_power_low_bound_rf",
            "MacAdaptivePowerLowBoundRf",
            DataType.UINT8,
        ),
        ("mac_pos_recent_entries_rf", "MacPosRecentEntriesRf", DataType.UINT16),
        ("mac_hopping_enabled_rf", "MacHoppingEnabledRf", DataType.BOOLEAN),
        (
            "mac_broadcast_interval_duration_rf",
            "MacBroadcastIntervalDurationRf",
            DataType.UINT16,
        ),
        (
            "mac_broadcast_slot_duration_rf",
            "MacBroadcastSlotDurationRf",
            DataType.UINT8,
        ),
        ("mac_unicast_slot_duration_rf", "MacUnicastSlotDurationRf", DataType.UINT8),
        ("mac_extended_bitmap_rf", "MacExtendedBitmapRf", DataType.BITSTRING),
        (
            "mac_beacon_randomization_window_length_rf",
            "MacBeaconRandomizationWindowLengthRf",
            DataType.UINT16,
        ),
        (
            "mac_additional_channel_scan_time_rf",
            "MacAdditionalChannelScanTimeRf",
            DataType.UINT8,
        ),
        (
            "mac_max_cca_attempts_retries_rf",
            "MacMaxCcaAttemptsRetriesRf",
            DataType.UINT8,
        ),
        ("mac_min_inter_tx_interval_rf", "MacMinInterTxIntervalRf", DataType.UINT16),
        ("mac_initial_retry_time_rf", "MacInitialRetryTimeRf", DataType.UINT16),
        ("mac_maximum_retry_time_rf", "MacMaximumRetryTimeRf", DataType.UINT16),
        ("mac_max_clock_drift_rf", "MacMaxClockDriftRf", DataType.UINT8),
        (
            "mac_fh_unicast_schedule_address_rf",
            "MacFhUnicastScheduleAddressRf",
            DataType.UINT16,
        ),
        ("mac_fh_unicast_slot_number_rf", "MacFhUnicastSlotNumberRf", DataType.UINT16),
        ("mac_fh_unicast_offset_rf", "MacFhUnicastOffsetRf", DataType.UINT8),
        ("mac_min_guard_time_rf", "MacMinGuardTimeRf", DataType.UINT8),
        (
            "mac_max_bcast_resync_wait_unit_rf",
            "MacMaxBcastResyncWaitUnitRf",
            DataType.UINT8,
        ),
    )
    """Attribute field names, XML tags and nested AXDR types."""
    _METHODS = ("Plc Get Pos Table Entry",)
    """Action labels in protocol index order."""
    _MAX_VERSION = 1
    """Highest supported interface version."""
    _VERSION_COUNTS = (15, 1)
    """Attribute and method counts for class version zero."""

    _XML_FIELDS = (
        ("MacMaxBeRf", "mac_max_be_rf", "named", None),
        ("MacMaxCsmaBackoffsRf", "mac_max_csma_backoffs_rf", "named", None),
        ("MacMaxFrameRetriesRf", "mac_max_frame_retries_rf", "named", None),
        ("MacMinBeRf", "mac_min_be_rf", "named", None),
        ("MacFrameCounterRf", "mac_frame_counter_rf", "named", None),
        ("MacDuplicateDetectionTtlRf", "mac_duplicate_detection_ttl_rf", "named", None),
        ("MacPosTableRf", "mac_pos_table_rf", "named", None),
        ("MacOperatingModeRf", "mac_operating_mode_rf", "named", None),
        ("MacChannelNumberRf", "mac_channel_number_rf", "named", None),
        ("MacDutyCycleUsageRf", "mac_duty_cycle_usage_rf", "named", None),
        ("MacDutyCyclePeriodRf", "mac_duty_cycle_period_rf", "named", None),
        ("MacDutyCycleLimitRf", "mac_duty_cycle_limit_rf", "named", None),
        ("MacDutyCycleThresholdRf", "mac_duty_cycle_threshold_rf", "named", None),
        ("MacDisablePhyRf", "mac_disable_phy_rf", "named", None),
        ("MacFrequencyBandRf", "mac_frequency_band_rf", "named", None),
        ("MacTransmitAttenRf", "mac_transmit_atten_rf", "named", None),
        ("MacAdaptivePowerStepRf", "mac_adaptive_power_step_rf", "named", None),
        (
            "MacAdaptivePowerHighBoundRf",
            "mac_adaptive_power_high_bound_rf",
            "named",
            None,
        ),
        (
            "MacAdaptivePowerLowBoundRf",
            "mac_adaptive_power_low_bound_rf",
            "named",
            None,
        ),
        ("MacPosRecentEntriesRf", "mac_pos_recent_entries_rf", "named", None),
        ("MacHoppingEnabledRf", "mac_hopping_enabled_rf", "named", None),
        (
            "MacBroadcastIntervalDurationRf",
            "mac_broadcast_interval_duration_rf",
            "named",
            None,
        ),
        ("MacBroadcastSlotDurationRf", "mac_broadcast_slot_duration_rf", "named", None),
        ("MacUnicastSlotDurationRf", "mac_unicast_slot_duration_rf", "named", None),
        ("MacExtendedBitmapRf", "mac_extended_bitmap_rf", "named", None),
        (
            "MacBeaconRandomizationWindowLengthRf",
            "mac_beacon_randomization_window_length_rf",
            "named",
            None,
        ),
        (
            "MacAdditionalChannelScanTimeRf",
            "mac_additional_channel_scan_time_rf",
            "named",
            None,
        ),
        (
            "MacMaxCcaAttemptsRetriesRf",
            "mac_max_cca_attempts_retries_rf",
            "named",
            None,
        ),
        ("MacMinInterTxIntervalRf", "mac_min_inter_tx_interval_rf", "named", None),
        ("MacInitialRetryTimeRf", "mac_initial_retry_time_rf", "named", None),
        ("MacMaximumRetryTimeRf", "mac_maximum_retry_time_rf", "named", None),
        ("MacMaxClockDriftRf", "mac_max_clock_drift_rf", "named", None),
        (
            "MacFhUnicastScheduleAddressRf",
            "mac_fh_unicast_schedule_address_rf",
            "named",
            None,
        ),
        ("MacFhUnicastSlotNumberRf", "mac_fh_unicast_slot_number_rf", "named", None),
        ("MacFhUnicastOffsetRf", "mac_fh_unicast_offset_rf", "named", None),
        ("MacMinGuardTimeRf", "mac_min_guard_time_rf", "named", None),
        (
            "MacMaxBcastResyncWaitUnitRf",
            "mac_max_bcast_resync_wait_unit_rf",
            "named",
            None,
        ),
    )
    """Reference XML tags, canonical field paths and serialization modes."""

    def __init__(self, ln: str = "0.0.29.4.0.255", sn: int = 0) -> None:
        """Initialize protocol defaults.

        Args:
            ln: Six-component OBIS logical name, or None for an unassigned name.
            sn: Base address for short-name referencing; zero for logical names.
        """
        GXDLMSObject.__init__(self, ObjectType.G3_PLC_HYBRID_RF_MAC_SETUP, ln, sn)
        self.version = 1
        self.mac_max_be_rf = 8
        self.mac_max_csma_backoffs_rf = 4
        self.mac_max_frame_retries_rf = 3
        self.mac_min_be_rf = 3
        self.mac_frame_counter_rf = 0
        self.mac_duplicate_detection_ttl_rf = 3
        self.mac_pos_table_rf = []
        self.mac_operating_mode_rf = 1
        self.mac_channel_number_rf = 29
        self.mac_duty_cycle_usage_rf = 0
        self.mac_duty_cycle_period_rf = 3600
        self.mac_duty_cycle_limit_rf = 90
        self.mac_duty_cycle_threshold_rf = 90
        self.mac_disable_phy_rf = False
        self.mac_frequency_band_rf = 4
        self.mac_transmit_atten_rf = 0
        self.mac_adaptive_power_step_rf = 3
        self.mac_adaptive_power_high_bound_rf = 104
        self.mac_adaptive_power_low_bound_rf = 0
        self.mac_pos_recent_entries_rf = 0
        self.mac_hopping_enabled_rf = False
        self.mac_broadcast_interval_duration_rf = 400
        self.mac_broadcast_slot_duration_rf = 100
        self.mac_unicast_slot_duration_rf = 100
        self.mac_extended_bitmap_rf = "1" * 129
        self.mac_beacon_randomization_window_length_rf = 12000
        self.mac_additional_channel_scan_time_rf = 50
        self.mac_max_cca_attempts_retries_rf = 15
        self.mac_min_inter_tx_interval_rf = 0
        self.mac_initial_retry_time_rf = 50
        self.mac_maximum_retry_time_rf = 1000
        self.mac_max_clock_drift_rf = 20
        self.mac_fh_unicast_schedule_address_rf = 65535
        self.mac_fh_unicast_slot_number_rf = 0
        self.mac_fh_unicast_offset_rf = 0
        self.mac_min_guard_time_rf = 2
        self.mac_max_bcast_resync_wait_unit_rf = 5

    macMaxBeRf = _alias("mac_max_be_rf", "macMaxBeRf")
    macMaxCsmaBackoffsRf = _alias("mac_max_csma_backoffs_rf", "macMaxCsmaBackoffsRf")
    macMaxFrameRetriesRf = _alias("mac_max_frame_retries_rf", "macMaxFrameRetriesRf")
    macMinBeRf = _alias("mac_min_be_rf", "macMinBeRf")
    macFrameCounterRf = _alias("mac_frame_counter_rf", "macFrameCounterRf")
    macDuplicateDetectionTtlRf = _alias(
        "mac_duplicate_detection_ttl_rf", "macDuplicateDetectionTtlRf"
    )
    macPosTableRf = _alias("mac_pos_table_rf", "macPosTableRf")
    macOperatingModeRf = _alias("mac_operating_mode_rf", "macOperatingModeRf")
    macChannelNumberRf = _alias("mac_channel_number_rf", "macChannelNumberRf")
    macDutyCycleUsageRf = _alias("mac_duty_cycle_usage_rf", "macDutyCycleUsageRf")
    macDutyCyclePeriodRf = _alias("mac_duty_cycle_period_rf", "macDutyCyclePeriodRf")
    macDutyCycleLimitRf = _alias("mac_duty_cycle_limit_rf", "macDutyCycleLimitRf")
    macDutyCycleThresholdRf = _alias(
        "mac_duty_cycle_threshold_rf", "macDutyCycleThresholdRf"
    )
    macDisablePhyRf = _alias("mac_disable_phy_rf", "macDisablePhyRf")
    macFrequencyBandRf = _alias("mac_frequency_band_rf", "macFrequencyBandRf")
    macTransmitAttenRf = _alias("mac_transmit_atten_rf", "macTransmitAttenRf")
    macAdaptivePowerStepRf = _alias(
        "mac_adaptive_power_step_rf", "macAdaptivePowerStepRf"
    )
    macAdaptivePowerHighBoundRf = _alias(
        "mac_adaptive_power_high_bound_rf", "macAdaptivePowerHighBoundRf"
    )
    macAdaptivePowerLowBoundRf = _alias(
        "mac_adaptive_power_low_bound_rf", "macAdaptivePowerLowBoundRf"
    )
    macPosRecentEntriesRf = _alias("mac_pos_recent_entries_rf", "macPosRecentEntriesRf")
    macHoppingEnabledRf = _alias("mac_hopping_enabled_rf", "macHoppingEnabledRf")
    macBroadcastIntervalDurationRf = _alias(
        "mac_broadcast_interval_duration_rf", "macBroadcastIntervalDurationRf"
    )
    macBroadcastSlotDurationRf = _alias(
        "mac_broadcast_slot_duration_rf", "macBroadcastSlotDurationRf"
    )
    macUnicastSlotDurationRf = _alias(
        "mac_unicast_slot_duration_rf", "macUnicastSlotDurationRf"
    )
    macExtendedBitmapRf = _alias("mac_extended_bitmap_rf", "macExtendedBitmapRf")
    macBeaconRandomizationWindowLengthRf = _alias(
        "mac_beacon_randomization_window_length_rf",
        "macBeaconRandomizationWindowLengthRf",
    )
    macAdditionalChannelScanTimeRf = _alias(
        "mac_additional_channel_scan_time_rf", "macAdditionalChannelScanTimeRf"
    )
    macMaxCcaAttemptsRetriesRf = _alias(
        "mac_max_cca_attempts_retries_rf", "macMaxCcaAttemptsRetriesRf"
    )
    macMinInterTxIntervalRf = _alias(
        "mac_min_inter_tx_interval_rf", "macMinInterTxIntervalRf"
    )
    macInitialRetryTimeRf = _alias("mac_initial_retry_time_rf", "macInitialRetryTimeRf")
    macMaximumRetryTimeRf = _alias("mac_maximum_retry_time_rf", "macMaximumRetryTimeRf")
    macMaxClockDriftRf = _alias("mac_max_clock_drift_rf", "macMaxClockDriftRf")
    macFhUnicastScheduleAddressRf = _alias(
        "mac_fh_unicast_schedule_address_rf", "macFhUnicastScheduleAddressRf"
    )
    macFhUnicastSlotNumberRf = _alias(
        "mac_fh_unicast_slot_number_rf", "macFhUnicastSlotNumberRf"
    )
    macFhUnicastOffsetRf = _alias("mac_fh_unicast_offset_rf", "macFhUnicastOffsetRf")
    macMinGuardTimeRf = _alias("mac_min_guard_time_rf", "macMinGuardTimeRf")
    macMaxBcastResyncWaitUnitRf = _alias(
        "mac_max_bcast_resync_wait_unit_rf", "macMaxBcastResyncWaitUnitRf"
    )

    @_canonical_api("getPosTableEntry", "get_pos_table_entry", "instance", {}, "method")
    def get_pos_table_entry(self, client, short_address):
        """Encode action 1 using client.method and return its request frames."""
        return client.method(self, 1, short_address, DataType.UINT16)

    getPosTableEntry = _legacy("get_pos_table_entry")

    def invoke(self, settings, e):
        """Return RF neighbour entries for a UInt16 short address."""
        if e.index != 1:
            e.error = ErrorCode.READ_WRITE_DENIED
            return None
        try:
            address = _convert(DataType.UINT16, e.parameters)
            entries = [
                item for item in self.mac_pos_table_rf if item.short_address == address
            ]
            result = _encode(
                settings, ("array", GXDLMSHybridRfPosEntry), entries, self.version
            )
            _api_slot(e, "byte_array", "byteArray").value = True
            return result
        except (ValueError, TypeError, OverflowError):
            e.error = ErrorCode.UNMATCHED_TYPE
            return None

    def get_data_type(self,index):
        if self.version==0 and index==7:return DataType.BITSTRING
        return super().get_data_type(index)

    def get_value(self, settings, e):
        """Preserve version zero's eight-bit duplicate-detection bit string."""
        if self.version == 0 and e.index == 7:
            from ..GXBitString import GXBitString

            return GXBitString(self.mac_duplicate_detection_ttl_rf, 8)
        return super(GXDLMSG3PlcHybridRfMacSetup, self).get_value(settings, e)

    def set_value(self, settings, e) -> None:
        """Decode the legacy RF duplicate-detection bit-string alternative."""
        if self.version == 0 and e.index == 7:
            try:
                if isinstance(e.value, int) and not isinstance(e.value, bool):
                    self.mac_duplicate_detection_ttl_rf = _convert(
                        DataType.UINT8, e.value
                    )
                    return
                bits = _convert(DataType.BITSTRING, e.value)
                if len(bits) != 8:
                    raise ValueError(
                        _GXLocalizer.gettext(
                            "An eight-bit duplicate detection value is required."
                        )
                    )
                from ..GXBitString import GXBitString

                self.mac_duplicate_detection_ttl_rf = _api_value(
                    GXBitString(bits), "to_integer", "toInteger"
                )()
            except (ValueError, TypeError):
                e.error = ErrorCode.UNMATCHED_TYPE
            return
        super(GXDLMSG3PlcHybridRfMacSetup, self).set_value(settings, e)
