#
# Copyright (c) nexB Inc. and others.
# SPDX-License-Identifier: Apache-2.0
#
# Visit https://aboutcode.org and https://github.com/aboutcode-org/univers for support and download.

import json
import operator
from pathlib import Path

import pytest

from tests import SchemaDrivenVersTest
from univers.version_range import VersionRange
from univers.versions import LegacyOpensslVersion
from univers.versions import OpensslVersion
from univers.versions import SemverVersion

TEST_DATA = Path(__file__).parent / "data" / "schema" / "openssl_version_cmp.json"


class OpenSSLVersionComp(SchemaDrivenVersTest):
    def equality(self):
        """Compare version1 and version2 are equal."""
        return OpensslVersion(self.input_version1) == OpensslVersion(self.input_version2)

    def comparison(self):
        """Sort versions and return them in the correct order."""
        return [str(v) for v in sorted(map(OpensslVersion, self.input["versions"]))]


@pytest.mark.parametrize("test_case", json.load(open(TEST_DATA)))
def test_openssl_vers_cmp(test_case):
    avc = OpenSSLVersionComp.from_data(data=test_case)
    avc.assert_result()


def compare(version1, comparator, version2):
    """
    Compare version1 and version2 with comparator
    and return True if comparison is valid, False otherwise
    """
    operator_comparator = {
        "<": operator.lt,
        ">": operator.gt,
        "<=": operator.le,
        ">=": operator.ge,
        "==": operator.eq,
        "!=": operator.ne,
    }
    compare = operator_comparator[comparator]
    return compare(version1, version2)


@pytest.mark.parametrize(
    "version1, comparator, version2, expected",
    [
        ("3.2.3", ">", "1.0.0r", "TypeError"),
        ("3.2.3", "<", "1.0.0r", "TypeError"),
        ("3.2.3", ">=", "1.0.0r", "TypeError"),
        ("3.2.3", "<=", "1.0.0r", "TypeError"),
        ("3.2.3", "==", "1.0.0r", False),
        ("3.2.3", "!=", "1.0.0r", True),
        ("1.0.1f", ">", "1.0.1m", "TypeError"),
        ("1.0.1f", "<", "1.0.1m", "TypeError"),
        ("1.0.1f", ">=", "1.0.1m", "TypeError"),
        ("1.0.1f", "<=", "1.0.1m", "TypeError"),
        ("1.0.1f", "==", "1.0.1m", False),
        ("1.0.1f", "!=", "1.0.1m", True),
        ("1.0.1g", ">", "1.0.2a", "TypeError"),
        ("1.0.1g", "<", "1.0.2a", "TypeError"),
        ("1.0.1g", ">=", "1.0.2a", "TypeError"),
        ("1.0.1g", "<=", "1.0.2a", "TypeError"),
        ("1.0.1g", "==", "1.0.2a", False),
        ("1.0.1g", "!=", "1.0.2a", True),
        ("3.0.0", ">", "0.9.8", "TypeError"),
        ("3.0.0", "<", "0.9.8", "TypeError"),
        ("3.0.0", ">=", "0.9.8", "TypeError"),
        ("3.0.0", "<=", "0.9.8", "TypeError"),
        ("3.0.0", "==", "0.9.8", False),
        ("3.0.0", "!=", "0.9.8", True),
        ("3.0.0", ">", "0.9.8a", "TypeError"),
        ("3.0.0", "<", "0.9.8a", "TypeError"),
        ("3.0.0", ">=", "0.9.8a", "TypeError"),
        ("3.0.0", "<=", "0.9.8a", "TypeError"),
        ("3.0.0", "==", "0.9.8a", False),
        ("3.0.0", "!=", "0.9.8a", True),
        ("0.9.8lt", ">", "0.9.8ztl", "TypeError"),
        ("0.9.8lt", "<", "0.9.8ztl", "TypeError"),
        ("0.9.8lt", ">=", "0.9.8ztl", "TypeError"),
        ("0.9.8lt", "<=", "0.9.8ztl", "TypeError"),
        ("0.9.8lt", "==", "0.9.8ztl", False),
        ("0.9.8lt", "!=", "0.9.8ztl", True),
        ("0.9.1", ">", "0.9.1", "TypeError"),
        ("0.9.1", "<", "0.9.1", "TypeError"),
        ("0.9.1", ">=", "0.9.1", "TypeError"),
        ("0.9.1", "<=", "0.9.1", "TypeError"),
        ("0.9.1", "==", "0.9.1", False),
        ("0.9.1", "!=", "0.9.1", True),
    ],
)
def test_openssl_legacy_comparison(version1, comparator, version2, expected):
    openssl = OpensslVersion(version1)
    legacy = LegacyOpensslVersion(version2)
    try:
        result = compare(openssl, comparator, legacy)
    except TypeError:
        result = "TypeError"
    assert result is expected


