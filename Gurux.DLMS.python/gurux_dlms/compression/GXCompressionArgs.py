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
"""Public protocol APIs for GXCompressionArgs; obsolete spellings remain compatible."""

from .._api_migration import _canonical_api, _deprecated_property, _keyword_aliases


class GXCompressionArgs:
    """
    V.44 compression event arguments.
    """

    @_keyword_aliases({"inputData": "input_data"})
    def __init__(self, operation, options, input_data):
        """Initialize GXCompressionArgs with the supplied configuration."""
        self.__operation = operation
        self.__options = options
        self.__inputData = input_data
        self.__outputData = None

    @property
    def operation(self):
        """
        Gets the compression operation to perform.
        """
        return self.__operation

    @property
    def options(self):
        """
        Gets the compression options for the V.44 compression.
        """
        return self.__options

    @property
    @_canonical_api("inputData", "input_data", "instance", {}, "fget")
    def input_data(self):
        """Gets the input data that is being compressed or decompressed."""
        return self.__inputData

    inputData = _deprecated_property(input_data, "inputData", "input_data")

    @property
    @_canonical_api("outputData", "output_data", "instance", {}, "fget")
    def output_data(self):
        """Gets the output data produced by the compression or decompression
        operation."""
        return self.__outputData

    @output_data.setter
    @_canonical_api("outputData", "output_data", "instance", {}, "fset")
    def output_data(self, value):
        """Execute the output data operation using the supplied protocol state."""
        self.__outputData = value

    outputData = _deprecated_property(output_data, "outputData", "output_data")
