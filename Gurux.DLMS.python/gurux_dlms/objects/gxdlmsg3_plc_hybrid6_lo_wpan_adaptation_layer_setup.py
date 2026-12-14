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
"""COSEM interface class 162: G3PlcHybrid6LoWPANAdaptationLayerSetup."""

from ._cosem_support import _CosemObject, _alias
from .GXDLMSObject import GXDLMSObject
from ..enums import DataType, ObjectType
from .gxdlms_hybrid_blacklist_entry import GXDLMSHybridBlacklistEntry
from .gxdlms_hybrid_routing_configuration import GXDLMSHybridRoutingConfiguration
from .gxdlms_hybrid_routing_table import GXDLMSHybridRoutingTable


class GXDLMSG3PlcHybrid6LoWPANAdaptationLayerSetup(_CosemObject):
    """Implement G3PlcHybrid6LoWPANAdaptationLayerSetup attributes and protocol serialization.

    Fields use snake_case; camelCase properties delegate with a
    DeprecationWarning. See the migration guide for interface aliases.
    """

    _ATTRIBUTES = (
        ("adp_routing_table", "AdpRoutingTable", ("array", GXDLMSHybridRoutingTable)),
        (
            "adp_blacklist_table",
            "AdpBlacklistTable",
            ("array", GXDLMSHybridBlacklistEntry),
        ),
        ("adp_low_lqi_value_rf", "AdpLowLqiValueRf", DataType.UINT8),
        ("adp_high_lqi_value_rf", "AdpHighLqiValueRf", DataType.UINT8),
        (
            "adp_routing_configuration_rf",
            "AdpRoutingConfigurationRf",
            ("array", GXDLMSHybridRoutingConfiguration),
        ),
        ("adp_use_backup_media", "AdpUseBackupMedia", DataType.BOOLEAN),
        ("adp_weak_lqi_value_rf", "AdpWeakLqiValueRf", DataType.UINT8),
        (
            "adp_trickle_lqi_threshold_low_rf",
            "AdpTrickleLqiThresholdLowRf",
            DataType.UINT8,
        ),
        ("adp_delay_low_lqi_rf", "AdpDelayLowLqiRf", DataType.UINT16),
        ("adp_delay_high_lqi_rf", "AdpDelayHighLqiRf", DataType.UINT16),
        ("adp_rreq_jitter_low_lqi_rf", "AdpRreqJitterLowLqiRf", DataType.UINT8),
        ("adp_rreq_jitter_high_lqi_rf", "AdpRreqJitterHighLqiRf", DataType.UINT8),
        ("adp_cluster_trickle_i_rf", "AdpClusterTrickleIRf", DataType.UINT16),
        ("adp_cluster_trickle_k_rf", "AdpClusterTrickleKRf", DataType.UINT8),
        ("adp_cluster_min_lqi_rf", "AdpClusterMinLqiRf", DataType.UINT8),
        ("adp_last_gasp", "AdpLastGasp", DataType.BOOLEAN),
        ("adp_probing_interval", "AdpProbingInterval", DataType.UINT8),
        (
            "adp_trickle_lqi_threshold_high_rf",
            "AdpTrickleLqiThresholdHighRf",
            DataType.UINT8,
        ),
    )
    """Attribute field names, XML tags and nested AXDR types."""
    _METHODS = ()
    """Action labels in protocol index order."""
    _MAX_VERSION = 1
    """Highest supported interface version."""
    _VERSION_COUNTS = (7, 0)
    """Attribute and method counts for class version zero."""

    _XML_FIELDS = (
        ("AdpRoutingTable", "adp_routing_table", "named", None),
        ("AdpBlacklistTable", "adp_blacklist_table", "named", None),
        ("AdpLowLqiValueRf", "adp_low_lqi_value_rf", "named", None),
        ("AdpHighLqiValueRf", "adp_high_lqi_value_rf", "named", None),
        ("AdpRoutingConfigurationRf", "adp_routing_configuration_rf", "named", None),
        ("AdpUseBackupMedia", "adp_use_backup_media", "named", None),
        ("AdpWeakLqiValueRf", "adp_weak_lqi_value_rf", "named", None),
        (
            "AdpTrickleLqiThresholdLowRf",
            "adp_trickle_lqi_threshold_low_rf",
            "named",
            None,
        ),
        ("AdpDelayLowLqiRf", "adp_delay_low_lqi_rf", "named", None),
        ("AdpDelayHighLqiRf", "adp_delay_high_lqi_rf", "named", None),
        ("AdpRreqJitterLowLqiRf", "adp_rreq_jitter_low_lqi_rf", "named", None),
        ("AdpRreqJitterHighLqiRf", "adp_rreq_jitter_high_lqi_rf", "named", None),
        ("AdpClusterTrickleIRf", "adp_cluster_trickle_i_rf", "named", None),
        ("AdpClusterTrickleKRf", "adp_cluster_trickle_k_rf", "named", None),
        ("AdpClusterMinLqiRf", "adp_cluster_min_lqi_rf", "named", None),
        ("AdpLastGasp", "adp_last_gasp", "named", None),
        ("AdpProbingInterval", "adp_probing_interval", "named", None),
        (
            "AdpTrickleLqiThresholdHighRf",
            "adp_trickle_lqi_threshold_high_rf",
            "named",
            None,
        ),
    )
    """Reference XML tags, canonical field paths and serialization modes."""

    def __init__(self, ln: str = "0.0.29.5.0.255", sn: int = 0) -> None:
        """Initialize protocol defaults.

        Args:
            ln: Six-component OBIS logical name, or None for an unassigned name.
            sn: Base address for short-name referencing; zero for logical names.
        """
        GXDLMSObject.__init__(
            self, ObjectType.G3_PLC_HYBRID_6LOWPAN_ADAPTATION_LAYER_SETUP, ln, sn
        )
        self.version = 1
        self.adp_routing_table = []
        self.adp_blacklist_table = []
        self.adp_low_lqi_value_rf = 75
        self.adp_high_lqi_value_rf = 150
        self.adp_routing_configuration_rf = []
        self.adp_use_backup_media = True
        self.adp_weak_lqi_value_rf = 85
        self.adp_trickle_lqi_threshold_low_rf = 85
        self.adp_delay_low_lqi_rf = 1500
        self.adp_delay_high_lqi_rf = 300
        self.adp_rreq_jitter_low_lqi_rf = 60
        self.adp_rreq_jitter_high_lqi_rf = 180
        self.adp_cluster_trickle_i_rf = 0
        self.adp_cluster_trickle_k_rf = 3
        self.adp_cluster_min_lqi_rf = 90
        self.adp_last_gasp = False
        self.adp_probing_interval = 0
        self.adp_trickle_lqi_threshold_high_rf = 95

    adpRoutingTable = _alias("adp_routing_table", "adpRoutingTable")
    adpBlacklistTable = _alias("adp_blacklist_table", "adpBlacklistTable")
    adpLowLqiValueRf = _alias("adp_low_lqi_value_rf", "adpLowLqiValueRf")
    adpHighLqiValueRf = _alias("adp_high_lqi_value_rf", "adpHighLqiValueRf")
    adpRoutingConfigurationRf = _alias(
        "adp_routing_configuration_rf", "adpRoutingConfigurationRf"
    )
    adpUseBackupMedia = _alias("adp_use_backup_media", "adpUseBackupMedia")
    adpWeakLqiValueRf = _alias("adp_weak_lqi_value_rf", "adpWeakLqiValueRf")
    adpTrickleLqiThresholdLowRf = _alias(
        "adp_trickle_lqi_threshold_low_rf", "adpTrickleLqiThresholdLowRf"
    )
    adpDelayLowLqiRf = _alias("adp_delay_low_lqi_rf", "adpDelayLowLqiRf")
    adpDelayHighLqiRf = _alias("adp_delay_high_lqi_rf", "adpDelayHighLqiRf")
    adpRreqJitterLowLqiRf = _alias(
        "adp_rreq_jitter_low_lqi_rf", "adpRreqJitterLowLqiRf"
    )
    adpRreqJitterHighLqiRf = _alias(
        "adp_rreq_jitter_high_lqi_rf", "adpRreqJitterHighLqiRf"
    )
    adpClusterTrickleIRf = _alias("adp_cluster_trickle_i_rf", "adpClusterTrickleIRf")
    adpClusterTrickleKRf = _alias("adp_cluster_trickle_k_rf", "adpClusterTrickleKRf")
    adpClusterMinLqiRf = _alias("adp_cluster_min_lqi_rf", "adpClusterMinLqiRf")
    adpLastGasp = _alias("adp_last_gasp", "adpLastGasp")
    adpProbingInterval = _alias("adp_probing_interval", "adpProbingInterval")
    adpTrickleLqiThresholdHighRf = _alias(
        "adp_trickle_lqi_threshold_high_rf", "adpTrickleLqiThresholdHighRf"
    )
