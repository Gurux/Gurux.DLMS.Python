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
"""Named and typed Gurux XML layouts for the additional COSEM objects."""

from .._api_migration import _api_value


from ..internal._GXLocalizer import _GXLocalizer

from ..enums import DataType
from ..GXByteBuffer import GXByteBuffer
from ._cosem_support import (
    _CosemStructure,
    _convert,
    _native,
    _data_type,
    _encode,
    _decode,
    _read_xml_value,
    _write_xml_value,
    _as_record,
    _decode_choices,
)

_MODEL_LAYOUTS = {
    "GXDLMSDataProtectionParameter": (
        ("ProtectionType", "protection_type"),
        ("TransactionId", "transaction_id"),
        ("OriginatorSystemTitle", "originator_system_title"),
        ("RecipientSystemTitle", "recipient_system_title"),
        ("OtherInformation", "other_information"),
        ("DataProtectionKeyType", "key_info.data_protection_key_type"),
        ("IdentifiedKey", "key_info.identified_key.key_type"),
        ("WrappedKeyType", "key_info.wrapped_key.key_type"),
        ("WrappedKey", "key_info.wrapped_key.key"),
        ("WrappedKeyParameters", "key_info.agreed_key.parameters"),
        ("AgreedKeyData", "key_info.agreed_key.data"),
    ),
}
"""Reference XML layouts whose fields differ from their wire structures."""


def _get_path(instance, path):
    """Resolve a dot-separated canonical field path without legacy aliases."""
    for name in path.split("."):
        instance = instance[int(name)] if name.isdigit() else getattr(instance, name)
    return instance


def _set_path(instance, path, value):
    """Assign a canonical field or property through its enclosing record."""
    names = path.split(".")
    for name in names[:-1]:
        instance = instance[int(name)] if name.isdigit() else getattr(instance, name)
    if names[-1].isdigit():
        instance[int(names[-1])] = value
    else:
        setattr(instance, names[-1], value)


def _descriptor(instance, path):
    """Find a stored field's type through protocol attributes or record fields."""
    names = path.split(".")
    target = instance
    result = DataType.NONE
    for name in names:
        definitions = (
            target._FIELDS
            if isinstance(target, _CosemStructure)
            else target._ATTRIBUTES
        )
        for field, _, candidate in definitions:
            if field == name:
                result = candidate
                break
            if isinstance(field, tuple) and name in field:
                result = candidate[1][field.index(name)]
                break
        else:
            if name == "_scaler":
                result = DataType.INT8
        target = getattr(target, name)
    return result


def _model_layout(model, version):
    """Return named XML fields, omitting version-one-only RF record extensions."""
    if type(model).__name__ in _MODEL_LAYOUTS:
        return _MODEL_LAYOUTS[type(model).__name__]
    fields = model._FIELDS
    if version == 0 and type(model).__name__ in (
        "GXDLMSHybridRoutingTable",
        "GXDLMSHybridRfPosEntry",
    ):
        fields = fields[:7]
    return tuple(
        (
            (
                "LN"
                if type(model).__name__ == "GXDLMSActionItem" and tag == "LogicalName"
                else tag
            ),
            name,
        )
        for name, tag, _ in fields
    )


def _write_named(writer, tag, descriptor, value, version, item_tag="Item"):
    """Write a reference-style named subtree, preserving typed time metadata."""
    if isinstance(descriptor, type) and issubclass(descriptor, _CosemStructure):
        value = _as_record(descriptor, value)
        _api_value(writer, "write_start_element", "writeStartElement")(tag)
        for child_tag, path in _model_layout(value, version):
            _write_named(
                writer,
                child_tag,
                _descriptor(value, path),
                _get_path(value, path),
                version,
            )
        _api_value(writer, "write_end_element", "writeEndElement")()
    elif isinstance(descriptor, tuple):
        kind, fields = descriptor
        _api_value(writer, "write_start_element", "writeStartElement")(tag)
        if kind == "array":
            for item in value or []:
                _write_named(writer, item_tag, fields, item, version)
        else:
            names = (
                ("Start", "End")
                if tag == "Item" and fields == ("datetime_octets", "datetime_octets")
                else ("Key", "Value")
            )
            for name, field, item in zip(names, fields, value):
                _write_named(writer, name, field, item, version)
        _api_value(writer, "write_end_element", "writeEndElement")()
    elif descriptor in ("capture_objects", "protected_objects"):
        _api_value(writer, "write_start_element", "writeStartElement")(tag)
        for target, capture in value:
            _api_value(writer, "write_start_element", "writeStartElement")("Item")
            _api_value(writer, "write_element_string", "writeElementString")(
                "ObjectType", _api_value(target, "object_type", "objectType")
            )
            _api_value(writer, "write_element_string", "writeElementString")(
                "LN", _api_value(target, "logical_name", "logicalName")
            )
            _api_value(writer, "write_element_string", "writeElementString")(
                "Attribute" if descriptor == "capture_objects" else "AI",
                _api_value(capture, "attribute_index", "attributeIndex"),
            )
            _api_value(writer, "write_element_string", "writeElementString")(
                "Data" if descriptor == "capture_objects" else "DI",
                _api_value(capture, "data_index", "dataIndex"),
            )
            if descriptor == "protected_objects":
                restriction = _native("protected_objects", [(target, capture)])[0][4]
                _write_xml_value(writer, "Restriction", restriction)
            _api_value(writer, "write_end_element", "writeEndElement")()
        _api_value(writer, "write_end_element", "writeEndElement")()
    elif descriptor in ("logical_name", "reference", "text"):
        _api_value(writer, "write_element_string", "writeElementString")(
            tag,
            (
                _api_value(value, "logical_name", "logicalName")
                if descriptor == "reference" and value
                else value if descriptor != "reference" else None
            ),
        )
    elif descriptor == "datetime_octets" or _data_type(descriptor) in (
        DataType.DATETIME,
        DataType.DATE,
        DataType.TIME,
    ):
        _write_xml_value(
            writer,
            tag,
            _native(
                DataType.DATETIME if descriptor == "datetime_octets" else descriptor,
                value,
            ),
        )
    elif descriptor == DataType.NONE:
        _write_xml_value(writer, tag, value)
    else:
        _api_value(writer, "write_element_string", "writeElementString")(tag, value)


