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
"""COSEM interface class 66: MeasurementDataMonitoring."""

from .._api_migration import _api_slot, _api_value


from ..internal._GXLocalizer import _GXLocalizer

from ._cosem_support import _CosemObject, _alias
from .GXDLMSObject import GXDLMSObject
from ..enums import DataType, ObjectType
from ..enums import ErrorCode
from ..GXByteBuffer import GXByteBuffer
from ..internal._GXCommon import _GXCommon
from ._cosem_support import _convert, _write_value
from .gxdlms_measurement_trigger_source import GXDLMSMeasurementTriggerSource


class GXDLMSMeasurementDataMonitoring(_CosemObject):
    """Implement MeasurementDataMonitoring attributes and protocol serialization.

    Fields use snake_case; camelCase properties delegate with a
    DeprecationWarning. See the migration guide for interface aliases.
    """

    _ATTRIBUTES = (
        ("waveform_data", "WaveformData", DataType.COMPACT_ARRAY),
        ("trigger_time", "TriggerTime", DataType.UINT64),
        ("trigger_source", "TriggerSource", GXDLMSMeasurementTriggerSource),
        ("status", "Status", DataType.ENUM),
        ("sampling_rate", "SamplingRate", DataType.UINT32),
        (
            "number_of_samples_before_trigger",
            "NumberOfSamplesBeforeTrigger",
            DataType.UINT32,
        ),
        (
            "number_of_samples_after_trigger",
            "NumberOfSamplesAfterTrigger",
            DataType.UINT32,
        ),
        (
            ("scaler", "unit"),
            "ScalerUnit",
            (
                "structure",
                (
                    DataType.INT8,
                    DataType.ENUM,
                ),
            ),
        ),
    )
    """Attribute field names, XML tags and nested AXDR types."""
    _METHODS = ("Reset Label", "Measurement Trigger")
    """Action labels in protocol index order."""
    _MAX_VERSION = 0
    """Highest supported interface version."""

    _XML_FIELDS = (
        ("WaveformDataType", "waveform_data_type", "named", DataType.UINT8),
        ("WaveformData", "waveform_data", "typed", DataType.ARRAY),
        ("TriggerTime", "trigger_time", "named", None),
        ("TriggerOrigin", "trigger_source.origin", "named", None),
        ("TriggerCause", "trigger_source.cause", "named", None),
        ("Status", "status", "named", None),
        ("SamplingRate", "sampling_rate", "named", None),
        (
            "NumberOfSamplesBeforeTrigger",
            "number_of_samples_before_trigger",
            "named",
            None,
        ),
        (
            "NumberOfSamplesAfterTrigger",
            "number_of_samples_after_trigger",
            "named",
            None,
        ),
        ("Scaler", "_scaler", "named", None),
        ("Unit", "unit", "named", None),
    )
    """Reference XML tags, canonical field paths and serialization modes."""

    def __init__(self, ln: str = None, sn: int = 0) -> None:
        """Initialize protocol defaults.

        Args:
            ln: Six-component OBIS logical name, or None for an unassigned name.
            sn: Base address for short-name referencing; zero for logical names.
        """
        GXDLMSObject.__init__(self, ObjectType.MEASUREMENT_DATA_MONITORING, ln, sn)
        self.version = 0
        self.waveform_data = []
        self._waveform_data_type = DataType.INT16
        self.trigger_time = 0
        self.trigger_source = GXDLMSMeasurementTriggerSource()
        self.status = 0
        self.sampling_rate = 0
        self.number_of_samples_before_trigger = 0
        self.number_of_samples_after_trigger = 0
        self.unit = 0
        self._scaler = 0

    waveformData = _alias("waveform_data", "waveformData")
    triggerTime = _alias("trigger_time", "triggerTime")
    triggerSource = _alias("trigger_source", "triggerSource")
    samplingRate = _alias("sampling_rate", "samplingRate")
    numberOfSamplesBeforeTrigger = _alias(
        "number_of_samples_before_trigger", "numberOfSamplesBeforeTrigger"
    )
    numberOfSamplesAfterTrigger = _alias(
        "number_of_samples_after_trigger", "numberOfSamplesAfterTrigger"
    )
    waveformDataType = _alias("waveform_data_type", "waveformDataType")

    @property
    def waveform_data_type(self) -> DataType:
        """Return the homogeneous numeric sample type, including for an empty waveform."""
        return self._waveform_data_type

    @waveform_data_type.setter
    def waveform_data_type(self, value: DataType) -> None:
        """Set one of the ten numeric compact-array sample types or raise ValueError."""
        value = DataType(value)
        if value not in (
            DataType.INT8,
            DataType.INT16,
            DataType.INT32,
            DataType.INT64,
            DataType.UINT8,
            DataType.UINT16,
            DataType.UINT32,
            DataType.UINT64,
            DataType.FLOAT32,
            DataType.FLOAT64,
        ):
            raise ValueError(_GXLocalizer.gettext("Invalid waveform sample type."))
        self._waveform_data_type = value

    @property
    def scaler(self) -> float:
        """Return the power-of-ten multiplier applied to the numeric samples."""
        return 10.0**self._scaler

    @scaler.setter
    def scaler(self, value: float) -> None:
        """Set a power-of-ten multiplier representable by an Int8 exponent."""
        import math

        exponent = math.log10(value)
        if (
            not math.isfinite(exponent)
            or not -128 <= exponent <= 127
            or abs(exponent - round(exponent)) > 1e-10
        ):
            raise ValueError(
                _GXLocalizer.gettext("The scaler must be a positive power of ten.")
            )
        self._scaler = int(round(exponent))

    def _read_field(self, fields):
        """Expose the scaler exponent in the protocol's scaler/unit structure."""
        if fields == ("scaler", "unit"):
            return [self._scaler, self.unit]
        return super(GXDLMSMeasurementDataMonitoring, self)._read_field(fields)

    def get_values(self) -> list:
        """Return display values with the public scaler multiplier."""
        values = super(GXDLMSMeasurementDataMonitoring, self).get_values()
        values[8] = [self.scaler, self.unit]
        return values

    def get_value(self, settings, e):
        """Encode numeric samples as compact-array contents without per-sample tags."""
        if e.index != 2:
            return super(GXDLMSMeasurementDataMonitoring, self).get_value(settings, e)
        try:
            contents = GXByteBuffer()
            for value in self.waveform_data:
                if _GXCommon.get_dlms_data_type(value) != self.waveform_data_type:
                    raise ValueError(
                        _GXLocalizer.gettext("Waveform sample types must match.")
                    )
                sample = GXByteBuffer()
                _write_value(settings, sample, self.waveform_data_type, value)
                contents.set(sample.array()[1:])
            data = GXByteBuffer()
            _api_value(data, "set_uint8", "setUInt8")(DataType.COMPACT_ARRAY)
            _api_value(data, "set_uint8", "setUInt8")(self.waveform_data_type)
            _GXCommon.set_object_count(contents.size, data)
            data.set(contents.array())
            _api_slot(e, "byte_array", "byteArray").value = True
            return data.array()
        except (ValueError, TypeError, OverflowError):
            e.error = ErrorCode.UNMATCHED_TYPE
            return None

    def set_value(self, settings, e) -> None:
        """Validate homogeneous waveform samples, trigger sources and scaler/unit values."""
        try:
            if e.index == 2:
                samples = _convert(DataType.ARRAY, e.value, settings)
                sample_type = (
                    _GXCommon.get_dlms_data_type(samples[0])
                    if samples
                    else self.waveform_data_type
                )
                for sample in samples:
                    if (
                        sample is None
                        or _GXCommon.get_dlms_data_type(sample) != sample_type
                    ):
                        raise ValueError(
                            _GXLocalizer.gettext("Waveform sample types must match.")
                        )
                    _convert(sample_type, sample, settings)
                self.waveform_data_type = sample_type
                self.waveform_data = samples
                return
            if e.index == 9:
                self._scaler, self.unit = _convert(
                    ("structure", (DataType.INT8, DataType.ENUM)), e.value, settings
                )
                return
        except (ValueError, TypeError, OverflowError):
            e.error = ErrorCode.UNMATCHED_TYPE
            return
        super(GXDLMSMeasurementDataMonitoring, self).set_value(settings, e)

    def _validate_attribute(self, index, value):
        """Require a defined trigger origin and a zero cause for remote triggers."""
        if index == 4 and (
            value.origin not in (0, 1) or (value.origin == 0 and value.cause != 0)
        ):
            raise ValueError(
                _GXLocalizer.gettext("Invalid measurement trigger source.")
            )

    def reset_capture(self) -> bool:
        """Return False until a device subclass implements resetting its capture engine."""
        return False

    def trigger_capture(self) -> bool:
        """Return False until a device subclass implements triggering its capture engine."""
        return False

    def invoke(self, settings, e):
        """Delegate capture actions to device hooks and report unsupported operations."""
        if e.index == 1:
            succeeded = self.reset_capture()
        elif e.index == 2:
            succeeded = bool(
                self.number_of_samples_before_trigger
                and self.number_of_samples_after_trigger
                and self.trigger_capture()
            )
        else:
            succeeded = False
        if not succeeded:
            e.error = ErrorCode.READ_WRITE_DENIED
        return None

    def reset(self, client):
        """Encode action 1 using client.method and return its request frames."""
        return client.method(self, 1, 0, DataType.INT8)

    def trigger(self, client):
        """Encode action 2 using client.method and return its request frames."""
        return client.method(self, 2, 0, DataType.INT8)
