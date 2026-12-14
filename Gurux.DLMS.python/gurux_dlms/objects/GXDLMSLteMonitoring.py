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
"""Public protocol APIs for GXDLMSLteMonitoring; obsolete spellings remain compatible."""

from .._api_migration import (
    _api_slot,
    _api_value,
    _canonical_api,
    _deprecated_method,
    _deprecated_property,
    _migrated_attribute,
)


from .GXDLMSObject import GXDLMSObject
from .IGXDLMSBase import IGXDLMSBase
from ..enums import ErrorCode
from ..internal._GXCommon import _GXCommon
from ..GXByteBuffer import GXByteBuffer
from ..enums import ObjectType, DataType
from ..internal._GXLocalizer import _GXLocalizer
from .GXLteNetworkParameters import GXLteNetworkParameters
from .GXLteQualityOfService import GXLteQualityOfService
from .enums.LteCoverageEnhancement import LteCoverageEnhancement


class GXDLMSLteMonitoring(GXDLMSObject, IGXDLMSBase):
    """
    Online help:
     https://www.gurux.fi/Gurux.DLMS.Objects.GXDLMSLteMonitoring
    """

    __networkParameters = None
    "Network parameters for the LTE network."

    __qualityOfService = None
    "Quality of service of the LTE network."

    def __invoke(self, settings, e):
        """
        Invokes method.

            Parameters:
                settings: DLMS settings.
                e: Invoke parameters.
        """
        e.error = ErrorCode.READ_WRITE_DENIED
        return None

    @_canonical_api(
        "getAttributeIndexToRead",
        "get_attribute_index_to_read",
        "instance",
        {},
        "method",
    )
    def get_attribute_index_to_read(self, all_):
        """Returns collection of attributes to read.

        Parameters:
            all: All items are returned even if they are read already.

        Returns:
            Collection of attributes to read."""
        attributes = []
        # LN is static and read only once.
        if all_ or not self.logical_name:
            attributes.append(1)
        # NetworkParameters
        if all_ or self.can_read(2):
            attributes.append(2)
        if self.__version > 0:
            # QualityOfService
            if all_ or self.can_read(3):
                attributes.append(3)
        return attributes

    getAttributeIndexToRead = _deprecated_method(
        get_attribute_index_to_read,
        "getAttributeIndexToRead",
        "get_attribute_index_to_read",
    )

    @_canonical_api("getNames", "get_names", "instance", {}, "method")
    def get_names(self):
        """Returns names of attribute indexes.

        Returns:"""
        return (
            _GXLocalizer.gettext("Logical name"),
            _GXLocalizer.gettext("Network parameters"),
            _GXLocalizer.gettext("Quality of service"),
        )

    getNames = _deprecated_method(get_names, "getNames", "get_names")

    @_canonical_api("getMethodNames", "get_method_names", "instance", {}, "method")
    def get_method_names(self):
        """Returns names of method indexes."""
        return [0]

    getMethodNames = _deprecated_method(
        get_method_names, "getMethodNames", "get_method_names"
    )

    @_canonical_api(
        "getAttributeCount", "get_attribute_count", "instance", {}, "method"
    )
    def get_attribute_count(self):
        """Returns amount of attributes.

        Returns:
            Count of attributes."""
        if self.__version == 0:
            return 2
        return 3

    getAttributeCount = _deprecated_method(
        get_attribute_count, "getAttributeCount", "get_attribute_count"
    )

    @_canonical_api("getMethodCount", "get_method_count", "instance", {}, "method")
    def get_method_count(self):
        """Returns amount of methods.

        Returns:"""
        return 0

    getMethodCount = _deprecated_method(
        get_method_count, "getMethodCount", "get_method_count"
    )

    @_canonical_api("getValue", "get_value", "instance", {}, "method")
    def get_value(self, settings, e):
        """Returns value of given attribute.

        Parameters:
            settings: DLMS settings.
            e: Get parameters.

        Returns:
            Value of the attribute index."""
        buff = GXByteBuffer()
        if e.index == 1:
            ret = _GXCommon.logical_name_to_bytes(self.logical_name)
        elif e.index == 2:
            _api_value(buff, "set_uint8", "setUInt8")(DataType.STRUCTURE)
            if self.__version == 0:
                _GXCommon.set_object_count(5, buff)
                _GXCommon.set_data(
                    settings, buff, DataType.UINT16, self.__networkParameters.t3402
                )
                _GXCommon.set_data(
                    settings, buff, DataType.UINT16, self.__networkParameters.t3412
                )
                _GXCommon.set_data(
                    settings,
                    buff,
                    DataType.UINT8,
                    _api_value(
                        self.__qualityOfService, "signal_quality", "signalQuality"
                    ),
                )
                _GXCommon.set_data(
                    settings,
                    buff,
                    DataType.UINT8,
                    _api_value(self.__qualityOfService, "signal_level", "signalLevel"),
                )
                _GXCommon.set_data(
                    settings,
                    buff,
                    DataType.INT8,
                    _api_value(
                        self.__networkParameters, "q_rxlev_min_ce", "qRxlevMinCE"
                    ),
                )
            else:
                _GXCommon.set_object_count(9, buff)
                _GXCommon.set_data(
                    settings, buff, DataType.UINT16, self.__networkParameters.t3402
                )
                _GXCommon.set_data(
                    settings, buff, DataType.UINT16, self.__networkParameters.t3412
                )
                _GXCommon.set_data(
                    settings,
                    buff,
                    DataType.UINT32,
                    self.__networkParameters.t3412ext2,
                )
                _GXCommon.set_data(
                    settings, buff, DataType.UINT16, self.__networkParameters.t3324
                )
                _GXCommon.set_data(
                    settings,
                    buff,
                    DataType.UINT32,
                    _api_value(self.__networkParameters, "te_drx", "teDRX"),
                )
                _GXCommon.set_data(
                    settings,
                    buff,
                    DataType.UINT16,
                    _api_value(self.__networkParameters, "t_ptw", "tPTW"),
                )
                _GXCommon.set_data(
                    settings,
                    buff,
                    DataType.INT8,
                    _api_value(self.__networkParameters, "q_rxlev_min", "qRxlevMin"),
                )
                _GXCommon.set_data(
                    settings,
                    buff,
                    DataType.INT8,
                    _api_value(
                        self.__networkParameters, "q_rxlev_min_ce", "qRxlevMinCE"
                    ),
                )
                _GXCommon.set_data(
                    settings,
                    buff,
                    DataType.INT8,
                    _api_value(
                        self.__networkParameters, "q_rx_lev_min_ce1", "qRxLevMinCE1"
                    ),
                )
            ret = buff.array()

        elif e.index == 3:
            if self.__version == 0:
                e.error = ErrorCode.READ_WRITE_DENIED
                return None
            else:
                _api_value(buff, "set_uint8", "setUInt8")(DataType.STRUCTURE)
                _GXCommon.set_object_count(4, buff)
                _GXCommon.set_data(
                    settings,
                    buff,
                    DataType.INT8,
                    _api_value(
                        self.__qualityOfService, "signal_quality", "signalQuality"
                    ),
                )
                _GXCommon.set_data(
                    settings,
                    buff,
                    DataType.INT8,
                    _api_value(self.__qualityOfService, "signal_level", "signalLevel"),
                )
                _GXCommon.set_data(
                    settings,
                    buff,
                    DataType.INT8,
                    _api_value(
                        self.__qualityOfService,
                        "signal_to_noise_ratio",
                        "signalToNoiseRatio",
                    ),
                )
                _GXCommon.set_data(
                    settings,
                    buff,
                    DataType.ENUM,
                    _api_value(
                        self.__qualityOfService,
                        "coverage_enhancement",
                        "coverageEnhancement",
                    ),
                )
                ret = buff.array()
        else:
            ret = None
            e.error = ErrorCode.READ_WRITE_DENIED
        return ret

    getValue = _deprecated_method(get_value, "getValue", "get_value")

    @_canonical_api("setValue", "set_value", "instance", {}, "method")
    def set_value(self, settings, e):
        """Set value of given attribute.

        Parameters:
            settings: DLMS settings.
            e: Set parameters."""
        if e.index == 1:
            self.logical_name = _GXCommon.to_logical_name(e.value)
        elif e.index == 2:
            s = e.value
            if self.__version == 0:
                self.__networkParameters.T3402 = s[0]
                self.__networkParameters.T3412 = s[1]
                _api_slot(
                    self.__qualityOfService, "signal_quality", "signalQuality"
                ).value = s[2]
                _api_slot(
                    self.__qualityOfService, "signal_level", "signalLevel"
                ).value = s[3]
                _api_slot(
                    self.__qualityOfService,
                    "signal_to_noise_ratio",
                    "signalToNoiseRatio",
                ).value = s[4]
            else:
                self.__networkParameters.t3402 = s[0]
                self.__networkParameters.t3412 = s[1]
                self.__networkParameters.t3412ext2 = s[2]
                self.__networkParameters.t3324 = s[3]
                _api_slot(self.__networkParameters, "te_drx", "teDRX").value = s[4]
                _api_slot(self.__networkParameters, "t_ptw", "tPTW").value = s[5]
                _api_slot(
                    self.__networkParameters, "q_rxlev_min", "qRxlevMin"
                ).value = s[6]
                _api_slot(
                    self.__networkParameters, "q_rxlev_min_ce", "qRxlevMinCE"
                ).value = s[7]
                _api_slot(
                    self.__networkParameters, "q_rx_lev_min_ce1", "qRxLevMinCE1"
                ).value = s[8]
        elif e.index == 3:
            if self.__version == 0:
                e.error = ErrorCode.READ_WRITE_DENIED
            else:
                s = e.value
                _api_slot(
                    self.__qualityOfService, "signal_quality", "signalQuality"
                ).value = s[0]
                _api_slot(
                    self.__qualityOfService, "signal_level", "signalLevel"
                ).value = s[1]
                _api_slot(
                    self.__qualityOfService,
                    "signal_to_noise_ratio",
                    "signalToNoiseRatio",
                ).value = s[2]
                _api_slot(
                    self.__qualityOfService,
                    "coverage_enhancement",
                    "coverageEnhancement",
                ).value = LteCoverageEnhancement(s[3])
        else:
            e.error = ErrorCode.READ_WRITE_DENIED

    setValue = _deprecated_method(set_value, "setValue", "set_value")

    @property
    @_canonical_api("networkParameters", "network_parameters", "instance", {}, "fget")
    def network_parameters(self):
        """Network parameters for the LTE network."""
        return self.__networkParameters

    @network_parameters.setter
    @_canonical_api("networkParameters", "network_parameters", "instance", {}, "fset")
    def network_parameters(self, value):
        """Execute the network parameters operation using the supplied protocol state."""
        self.__networkParameters = value

    networkParameters = _deprecated_property(
        network_parameters, "networkParameters", "network_parameters"
    )

    @property
    @_canonical_api("qualityOfService", "quality_of_service", "instance", {}, "fget")
    def quality_of_service(self):
        """Quality of service of the LTE network."""
        return self.__qualityOfService

    qualityOfService = _deprecated_property(
        quality_of_service, "qualityOfService", "quality_of_service"
    )

    @_canonical_api("getValues", "get_values", "instance", {}, "method")
    def get_values(self):
        """Returns attributes as an array.

        Returns:
            Collection of COSEM object values."""
        return (self.logical_name, self.__networkParameters, self.__qualityOfService)

    getValues = _deprecated_method(get_values, "getValues", "get_values")

    @_canonical_api("getDataType", "get_data_type", "instance", {}, "method")
    def get_data_type(self, index):
        """Returns device data type of selected attribute index.

        Parameters:
            index: Attribute index of the object.

        Returns:
            Device data type of the object."""
        if index == 1:
            return DataType.OCTET_STRING
        elif index in (2, 3):
            return DataType.STRUCTURE
        else:
            raise ValueError("GetDataType failed. Invalid attribute index.")

    getDataType = _deprecated_method(get_data_type, "getDataType", "get_data_type")

    def __init__(self, ln="0.0.25.11.0.255", sn=0):
        """
        Constructor.

            Parameters:
                ln: Logical Name of the object.
                sn: Short Name of the object.
        """
        GXDLMSObject.__init__(self, ObjectType.LTE_MONITORING, ln, sn)
        self.__version = 1
        self.__networkParameters = GXLteNetworkParameters()
        self.__qualityOfService = GXLteQualityOfService()

    def load(self, reader):
        """Restore COSEM attributes from the supplied Gurux XML reader."""
        self.__networkParameters.t3402 = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("T3402")
        self.__networkParameters.t3412 = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("T3412")
        self.__networkParameters.t3412ext2 = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("T3412ext2")
        self.__networkParameters.t3324 = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("T3324")
        _api_slot(self.__networkParameters, "te_drx", "teDRX").value = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("TeDRX")
        _api_slot(self.__networkParameters, "t_ptw", "tPTW").value = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("TPTW")
        _api_slot(self.__networkParameters, "q_rxlev_min", "qRxlevMin").value = (
            _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )("QRxlevMin")
        )
        _api_slot(self.__networkParameters, "q_rxlev_min_ce", "qRxlevMinCE").value = (
            _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )("QRxlevMinCE")
        )
        _api_slot(
            self.__networkParameters, "q_rx_lev_min_ce1", "qRxLevMinCE1"
        ).value = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )(
            "QRxLevMinCE1"
        )
        _api_slot(self.__qualityOfService, "signal_quality", "signalQuality").value = (
            _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )("SignalQuality")
        )
        _api_slot(self.__qualityOfService, "signal_level", "signalLevel").value = (
            _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )("SignalLevel")
        )
        _api_slot(
            self.__qualityOfService, "signal_to_noise_ratio", "signalToNoiseRatio"
        ).value = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )(
            "SignalToNoiseRatio"
        )
        _api_slot(
            self.__qualityOfService, "coverage_enhancement", "coverageEnhancement"
        ).value = LteCoverageEnhancement(
            _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )("CoverageEnhancement")
        )

    def save(self, writer):
        """Write the current COSEM attributes to the supplied Gurux XML writer."""
        _api_value(writer, "write_element_string", "writeElementString")(
            "T3402", self.__networkParameters.t3402
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "T3412", self.__networkParameters.t3412
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "T3412ext2", self.__networkParameters.t3412ext2
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "T3324", self.__networkParameters.t3324
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "TeDRX", _api_value(self.__networkParameters, "te_drx", "teDRX")
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "TPTW", _api_value(self.__networkParameters, "t_ptw", "tPTW")
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "QRxlevMin",
            _api_value(self.__networkParameters, "q_rxlev_min", "qRxlevMin"),
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "QRxlevMinCE",
            _api_value(self.__networkParameters, "q_rxlev_min_ce", "qRxlevMinCE"),
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "QRxLevMinCE1",
            _api_value(self.__networkParameters, "q_rx_lev_min_ce1", "qRxLevMinCE1"),
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "SignalQuality",
            _api_value(self.__qualityOfService, "signal_quality", "signalQuality"),
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "SignalLevel",
            _api_value(self.__qualityOfService, "signal_level", "signalLevel"),
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "SignalToNoiseRatio",
            _api_value(
                self.__qualityOfService, "signal_to_noise_ratio", "signalToNoiseRatio"
            ),
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "CoverageEnhancement",
            int(
                _api_value(
                    self.__qualityOfService,
                    "coverage_enhancement",
                    "coverageEnhancement",
                )
            ),
        )

    logical_name, logicalName = _migrated_attribute("logicalName", "logical_name")
