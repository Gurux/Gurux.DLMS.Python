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
"""Backward-compatible bridges between obsolete and snake_case public APIs.

New names own the implementation. Legacy entry points emit the usual filtered
DeprecationWarning and expose ``__deprecated__`` metadata for introspection.
Stored field keys remain unchanged so existing pickle and reflection clients
continue to see the same instance state.
"""

import functools
import inspect
import threading
import warnings
from abc import ABCMeta

_DISPATCH = threading.local()
"""Per-thread guards preventing recursion through legacy super() overrides."""

_FIELD_MISSING = object()
"""Distinguish a missing class default from a valid default value of None."""


def _obsolete_message(old_name, new_name):
    """Return a developer-facing diagnostic identifying the replacement API."""
    return f"{old_name} is obsolete; use {new_name} instead."


def _remap_keywords(values, aliases):
    """Translate keyword spellings while rejecting ambiguous duplicate arguments."""
    values = dict(values)
    for old_name, new_name in aliases.items():
        if old_name in values and old_name != new_name:
            if new_name in values:
                raise TypeError(
                    f"Both {old_name} and {new_name} were supplied."
                )
            values[new_name] = values.pop(old_name)
    return values


def _function(descriptor, role):
    """Find the callable underlying a method or a property accessor."""
    if isinstance(descriptor, (classmethod, staticmethod)):
        return descriptor.__func__
    if isinstance(descriptor, property):
        return getattr(descriptor, role, None)
    return descriptor


def _legacy_override(receiver, owner_callable, old_name, new_name, role):
    """Find a subclass override of the legacy API before the canonical owner."""
    receiver_type = receiver if isinstance(receiver, type) else type(receiver)
    hierarchy = getattr(receiver_type, "__mro__", ())
    for owner in hierarchy:
        descriptor = owner.__dict__.get(new_name)
        if _function(descriptor, role) is owner_callable:
            break
        candidate = owner.__dict__.get(old_name)
        function = _function(candidate, role)
        if function is not None and not getattr(function, "__deprecated__", None):
            return candidate
    return None


def _canonical_api(old_name, new_name, kind="instance", aliases=None, role="method"):
    """Decorate a canonical implementation while honoring old subclass overrides.

    Args:
        old_name: Original public method or property name.
        new_name: Canonical snake_case name owning this implementation.
        kind: ``instance``, ``class`` or ``static`` binding behavior.
        aliases: Mapping from legacy to canonical parameter names.
        role: ``method`` or a property accessor's ``fget``, ``fset`` or ``fdel``.

    Abstract requirements remain on legacy aliases so a third-party subclass
    implementing the previous abstract interface remains instantiable.
    """
    aliases = aliases or {}

    def decorate(function):
        """Wrap one implementation without changing its canonical signature."""
        abstract = bool(getattr(function, "__isabstractmethod__", False))

        @functools.wraps(function)
        def call(*args, **kwargs):
            """Dispatch a legacy subclass override or run the canonical body."""
            calls = getattr(_DISPATCH, "calls", None)
            if calls is None:
                calls = _DISPATCH.calls = []
            if kind != "static" and args:
                receiver = args[0]
                key = (id(receiver), old_name, role)
                active = getattr(_DISPATCH, "active", None)
                if active is None:
                    active = _DISPATCH.active = set()
                in_super_call = any(
                    item[:3] == (id(receiver), new_name, role) and item[3] is not call
                    for item in calls
                )
                if key not in active and not in_super_call:
                    override = _legacy_override(
                        receiver, call, old_name, new_name, role
                    )
                    if override is not None:
                        active.add(key)
                        try:
                            if role != "method":
                                accessor = _function(override, role)
                                return accessor(*args, **kwargs)
                            receiver_type = (
                                receiver
                                if isinstance(receiver, type)
                                else type(receiver)
                            )
                            target = override.__get__(
                                None if kind == "class" else receiver, receiver_type
                            )
                            reverse = {value: key for key, value in aliases.items()}
                            return target(*args[1:], **_remap_keywords(kwargs, reverse))
                        finally:
                            active.remove(key)
                calls.append((id(receiver), new_name, role, call))
                restore_guard = key in active
                if restore_guard:
                    active.remove(key)
                try:
                    return function(*args, **kwargs)
                finally:
                    if restore_guard:
                        active.add(key)
                    calls.pop()
            return function(*args, **kwargs)

        call.__isabstractmethod__ = False
        call.__legacy_abstract__ = abstract
        call.__legacy_kind__ = kind
        call.__legacy_arguments__ = aliases
        return call

    return decorate


