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
"""Public protocol APIs for GXDLMSSettings; obsolete spellings remain compatible."""

from __future__ import print_function

from ._api_migration import (
    _api_slot,
    _api_value,
    _canonical_api,
    _deprecated_method,
    _deprecated_property,
    _keyword_aliases,
    _migrated_attribute,
)

from .enums import (
    Priority,
    ServiceClass,
    InterfaceType,
    Authentication,
    Standard,
    HdlcFrameType,
    Conformance,
)
from .enums.DateTimeSkips import DateTimeSkips
from .ConnectionState import ConnectionState
from .objects.GXDLMSObjectCollection import GXDLMSObjectCollection
from .GXHdlcSettings import GXHdlcSettings
from .GXICipher import GXICipher
from .IGXCryptoNotifier import IGXCryptoNotifier
from .objects.enums.CertificateType import CertificateType
from .GXCryptoKeyParameter import GXCryptoKeyParameter
from .enums.ObjectType import ObjectType
from .compression.IGXCompressionNotifier import IGXCompressionNotifier
from .compression.GXCompressionOptions import GXCompressionOptions


# This class includes DLMS communication settings.
# pylint: disable=bad-option-value,too-many-public-methods,too-many-instance-attributes,old-style-class
_HANDLER_INTERFACES = (IGXCompressionNotifier, GXICipher, IGXCryptoNotifier)


