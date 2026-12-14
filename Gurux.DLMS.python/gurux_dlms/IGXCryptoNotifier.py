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
"""Public protocol APIs for IGXCryptoNotifier; obsolete spellings remain compatible."""

from ._api_migration import _canonical_api, _deprecated_method, _interface_base


import abc

ABC = _interface_base()


class IGXCryptoNotifier(ABC):
    """
    The server uses this interface to notify client connections.
    """

    __metaclass__ = abc.ABCMeta
    """Network Server component will notify events throught this interface."""

    @_canonical_api(
        "onPduEventHandler", "on_pdu_event_handler", "instance", {}, "method"
    )
    @abc.abstractmethod
    def on_pdu_event_handler(self, sender, complete, data):
        """Notifies un-ciphered PDU..

        sender : The source of the event.
        complete : Is all data received.
        data : Un-ciphered PDU."""

    onPduEventHandler = _deprecated_method(
        on_pdu_event_handler, "onPduEventHandler", "on_pdu_event_handler"
    )

    @_canonical_api("onKey", "on_key", "instance", {}, "method")
    @abc.abstractmethod
    def on_key(self, sender, args):
        """Called when the public or private key is needed
        and it's unknown.

        sender : The source of the event.
        args : Event arguments."""

    onKey = _deprecated_method(on_key, "onKey", "on_key")

    @_canonical_api("onCrypto", "on_crypto", "instance", {}, "method")
    @abc.abstractmethod
    def on_crypto(self, sender, args):
        """Called to encrypt or decrypt the data using
        external Hardware Security Module.

        sender : The source of the event.
        args : Event arguments."""

    onCrypto = _deprecated_method(on_crypto, "onCrypto", "on_crypto")
