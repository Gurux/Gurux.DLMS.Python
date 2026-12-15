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
"""Public protocol APIs for GXLteQualityOfService; obsolete spellings remain compatible."""

from gurux_dlms.objects.enums.LteCoverageEnhancement import LteCoverageEnhancement

from .._api_migration import _canonical_api, _deprecated_property


class GXLteQualityOfService:
    """
    Quality of service of the LTE network.
    """

    __signalQuality = 0
    "Signal quality."

    __signalLevel = 0
    "Signal level."

    __signalToNoiseRatio = 0
    "Signal to noise ratio."

    __coverageEnhancement = LteCoverageEnhancement.LEVEL0
    "Coverage enhancement."

    @property
    @_canonical_api("signalQuality", "signal_quality", "instance", {}, "fget")
    def signal_quality(self):
        """Signal quality."""
        return self.__signalQuality

    @signal_quality.setter
    @_canonical_api("signalQuality", "signal_quality", "instance", {}, "fset")
    def signal_quality(self, value):
        """Execute the signal quality operation using the supplied protocol state."""
        self.__signalQuality = value

    signalQuality = _deprecated_property(
        signal_quality, "signalQuality", "signal_quality"
    )

    @property
    @_canonical_api("signalLevel", "signal_level", "instance", {}, "fget")
    def signal_level(self):
        """Signal level."""
        return self.__signalLevel

    @signal_level.setter
    @_canonical_api("signalLevel", "signal_level", "instance", {}, "fset")
    def signal_level(self, value):
        """Execute the signal level operation using the supplied protocol state."""
        self.__signalLevel = value

    signalLevel = _deprecated_property(signal_level, "signalLevel", "signal_level")

    @property
    @_canonical_api(
        "signalToNoiseRatio", "signal_to_noise_ratio", "instance", {}, "fget"
    )
    def signal_to_noise_ratio(self):
        """Signal to noise ratio."""
        return self.__signalToNoiseRatio

    @signal_to_noise_ratio.setter
    @_canonical_api(
        "signalToNoiseRatio", "signal_to_noise_ratio", "instance", {}, "fset"
    )
    def signal_to_noise_ratio(self, value):
        """Execute the signal to noise ratio operation using the supplied protocol state."""
        self.__signalToNoiseRatio = value

    signalToNoiseRatio = _deprecated_property(
        signal_to_noise_ratio, "signalToNoiseRatio", "signal_to_noise_ratio"
    )

    @property
    @_canonical_api(
        "coverageEnhancement", "coverage_enhancement", "instance", {}, "fget"
    )
    def coverage_enhancement(self):
        """Coverage enhancement."""
        return self.__coverageEnhancement

    @coverage_enhancement.setter
    @_canonical_api(
        "coverageEnhancement", "coverage_enhancement", "instance", {}, "fset"
    )
    def coverage_enhancement(self, value):
        """Execute the coverage enhancement operation using the supplied protocol state."""
        self.__coverageEnhancement = value

    coverageEnhancement = _deprecated_property(
        coverage_enhancement, "coverageEnhancement", "coverage_enhancement"
    )