class GXDLMSSettings:
    #
    # Server sender frame sequence starting number.
    #
    """Protocol state and operations for GXDLMSSettings."""
    __SERVER_START_SENDER_FRAME_SEQUENCE = 0x1E

    #
    # Server receiver frame sequence starting number.
    #
    __SERVER_START_RECEIVER_FRAME_SEQUENCE = 0xFE

    #
    # Client sender frame sequence starting number.
    #
    __CLIENT_START_SENDER_FRAME_SEQUENCE = 0xFE

    #
    # Client receiver frame sequence starting number.
    #
    __CLIENT_START_RCEIVER_FRAME_SEQUENCE = 0xE

    #
    # DLMS version number.
    #
    __DLMS_VERSION = 6
    __MAX_RECEIVE_PDU_SIZE = 0xFFFF

    @classmethod
    @_canonical_api(
        "getInitialConformance",
        "get_initial_conformance",
        "class",
        {"useLN": "use_ln"},
        "method",
    )
    def get_initial_conformance(cls, use_ln):
        """Return the current initial conformance value."""
        if use_ln:
            return (
                Conformance.GENERAL_PROTECTION
                | Conformance.BLOCK_TRANSFER_WITH_ACTION
                | Conformance.BLOCK_TRANSFER_WITH_SET_OR_WRITE
                | Conformance.BLOCK_TRANSFER_WITH_GET_OR_READ
                | Conformance.SET
                | Conformance.SELECTIVE_ACCESS
                | Conformance.ACTION
                | Conformance.MULTIPLE_REFERENCES
                | Conformance.GET
                | Conformance.ACCESS
            )
        return (
            Conformance.INFORMATION_REPORT
            | Conformance.READ
            | Conformance.UN_CONFIRMED_WRITE
            | Conformance.WRITE
            | Conformance.PARAMETERIZED_ACCESS
            | Conformance.MULTIPLE_REFERENCES
        )

    getInitialConformance = _deprecated_method(
        get_initial_conformance, "getInitialConformance", "get_initial_conformance"
    )

    #
    # Constructor.
    #
    @_keyword_aliases({"isServer": "is_server"})
    def __init__(self, is_server, parent):
        """Initialize GXDLMSSettings with the supplied configuration."""
        self.custom_challenges = False
        self.client_to_server_challenge = None
        self.server_to_client_challenge = None
        self.source_system_title = None
        self.invoke_id = 0x1
        self.long_invoke_id = 0x1
        self.priority = Priority.HIGH
        self.service_class = ServiceClass.CONFIRMED
        self.broadcast = False
        self.client_address = 0
        self.server_address = 0
        self.push_client_address = 0
        self.server_address_size = 0
        self.__useLogicalNameReferencing = True
        self.interface_type = InterfaceType.HDLC
        self.authentication = Authentication.NONE
        self.password = None
        self.kek = None
        self.count = 0
        self.index = 0
        self.target_ephemeral_key = None
        self.dlms_version = self.__DLMS_VERSION
        self.connected = ConnectionState.NONE
        self.allow_anonymous_access = False
        self.max_pdu_size = self.__MAX_RECEIVE_PDU_SIZE
        self.max_server_pdu_size = self.__MAX_RECEIVE_PDU_SIZE
        self.starting_packet_index = 1
        # Gets current block index.
        self.block_index = 1
        self.__handlers = {}
        self.block_number_ack = 0
        self.protocol_version = None
        self.is_server = is_server
        self.objects = GXDLMSObjectCollection()
        self.hdlc = GXHdlcSettings()
        self.gateway = None
        self.proposed_conformance = GXDLMSSettings.get_initial_conformance(
            self.__useLogicalNameReferencing
        )
        self.receiver_frame = 0
        self.hdlc_sequence_error = 0
        self.sender_frame = 0
        self.reset_frame_sequence()
        self.gbt_window_size = 1
        self.user_id = -1
        # Quality of service.
        self.quality_of_service = 0
        self.use_utc2_normal_time = False
        self.increase_invocation_counter_for_g_mac_authentication = False
        self.date_time_skips = DateTimeSkips.NONE
        self.standard = Standard.DLMS
        self.negotiated_conformance = Conformance.NONE
        self.invoke_id_legacy = 0
        self.command = 0
        self.command_type = 0
        self.use_custom_challenge = False
        self.pre_established_system_title = None
        # Assigned association for the server.
        self.__assignedAssociation = None

        # compression options.
        self.compression_options = GXCompressionOptions()

        self.__parent_handlers = {
            interface: parent
            for interface in _HANDLER_INTERFACES
            if isinstance(parent, interface)
        }

    #
    # Client to Server challenge.
    #
    @_canonical_api("getCtoSChallenge", "get_client_to_server_challenge", "instance", {}, "method")
    def get_client_to_server_challenge(self):
        """Client to Server challenge."""
        return self.client_to_server_challenge

    getCtoSChallenge = _deprecated_method(
        get_client_to_server_challenge, "getCtoSChallenge", "get_client_to_server_challenge"
    )
    get_cto_s_challenge = _deprecated_method(
        get_client_to_server_challenge, "get_cto_s_challenge", "get_client_to_server_challenge"
    )

    #
    # Notify client from decrypted PDU.
    #
    def _onPduEventHandler(self, complete, data):
        """Notify client from decrypted PDU."""
        handler = self._handler(IGXCryptoNotifier)
        if handler is not None:
            _api_value(handler, "on_pdu_event_handler", "onPduEventHandler")(
                handler, complete, data
            )

    def _handler(self, interface):
        return self.__handlers.get(interface, self.__parent_handlers.get(interface))

    def register_handler(self, interface, handler):
        """Bind one handler to an interface without replacing an existing binding."""
        if interface not in _HANDLER_INTERFACES:
            raise TypeError("Unsupported handler interface.")
        if not isinstance(handler, interface):
            raise TypeError(f"Expected an instance of {interface.__name__}.")
        if self._handler(interface) is not None:
            return False
        self.__handlers[interface] = handler
        return True

    def unregister_handler(self, interface, handler):
        """Remove only the matching explicit registration, leaving parents intact."""
        if interface not in _HANDLER_INTERFACES:
            raise TypeError("Unsupported handler interface.")
        if handler is None or self.__handlers.get(interface) is not handler:
            return False
        del self.__handlers[interface]
        return True

    @property
    def cipher(self):
        """Return the active cipher."""
        return self._handler(GXICipher)

    @cipher.setter
    def cipher(self, value):
        """Support legacy direct cipher replacement."""
        if value is None:
            self.__handlers.pop(GXICipher, None)
        else:
            self.__handlers[GXICipher] = value

    ciphering = cipher

    def register_compression_handler(self, handler):
        """Register a compression notifier if the role is available."""
        return self.register_handler(IGXCompressionNotifier, handler)

    def unregister_compression_handler(self, handler):
        """Remove a previously registered compression notifier."""
        return self.unregister_handler(IGXCompressionNotifier, handler)

    def register_crypto_handler(self, handler):
        """Register a crypto notifier if the role is available."""
        return self.register_handler(IGXCryptoNotifier, handler)

    def unregister_crypto_handler(self, handler):
        """Remove a previously registered crypto notifier."""
        return self.unregister_handler(IGXCryptoNotifier, handler)

    def register_cipher(self, handler):
        """Register a cipher if the role is available."""
        return self.register_handler(GXICipher, handler)

    def unregister_cipher(self, handler):
        """Remove a previously registered cipher."""
        return self.unregister_handler(GXICipher, handler)

    def _onCompression(self, args):
        """Return whether a compression handler was registered."""
        handler = self._handler(IGXCompressionNotifier)
        if handler is None:
            return False
        _api_value(handler, "on_compression", "onCompression")(args)
        return True

    #
    # @param value
    # Client to Server challenge.
    #
    @_canonical_api("setCtoSChallenge", "set_client_to_server_challenge", "instance", {}, "method")
    def set_client_to_server_challenge(self, value):
        """Client to Server challenge."""
        if not self.custom_challenges or self.client_to_server_challenge is None:
            self.client_to_server_challenge = value

    setCtoSChallenge = _deprecated_method(
        set_client_to_server_challenge, "setCtoSChallenge", "set_client_to_server_challenge"
    )
    set_cto_s_challenge = _deprecated_method(
        set_client_to_server_challenge, "set_cto_s_challenge", "set_client_to_server_challenge"
    )

    #
    # Server to Client challenge.
    #
    @_canonical_api("getStoCChallenge", "get_server_to_client_challenge", "instance", {}, "method")
    def get_server_to_client_challenge(self):
        """Server to Client challenge."""
        return self.server_to_client_challenge

    getStoCChallenge = _deprecated_method(
        get_server_to_client_challenge, "getStoCChallenge", "get_server_to_client_challenge"
    )
    get_sto_c_challenge = _deprecated_method(
        get_server_to_client_challenge, "get_sto_c_challenge", "get_server_to_client_challenge"
    )

    #
    # @param value
    # Server to Client challenge.
    #
    @_canonical_api("setStoCChallenge", "set_server_to_client_challenge", "instance", {}, "method")
    def set_server_to_client_challenge(self, value):
        """Server to Client challenge."""
        if not self.custom_challenges or self.server_to_client_challenge is None:
            self.server_to_client_challenge = value

    setStoCChallenge = _deprecated_method(
        set_server_to_client_challenge, "setStoCChallenge", "set_server_to_client_challenge"
    )
    set_sto_c_challenge = _deprecated_method(
        set_server_to_client_challenge, "set_sto_c_challenge", "set_server_to_client_challenge"
    )

    #
    # Is connection accepted.
    #
    @_canonical_api("acceptConnection", "accept_connection", "instance", {}, "method")
    def accept_connection(self):
        """Is connection accepted."""
        return (
            (self.connected & ConnectionState.DLMS) != 0
            or self.allow_anonymous_access
            or (
                self.cipher and _api_value(self.cipher, "shared_secret", "sharedSecret")
            )
        )

    acceptConnection = _deprecated_method(
        accept_connection, "acceptConnection", "accept_connection"
    )

    #
    # Reset frame sequence.
    #
    @_canonical_api(
        "resetFrameSequence", "reset_frame_sequence", "instance", {}, "method"
    )
    def reset_frame_sequence(self):
        """Reset frame sequence."""
        if self.is_server:
            self.sender_frame = self.__SERVER_START_SENDER_FRAME_SEQUENCE
            self.receiver_frame = self.__SERVER_START_RECEIVER_FRAME_SEQUENCE
        else:
            self.sender_frame = self.__CLIENT_START_SENDER_FRAME_SEQUENCE
            self.receiver_frame = self.__CLIENT_START_RCEIVER_FRAME_SEQUENCE

    resetFrameSequence = _deprecated_method(
        reset_frame_sequence, "resetFrameSequence", "reset_frame_sequence"
    )

    # pylint: disable=too-many-return-statements
    @_canonical_api("checkFrame", "check_frame", "instance", {}, "method")
    def check_frame(self, frame_, xml):
        """Check HDLC frame sequencing and record server-side errors."""
        if self.is_server:
            self.hdlc_sequence_error = 0
            if frame_ & 3 == 3:
                if frame_ == 0x93:
                    self.reset_frame_sequence()
                return True
            next_receive = (((self.receiver_frame >> 1) & 7) + 1) & 7
            next_send = (((self.sender_frame >> 1) & 7) + 1) & 7
            if frame_ & 1 == 0 and (frame_ >> 1) & 7 == (self.receiver_frame >> 1) & 7:
                self.hdlc_sequence_error = 3
            elif (frame_ >> 5) & 7 != next_send:
                self.hdlc_sequence_error = 2
            elif frame_ & 1 == 0 and (frame_ >> 1) & 7 != next_receive:
                self.hdlc_sequence_error = 1
            elif frame_ & 1 == 0:
                self.receiver_frame = frame_
            return True
        #  If notify
        if frame_ == 0x13:
            return True

        #  If U frame.
        if (frame_ & HdlcFrameType.U_FRAME) == HdlcFrameType.U_FRAME:
            if frame_ == 0x93:
                isEcho = (
                    not self.is_server
                    and frame_ == 0x93
                    and self.sender_frame in (0x10, 0xFE)
                    and self.receiver_frame == 0xE
                )
                self.reset_frame_sequence()
                return not isEcho
            if frame_ == 0x73 and not self.is_server:
                return self.sender_frame == 0xFE and self.receiver_frame == 0xE
            return True
        #  If S -frame.
        if (frame_ & HdlcFrameType.S_FRAME) == HdlcFrameType.S_FRAME:
            # If echo.
            if frame_ == (self.sender_frame & 0xF1):
                return False
            self.receiver_frame = self.increase_receiver_sequence(self.receiver_frame)
            return True
        #  Handle I-frame.
        if (self.sender_frame & 0x1) == 0:
            expected = GXDLMSSettings.increase_receiver_sequence(
                GXDLMSSettings.increase_send_sequence(self.receiver_frame)
            )
            if frame_ == expected:
                self.receiver_frame = frame_
                return True
            # If the final bit is not set.
            if (
                frame_ == (expected & ~0x10)
                and _api_value(self.hdlc, "window_size_rx", "windowSizeRX") != 1
            ):
                self.receiver_frame = frame_
                return True
            # If Final bit is not set for the previous message.
            if (self.receiver_frame & 0x10) == 0 and _api_value(
                self.hdlc, "window_size_rx", "windowSizeRX"
            ) != 1:
                expected = 0x10 | self.increase_send_sequence(self.receiver_frame)
                if frame_ == expected:
                    self.receiver_frame = frame_
                    return True
                # If the final bit is not set.
                if frame_ == (expected & ~0x10):
                    self.receiver_frame = frame_
                    return True
        else:
            expected = self.increase_send_sequence(self.receiver_frame) & 0xFF
            #  If answer for RR.
            if frame_ == expected:
                self.receiver_frame = frame_
                return True
            if frame_ == (expected & ~0x10):
                self.receiver_frame = frame_
                return True
            if _api_value(self.hdlc, "window_size_rx", "windowSizeRX") != 1:
                # If HDLC window size is bigger than one.
                expected = self.increase_receiver_sequence(
                    self.increase_send_sequence(self.receiver_frame)
                )
                if frame_ == expected:
                    self.receiver_frame = frame_
                    return True

        # If try to find data from bytestream and not real communicating.
        if xml and (
            (not self.is_server and self.receiver_frame == 0xE)
            or (self.is_server and self.receiver_frame == 0xEE)
        ):
            self.receiver_frame = frame_
            return True
        print("Invalid HDLC Frame: " + hex(frame_) + " Expected: " + hex(expected))
        return False

    checkFrame = _deprecated_method(check_frame, "checkFrame", "check_frame")

    #
    # Increase receiver sequence.
    #
    # @param value
    # Frame value.
    # Increased receiver frame sequence.
    #
    @classmethod
    @_canonical_api(
        "increaseReceiverSequence", "increase_receiver_sequence", "class", {}, "method"
    )
    def increase_receiver_sequence(cls, value):
        """Increase receiver sequence. Frame value. Increased receiver frame sequence."""
        return ((value & 0xFF) + 0x20 | 0x10 | value & 0xE) & 0xFF

    increaseReceiverSequence = _deprecated_method(
        increase_receiver_sequence,
        "increaseReceiverSequence",
        "increase_receiver_sequence",
    )

    #
    # Increase sender sequence.
    #
    # @param value
    # Frame value.
    # Increased sender frame sequence.
    #
    @classmethod
    @_canonical_api(
        "increaseSendSequence", "increase_send_sequence", "class", {}, "method"
    )
    def increase_send_sequence(cls, value):
        """Increase sender sequence. Frame value. Increased sender frame sequence."""
        return ((value & 0xF0 | (value + 0x2) & 0xE) & 0xFF) & 0xFF

    increaseSendSequence = _deprecated_method(
        increase_send_sequence, "increaseSendSequence", "increase_send_sequence"
    )

    #
    # Generates I-frame.
    # @param first
    # Is this first packet.
    # Generated I-frame
    #
    @_canonical_api("getNextSend", "get_next_send", "instance", {}, "method")
    def get_next_send(self, first):
        """Generates I-frame. Is this first packet. Generated I-frame"""
        if first:
            self.sender_frame = self.increase_receiver_sequence(
                self.increase_send_sequence(int(self.sender_frame))
            )
        else:
            self.sender_frame = self.increase_send_sequence(int(self.sender_frame))
        return self.sender_frame & 0xFF

    getNextSend = _deprecated_method(get_next_send, "getNextSend", "get_next_send")

    #
    # Generates Receiver Ready S-frame.
    #
    @_canonical_api("getReceiverReady", "get_receiver_ready", "instance", {}, "method")
    def get_receiver_ready(self):
        """Generates Receiver Ready S-frame."""
        self.sender_frame = self.increase_receiver_sequence((self.sender_frame | 1))
        return self.sender_frame & 0xF1

    getReceiverReady = _deprecated_method(
        get_receiver_ready, "getReceiverReady", "get_receiver_ready"
    )

    #
    # Generates Keep Alive S-frame.
    #
    @_canonical_api("getKeepAlive", "get_keep_alive", "instance", {}, "method")
    def get_keep_alive(self):
        """Generates Keep Alive S-frame."""
        self.sender_frame = self.sender_frame | 1
        return self.sender_frame & 0xF1

    getKeepAlive = _deprecated_method(get_keep_alive, "getKeepAlive", "get_keep_alive")

    #
    # Gets starting block index in HDLC framing.  Default is One based,
    #      but some
    # meters use Zero based value.  Usually this is not used.
    #
    # Current block index.
    #
    @_canonical_api(
        "getStartingPacketIndex", "get_starting_packet_index", "instance", {}, "method"
    )
    def get_starting_packet_index(self):
        """Gets starting block index in HDLC framing.  Default is One based, but some meters use Zero based value.  Usually this is not used. Current block index."""
        return self.starting_packet_index

    getStartingPacketIndex = _deprecated_method(
        get_starting_packet_index, "getStartingPacketIndex", "get_starting_packet_index"
    )

    #
    # Set starting block index in HDLC framing.  Default is One based,
    #      but some
    # meters use Zero based value.  Usually this is not used.
    #
    # @param value
    # Zero based starting index.
    #
    @_canonical_api(
        "setStartingPacketIndex", "set_starting_packet_index", "instance", {}, "method"
    )
    def set_starting_packet_index(self, value):
        """Set starting block index in HDLC framing.  Default is One based, but some meters use Zero based value.  Usually this is not used. Zero based starting index."""
        self.starting_packet_index = value
        self.reset_block_index()

    setStartingPacketIndex = _deprecated_method(
        set_starting_packet_index, "setStartingPacketIndex", "set_starting_packet_index"
    )

    #
    # Sets current block index.
    #
    # @param value
    # Block index.
    #
    @_canonical_api("setBlockIndex", "set_block_index", "instance", {}, "method")
    def set_block_index(self, value):
        """Sets current block index. Block index."""
        self.block_index = value

    setBlockIndex = _deprecated_method(
        set_block_index, "setBlockIndex", "set_block_index"
    )

    #
    # Block number acknowledged in GBT.
    #
    @_canonical_api(
        "getBlockNumberAck", "get_block_number_ack", "instance", {}, "method"
    )
    def get_block_number_ack(self):
        """Block number acknowledged in GBT."""
        return self.block_number_ack

    getBlockNumberAck = _deprecated_method(
        get_block_number_ack, "getBlockNumberAck", "get_block_number_ack"
    )

    #
    # @param value
    # Block number acknowledged in GBT.
    #
    @_canonical_api(
        "setBlockNumberAck", "set_block_number_ack", "instance", {}, "method"
    )
    def set_block_number_ack(self, value):
        """Block number acknowledged in GBT."""
        self.block_number_ack = value

    setBlockNumberAck = _deprecated_method(
        set_block_number_ack, "setBlockNumberAck", "set_block_number_ack"
    )

    #
    # Resets block index to default value.
    #
    @_canonical_api("resetBlockIndex", "reset_block_index", "instance", {}, "method")
    def reset_block_index(self):
        """Resets block index to default value."""
        self.block_index = self.starting_packet_index
        self.block_number_ack = 0

    resetBlockIndex = _deprecated_method(
        reset_block_index, "resetBlockIndex", "reset_block_index"
    )

    #
    # Increases block index.
    #
    @_canonical_api(
        "increaseBlockIndex", "increase_block_index", "instance", {}, "method"
    )
    def increase_block_index(self):
        """Increases block index."""
        self.block_index += 1

    increaseBlockIndex = _deprecated_method(
        increase_block_index, "increaseBlockIndex", "increase_block_index"
    )

    # Is Logical Name Referencing used.
    # Don't use property. For some reason Python 2.7 doesn't call it in Rasbperry PI.
    @_canonical_api(
        "getUseLogicalNameReferencing",
        "get_use_logical_name_referencing",
        "instance",
        {},
        "method",
    )
    def get_use_logical_name_referencing(self):
        """Is Logical Name Referencing used. Don't use property. For some reason Python 2.7 doesn't call it in Rasbperry PI."""
        return self.__useLogicalNameReferencing

    getUseLogicalNameReferencing = _deprecated_method(
        get_use_logical_name_referencing,
        "getUseLogicalNameReferencing",
        "get_use_logical_name_referencing",
    )

    # Is Logical Name Referencing used.
    # Don't use property. For some reason Python 2.7 doesn't call it in Rasbperry PI.
    @_canonical_api(
        "setUseLogicalNameReferencing",
        "set_use_logical_name_referencing",
        "instance",
        {},
        "method",
    )
    def set_use_logical_name_referencing(self, value):
        """Is Logical Name Referencing used. Don't use property. For some reason Python 2.7 doesn't call it in Rasbperry PI."""
        if self.__useLogicalNameReferencing != value:
            self.__useLogicalNameReferencing = value
            self.proposed_conformance = GXDLMSSettings.get_initial_conformance(
                self.__useLogicalNameReferencing
            )

    setUseLogicalNameReferencing = _deprecated_method(
        set_use_logical_name_referencing,
        "setUseLogicalNameReferencing",
        "set_use_logical_name_referencing",
    )

    #
    # Invoke ID.
    #
    @_canonical_api("getInvokeID", "get_invoke_id", "instance", {}, "method")
    def get_invoke_id(self):
        """Return the current invoke id value."""
        return self.invoke_id_legacy

    getInvokeID = _deprecated_method(get_invoke_id, "getInvokeID", "get_invoke_id")

    #
    # @param value
    # update invoke ID.
    #
    @_canonical_api("updateInvokeId", "update_invoke_id", "instance", {}, "method")
    def update_invoke_id(self, value):
        # pylint: disable=bad-option-value,redefined-variable-type
        """Execute the update invoke id operation using the supplied protocol state."""
        if (value & 0x80) != 0:
            self.priority = Priority.HIGH
        else:
            self.priority = Priority.NORMAL
        if (value & 0x40) != 0:
            self.service_class = ServiceClass.CONFIRMED
        else:
            self.service_class = ServiceClass.UN_CONFIRMED
        self.invoke_id_legacy = int((value & 0xF))

    updateInvokeId = _deprecated_method(
        update_invoke_id, "updateInvokeId", "update_invoke_id"
    )

    #
    # @param value
    # Invoke ID.
    #
    @_canonical_api("setInvokeID", "set_invoke_id", "instance", {}, "method")
    def set_invoke_id(self, value):
        """Update the configured invoke id value."""
        if value > 0xF:
            raise ValueError("Invalid InvokeID")
        self.invoke_id_legacy = int(value)

    setInvokeID = _deprecated_method(set_invoke_id, "setInvokeID", "set_invoke_id")

    #
    # Invoke ID.
    #
    @_canonical_api("getLongInvokeID", "get_long_invoke_id", "instance", {}, "method")
    def get_long_invoke_id(self):
        """Return the current long invoke id value."""
        return self.long_invoke_id

    getLongInvokeID = _deprecated_method(
        get_long_invoke_id, "getLongInvokeID", "get_long_invoke_id"
    )

    #
    # @param value
    # Invoke ID.
    #
    @_canonical_api("setLongInvokeID", "set_long_invoke_id", "instance", {}, "method")
    def set_long_invoke_id(self, value):
        """Update the configured long invoke id value."""
        if value > 0xFFFFFFFF:
            raise ValueError("Invalid InvokeID")
        self.long_invoke_id = value

    setLongInvokeID = _deprecated_method(
        set_long_invoke_id, "setLongInvokeID", "set_long_invoke_id"
    )

    #
    # Source system title.
    #
    @_canonical_api(
        "getSourceSystemTitle", "get_source_system_title", "instance", {}, "method"
    )
    def get_source_system_title(self):
        """Return the current source system title value."""
        return self.source_system_title

    getSourceSystemTitle = _deprecated_method(
        get_source_system_title, "getSourceSystemTitle", "get_source_system_title"
    )

    #
    # @param value
    # Source system title.
    #
    @_canonical_api(
        "setSourceSystemTitle", "set_source_system_title", "instance", {}, "method"
    )
    def set_source_system_title(self, value):
        """Update the configured source system title value."""
        if not value or len(value) != 8:
            raise ValueError("Invalid client system title.")
        self.source_system_title = value

    setSourceSystemTitle = _deprecated_method(
        set_source_system_title, "setSourceSystemTitle", "set_source_system_title"
    )

    #
    # Long data count.
    #
    @_canonical_api("getCount", "get_count", "instance", {}, "method")
    def get_count(self):
        """Return the current count value."""
        return self.count

    getCount = _deprecated_method(get_count, "getCount", "get_count")

    #
    # @param value
    # Data count.
    #
    @_canonical_api("setCount", "set_count", "instance", {}, "method")
    def set_count(self, value):
        """Update the configured count value."""
        if value < 0:
            raise ValueError("Invalid count.")
        self.count = value

    setCount = _deprecated_method(set_count, "setCount", "set_count")

    #
    # Long data index.
    #
    @_canonical_api("getIndex", "get_index", "instance", {}, "method")
    def get_index(self):
        """Return the current index value."""
        return self.index

    getIndex = _deprecated_method(get_index, "getIndex", "get_index")

    #
    # @param value
    # Long data index
    #
    @_canonical_api("setIndex", "set_index", "instance", {}, "method")
    def set_index(self, value):
        """Update the configured index value."""
        if value < 0:
            raise ValueError("Invalid Index.")
        self.index = value

    setIndex = _deprecated_method(set_index, "setIndex", "set_index")

    # Encrypt or decrypt the data using external Hardware Security Module.
    @_keyword_aliases(
        {"certificateType": "certificate_type", "keyType": "key_type", "Data": "data"}
    )
    def crypt(self, certificate_type, data, encrypt, key_type):
        """Encrypt or decrypt the data using external Hardware Security Module."""
        handler = self._handler(IGXCryptoNotifier)
        if handler is not None:
            args = GXCryptoKeyParameter()
            _api_slot(args, "key_type", "keyType").value = key_type
            args.encrypt = encrypt
            _api_slot(args, "system_title", "systemTitle").value = _api_value(
                self.cipher, "system_title", "systemTitle"
            )
            _api_slot(
                args, "recipient_system_title", "recipientSystemTitle"
            ).value = self.source_system_title
            _api_slot(args, "certificate_type", "certificateType").value = (
                certificate_type
            )
            _api_slot(args, "invocation_counter", "invocationCounter").value = (
                _api_value(self.cipher, "invocation_counter", "invocationCounter")
            )
            _api_slot(args, "security_suite", "securitySuite").value = _api_value(
                self.cipher, "security_suite", "securitySuite"
            )
            if hasattr(self.cipher, "security_policy") or hasattr(
                self.cipher, "securityPolicy"
            ):
                args.security_policy = _api_value(
                    self.cipher, "security_policy", "securityPolicy"
                )
            if encrypt:
                _api_slot(args, "plain_text", "plainText").value = data
            else:
                args.encrypted = data
            _api_slot(args, "authentication_key", "authenticationKey").value = (
                _api_value(self.cipher, "authentication_key", "authenticationKey")
            )
            if (
                len(_api_value(self.cipher, "dedicated_key", "dedicatedKey") or b"") == 16
                and (self.connected & ConnectionState.DLMS) != 0
            ):
                _api_slot(args, "block_cipher_key", "blockCipherKey").value = (
                    _api_value(self.cipher, "dedicated_key", "dedicatedKey")
                )
            else:
                _api_slot(args, "block_cipher_key", "blockCipherKey").value = (
                    _api_value(self.cipher, "block_cipher_key", "blockCipherKey")
                )
            _api_value(handler, "on_crypto", "onCrypto")(handler, args)
            if encrypt:
                return args.encrypted
            return _api_value(args, "plain_text", "plainText")
        return None

    # pylint: disable=import-outside-toplevel, too-many-nested-blocks
    @_canonical_api(
        "getKey",
        "get_key",
        "instance",
        {"certificateType": "certificate_type", "systemTitle": "system_title"},
        "method",
    )
    def get_key(self, certificate_type, system_title, encrypt):
        """Return the current key value."""
        from .asn.enums.KeyUsage import KeyUsage
        from .objects.GXDLMSAssociationLogicalName import GXDLMSAssociationLogicalName

        handler = self._handler(IGXCryptoNotifier)
        if handler is not None:
            if certificate_type == CertificateType.DIGITAL_SIGNATURE:
                if encrypt:
                    if (
                        _api_value(
                            self.cipher, "signing_key_pair", "signingKeyPair"
                        )
                        and _api_value(
                            self.cipher, "signing_key_pair", "signingKeyPair"
                        )[1]
                    ):
                        return _api_value(
                            self.cipher, "signing_key_pair", "signingKeyPair"
                        )[1]
                elif (
                    _api_value(self.cipher, "signing_key_pair", "signingKeyPair")
                    and _api_value(
                        self.cipher, "signing_key_pair", "signingKeyPair"
                    )[0]
                ):
                    return _api_value(
                        self.cipher, "signing_key_pair", "signingKeyPair"
                    )[0]
            elif certificate_type == CertificateType.KEY_AGREEMENT:
                if encrypt:
                    if (
                        _api_value(
                            self.cipher,
                            "key_agreement_key_pair",
                            "keyAgreementKeyPair",
                        )
                        and _api_value(
                            self.cipher,
                            "key_agreement_key_pair",
                            "keyAgreementKeyPair",
                        )[1]
                    ):
                        return self.cipher.KeyAgreementKeyPair[1]
                elif (
                    _api_value(
                        self.cipher, "key_agreement_key_pair", "keyAgreementKeyPair"
                    )
                    and _api_value(
                        self.cipher, "key_agreement_key_pair", "keyAgreementKeyPair"
                    )[0]
                ):
                    return _api_value(
                        self.cipher, "key_agreement_key_pair", "keyAgreementKeyPair"
                    )[0]
            # Find keys from security setup object.
            if (
                isinstance(self.__assignedAssociation, GXDLMSAssociationLogicalName)
                and system_title
            ):
                ss = _api_value(
                    _api_value(
                        self.__assignedAssociation, "object_list", "objectList"
                    ),
                    "find_by_ln",
                    "findByLN",
                )(
                    ObjectType.SECURITY_SETUP,
                    _api_value(
                        self.__assignedAssociation,
                        "security_setup_reference",
                        "securitySetupReference",
                    ),
                )
                if ss:
                    if certificate_type == CertificateType.DIGITAL_SIGNATURE:
                        cert = ss.ServerCertificates.FindBySystemTitle(
                            system_title, KeyUsage.DIGITAL_SIGNATURE
                        )
                        if cert and ss.signingKey:
                            if encrypt:
                                if ss.signingKey[1]:
                                    return ss.signingKey[1]
                            elif _api_value(cert, "public_key", "publicKey"):
                                return _api_value(cert, "public_key", "publicKey")
                    elif certificate_type == CertificateType.KEY_AGREEMENT:
                        cert = ss.ServerCertificates.FindBySystemTitle(
                            system_title, KeyUsage.KEY_AGREEMENT
                        )
                        if cert and ss.keyAgreementKey:
                            if encrypt:
                                if ss.keyAgreementKey[1]:
                                    return ss.KeyAgreementKey[1]
                            elif _api_value(cert, "public_key", "publicKey"):
                                return _api_value(cert, "public_key", "publicKey")

            args = GXCryptoKeyParameter()
            args.encrypt = encrypt
            _api_slot(args, "security_suite", "securitySuite").value = _api_value(
                self.cipher, "security_suite", "securitySuite"
            )
            _api_slot(args, "certificate_type", "certificateType").value = (
                certificate_type
            )
            _api_slot(args, "system_title", "systemTitle").value = system_title
            if _api_value(handler, "on_key", "onKey"):
                _api_value(handler, "on_key", "onKey")(handler, args)
            if encrypt:
                return _api_value(args, "private_key", "privateKey")
            return _api_value(args, "public_key", "publicKey")
        return None

    getKey = _deprecated_method(get_key, "getKey", "get_key")

    # pylint: disable=import-outside-toplevel, too-many-nested-blocks
    @_canonical_api("getKey2", "get_key2", "instance", {}, "method")
    def get_key2(self, args):
        """Return the current key2 value."""
        handler = self._handler(IGXCryptoNotifier)
        if handler is not None:
            if _api_value(handler, "on_key", "onKey"):
                _api_value(handler, "on_key", "onKey")(handler, args)

    getKey2 = _deprecated_method(get_key2, "getKey2", "get_key2")

    allow_anonymous_access, allowAnonymousAccess = _migrated_attribute(
        "allowAnonymousAccess", "allow_anonymous_access"
    )
    block_index, blockIndex = _migrated_attribute("blockIndex", "block_index")
    block_number_ack, blockNumberAck = _migrated_attribute(
        "blockNumberAck", "block_number_ack"
    )
    client_address, clientAddress = _migrated_attribute(
        "clientAddress", "client_address"
    )
    command_type, commandType = _migrated_attribute("commandType", "command_type")
    compression_options, compressionOptions = _migrated_attribute(
        "compressionOptions", "compression_options"
    )
    client_to_server_challenge, ctoSChallenge = _migrated_attribute(
        "ctoSChallenge", "client_to_server_challenge"
    )
    cto_s_challenge = _deprecated_property(
        ctoSChallenge, "cto_s_challenge", "client_to_server_challenge"
    )
    custom_challenges, customChallenges = _migrated_attribute(
        "customChallenges", "custom_challenges"
    )
    date_time_skips, dateTimeSkips = _migrated_attribute(
        "dateTimeSkips", "date_time_skips"
    )
    dlms_version, dlmsVersion = _migrated_attribute("dlmsVersion", "dlms_version")
    gbt_window_size, gbtWindowSize = _migrated_attribute(
        "gbtWindowSize", "gbt_window_size"
    )
    (
        increase_invocation_counter_for_g_mac_authentication,
        increaseInvocationCounterForGMacAuthentication,
    ) = _migrated_attribute(
        "increaseInvocationCounterForGMacAuthentication",
        "increase_invocation_counter_for_g_mac_authentication",
    )
    interface_type, interfaceType = _migrated_attribute(
        "interfaceType", "interface_type"
    )
    invoke_id_legacy, invokeID = _migrated_attribute("invokeID", "invoke_id_legacy")
    invoke_id, invokeId = _migrated_attribute("invokeId", "invoke_id")
    is_server, isServer = _migrated_attribute("isServer", "is_server")
    long_invoke_id, longInvokeID = _migrated_attribute("longInvokeID", "long_invoke_id")
    max_pdu_size, maxPduSize = _migrated_attribute("maxPduSize", "max_pdu_size")
    max_server_pdu_size, maxServerPDUSize = _migrated_attribute(
        "maxServerPDUSize", "max_server_pdu_size"
    )
    negotiated_conformance, negotiatedConformance = _migrated_attribute(
        "negotiatedConformance", "negotiated_conformance"
    )
    pre_established_system_title, preEstablishedSystemTitle = _migrated_attribute(
        "preEstablishedSystemTitle", "pre_established_system_title"
    )
    proposed_conformance, proposedConformance = _migrated_attribute(
        "proposedConformance", "proposed_conformance"
    )
    protocol_version, protocolVersion = _migrated_attribute(
        "protocolVersion", "protocol_version"
    )
    push_client_address, pushClientAddress = _migrated_attribute(
        "pushClientAddress", "push_client_address"
    )
    quality_of_service, qualityOfService = _migrated_attribute(
        "qualityOfService", "quality_of_service"
    )
    receiver_frame, receiverFrame = _migrated_attribute(
        "receiverFrame", "receiver_frame"
    )
    sender_frame, senderFrame = _migrated_attribute("senderFrame", "sender_frame")
    server_address, serverAddress = _migrated_attribute(
        "serverAddress", "server_address"
    )
    server_address_size, serverAddressSize = _migrated_attribute(
        "serverAddressSize", "server_address_size"
    )
    service_class, serviceClass = _migrated_attribute("serviceClass", "service_class")
    source_system_title, sourceSystemTitle = _migrated_attribute(
        "sourceSystemTitle", "source_system_title"
    )
    starting_packet_index, startingPacketIndex = _migrated_attribute(
        "startingPacketIndex", "starting_packet_index"
    )
    server_to_client_challenge, stoCChallenge = _migrated_attribute(
        "stoCChallenge", "server_to_client_challenge"
    )
    sto_c_challenge = _deprecated_property(
        stoCChallenge, "sto_c_challenge", "server_to_client_challenge"
    )
    target_ephemeral_key, targetEphemeralKey = _migrated_attribute(
        "targetEphemeralKey", "target_ephemeral_key"
    )
    use_custom_challenge, useCustomChallenge = _migrated_attribute(
        "useCustomChallenge", "use_custom_challenge"
    )
    use_utc2_normal_time, useUtc2NormalTime = _migrated_attribute(
        "useUtc2NormalTime", "use_utc2_normal_time"
    )
    user_id, userId = _migrated_attribute("userId", "user_id")

    __api_member_aliases__ = {"invokeID": "invoke_id_legacy"}
    """Keep the historically distinct invokeID and invokeId storage independent."""