def _read_named(node, descriptor, version, default=None):
    """Read a named XML subtree into validated native protocol fields."""
    if node.get("Type") is not None:
        value = _read_xml_value(node)
        return _convert(descriptor, value)
    if isinstance(descriptor, type) and issubclass(descriptor, _CosemStructure):
        result = descriptor()
        for tag, path in _model_layout(result, version):
            child = node.find(tag)
            if child is not None:
                _set_path(
                    result, path, _read_named(child, _descriptor(result, path), version)
                )
        return result
    if isinstance(descriptor, tuple):
        kind, fields = descriptor
        if kind == "array":
            return [_read_named(child, fields, version) for child in node]
        if len(node) != len(fields):
            raise ValueError(
                _GXLocalizer.gettext("Invalid persisted structure field count.")
            )
        return [
            _read_named(child, field, version) for child, field in zip(node, fields)
        ]
    if descriptor in ("capture_objects", "protected_objects"):
        values = []
        for item in node:
            fields = [
                int(item.findtext("ObjectType")),
                item.findtext("LN"),
                int(
                    item.findtext(
                        "Attribute" if descriptor == "capture_objects" else "AI"
                    )
                ),
                int(item.findtext("Data" if descriptor == "capture_objects" else "DI")),
            ]
            if descriptor == "protected_objects":
                restriction = item.find("Restriction")
                fields.append(
                    _read_xml_value(restriction)
                    if restriction is not None
                    else [0, None]
                )
            values.append(fields)
        return _convert(descriptor, values)
    text = node.text or ""
    if descriptor == DataType.OCTET_STRING:
        return GXByteBuffer.hex_to_bytes(text)
    if descriptor == DataType.BOOLEAN:
        return _convert(descriptor, int(text or "0"))
    if descriptor == "reference" and not text:
        return None
    return _convert(descriptor, text)


def save_object(instance, writer):
    """Save fields in the .NET reference's element order and layouts."""
    for tag, path, mode, override in instance._XML_FIELDS:
        # Version-dependent attributes are absent from older class versions.
        if path.split(".")[0] not in (
            "waveform_data_type",
            "default_raw_value",
            "_scaler",
            "reset_defaults",
        ):
            roots = [
                field
                for field, _, _ in instance._ATTRIBUTES[
                    : instance.get_attribute_count() - 1
                ]
            ]
            if not any(
                root == path.split(".")[0]
                or isinstance(root, tuple)
                and path.split(".")[0] in root
                for root in roots
            ):
                continue
        descriptor = override if override is not None else _descriptor(instance, path)
        value = _get_path(instance, path)
        if mode == "typed":
            _write_xml_value(writer, tag, _native(descriptor, value, instance.version))
        elif mode == "axdr":
            _api_value(writer, "write_element_string", "writeElementString")(
                tag,
                GXByteBuffer.hex(_encode(None, descriptor, value, instance.version)),
            )
        else:
            _write_named(
                writer,
                tag,
                descriptor,
                value,
                instance.version,
                mode if mode != "named" else "Item",
            )


def load_object(instance, reader):
    """Read recognized subtrees and always advance beyond consumed XML elements.

    Unknown fields are skipped to allow extensions. Invalid values raise
    ValueError after the rest of the object has been consumed, so the existing
    collection reader cannot loop indefinitely on an unchanged cursor.
    """
    layout = {
        tag: (path, mode, override)
        for tag, path, mode, override in instance._XML_FIELDS
    }
    error = None
    while True:
        node = _api_value(reader, "current_element", "currentElement")
        if node is None or node.tag.startswith("GXDLMS"):
            break
        entry = layout.get(node.tag)
        try:
            if entry is not None:
                path, mode, override = entry
                descriptor = (
                    override if override is not None else _descriptor(instance, path)
                )
                if mode == "axdr":
                    value = _convert(
                        descriptor,
                        _decode_choices(
                            None, GXByteBuffer.hex_to_bytes(node.text or "")
                        ),
                    )
                else:
                    value = _read_named(node, descriptor, instance.version)
                _set_path(instance, path, value)
        except (ValueError, TypeError, OverflowError, AttributeError) as exception:
            error = exception
        for _ in node.iter():
            if _api_value(reader, "is_eof", "isEOF")():
                break
            _api_value(reader, "get_next", "getNext")()
        if _api_value(reader, "is_eof", "isEOF")() and any(
            element is reader.last_element for element in node.iter()
        ):
            break
    if error is not None:
        raise ValueError(
            _GXLocalizer.gettext("Invalid persisted COSEM attribute.")
        ) from error
