#
# Copyright (c) nexB Inc. and others.
# SPDX-License-Identifier: Apache-2.0
#
# Visit https://aboutcode.org and https://github.com/aboutcode-org/univers for support and download.

import pytest

from univers import versions
from univers.version_constraint import VersionConstraint


@pytest.mark.parametrize(
    "version, spec, expected",
    [
        ("2.7", "<=3.4", True),
        ("2.7.1", "<=3.4", True),
        ("2.7.1rc1", "<=3.4", True),
        ("2.7.15", "<=3.4", True),
        ("2.7.15rc1", "<=3.4", True),
        ("2.7", ">=3.4", False),
        ("2.7.1", ">=3.4", False),
        ("2.7.1rc1", ">=3.4", False),
        ("2.7.15", ">=3.4", False),
        ("2.7.15rc1", ">=3.4", False),
        ("0.0.0", ">=1.0.0", False),
        ("1.2.3", ">=1.0.0", True),
        ("1.2.3b1", ">=1.0.0", True),
        ("1.0.1b1", ">=1.0.0", True),
        ("1.0.0b1", ">=1.0.0", False),
        ("1.0.0b1", ">=1.0.0b1", True),
    ],
)
def test_pypi_comparison(version, spec, expected):
    version = versions.PypiVersion(version)
    constraint = VersionConstraint.from_string(
        string=spec,
        version_class=versions.PypiVersion,
    )
    assert (version in constraint) is expected


@pytest.mark.parametrize(
    "version, spec, expected",
    [
        ("2.7.1", "<=3.4.3", True),
        ("1.1.0", ">1.0.0", True),
        ("2.0.0", "<=2.0.0", True),
        ("1.9999.9999", "<=2.0.0", True),
        ("0.2.9", "<=2.0.0", True),
        ("1.9999.9999", "<2.0.0", True),
        ("0.1.1-alpha", ">=0.1.1-beta", False),
        ("1.0.0+20130313144700", "=1.0.0+9999999999", False),
    ],
)
def test_semver_comparison(version, spec, expected):
    version = versions.SemverVersion(version)
    constraint = VersionConstraint.from_string(
        string=spec,
        version_class=versions.SemverVersion,
    )
    assert (version in constraint) is expected


@pytest.mark.parametrize(
    "original, inverted",
    [
        (">2.7.1", "<=2.7.1"),
        ("!=1.1.0", "=1.1.0"),
        ("=2.0.0", "!=2.0.0"),
        ("<=0.9999.9999", ">0.9999.9999"),
        (">=0.2.9", "<0.2.9"),
        ("<1.9999.9999", ">=1.9999.9999"),
        ("*", None),
    ],
)
def test_invert_opertaion(original, inverted):
    constraint = VersionConstraint.from_string(
        string=original,
        version_class=versions.SemverVersion,
    )
    if inverted:
        inverted_constraint = VersionConstraint.from_string(
            string=inverted,
            version_class=versions.SemverVersion,
        )
        assert constraint.invert() == inverted_constraint
    else:
        assert constraint.invert() is None


@pytest.mark.parametrize("spec", ["<<2.3", ">>2.3"])
def test_invalid_vers_comparator_prefixes(spec):
    with pytest.raises(ValueError, match="Unknown comparator"):
        VersionConstraint.from_string(
            string=spec,
            version_class=versions.SemverVersion,
        )


def test_validate_accepts_tuple_of_constraints():
    # Regression test: validate() accepts tuples but used to call
    # constraints.sort(), raising AttributeError for tuple inputs.
    lower = VersionConstraint.from_string(
        string=">=1.0.0",
        version_class=versions.SemverVersion,
    )
    upper = VersionConstraint.from_string(
        string="<2.0.0",
        version_class=versions.SemverVersion,
    )
    # Unsorted tuple: validate must sort a copy, not the tuple itself.
    assert VersionConstraint.validate((upper, lower)) is True
    assert VersionConstraint.validate((lower, upper)) is True


def test_validate_tuple_with_invalid_comparator_sequence():
    first = VersionConstraint.from_string(
        string="<1.0.0",
        version_class=versions.SemverVersion,
    )
    second = VersionConstraint.from_string(
        string="<=2.0.0",
        version_class=versions.SemverVersion,
    )
    with pytest.raises(ValueError):
        VersionConstraint.validate((first, second))


def test_validate_tuple_with_duplicated_version():
    first = VersionConstraint.from_string(
        string=">=1.0.0",
        version_class=versions.SemverVersion,
    )
    second = VersionConstraint.from_string(
        string="<1.0.0",
        version_class=versions.SemverVersion,
    )
    with pytest.raises(ValueError, match="duplicated Version"):
        VersionConstraint.validate((first, second))
