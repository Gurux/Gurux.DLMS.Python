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
"""COSEM interface class 67: SensorManager."""

from ._cosem_support import _CosemObject, _alias
from .GXDLMSObject import GXDLMSObject
from ..enums import DataType, ObjectType, ErrorCode
from .gxdlms_action_set import GXDLMSActionSet
from .gxdlms_monitored_value import GXDLMSMonitoredValue
from ..GXDateTime import GXDateTime


class GXDLMSSensorManager(_CosemObject):
    """Implement SensorManager attributes and protocol serialization.

    Fields use snake_case; camelCase properties delegate with a
    DeprecationWarning. See the migration guide for interface aliases.
    """

    _ATTRIBUTES = (
        ("serial_number", "SerialNumber", DataType.OCTET_STRING),
        (
            "metrological_identification",
            "MetrologicalIdentification",
            DataType.OCTET_STRING,
        ),
        ("output_type", "OutputType", DataType.ENUM),
        ("adjustment_method", "AdjustmentMethod", DataType.OCTET_STRING),
        ("sealing_method", "SealingMethod", DataType.ENUM),
        ("raw_value", "RawValue", DataType.NONE),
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
        ("status", "Status", DataType.NONE),
        ("capture_time", "CaptureTime", DataType.DATETIME),
        ("raw_value_thresholds", "RawValueThresholds", ("array", DataType.NONE)),
        ("raw_value_actions", "RawValueActions", ("array", GXDLMSActionSet)),
        ("processed_value", "ProcessedValue", GXDLMSMonitoredValue),
        (
            "processed_value_thresholds",
            "ProcessedValueThresholds",
            ("array", DataType.NONE),
        ),
        (
            "processed_value_actions",
            "ProcessedValueActions",
            ("array", GXDLMSActionSet),
        ),
    )
    """Attribute field names, XML tags and nested AXDR types."""
    _METHODS = ("Reset Label",)
    """Action labels in protocol index order."""
    _MAX_VERSION = 0
    """Highest supported interface version."""

    _XML_FIELDS = (
        ("DefaultRawValue", "default_raw_value", "typed", DataType.NONE),
        ("SerialNumber", "serial_number", "named", None),
        ("MetrologicalIdentification", "metrological_identification", "named", None),
        ("OutputType", "output_type", "named", None),
        ("AdjustmentMethod", "adjustment_method", "named", None),
        ("SealingMethod", "sealing_method", "named", None),
        ("RawValue", "raw_value", "typed", None),
        ("Scaler", "scaler", "named", None),
        ("Unit", "unit", "named", None),
        ("Status", "status", "typed", None),
        ("CaptureTime", "capture_time", "typed", None),
        ("RawValueThresholds", "raw_value_thresholds", "typed", None),
        ("RawValueActions", "raw_value_actions", "typed", None),
        ("ProcessedValue", "processed_value", "typed", None),
        ("ProcessedValueThresholds", "processed_value_thresholds", "typed", None),
        ("ProcessedValueActions", "processed_value_actions", "typed", None),
    )
    """Reference XML tags, canonical field paths and serialization modes."""

    def __init__(self, ln: str = "0.0.0.0.0.0", sn: int = 0) -> None:
        """Initialize protocol defaults.

        Args:
            ln: Six-component OBIS logical name, or None for an unassigned name.
            sn: Base address for short-name referencing; zero for logical names.
        """
        GXDLMSObject.__init__(self, ObjectType.SENSOR_MANAGER, ln, sn)
        self.version = 0
        self.serial_number = bytearray()
        self.metrological_identification = bytearray()
        self.output_type = 0
        self.adjustment_method = bytearray()
        self.sealing_method = 0
        self.raw_value = None
        self.scaler = 0
        self.unit = 0
        self.status = None
        self.capture_time = GXDateTime(__import__("datetime").datetime(1970,1,1))
        self.raw_value_thresholds = []
        self.raw_value_actions = []
        self.processed_value = GXDLMSMonitoredValue()
        self.processed_value_thresholds = []
        self.processed_value_actions = []
        self.default_raw_value = None

    serialNumber = _alias("serial_number", "serialNumber")
    metrologicalIdentification = _alias(
        "metrological_identification", "metrologicalIdentification"
    )
    outputType = _alias("output_type", "outputType")
    adjustmentMethod = _alias("adjustment_method", "adjustmentMethod")
    sealingMethod = _alias("sealing_method", "sealingMethod")
    rawValue = _alias("raw_value", "rawValue")
    captureTime = _alias("capture_time", "captureTime")
    rawValueThresholds = _alias("raw_value_thresholds", "rawValueThresholds")
    rawValueActions = _alias("raw_value_actions", "rawValueActions")
    processedValue = _alias("processed_value", "processedValue")
    processedValueThresholds = _alias(
        "processed_value_thresholds", "processedValueThresholds"
    )
    processedValueActions = _alias("processed_value_actions", "processedValueActions")
    defaultRawValue = _alias("default_raw_value", "defaultRawValue")

    def reset(self, client):
        """Encode action 1 using client.method and return its request frames."""
        return client.method(self, 1, 0, DataType.INT8)

    def invoke(self, settings, e):
        """Restore the configured raw value and timestamp, as in the reference."""
        if e.index == 1:
            import datetime

            self.raw_value = self.default_raw_value
            self.capture_time = GXDateTime(datetime.datetime.now())
        else:
            e.error = ErrorCode.READ_WRITE_DENIED
        return None