@pytest.mark.parametrize(
    "version1, comparator, version2, expected",
    [
        ("3.2.3", ">", "1.0.0r", "TypeError"),
        ("3.2.3", "<", "1.0.0r", "TypeError"),
        ("3.2.3", ">=", "1.0.0r", "TypeError"),
        ("3.2.3", "<=", "1.0.0r", "TypeError"),
        ("3.2.3", "==", "1.0.0r", False),
        ("3.2.3", "!=", "1.0.0r", True),
        ("1.0.1f", ">", "1.0.1m", "TypeError"),
        ("1.0.1f", "<", "1.0.1m", "TypeError"),
        ("1.0.1f", ">=", "1.0.1m", "TypeError"),
        ("1.0.1f", "<=", "1.0.1m", "TypeError"),
        ("1.0.1f", "==", "1.0.1m", False),
        ("1.0.1f", "!=", "1.0.1m", True),
        ("1.0.1g", ">", "1.0.2a", "TypeError"),
        ("1.0.1g", "<", "1.0.2a", "TypeError"),
        ("1.0.1g", ">=", "1.0.2a", "TypeError"),
        ("1.0.1g", "<=", "1.0.2a", "TypeError"),
        ("1.0.1g", "==", "1.0.2a", False),
        ("1.0.1g", "!=", "1.0.2a", True),
        ("3.0.0", ">", "0.9.8", "TypeError"),
        ("3.0.0", "<", "0.9.8", "TypeError"),
        ("3.0.0", ">=", "0.9.8", "TypeError"),
        ("3.0.0", "<=", "0.9.8", "TypeError"),
        ("3.0.0", "==", "0.9.8", False),
        ("3.0.0", "!=", "0.9.8", True),
        ("3.0.0", ">", "0.9.8a", "TypeError"),
        ("3.0.0", "<", "0.9.8a", "TypeError"),
        ("3.0.0", ">=", "0.9.8a", "TypeError"),
        ("3.0.0", "<=", "0.9.8a", "TypeError"),
        ("3.0.0", "==", "0.9.8a", False),
        ("3.0.0", "!=", "0.9.8a", True),
        ("0.9.8lt", ">", "0.9.8ztl", "TypeError"),
        ("0.9.8lt", "<", "0.9.8ztl", "TypeError"),
        ("0.9.8lt", ">=", "0.9.8ztl", "TypeError"),
        ("0.9.8lt", "<=", "0.9.8ztl", "TypeError"),
        ("0.9.8lt", "==", "0.9.8ztl", False),
        ("0.9.8lt", "!=", "0.9.8ztl", True),
        ("0.9.1", ">", "0.9.1", "TypeError"),
        ("0.9.1", "<", "0.9.1", "TypeError"),
        ("0.9.1", ">=", "0.9.1", "TypeError"),
        ("0.9.1", "<=", "0.9.1", "TypeError"),
        ("0.9.1", "==", "0.9.1", False),
        ("0.9.1", "!=", "0.9.1", True),
    ],
)
def test_openssl_semver_comparison(version1, comparator, version2, expected):
    openssl = OpensslVersion(version1)
    semver = SemverVersion(version2)
    try:
        result = compare(openssl, comparator, semver)
    except TypeError:
        result = "TypeError"
    assert result is expected


@pytest.mark.parametrize("version_class", [LegacyOpensslVersion, OpensslVersion])
@pytest.mark.parametrize(
    "older, newer",
    [
        ("1.0.1f", "1.0.2-beta1"),
        ("1.0.2-beta1", "1.0.2-beta2"),
        ("1.0.2-beta1", "1.0.2"),
        ("1.0.2-beta1", "1.0.2a"),
        ("1.1.1-pre9", "1.1.1"),
        ("0.9.8l", "0.9.8m-beta1"),
        ("0.9.8m-beta1", "0.9.8m"),
    ],
)
def test_openssl_prerelease_comparison(version_class, older, newer):
    older = version_class(older)
    newer = version_class(newer)
    for comparator in ("<", "<="):
        assert compare(older, comparator, newer) is True
        assert compare(newer, comparator, older) is False
    for comparator in (">", ">="):
        assert compare(older, comparator, newer) is False
        assert compare(newer, comparator, older) is True


@pytest.mark.parametrize(
    "version, expected",
    [
        ("1.0.1", False),
        ("1.0.2k", False),
        ("0.9.6-cvs", False),
        ("0.9.7-alpha2", True),
        ("1.0.2-beta1", True),
        ("1.1.1-pre9", True),
        ("0.9.8m-beta1", True),
    ],
)
def test_openssl_is_prerelease(version, expected):
    assert LegacyOpensslVersion(version).is_prerelease() is expected


@pytest.mark.parametrize(
    "version, version_range, expected",
    [
        ("1.0.2-beta1", "vers:openssl/<=1.0.2", True),
        ("1.0.2-beta1", "vers:openssl/>=1.0.2", False),
        ("1.0.2", "vers:openssl/<=1.0.2", True),
        ("1.0.2", "vers:openssl/>=1.0.2", True),
    ],
)
def test_openssl_prerelease_in_range(version, version_range, expected):
    assert (OpensslVersion(version) in VersionRange.from_string(version_range)) is expected
