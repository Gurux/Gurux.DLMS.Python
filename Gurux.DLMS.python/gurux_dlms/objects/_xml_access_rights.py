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
"""Read and write Gurux XML access rights for COSEM objects."""

import xml.etree.ElementTree as ET

from ..enums import AccessMode, AccessMode3, MethodAccessMode, MethodAccessMode3

ACCESS_FIELDS = ("Access", "Access3", "MethodAccess", "MethodAccess3")
ACCESS_FIELD_NAMES = frozenset(field.lower() for field in ACCESS_FIELDS)


def read_access_rights(obj, name, text):
    """Decode one Gurux XML attribute or method access field."""
    name = name.lower()
    if name == "access":
        mode, setter = AccessMode, obj.set_access
    elif name == "methodaccess":
        mode, setter = MethodAccessMode, obj.set_method_access
    elif name == "access3":
        mode, setter = AccessMode3, obj.set_access3
    else:
        mode, setter = MethodAccessMode3, obj.set_method_access3
    width = 4 if name.endswith("3") else 1
    text = text.strip()
    if len(text) % width:
        raise ValueError("Incomplete XML access right.")
    for offset in range(0, len(text), width):
        value = int(text[offset : offset + width], 16 if width == 4 else 10)
        setter(1 + offset // width, mode(value & 0x7FFF))


def write_access_rights(node, obj, version):
    """Encode the rights of an object for the given association version."""
    modern = version >= 3
    for name, count, getter in (
        (
            "Access",
            obj.get_attribute_count(),
            obj.get_access3 if modern else obj.get_access,
        ),
        (
            "MethodAccess",
            obj.get_method_count(),
            obj.get_method_access3 if modern else obj.get_method_access,
        ),
    ):
        values = (int(getter(index)) for index in range(1, count + 1))
        ET.SubElement(node, name + ("3" if modern else "")).text = "".join(
            f"{value | 0x8000:04X}" if modern else str(value) for value in values
        )
