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
"""Public protocol APIs for GXDLMSCredit; obsolete spellings remain compatible."""

from .._api_migration import (
    _api_value,
    _canonical_api,
    _deprecated_method,
    _migrated_attribute,
)

from .GXDLMSObject import GXDLMSObject
from .IGXDLMSBase import IGXDLMSBase
from ..enums import ErrorCode
from ..internal._GXCommon import _GXCommon
from ..GXDateTime import GXDateTime
from ..enums import ObjectType, DataType
from .enums import CreditConfiguration, CreditType, CreditStatus
from ..GXBitString import GXBitString
from ..internal._GXLocalizer import _GXLocalizer


# pylint: disable=too-many-instance-attributes
class GXDLMSCredit(GXDLMSObject, IGXDLMSBase):
    """
    Online help:
    http://www.gurux.fi/Gurux.DLMS.Objects.GXDLMSCredit
    """

    def __init__(self, ln="0.0.19.10.0.255", sn=0):
        """
        Constructor.

        ln : Logical Name of the object.
        sn : Short Name of the object.
        """
        GXDLMSObject.__init__(self, ObjectType.CREDIT, ln, sn)
        self.credit_configuration = CreditConfiguration.NONE
        self.type_ = CreditType.TOKEN
        self.status = CreditStatus.ENABLED
        self.current_credit_amount = 0
        self.priority = 0
        self.warning_threshold = 0
        self.limit = 0
        self.preset_credit_amount = 0
        self.credit_available_threshold = 0
        self.period = None

    @_canonical_api("getValues", "get_values", "instance", {}, "method")
    def get_values(self):
        """Return native COSEM attribute values in protocol index order."""
        return [
            self.logical_name,
            self.current_credit_amount,
            self.type_,
            self.priority,
            self.warning_threshold,
            self.limit,
            self.credit_configuration,
            self.status,
            self.preset_credit_amount,
            self.credit_available_threshold,
            self.period,
        ]

    getValues = _deprecated_method(get_values, "getValues", "get_values")

    @_canonical_api("updateAmount", "update_amount", "instance", {}, "method")
    def update_amount(self, client, value):
        """Adjusts the value of the current credit amount attribute."""
        return client.method(self, 1, value, DataType.INT32)

    updateAmount = _deprecated_method(update_amount, "updateAmount", "update_amount")

    @_canonical_api("setAmountToValue", "set_amount_to_value", "instance", {}, "method")
    def set_amount_to_value(self, client, value):
        """Sets the value of the current credit amount attribute."""
        return client.method(self, 2, value, DataType.INT32)

    setAmountToValue = _deprecated_method(
        set_amount_to_value, "setAmountToValue", "set_amount_to_value"
    )

    @_canonical_api("invokeCredit", "invoke_credit", "instance", {}, "method")
    def invoke_credit(self, client, value):
        """Adjusts the value of the current credit amount attribute."""
        return client.method(self, 3, value, DataType.UINT8)

    invokeCredit = _deprecated_method(invoke_credit, "invokeCredit", "invoke_credit")

    #
    # Returns collection of attributes to read.  If attribute is static and
    # already read or device is returned HW error it is not returned.
    #
    @_canonical_api(
        "getAttributeIndexToRead",
        "get_attribute_index_to_read",
        "instance",
        {},
        "method",
    )
    def get_attribute_index_to_read(self, all_):
        """Select readable attributes using the access flags and prior read state."""
        attributes = []
        #  LN is static and read only once.
        if all_ or not self.logical_name:
            attributes.append(1)
        #  CurrentCreditAmount
        if all_ or self.can_read(2):
            attributes.append(2)
        #  Type
        if all_ or self.can_read(3):
            attributes.append(3)
        #  Priority
        if all_ or self.can_read(4):
            attributes.append(4)
        #  WarningThreshold
        if all_ or self.can_read(5):
            attributes.append(5)
        #  Limit
        if all_ or self.can_read(6):
            attributes.append(6)
        #  creditConfiguration
        if all_ or self.can_read(7):
            attributes.append(7)
        #  Status
        if all_ or self.can_read(8):
            attributes.append(8)
        #  PresetCreditAmount
        if all_ or self.can_read(9):
            attributes.append(9)
        #  CreditAvailableThreshold
        if all_ or self.can_read(10):
            attributes.append(10)
        #  Period
        if all_ or self.can_read(11):
            attributes.append(11)
        return attributes

    getAttributeIndexToRead = _deprecated_method(
        get_attribute_index_to_read,
        "getAttributeIndexToRead",
        "get_attribute_index_to_read",
    )

    #
    # Returns amount of attributes.
    #
    @_canonical_api(
        "getAttributeCount", "get_attribute_count", "instance", {}, "method"
    )
    def get_attribute_count(self):
        """Return the number of attributes supported by this object version."""
        return 11

    getAttributeCount = _deprecated_method(
        get_attribute_count, "getAttributeCount", "get_attribute_count"
    )

    #
    # Returns amount of methods.
    #
    @_canonical_api("getMethodCount", "get_method_count", "instance", {}, "method")
    def get_method_count(self):
        """Return the number of methods supported by this object version."""
        return 3

    getMethodCount = _deprecated_method(
        get_method_count, "getMethodCount", "get_method_count"
    )

    @_canonical_api("getNames", "get_names", "instance", {}, "method")
    def get_names(self):
        """Return display labels in COSEM attribute-index order."""
        return (
            _GXLocalizer.gettext("Logical name"),
            _GXLocalizer.gettext("Current credit amount"),
            _GXLocalizer.gettext("Type"),
            _GXLocalizer.gettext("Priority"),
            _GXLocalizer.gettext("Warning threshold"),
            _GXLocalizer.gettext("Limit"),
            _GXLocalizer.gettext("Credit configuration"),
            _GXLocalizer.gettext("Status"),
            _GXLocalizer.gettext("Preset credit amount"),
            _GXLocalizer.gettext("Credit available threshold"),
            _GXLocalizer.gettext("Period"),
        )

    getNames = _deprecated_method(get_names, "getNames", "get_names")

    @_canonical_api("getMethodNames", "get_method_names", "instance", {}, "method")
    def get_method_names(self):
        """Return display labels in COSEM method-index order."""
        return (
            _GXLocalizer.gettext("Update amount"),
            _GXLocalizer.gettext("Set amount to value"),
            _GXLocalizer.gettext("Invoke credit"),
        )

    getMethodNames = _deprecated_method(
        get_method_names, "getMethodNames", "get_method_names"
    )

    @_canonical_api("getDataType", "get_data_type", "instance", {}, "method")
    def get_data_type(self, index):
        """Return the DLMS wire type of the requested attribute or value."""
        if index == 1:
            ret = DataType.OCTET_STRING
        elif index == 2:
            ret = DataType.INT32
        elif index == 3:
            ret = DataType.ENUM
        elif index == 4:
            ret = DataType.UINT8
        elif index == 5:
            ret = DataType.INT32
        elif index == 6:
            ret = DataType.INT32
        elif index == 7:
            ret = DataType.BITSTRING
        elif index == 8:
            ret = DataType.ENUM
        elif index == 9:
            ret = DataType.INT32
        elif index == 10:
            ret = DataType.INT32
        elif index == 11:
            ret = DataType.OCTET_STRING
        else:
            raise ValueError("getDataType failed. Invalid attribute index.")
        return ret

    getDataType = _deprecated_method(get_data_type, "getDataType", "get_data_type")

    #
    # Returns value of given attribute.
    #
    @_canonical_api("getValue", "get_value", "instance", {}, "method")
    def get_value(self, settings, e):
        # pylint: disable=bad-option-value,redefined-variable-type
        """Read the requested COSEM attribute and report invalid access in the event."""
        if e.index == 1:
            ret = _GXCommon.logical_name_to_bytes(self.logical_name)
        elif e.index == 2:
            ret = self.current_credit_amount
        elif e.index == 3:
            ret = self.type_
        elif e.index == 4:
            ret = self.priority
        elif e.index == 5:
            ret = self.warning_threshold
        elif e.index == 6:
            ret = self.limit
        elif e.index == 7:
            ret = GXBitString(self.credit_configuration, 5)
        elif e.index == 8:
            ret = self.status
        elif e.index == 9:
            ret = self.preset_credit_amount
        elif e.index == 10:
            ret = self.credit_available_threshold
        elif e.index == 11:
            ret = self.period
        else:
            e.error = ErrorCode.READ_WRITE_DENIED
            ret = None
        return ret

    getValue = _deprecated_method(get_value, "getValue", "get_value")

    #
    # Set value of given attribute.
    #
    @_canonical_api("setValue", "set_value", "instance", {}, "method")
    def set_value(self, settings, e):
        """Assign a decoded COSEM attribute and report invalid access in the event."""
        if e.index == 1:
            self.logical_name = _GXCommon.to_logical_name(e.value)
        elif e.index == 2:
            self.current_credit_amount = e.value
        elif e.index == 3:
            self.type_ = e.value
        elif e.index == 4:
            self.priority = e.value
        elif e.index == 5:
            self.warning_threshold = e.value
        elif e.index == 6:
            self.limit = e.value
        elif e.index == 7:
            self.credit_configuration = CreditConfiguration(
                _api_value(e.value, "to_integer", "toInteger")()
            )
        elif e.index == 8:
            self.status = e.value
        elif e.index == 9:
            self.preset_credit_amount = e.value
        elif e.index == 10:
            self.credit_available_threshold = e.value
        elif e.index == 11:
            if e.value is None:
                self.period = GXDateTime()
            else:
                tmp = None
                if isinstance(e.value, bytearray):
                    tmp = _GXCommon.change_type(settings, e.value, DataType.DATETIME)
                else:
                    tmp = e.value
                self.period = tmp
        else:
            e.error = ErrorCode.READ_WRITE_DENIED

    setValue = _deprecated_method(set_value, "setValue", "set_value")

    def load(self, reader):
        """Restore COSEM attributes from the supplied Gurux XML reader."""
        self.current_credit_amount = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("CurrentCreditAmount")
        self.type_ = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("Type")
        self.priority = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("Priority")
        self.warning_threshold = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("WarningThreshold")
        self.limit = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("Limit")
        self.credit_configuration = CreditConfiguration(
            _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )("CreditConfiguration")
        )
        self.status = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("Status")
        self.preset_credit_amount = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("PresetCreditAmount")
        self.credit_available_threshold = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("CreditAvailableThreshold")
        self.period = _api_value(
            reader, "read_element_content_as_date_time", "readElementContentAsDateTime"
        )("Period")

    def save(self, writer):
        """Write the current COSEM attributes to the supplied Gurux XML writer."""
        _api_value(writer, "write_element_string", "writeElementString")(
            "CurrentCreditAmount", self.current_credit_amount
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "Type", int(self.type_)
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "Priority", self.priority
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "WarningThreshold", self.warning_threshold
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "Limit", self.limit
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "CreditConfiguration", int(self.credit_configuration)
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "Status", int(self.status)
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "PresetCreditAmount", self.preset_credit_amount
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "CreditAvailableThreshold", self.credit_available_threshold
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "Period", self.period
        )

    credit_available_threshold, creditAvailableThreshold = _migrated_attribute(
        "creditAvailableThreshold", "credit_available_threshold"
    )
    credit_configuration, creditConfiguration = _migrated_attribute(
        "creditConfiguration", "credit_configuration"
    )
    current_credit_amount, currentCreditAmount = _migrated_attribute(
        "currentCreditAmount", "current_credit_amount"
    )
    logical_name, logicalName = _migrated_attribute("logicalName", "logical_name")
    preset_credit_amount, presetCreditAmount = _migrated_attribute(
        "presetCreditAmount", "preset_credit_amount"
    )
    warning_threshold, warningThreshold = _migrated_attribute(
        "warningThreshold", "warning_threshold"
    )
