"""
Role Comparison Engine - Portfolio Example

Project: PeopleSoft Security Audit
Version: 1.0.0

Demonstrates the set-based comparison approach used by
the application's targeted audit engine.

This standalone example uses fictional role assignments
and does not require access to PeopleSoft or a database.
"""

from dataclasses import dataclass
from typing import Iterable


@dataclass(frozen=True)
class RoleComparison:
    """Immutable role comparison result."""

    matched: frozenset[str]
    missing: frozenset[str]
    additional: frozenset[str]

    @property
    def is_exact_match(self) -> bool:
        """Determine whether actual and expected roles match."""
        return not self.missing and not self.additional


def compare_roles(
    actual_roles: Iterable[str],
    selected_setups: Iterable[Iterable[str]],
) -> RoleComparison:
    """
    Compare actual roles against the union of selected setups.

    Shared roles are counted only once.

    A technical match does not establish access authorization.
    """

    setups = tuple(selected_setups)

    if not setups:
        raise ValueError("Select at least one role setup.")

    actual = frozenset(actual_roles)
    expected = frozenset().union(*setups)

    return RoleComparison(
        matched=actual & expected,
        missing=expected - actual,
        additional=actual - expected,
    )


def main():
    """Demonstrate the engine using fictional role assignments."""

    actual_roles = {
        "VIEW_RECORDS",
        "EDIT_RECORDS",
        "EXPORT_REPORTS",
        "MANAGE_SETTINGS",
    }

    selected_setups = [
        {
            "VIEW_RECORDS",
            "EDIT_RECORDS",
        },
        {
            "VIEW_RECORDS",
            "EXPORT_REPORTS",
            "APPROVE_RECORDS",
        },
    ]

    result = compare_roles(actual_roles, selected_setups)

    print("ROLE COMPARISON DEMONSTRATION")
    print("=" * 40)

    print(f"Matched roles: {len(result.matched)}")
    for role in sorted(result.matched):
        print(f"  - {role}")

    print(f"\nMissing roles: {len(result.missing)}")
    for role in sorted(result.missing):
        print(f"  - {role}")

    print(f"\nAdditional roles: {len(result.additional)}")
    for role in sorted(result.additional):
        print(f"  - {role}")

    print(f"\nExact match: {result.is_exact_match}")
    print("Authorization requires independent review.")


if __name__ == "__main__":
    main()
