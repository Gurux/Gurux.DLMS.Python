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
"""Public protocol APIs for AesGcmParameter; obsolete spellings remain compatible."""

from ._api_migration import _keyword_aliases, _migrated_attribute

from .enums.Security import Security
from .CountType import CountType


# pylint: disable=too-many-instance-attributes,too-few-public-methods
class AesGcmParameter:
    """Protocol state and operations for AesGcmParameter."""

    @_keyword_aliases(
        {
            "systemTitle": "system_title",
            "blockCipherKey": "block_cipher_key",
            "authenticationKey": "authentication_key",
        }
    )
    def __init__(
        self, tag=0, system_title=None, block_cipher_key=None, authentication_key=None
    ):
        """Constructor.

        tag : Tag.
        system_title : System title.
        block_cipher_key : Block cipher key.
        authentication_key : Authentication key."""
        # pylint: disable=import-outside-toplevel
        from .objects.enums.SecuritySuite import SecuritySuite

        self.tag = tag
        self.security = Security.NONE
        # Invocation counter.
        self.invocation_counter = 0
        # Used security suite.
        self.security_suite = SecuritySuite.SUITE_0
        # Block cipher key.
        self.block_cipher_key = block_cipher_key
        # Authentication key.
        self.authentication_key = authentication_key
        # System title.
        self.system_title = system_title
        # Recipient system title.
        self.recipient_system_title = None
        # Count type.
        self.type_ = CountType.PACKET
        # Date time.
        self.date_time = None
        # Other information.
        self.other_information = None
        # Counted tag.
        self.count_tag = None
        # Key parameters.
        self.key_parameters = None
        # Key ciphered data.
        self.key_ciphered_data = None
        # Ciphered content.
        self.ciphered_content = None
        # Shared secret is generated when connection is made.
        self.shared_secret = None
        # xml settings. This is used only on xml parser.
        self.xml = None
        # System title is not send on pre-established connecions.
        self.ignore_system_title = False
        self.broadcast = False
        self.compression = False

    authentication_key, authenticationKey = _migrated_attribute(
        "authenticationKey", "authentication_key"
    )
    block_cipher_key, blockCipherKey = _migrated_attribute(
        "blockCipherKey", "block_cipher_key"
    )
    ciphered_content, cipheredContent = _migrated_attribute(
        "cipheredContent", "ciphered_content"
    )
    count_tag, countTag = _migrated_attribute("countTag", "count_tag")
    date_time, dateTime = _migrated_attribute("dateTime", "date_time")
    ignore_system_title, ignoreSystemTitle = _migrated_attribute(
        "ignoreSystemTitle", "ignore_system_title"
    )
    invocation_counter, invocationCounter = _migrated_attribute(
        "invocationCounter", "invocation_counter"
    )
    key_ciphered_data, keyCipheredData = _migrated_attribute(
        "keyCipheredData", "key_ciphered_data"
    )
    key_parameters, keyParameters = _migrated_attribute(
        "keyParameters", "key_parameters"
    )
    other_information, otherInformation = _migrated_attribute(
        "otherInformation", "other_information"
    )
    recipient_system_title, recipientSystemTitle = _migrated_attribute(
        "recipientSystemTitle", "recipient_system_title"
    )
    security_suite, securitySuite = _migrated_attribute(
        "securitySuite", "security_suite"
    )
    shared_secret, sharedSecret = _migrated_attribute("sharedSecret", "shared_secret")
    system_title, systemTitle = _migrated_attribute("systemTitle", "system_title")
