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
"""Public protocol APIs for GXDLMSException; obsolete spellings remain compatible."""

from ._api_migration import (
    _canonical_api,
    _deprecated_method,
    _keyword_aliases,
    _migrated_attribute,
)

from .enums import AssociationResult, ErrorCode, SourceDiagnostic


class GXDLMSException(Exception):
    """
    DLMS specific exception class that has error description available from
    GetDescription method.
    """

    @_keyword_aliases({"errCode": "err_code", "serviceErr": "service_err"})
    def __init__(self, err_code, service_err=None):
        """Initialize GXDLMSException with the supplied configuration."""
        if isinstance(err_code, AssociationResult):
            Exception.__init__(
                self,
                "Connection is "
                + self.get_result(err_code)
                + "\r\n"
                + self.get_diagnostic(service_err),
            )
            self.result = err_code
            self.diagnostic = service_err
        else:
            Exception.__init__(self, self.get_description(err_code))
        self.error_code = err_code

    #
    # Get result as a string.
    #
    # @param result
    #            Enumeration value of AssociationResult.
    # String description of AssociationResult.
    #
    @classmethod
    @_canonical_api("getResult", "get_result", "class", {}, "method")
    def get_result(cls, result):
        """Get result as a string. Enumeration value of AssociationResult. String description of AssociationResult."""
        if result == AssociationResult.PERMANENT_REJECTED:
            ret = "permanently rejected"
        elif result == AssociationResult.TRANSIENT_REJECTED:
            ret = "transient rejected"
        else:
            ret = "Invalid error code."
        return ret

    getResult = _deprecated_method(get_result, "getResult", "get_result")

    #
    # Get diagnostic as a string.
    #
    # @param value
    #            Enumeration value of SourceDiagnostic.
    # String description of SourceDiagnostic.
    #
    @classmethod
    @_canonical_api("getDiagnostic", "get_diagnostic", "class", {}, "method")
    def get_diagnostic(cls, value):
        """Get diagnostic as a string. Enumeration value of SourceDiagnostic. String description of SourceDiagnostic."""
        if value == SourceDiagnostic.NO_REASON_GIVEN:
            ret = "No reason is given."
        elif value == SourceDiagnostic.NOT_SUPPORTED:
            ret = "The application context name is not supported."
        elif value == SourceDiagnostic.NOT_RECOGNISED:
            ret = "The authentication mechanism name is not recognized."
        elif value == SourceDiagnostic.MECHANISM_NAME_REGUIRED:
            ret = "Authentication mechanism name is required."
        elif value == SourceDiagnostic.AUTHENTICATION_FAILURE:
            ret = "Authentication failure."
        elif value == SourceDiagnostic.AUTHENTICATION_REQUIRED:
            ret = "Authentication is required."
        else:
            ret = "Invalid error code."
        return ret

    getDiagnostic = _deprecated_method(
        get_diagnostic, "getDiagnostic", "get_diagnostic"
    )

    @classmethod
    @_canonical_api(
        "getDescription", "get_description", "class", {"errCode": "err_code"}, "method"
    )
    def get_description(cls, err_code):
        """Return the current description value."""
        if err_code == ErrorCode.REJECTED:
            str_ = "Rejected"
        elif err_code == ErrorCode.OK:
            str_ = ""
        elif err_code == ErrorCode.HARDWARE_FAULT:
            str_ = "Access Error : Device reports a hardware fault."
        elif err_code == ErrorCode.TEMPORARY_FAILURE:
            str_ = "Access Error : Device reports a temporary failure."
        elif err_code == ErrorCode.READ_WRITE_DENIED:
            str_ = "Access Error : Device reports Read-Write denied."
        elif err_code == ErrorCode.UNDEFINED_OBJECT:
            str_ = "Access Error : Device reports a undefined object."
        elif err_code == ErrorCode.INCONSISTENT_CLASS:
            str_ = "Access Error : " + "Device reports a inconsistent Class or object."
        elif err_code == ErrorCode.UNAVAILABLE_OBJECT:
            str_ = "Access Error : Device reports a unavailable object."
        elif err_code == ErrorCode.UNMATCHED_TYPE:
            str_ = "Access Error : Device reports a unmatched type."
        elif err_code == ErrorCode.ACCESS_VIOLATED:
            str_ = "Access Error : Device reports scope of access violated."
        elif err_code == ErrorCode.DATA_BLOCK_UNAVAILABLE:
            str_ = "Access Error : Data Block Unavailable."
        elif err_code == ErrorCode.LONG_GET_OR_READ_ABORTED:
            str_ = "Access Error : Long Get Or Read Aborted."
        elif err_code == ErrorCode.NO_LONG_GET_OR_READ_IN_PROGRESS:
            str_ = "Access Error : No Long Get Or Read In Progress."
        elif err_code == ErrorCode.LONG_SET_OR_WRITE_ABORTED:
            str_ = "Access Error : Long Set Or Write Aborted."
        elif err_code == ErrorCode.NO_LONG_SET_OR_WRITE_IN_PROGRESS:
            str_ = "Access Error : No Long Set Or Write In Progress."
        elif err_code == ErrorCode.DATA_BLOCK_NUMBER_INVALID:
            str_ = "Access Error : Data Block Number Invalid."
        elif err_code == ErrorCode.OTHER_REASON:
            str_ = "Access Error : Other Reason."
        else:
            str_ = "Access Error : Unknown error."
        return str_

    getDescription = _deprecated_method(
        get_description, "getDescription", "get_description"
    )

    error_code, errorCode = _migrated_attribute("errorCode", "error_code")
