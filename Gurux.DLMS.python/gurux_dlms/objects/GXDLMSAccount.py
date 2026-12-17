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
"""Public protocol APIs for GXDLMSAccount; obsolete spellings remain compatible."""

from .._api_migration import (
    _api_slot,
    _api_value,
    _canonical_api,
    _deprecated_method,
    _migrated_attribute,
)


from .GXDLMSObject import GXDLMSObject
from .IGXDLMSBase import IGXDLMSBase
from ..enums import ErrorCode
from ..enums import ObjectType, DataType
from ..internal._GXCommon import _GXCommon
from ..GXByteBuffer import GXByteBuffer
from ..GXDateTime import GXDateTime
from .enums import (
    PaymentMode,
    AccountStatus,
    AccountCreditStatus,
    CreditCollectionConfiguration,
)
from .GXCurrency import GXCurrency
from .GXTokenGatewayConfiguration import GXTokenGatewayConfiguration
from .GXCreditChargeConfiguration import GXCreditChargeConfiguration
from ..GXBitString import GXBitString
from ..internal._GXLocalizer import _GXLocalizer


# pylint: disable=too-many-instance-attributes
class GXDLMSAccount(GXDLMSObject, IGXDLMSBase):
    """
    Online help:
    http://www.gurux.fi/Gurux.DLMS.Objects.GXDLMSAccount
    """

    def __init__(self, ln="0.0.19.0.0.255", sn=0):
        """
        Constructor.

        ln : Logical Name of the object.
        sn : Short Name of the object.
        """
        GXDLMSObject.__init__(self, ObjectType.ACCOUNT, ln, sn)
        self.payment_mode = PaymentMode.CREDIT
        self.account_status = AccountStatus.NEW_INACTIVE_ACCOUNT
        self.credit_references = []
        self.charge_references = []
        self.credit_charge_configurations = []
        self.token_gateway_configurations = []
        self.currency = GXCurrency()
        self.current_credit_in_use = 0
        self.current_credit_status = AccountCreditStatus.IN_CREDIT
        self.available_credit = 0
        self.amount_to_clear = 0
        self.clearance_threshold = 0
        self.aggregated_debt = 0
        self.account_activation_time = None
        self.account_closure_time = None
        self.low_credit_threshold = 0
        self.next_credit_available_threshold = 0
        self.max_provision = 0
        self.max_provision_period = 0

    @_canonical_api("getValues", "get_values", "instance", {}, "method")
    def get_values(self):
        """Return native COSEM attribute values in protocol index order."""
        return [
            self.logical_name,
            [self.payment_mode, self.account_status],
            self.current_credit_in_use,
            self.current_credit_status,
            self.available_credit,
            self.amount_to_clear,
            self.clearance_threshold,
            self.aggregated_debt,
            self.credit_references,
            self.charge_references,
            self.credit_charge_configurations,
            self.token_gateway_configurations,
            self.account_activation_time,
            self.account_closure_time,
            self.currency,
            self.low_credit_threshold,
            self.next_credit_available_threshold,
            self.max_provision,
            self.max_provision_period,
        ]

    getValues = _deprecated_method(get_values, "getValues", "get_values")

    def activate(self, client):
        """Activate account."""
        return client.method(self, 1, 0, DataType.INT8)

    def close(self, client):
        """Close account."""
        return client.method(self, 2, 0, DataType.INT8)

    def reset(self, client):
        """Reset account."""
        return client.method(self, 3, 0, DataType.INT8)

    #
    # Returns collection of attributes to read.  If attribute is static
    #      and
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
        #  PaymentMode, AccountStatus
        if all_ or self.can_read(2):
            attributes.append(2)
        #  CurrentCreditInUse
        if all_ or self.can_read(3):
            attributes.append(3)
        #  CurrentCreditStatus
        if all_ or self.can_read(4):
            attributes.append(4)
        #  AvailableCredit
        if all_ or self.can_read(5):
            attributes.append(5)
        #  AmountToClear
        if all_ or self.can_read(6):
            attributes.append(6)
        #  ClearanceThreshold
        if all_ or self.can_read(7):
            attributes.append(7)
        #  AggregatedDebt
        if all_ or self.can_read(8):
            attributes.append(8)
        #  CreditReferences
        if all_ or self.can_read(9):
            attributes.append(9)
        #  ChargeReferences
        if all_ or self.can_read(10):
            attributes.append(10)
        #  CreditChargeConfigurations
        if all_ or self.can_read(11):
            attributes.append(11)
        #  TokenGatewayConfigurations
        if all_ or self.can_read(12):
            attributes.append(12)
        #  AccountActivationTime
        if all_ or self.can_read(13):
            attributes.append(13)
        #  AccountClosureTime
        if all_ or self.can_read(14):
            attributes.append(14)
        #  Currency
        if all_ or self.can_read(15):
            attributes.append(15)
        #  LowCreditThreshold
        if all_ or self.can_read(16):
            attributes.append(16)
        #  NextCreditAvailableThreshold
        if all_ or self.can_read(17):
            attributes.append(17)
        #  MaxProvision
        if all_ or self.can_read(18):
            attributes.append(18)
        #  MaxProvisionPeriod
        if all_ or self.can_read(19):
            attributes.append(19)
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
        return 19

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

    #
    # Returns names of attribute indexes.
    #
    @_canonical_api("getNames", "get_names", "instance", {}, "method")
    def get_names(self):
        """Return display labels in COSEM attribute-index order."""
        return (
            _GXLocalizer.gettext("Logical Name"),
            _GXLocalizer.gettext("Payment mode"),
            _GXLocalizer.gettext("Current credit in use"),
            _GXLocalizer.gettext("Current credit status"),
            _GXLocalizer.gettext("Available credit"),
            _GXLocalizer.gettext("Amount to clear"),
            _GXLocalizer.gettext("Clearance threshold"),
            _GXLocalizer.gettext("Aggregated debt"),
            _GXLocalizer.gettext("Credit references"),
            _GXLocalizer.gettext("Charge references"),
            _GXLocalizer.gettext("Credit charge configurations"),
            _GXLocalizer.gettext("Tokengateway configurations"),
            _GXLocalizer.gettext("Account activation time"),
            _GXLocalizer.gettext("Account closure time"),
            _GXLocalizer.gettext("Currency"),
            _GXLocalizer.gettext("Low credit threshold"),
            _GXLocalizer.gettext("Next credit available threshold"),
            _GXLocalizer.gettext("Max provision"),
            _GXLocalizer.gettext("Max provisionPeriod"),
        )

    getNames = _deprecated_method(get_names, "getNames", "get_names")

    #
    # Returns method names.
    #
    @_canonical_api("getMethodNames", "get_method_names", "instance", {}, "method")
    def get_method_names(self):
        """Return display labels in COSEM method-index order."""
        return (
            _GXLocalizer.gettext("Activate account"),
            _GXLocalizer.gettext("Close account"),
            _GXLocalizer.gettext("Reset account"),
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
            ret = DataType.STRUCTURE
        elif index == 3:
            ret = DataType.UINT8
        elif index == 4:
            ret = DataType.BITSTRING
        elif index == 5:
            ret = DataType.INT32
        elif index == 6:
            ret = DataType.INT32
        elif index == 7:
            ret = DataType.INT32
        elif index == 8:
            ret = DataType.INT32
        elif index == 9:
            ret = DataType.ARRAY
        elif index == 10:
            ret = DataType.ARRAY
        elif index == 11:
            ret = DataType.ARRAY
        elif index == 12:
            ret = DataType.ARRAY
        elif index == 13:
            ret = DataType.OCTET_STRING
        elif index == 14:
            ret = DataType.OCTET_STRING
        elif index == 15:
            ret = DataType.STRUCTURE
        elif index == 16:
            ret = DataType.INT32
        elif index == 17:
            ret = DataType.INT32
        elif index == 18:
            ret = DataType.UINT16
        elif index == 19:
            ret = DataType.INT32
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
            bb = GXByteBuffer()
            _api_value(bb, "set_uint8", "setUInt8")(DataType.STRUCTURE)
            _api_value(bb, "set_uint8", "setUInt8")(2)
            _api_value(bb, "set_uint8", "setUInt8")(DataType.ENUM)
            _api_value(bb, "set_uint8", "setUInt8")(self.payment_mode)
            _api_value(bb, "set_uint8", "setUInt8")(DataType.ENUM)
            _api_value(bb, "set_uint8", "setUInt8")(self.account_status)
            ret = bb.array()
        elif e.index == 3:
            ret = self.current_credit_in_use
        elif e.index == 4:
            ret = GXBitString(self.current_credit_status, 8)
        elif e.index == 5:
            ret = self.available_credit
        elif e.index == 6:
            ret = self.amount_to_clear
        elif e.index == 7:
            ret = self.clearance_threshold
        elif e.index == 8:
            ret = self.aggregated_debt
        elif e.index == 9:
            bb = GXByteBuffer()
            _api_value(bb, "set_uint8", "setUInt8")(DataType.ARRAY)
            if not self.credit_references:
                _api_value(bb, "set_uint8", "setUInt8")(0)
            else:
                _GXCommon.set_object_count(len(self.credit_references), bb)
                for it in self.credit_references:
                    _api_value(bb, "set_uint8", "setUInt8")(DataType.OCTET_STRING)
                    _api_value(bb, "set_uint8", "setUInt8")(6)
                    bb.set(_GXCommon.logical_name_to_bytes(it))
            ret = bb.array()
        elif e.index == 10:
            bb = GXByteBuffer()
            _api_value(bb, "set_uint8", "setUInt8")(DataType.ARRAY)
            if not self.charge_references:
                _api_value(bb, "set_uint8", "setUInt8")(0)
            else:
                _GXCommon.set_object_count(len(self.charge_references), bb)
                for it in self.charge_references:
                    _api_value(bb, "set_uint8", "setUInt8")(DataType.OCTET_STRING)
                    _api_value(bb, "set_uint8", "setUInt8")(6)
                    bb.set(_GXCommon.logical_name_to_bytes(it))
            ret = bb.array()
        elif e.index == 11:
            bb = GXByteBuffer()
            _api_value(bb, "set_uint8", "setUInt8")(DataType.ARRAY)
            if not self.credit_charge_configurations:
                _api_value(bb, "set_uint8", "setUInt8")(0)
            else:
                _GXCommon.set_object_count(len(self.credit_charge_configurations), bb)
                for it in self.credit_charge_configurations:
                    _api_value(bb, "set_uint8", "setUInt8")(DataType.STRUCTURE)
                    _api_value(bb, "set_uint8", "setUInt8")(3)
                    _api_value(bb, "set_uint8", "setUInt8")(DataType.OCTET_STRING)
                    _api_value(bb, "set_uint8", "setUInt8")(6)
                    bb.set(
                        _GXCommon.logical_name_to_bytes(
                            _api_value(it, "credit_reference", "creditReference")
                        )
                    )
                    _api_value(bb, "set_uint8", "setUInt8")(DataType.OCTET_STRING)
                    _api_value(bb, "set_uint8", "setUInt8")(6)
                    bb.set(
                        _GXCommon.logical_name_to_bytes(
                            _api_value(it, "charge_reference", "chargeReference")
                        )
                    )
                    _GXCommon.set_data(
                        settings,
                        bb,
                        DataType.BITSTRING,
                        GXBitString(
                            _api_value(
                                it,
                                "collection_configuration",
                                "collectionConfiguration",
                            ),
                            3,
                        ),
                    )
            ret = bb.array()
        elif e.index == 12:
            bb = GXByteBuffer()
            _api_value(bb, "set_uint8", "setUInt8")(DataType.ARRAY)
            if not self.token_gateway_configurations:
                _api_value(bb, "set_uint8", "setUInt8")(0)
            else:
                _GXCommon.set_object_count(len(self.token_gateway_configurations), bb)
                for it in self.token_gateway_configurations:
                    _api_value(bb, "set_uint8", "setUInt8")(DataType.STRUCTURE)
                    _api_value(bb, "set_uint8", "setUInt8")(2)
                    _api_value(bb, "set_uint8", "setUInt8")(DataType.OCTET_STRING)
                    _api_value(bb, "set_uint8", "setUInt8")(6)
                    bb.set(
                        _GXCommon.logical_name_to_bytes(
                            _api_value(it, "credit_reference", "creditReference")
                        )
                    )
                    _api_value(bb, "set_uint8", "setUInt8")(DataType.UINT8)
                    _api_value(bb, "set_uint8", "setUInt8")(
                        _api_value(it, "token_proportion", "tokenProportion")
                    )
            ret = bb.array()
        elif e.index == 13:
            ret = self.account_activation_time
        elif e.index == 14:
            ret = self.account_closure_time
        elif e.index == 15:
            bb = GXByteBuffer()
            _api_value(bb, "set_uint8", "setUInt8")(DataType.STRUCTURE)
            _api_value(bb, "set_uint8", "setUInt8")(3)
            _GXCommon.set_data(settings, bb, DataType.STRING_UTF8, self.currency.name)
            _GXCommon.set_data(settings, bb, DataType.INT8, self.currency.scale)
            _GXCommon.set_data(settings, bb, DataType.ENUM, self.currency.unit)
            ret = bb.array()
        elif e.index == 16:
            ret = self.low_credit_threshold
        elif e.index == 17:
            ret = self.next_credit_available_threshold
        elif e.index == 18:
            ret = self.max_provision
        elif e.index == 19:
            ret = self.max_provision_period
        else:
            ret = None
            e.error = ErrorCode.READ_WRITE_DENIED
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
            self.payment_mode = e.value[0]
            self.account_status = e.value[1]
        elif e.index == 3:
            self.current_credit_in_use = e.value
        elif e.index == 4:
            self.current_credit_status = AccountCreditStatus(
                _api_value(e.value, "to_integer", "toInteger")()
            )
        elif e.index == 5:
            self.available_credit = e.value
        elif e.index == 6:
            self.amount_to_clear = e.value
        elif e.index == 7:
            self.clearance_threshold = e.value
        elif e.index == 8:
            self.aggregated_debt = e.value
        elif e.index == 9:
            self.credit_references = []
            if e.value:
                for it in e.value:
                    self.credit_references.append(_GXCommon.to_logical_name(it))
        elif e.index == 10:
            self.charge_references = []
            if e.value:
                for it in e.value:
                    self.charge_references.append(_GXCommon.to_logical_name(it))
        elif e.index == 11:
            # pylint: disable=bad-option-value,redefined-variable-type
            self.credit_charge_configurations = []
            if e.value:
                for it in e.value:
                    item = GXCreditChargeConfiguration()
                    _api_slot(item, "credit_reference", "creditReference").value = (
                        _GXCommon.to_logical_name(it[0])
                    )
                    _api_slot(item, "charge_reference", "chargeReference").value = (
                        _GXCommon.to_logical_name(it[1])
                    )
                    _api_slot(
                        item, "collection_configuration", "collectionConfiguration"
                    ).value = CreditCollectionConfiguration(
                        _api_value(it[2], "to_integer", "toInteger")()
                    )
                    self.credit_charge_configurations.append(item)
        elif e.index == 12:
            # pylint: disable=bad-option-value,redefined-variable-type
            self.token_gateway_configurations = []
            if e.value:
                for it in e.value:
                    item = GXTokenGatewayConfiguration()
                    _api_slot(item, "credit_reference", "creditReference").value = (
                        _GXCommon.to_logical_name(it[0])
                    )
                    _api_slot(item, "token_proportion", "tokenProportion").value = it[1]
                    self.token_gateway_configurations.append(item)
        elif e.index == 13:
            if not e.value:
                self.account_activation_time = GXDateTime()
            else:
                tmp = None
                if isinstance(e.value, bytearray):
                    tmp = _GXCommon.change_type(settings, e.value, DataType.DATETIME)
                else:
                    tmp = e.value
                self.account_activation_time = tmp
        elif e.index == 14:
            if not e.value:
                self.account_closure_time = GXDateTime()
            else:
                tmp = None
                if isinstance(e.value, bytearray):
                    tmp = _GXCommon.change_type(settings, e.value, DataType.DATETIME)
                else:
                    tmp = e.value
                self.account_closure_time = tmp
        elif e.index == 15:
            tmp = e.value
            self.currency.name = str(tmp[0])
            self.currency.scale = tmp[1]
            self.currency.unit = tmp[2]
        elif e.index == 16:
            self.low_credit_threshold = e.value
        elif e.index == 17:
            self.next_credit_available_threshold = e.value
        elif e.index == 18:
            self.max_provision = e.value
        elif e.index == 19:
            self.max_provision_period = e.value
        else:
            e.error = ErrorCode.READ_WRITE_DENIED

    setValue = _deprecated_method(set_value, "setValue", "set_value")

    @classmethod
    @_canonical_api("loadReferences", "load_references", "class", {}, "method")
    def load_references(cls, reader, name, list_):
        """Execute the load references operation using the supplied protocol state."""
        list_.clear()
        if _api_value(reader, "is_start_element", "isStartElement")(name, True):
            while _api_value(reader, "is_start_element", "isStartElement")(
                "Item", True
            ):
                list_.append(
                    _api_value(
                        reader,
                        "read_element_content_as_string",
                        "readElementContentAsString",
                    )("Name")
                )
            _api_value(reader, "read_end_element", "readEndElement")(name)

    loadReferences = _deprecated_method(
        load_references, "loadReferences", "load_references"
    )

    @classmethod
    @_canonical_api(
        "loadCreditChargeConfigurations",
        "load_credit_charge_configurations",
        "class",
        {},
        "method",
    )
    def load_credit_charge_configurations(cls, reader, list_):
        """Execute the load credit charge configurations operation using the supplied protocol state."""
        list_.clear()
        if _api_value(reader, "is_start_element", "isStartElement")(
            "CreditChargeConfigurations", True
        ):
            while _api_value(reader, "is_start_element", "isStartElement")(
                "Item", True
            ):
                it = GXCreditChargeConfiguration()
                _api_slot(it, "credit_reference", "creditReference").value = _api_value(
                    reader,
                    "read_element_content_as_string",
                    "readElementContentAsString",
                )("Credit")
                _api_slot(it, "charge_reference", "chargeReference").value = _api_value(
                    reader,
                    "read_element_content_as_string",
                    "readElementContentAsString",
                )("Charge")
                _api_slot(
                    it, "collection_configuration", "collectionConfiguration"
                ).value = CreditCollectionConfiguration(
                    _api_value(
                        reader, "read_element_content_as_int", "readElementContentAsInt"
                    )("Configuration")
                )
                list_.append(it)
            _api_value(reader, "read_end_element", "readEndElement")(
                "CreditChargeConfigurations"
            )

    loadCreditChargeConfigurations = _deprecated_method(
        load_credit_charge_configurations,
        "loadCreditChargeConfigurations",
        "load_credit_charge_configurations",
    )

    @classmethod
    @_canonical_api(
        "loadTokenGatewayConfigurations",
        "load_token_gateway_configurations",
        "class",
        {},
        "method",
    )
    def load_token_gateway_configurations(cls, reader, list_):
        """Execute the load token gateway configurations operation using the supplied protocol state."""
        list_.clear()
        if _api_value(reader, "is_start_element", "isStartElement")(
            "TokenGatewayConfigurations", True
        ):
            while _api_value(reader, "is_start_element", "isStartElement")(
                "Item", True
            ):
                it = GXTokenGatewayConfiguration()
                _api_slot(it, "credit_reference", "creditReference").value = _api_value(
                    reader,
                    "read_element_content_as_string",
                    "readElementContentAsString",
                )("Credit")
                _api_slot(it, "token_proportion", "tokenProportion").value = _api_value(
                    reader, "read_element_content_as_int", "readElementContentAsInt"
                )("Token")
                list_.append(it)
            _api_value(reader, "read_end_element", "readEndElement")(
                "TokenGatewayConfigurations"
            )

    loadTokenGatewayConfigurations = _deprecated_method(
        load_token_gateway_configurations,
        "loadTokenGatewayConfigurations",
        "load_token_gateway_configurations",
    )

    def load(self, reader):
        """Restore COSEM attributes from the supplied Gurux XML reader."""
        self.payment_mode = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("PaymentMode")
        self.account_status = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("AccountStatus")
        self.current_credit_in_use = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("CurrentCreditInUse")
        self.current_credit_status = AccountCreditStatus(
            _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )("CurrentCreditStatus")
        )
        self.available_credit = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("AvailableCredit")
        self.amount_to_clear = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("AmountToClear")
        self.clearance_threshold = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("ClearanceThreshold")
        self.aggregated_debt = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("AggregatedDebt")
        self.load_references(reader, "CreditReferences", self.credit_references)
        self.load_references(reader, "ChargeReferences", self.charge_references)
        self.load_credit_charge_configurations(
            reader, self.credit_charge_configurations
        )
        self.load_token_gateway_configurations(
            reader, self.token_gateway_configurations
        )
        self.account_activation_time = _api_value(
            reader, "read_element_content_as_date_time", "readElementContentAsDateTime"
        )("AccountActivationTime")
        self.account_closure_time = _api_value(
            reader, "read_element_content_as_date_time", "readElementContentAsDateTime"
        )("AccountClosureTime")
        self.currency.name = _api_value(
            reader, "read_element_content_as_string", "readElementContentAsString"
        )("CurrencyName")
        self.currency.scale = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("CurrencyScale")
        self.currency.unit = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("CurrencyUnit")
        self.low_credit_threshold = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("LowCreditThreshold")
        self.next_credit_available_threshold = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("NextCreditAvailableThreshold")
        self.max_provision = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("MaxProvision")
        self.max_provision_period = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("MaxProvisionPeriod")

    @classmethod
    @_canonical_api("saveReferences", "save_references", "class", {}, "method")
    def save_references(cls, writer, list_, name):
        """Execute the save references operation using the supplied protocol state."""
        if list_:
            _api_value(writer, "write_start_element", "writeStartElement")(name)
            for it in list_:
                _api_value(writer, "write_start_element", "writeStartElement")("Item")
                _api_value(writer, "write_element_string", "writeElementString")(
                    "Name", it
                )
                _api_value(writer, "write_end_element", "writeEndElement")()
            _api_value(writer, "write_end_element", "writeEndElement")()

    saveReferences = _deprecated_method(
        save_references, "saveReferences", "save_references"
    )

    @classmethod
    @_canonical_api(
        "saveCreditChargeConfigurations",
        "save_credit_charge_configurations",
        "class",
        {},
        "method",
    )
    def save_credit_charge_configurations(cls, writer, list_):
        """Execute the save credit charge configurations operation using the supplied protocol state."""
        if list_:
            _api_value(writer, "write_start_element", "writeStartElement")(
                "CreditChargeConfigurations"
            )
            for it in list_:
                _api_value(writer, "write_start_element", "writeStartElement")("Item")
                _api_value(writer, "write_element_string", "writeElementString")(
                    "Credit", _api_value(it, "credit_reference", "creditReference")
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "Charge", _api_value(it, "charge_reference", "chargeReference")
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "Configuration",
                    int(
                        _api_value(
                            it, "collection_configuration", "collectionConfiguration"
                        )
                    ),
                )
                _api_value(writer, "write_end_element", "writeEndElement")()
            _api_value(writer, "write_end_element", "writeEndElement")()

    saveCreditChargeConfigurations = _deprecated_method(
        save_credit_charge_configurations,
        "saveCreditChargeConfigurations",
        "save_credit_charge_configurations",
    )

    @classmethod
    @_canonical_api(
        "saveTokenGatewayConfigurations",
        "save_token_gateway_configurations",
        "class",
        {},
        "method",
    )
    def save_token_gateway_configurations(cls, writer, list_):
        """Execute the save token gateway configurations operation using the supplied protocol state."""
        if list_:
            _api_value(writer, "write_start_element", "writeStartElement")(
                "TokenGatewayConfigurations"
            )
            for it in list_:
                _api_value(writer, "write_start_element", "writeStartElement")("Item")
                _api_value(writer, "write_element_string", "writeElementString")(
                    "Credit", _api_value(it, "credit_reference", "creditReference")
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "Token", _api_value(it, "token_proportion", "tokenProportion")
                )
                _api_value(writer, "write_end_element", "writeEndElement")()
            _api_value(writer, "write_end_element", "writeEndElement")()

    saveTokenGatewayConfigurations = _deprecated_method(
        save_token_gateway_configurations,
        "saveTokenGatewayConfigurations",
        "save_token_gateway_configurations",
    )

    def save(self, writer):
        """Write the current COSEM attributes to the supplied Gurux XML writer."""
        _api_value(writer, "write_element_string", "writeElementString")(
            "PaymentMode", int(self.payment_mode)
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "AccountStatus", int(self.account_status)
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "CurrentCreditInUse", self.current_credit_in_use
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "CurrentCreditStatus", int(self.current_credit_status)
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "AvailableCredit", self.available_credit
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "AmountToClear", self.amount_to_clear
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "ClearanceThreshold", self.clearance_threshold
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "AggregatedDebt", self.aggregated_debt
        )
        self.save_references(writer, self.credit_references, "CreditReferences")
        self.save_references(writer, self.charge_references, "ChargeReferences")
        self.save_credit_charge_configurations(
            writer, self.credit_charge_configurations
        )
        self.save_token_gateway_configurations(
            writer, self.token_gateway_configurations
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "AccountActivationTime", self.account_activation_time
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "AccountClosureTime", self.account_closure_time
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "CurrencyName", self.currency.name
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "CurrencyScale", self.currency.scale
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "CurrencyUnit", int(self.currency.unit)
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "LowCreditThreshold", self.low_credit_threshold
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "NextCreditAvailableThreshold", self.next_credit_available_threshold
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "MaxProvision", self.max_provision
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "MaxProvisionPeriod", self.max_provision_period
        )

    account_activation_time, accountActivationTime = _migrated_attribute(
        "accountActivationTime", "account_activation_time"
    )
    account_closure_time, accountClosureTime = _migrated_attribute(
        "accountClosureTime", "account_closure_time"
    )
    account_status, accountStatus = _migrated_attribute(
        "accountStatus", "account_status"
    )
    aggregated_debt, aggregatedDebt = _migrated_attribute(
        "aggregatedDebt", "aggregated_debt"
    )
    amount_to_clear, amountToClear = _migrated_attribute(
        "amountToClear", "amount_to_clear"
    )
    available_credit, availableCredit = _migrated_attribute(
        "availableCredit", "available_credit"
    )
    charge_references, chargeReferences = _migrated_attribute(
        "chargeReferences", "charge_references"
    )
    clearance_threshold, clearanceThreshold = _migrated_attribute(
        "clearanceThreshold", "clearance_threshold"
    )
    credit_charge_configurations, creditChargeConfigurations = _migrated_attribute(
        "creditChargeConfigurations", "credit_charge_configurations"
    )
    credit_references, creditReferences = _migrated_attribute(
        "creditReferences", "credit_references"
    )
    current_credit_in_use, currentCreditInUse = _migrated_attribute(
        "currentCreditInUse", "current_credit_in_use"
    )
    current_credit_status, currentCreditStatus = _migrated_attribute(
        "currentCreditStatus", "current_credit_status"
    )
    logical_name, logicalName = _migrated_attribute("logicalName", "logical_name")
    low_credit_threshold, lowCreditThreshold = _migrated_attribute(
        "lowCreditThreshold", "low_credit_threshold"
    )
    max_provision, maxProvision = _migrated_attribute("maxProvision", "max_provision")
    max_provision_period, maxProvisionPeriod = _migrated_attribute(
        "maxProvisionPeriod", "max_provision_period"
    )
    next_credit_available_threshold, nextCreditAvailableThreshold = _migrated_attribute(
        "nextCreditAvailableThreshold", "next_credit_available_threshold"
    )
    payment_mode, paymentMode = _migrated_attribute("paymentMode", "payment_mode")
    token_gateway_configurations, tokenGatewayConfigurations = _migrated_attribute(
        "tokenGatewayConfigurations", "token_gateway_configurations"
    )
