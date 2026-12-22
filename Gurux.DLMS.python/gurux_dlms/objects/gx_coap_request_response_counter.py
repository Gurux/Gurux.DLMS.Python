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
"""Typed fields for the GXCoapRequestResponseCounter COSEM structure."""

from ._cosem_support import _CosemStructure, _alias
from ..enums import DataType


# pylint: disable=too-many-instance-attributes
class GXCoapRequestResponseCounter(_CosemStructure):
    """Mutable protocol record; fields follow the .NET reference wire order."""

    _FIELDS = (
        ("rx_requests", "RxRequests", DataType.UINT32),
        ("tx_requests", "TxRequests", DataType.UINT32),
        ("rx_response", "RxResponse", DataType.UINT32),
        ("tx_response", "TxResponse", DataType.UINT32),
        ("tx_client_error", "TxClientError", DataType.UINT32),
        ("rx_client_error", "RxClientError", DataType.UINT32),
        ("tx_server_error", "TxServerError", DataType.UINT32),
        ("rx_server_error", "RxServerError", DataType.UINT32),
    )
    """Ordered field names, XML tags and AXDR type descriptors."""

    def __init__(self) -> None:
        """Initialize an independent record with the protocol defaults."""
        self.rx_requests = 0
        self.tx_requests = 0
        self.rx_response = 0
        self.tx_response = 0
        self.tx_client_error = 0
        self.rx_client_error = 0
        self.tx_server_error = 0
        self.rx_server_error = 0

    rxRequests = _alias("rx_requests", "rxRequests")
    txRequests = _alias("tx_requests", "txRequests")
    rxResponse = _alias("rx_response", "rxResponse")
    txResponse = _alias("tx_response", "txResponse")
    txClientError = _alias("tx_client_error", "txClientError")
    rxClientError = _alias("rx_client_error", "rxClientError")
    txServerError = _alias("tx_server_error", "txServerError")
    rxServerError = _alias("rx_server_error", "rxServerError")
