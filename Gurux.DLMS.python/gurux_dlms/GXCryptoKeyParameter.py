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
"""Public protocol APIs for GXCryptoKeyParameter; obsolete spellings remain compatible."""

from ._api_migration import _migrated_attribute

from .enums.CryptoKeyType import CryptoKeyType
from .enums.Security import Security
from .objects.enums.SecuritySuite import SecuritySuite
from .objects.enums.SecurityPolicy import SecurityPolicy
from .objects.enums.CertificateType import CertificateType


# pylint: disable=too-many-instance-attributes,too-few-public-methods
class GXCryptoKeyParameter:
    """Protocol state and operations for GXCryptoKeyParameter."""

    def __init__(self):
        """Initialize independent protocol state using the supplied configuration."""
        self.command = 0
        # Crypto key type.
        self.key_type = CryptoKeyType.BLOCK_CIPHER
        # Is data encrypted or decrypted.
        self.encrypt = False
        # Encrypted data.
        self.encrypted = None
        # Decrypted data.
        self.plain_text = None
        # Used security.
        self.security = Security.NONE
        # Used security suite.
        self.security_suite = SecuritySuite.SUITE_0
        # Used security policy.
        self.security_policy = SecurityPolicy.NOTHING
        # Used certificate type.
        self.certificate_type = CertificateType.DIGITAL_SIGNATURE
        # System title
        self.system_title = None
        # Recipient system title.
        self.recipient_system_title = None
        # Block cipher key.
        self.block_cipher_key = None
        # Authentication key.
        self.authentication_key = None
        # Frame counter. Invocation counter.
        self.invocation_counter = 0
        # Transaction Id.
        self.transaction_id = None
        # key to used to encrypt the data.
        self.private_key = None
        # Public key to used to decrypt the data.
        self.public_key = None

    authentication_key, authenticationKey = _migrated_attribute(
        "authenticationKey", "authentication_key"
    )
    block_cipher_key, blockCipherKey = _migrated_attribute(
        "blockCipherKey", "block_cipher_key"
    )
    certificate_type, certificateType = _migrated_attribute(
        "certificateType", "certificate_type"
    )
    invocation_counter, invocationCounter = _migrated_attribute(
        "invocationCounter", "invocation_counter"
    )
    key_type, keyType = _migrated_attribute("keyType", "key_type")
    plain_text, plainText = _migrated_attribute("plainText", "plain_text")
    private_key, privateKey = _migrated_attribute("privateKey", "private_key")
    public_key, publicKey = _migrated_attribute("publicKey", "public_key")
    recipient_system_title, recipientSystemTitle = _migrated_attribute(
        "recipientSystemTitle", "recipient_system_title"
    )
    security_policy, securityPolicy = _migrated_attribute(
        "securityPolicy", "security_policy"
    )
    security_suite, securitySuite = _migrated_attribute(
        "securitySuite", "security_suite"
    )
    system_title, systemTitle = _migrated_attribute("systemTitle", "system_title")
    transaction_id, transactionId = _migrated_attribute(
        "transactionId", "transaction_id"
    )
