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
"""Public protocol APIs for GXDLMSConfirmedServiceError; obsolete spellings remain compatible."""

from ._api_migration import _migrated_attribute

from .ServiceError import ServiceError
from .ConfirmedServiceError import ConfirmedServiceError
from .enums.ApplicationReference import ApplicationReference
from .enums.VdeStateError import VdeStateError
from .enums.HardwareResource import HardwareResource
from .enums.Definition import Definition
from .enums.Access import Access
from .enums.Service import Service
from .enums.Initiate import Initiate
from .enums.LoadDataSet import LoadDataSet
from .enums.Task import Task


class GXDLMSConfirmedServiceError(Exception):
    """
    DLMS specific exception class that has error description available from getDescription method.
    """

    #
    # Constructor for Confirmed ServiceError.
    #
    # @param service
    # @param type
    # @param value
    #
    def __init__(self, service=None, type_=None, value=0):
        """Initialize independent protocol state using the supplied configuration."""
        Exception.__init__(
            self,
            "ServiceError "
            + self.__getConfirmedServiceError(service)
            + " exception. "
            + self.__getServiceError(type_)
            + " "
            + self.__getServiceErrorValue(type_, value),
        )
        self.confirmed_service_error = service
        self.service_error = type_
        self.service_error_value = value

    @classmethod
    def __getConfirmedServiceError(cls, stateError):
        str_ = ""
        if stateError == ConfirmedServiceError.INITIATE_ERROR:
            str_ = "Initiate Error"
        elif stateError == ConfirmedServiceError.READ:
            str_ = "Read"
        elif stateError == ConfirmedServiceError.WRITE:
            str_ = "Write"
        return str_

    @classmethod
    def __getServiceError(cls, error):
        str_ = ""
        if error == ServiceError.APPLICATION_REFERENCE:
            str_ = "Application reference"
        elif error == ServiceError.HARDWARE_RESOURCE:
            str_ = "Hardware resource"
        elif error == ServiceError.VDE_STATE_ERROR:
            str_ = "Vde state error"
        elif error == ServiceError.SERVICE:
            str_ = "Service"
        elif error == ServiceError.DEFINITION:
            str_ = "Definition"
        elif error == ServiceError.ACCESS:
            str_ = "Access"
        elif error == ServiceError.INITIATE:
            str_ = "Initiate"
        elif error == ServiceError.LOAD_DATASET:
            str_ = "Load dataset"
        elif error == ServiceError.TASK:
            str_ = "Task"
        elif error == ServiceError.OTHER_ERROR:
            str_ = "Other Error"
        return str_

    @classmethod
    def __getServiceErrorValue(cls, error, value):
        str_ = ""
        if error == ServiceError.APPLICATION_REFERENCE:
            str_ = str(ApplicationReference(value))
        elif error == ServiceError.HARDWARE_RESOURCE:
            str_ = str(HardwareResource(value))
        elif error == ServiceError.VDE_STATE_ERROR:
            str_ = str(VdeStateError(value))
        elif error == ServiceError.SERVICE:
            str_ = str(Service(value))
        elif error == ServiceError.DEFINITION:
            str_ = str(Definition(value))
        elif error == ServiceError.ACCESS:
            str_ = str(Access(value))
        elif error == ServiceError.INITIATE:
            str_ = str(Initiate(value))
        elif error == ServiceError.LOAD_DATASET:
            str_ = str(LoadDataSet(value))
        elif error == ServiceError.TASK:
            str_ = str(Task(value))
        elif error == ServiceError.OTHER_ERROR:
            str_ = str(value)
        return str_

    confirmed_service_error, confirmedServiceError = _migrated_attribute(
        "confirmedServiceError", "confirmed_service_error"
    )
    service_error, serviceError = _migrated_attribute("serviceError", "service_error")
    service_error_value, serviceErrorValue = _migrated_attribute(
        "serviceErrorValue", "service_error_value"
    )
