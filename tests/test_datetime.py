#
# SPDX-License-Identifier: MIT
#
# Visit https://aboutcode.org and https://github.com/aboutcode-org/univers for support and download.

import pytest

from univers.datetime import DatetimeVersion


def test_datetime_version_comparison_with_other_types():
    v = DatetimeVersion("2024-01-01T00:00:00Z")

    for other in ("2024-01-01T00:00:00Z", None, 123, object()):
        assert (v == other) is False
        assert (v != other) is True
        with pytest.raises(TypeError):
            _ = v < other
        with pytest.raises(TypeError):
            _ = v <= other
        with pytest.raises(TypeError):
            _ = v > other
        with pytest.raises(TypeError):
            _ = v >= other


def test_datetime_version_comparison_same_type():
    earlier = DatetimeVersion("2024-01-01T00:00:00Z")
    same_instant = DatetimeVersion("2024-01-01T01:00:00+01:00")
    later = DatetimeVersion("2024-01-02T00:00:00Z")

    assert earlier == same_instant
    assert not (earlier != same_instant)
    assert earlier < later
    assert earlier <= same_instant
    assert earlier <= later
    assert later > earlier
    assert later >= same_instant
    assert later >= earlier
