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
"""COSEM interface class 61: RegisterTable."""

from .._api_migration import _api_value


from ..internal._GXLocalizer import _GXLocalizer

from ._cosem_support import _CosemObject, _alias
from .GXDLMSObject import GXDLMSObject
from ..enums import DataType, ObjectType
from ..enums import ErrorCode
from ._cosem_support import _convert, _read_attribute, _structure, _legacy
from ..GXArray import GXArray
import math
from .gxdlms_register_table_definition import GXDLMSRegisterTableDefinition


class GXDLMSRegisterTable(_CosemObject):
    """Implement RegisterTable attributes and protocol serialization.

    Fields use snake_case; camelCase properties delegate with a
    DeprecationWarning. See the migration guide for interface aliases.
    """

    _ATTRIBUTES = (
        ("table_cell_values", "TableCellValues", DataType.ARRAY),
        ("table_cell_definition", "TableCellDefinition", GXDLMSRegisterTableDefinition),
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
    _METHODS = ("Reset Label", "Capture Label")
    """Action labels in protocol index order."""
    _MAX_VERSION = 0
    """Highest supported interface version."""

    _XML_FIELDS = (
        ("Unit", "unit", "named", None),
        ("Scaler", "scaler", "named", DataType.FLOAT64),
        ("TableCellValues", "table_cell_values", "axdr", None),
        ("TableCellDefinition", "table_cell_definition", "named", None),
    )
    """Reference XML tags, canonical field paths and serialization modes."""

    def __init__(self, ln: str = None, sn: int = 0) -> None:
        """Initialize protocol defaults.

        Args:
            ln: Six-component OBIS logical name, or None for an unassigned name.
            sn: Base address for short-name referencing; zero for logical names.
        """
        GXDLMSObject.__init__(self, ObjectType.REGISTER_TABLE, ln, sn)
        self.version = 0
        self.table_cell_values = []
        self.table_cell_definition = GXDLMSRegisterTableDefinition()
        self.unit = 0
        self._scaler = 0

    tableCellValues = _alias("table_cell_values", "tableCellValues")
    tableCellDefinition = _alias("table_cell_definition", "tableCellDefinition")

    @property
    def scaler(self) -> float:
        """Return the power-of-ten multiplier applied to raw cell values."""
        return 10.0**self._scaler

    @scaler.setter
    def scaler(self, value: float) -> None:
        """Set a positive power of ten with an Int8 exponent; otherwise raise ValueError."""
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
        """Expose the exponent on wire while the public scaler is a multiplier."""
        if fields == ("scaler", "unit"):
            return [self._scaler, self.unit]
        return super(GXDLMSRegisterTable, self)._read_field(fields)

    def get_values(self) -> list:
        """Return display values with the public scaler multiplier."""
        values = super(GXDLMSRegisterTable, self).get_values()
        values[3] = [self.scaler, self.unit]
        return values

    def set_value(self, settings, e) -> None:
        """Apply a cell definition atomically and clear values when it changes."""
        if e.index == 4:
            try:
                exponent, unit = _convert(
                    ("structure", (DataType.INT8, DataType.ENUM)), e.value, settings
                )
                self._scaler, self.unit = exponent, unit
            except (ValueError, TypeError, OverflowError):
                e.error = ErrorCode.UNMATCHED_TYPE
            return
        super(GXDLMSRegisterTable, self).set_value(settings, e)
        if e.index == 3 and not e.error:
            self.reset()

    def _validate_attribute(self, index, value):
        """Validate the wildcard and class ID before accepting a definition."""
        if index == 3:
            value.validate()

    def reset(self, client=None):
        """Clear local cells, or return reset request frames when a client is given."""
        if client is not None:
            return client.method(self, 1, 0, DataType.INT8)
        self.table_cell_values = GXArray()
        return None

    def capture(self, client=None, settings=None, server=None):
        """Capture cells atomically, or encode action 2 for a supplied client.

        Local capture resolves each group E value in settings.objects and checks
        read access. It returns an ErrorCode and retains prior cells on failure.
        Server read hooks can supply or transform values.
        """
        if client is not None:
            return client.method(self, 2, 0, DataType.INT8)
        if settings is None and server is not None:
            settings = server.settings
        if settings is None:
            return ErrorCode.UNAVAILABLE_OBJECT
        try:
            self.table_cell_definition.validate()
            definition = self.table_cell_definition
            name = definition.logical_name.split(".")
            values = GXArray()
            for group in definition.group_e_values:
                name[4] = str(group)
                target = settings.objects.find_by_ln(
                    definition.class_id, ".".join(name)
                )
                if target is None or target is self:
                    return ErrorCode.UNDEFINED_OBJECT
                index = definition.attribute_index
                if (
                    index
                    > _api_value(target, "get_attribute_count", "getAttributeCount")()
                ):
                    return ErrorCode.READ_WRITE_DENIED
                indexes = (
                    range(
                        1,
                        _api_value(target, "get_attribute_count", "getAttributeCount")()
                        + 1,
                    )
                    if index == 0
                    else (index,)
                )
                fields = []
                for position in indexes:
                    if not _api_value(target, "can_read", "canRead")(position):
                        return ErrorCode.READ_WRITE_DENIED
                    fields.append(_read_attribute(settings, server, target, position))
                values.append(_structure(fields) if index == 0 else fields[0])
            self.table_cell_values = values
            return ErrorCode.OK
        except (ValueError, TypeError, OverflowError):
            return ErrorCode.UNMATCHED_TYPE
        except Exception as error:
            from ..GXDLMSException import GXDLMSException

            if isinstance(error, GXDLMSException):
                return _api_value(error, "error_code", "errorCode")
            raise

    def invoke(self, settings, e):
        """Execute reset or capture, reporting lookup and access failures in e."""
        if e.index == 1:
            self.reset()
        elif e.index == 2:
            e.error = self.capture(settings=settings, server=e.server)
        else:
            e.error = ErrorCode.READ_WRITE_DENIED
        return None
