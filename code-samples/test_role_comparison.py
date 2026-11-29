"""
Automated Testing - Portfolio Example

Project: PeopleSoft Security Audit
Version: 1.0.0

Demonstrates automated regression testing of role comparison
logic using pytest and fictional role assignments.

These tests validate the standalone portfolio example,
not the complete operational application.
"""

from dataclasses import FrozenInstanceError

import pytest

from role_comparison import compare_roles


def test_exact_role_match():
    """Identical actual and expected roles produce an exact match."""

    result = compare_roles(
        {"VIEW", "EDIT"},
        [{"VIEW", "EDIT"}],
    )

    assert result.matched == {"VIEW", "EDIT"}
    assert not result.missing
    assert not result.additional
    assert result.is_exact_match


def test_missing_roles():
    """Expected roles absent from actual assignments are missing."""

    result = compare_roles(
        {"VIEW"},
        [{"VIEW", "EDIT"}],
    )

    assert result.matched == {"VIEW"}
    assert result.missing == {"EDIT"}
    assert not result.additional
    assert not result.is_exact_match


def test_additional_roles():
    """Actual roles outside selected setups are additional."""

    result = compare_roles(
        {"VIEW", "DELETE"},
        [{"VIEW"}],
    )

    assert result.matched == {"VIEW"}
    assert not result.missing
    assert result.additional == {"DELETE"}
    assert not result.is_exact_match


def test_overlapping_role_setups():
    """Shared roles across multiple setups are counted once."""

    result = compare_roles(
        {"VIEW", "EDIT", "EXPORT"},
        [
            {"VIEW", "EDIT"},
            {"VIEW", "EXPORT"},
        ],
    )

    assert len(result.matched) == 3
    assert result.is_exact_match


def test_duplicate_actual_roles():
    """Repeated role assignments do not inflate match counts."""

    result = compare_roles(
        ["VIEW", "VIEW", "EDIT"],
        [{"VIEW", "EDIT"}],
    )

    assert len(result.matched) == 2
    assert result.is_exact_match


def test_duplicate_selected_setups():
    """Repeated setup selections do not inflate expected roles."""

    result = compare_roles(
        {"VIEW", "EDIT"},
        [
            {"VIEW", "EDIT"},
            {"VIEW", "EDIT"},
        ],
    )

    assert len(result.matched) == 2
    assert result.is_exact_match


def test_no_matching_roles():
    """Unrelated role assignments are classified correctly."""

    result = compare_roles(
        {"DELETE"},
        [{"VIEW", "EDIT"}],
    )

    assert not result.matched
    assert result.missing == {"VIEW", "EDIT"}
    assert result.additional == {"DELETE"}
    assert not result.is_exact_match


def test_empty_actual_roles():
    """An empty actual role collection identifies all missing roles."""

    result = compare_roles(
        set(),
        [{"VIEW", "EDIT"}],
    )

    assert not result.matched
    assert result.missing == {"VIEW", "EDIT"}
    assert not result.additional


def test_empty_setup_selection():
    """An audit requires at least one selected role setup."""

    with pytest.raises(
        ValueError,
        match="Select at least one role setup",
    ):
        compare_roles({"VIEW"}, [])


def test_result_is_immutable():
    """Saved comparison objects cannot be reassigned."""

    result = compare_roles(
        {"VIEW"},
        [{"VIEW"}],
    )

    with pytest.raises(FrozenInstanceError):
        result.matched = frozenset({"EDIT"})


def test_comparison_does_not_modify_inputs():
    """Comparison operations preserve original input collections."""

    actual = {"VIEW", "EDIT"}
    expected = {"VIEW", "EXPORT"}

    original_actual = actual.copy()
    original_expected = expected.copy()

    compare_roles(actual, [expected])

    assert actual == original_actual
    assert expected == original_expected


def test_role_count_integrity():
    """Role classifications reconcile with unique source totals."""

    actual = {"VIEW", "EDIT", "DELETE"}

    setups = [
        {"VIEW", "EDIT"},
        {"VIEW", "EXPORT"},
    ]

    expected = set().union(*setups)

    result = compare_roles(actual, setups)

    assert (
        len(result.matched) + len(result.missing)
        == len(expected)
    )

    assert (
        len(result.matched) + len(result.additional)
        == len(actual)
    )


def test_exact_match_does_not_imply_authorization():
    """Technical comparison results do not grant authorization."""

    result = compare_roles(
        {"VIEW"},
        [{"VIEW"}],
    )

    assert result.is_exact_match
    assert not hasattr(result, "authorization_confirmed")
    assert not hasattr(result, "approved")
