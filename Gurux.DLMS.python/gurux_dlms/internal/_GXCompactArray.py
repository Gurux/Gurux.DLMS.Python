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

"""Bounded recursive compact-array descriptors and lossless Standard XML values."""

import struct
from xml.sax.saxutils import escape

from ..GXArray import GXArray
from ..GXStructure import GXStructure
from ..GXByteBuffer import GXByteBuffer
from ..enums.DataType import DataType
from ..enums.TranslatorOutputType import TranslatorOutputType
from ..TranslatorTags import TranslatorTags
from ._GXDataInfo import _GXDataInfo


def _read_description(buffer, depth=0):
    """Read a bounded recursive descriptor without consuming value bytes."""
    from ._GXCommon import _GXCommon

    if depth >= 64:
        raise ValueError("Compact-array descriptor nesting exceeds 64")
    kind = DataType(buffer.get_uint8())
    if kind == DataType.STRUCTURE:
        count = _GXCommon.get_object_count(buffer)
        if count > buffer.available():
            raise IndexError("Incomplete compact-array descriptor")
        return kind, [_read_description(buffer, depth + 1) for _ in range(count)]
    if kind == DataType.ARRAY:
        return kind, (buffer.get_uint16(), _read_description(buffer, depth + 1))
    if kind == DataType.COMPACT_ARRAY:
        raise ValueError("A compact descriptor cannot contain another compact array")
    return kind, None


def _read_value(settings, buffer, description, tokens):
    """Read one described value and collect flattened Simple XML columns."""
    from ._GXCommon import _GXCommon

    kind, children = description
    if kind == DataType.STRUCTURE:
        value = GXStructure()
        value.extend(_read_value(settings, buffer, child, tokens) for child in children)
        return value
    if kind == DataType.ARRAY:
        count, child = children
        value = GXArray()
        value.extend(_read_value(settings, buffer, child, tokens) for _ in range(count))
        return value
    if kind == DataType.NONE:
        tokens.append("")
        return None
    info = _GXDataInfo()
    info.type_ = kind
    start = buffer.position
    if kind in (DataType.STRING, DataType.STRING_UTF8, DataType.OCTET_STRING):
        reader = {
            DataType.STRING: _GXCommon.get_string,
            DataType.STRING_UTF8: _GXCommon.get_utf_string,
            DataType.OCTET_STRING: lambda value, state, known: _GXCommon.get_octet_string(
                settings, value, state, known
            ),
        }[kind]
        value = reader(buffer, info, False)
    else:
        value = _GXCommon.get_data(settings, buffer, info)
    if not info.complete:
        raise IndexError("Incomplete compact-array value")
    if kind == DataType.OCTET_STRING:
        tokens.append(GXByteBuffer.hex(value, False))
    elif kind in (DataType.DATE, DataType.TIME, DataType.DATETIME):
        tokens.append(buffer.to_hex(False, start, buffer.position - start))
    elif kind == DataType.BOOLEAN:
        tokens.append("true" if value else "false")
    else:
        tokens.append(str(value))
    return value


def _append_description(xml, description):
    """Write nested descriptor XML, retaining fixed-array multiplicity."""
    from ._GXCommon import _GXCommon

    kind, children = description
    tag = _GXCommon.DATA_TYPE_OFFSET + kind
    if kind == DataType.STRUCTURE:
        xml.append_start_tag(tag)
        for child in children:
            _append_description(xml, child)
        xml.append_end_tag(tag)
    elif kind == DataType.ARRAY:
        count, child = children
        xml.append_start_tag(tag, "Qty", str(count))
        _append_description(xml, child)
        xml.append_end_tag(tag)
    else:
        xml.append_empty_tag(xml.get_data_type(kind))


def decode_compact_array(settings, buffer, info):
    """Decode one compact array from a buffer positioned after its type byte.

    Incomplete descriptors or contents restore that position and clear
    ``info.complete``. Invalid descriptors and nonprogressing rows raise
    ValueError. Standard XML retains the exact contents octets.
    """
    from ._GXCommon import _GXCommon

    start = buffer.position
    try:
        description = _read_description(buffer)
        if description[0] == DataType.ARRAY:
            raise ValueError("A compact-array root cannot be an array descriptor")
        length = _GXCommon.get_object_count(buffer)
        if length > buffer.available():
            raise IndexError("Incomplete compact-array contents")
        raw = buffer.sub_array(buffer.position, length)
        contents = GXByteBuffer(raw)
        values, rows = GXArray(), []
        while contents.available():
            position = contents.position
            tokens = []
            values.append(_read_value(settings, contents, description, tokens))
            if position == contents.position:
                raise ValueError("Compact-array row does not consume any contents")
            rows.append(tokens)
        buffer.position += length
    except IndexError:
        buffer.position = start
        info.complete = False
        return None
    if info.xml:
        xml = info.xml
        xml.append_start_tag(_GXCommon.DATA_TYPE_OFFSET + DataType.COMPACT_ARRAY)
        kind, children = description
        if kind == DataType.STRUCTURE and len(children) == 1:
            xml.append_start_tag(
                TranslatorTags.CONTENTS_DESCRIPTION, "Type", "Structure"
            )
        else:
            xml.append_start_tag(TranslatorTags.CONTENTS_DESCRIPTION)
        for child in children if kind == DataType.STRUCTURE else [description]:
            _append_description(xml, child)
        xml.append_end_tag(TranslatorTags.CONTENTS_DESCRIPTION)
        if xml.output_type == TranslatorOutputType.STANDARD_XML:
            xml.append_line(
                TranslatorTags.ARRAY_CONTENTS, None, GXByteBuffer.hex(raw, False)
            )
        else:
            xml.append_start_tag(TranslatorTags.ARRAY_CONTENTS)
            for tokens in rows:
                xml.append_line(escape(";".join(tokens)))
            xml.append_end_tag(TranslatorTags.ARRAY_CONTENTS)
        xml.append_end_tag(_GXCommon.DATA_TYPE_OFFSET + DataType.COMPACT_ARRAY)
    return values


