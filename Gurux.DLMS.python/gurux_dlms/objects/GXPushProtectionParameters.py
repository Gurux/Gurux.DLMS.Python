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
"""Public protocol APIs for GXPushProtectionParameters; obsolete spellings remain compatible."""

from .._api_migration import _canonical_api, _deprecated_property

from .enums.ProtectionType import ProtectionType
from .GXDLMSDataProtectionKey import GXDLMSDataProtectionKey


class GXPushProtectionParameters:
    """
    Push protection parameters.
    """

    def __init__(self):
        """
        Constructor.
        """
        self.__keyInfo = GXDLMSDataProtectionKey()
        self.__protectionType = ProtectionType.AUTHENTICATION
        self.__transactionId = bytearray()
        self.__originatorSystemTitle = bytearray()
        self.__recipientSystemTitle = bytearray()
        self.__otherInformation = bytearray()

    @property
    @_canonical_api("protectionType", "protection_type", "instance", {}, "fget")
    def protection_type(self):
        """Protection type."""
        return self.__protectionType

    @protection_type.setter
    @_canonical_api("protectionType", "protection_type", "instance", {}, "fset")
    def protection_type(self, value):
        """Execute the protection type operation using the supplied protocol state."""
        self.__protectionType = value

    protectionType = _deprecated_property(
        protection_type, "protectionType", "protection_type"
    )

    @property
    @_canonical_api("transactionId", "transaction_id", "instance", {}, "fget")
    def transaction_id(self):
        """Transaction Id."""
        return self.__transactionId

    @transaction_id.setter
    @_canonical_api("transactionId", "transaction_id", "instance", {}, "fset")
    def transaction_id(self, value):
        """Execute the transaction id operation using the supplied protocol state."""
        self.__transactionId = value

    transactionId = _deprecated_property(
        transaction_id, "transactionId", "transaction_id"
    )

    @property
    @_canonical_api(
        "originatorSystemTitle", "originator_system_title", "instance", {}, "fget"
    )
    def originator_system_title(self):
        """Originator system title."""
        return self.__originatorSystemTitle

    @originator_system_title.setter
    @_canonical_api(
        "originatorSystemTitle", "originator_system_title", "instance", {}, "fset"
    )
    def originator_system_title(self, value):
        """Execute the originator system title operation using the supplied protocol state."""
        self.__originatorSystemTitle = value

    originatorSystemTitle = _deprecated_property(
        originator_system_title, "originatorSystemTitle", "originator_system_title"
    )

    @property
    @_canonical_api(
        "recipientSystemTitle", "recipient_system_title", "instance", {}, "fget"
    )
    def recipient_system_title(self):
        """Recipient system title."""
        return self.__recipientSystemTitle

    @recipient_system_title.setter
    @_canonical_api(
        "recipientSystemTitle", "recipient_system_title", "instance", {}, "fset"
    )
    def recipient_system_title(self, value):
        """Execute the recipient system title operation using the supplied protocol state."""
        self.__recipientSystemTitle = value

    recipientSystemTitle = _deprecated_property(
        recipient_system_title, "recipientSystemTitle", "recipient_system_title"
    )

    @property
    @_canonical_api("otherInformation", "other_information", "instance", {}, "fget")
    def other_information(self):
        """Other information."""
        return self.__otherInformation

    @other_information.setter
    @_canonical_api("otherInformation", "other_information", "instance", {}, "fset")
    def other_information(self, value):
        """Execute the other information operation using the supplied protocol state."""
        self.__otherInformation = value

    otherInformation = _deprecated_property(
        other_information, "otherInformation", "other_information"
    )

    @property
    @_canonical_api("keyInfo", "key_info", "instance", {}, "fget")
    def key_info(self):
        """Key info."""
        return self.__keyInfo

    @key_info.setter
    @_canonical_api("keyInfo", "key_info", "instance", {}, "fset")
    def key_info(self, value):
        """Execute the key info operation using the supplied protocol state."""
        self.__keyInfo = value

    keyInfo = _deprecated_property(key_info, "keyInfo", "key_info")
