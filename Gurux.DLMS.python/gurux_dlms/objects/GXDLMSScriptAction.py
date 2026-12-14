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
"""Public protocol APIs for GXDLMSScriptAction; obsolete spellings remain compatible."""

from .._api_migration import _api_value, _migrated_attribute

from .enums import ScriptActionType
from ..enums import ObjectType
from ..enums import DataType
from ..GXByteBuffer import GXByteBuffer


# pylint: disable=bad-option-value,old-style-class,too-few-public-methods,too-many-instance-attributes
class GXDLMSScriptAction:
    #
    # Constructor.
    #
    """Protocol state and operations for GXDLMSScriptAction."""

    def __init__(self):
        """Initialize independent protocol state using the supplied configuration."""
        self.type_ = ScriptActionType.NOTHING
        self.object_type = ObjectType.NONE
        self.parameter_data_type = DataType.NONE
        # Executed object.
        self.target = None
        self.logical_name = None
        self.index = 0
        self.parameter = None

    def __str__(self):
        """Return the existing textual representation of this protocol value."""
        tmp = None
        if isinstance(self.parameter, bytearray):
            tmp = GXByteBuffer.hex(self.parameter, True)
        else:
            tmp = str(self.parameter)
        if self.target:
            return (
                self.type_.__str__()
                + " "
                + str(_api_value(self.target, "object_type", "objectType"))
                + " "
                + _api_value(self.target, "logical_name", "logicalName")
                + " "
                + str(self.index)
                + " "
                + tmp
            )
        return (
            self.type_.__str__()
            + " "
            + str(self.object_type)
            + " "
            + self.logical_name
            + " "
            + str(self.index)
            + " "
            + tmp
        )

    logical_name, logicalName = _migrated_attribute("logicalName", "logical_name")
    object_type, objectType = _migrated_attribute("objectType", "object_type")
    parameter_data_type, parameterDataType = _migrated_attribute(
        "parameterDataType", "parameter_data_type"
    )