def _deprecated_method(canonical, old_name, new_name, aliases=None):
    """Build an obsolete method alias preserving binding and inspect.signature.

    Positional calls, legacy keyword spellings, defaults and return values are
    forwarded without copying mutable default objects. New subclass overrides
    are respected by instance and class method aliases.
    """
    descriptor_type = (
        classmethod
        if isinstance(canonical, classmethod)
        else staticmethod if isinstance(canonical, staticmethod) else None
    )
    function = canonical.__func__ if descriptor_type else canonical
    aliases = aliases or getattr(function, "__legacy_arguments__", {})
    message = _obsolete_message(old_name, new_name)

    @functools.wraps(function)
    def call(*args, **kwargs):
        """Warn once at the caller's location and forward to the new API."""
        warnings.warn(message, DeprecationWarning, stacklevel=2)
        kwargs = _remap_keywords(kwargs, aliases)
        if descriptor_type is staticmethod:
            return function(*args, **kwargs)
        receiver = args[0]
        calls = getattr(_DISPATCH, "calls", ())
        if any(item[:3] == (id(receiver), new_name, "method") for item in calls):
            owner = receiver if descriptor_type is classmethod else type(receiver)
            target = function.__get__(receiver, owner)
        else:
            target = getattr(receiver, new_name)
            target_function = getattr(target, "__func__", target)
            frame = inspect.currentframe()
            try:
                # A third-party canonical override may still use the old
                # spelling in super(). It must reach this alias's base body.
                if getattr(target_function, "__code__", None) is frame.f_back.f_code:
                    owner = (
                        receiver if descriptor_type is classmethod else type(receiver)
                    )
                    target = function.__get__(receiver, owner)
            finally:
                del frame
        return target(*args[1:], **kwargs)

    reverse = {value: key for key, value in aliases.items()}
    signature = inspect.signature(function)
    call.__signature__ = signature.replace(
        parameters=[
            parameter.replace(name=reverse.get(parameter.name, parameter.name))
            for parameter in signature.parameters.values()
        ]
    )
    call.__name__ = old_name
    call.__qualname__ = function.__qualname__.rsplit(".", 1)[0] + "." + old_name
    call.__doc__ = f"Deprecated: use {new_name}. {message}"
    call.__deprecated__ = message
    call.__canonical_name__ = new_name
    call.__isabstractmethod__ = bool(getattr(function, "__legacy_abstract__", False))
    return descriptor_type(call) if descriptor_type else call


class _ObsoleteProperty(property):
    """A property alias exposing the same obsolete metadata as its accessors."""

    __deprecated__ = None
    __canonical_name__ = None


class _ObsoleteClassField(_ObsoleteProperty):
    """An obsolete field alias preserving reads of its original class default."""

    __class_field_alias__ = None

    def __get__(self, instance, owner=None):
        """Preserve class-level reads of fields that originally had class defaults."""
        warnings.warn(self.__deprecated__, DeprecationWarning, stacklevel=2)
        return getattr(
            owner if instance is None else instance, self.__class_field_alias__
        )


def _deprecated_property(canonical, old_name, new_name):
    """Create warning accessors forwarding to the canonical property or field."""
    message = _obsolete_message(old_name, new_name)

    def get(instance):
        """Warn and return the canonical property's value."""
        warnings.warn(message, DeprecationWarning, stacklevel=2)
        return getattr(instance, new_name)

    def set_(instance, value):
        """Warn and assign through the canonical property's setter."""
        warnings.warn(message, DeprecationWarning, stacklevel=2)
        setattr(instance, new_name, value)

    def delete(instance):
        """Warn and delete through the canonical property's deleter."""
        warnings.warn(message, DeprecationWarning, stacklevel=2)
        delattr(instance, new_name)

    for function in (get, set_, delete):
        function.__deprecated__ = message
    get.__isabstractmethod__ = bool(
        getattr(canonical.fget if canonical else None, "__legacy_abstract__", False)
    )
    set_.__isabstractmethod__ = bool(
        getattr(canonical.fset if canonical else None, "__legacy_abstract__", False)
    )
    delete.__isabstractmethod__ = bool(
        getattr(canonical.fdel if canonical else None, "__legacy_abstract__", False)
    )
    result = _ObsoleteProperty(
        get if canonical is None or canonical.fget else None,
        set_ if canonical is None or canonical.fset else None,
        delete if canonical is not None and canonical.fdel else None,
        doc=f"Deprecated: use {new_name}. {message}",
    )
    result.__deprecated__ = message
    result.__canonical_name__ = new_name
    return result


