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
"""Public protocol APIs for GXManufacturerCollection; obsolete spellings remain compatible."""

from __future__ import print_function

from .._api_migration import _api_slot, _api_value, _canonical_api, _deprecated_method


import xml.etree.cElementTree as ET
import datetime
import sys
import urllib.request
from os import listdir
from os.path import isfile, join
import os.path
from tempfile import NamedTemporaryFile
from .GXManufacturer import GXManufacturer
from .GXObisCode import GXObisCode
from .GXAuthentication import GXAuthentication
from .GXServerAddress import GXServerAddress
from .GXDLMSAttribute import GXDLMSAttribute
from .InactivityMode import InactivityMode
from .StartProtocolType import StartProtocolType
from .HDLCAddressType import HDLCAddressType
from ..enums import Authentication, DataType, ObjectType


#
class GXManufacturerCollection(list):
    #
    # * Find manufacturer settings by manufacturer id.
    #
    # @param id
    #            Manufacturer id.
    # found manufacturer or null.
    #
    """Protocol state and operations for GXManufacturerCollection."""

    @_canonical_api(
        "findByIdentification", "find_by_identification", "instance", {}, "method"
    )
    def find_by_identification(self, id_):
        """* Find manufacturer settings by manufacturer id. Manufacturer id. found manufacturer or null."""
        for it in self:
            if it.identification == id_:
                return it
        return None

    findByIdentification = _deprecated_method(
        find_by_identification, "findByIdentification", "find_by_identification"
    )

    #
    # @param path
    #            Is this first run.
    # Settings directory.
    #
    @classmethod
    @_canonical_api("isFirstRun", "is_first_run", "class", {}, "method")
    def is_first_run(cls, path):
        """Is this first run. Settings directory."""
        if not os.path.isdir(path):
            os.mkdir(path)
            return True
        if not os.path.isfile(os.path.join(path, "files.xml")):
            return True
        return False

    isFirstRun = _deprecated_method(is_first_run, "isFirstRun", "is_first_run")

    #
    # Check if there are any updates available in Gurux www server.
    #
    # @param path
    #            Settings directory.
    # Returns true if there are any updates available.
    #
    @classmethod
    @_canonical_api("isUpdatesAvailable", "is_updates_available", "class", {}, "method")
    def is_updates_available(cls, path):
        """Check if there are any updates available in Gurux www server. Settings directory. Returns true if there are any updates available."""
        if sys.version_info < (3, 0):
            return False
        # pylint: disable=broad-except
        if not os.path.isfile(os.path.join(path, "files.xml")):
            return True
        try:
            available = dict()
            for it in ET.parse(os.path.join(path, "files.xml")).iter():
                if it.tag == "File":
                    available[it.text] = datetime.datetime.strptime(
                        it.attrib["Modified"], "%d-%m-%Y"
                    )

            path = NamedTemporaryFile()
            path.close()
            urllib.request.urlretrieve("https://www.gurux.fi/obis/files.xml", path.name)
            for it in ET.parse(path.name).iter():
                if it.tag == "File":
                    tmp = datetime.datetime.strptime(it.attrib["Modified"], "%d-%m-%Y")
                    if not it.text in available or available[it.text] != tmp:
                        return True
        except Exception as e:
            print(e)
            return True
        return False

    isUpdatesAvailable = _deprecated_method(
        is_updates_available, "isUpdatesAvailable", "is_updates_available"
    )

    @classmethod
    @_canonical_api(
        "updateManufactureSettings",
        "update_manufacture_settings",
        "class",
        {},
        "method",
    )
    def update_manufacture_settings(cls, directory):
        #
        # Update manufacturer settings from the Gurux www server.
        #
        # directory: Target directory.
        #
        """Execute the update manufacture settings operation using the supplied protocol state."""
        if sys.version_info >= (3, 0):
            return
        if not os.path.isdir(directory):
            os.mkdir(directory)
            if not os.path.isdir(directory):
                return
        path = os.path.join(directory, "files.xml")
        urllib.request.urlretrieve("https://www.gurux.fi/obis/files.xml", path)
        for it in ET.parse(path).iter():
            if it.tag == "File":
                path = os.path.join(directory, it.text)
                urllib.request.urlretrieve("https://www.gurux.fi/obis/" + it.text, path)

    updateManufactureSettings = _deprecated_method(
        update_manufacture_settings,
        "updateManufactureSettings",
        "update_manufacture_settings",
    )

    @classmethod
    @_canonical_api(
        "readManufacturerSettings", "read_manufacturer_settings", "class", {}, "method"
    )
    def read_manufacturer_settings(cls, manufacturers, path):
        # pylint: disable=broad-except
        """Execute the read manufacturer settings operation using the supplied protocol state."""
        manufacturers = []
        files = [f for f in listdir(path) if isfile(join(path, f))]
        if files:
            for it in files:
                if it.endswith(".obx"):
                    try:
                        manufacturers.append(
                            GXManufacturerCollection.__parse(os.path.join(path, it))
                        )
                    except Exception as e:
                        print(e)
                        continue

    readManufacturerSettings = _deprecated_method(
        read_manufacturer_settings,
        "readManufacturerSettings",
        "read_manufacturer_settings",
    )

    #
    # Serialize manufacturer from the xml.
    #
    # @param in
    #            Input stream.
    # Serialized manufacturer.
    #
    @classmethod
    def __parse(cls, file):
        """Serialize manufacturer from the xml. Input stream. Serialized manufacturer."""
        man = None
        authentication = None
        for it in ET.parse(file).iter():
            if it.tag == "GXManufacturer":
                man = GXManufacturer()
            elif it.tag == "GXObisCode":
                obisCode = GXObisCode()
                _api_value(man, "obis_codes", "obisCodes").append(obisCode)
            elif it.tag == "GXAuthentication":
                authentication = GXAuthentication()
                man.settings.append(authentication)
            elif it.tag == "GXServerAddress":
                serveraddress = GXServerAddress()
                _api_value(man, "server_settings", "serverSettings").append(
                    serveraddress
                )
            elif it.tag == "GXDLMSAttributeSettings":
                att = GXDLMSAttribute()
                obisCode.attributes.append(att)
            elif it.tag == "Identification":
                man.identification = it.text
            elif it.tag == "Name":
                man.name = it.text
            elif it.tag == "UseLN":
                _api_slot(
                    man, "use_logical_name_referencing", "useLogicalNameReferencing"
                ).value = bool(it.text)
            elif it.tag == "UseIEC47":
                _api_slot(man, "use_iec47", "useIEC47").value = bool(it.text)
            elif it.tag == "ClientAddress":
                if authentication:
                    _api_slot(
                        authentication, "client_address", "clientAddress"
                    ).value = int(it.text)
            elif it.tag == "PhysicalAddress":
                if serveraddress:
                    _api_slot(
                        serveraddress, "physical_address", "physicalAddress"
                    ).value = int(it.text)
            elif it.tag == "LogicalAddress":
                if serveraddress:
                    _api_slot(
                        serveraddress, "logical_address", "logicalAddress"
                    ).value = int(it.text)
            elif it.tag == "Formula":
                if serveraddress:
                    serveraddress.formula = it.text
            elif it.tag == "HDLCAddress":
                if serveraddress:
                    _api_slot(serveraddress, "hdlc_address", "HDLCAddress").value = (
                        HDLCAddressType(int(it.text))
                    )
            elif it.tag == "Selected":
                #  Old functionality.
                continue
            elif it.tag == "InactivityMode":
                _api_slot(man, "inactivity_mode", "inactivityMode").value = (
                    InactivityMode[it.text.upper()]
                )
            elif it.tag == "Type":
                if authentication:
                    str_ = it.text.upper().replace("HIGH", "HIGH_")
                    if str_ == "HIGH_":
                        str_ = "HIGH"
                    authentication.type_ = Authentication[str_]
                else:
                    if it.text == "BinaryCodedDesimal":
                        att.type_ = DataType.BCD
                    elif it.text == "OctetString":
                        att.type_ = DataType.OCTET_STRING
                    else:
                        att.type_ = DataType[it.text.upper()]
            elif it.tag == "UIType":
                if it.text == "BinaryCodedDesimal":
                    _api_slot(att, "ui_type", "uiType").value = DataType.BCD
                elif it.text == "OctetString":
                    _api_slot(att, "ui_type", "uiType").value = DataType.OCTET_STRING
                else:
                    _api_slot(att, "ui_type", "uiType").value = DataType[
                        it.text.upper()
                    ]
            elif it.tag == "GXAuthentication":
                authentication = None
            elif it.tag == "LogicalName":
                _api_slot(obisCode, "logical_name", "logicalName").value = it.text
            elif it.tag == "Description":
                obisCode.description = it.text
            elif it.tag == "ObjectType":
                _api_slot(obisCode, "object_type", "objectType").value = ObjectType(
                    int(it.text)
                )
            elif it.tag == "Interface":
                #  Old way.  ObjectType is used now.
                continue
            elif it.tag == "Index":
                att.index = int(it.text)
            elif it.tag == "StartProtocol":
                _api_slot(man, "start_protocol", "startProtocol").value = (
                    StartProtocolType[it.text]
                )
            elif it.tag == "WebAddress":
                _api_slot(man, "web_address", "webAddress").value = it.text
            elif it.tag == "Info":
                man.info = it.text
        return man
