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
"""COSEM interface class 68: Arbitrator."""

from .._api_migration import _canonical_api


from ._cosem_support import _CosemObject, _alias
from .GXDLMSObject import GXDLMSObject
from ..enums import DataType, ObjectType
from ..enums import ErrorCode
from ._cosem_support import _encode, _convert, _legacy
from .gxdlms_action_item import GXDLMSActionItem


class GXDLMSArbitrator(_CosemObject):
    """Implement Arbitrator attributes and protocol serialization.

    Fields use snake_case; camelCase properties delegate with a
    DeprecationWarning. See the migration guide for interface aliases.
    """

    _ATTRIBUTES = (
        ("actions", "Actions", ("array", GXDLMSActionItem)),
        ("permissions_table", "PermissionsTable", ("array", DataType.BITSTRING)),
        ("weightings_table", "WeightingsTable", ("array", ("array", DataType.UINT16))),
        (
            "most_recent_requests_table",
            "MostRecentRequestsTable",
            ("array", DataType.BITSTRING),
        ),
        ("last_outcome", "LastOutcome", DataType.UINT8),
    )
    """Attribute field names, XML tags and nested AXDR types."""
    _METHODS = ("Request Action", "Reset")
    """Action labels in protocol index order."""
    _MAX_VERSION = 0
    """Highest supported interface version."""

    _XML_FIELDS = (
        ("Actions", "actions", "named", None),
        ("PermissionTable", "permissions_table", "named", None),
        ("WeightingTable", "weightings_table", "Weightings", None),
        ("MostRecentRequestsTable", "most_recent_requests_table", "named", None),
        ("LastOutcome", "last_outcome", "named", None),
    )
    """Reference XML tags, canonical field paths and serialization modes."""

    def __init__(self, ln: str = "0.0.96.3.20.255", sn: int = 0) -> None:
        """Initialize protocol defaults.

        Args:
            ln: Six-component OBIS logical name, or None for an unassigned name.
            sn: Base address for short-name referencing; zero for logical names.
        """
        GXDLMSObject.__init__(self, ObjectType.ARBITRATOR, ln, sn)
        self.version = 0
        self.actions = []
        self.permissions_table = []
        self.weightings_table = []
        self.most_recent_requests_table = []
        self.last_outcome = 0

    permissionsTable = _alias("permissions_table", "permissionsTable")
    weightingsTable = _alias("weightings_table", "weightingsTable")
    mostRecentRequestsTable = _alias(
        "most_recent_requests_table", "mostRecentRequestsTable"
    )
    lastOutcome = _alias("last_outcome", "lastOutcome")

    @_canonical_api("requestAction", "request_action", "instance", {}, "method")
    def request_action(self, client, actor: int, actions: str):
        """Return action request frames containing the actor and requested action bits."""
        fields = _convert(
            ("structure", (DataType.UINT8, DataType.BITSTRING)), [actor, actions]
        )
        data = _encode(
            None, ("structure", (DataType.UINT8, DataType.BITSTRING)), fields
        )
        return client.method(self, 1, data, DataType.STRUCTURE)

    def reset(self, client):
        """Return frames invoking the arbitrator's reset action."""
        return client.method(self, 2, 0, DataType.INT8)

    def invoke(self, settings, e):
        """Record an actor request or clear the request and weighting tables."""
        if e.index == 1:
            try:
                actor, _ = _convert(
                    ("structure", (DataType.UINT8, DataType.BITSTRING)),
                    e.parameters,
                    settings,
                )
                self.last_outcome = actor
            except (TypeError, ValueError, OverflowError):
                e.error = ErrorCode.UNMATCHED_TYPE
        elif e.index == 2:
            self.permissions_table = ["" for _ in self.permissions_table or []]
            self.weightings_table = [
                [0 for _ in row] for row in self.weightings_table or []
            ]
            self.most_recent_requests_table = [
                "" for _ in self.most_recent_requests_table or []
            ]
            self.last_outcome = 0
        else:
            e.error = ErrorCode.READ_WRITE_DENIED
        return None

    requestAction = _legacy("request_action")

    def reset(self, client):
        """Encode action 2 using client.method and return its request frames."""
        return client.method(self, 2, 0, DataType.INT8)
