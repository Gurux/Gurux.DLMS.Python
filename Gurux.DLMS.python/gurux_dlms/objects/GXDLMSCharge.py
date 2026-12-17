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
"""Public protocol APIs for GXDLMSCharge; obsolete spellings remain compatible."""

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
from ..internal._GXCommon import _GXCommon
from ..GXByteBuffer import GXByteBuffer
from ..enums import ObjectType, DataType
from .enums import ChargeType, ChargeConfiguration
from .GXUnitCharge import GXUnitCharge
from .GXChargeTable import GXChargeTable
from ..GXBitString import GXBitString
from ..internal._GXLocalizer import _GXLocalizer


# pylint: disable=too-many-instance-attributes,too-few-public-methods
class GXDLMSCharge(GXDLMSObject, IGXDLMSBase):
    """
    Online help:
    http://www.gurux.fi/Gurux.DLMS.Objects.GXDLMSCharge
    """

    def __init__(self, ln="0.0.19.20.0.255", sn=0):
        """
        Constructor.

        ln : Logical Name of the object.
        sn : Short Name of the object.
        """
        GXDLMSObject.__init__(self, ObjectType.CHARGE, ln, sn)
        self.total_amount_paid = 0
        self.priority = 0
        self.unit_charge_activation_time = None
        self.period = 0
        self.charge_configuration = ChargeConfiguration.NONE
        self.last_collection_time = None
        self.last_collection_amount = 0
        self.total_amount_remaining = 0
        self.proportion = 0
        self.unit_charge_active = GXUnitCharge()
        self.unit_charge_passive = GXUnitCharge()
        self.charge_type = ChargeType.CONSUMPTION_BASED_COLLECTION

    @_canonical_api("getValues", "get_values", "instance", {}, "method")
    def get_values(self):
        """Return native COSEM attribute values in protocol index order."""
        return [
            self.logical_name,
            self.total_amount_paid,
            self.charge_type,
            self.priority,
            self.unit_charge_active,
            self.unit_charge_passive,
            self.unit_charge_activation_time,
            self.period,
            self.charge_configuration,
            self.last_collection_time,
            self.last_collection_amount,
            self.total_amount_remaining,
            self.proportion,
        ]

    getValues = _deprecated_method(get_values, "getValues", "get_values")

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
        #  TotalAmountPaid
        if all_ or self.can_read(2):
            attributes.append(2)
        #  ChargeType
        if all_ or self.can_read(3):
            attributes.append(3)
        #  Priority
        if all_ or self.can_read(4):
            attributes.append(4)
        #  UnitChargeActive
        if all_ or self.can_read(5):
            attributes.append(5)
        #  UnitChargePassive
        if all_ or self.can_read(6):
            attributes.append(6)
        #  UnitChargeActivationTime
        if all_ or self.can_read(7):
            attributes.append(7)
        #  Period
        if all_ or self.can_read(8):
            attributes.append(8)
        #  ChargeConfiguration
        if all_ or self.can_read(9):
            attributes.append(9)
        #  LastCollectionTime
        if all_ or self.can_read(10):
            attributes.append(10)
        #  LastCollectionAmount
        if all_ or self.can_read(11):
            attributes.append(11)
        #  TotalAmountRemaining
        if all_ or self.can_read(12):
            attributes.append(12)
        #  Proportion
        if all_ or self.can_read(13):
            attributes.append(13)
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
        return 13

    getAttributeCount = _deprecated_method(
        get_attribute_count, "getAttributeCount", "get_attribute_count"
    )

    #
    # Returns amount of methods.
    #
    @_canonical_api("getMethodCount", "get_method_count", "instance", {}, "method")
    def get_method_count(self):
        """Return the number of methods supported by this object version."""
        return 5

    getMethodCount = _deprecated_method(
        get_method_count, "getMethodCount", "get_method_count"
    )

    @_canonical_api("getNames", "get_names", "instance", {}, "method")
    def get_names(self):
        """Return display labels in COSEM attribute-index order."""
        return (
            _GXLocalizer.gettext("Logical name"),
            _GXLocalizer.gettext("Total amount paid"),
            _GXLocalizer.gettext("Charge type"),
            _GXLocalizer.gettext("Priority"),
            _GXLocalizer.gettext("Unit charge active"),
            _GXLocalizer.gettext("Unit charge passive"),
            _GXLocalizer.gettext("Unit charge activation time"),
            _GXLocalizer.gettext("Period"),
            _GXLocalizer.gettext("Charge configuration"),
            _GXLocalizer.gettext("Last collection time"),
            _GXLocalizer.gettext("Last collection amount"),
            _GXLocalizer.gettext("Total amount remaining"),
            _GXLocalizer.gettext("Proportion"),
        )

    getNames = _deprecated_method(get_names, "getNames", "get_names")

    @_canonical_api("getMethodNames", "get_method_names", "instance", {}, "method")
    def get_method_names(self):
        """Return display labels in COSEM method-index order."""
        return (
            _GXLocalizer.gettext("Update unit charge"),
            _GXLocalizer.gettext("Activate passive unit charge"),
            _GXLocalizer.gettext("Collect"),
            _GXLocalizer.gettext("Update total amount remaining"),
            _GXLocalizer.gettext("Set total amount remaining"),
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
            ret = DataType.STRUCTURE
        elif index == 6:
            ret = DataType.STRUCTURE
        elif index == 7:
            ret = DataType.OCTET_STRING
        elif index == 8:
            ret = DataType.UINT32
        elif index == 9:
            ret = DataType.BITSTRING
        elif index == 10:
            ret = DataType.DATETIME
        elif index == 11:
            ret = DataType.INT32
        elif index == 12:
            ret = DataType.INT32
        elif index == 13:
            ret = DataType.UINT16
        else:
            raise ValueError("getDataType failed. Invalid attribute index.")
        return ret

    getDataType = _deprecated_method(get_data_type, "getDataType", "get_data_type")

    @_canonical_api("getUIDataType", "get_ui_data_type", "instance", {}, "method")
    def get_ui_data_type(self, index):
        """Return the display conversion type configured for an attribute."""
        if index in (7, 10):
            return DataType.DATETIME
        # pylint: disable=super-with-arguments
        return super(GXDLMSCharge, self).get_ui_data_type(index)

    getUIDataType = _deprecated_method(
        get_ui_data_type, "getUIDataType", "get_ui_data_type"
    )

    @classmethod
    @_canonical_api("getUnitCharge", "get_unit_charge", "class", {}, "method")
    def get_unit_charge(cls, settings, charge):
        """Return the current unit charge value."""
        bb = GXByteBuffer()
        _api_value(bb, "set_uint8", "setUInt8")(DataType.STRUCTURE)
        _api_value(bb, "set_uint8", "setUInt8")(3)
        _api_value(bb, "set_uint8", "setUInt8")(DataType.STRUCTURE)
        _api_value(bb, "set_uint8", "setUInt8")(2)
        _GXCommon.set_data(
            settings,
            bb,
            DataType.INT8,
            _api_value(
                _api_value(charge, "charge_per_unit_scaling", "chargePerUnitScaling"),
                "commodity_scale",
                "commodityScale",
            ),
        )
        _GXCommon.set_data(
            settings,
            bb,
            DataType.INT8,
            _api_value(
                _api_value(charge, "charge_per_unit_scaling", "chargePerUnitScaling"),
                "price_scale",
                "priceScale",
            ),
        )
        _api_value(bb, "set_uint8", "setUInt8")(DataType.STRUCTURE)
        _api_value(bb, "set_uint8", "setUInt8")(3)
        if charge.commodity.target is None:
            _GXCommon.set_data(settings, bb, DataType.UINT16, 0)
            _api_value(bb, "set_uint8", "setUInt8")(DataType.OCTET_STRING)
            _api_value(bb, "set_uint8", "setUInt8")(6)
            _api_value(bb, "set_uint8", "setUInt8")(0)
            _api_value(bb, "set_uint8", "setUInt8")(0)
            _api_value(bb, "set_uint8", "setUInt8")(0)
            _api_value(bb, "set_uint8", "setUInt8")(0)
            _api_value(bb, "set_uint8", "setUInt8")(0)
            _api_value(bb, "set_uint8", "setUInt8")(0)
            _GXCommon.set_data(settings, bb, DataType.INT8, 0)
        else:
            _GXCommon.set_data(
                settings,
                bb,
                DataType.UINT16,
                _api_value(charge.commodity.target, "object_type", "objectType"),
            )
            _GXCommon.set_data(
                settings,
                bb,
                DataType.OCTET_STRING,
                _GXCommon.logical_name_to_bytes(
                    _api_value(charge.commodity.target, "logical_name", "logicalName")
                ),
            )
            _GXCommon.set_data(settings, bb, DataType.INT8, charge.commodity.index)
        _api_value(bb, "set_uint8", "setUInt8")(DataType.ARRAY)
        if _api_value(charge, "charge_tables", "chargeTables") is None:
            _api_value(bb, "set_uint8", "setUInt8")(0)
        else:
            _GXCommon.set_object_count(
                len(_api_value(charge, "charge_tables", "chargeTables")), bb
            )
            for it in _api_value(charge, "charge_tables", "chargeTables"):
                _api_value(bb, "set_uint8", "setUInt8")(DataType.STRUCTURE)
                _api_value(bb, "set_uint8", "setUInt8")(2)
                _GXCommon.set_data(settings, bb, DataType.OCTET_STRING, it.index)
                _GXCommon.set_data(
                    settings,
                    bb,
                    DataType.INT16,
                    _api_value(it, "charge_per_unit", "chargePerUnit"),
                )
        return bb.array()

    getUnitCharge = _deprecated_method(
        get_unit_charge, "getUnitCharge", "get_unit_charge"
    )

    @_canonical_api("getValue", "get_value", "instance", {}, "method")
    def get_value(self, settings, e):
        # pylint: disable=bad-option-value,redefined-variable-type
        """Read the requested COSEM attribute and report invalid access in the event."""
        if e.index == 1:
            ret = _GXCommon.logical_name_to_bytes(self.logical_name)
        elif e.index == 2:
            ret = self.total_amount_paid
        elif e.index == 3:
            ret = int(self.charge_type)
        elif e.index == 4:
            ret = self.priority
        elif e.index == 5:
            ret = self.get_unit_charge(settings, self.unit_charge_active)
        elif e.index == 6:
            ret = self.get_unit_charge(settings, self.unit_charge_passive)
        elif e.index == 7:
            ret = self.unit_charge_activation_time
        elif e.index == 8:
            ret = self.period
        elif e.index == 9:
            ret = GXBitString(self.charge_configuration, 2)
        elif e.index == 10:
            ret = self.last_collection_time
        elif e.index == 11:
            ret = self.last_collection_amount
        elif e.index == 12:
            ret = self.total_amount_remaining
        elif e.index == 13:
            ret = self.proportion
        else:
            ret = None
            e.error = ErrorCode.READ_WRITE_DENIED
        return ret

    getValue = _deprecated_method(get_value, "getValue", "get_value")

    @classmethod
    @_canonical_api("setUnitCharge", "set_unit_charge", "class", {}, "method")
    def set_unit_charge(cls, settings, charge, value):
        """Update the configured unit charge value."""
        tmp = value
        tmp2 = tmp[0]
        _api_slot(
            _api_value(charge, "charge_per_unit_scaling", "chargePerUnitScaling"),
            "commodity_scale",
            "commodityScale",
        ).value = tmp2[0]
        _api_slot(
            _api_value(charge, "charge_per_unit_scaling", "chargePerUnitScaling"),
            "price_scale",
            "priceScale",
        ).value = tmp2[1]
        tmp2 = tmp[1]
        ot = tmp2[0]
        ln = _GXCommon.to_logical_name(tmp2[1])
        charge.commodity.target = _api_value(
            settings.objects, "find_by_ln", "findByLN"
        )(ot, ln)
        charge.commodity.index = tmp2[2]
        _api_slot(charge, "charge_tables", "chargeTables").value = []
        tmp2 = tmp[2]
        for tmp3 in tmp2:
            it = tmp3
            item = GXChargeTable()
            item.index = it[0]
            _api_slot(item, "charge_per_unit", "chargePerUnit").value = it[1]
            _api_value(charge, "charge_tables", "chargeTables").append(item)

    setUnitCharge = _deprecated_method(
        set_unit_charge, "setUnitCharge", "set_unit_charge"
    )

    @_canonical_api("setValue", "set_value", "instance", {}, "method")
    def set_value(self, settings, e):
        """Assign a decoded COSEM attribute and report invalid access in the event."""
        if e.index == 1:
            self.logical_name = _GXCommon.to_logical_name(e.value)
        elif e.index == 2:
            self.total_amount_paid = e.value
        elif e.index == 3:
            self.charge_type = ChargeType(e.value)
        elif e.index == 4:
            self.priority = e.value
        elif e.index == 5:
            self.set_unit_charge(settings, self.unit_charge_active, e.value)
        elif e.index == 6:
            self.set_unit_charge(settings, self.unit_charge_passive, e.value)
        elif e.index == 7:
            if isinstance(e.value, bytearray):
                self.unit_charge_activation_time = _GXCommon.change_type(
                    settings, e.value, DataType.DATETIME
                )
            else:
                self.unit_charge_activation_time = e.value
        elif e.index == 8:
            self.period = e.value
        elif e.index == 9:
            self.charge_configuration = ChargeConfiguration(
                _api_value(e.value, "to_integer", "toInteger")()
            )
        elif e.index == 10:
            if isinstance(e.value, bytearray):
                self.last_collection_time = _GXCommon.change_type(
                    settings, e.value, DataType.DATETIME
                )
            else:
                self.last_collection_time = e.value
        elif e.index == 11:
            self.last_collection_amount = e.value
        elif e.index == 12:
            self.total_amount_remaining = e.value
        elif e.index == 13:
            self.proportion = e.value
        else:
            e.error = ErrorCode.READ_WRITE_DENIED

    setValue = _deprecated_method(set_value, "setValue", "set_value")

    @classmethod
    @_canonical_api(
        "loadUnitChargeActive", "load_unit_charge_active", "class", {}, "method"
    )
    def load_unit_charge_active(cls, reader, name, charge):
        """Execute the load unit charge active operation using the supplied protocol state."""
        from .._GXObjectFactory import _GXObjectFactory

        if not reader.is_start_element(name, True):
            return
        charge.charge_per_unit_scaling.commodity_scale = reader.read_element_content_as_int("Scale")
        charge.charge_per_unit_scaling.price_scale = reader.read_element_content_as_int("PriceScale")
        kind = ObjectType(reader.read_element_content_as_int("Type"))
        ln = reader.read_element_content_as_string("Ln")
        charge.commodity.target = None
        if kind != ObjectType.NONE:
            target = reader.objects.find_by_ln(kind, ln)
            if target is None:
                target = _GXObjectFactory.create_object(kind)
                target.logical_name = ln
            charge.commodity.target = target
        charge.commodity.index = reader.read_element_content_as_int("Index")
        charge.charge_tables = []
        if reader.is_start_element("ChargeTables", True):
            while reader.is_start_element("Item", True):
                item = GXChargeTable()
                item.index = GXByteBuffer.hex_to_bytes(reader.read_element_content_as_string("Index"))
                item.charge_per_unit = reader.read_element_content_as_int("ChargePerUnit")
                charge.charge_tables.append(item)

    loadUnitChargeActive = _deprecated_method(
        load_unit_charge_active, "loadUnitChargeActive", "load_unit_charge_active"
    )

    def load(self, reader):
        """Restore COSEM attributes from the supplied Gurux XML reader."""
        self.total_amount_paid = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("TotalAmountPaid")
        self.charge_type = ChargeType(
            _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )("ChargeType")
        )
        self.priority = int(
            _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )("Priority")
        )
        self.load_unit_charge_active(
            reader, "UnitChargeActive", self.unit_charge_active
        )
        self.load_unit_charge_active(
            reader, "UnitChargePassive", self.unit_charge_passive
        )
        self.unit_charge_activation_time = _api_value(
            reader, "read_element_content_as_date_time", "readElementContentAsDateTime"
        )("UnitChargeActivationTime")
        self.period = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("Period")
        self.charge_configuration = ChargeConfiguration(
            _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )("ChargeConfiguration")
        )
        self.last_collection_time = _api_value(
            reader, "read_element_content_as_date_time", "readElementContentAsDateTime"
        )("LastCollectionTime")
        self.last_collection_amount = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("LastCollectionAmount")
        self.total_amount_remaining = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("TotalAmountRemaining")
        self.proportion = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("Proportion")

    @classmethod
    @_canonical_api(
        "saveUnitChargeActive", "save_unit_charge_active", "class", {}, "method"
    )
    def save_unit_charge_active(cls, writer, name, charge):
        """Execute the save unit charge active operation using the supplied protocol state."""
        if charge is None:
            return
        writer.write_start_element(name)
        writer.write_element_string("Scale", charge.charge_per_unit_scaling.commodity_scale)
        writer.write_element_string("PriceScale", charge.charge_per_unit_scaling.price_scale)
        target = charge.commodity.target
        writer.write_element_string("Type", int(target.object_type) if target else 0)
        writer.write_element_string("Ln", target.logical_name if target else "0.0.0.0.0.0")
        writer.write_element_string("Index", charge.commodity.index)
        writer.write_start_element("ChargeTables")
        for item in charge.charge_tables or ():
            writer.write_start_element("Item")
            writer.write_element_string("Index", GXByteBuffer.hex(item.index, False))
            writer.write_element_string("ChargePerUnit", item.charge_per_unit)
            writer.write_end_element()
        writer.write_end_element()
        writer.write_end_element()

    saveUnitChargeActive = _deprecated_method(
        save_unit_charge_active, "saveUnitChargeActive", "save_unit_charge_active"
    )

    def save(self, writer):
        """Write the current COSEM attributes to the supplied Gurux XML writer."""
        _api_value(writer, "write_element_string", "writeElementString")(
            "TotalAmountPaid", self.total_amount_paid
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "ChargeType", int(self.charge_type)
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "Priority", self.priority
        )
        self.save_unit_charge_active(
            writer, "UnitChargeActive", self.unit_charge_active
        )
        self.save_unit_charge_active(
            writer, "UnitChargePassive", self.unit_charge_passive
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "UnitChargeActivationTime", self.unit_charge_activation_time
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "Period", self.period
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "ChargeConfiguration", int(self.charge_configuration)
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "LastCollectionTime", self.last_collection_time
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "LastCollectionAmount", self.last_collection_amount
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "TotalAmountRemaining", self.total_amount_remaining
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "Proportion", self.proportion
        )

    charge_configuration, chargeConfiguration = _migrated_attribute(
        "chargeConfiguration", "charge_configuration"
    )
    charge_type, chargeType = _migrated_attribute("chargeType", "charge_type")
    last_collection_amount, lastCollectionAmount = _migrated_attribute(
        "lastCollectionAmount", "last_collection_amount"
    )
    last_collection_time, lastCollectionTime = _migrated_attribute(
        "lastCollectionTime", "last_collection_time"
    )
    logical_name, logicalName = _migrated_attribute("logicalName", "logical_name")
    total_amount_paid, totalAmountPaid = _migrated_attribute(
        "totalAmountPaid", "total_amount_paid"
    )
    total_amount_remaining, totalAmountRemaining = _migrated_attribute(
        "totalAmountRemaining", "total_amount_remaining"
    )
    unit_charge_activation_time, unitChargeActivationTime = _migrated_attribute(
        "unitChargeActivationTime", "unit_charge_activation_time"
    )
    unit_charge_active, unitChargeActive = _migrated_attribute(
        "unitChargeActive", "unit_charge_active"
    )
    unit_charge_passive, unitChargePassive = _migrated_attribute(
        "unitChargePassive", "unit_charge_passive"
    )
