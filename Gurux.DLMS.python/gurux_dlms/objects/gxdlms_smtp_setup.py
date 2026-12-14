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
"""COSEM interface class 46: SmtpSetup."""

from ._cosem_support import _CosemObject, _alias
from .GXDLMSObject import GXDLMSObject
from ..enums import DataType, ObjectType


class GXDLMSSmtpSetup(_CosemObject):
    """Implement SmtpSetup attributes and protocol serialization.

    Fields use snake_case; camelCase properties delegate with a
    DeprecationWarning. See the migration guide for interface aliases.
    """

    _ATTRIBUTES = (
        ("server_port", "ServerPort", DataType.UINT16),
        ("user_name", "UserName", DataType.OCTET_STRING),
        ("login_password", "LoginPassword", DataType.OCTET_STRING),
        ("server_address", "ServerAddress", DataType.OCTET_STRING),
        ("sender_address", "SenderAddress", DataType.OCTET_STRING),
    )
    """Attribute field names, XML tags and nested AXDR types."""
    _METHODS = ()
    """Action labels in protocol index order."""
    _MAX_VERSION = 0
    """Highest supported interface version."""

    _XML_FIELDS = (
        ("ServerPort", "server_port", "named", None),
        ("UserName", "user_name", "named", None),
        ("LoginPassword", "login_password", "named", None),
        ("ServerAddress", "server_address", "named", None),
        ("SenderAddress", "sender_address", "named", None),
    )
    """Reference XML tags, canonical field paths and serialization modes."""

    def __init__(self, ln: str = "0.0.25.5.0.255", sn: int = 0) -> None:
        """Initialize protocol defaults.

        Args:
            ln: Six-component OBIS logical name, or None for an unassigned name.
            sn: Base address for short-name referencing; zero for logical names.
        """
        GXDLMSObject.__init__(self, ObjectType.SMTP_SETUP, ln, sn)
        self.version = 0
        self.server_port = 25
        self.user_name = bytearray()
        self.login_password = bytearray()
        self.server_address = bytearray()
        self.sender_address = bytearray()

    serverPort = _alias("server_port", "serverPort")
    userName = _alias("user_name", "userName")
    loginPassword = _alias("login_password", "loginPassword")
    serverAddress = _alias("server_address", "serverAddress")
    senderAddress = _alias("sender_address", "senderAddress")
