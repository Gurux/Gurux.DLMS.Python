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
"""Public protocol APIs for GXDLMSExceptionResponse; obsolete spellings remain compatible."""

from ._api_migration import _migrated_attribute

from .enums.StateError import StateError
from .enums.ExceptionServiceError import ExceptionServiceError


class GXDLMSExceptionResponse(Exception):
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
    def __init__(self, error=None, type_=None, value=0):
        """Initialize independent protocol state using the supplied configuration."""
        Exception.__init__(
            self, self.__getStateError(error) + ". " + self.__getServiceError(type_)
        )
        self.exception_state_error = error
        self.exception_service_error = type_
        self.service_error_value = value

    @classmethod
    def __getStateError(cls, stateError):
        str_ = ""
        if stateError == StateError.SERVICE_NOT_ALLOWED:
            str_ = "Service not allowed"
        elif stateError == StateError.SERVICE_UNKNOWN:
            str_ = "Service unknown"
        return str_

    @classmethod
    def __getServiceError(cls, error):
        str_ = ""
        if error == ExceptionServiceError.OPERATION_NOT_POSSIBLE:
            str_ = "Operation not possible"
        elif error == ExceptionServiceError.SERVICE_NOT_SUPPORTED:
            str_ = "Service not supported"
        elif error == ExceptionServiceError.OTHER_REASON:
            str_ = "Other reason"
        elif error == ExceptionServiceError.PDU_TOO_LONG:
            str_ = "PDU is too long"
        elif error == ExceptionServiceError.DECIPHERING_ERROR:
            str_ = "Ciphering failed"
        elif error == ExceptionServiceError.INVOCATION_COUNTER_ERROR:
            str_ = "Invocation counter is invalid."
        return str_

    exception_service_error, exceptionServiceError = _migrated_attribute(
        "exceptionServiceError", "exception_service_error"
    )
    exception_state_error, exceptionStateError = _migrated_attribute(
        "exceptionStateError", "exception_state_error"
    )
    service_error_value, serviceErrorValue = _migrated_attribute(
        "serviceErrorValue", "service_error_value"
    )