class _MigratedAttribute:
    """Canonical access to an existing serialized instance dictionary key."""

    def __init__(self, old_name, new_name, default=_FIELD_MISSING):
        """Retain the original storage key and canonical public spelling."""
        self.old_name = old_name
        self.new_name = new_name
        self.default = default

    def __get__(self, instance, owner=None):
        """Read the original stored key, preserving existing pickle state."""
        if instance is None:
            return self if self.default is _FIELD_MISSING else self.default
        override = self._override(instance, "fget")
        if override is not None:
            return self._invoke_override(instance, "fget", override)
        try:
            return instance.__dict__[self.old_name]
        except KeyError:
            if self.default is not _FIELD_MISSING:
                return self.default
            raise AttributeError(self.new_name) from None

    def __set__(self, instance, value):
        """Store a value using the original serialized field key."""
        override = self._override(instance, "fset")
        if override is not None:
            self._invoke_override(instance, "fset", override, value)
            return
        instance.__dict__[self.old_name] = value

    def __delete__(self, instance):
        """Remove an existing stored key or raise AttributeError."""
        override = self._override(instance, "fdel")
        if override is not None:
            self._invoke_override(instance, "fdel", override)
            return
        try:
            del instance.__dict__[self.old_name]
        except KeyError:
            raise AttributeError(self.new_name) from None

    def _override(self, instance, role):
        """Find a legacy subclass property overriding this stored field."""
        active = getattr(_DISPATCH, "active", ())
        if (id(instance), self.old_name, role) in active:
            return None
        for owner in type(instance).__mro__:
            if owner.__dict__.get(self.new_name) is self:
                break
            candidate = owner.__dict__.get(self.old_name)
            if isinstance(candidate, property):
                accessor = _function(candidate, role)
                if accessor is not None and not getattr(
                    accessor, "__deprecated__", None
                ):
                    return accessor
                if accessor is None and not getattr(candidate, "__deprecated__", None):
                    raise AttributeError(self.new_name)
        return None

    def _invoke_override(self, instance, role, accessor, *args):
        """Invoke a legacy accessor while allowing its super() call to reach storage."""
        active = getattr(_DISPATCH, "active", None)
        if active is None:
            active = _DISPATCH.active = set()
        key = (id(instance), self.old_name, role)
        active.add(key)
        try:
            return accessor(instance, *args)
        finally:
            active.remove(key)


def _migrated_attribute(old_name, new_name, default=_FIELD_MISSING):
    """Return a canonical descriptor and its obsolete compatibility property."""
    canonical = _MigratedAttribute(old_name, new_name, default)
    # Property metadata describes which operations the field supports; the
    # functions themselves are supplied by the canonical descriptor above.
    operations = property(
        _MigratedAttribute.__get__,
        _MigratedAttribute.__set__,
        _MigratedAttribute.__delete__,
    )
    legacy = _deprecated_property(operations, old_name, new_name)
    if default is not _FIELD_MISSING:
        legacy = _ObsoleteClassField(
            legacy.fget, legacy.fset, legacy.fdel, doc=legacy.__doc__
        )
        legacy.__deprecated__ = _obsolete_message(old_name, new_name)
        legacy.__class_field_alias__ = new_name
    return canonical, legacy


