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
"""Public protocol APIs for IGXCompressionNotifier; obsolete spellings remain compatible."""

import abc

from .._api_migration import _canonical_api, _deprecated_method, _interface_base

ABC = _interface_base()


# pylint: disable=too-few-public-methods
class IGXCompressionNotifier(ABC):
    """
    Interface for handling V.44 compression operations.
    """

    __metaclass__ = abc.ABCMeta
    """Interface for handling V.44 compression operations."""

    @_canonical_api("onCompression", "on_compression", "instance", {}, "method")
    @abc.abstractmethod
    def on_compression(self, args):
        """Called when V.44 compression is used.

        data : Compression options."""

    onCompression = _deprecated_method(
        on_compression, "onCompression", "on_compression"
    )
