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
"""Public protocol APIs for IGXDLMSBase; obsolete spellings remain compatible."""

from .._api_migration import _canonical_api, _deprecated_method, _interface_base


from abc import ABCMeta, abstractmethod

ABC = _interface_base()


class IGXDLMSBase(ABC):

    # Returns collection of attributes to read.  If attribute is static and
    # already read or device is returned HW error it is not returned.
    #
    # @param all_
    #            All are attributes get.
    # @return Collection of attributes to read.
    """Protocol state and operations for IGXDLMSBase."""

    @_canonical_api(
        "getAttributeIndexToRead",
        "get_attribute_index_to_read",
        "instance",
        {},
        "method",
    )
    @abstractmethod
    def get_attribute_index_to_read(self, all_):
        """Select readable attributes using the access flags and prior read state."""

    getAttributeIndexToRead = _deprecated_method(
        get_attribute_index_to_read,
        "getAttributeIndexToRead",
        "get_attribute_index_to_read",
    )

    # @return Amount of attributes.
    @_canonical_api(
        "getAttributeCount", "get_attribute_count", "instance", {}, "method"
    )
    @abstractmethod
    def get_attribute_count(self):
        """Return the number of attributes supported by this object version."""

    getAttributeCount = _deprecated_method(
        get_attribute_count, "getAttributeCount", "get_attribute_count"
    )

    # @return Amount of methods.
    @_canonical_api("getMethodCount", "get_method_count", "instance", {}, "method")
    @abstractmethod
    def get_method_count(self):
        """Amount of methods."""

    getMethodCount = _deprecated_method(
        get_method_count, "getMethodCount", "get_method_count"
    )

    # @return Names of attribute indexes.
    @_canonical_api("getNames", "get_names", "instance", {}, "method")
    @abstractmethod
    def get_names(self):
        """Names of attribute indexes."""

    getNames = _deprecated_method(get_names, "getNames", "get_names")

    # @return Names of attribute indexes.
    @_canonical_api("getMethodNames", "get_method_names", "instance", {}, "method")
    @abstractmethod
    def get_method_names(self):
        """Names of attribute indexes"""

    getMethodNames = _deprecated_method(
        get_method_names, "getMethodNames", "get_method_names"
    )

    # Returns value of given attribute.
    #
    # @param settings
    #            DLMS settings.
    # @param e
    #            Get parameter.
    # @return Returned value.
    @_canonical_api("getValue", "get_value", "instance", {}, "method")
    @abstractmethod
    def get_value(self, settings, e):
        """Read the requested COSEM attribute and report invalid access in the event."""

    getValue = _deprecated_method(get_value, "getValue", "get_value")

    # Set value of given attribute.
    #
    # @param settings
    #            DLMS settings.
    # @param e
    #            Set parameter.
    @_canonical_api("setValue", "set_value", "instance", {}, "method")
    @abstractmethod
    def set_value(self, settings, e):
        """Assign a decoded COSEM attribute and report invalid access in the event."""

    setValue = _deprecated_method(set_value, "setValue", "set_value")

    # Server calls invoke method.
    #
    # @param settings
    #            Server settings.
    # @param e
    #            Invoke parameter.
    # @return Reply for the client.
    @abstractmethod
    def invoke(self, settings, e):
        """This is interface method"""

    # Load object content from XML.
    #
    # @param reader
    #            XML reader.
    @abstractmethod
    def load(self, reader):
        """This is interface method"""

    # Save object content to XML.
    #
    # @param writer
    #            XML writer.
    @abstractmethod
    def save(self, writer):
        """This is interface method"""

    # Handle actions after Load.
    #
    # @param reader
    #            XML reader.
    @_canonical_api("postLoad", "post_load", "instance", {}, "method")
    def post_load(self, reader):
        """Resolve object references after loading a COSEM collection from XML."""

    postLoad = _deprecated_method(post_load, "postLoad", "post_load")
