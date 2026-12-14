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
"""Public protocol APIs for GXStandardObisCodeCollection; obsolete spellings remain compatible."""

from ._api_migration import (
    _api_slot,
    _api_value,
    _canonical_api,
    _deprecated_method,
    _keyword_aliases,
)


from .GXStandardObisCode import GXStandardObisCode
from .GXByteBuffer import GXByteBuffer


class GXStandardObisCodeCollection(list):
    """
    Standard OBIS code collection is used to save all default OBIS Codes.
    """

    @classmethod
    @_canonical_api("getBytes", "get_bytes", "class", {}, "method")
    def get_bytes(cls, ln):
        """Return the current bytes value."""
        if not ln:
            return None
        tmp = ln.split(".")
        if len(tmp) != 6:
            #  If value is give as hex.
            tmp = GXByteBuffer.hex_to_bytes(ln)
            if len(tmp) != 6:
                raise ValueError("Invalid OBIS Code.")
        code_ = bytearray(6)
        code_[0] = int(tmp[0])
        code_[1] = int(tmp[1])
        code_[2] = int(tmp[2])
        code_[3] = int(tmp[3])
        code_[4] = int(tmp[4])
        code_[5] = int(tmp[5])
        return code_

    getBytes = _deprecated_method(get_bytes, "getBytes", "get_bytes")

    @_keyword_aliases({"objectType": "object_type"})
    def find(self, ln, object_type):
        """Execute the find operation using the supplied protocol state."""
        return self.find2(self.get_bytes(ln), object_type)

    @classmethod
    @_canonical_api("equalsInterface", "equals_interface", "class", {}, "method")
    def equals_interface(cls, it, ic):
        """Check is interface included to standard."""

        #  If all interfaces are allowed.
        if int(ic) == 0 or it.interfaces == "*":
            return True
        return str(int(ic)) in it.interfaces.split(",")

    equalsInterface = _deprecated_method(
        equals_interface, "equalsInterface", "equals_interface"
    )

    @classmethod
    @_canonical_api("equalsMask", "equals_mask", "class", {}, "method")
    def equals_mask(cls, obis, ic):
        """Check OBIS codes."""
        ret = False
        number = True
        if obis.find(",") != -1:
            tmp = obis.split(",")
            for it in tmp:
                if it.find("-") != -1:
                    if cls.equals_mask(it, ic):
                        return True
                elif int(it) == ic:
                    return True
            ret = False
        elif obis.find("-") != -1:
            number = False
            tmp = obis.split("-")
            ret = int(ic) >= int(tmp[0]) and ic <= int(tmp[1])
        elif number:
            if obis == "&":
                return ic in (0, 1, 7)
            ret = int(obis) == ic
        return ret

    equalsMask = _deprecated_method(equals_mask, "equalsMask", "equals_mask")

    @classmethod
    @_canonical_api(
        "equalsMask2", "equals_mask2", "class", {"obisMask": "obis_mask"}, "method"
    )
    def equals_mask2(cls, obis_mask, ln):
        """Execute the equals mask2 operation using the supplied protocol state."""
        return cls.equals_obis_code(obis_mask.split("."), cls.get_bytes(ln))

    equalsMask2 = _deprecated_method(equals_mask2, "equalsMask2", "equals_mask2")

    #
    # Check OBIS code.
    #
    @classmethod
    @_canonical_api(
        "equalsObisCode",
        "equals_obis_code",
        "class",
        {"obisMask": "obis_mask"},
        "method",
    )
    def equals_obis_code(cls, obis_mask, ic):
        """Execute the equals obis code operation using the supplied protocol state."""
        ret = True
        if not ic:
            ret = True
        elif not cls.equals_mask(obis_mask[0], ic[0]):
            ret = False
        elif not cls.equals_mask(obis_mask[1], ic[1]):
            ret = False
        elif not cls.equals_mask(obis_mask[2], ic[2]):
            ret = False
        elif not cls.equals_mask(obis_mask[3], ic[3]):
            ret = False
        elif not cls.equals_mask(obis_mask[4], ic[4]):
            ret = False
        elif not cls.equals_mask(obis_mask[5], ic[5]):
            ret = False
        return ret

    equalsObisCode = _deprecated_method(
        equals_obis_code, "equalsObisCode", "equals_obis_code"
    )

    #
    # Get N1C description.
    #
    @classmethod
    @_canonical_api("getN1CDescription", "get_n1_c_description", "class", {}, "method")
    def get_n1_c_description(cls, str_):
        """Return the current n1 cdescription value."""
        if not str_ or str_[0] != "$":
            return ""
        value = int(str_[1:])
        tmp = ""
        if value == 41:
            tmp = "Absolute temperature"
        elif value == 42:
            tmp = "Absolute pressure"
        elif value == 44:
            tmp = "Velocity of sound"
        elif value == 45:
            tmp = "Density(of gas)"
        elif value == 46:
            tmp = "Relative density"
        elif value == 47:
            tmp = "Gauge pressure"
        elif value == 48:
            tmp = "Differential pressure"
        elif value == 49:
            tmp = "Density of air"
        return tmp

    getN1CDescription = _deprecated_method(
        get_n1_c_description, "getN1CDescription", "get_n1_c_description"
    )

    @classmethod
    @_canonical_api("getDescription", "get_description", "class", {}, "method")
    def get_description(cls, str_):
        """Get description."""
        if not str_ or str_[0] != "$":
            return ""

        value = int(str_[1:])
        if value == 1:
            ret = "Sum Li Active power+ (QI+QIV)"
        elif value == 2:
            ret = "Sum Li Active power- (QII+QIII)"
        elif value == 3:
            ret = "Sum Li Reactive power+ (QI+QII)"
        elif value == 4:
            ret = "Sum Li Reactive power- (QIII+QIV)"
        elif value == 5:
            ret = "Sum Li Reactive power QI"
        elif value == 6:
            ret = "Sum Li Reactive power QII"
        elif value == 7:
            ret = "Sum Li Reactive power QIII"
        elif value == 8:
            ret = "Sum Li Reactive power QIV"
        elif value == 9:
            ret = "Sum Li Apparent power+ (QI+QIV)"
        elif value == 10:
            ret = "Sum Li Apparent power- (QII+QIII)"
        elif value == 11:
            ret = "Current: any phase"
        elif value == 12:
            ret = "Voltage: any phase"
        elif value == 13:
            ret = "Sum Li Power factor"
        elif value == 14:
            ret = "Supply frequency"
        elif value == 15:
            ret = "Sum Li Active power (abs(QI+QIV)+abs(QII+QIII))"
        elif value == 16:
            ret = "Sum Li Active power (abs(QI+QIV)-abs(QII+QIII))"
        elif value == 17:
            ret = "Sum Li Active power QI"
        elif value == 18:
            ret = "Sum Li Active power QII"
        elif value == 19:
            ret = "Sum Li Active power QIII"
        elif value == 20:
            ret = "Sum Li Active power QIV"
        elif value == 21:
            ret = "L1 Active power+ (QI+QIV)"
        elif value == 22:
            ret = "L1 Active power- (QII+QIII)"
        elif value == 23:
            ret = "L1 Reactive power+ (QI+QII)"
        elif value == 24:
            ret = "L1 Reactive power- (QIII+QIV)"
        elif value == 25:
            ret = "L1 Reactive power QI"
        elif value == 26:
            ret = "L1 Reactive power QII"
        elif value == 27:
            ret = "L1 Reactive power QIII"
        elif value == 28:
            ret = "L1 Reactive power QIV"
        elif value == 29:
            ret = "L1 Apparent power+ (QI+QIV)"
        elif value == 30:
            ret = "L1 Apparent power- (QII+QIII)"
        elif value == 31:
            ret = "L1 Current"
        elif value == 32:
            ret = "L1 Voltage"
        elif value == 33:
            ret = "L1 Power factor"
        elif value == 34:
            ret = "L1 Supply frequency"
        elif value == 35:
            ret = "L1 Active power (abs(QI+QIV)+abs(QII+QIII))"
        elif value == 36:
            ret = "L1 Active power (abs(QI+QIV)-abs(QII+QIII))"
        elif value == 37:
            ret = "L1 Active power QI"
        elif value == 38:
            ret = "L1 Active power QII"
        elif value == 39:
            ret = "L1 Active power QIII"
        elif value == 40:
            ret = "L1 Active power QIV"
        elif value == 41:
            ret = "L2 Active power+ (QI+QIV)"
        elif value == 42:
            ret = "L2 Active power- (QII+QIII)"
        elif value == 43:
            ret = "L2 Reactive power+ (QI+QII)"
        elif value == 44:
            ret = "L2 Reactive power- (QIII+QIV)"
        elif value == 45:
            ret = "L2 Reactive power QI"
        elif value == 46:
            ret = "L2 Reactive power QII"
        elif value == 47:
            ret = "L2 Reactive power QIII"
        elif value == 48:
            ret = "L2 Reactive power QIV"
        elif value == 49:
            ret = "L2 Apparent power+ (QI+QIV)"
        elif value == 50:
            ret = "L2 Apparent power- (QII+QIII)"
        elif value == 51:
            ret = "L2 Current"
        elif value == 52:
            ret = "L2 Voltage"
        elif value == 53:
            ret = "L2 Power factor"
        elif value == 54:
            ret = "L2 Supply frequency"
        elif value == 55:
            ret = "L2 Active power (abs(QI+QIV)+abs(QII+QIII))"
        elif value == 56:
            ret = "L2 Active power (abs(QI+QIV)-abs(QI+QIII))"
        elif value == 57:
            ret = "L2 Active power QI"
        elif value == 58:
            ret = "L2 Active power QII"
        elif value == 59:
            ret = "L2 Active power QIII"
        elif value == 60:
            ret = "L2 Active power QIV"
        elif value == 61:
            ret = "L3 Active power+ (QI+QIV)"
        elif value == 62:
            ret = "L3 Active power- (QII+QIII)"
        elif value == 63:
            ret = "L3 Reactive power+ (QI+QII)"
        elif value == 64:
            ret = "L3 Reactive power- (QIII+QIV)"
        elif value == 65:
            ret = "L3 Reactive power QI"
        elif value == 66:
            ret = "L3 Reactive power QII"
        elif value == 67:
            ret = "L3 Reactive power QIII"
        elif value == 68:
            ret = "L3 Reactive power QIV"
        elif value == 69:
            ret = "L3 Apparent power+ (QI+QIV)"
        elif value == 70:
            ret = "L3 Apparent power- (QII+QIII)"
        elif value == 71:
            ret = "L3 Current"
        elif value == 72:
            ret = "L3 Voltage"
        elif value == 73:
            ret = "L3 Power factor"
        elif value == 74:
            ret = "L3 Supply frequency"
        elif value == 75:
            ret = "L3 Active power (abs(QI+QIV)+abs(QII+QIII))"
        elif value == 76:
            ret = "L3 Active power (abs(QI+QIV)-abs(QI+QIII))"
        elif value == 77:
            ret = "L3 Active power QI"
        elif value == 78:
            ret = "L3 Active power QII"
        elif value == 79:
            ret = "L3 Active power QIII"
        elif value == 80:
            ret = "L3 Active power QIV"
        elif value == 82:
            ret = "Unitless quantities (pulses or pieces)"
        elif value == 84:
            ret = "Sum Li Power factor-"
        elif value == 85:
            ret = "L1 Power factor-"
        elif value == 86:
            ret = "L2 Power factor-"
        elif value == 87:
            ret = "L3 Power factor-"
        elif value == 88:
            ret = "Sum Li A2h QI+QII+QIII+QIV"
        elif value == 89:
            ret = "Sum Li V2h QI+QII+QIII+QIV"
        elif value == 90:
            ret = "SLi current (algebraic sum of the - unsigned - value of the currents in all phases)"
        elif value == 91:
            ret = "Lo Current (neutral)"
        elif value == 92:
            ret = "Lo Voltage (neutral)"
        else:
            ret = ""
        return ret

    getDescription = _deprecated_method(
        get_description, "getDescription", "get_description"
    )

    #
    # Get OBIS value.
    #
    # @param formula
    # OBIS formula.
    # @param value
    # OBIS value.
    # @return OBIS value as integer.
    #
    @classmethod
    @_canonical_api("getObisValue", "get_obis_value", "class", {}, "method")
    def get_obis_value(cls, formula, value):
        """Get OBIS value. OBIS formula. OBIS value."""
        if len(formula) == 1:
            return str(value)
        return str(value + int(formula[1:]))

    getObisValue = _deprecated_method(get_obis_value, "getObisValue", "get_obis_value")

    #
    # Find Standard OBIS Code description.
    # pylint: disable=too-many-nested-blocks
    @_keyword_aliases({"obisCode": "obis_code"})
    def find2(self, obis_code, ic):
        """Find Standard OBIS Code description."""
        if isinstance(obis_code, str):
            obis_code = self.get_bytes(obis_code)
        tmp = None
        list_ = []
        for it in self:
            #  Interface is tested first because it's faster.
            if self.equals_interface(it, ic) and self.equals_obis_code(
                it.obis, obis_code
            ):
                tmp = GXStandardObisCode(
                    it.obis[0:],
                    it.description,
                    it,
                    _api_value(it, "data_type", "dataType"),
                )
                _api_slot(tmp, "ui_data_type", "uiDataType").value = _api_value(
                    it, "ui_data_type", "uiDataType"
                )
                list_.append(tmp)
                tmp2 = it.description.split(";")
                if len(tmp2) > 1:
                    desc = ""
                    if obis_code and tmp2[1].strip() == "$1":
                        if obis_code[0] == 7:
                            desc = self.get_n1_c_description("$" + str(obis_code[2]))
                        else:
                            desc = self.get_description("$" + str(obis_code[2]))
                    if desc:
                        tmp2[1] = desc
                        tmp.description = ""
                        for s in tmp2:
                            if tmp.description:
                                tmp.description += ";"
                            tmp.description += s
                if obis_code:
                    obis = tmp.obis
                    obis[0] = str(obis_code[0])
                    obis[1] = str(obis_code[1])
                    obis[2] = str(obis_code[2])
                    obis[3] = str(obis_code[3])
                    obis[4] = str(obis_code[4])
                    obis[5] = str(obis_code[5])
                    tmp.obis = obis
                    desc = tmp.description
                    desc = desc.replace("$A", str(obis_code[0]))
                    desc = desc.replace("$B", str(obis_code[1]))
                    desc = desc.replace("$C", str(obis_code[2]))
                    desc = desc.replace("$D", str(obis_code[3]))
                    desc = desc.replace("$E", str(obis_code[4]))
                    desc = desc.replace("$F", str(obis_code[5]))
                    #  Increase value
                    begin = desc.find("$(")
                    if begin != -1:
                        arr = (
                            desc[begin + 2 :]
                            .replace("(", "$")
                            .replace(")", "$")
                            .split("$")
                        )
                        desc = desc[0:begin]
                        for v in arr:
                            if not v:
                                pass
                            elif v[0] == "A":
                                desc += self.get_obis_value(v, obis_code[0])
                            elif v[0] == "B":
                                desc += self.get_obis_value(v, obis_code[1])
                            elif v[0] == "C":
                                desc += self.get_obis_value(v, obis_code[2])
                            elif v[0] == "D":
                                desc += self.get_obis_value(v, obis_code[3])
                            elif v[0] == "E":
                                desc += self.get_obis_value(v, obis_code[4])
                            elif v[0] == "F":
                                desc += self.get_obis_value(v, obis_code[5])
                            else:
                                desc += v
                    tmp.description = desc.replace(";", " ").replace("  ", " ").strip()
        if not list_:
            tmp = GXStandardObisCode(None, "Invalid", str(int(ic)), "")
            obis = tmp.obis
            obis[0] = str(obis_code[0])
            obis[1] = str(obis_code[1])
            obis[2] = str(obis_code[2])
            obis[3] = str(obis_code[3])
            obis[4] = str(obis_code[4])
            obis[5] = str(obis_code[5])
            tmp.obis = obis
            list_.append(tmp)
        return list_