def encode_compact_array(node, translator, state):
    """Append a compact-array XML element to the state's A-XDR output buffer.

    Simple XML columns use decimal numeric values; Standard XML contents are
    raw hexadecimal octets. Counts derive from descriptors, not indentation.
    """
    from ._GXCommon import _GXCommon

    def local(element):
        """Return a protocol name without its optional namespace prefix."""
        return element.tag.rsplit("}", 1)[-1]

    def description(element, depth=0):
        """Encode a descriptor and return its recursive type model."""
        if depth >= 64:
            raise ValueError("Compact-array descriptor nesting exceeds 64")
        text = local(element)
        code = next(
            (
                tag - _GXCommon.DATA_TYPE_OFFSET
                for tag, name in translator.tags.items()
                if tag >= _GXCommon.DATA_TYPE_OFFSET and name.lower() == text.lower()
            ),
            None,
        )
        if code is None:
            raise ValueError("Unknown compact-array data type: " + text)
        kind = DataType(code)
        state.data.set_uint8(kind)
        if kind == DataType.STRUCTURE:
            _GXCommon.set_object_count(len(element), state.data)
            return kind, [description(child, depth + 1) for child in element]
        if kind == DataType.ARRAY:
            count = int(element.attrib.get("Qty", element.attrib.get("Count", "0")))
            if len(element) != 1 or not 0 <= count <= 65535:
                raise ValueError("Invalid fixed-array descriptor")
            state.data.set_uint16(count)
            return kind, (count, description(element[0], depth + 1))
        if kind == DataType.COMPACT_ARRAY:
            raise ValueError("Nested compact arrays are not type descriptions")
        return kind, None

    fields = {local(child).replace("-", "").lower(): child for child in node}
    declared = fields["contentsdescription"]
    state.data.set_uint8(DataType.COMPACT_ARRAY)
    if len(declared) != 1 or declared.attrib.get("Type") == "Structure":
        state.data.set_uint8(DataType.STRUCTURE)
        _GXCommon.set_object_count(len(declared), state.data)
        model = DataType.STRUCTURE, [description(child) for child in declared]
    else:
        model = description(declared[0])
    contents = fields["arraycontents"]
    raw = GXByteBuffer()
    if translator.output_type == TranslatorOutputType.STANDARD_XML:
        raw.set_hex_string(contents.text or "")
    else:

        def append_value(model, columns, position):
            """Append one row's values without repeating scalar type tags."""
            kind, children = model
            if kind == DataType.STRUCTURE:
                for child in children:
                    position = append_value(child, columns, position)
                return position
            if kind == DataType.ARRAY:
                count, child = children
                for _ in range(count):
                    position = append_value(child, columns, position)
                return position
            if position >= len(columns):
                raise ValueError("Not enough compact-array columns")
            text = columns[position]
            if kind == DataType.NONE:
                return position + 1
            if kind in (DataType.DATE, DataType.TIME, DataType.DATETIME):
                raw.set_hex_string(text)
                return position + 1
            if kind in (DataType.FLOAT32, DataType.FLOAT64):
                raw.set(
                    struct.pack(">f" if kind == DataType.FLOAT32 else ">d", float(text))
                )
                return position + 1
            if kind == DataType.OCTET_STRING:
                value = GXByteBuffer.hex_to_bytes(text)
            elif kind in (DataType.STRING, DataType.STRING_UTF8, DataType.BITSTRING):
                value = text
            elif kind == DataType.BOOLEAN:
                value = text.lower() == "true" or text == "1"
            else:
                value = int(text, 10)
            encoded = GXByteBuffer()
            _GXCommon.set_data(None, encoded, kind, value)
            raw.set(encoded.sub_array(1, encoded.size - 1))
            return position + 1

        for line in (contents.text or "").splitlines():
            if line.strip():
                columns = line.strip().split(";")
                if append_value(model, columns, 0) != len(columns):
                    raise ValueError("Too many compact-array columns")
    _GXCommon.set_object_count(raw.size, state.data)
    state.data.set(raw)
