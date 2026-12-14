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
"""Public protocol APIs for GXxDLMSContextType; obsolete spellings remain compatible."""

from .._api_migration import (
    _api_slot,
    _api_value,
    _canonical_api,
    _deprecated_method,
    _deprecated_property,
    _migrated_attribute,
)


from ..enums import Conformance
from ..GXByteBuffer import GXByteBuffer


# pylint: disable=too-many-instance-attributes,too-few-public-methods, useless-object-inheritance
class GXxDLMSContextType(object):
    #
    # Constructor.
    #
    """Protocol state and operations for GXxDLMSContextType."""

    def __init__(self):
        # Server settings.
        """Initialize independent protocol state using the supplied configuration."""
        self.__settings = None
        # Conformance.
        self.__conformance = Conformance.NONE
        # Maximum receive PDU size.
        self.__maxReceivePduSize = 0
        # Maximum Send PDU size.
        self.__maxSendPduSize = 0
        # DLMS Version Number.
        self.__dlmsVersionNumber = 6
        # Quality Of Service.
        self.quality_of_service = 0
        # CypheringInfo.
        self.cyphering_info = bytearray()

    @_canonical_api("getConformance", "get_conformance", "instance", {}, "method")
    def get_conformance(self):
        """Return the current conformance value."""
        if self.__settings:
            return _api_value(
                self.__settings, "proposed_conformance", "proposedConformance"
            )
        return self.__conformance

    getConformance = _deprecated_method(
        get_conformance, "getConformance", "get_conformance"
    )

    @_canonical_api("setConformance", "set_conformance", "instance", {}, "method")
    def set_conformance(self, value):
        """Update the configured conformance value."""
        if self.__settings:
            _api_slot(
                self.__settings, "proposed_conformance", "proposedConformance"
            ).value = value
        self.__conformance = value

    setConformance = _deprecated_method(
        set_conformance, "setConformance", "set_conformance"
    )

    @_canonical_api(
        "getMaxReceivePduSize", "get_max_receive_pdu_size", "instance", {}, "method"
    )
    def get_max_receive_pdu_size(self):
        """Return the current max receive pdu size value."""
        if self.__settings:
            return _api_value(
                self.__settings, "max_server_pdu_size", "maxServerPDUSize"
            )
        return self.__maxReceivePduSize

    getMaxReceivePduSize = _deprecated_method(
        get_max_receive_pdu_size, "getMaxReceivePduSize", "get_max_receive_pdu_size"
    )

    @_canonical_api(
        "setMaxReceivePduSize", "set_max_receive_pdu_size", "instance", {}, "method"
    )
    def set_max_receive_pdu_size(self, value):
        """Update the configured max receive pdu size value."""
        if self.__settings:
            _api_slot(
                self.__settings, "max_server_pdu_size", "maxServerPDUSize"
            ).value = value
        self.__maxReceivePduSize = value

    setMaxReceivePduSize = _deprecated_method(
        set_max_receive_pdu_size, "setMaxReceivePduSize", "set_max_receive_pdu_size"
    )

    @_canonical_api(
        "getMaxSendPduSize", "get_max_send_pdu_size", "instance", {}, "method"
    )
    def get_max_send_pdu_size(self):
        """Return the current max send pdu size value."""
        if self.__settings:
            return _api_value(
                self.__settings, "max_server_pdu_size", "maxServerPDUSize"
            )
        return self.__maxSendPduSize

    getMaxSendPduSize = _deprecated_method(
        get_max_send_pdu_size, "getMaxSendPduSize", "get_max_send_pdu_size"
    )

    @_canonical_api(
        "setMaxSendPduSize", "set_max_send_pdu_size", "instance", {}, "method"
    )
    def set_max_send_pdu_size(self, value):
        """Update the configured max send pdu size value."""
        if self.__settings:
            _api_slot(
                self.__settings, "max_server_pdu_size", "maxServerPDUSize"
            ).value = value
        self.__maxSendPduSize = value

    setMaxSendPduSize = _deprecated_method(
        set_max_send_pdu_size, "setMaxSendPduSize", "set_max_send_pdu_size"
    )

    @_canonical_api(
        "getDlmsVersionNumber", "get_dlms_version_number", "instance", {}, "method"
    )
    def get_dlms_version_number(self):
        """Return the current dlms version number value."""
        if self.__settings:
            return _api_value(
                self.__settings, "dlms_version_number", "dlmsVersionNumber"
            )
        return self.__dlmsVersionNumber

    getDlmsVersionNumber = _deprecated_method(
        get_dlms_version_number, "getDlmsVersionNumber", "get_dlms_version_number"
    )

    @_canonical_api(
        "setDlmsVersionNumber", "set_dlms_version_number", "instance", {}, "method"
    )
    def set_dlms_version_number(self, value):
        """Update the configured dlms version number value."""
        if self.__settings:
            _api_slot(
                self.__settings, "dlms_version_number", "dlmsVersionNumber"
            ).value = value
        self.__dlmsVersionNumber = value

    setDlmsVersionNumber = _deprecated_method(
        set_dlms_version_number, "setDlmsVersionNumber", "set_dlms_version_number"
    )

    # Conformance
    conformance = property(get_conformance, set_conformance)

    max_receive_pdu_size = property(get_max_receive_pdu_size, set_max_receive_pdu_size)

    maxReceivePduSize = _deprecated_property(
        max_receive_pdu_size, "maxReceivePduSize", "max_receive_pdu_size"
    )

    max_send_pdu_size = property(get_max_send_pdu_size, set_max_send_pdu_size)

    maxSendPduSize = _deprecated_property(
        max_send_pdu_size, "maxSendPduSize", "max_send_pdu_size"
    )

    dlms_version_number = property(get_dlms_version_number, set_dlms_version_number)

    dlmsVersionNumber = _deprecated_property(
        dlms_version_number, "dlmsVersionNumber", "dlms_version_number"
    )

    def __str__(self):
        """Return the existing textual representation of this protocol value."""
        str_ = str(self.conformance) + " " + str(self.max_receive_pdu_size) + " "
        str_ += str(self.max_send_pdu_size) + " " + str(self.dlms_version_number) + " "
        str_ += (
            str(self.quality_of_service)
            + " "
            + GXByteBuffer.hex(self.cyphering_info, True)
        )
        return str_

    cyphering_info, cypheringInfo = _migrated_attribute(
        "cypheringInfo", "cyphering_info"
    )
    quality_of_service, qualityOfService = _migrated_attribute(
        "qualityOfService", "quality_of_service"
    )

