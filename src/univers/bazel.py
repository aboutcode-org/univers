#
# Copyright (c) nexB Inc. and others.
# SPDX-License-Identifier: Apache-2.0
#
# Visit https://aboutcode.org and https://github.com/aboutcode-org/univers for support and download.

import re
from functools import total_ordering


class InvalidVersionError(ValueError):
    pass


def _split_identifiers(part):
    """
    Split a dot-separated Bazel version section into identifiers, raising
    InvalidVersionError if any identifier is empty.
    """
    identifiers = part.split(".")
    if any(not ident for ident in identifiers):
        raise InvalidVersionError(f"Empty identifier in {part!r}")
    return tuple(identifiers)


def _identifier_key(ident):
    """
    Return a comparison key tuple for a single Bazel version identifier.

    Numeric-only identifiers compare numerically and sort before identifiers
    that contain letters or hyphens.
    """
    if ident.isascii() and ident.isdigit():
        return (0, int(ident), ident)
    return (1, 0, ident)


@total_ordering
class BazelVersion:
    """
    Bazel module (Bzlmod) version.

    Implements Bazel's relaxed SemVer format ``RELEASE[-PRERELEASE][+BUILD]``:
    - ``RELEASE`` may have any number of dot-separated alphanumeric segments.
    - ``PRERELEASE`` (after ``-``) may contain dot-separated ``[a-zA-Z0-9-]`` segments.
    - ``BUILD`` (after ``+``) is accepted as input and stripped from normalized form.

    See https://bazel.build/external/module#version_format
    """

    VERSION_PATTERN = re.compile(
        r"^(?P<release>[a-zA-Z0-9.]+)"
        r"(?:-(?P<prerelease>[a-zA-Z0-9.-]+))?"
        r"(?:\+(?P<build>[a-zA-Z0-9.-]+))?$"
    )

    def __init__(self, version):
        if not isinstance(version, str):
            raise InvalidVersionError(version)
        version = version.strip()
        release, prerelease, normalized = self._parse(version)
        self.original = version
        self.normalized = normalized
        self.release = release
        self.prerelease = prerelease
        self._key = (
            tuple(_identifier_key(ident) for ident in release),
            0 if prerelease else 1,
            tuple(_identifier_key(ident) for ident in prerelease),
        )

    @classmethod
    def _parse(cls, version):
        match = cls.VERSION_PATTERN.fullmatch(version)
        if not match:
            raise InvalidVersionError(version)

        release_str = match.group("release")
        prerelease_str = match.group("prerelease")

        release = _split_identifiers(release_str)
        prerelease = _split_identifiers(prerelease_str) if prerelease_str else ()
        normalized = f"{release_str}-{prerelease_str}" if prerelease_str else release_str
        return release, prerelease, normalized

    @classmethod
    def is_valid(cls, string):
        if not isinstance(string, str):
            return False
        try:
            cls._parse(string.strip())
            return True
        except InvalidVersionError:
            return False

    def __str__(self):
        return self.normalized

    def __repr__(self):
        return f"BazelVersion({self.normalized!r})"

    def __eq__(self, other):
        if not isinstance(other, BazelVersion):
            return NotImplemented
        return self._key == other._key

    def __lt__(self, other):
        if not isinstance(other, BazelVersion):
            return NotImplemented
        return self._key < other._key

    def __hash__(self):
        return hash(self._key)
