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
"""Public protocol APIs for GXCompressionOptions; obsolete spellings remain compatible."""

from .._api_migration import _canonical_api, _deprecated_property

from ..enums.Compression import Compression
from .GXV44CompressionOptions import GXV44CompressionOptions


class GXCompressionOptions:
    """Select the algorithm and expose the original flat V.44 settings."""

    def __init__(self):
        self.algorithm = Compression.NONE
        self._v44 = GXV44CompressionOptions()

    @property
    def algorithm(self):
        return self._algorithm

    @algorithm.setter
    def algorithm(self, value):
        self._algorithm = Compression(value)

    @property
    def v44(self):
        return self._v44

    @property
    @_canonical_api("enableCompression", "enable_compression", "instance", {}, "fget")
    def enable_compression(self):
        """Is V.44 compression enabled."""
        return self.algorithm == Compression.V44

    @enable_compression.setter
    @_canonical_api("enableCompression", "enable_compression", "instance", {}, "fset")
    def enable_compression(self, value):
        """Execute the enable compression operation using the supplied protocol state."""
        self.algorithm = Compression.V44 if value else Compression.NONE

    enableCompression = _deprecated_property(
        enable_compression, "enableCompression", "enable_compression"
    )

    @property
    @_canonical_api(
        "defaultCodewordSize", "default_codeword_size", "instance", {}, "fget"
    )
    def default_codeword_size(self):
        """Default codeword size."""
        return self.v44.default_codeword_size

    @default_codeword_size.setter
    @_canonical_api(
        "defaultCodewordSize", "default_codeword_size", "instance", {}, "fset"
    )
    def default_codeword_size(self, value):
        """Execute the default codeword size operation using the supplied protocol state."""
        self.v44.default_codeword_size = value

    defaultCodewordSize = _deprecated_property(
        default_codeword_size, "defaultCodewordSize", "default_codeword_size"
    )

    @property
    @_canonical_api(
        "defaultOrdinalSize", "default_ordinal_size", "instance", {}, "fget"
    )
    def default_ordinal_size(self):
        """Default ordinal size."""
        return self.v44.default_ordinal_size

    @default_ordinal_size.setter
    @_canonical_api(
        "defaultOrdinalSize", "default_ordinal_size", "instance", {}, "fset"
    )
    def default_ordinal_size(self, value):
        """Execute the default ordinal size operation using the supplied protocol state."""
        self.v44.default_ordinal_size = value

    defaultOrdinalSize = _deprecated_property(
        default_ordinal_size, "defaultOrdinalSize", "default_ordinal_size"
    )

    @property
    @_canonical_api("maxCodewords", "max_codewords", "instance", {}, "fget")
    def max_codewords(self):
        """Gets the maximum number of codewords that can be processed."""
        return self.v44.max_codewords

    @max_codewords.setter
    @_canonical_api("maxCodewords", "max_codewords", "instance", {}, "fset")
    def max_codewords(self, value):
        """Execute the max codewords operation using the supplied protocol state."""
        self.v44.max_codewords = value

    maxCodewords = _deprecated_property(max_codewords, "maxCodewords", "max_codewords")

    @property
    @_canonical_api(
        "maximumStringLength", "maximum_string_length", "instance", {}, "fget"
    )
    def maximum_string_length(self):
        """The maximum string length."""
        return self.v44.maximum_string_length

    @maximum_string_length.setter
    @_canonical_api(
        "maximumStringLength", "maximum_string_length", "instance", {}, "fset"
    )
    def maximum_string_length(self, value):
        """Execute the maximum string length operation using the supplied protocol state."""
        self.v44.maximum_string_length = value

    maximumStringLength = _deprecated_property(
        maximum_string_length, "maximumStringLength", "maximum_string_length"
    )

    @property
    @_canonical_api("maxDictionarySize", "max_dictionary_size", "instance", {}, "fget")
    def max_dictionary_size(self):
        """Max dictionary size."""
        return self.v44.history_limit

    @max_dictionary_size.setter
    @_canonical_api("maxDictionarySize", "max_dictionary_size", "instance", {}, "fset")
    def max_dictionary_size(self, value):
        """Execute the max dictionary size operation using the supplied protocol state."""
        self.v44.history_limit = value

    maxDictionarySize = _deprecated_property(
        max_dictionary_size, "maxDictionarySize", "max_dictionary_size"
    )
