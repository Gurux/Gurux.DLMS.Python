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
"""Public protocol APIs for GXDLMSCommunicationPortProtection; obsolete spellings remain compatible."""

from .._api_migration import (
    _api_value,
    _canonical_api,
    _deprecated_method,
    _deprecated_property,
    _migrated_attribute,
)

from gurux_dlms.objects import GXDLMSData
from ..enums import ObjectType
from ..internal._GXCommon import _GXCommon
from .GXDLMSObject import GXDLMSObject
from .IGXDLMSBase import IGXDLMSBase
from ..enums import ErrorCode
from ..enums.DataType import DataType
from .enums.ProtectionMode import ProtectionMode
from .enums.ProtectionStatus import ProtectionStatus
from ..internal._GXLocalizer import _GXLocalizer


# pylint: disable=too-many-instance-attributes too-many-public-methods
class GXDLMSCommunicationPortProtection(GXDLMSObject, IGXDLMSBase):
    """
    Represents a DLMS/COSEM Communication Port Protection object that manages access control and lockout mechanisms
    for a communication port based on failed authentication attempts.


    This class provides configuration and status information for communication port protection,
    including lockout timing, allowed failed attempts, and the current protection status. It is typically used in
    metering or device management scenarios to prevent unauthorized access by disabling the port after a
    configurable number of failed attempts. The protection behavior can be customized using properties such as
    ProtectionMode, AllowedFailedAttempts, and SteepnessFactor. The associated port is referenced via the Port
    property.


    Online help:
    https://www.gurux.fi/Gurux.DLMS.Objects.GXDLMSCommunicationPortProtection
    """

    __protectionMode = ProtectionMode.LOCKED_ON_FAILED_ATTEMPTS
    __allowedFailedAttempts = 0
    __initialLockoutTime = 0
    __steepnessFactor = 1
    __maxLockoutTime = 0
    __port = None
    __protectionStatus = ProtectionStatus.UNLOCKED
    __failedAttempts = 0
    __cumulativeFailedAttempts = 0

    def invoke(self, settings, e):
        """See IGXDLMSBase.invoke."""
        if e.index == 1:
            self.__failedAttempts = 0
            if self.__protectionMode == ProtectionMode.LOCKED_ON_FAILED_ATTEMPTS:
                self.__protectionStatus = ProtectionStatus.UNLOCKED
        else:
            e.error = ErrorCode.READ_WRITE_DENIED

    @_canonical_api(
        "getAttributeIndexToRead",
        "get_attribute_index_to_read",
        "instance",
        {},
        "method",
    )
    def get_attribute_index_to_read(self, all_):
        """See IGXDLMSBase.getAttributeIndexToRead."""
        attributes = []
        # LN is static and read only once.
        if all_ or not self.logical_name:
            attributes.append(1)
        # ProtectionMode
        if all_ or self.can_read(2):
            attributes.append(2)
        # AllowedFailedAttempts
        if all_ or self.can_read(3):
            attributes.append(3)
        # InitialLockoutTime
        if all_ or self.can_read(4):
            attributes.append(4)
        # SteepnessFactor
        if all_ or self.can_read(5):
            attributes.append(5)
        # MaxLockoutTime
        if all_ or self.can_read(6):
            attributes.append(6)
        # Port
        if all_ or self.can_read(7):
            attributes.append(7)
        # ProtectionStatus
        if all_ or self.can_read(8):
            attributes.append(8)
        # FailedAttempts
        if all_ or self.can_read(9):
            attributes.append(9)
        # CumulativeFailedAttempts
        if all_ or self.can_read(10):
            attributes.append(10)
        return attributes

    getAttributeIndexToRead = _deprecated_method(
        get_attribute_index_to_read,
        "getAttributeIndexToRead",
        "get_attribute_index_to_read",
    )

    @_canonical_api("getNames", "get_names", "instance", {}, "method")
    def get_names(self):
        """See IGXDLMSBase.getNames."""
        return (
            _GXLocalizer.gettext("Logical name"),
            _GXLocalizer.gettext("Protection mode"),
            _GXLocalizer.gettext("Allowed failed attempts"),
            _GXLocalizer.gettext("Initial lockout time"),
            _GXLocalizer.gettext("Steepness factor"),
            _GXLocalizer.gettext("Max lockout time"),
            _GXLocalizer.gettext("Port"),
            _GXLocalizer.gettext("Protection status"),
            _GXLocalizer.gettext("Failed attempts"),
            _GXLocalizer.gettext("Cumulative failed attempts"),
        )

    getNames = _deprecated_method(get_names, "getNames", "get_names")

    @_canonical_api("getMethodNames", "get_method_names", "instance", {}, "method")
    def get_method_names(self):
        """See IGXDLMSBase.getMethodNames."""
        return "Reset"

    getMethodNames = _deprecated_method(
        get_method_names, "getMethodNames", "get_method_names"
    )

    @_canonical_api(
        "getAttributeCount", "get_attribute_count", "instance", {}, "method"
    )
    def get_attribute_count(self):
        """See IGXDLMSBase.getAttributeCount."""
        return 10

    getAttributeCount = _deprecated_method(
        get_attribute_count, "getAttributeCount", "get_attribute_count"
    )

    @_canonical_api("getMethodCount", "get_method_count", "instance", {}, "method")
    def get_method_count(self):
        """See IGXDLMSBase.getMethodCount."""
        return 1

    getMethodCount = _deprecated_method(
        get_method_count, "getMethodCount", "get_method_count"
    )

    @_canonical_api("getValue", "get_value", "instance", {}, "method")
    def get_value(self, settings, e):
        """See IGXDLMSBase.getValue."""
        if e.index == 1:
            ret = _GXCommon.logical_name_to_bytes(self.logical_name)
        elif e.index == 2:
            ret = self.__protectionMode
        elif e.index == 3:
            ret = self.__allowedFailedAttempts
        elif e.index == 4:
            ret = self.__initialLockoutTime
        elif e.index == 5:
            ret = self.__steepnessFactor
        elif e.index == 6:
            ret = self.__maxLockoutTime
        elif e.index == 7:
            if self.__port is None:
                ret = _GXCommon.logical_name_to_bytes(None)
            else:
                ret = _GXCommon.logical_name_to_bytes(
                    _api_value(self.__port, "logical_name", "logicalName")
                )
        elif e.index == 8:
            ret = self.__protectionStatus
        elif e.index == 9:
            ret = self.__failedAttempts
        elif e.index == 10:
            ret = self.__cumulativeFailedAttempts
        else:
            e.error = ErrorCode.READ_WRITE_DENIED
            ret = None
        return ret

    getValue = _deprecated_method(get_value, "getValue", "get_value")

    @_canonical_api("setValue", "set_value", "instance", {}, "method")
    def set_value(self, settings, e):
        """See IGXDLMSBase.setValue."""
        if e.index == 1:
            self.logical_name = _GXCommon.to_logical_name(e.value)
        elif e.index == 2:
            self.__protectionMode = ProtectionMode(int(e.value) & 0xFF)
        elif e.index == 3:
            self.__allowedFailedAttempts = int(e.value) & 0xFFFF
        elif e.index == 4:
            self.__initialLockoutTime = int(e.value) & 0xFFFFFFFF
        elif e.index == 5:
            self.__steepnessFactor = int(e.value) & 0xFF
        elif e.index == 6:
            self.__maxLockoutTime = int(e.value) & 0xFFFFFFFF
        elif e.index == 7:
            ln = _GXCommon.to_logical_name(e.value)
            self.__port = _api_value(settings.objects, "find_by_ln", "findByLN")(
                ObjectType.NONE, ln
            )
        elif e.index == 8:
            self.__protectionStatus = ProtectionStatus(int(e.value) & 0xFF)
        elif e.index == 9:
            self.__failedAttempts = int(e.value) & 0xFFFFFFFF
        elif e.index == 10:
            self.__cumulativeFailedAttempts = int(e.value) & 0xFFFFFFFF
        else:
            e.Error = ErrorCode.READ_WRITE_DENIED

    setValue = _deprecated_method(set_value, "setValue", "set_value")

    @property
    @_canonical_api("protectionMode", "protection_mode", "instance", {}, "fget")
    def protection_mode(self):
        """Controls the protection mode."""
        return self.__protectionMode

    @protection_mode.setter
    @_canonical_api("protectionMode", "protection_mode", "instance", {}, "fset")
    def protection_mode(self, value):
        """Execute the protection mode operation using the supplied protocol state."""
        self.__protectionMode = value

    protectionMode = _deprecated_property(
        protection_mode, "protectionMode", "protection_mode"
    )

    @property
    @_canonical_api(
        "allowedFailedAttempts", "allowed_failed_attempts", "instance", {}, "fget"
    )
    def allowed_failed_attempts(self):
        """Number of allowed failed communication attempts before port is disabled."""
        return self.__allowedFailedAttempts

    @allowed_failed_attempts.setter
    @_canonical_api(
        "allowedFailedAttempts", "allowed_failed_attempts", "instance", {}, "fset"
    )
    def allowed_failed_attempts(self, value):
        """Execute the allowed failed attempts operation using the supplied protocol state."""
        self.__allowedFailedAttempts = value

    allowedFailedAttempts = _deprecated_property(
        allowed_failed_attempts, "allowedFailedAttempts", "allowed_failed_attempts"
    )

    @property
    @_canonical_api(
        "initialLockoutTime", "initial_lockout_time", "instance", {}, "fget"
    )
    def initial_lockout_time(self):
        """The lockout time."""
        return self.__initialLockoutTime

    @initial_lockout_time.setter
    @_canonical_api(
        "initialLockoutTime", "initial_lockout_time", "instance", {}, "fset"
    )
    def initial_lockout_time(self, value):
        """Execute the initial lockout time operation using the supplied protocol state."""
        self.__initialLockoutTime = value

    initialLockoutTime = _deprecated_property(
        initial_lockout_time, "initialLockoutTime", "initial_lockout_time"
    )

    @property
    @_canonical_api("steepnessFactor", "steepness_factor", "instance", {}, "fget")
    def steepness_factor(self):
        """Holds a factor that controls how the lockout time is increased with
        each failed attempt."""
        return self.__steepnessFactor

    @steepness_factor.setter
    @_canonical_api("steepnessFactor", "steepness_factor", "instance", {}, "fset")
    def steepness_factor(self, value):
        """Execute the steepness factor operation using the supplied protocol state."""
        self.__steepnessFactor = value

    steepnessFactor = _deprecated_property(
        steepness_factor, "steepnessFactor", "steepness_factor"
    )

    @property
    @_canonical_api("maxLockoutTime", "max_lockout_time", "instance", {}, "fget")
    def max_lockout_time(self):
        """The lockout time."""
        return self.__maxLockoutTime

    @max_lockout_time.setter
    @_canonical_api("maxLockoutTime", "max_lockout_time", "instance", {}, "fset")
    def max_lockout_time(self, value):
        """Execute the max lockout time operation using the supplied protocol state."""
        self.__maxLockoutTime = value

    maxLockoutTime = _deprecated_property(
        max_lockout_time, "maxLockoutTime", "max_lockout_time"
    )

    @property
    def port(self):
        """
        The communication port being protected
        """
        return self.__port

    @port.setter
    def port(self, value):
        self.__port = value

    @property
    @_canonical_api("protectionStatus", "protection_status", "instance", {}, "fget")
    def protection_status(self):
        """Current protection status."""
        return self.__protectionStatus

    @protection_status.setter
    @_canonical_api("protectionStatus", "protection_status", "instance", {}, "fset")
    def protection_status(self, value):
        """Execute the protection status operation using the supplied protocol state."""
        self.__protectionStatus = value

    protectionStatus = _deprecated_property(
        protection_status, "protectionStatus", "protection_status"
    )

    @property
    @_canonical_api("failedAttempts", "failed_attempts", "instance", {}, "fget")
    def failed_attempts(self):
        """Failed attempts."""
        return self.__failedAttempts

    @failed_attempts.setter
    @_canonical_api("failedAttempts", "failed_attempts", "instance", {}, "fset")
    def failed_attempts(self, value):
        """Execute the failed attempts operation using the supplied protocol state."""
        self.__failedAttempts = value

    failedAttempts = _deprecated_property(
        failed_attempts, "failedAttempts", "failed_attempts"
    )

    @property
    @_canonical_api(
        "cumulativeFailedAttempts", "cumulative_failed_attempts", "instance", {}, "fget"
    )
    def cumulative_failed_attempts(self):
        """Total failed attempts."""
        return self.__cumulativeFailedAttempts

    @cumulative_failed_attempts.setter
    @_canonical_api(
        "cumulativeFailedAttempts", "cumulative_failed_attempts", "instance", {}, "fset"
    )
    def cumulative_failed_attempts(self, value):
        """Execute the cumulative failed attempts operation using the supplied protocol state."""
        self.__cumulativeFailedAttempts = value

    cumulativeFailedAttempts = _deprecated_property(
        cumulative_failed_attempts,
        "cumulativeFailedAttempts",
        "cumulative_failed_attempts",
    )

    def reset(self, client):
        """
        Resets failed attempts and current lockout time to zero.
        Protection status is set to unlocked.
        """
        return client.method(self, 1, 0)

    @_canonical_api("getValues", "get_values", "instance", {}, "method")
    def get_values(self):
        """See IGXDLMSBase.getValues."""
        return (
            self.logical_name,
            self.protection_mode,
            self.allowed_failed_attempts,
            self.initial_lockout_time,
            self.steepness_factor,
            self.max_lockout_time,
            self.port,
            self.protection_status,
            self.failed_attempts,
            self.cumulative_failed_attempts,
        )

    getValues = _deprecated_method(get_values, "getValues", "get_values")

    @_canonical_api("getDataType", "get_data_type", "instance", {}, "method")
    def get_data_type(self, index):
        """See IGXDLMSBase.getDataType."""
        if index == 1:
            ret = DataType.OCTET_STRING
        elif index == 2:
            ret = DataType.ENUM
        elif index == 3:
            ret = DataType.UINT16
        elif index == 4:
            ret = DataType.UINT32
        elif index == 5:
            ret = DataType.UINT8
        elif index == 6:
            ret = DataType.UINT32
        elif index == 7:
            ret = DataType.OCTET_STRING
        elif index == 8:
            ret = DataType.ENUM
        elif index == 9:
            ret = DataType.UINT32
        elif index == 10:
            ret = DataType.UINT32
        else:
            raise ValueError("getDataType failed. Invalid attribute index.")
        return ret

    getDataType = _deprecated_method(get_data_type, "getDataType", "get_data_type")

    def __init__(self, ln=None, sn=0):
        """
        Constructor.

        ln : Logical Name of the object.
        sn : Short Name of the object.
        """
        GXDLMSObject.__init__(self, ObjectType.COMMUNICATION_PORT_PROTECTION, ln, sn)

    def load(self, reader):
        """See IGXDLMSBase.load."""
        self.__protectionMode = ProtectionMode(
            _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )("ProtectionMode")
        )
        self.__allowedFailedAttempts = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("AllowedFailedAttempts")
        self.__initialLockoutTime = _api_value(
            reader, "read_element_content_as_long", "readElementContentAsLong"
        )("InitialLockoutTime")
        self.__steepnessFactor = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("SteepnessFactor")
        self.__maxLockoutTime = _api_value(
            reader, "read_element_content_as_long", "readElementContentAsLong"
        )("MaxLockoutTime")
        port = _api_value(
            reader, "read_element_content_as_string", "readElementContentAsString"
        )("Port")
        if not port:
            self.__port = None
        else:
            self.__port = _api_value(reader.objects, "find_by_ln", "findByLN")(
                ObjectType.NONE, port
            )
            # Save port object for data object if it's not loaded yet.
            if self.__port is None:
                self.__port = GXDLMSClient.create_object(ObjectType.DATA)
                self.__port.Version = 0
                self.__port.LogicalName = port

        self.__protectionStatus = ProtectionStatus(
            _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )("ProtectionStatus")
        )
        self.__failedAttempts = _api_value(
            reader, "read_element_content_as_long", "readElementContentAsLong"
        )("FailedAttempts")
        self.__cumulativeFailedAttempts = _api_value(
            reader, "read_element_content_as_long", "readElementContentAsLong"
        )("CumulativeFailedAttempts")

    def save(self, writer):
        """See IGXDLMSBase.save."""
        _api_value(writer, "write_element_string", "writeElementString")(
            "ProtectionMode", int(self.__protectionMode)
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "AllowedFailedAttempts", self.__allowedFailedAttempts
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "InitialLockoutTime", self.__initialLockoutTime
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "SteepnessFactor", self.__steepnessFactor
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "MaxLockoutTime", self.__maxLockoutTime
        )
        if self.__port is None:
            _api_value(writer, "write_element_string", "writeElementString")(
                "Port", "", 7
            )
        else:
            _api_value(writer, "write_element_string", "writeElementString")(
                "Port", self.__port.LogicalName, 7
            )

        _api_value(writer, "write_element_string", "writeElementString")(
            "ProtectionStatus", int(self.__protectionStatus), 8
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "FailedAttempts", self.__failedAttempts, 9
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "CumulativeFailedAttempts", self.__cumulativeFailedAttempts, 10
        )

    @_canonical_api("postLoad", "post_load", "instance", {}, "method")
    def post_load(self, reader):
        """See IGXDLMSBase.postLoad."""
        if isinstance(self.__port, GXDLMSData):
            self.__port = _api_value(reader.objects, "find_by_ln", "findByLN")(
                ObjectType.NONE, self.__port.LogicalName
            )

    postLoad = _deprecated_method(post_load, "postLoad", "post_load")

    logical_name, logicalName = _migrated_attribute("logicalName", "logical_name")
