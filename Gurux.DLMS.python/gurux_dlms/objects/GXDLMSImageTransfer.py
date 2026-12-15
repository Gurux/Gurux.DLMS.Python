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
"""Public protocol APIs for GXDLMSImageTransfer; obsolete spellings remain compatible."""

from .._api_migration import (
    _api_value,
    _canonical_api,
    _deprecated_method,
    _migrated_attribute,
)

from .GXDLMSObject import GXDLMSObject
from .IGXDLMSBase import IGXDLMSBase
from ..enums import ErrorCode
from ..internal._GXCommon import _GXCommon
from ..GXByteBuffer import GXByteBuffer
from ..enums import ObjectType, DataType
from .enums import ImageTransferStatus
from .GXDLMSImageActivateInfo import GXDLMSImageActivateInfo
from ..internal._GXLocalizer import _GXLocalizer
from ._image_storage import ImageStorage


# pylint: disable=too-many-instance-attributes
class GXDLMSImageTransfer(GXDLMSObject, IGXDLMSBase):
    """
    Online help:
    http://www.gurux.fi/Gurux.DLMS.Objects.GXDLMSImageTransfer
    """

    def __init__(self, ln="0.0.44.0.0.255", sn=0):
        """
        Constructor.

        ln : Logical Name of the object.
        sn : Short Name of the object.
        """
        GXDLMSObject.__init__(self, ObjectType.IMAGE_TRANSFER, ln, sn)
        self.image_block_size = 200
        self._storage = None
        self.image_transferred_blocks_status = ""
        self.image_first_not_transferred_block_number = 0
        self.image_transfer_enabled = True
        self.image_activate_info = []
        self.image_transfer_status = ImageTransferStatus.IMAGE_TRANSFER_NOT_INITIATED
        self.image_size = 0
        self.image_data = None

    @_canonical_api("getValues", "get_values", "instance", {}, "method")
    def get_values(self):
        """Return native COSEM attribute values in protocol index order."""
        return [
            self.logical_name,
            self.image_block_size,
            self.image_transferred_blocks_status,
            self.image_first_not_transferred_block_number,
            self.image_transfer_enabled,
            self.image_transfer_status,
            self.image_activate_info,
        ]

    getValues = _deprecated_method(get_values, "getValues", "get_values")

    @_canonical_api(
        "getAttributeIndexToRead",
        "get_attribute_index_to_read",
        "instance",
        {},
        "method",
    )
    def get_attribute_index_to_read(self, all_):
        """Select readable attributes using the access flags and prior read state."""
        attributes = []
        #  LN is static and read only once.
        if all_ or not self.logical_name:
            attributes.append(1)
        #  ImageBlockSize
        if all_ or not self.is_read(2):
            attributes.append(2)
        #  ImageTransferredBlocksStatus
        if all_ or not self.is_read(3):
            attributes.append(3)
        #  ImageFirstNotTransferredBlockNumber
        if all_ or not self.is_read(4):
            attributes.append(4)
        #  ImageTransferEnabled
        if all_ or not self.is_read(5):
            attributes.append(5)
        #  ImageTransferStatus
        if all_ or not self.is_read(6):
            attributes.append(6)
        #  ImageActivateInfo
        if all_ or not self.is_read(7):
            attributes.append(7)
        return attributes

    getAttributeIndexToRead = _deprecated_method(
        get_attribute_index_to_read,
        "getAttributeIndexToRead",
        "get_attribute_index_to_read",
    )

    @_canonical_api(
        "getAttributeCount", "get_attribute_count", "instance", {}, "method"
    )
    def get_attribute_count(self):
        """Return the number of attributes supported by this object version."""
        return 7

    getAttributeCount = _deprecated_method(
        get_attribute_count, "getAttributeCount", "get_attribute_count"
    )

    @_canonical_api("getMethodCount", "get_method_count", "instance", {}, "method")
    def get_method_count(self):
        """Return the number of methods supported by this object version."""
        return 4

    getMethodCount = _deprecated_method(
        get_method_count, "getMethodCount", "get_method_count"
    )

    def configure_storage(self, directory, maximum, verify=None, activate=None):
        """Use bounded staging storage; verification and activation require application hooks."""
        self._storage = ImageStorage(self, directory, maximum, verify, activate)

    def invoke(self, settings, e):
        if self._storage is None:
            e.error = ErrorCode.READ_WRITE_DENIED
            return None
        return self._storage.invoke(e)

    @_canonical_api("getNames", "get_names", "instance", {}, "method")
    def get_names(self):
        """Return display labels in COSEM attribute-index order."""
        return (
            _GXLocalizer.gettext("Logical name"),
            _GXLocalizer.gettext("Image block size"),
            _GXLocalizer.gettext("Image transferred blocks status"),
            _GXLocalizer.gettext("Image first not transferred block number"),
            _GXLocalizer.gettext("Image transfer enabled"),
            _GXLocalizer.gettext("Image transfer status"),
            _GXLocalizer.gettext("Image activate info"),
        )

    getNames = _deprecated_method(get_names, "getNames", "get_names")

    @_canonical_api("getMethodNames", "get_method_names", "instance", {}, "method")
    def get_method_names(self):
        """Return display labels in COSEM method-index order."""
        return (
            _GXLocalizer.gettext("Image transfer initiate"),
            _GXLocalizer.gettext("Image block transfer"),
            _GXLocalizer.gettext("Image verify"),
            _GXLocalizer.gettext("Image activate"),
        )

    getMethodNames = _deprecated_method(
        get_method_names, "getMethodNames", "get_method_names"
    )

    @_canonical_api("getDataType", "get_data_type", "instance", {}, "method")
    def get_data_type(self, index):
        """Return the DLMS wire type of the requested attribute or value."""
        if index == 1:
            ret = DataType.OCTET_STRING
        elif index == 2:
            ret = DataType.UINT32
        elif index == 3:
            ret = DataType.BITSTRING
        elif index == 4:
            ret = DataType.UINT32
        elif index == 5:
            ret = DataType.BOOLEAN
        elif index == 6:
            ret = DataType.ENUM
        elif index == 7:
            ret = DataType.ARRAY
        else:
            raise ValueError("getDataType failed. Invalid attribute index.")
        return ret

    getDataType = _deprecated_method(get_data_type, "getDataType", "get_data_type")

    #
    # Returns value of given attribute.
    #
    @_canonical_api("getValue", "get_value", "instance", {}, "method")
    def get_value(self, settings, e):
        # pylint: disable=bad-option-value,redefined-variable-type
        """Read the requested COSEM attribute and report invalid access in the event."""
        if e.index == 1:
            ret = _GXCommon.logical_name_to_bytes(self.logical_name)
        elif e.index == 2:
            ret = self.image_block_size
        elif e.index == 3:
            ret = self.image_transferred_blocks_status
        elif e.index == 4:
            ret = self.image_first_not_transferred_block_number
        elif e.index == 5:
            ret = self.image_transfer_enabled
        elif e.index == 6:
            ret = self.image_transfer_status
        elif e.index == 7:
            data = GXByteBuffer()
            _api_value(data, "set_uint8", "setUInt8")(DataType.ARRAY)
            #  Count
            _api_value(data, "set_uint8", "setUInt8")(len(self.image_activate_info))
            for it in self.image_activate_info:
                _api_value(data, "set_uint8", "setUInt8")(DataType.STRUCTURE)
                #  Item count.
                _api_value(data, "set_uint8", "setUInt8")(int(3))
                _GXCommon.set_data(settings, data, DataType.UINT32, it.size)
                _GXCommon.set_data(
                    settings, data, DataType.OCTET_STRING, it.identification
                )
                _GXCommon.set_data(settings, data, DataType.OCTET_STRING, it.signature)
            ret = data
        else:
            ret = None
            e.error = ErrorCode.READ_WRITE_DENIED
        return ret

    getValue = _deprecated_method(get_value, "getValue", "get_value")

    #
    # Set value of given attribute.
    #
    @_canonical_api("setValue", "set_value", "instance", {}, "method")
    def set_value(self, settings, e):
        """Assign a decoded COSEM attribute and report invalid access in the event."""
        if e.index == 1:
            self.logical_name = _GXCommon.to_logical_name(e.value)
        elif e.index == 2:
            if e.value is None:
                self.image_block_size = 0
            else:
                self.image_block_size = e.value
        elif e.index == 3:
            self.image_transferred_blocks_status = str(e.value)
        elif e.index == 4:
            if e.value is None:
                self.image_first_not_transferred_block_number = 0
            else:
                self.image_first_not_transferred_block_number = e.value
        elif e.index == 5:
            if e.value is None:
                self.image_transfer_enabled = False
            else:
                self.image_transfer_enabled = e.value
        elif e.index == 6:
            # pylint: disable=bad-option-value,redefined-variable-type
            if e.value is None:
                self.image_transfer_status = (
                    ImageTransferStatus.IMAGE_TRANSFER_NOT_INITIATED
                )
            else:
                self.image_transfer_status = e.value
        elif e.index == 7:
            self.image_activate_info = []
            if e.value:
                for it in e.value:
                    item = GXDLMSImageActivateInfo()
                    item.size = it[0]
                    item.identification = it[1]
                    item.signature = it[2]
                    self.image_activate_info.append(item)
        else:
            e.error = ErrorCode.READ_WRITE_DENIED

    setValue = _deprecated_method(set_value, "setValue", "set_value")

    @_canonical_api(
        "imageTransferInitiate",
        "image_transfer_initiate",
        "instance",
        {"imageIdentifier": "image_identifier", "imageSize": "image_size"},
        "method",
    )
    def image_transfer_initiate(self, client, image_identifier, image_size):
        """Execute the image transfer initiate operation using the supplied protocol state."""
        if self.image_block_size == 0:
            raise ValueError("Invalid image block size.")
        if self.image_block_size > _api_value(
            client, "max_receive_pdu_size", "maxReceivePDUSize"
        ):
            raise ValueError("Image block size is bigger than max PDU size.")
        data = GXByteBuffer()
        _api_value(data, "set_uint8", "setUInt8")(DataType.STRUCTURE)
        _api_value(data, "set_uint8", "setUInt8")(2)
        _GXCommon.set_data(
            None, data, DataType.OCTET_STRING, _GXCommon.get_bytes(image_identifier)
        )
        _GXCommon.set_data(None, data, DataType.UINT32, image_size)
        return client.method(self, 1, data, DataType.ARRAY)

    imageTransferInitiate = _deprecated_method(
        image_transfer_initiate, "imageTransferInitiate", "image_transfer_initiate"
    )

    @_canonical_api(
        "imageBlockTransfer",
        "image_block_transfer",
        "instance",
        {
            "imageBlockValue": "image_block_value",
            "imageBlockCount": "image_block_count",
        },
        "method",
    )
    def image_block_transfer(self, client, image_block_value, image_block_count):
        """Execute the image block transfer operation using the supplied protocol state."""
        cnt = int(len(image_block_value) / self.image_block_size)
        if (len(image_block_value) % self.image_block_size) != 0:
            cnt += 1
        if image_block_count:
            image_block_count[0] = cnt
        packets = []
        pos = 0
        while pos != cnt:
            data = GXByteBuffer()
            _api_value(data, "set_uint8", "setUInt8")(DataType.STRUCTURE)
            _api_value(data, "set_uint8", "setUInt8")(2)
            _GXCommon.set_data(None, data, DataType.UINT32, pos)
            tmp = None
            len_ = len(image_block_value) - ((pos + 1) * self.image_block_size)
            #  If last packet
            if len_ < 0:
                tmp = image_block_value[pos * self.image_block_size :]
            else:
                tmp = image_block_value[
                    pos * self.image_block_size : pos * self.image_block_size
                    + self.image_block_size
                ]
            _GXCommon.set_data(None, data, DataType.OCTET_STRING, tmp)
            packets.append(client.method(self, 2, data, DataType.ARRAY))
            pos += 1
        return packets

    imageBlockTransfer = _deprecated_method(
        image_block_transfer, "imageBlockTransfer", "image_block_transfer"
    )

    @_canonical_api("imageVerify", "image_verify", "instance", {}, "method")
    def image_verify(self, client):
        """Execute the image verify operation using the supplied protocol state."""
        return client.method(self, 3, int(0), DataType.INT8)

    imageVerify = _deprecated_method(image_verify, "imageVerify", "image_verify")

    @_canonical_api("imageActivate", "image_activate", "instance", {}, "method")
    def image_activate(self, client):
        """Execute the image activate operation using the supplied protocol state."""
        return client.method(self, 4, int(0), DataType.INT8)

    imageActivate = _deprecated_method(
        image_activate, "imageActivate", "image_activate"
    )

    def load(self, reader):
        """Restore COSEM attributes from the supplied Gurux XML reader."""
        self.image_block_size = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("ImageBlockSize")
        self.image_transferred_blocks_status = _api_value(
            reader, "read_element_content_as_string", "readElementContentAsString"
        )("ImageTransferredBlocksStatus")
        self.image_first_not_transferred_block_number = _api_value(
            reader, "read_element_content_as_long", "readElementContentAsLong"
        )("ImageFirstNotTransferredBlockNumber")
        self.image_transfer_enabled = (
            _api_value(
                reader, "read_element_content_as_int", "readElementContentAsInt"
            )("ImageTransferEnabled")
            != 0
        )
        self.image_transfer_status = _api_value(
            reader, "read_element_content_as_int", "readElementContentAsInt"
        )("ImageTransferStatus")
        self.image_activate_info = []
        if _api_value(reader, "is_start_element", "isStartElement")(
            "ImageActivateInfo", True
        ):
            while _api_value(reader, "is_start_element", "isStartElement")(
                "Item", True
            ):
                it = GXDLMSImageActivateInfo()
                it.size = _api_value(
                    reader,
                    "read_element_content_as_u_long",
                    "readElementContentAsULong",
                )("Size")
                it.identification = GXByteBuffer.hex_to_bytes(
                    _api_value(
                        reader,
                        "read_element_content_as_string",
                        "readElementContentAsString",
                    )("Identification")
                )
                it.signature = GXByteBuffer.hex_to_bytes(
                    _api_value(
                        reader,
                        "read_element_content_as_string",
                        "readElementContentAsString",
                    )("Signature")
                )
                self.image_activate_info.append(it)
            _api_value(reader, "read_end_element", "readEndElement")(
                "ImageActivateInfo"
            )

    def save(self, writer):
        """Write the current COSEM attributes to the supplied Gurux XML writer."""
        _api_value(writer, "write_element_string", "writeElementString")(
            "ImageBlockSize", self.image_block_size
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "ImageTransferredBlocksStatus", self.image_transferred_blocks_status
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "ImageFirstNotTransferredBlockNumber",
            self.image_first_not_transferred_block_number,
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "ImageTransferEnabled", self.image_transfer_enabled
        )
        _api_value(writer, "write_element_string", "writeElementString")(
            "ImageTransferStatus", int(self.image_transfer_status)
        )
        _api_value(writer, "write_start_element", "writeStartElement")(
            "ImageActivateInfo"
        )
        if self.image_activate_info:
            for it in self.image_activate_info:
                _api_value(writer, "write_start_element", "writeStartElement")("Item")
                _api_value(writer, "write_element_string", "writeElementString")(
                    "Size", it.size
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "Identification", GXByteBuffer.hex(it.identification, False)
                )
                _api_value(writer, "write_element_string", "writeElementString")(
                    "Signature", GXByteBuffer.hex(it.signature, False)
                )
                _api_value(writer, "write_end_element", "writeEndElement")()
        _api_value(writer, "write_end_element", "writeEndElement")()

    image_activate_info, imageActivateInfo = _migrated_attribute(
        "imageActivateInfo", "image_activate_info"
    )
    image_block_size, imageBlockSize = _migrated_attribute(
        "imageBlockSize", "image_block_size"
    )
    image_data, imageData = _migrated_attribute("imageData", "image_data")
    image_first_not_transferred_block_number, imageFirstNotTransferredBlockNumber = (
        _migrated_attribute(
            "imageFirstNotTransferredBlockNumber",
            "image_first_not_transferred_block_number",
        )
    )
    image_size, imageSize = _migrated_attribute("imageSize", "image_size")
    image_transfer_enabled, imageTransferEnabled = _migrated_attribute(
        "imageTransferEnabled", "image_transfer_enabled"
    )
    image_transfer_status, imageTransferStatus = _migrated_attribute(
        "imageTransferStatus", "image_transfer_status"
    )
    image_transferred_blocks_status, imageTransferredBlocksStatus = _migrated_attribute(
        "imageTransferredBlocksStatus", "image_transferred_blocks_status"
    )
    logical_name, logicalName = _migrated_attribute("logicalName", "logical_name")