def _keyword_aliases(aliases):
    """Accept obsolete parameter spellings on constructors and unchanged API names.

    The decorated implementation exposes canonical parameter names. Positional
    semantics and default objects are preserved; an old keyword emits one
    DeprecationWarning and is forwarded to the corresponding new parameter.
    """

    def decorate(function):
        """Retain the implementation's signature while accepting legacy keywords."""

        @functools.wraps(function)
        def call(*args, **kwargs):
            """Translate only the obsolete keyword spellings supplied by a caller."""
            for old_name, new_name in aliases.items():
                if old_name in kwargs:
                    warnings.warn(
                        _obsolete_message(old_name, new_name),
                        DeprecationWarning,
                        stacklevel=2,
                    )
            return function(*args, **_remap_keywords(kwargs, aliases))

        call.__deprecated_parameters__ = dict(aliases)
        return call

    return decorate


_MISSING = object()
"""Sentinel for non-invoking descriptor lookups of third-party API objects."""


def _api_value(target, new_name, old_name):
    """Use a canonical member, retaining legacy-only third-party duck types.

    Static lookup avoids invoking a property twice when its getter raises
    AttributeError. Foreign APIs are never renamed or modified by this bridge.
    """
    new_name = _member_name(target, new_name, old_name)
    if inspect.getattr_static(target, new_name, _MISSING) is not _MISSING:
        return getattr(target, new_name)
    return getattr(target, old_name)


def _member_name(target, new_name, old_name):
    """Resolve class-specific spellings when distinct legacy names normalize alike."""
    owner = target if isinstance(target, type) else type(target)
    for base in getattr(owner, "__mro__", ()):
        aliases = base.__dict__.get("__api_member_aliases__", {})
        if old_name in aliases:
            return aliases[old_name]
    return new_name


class _ApiSlot:
    """Transient assignment target retaining Python's normal evaluation order."""

    __slots__ = ("_target", "_name")

    def __init__(self, target, new_name, old_name):
        """Choose the canonical field when present, otherwise a foreign legacy field."""
        self._target = target
        new_name = _member_name(target, new_name, old_name)
        self._name = (
            new_name
            if inspect.getattr_static(target, new_name, _MISSING) is not _MISSING
            else old_name
        )

    @property
    def value(self):
        """Read the selected field for an in-place operation."""
        return getattr(self._target, self._name)

    @value.setter
    def value(self, value):
        """Assign through the selected field's existing setter or stored state."""
        setattr(self._target, self._name, value)

    @value.deleter
    def value(self):
        """Delete through the selected field's existing deleter."""
        delattr(self._target, self._name)


def _api_slot(target, new_name, old_name):
    """Return a field target usable in simple, chained and in-place assignments."""
    return _ApiSlot(target, new_name, old_name)


def _interface_base():
    """Create a standard ABCMeta base accepting both legacy and canonical interfaces.

    The metaclass remains ABCMeta, avoiding conflicts with existing subclasses
    that use their own compatible metaclass. A cooperative subclass hook supplies
    obsolete aliases before ABCMeta computes the remaining abstract methods.
    """
    def initialize_subclass(cls, **kwargs):
        """Complete canonical-only implementations without altering legacy subclasses."""
        parent_hook = getattr(super(root, cls), "__init_subclass__", None)
        if parent_hook is not None:
            parent_hook(**kwargs)
        pending = set()
        for base in cls.__mro__[1:]:
            pending.update(getattr(base, "__abstractmethods__", ()))
        for old_name in pending:
            if old_name in cls.__dict__:
                continue
            previous = inspect.getattr_static(cls, old_name, None)
            function = _function(previous, "method")
            new_name = getattr(function, "__canonical_name__", None)
            if new_name is None:
                continue
            canonical = inspect.getattr_static(cls, new_name, None)
            implementation = _function(canonical, "method")
            if (
                implementation is None
                or getattr(implementation, "__isabstractmethod__", False)
                or getattr(implementation, "__legacy_abstract__", False)
            ):
                continue
            legacy = (
                _deprecated_property(canonical, old_name, new_name)
                if isinstance(canonical, property)
                else _deprecated_method(canonical, old_name, new_name)
            )
            if not isinstance(legacy, property):
                alias_function = _function(legacy, "method")
                alias_function.__qualname__ = cls.__qualname__ + "." + old_name
                alias_function.__module__ = cls.__module__
            setattr(cls, old_name, legacy)

    root = ABCMeta(
        "ABC",
        (object,),
        {"__slots__": (), "__init_subclass__": classmethod(initialize_subclass)},
    )
    return root
