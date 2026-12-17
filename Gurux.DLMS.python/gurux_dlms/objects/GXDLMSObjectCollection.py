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
"""COSEM object collections, lookup and Gurux XML persistence."""

import xml.etree.ElementTree as ET
import warnings
from xml.dom import minidom

from .._api_migration import _api_slot, _api_value, _canonical_api

from .GXDLMSObject import GXDLMSObject
from ..enums import ObjectType
from .GXXmlWriter import GXXmlWriter
from .GXXmlReader import GXXmlReader
from ..GXDLMSConverter import GXDLMSConverter
from ..enums import AccessMode
from ..enums import AccessMode3
from ..enums import MethodAccessMode
from ..enums import MethodAccessMode3
from ..internal._GXLocalizer import _GXLocalizer


class GXDLMSObjectCollection(list):
    """
    Collection of DLMS objects.
    """

    #
    # Constructor.
    #
    # forParent: Parent object.
    #
    def __init__(self, for_parent=None, **kwargs):
        """Create an empty collection owned by the optional for_parent object.

        The legacy forParent keyword remains accepted with DeprecationWarning.
        Conflicting parent values and unexpected keywords raise TypeError.
        """
        if "forParent" in kwargs:
            parent = kwargs.pop("forParent")
            if for_parent is not None and for_parent is not parent:
                raise TypeError(_GXLocalizer.gettext("Conflicting parent arguments."))
            warnings.warn(
                "Use for_parent instead of forParent.", DeprecationWarning, stacklevel=2
            )
            for_parent = parent
        if kwargs:
            raise TypeError(
                _GXLocalizer.gettext("Unexpected collection constructor argument.")
            )
        # pylint: disable=super-with-arguments
        super(GXDLMSObjectCollection, self).__init__()
        self.parent = for_parent

    def append(self, item):
        """Append a GXDLMSObject and set its parent; reject other types with TypeError."""
        if not isinstance(item, GXDLMSObject):
            raise TypeError(_GXLocalizer.gettext("item is not of type GXDLMSObject"))
        # pylint: disable=super-with-arguments
        super(GXDLMSObjectCollection, self).append(item)
        item.parent = self

    def extend(self, items):
        """Append another GXDLMSObjectCollection, updating each object's parent."""
        # pylint: disable=super-with-arguments
        if not isinstance(items, GXDLMSObjectCollection):
            raise TypeError(
                _GXLocalizer.gettext("items is not of type GXDLMSObjectCollection")
            )
        for it in items:
            super(GXDLMSObjectCollection, self).append(it)
            it.parent = self

    @_canonical_api("getObjects", "get_objects", "instance", {}, "method")
    def get_objects(self, type_):
        """Return objects matching a class ID or iterable of class IDs."""
        if isinstance(type_, (int, ObjectType)):
            type_ = [type_]
        items = GXDLMSObjectCollection()
        for it in self:
            if _api_value(it, "object_type", "objectType") in type_:
                items.append(it)
        return items

    @_canonical_api("findByLN", "find_by_ln", "instance", {}, "method")
    def find_by_ln(self, type_, ln):
        """Find the first class/logical-name match, or return None.

        ObjectType.NONE accepts any class. The logical name comparison retains
        the established behavior of stripping surrounding stored whitespace."""
        for it in self:
            if (
                type_ in (ObjectType.NONE, _api_value(it, "object_type", "objectType"))
                and _api_value(it, "logical_name", "logicalName").strip() == ln
            ):
                return it
        return None

    @_canonical_api("findBySN", "find_by_sn", "instance", {}, "method")
    def find_by_sn(self, sn):
        """Find the first object with the supplied short name, or return None."""
        for it in self:
            if _api_value(it, "short_name", "shortName") == sn:
                return it
        return None

    def __str__(self):
        """Build the collection's legacy display representation."""
        return "[" + ", ".join(str(item) for item in self) + "]"

    # pylint: disable=import-outside-toplevel, broad-exception-caught
    @classmethod
    def load(cls, file_):
        """Load a Gurux XML collection, including its final leaf element.

        Args:
            file_: Filename or file object accepted by ElementTree.parse.

        Returns:
            A collection with restored access rights and resolved references.

        Raises:
            ValueError: A class name or object payload cannot be loaded.
            OSError: The source cannot be read.
            ET.ParseError: The XML is malformed.
        """
        from .._GXObjectFactory import _GXObjectFactory

        obj = None
        target = None
        type_ = None
        reader = GXXmlReader(file_, GXDLMSObjectCollection())
        _api_value(reader, "get_next", "getNext")()
        while True:
            current_element = _api_value(reader, "current_element", "currentElement")
            if _api_value(reader, "is_start_element", "isStartElement")():
                target = reader.name()
                if "Objects".lower() == target.lower():
                    _api_value(reader, "get_next", "getNext")()
                elif target.find("GXDLMS") == 0:
                    try:
                        type_ = GXDLMSConverter.value_of_object_type(target[6:])
                    except Exception:
                        # pylint:disable=raise-missing-from
                        raise ValueError("Invalid object type: " + target + ".")
                    object_element = current_element
                    obj = _GXObjectFactory.create_object(type_)
                    obj.version = 0
                    reader.objects.append(obj)
                    _api_value(reader, "get_next", "getNext")()
                elif "SN".lower() == target.lower():
                    _api_slot(obj, "short_name", "shortName").value = _api_value(
                        reader, "read_element_content_as_int", "readElementContentAsInt"
                    )("SN")
                elif "LN".lower() == target.lower():
                    _api_slot(obj, "logical_name", "logicalName").value = _api_value(
                        reader,
                        "read_element_content_as_string",
                        "readElementContentAsString",
                    )("LN")
                elif "Description".lower() == target.lower():
                    obj.description = _api_value(
                        reader,
                        "read_element_content_as_string",
                        "readElementContentAsString",
                    )("Description")
                elif "Version".lower() == target.lower():
                    obj.version = _api_value(
                        reader, "read_element_content_as_int", "readElementContentAsInt"
                    )("Version")
                elif "Access".lower() == target.lower():
                    pos = 0
                    tmp = _api_value(
                        reader,
                        "read_element_content_as_string",
                        "readElementContentAsString",
                    )("Access")
                    if tmp:
                        for it in tmp:
                            pos += 1
                            _api_value(obj, "set_access", "setAccess")(
                                pos, (AccessMode)(int(it))
                            )
                elif "Access3".lower() == target.lower():
                    tmp = _api_value(
                        reader,
                        "read_element_content_as_string",
                        "readElementContentAsString",
                    )("Access3")
                    if tmp:
                        pos = 0
                        while pos < len(tmp) / 4:
                            _api_value(obj, "set_access3", "setAccess3")(
                                1 + pos,
                                (AccessMode3)(
                                    int(tmp[4 * pos : 4 * pos + 4], 16) & ~0x8000
                                ),
                            )
                            pos += 1
                elif "MethodAccess".lower() == target.lower():
                    pos = 0
                    tmp = _api_value(
                        reader,
                        "read_element_content_as_string",
                        "readElementContentAsString",
                    )("MethodAccess")
                    if tmp:
                        for it in tmp:
                            pos += 1
                            _api_value(obj, "set_method_access", "setMethodAccess")(
                                pos, (MethodAccessMode)(int(it))
                            )
                elif "MethodAccess3".lower() == target.lower():
                    tmp = _api_value(
                        reader,
                        "read_element_content_as_string",
                        "readElementContentAsString",
                    )("MethodAccess3")
                    if tmp:
                        pos = 0
                        while pos < len(tmp) / 4:
                            _api_value(obj, "set_method_access3", "setMethodAccess3")(
                                1 + pos,
                                (MethodAccessMode3)(
                                    int(tmp[4 * pos : 4 * pos + 4], 16) & ~0x8000
                                ),
                            )
                            pos += 1
                else:
                    # pylint:disable=broad-except
                    try:
                        obj.load(reader)
                        # Preserve trailing fields added by newer XML schemas.
                        # Only direct children can be extensions.
                        remaining = list(object_element)
                        if reader.current_element in remaining:
                            obj._xml_extensions = remaining[remaining.index(reader.current_element):]
                            for field in obj._xml_extensions:
                                for _ in field.iter():
                                    if not reader.is_eof():
                                        reader.get_next()
                    except Exception as ex:
                        raise ValueError(
                            _GXLocalizer.gettext(
                                "Failed to load object {object}."
                            ).format(
                                object=(
                                    _api_value(obj, "logical_name", "logicalName")
                                    if obj is not None
                                    else target
                                )
                            )
                        ) from ex
                    obj = None
                    if _api_value(reader, "is_eof", "isEOF")():
                        break
            else:
                reader.read()
            if (
                _api_value(reader, "is_eof", "isEOF")()
                and _api_value(reader, "current_element", "currentElement")
                is current_element
            ):
                break
        for obj in reader.objects:
            if hasattr(obj, "post_load") or hasattr(obj, "postLoad"):
                _api_value(obj, "post_load", "postLoad")(reader)
        return reader.objects

    def save(self, name, settings=None):
        """Write object values, versions and access rights to a UTF-8 XML file.

        Args:
            name: Destination filename; an existing file is replaced.
            settings: Optional GXXmlWriterSettings controlling value inclusion.

        Raises:
            OSError: The destination cannot be written.
            ValueError: An object contains an invalid persisted value.
        """
        from .GXDLMSAssociationLogicalName import GXDLMSAssociationLogicalName

        writer = GXXmlWriter()
        objects = ET.Element("Objects")
        lnVersion = 2
        for it in self:
            if isinstance(it, GXDLMSAssociationLogicalName):
                lnVersion = it.version
                break

        for it in self:
            node = ET.SubElement(
                objects,
                "GXDLMS"
                + GXDLMSConverter.object_type_to_string(
                    _api_value(it, "object_type", "objectType")
                ),
            )
            if _api_value(it, "short_name", "shortName") != 0:
                ET.SubElement(node, "SN").text = str(
                    _api_value(it, "short_name", "shortName")
                )
            ET.SubElement(node, "LN").text = _api_value(
                it, "logical_name", "logicalName"
            )
            if it.version != 0:
                ET.SubElement(node, "Version").text = str(it.version)
            if it.description:
                ET.SubElement(node, "Description").text = it.description

            # Add access rights.
            if lnVersion < 3 or it.object_type == ObjectType.ASSOCIATION_SHORT_NAME:
                sb = ""
                pos = 1
                while (
                    pos
                    <= getattr(
                        it,
                        "get_attribute_count",
                        _api_value(it, "get_attribute_count", "getAttributeCount"),
                    )()
                ):
                    sb += str(int(_api_value(it, "get_access", "getAccess")(pos)))
                    pos += 1
                ET.SubElement(node, "Access").text = sb
                sb = ""
                pos = 1
                while (
                    pos
                    <= getattr(
                        it,
                        "get_method_count",
                        _api_value(it, "get_method_count", "getMethodCount"),
                    )()
                ):
                    sb += str(
                        int(_api_value(it, "get_method_access", "getMethodAccess")(pos))
                    )
                    pos += 1
                ET.SubElement(node, "MethodAccess").text = sb
            else:
                sb = ""
                pos = 1
                while (
                    pos
                    <= getattr(
                        it,
                        "get_attribute_count",
                        _api_value(it, "get_attribute_count", "getAttributeCount"),
                    )()
                ):
                    # Set highest bit to save integer with two chars.
                    value = int(_api_value(it, "get_access3", "getAccess3")(pos))
                    value |= 0x8000
                    sb += f"{value:02X}"
                    pos += 1
                ET.SubElement(node, "Access3").text = sb
                sb = ""
                pos = 1
                while (
                    pos
                    <= getattr(
                        it,
                        "get_method_count",
                        _api_value(it, "get_method_count", "getMethodCount"),
                    )()
                ):
                    # Set highest bit to save integer with two chars.
                    value = 0x8000 | _api_value(
                        it, "get_method_access3", "getMethodAccess3"
                    )(pos)
                    sb += f"{value:02X}"
                    pos += 1
                ET.SubElement(node, "MethodAccess3").text = sb

            if not settings or settings.values:
                writer.objects = []
                writer.objects.append(node)
                it.save(writer)
                for field in getattr(it, "_xml_extensions", ()):
                    if node.find(field.tag) is None:
                        node.append(field)

        str_ = minidom.parseString(
            ET.tostring(objects, encoding="utf-8", method="xml")
        ).toprettyxml(indent="  ")
        with open(name, "w", encoding="utf-8") as f:
            f.write(str_)

    def getObjects(self, type_):
        """Deprecated: use get_objects with the same class ID or iterable."""
        warnings.warn("Use get_objects instead.", DeprecationWarning, stacklevel=2)
        return self.get_objects(type_)

    getObjects.__deprecated__ = "getObjects is obsolete; use get_objects instead."

    def findByLN(self, type_, ln):
        """Deprecated: use find_by_ln with the same class ID and logical name."""
        warnings.warn("Use find_by_ln instead.", DeprecationWarning, stacklevel=2)
        return self.find_by_ln(type_, ln)

    findByLN.__deprecated__ = "findByLN is obsolete; use find_by_ln instead."

    def findBySN(self, sn):
        """Deprecated: use find_by_sn with the same short name."""
        warnings.warn("Use find_by_sn instead.", DeprecationWarning, stacklevel=2)
        return self.find_by_sn(sn)

    findBySN.__deprecated__ = "findBySN is obsolete; use find_by_sn instead."
