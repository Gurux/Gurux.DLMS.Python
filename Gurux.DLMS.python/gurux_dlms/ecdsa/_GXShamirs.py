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
"""Public protocol APIs for _GXShamirs; obsolete spellings remain compatible."""

from .._api_migration import _canonical_api, _deprecated_method

from .GXEccPoint import GXEccPoint


class _GXShamirs:
    """
    This class implements GXShamir's trick.
    """

    @classmethod
    def __pointAdd(cls, curve, ret, p1, p2):
        """
        Add points.

            Parameters:
                curve: Used curve.
                ret: Result.
                p1: Point 1.
                p2: Point 2.
        """
        # (0, 0) represents the point at infinity on the supported curves.
        if p1.x == 0 and p1.y == 0:
            ret.x, ret.y = p2.x, p2.y
            return
        if p2.x == 0 and p2.y == 0:
            ret.x, ret.y = p1.x, p1.y
            return
        if p1.x == p2.x:
            if (p1.y + p2.y) % curve.p == 0:
                ret.x = ret.y = 0
            else:
                cls._pointDouble(curve, ret, p1)
            return
        # Calculate lambda.
        ydiff = p2.y
        ydiff -= p1.y
        xdiff = p2.x
        xdiff -= p1.x
        xdiff = pow(xdiff, -1, curve.p)
        lambda_ = ydiff
        lambda_ *= xdiff
        lambda_ %= curve.p
        # calculate resulting x coord.
        ret.x = lambda_
        ret.x *= lambda_
        ret.x -= p1.x
        ret.x -= p2.x
        ret.x %= curve.p
        # calculate resulting y coord
        ret.y = p1.x
        ret.y -= ret.x
        ret.y *= lambda_
        ret.y -= p1.y
        ret.y %= curve.p

    @classmethod
    def _pointDouble(cls, curve, ret, p1):
        """
        Double point.

            Parameters:
                curve: Used curve.
                ret: Result value.
                p1: Point to double
        """
        if p1.y == 0:
            ret.x = ret.y = 0
            return
        numer = p1.x
        numer *= p1.x
        numer *= 3
        numer += curve.a
        denom = p1.y
        denom *= 2
        denom = pow(denom, -1, curve.p)
        lambda_ = int(numer)
        lambda_ *= denom
        lambda_ %= curve.p
        # calculate resulting x coord
        ret.x = lambda_
        ret.x *= lambda_
        ret.x -= p1.x
        ret.x -= p1.x
        ret.x %= curve.p
        # calculate resulting y coord
        ret.y = p1.x
        ret.y -= ret.x
        ret.y *= lambda_
        ret.y -= p1.y
        ret.y %= curve.p

    @classmethod
    @_canonical_api("pointMulti", "point_multi", "class", {}, "method")
    def point_multi(cls, curve, ret, point, scalar):
        """Multiply point with big integer value.

        Parameters:
            curve: Used curve.
            ret: Return value.
            point: Point.
            scalar: Positive scalar; one returns the original point.

        Raises:
            ValueError: If the scalar is zero or negative."""
        if scalar <= 0:
            raise ValueError("Scalar must be positive.")
        if scalar == 1:
            ret.x = point.x
            ret.y = point.y
            return
        R0 = GXEccPoint(point.x, point.y)
        R1 = GXEccPoint()
        tmp = GXEccPoint()
        cls._pointDouble(curve, R1, point)
        dbits = scalar.bit_length()
        dbits -= 2
        while True:
            if scalar & 1 << dbits != 0:
                # If bit is set.
                tmp.x = R0.x
                tmp.y = R0.y
                cls.__pointAdd(curve, R0, R1, tmp)
                tmp.x = R1.x
                tmp.y = R1.y
                cls._pointDouble(curve, R1, tmp)
            else:
                tmp.x = R1.x
                tmp.y = R1.y
                cls.__pointAdd(curve, R1, R0, tmp)
                tmp.x = R0.x
                tmp.y = R0.y
                cls._pointDouble(curve, R0, tmp)
            if dbits == 0:
                break
            dbits -= 1
        ret.x = R0.x
        ret.y = R0.y

    pointMulti = _deprecated_method(point_multi, "pointMulti", "point_multi")

    # pylint: disable=too-many-arguments
    @classmethod
    def trick(cls, curve, pub, ret, u1, u2):
        """
        Count Shamir's trick.

            Parameters:
                curve: Used curve.
                pub: Public key.
                ret: Result.
                u1:
                u2:
        """
        sum_ = GXEccPoint()
        op2 = GXEccPoint(
            int.from_bytes(pub.x, byteorder="big"),
            int.from_bytes(pub.y, byteorder="big"),
        )
        cls.__pointAdd(curve, sum_, curve.g, op2)
        bits1 = u1.bit_length()
        bits2 = u2.bit_length()
        if bits1 > bits2:
            pos = bits1
        else:
            pos = bits2
        pos -= 1
        if u1 & 1 << pos != 0 and u2 & 1 << pos != 0:
            ret.x = sum_.x
            ret.y = sum_.y
        elif u1 & 1 << pos != 0:
            ret.x = curve.g.x
            ret.y = curve.g.y
        elif u2 & 1 << pos != 0:
            ret.x = op2.x
            ret.y = op2.y
        tmp = GXEccPoint()
        pos -= 1
        while pos >= 0:
            tmp.x = ret.x
            tmp.y = ret.y
            cls._pointDouble(curve, ret, tmp)
            tmp.x = ret.x
            tmp.y = ret.y
            if u1 & 1 << pos != 0 and u2 & 1 << pos != 0:
                cls.__pointAdd(curve, ret, tmp, sum_)
            elif u1 & 1 << pos != 0:
                cls.__pointAdd(curve, ret, tmp, curve.g)
            elif u2 & 1 << pos != 0:
                cls.__pointAdd(curve, ret, tmp, op2)
            pos -= 1
