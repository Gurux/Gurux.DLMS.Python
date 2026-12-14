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
"""Public protocol APIs for GXDLMSContextInformationTable; obsolete spellings remain compatible."""

from .._api_migration import _canonical_api, _deprecated_property


class GXDLMSContextInformationTable:
    """
    Contains the context information associated to each CID extension field.
    """

    __cID = ""
    "Corresponds to the 4-bit context information used for source and destination addresses (SCI, DCI)."

    __context = bytearray()
    "Context."

    __compression = None
    "Indicates if the context is valid for use in compression."

    __validLifetime = None
    "Remaining time in minutes during which the context information table is considered valid. It is updated upon reception of the advertised context."

    @property
    @_canonical_api("cID", "c_id", "instance", {}, "fget")
    def c_id(self):
        """Corresponds to the 4-bit context information used for source and destination addresses (SCI, DCI)."""
        return self.__cID

    @c_id.setter
    @_canonical_api("cID", "c_id", "instance", {}, "fset")
    def c_id(self, value):
        """Execute the c id operation using the supplied protocol state."""
        self.__cID = value

    cID = _deprecated_property(c_id, "cID", "c_id")

    @property
    def context(self):
        """
        Context.
        """
        return self.__context

    @context.setter
    def context(self, value):
        self.__context = value

    @property
    def compression(self):
        """
        Indicates if the context is valid for use in compression.
        """
        return self.__compression

    @compression.setter
    def compression(self, value):
        self.__compression = value

    @property
    @_canonical_api("validLifetime", "valid_lifetime", "instance", {}, "fget")
    def valid_lifetime(self):
        """Remaining time in minutes during which the context information table is considered valid. It is updated upon reception of the advertised context."""
        return self.__validLifetime

    @valid_lifetime.setter
    @_canonical_api("validLifetime", "valid_lifetime", "instance", {}, "fset")
    def valid_lifetime(self, value):
        """Execute the valid lifetime operation using the supplied protocol state."""
        self.__validLifetime = value

    validLifetime = _deprecated_property(
        valid_lifetime, "validLifetime", "valid_lifetime"
    )
