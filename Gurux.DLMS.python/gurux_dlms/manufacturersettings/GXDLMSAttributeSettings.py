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
"""Public protocol APIs for GXDLMSAttributeSettings; obsolete spellings remain compatible."""

from .._api_migration import (
    _api_slot,
    _canonical_api,
    _deprecated_method,
    _migrated_attribute,
)


from ..enums import DataType
from ..enums import AccessMode
from ..enums import MethodAccessMode
from ..enums import AccessMode3
from ..enums import MethodAccessMode3


###Python 2 requires this
# pylint: disable=bad-option-value,old-style-class,too-few-public-methods, too-many-instance-attributes
class GXDLMSAttributeSettings:
    """Protocol state and operations for GXDLMSAttributeSettings."""

    def __init__(self, index=0):
        #
        # Constructor.
        # index: Attribute index.
        #
        """Initialize independent protocol state using the supplied configuration."""
        self.name = ""
        self.index = index
        self.type_ = DataType.NONE
        self.ui_type = DataType.NONE
        self.access = AccessMode.READ_WRITE
        self.access3 = AccessMode3.READ_WRITE
        self.method_access = MethodAccessMode.ACCESS
        self.method_access3 = MethodAccessMode3.ACCESS
        self.static = False
        self.values = None
        self.order = 0
        self.minimum_version = 0
        self.xml = ""

    @_canonical_api("copyTo", "copy_to", "instance", {}, "method")
    def copy_to(self, target):
        """Execute the copy to operation using the supplied protocol state."""
        target.name = self.name
        target.index = self.index
        target.type_ = self.type_
        _api_slot(target, "ui_type", "uiType").value = self.ui_type
        target.access = self.access
        target.access3 = self.access3
        _api_slot(target, "method_access", "methodAccess").value = self.method_access
        _api_slot(target, "method_access3", "methodAccess3").value = self.method_access3
        target.static = self.static
        target.values = self.values
        target.order = self.order
        _api_slot(target, "minimum_version", "minimumVersion").value = (
            self.minimum_version
        )
        target.xml = self.xml

    copyTo = _deprecated_method(copy_to, "copyTo", "copy_to")

    method_access, methodAccess = _migrated_attribute("methodAccess", "method_access")
    method_access3, methodAccess3 = _migrated_attribute(
        "methodAccess3", "method_access3"
    )
    minimum_version, minimumVersion = _migrated_attribute(
        "minimumVersion", "minimum_version"
    )
    ui_type, uiType = _migrated_attribute("uiType", "ui_type")
