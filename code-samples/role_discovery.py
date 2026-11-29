"""
Role Discovery Engine - Portfolio Example

Project: PeopleSoft Security Audit
Version: 1.0.0

Demonstrates bounded beam search for identifying potential
role setup combinations from existing role assignments.

Uses fictional data and simplified candidate scoring.
Discovery results are recommendations, not authorization.
"""

from dataclasses import dataclass
from functools import lru_cache


@dataclass(frozen=True)
class DiscoveryResult:
    """Immutable discovery evidence."""

    setups: tuple[str, ...]
    matched: frozenset[str]
    missing: frozenset[str]
    additional: frozenset[str]
    alternatives: tuple[tuple[str, ...], ...]

    @property
    def exact_match(self) -> bool:
        return not self.missing and not self.additional

    @property
    def needs_review(self) -> bool:
        """Identify equally ranked candidate groups."""
        return bool(self.alternatives)


def discover_roles(
    actual_roles,
    role_setups,
    max_group_size=4,
    beam_width=20,
):
    """
    Discover a compact group of potential role setups.

    Each additional setup must explain at least one
    previously unexplained actual role.

    This bounded search is a heuristic, not an exhaustive
    determination of authorized access.
    """

    if max_group_size < 1 or beam_width < 1:
        raise ValueError("Search limits must be positive.")

    actual = frozenset(actual_roles)

    available = {
        code: frozenset(roles)
        for code, roles in role_setups.items()
    }

    # Exclude setups with no shared roles.
    available = {
        code: roles
        for code, roles in available.items()
        if roles & actual
    }

    if not available:
        return None

    @lru_cache(maxsize=None)
    def expected(group):
        """Combine setup roles without duplicate counting."""
        return frozenset().union(
            *(available[code] for code in group)
        )

    def quality(group):
        """Rank candidates by comparison evidence."""
        missing = len(expected(group) - actual)
        additional = len(actual - expected(group))

        score = (
            2 * missing
            + additional
            + 0.25 * len(group)
        )

        return (
            score,
            missing,
            additional,
            len(group),
        )

    # Begin with every eligible individual setup.
    frontier = {(code,) for code in available}
    candidates = set(frontier)

    # Expand promising candidates within configured limits.
    for _ in range(2, max_group_size + 1):
        expansions = set()

        for group in frontier:
            for code, roles in available.items():

                if code in group:
                    continue

                # Require a new matching role contribution.
                if not ((roles & actual) - expected(group)):
                    continue

                expanded = tuple(sorted((*group, code)))
                expansions.add(expanded)

        expansions -= candidates

        if not expansions:
            break

        candidates.update(expansions)

        # Retain the strongest candidates for expansion.
        frontier = set(
            sorted(
                expansions,
                key=lambda group: (quality(group), group),
            )[:beam_width]
        )

    ranked = sorted(
        candidates,
        key=lambda group: (quality(group), group),
    )

    best = ranked[0]
    combined_roles = expected(best)

    # Detect equally ranked alternative explanations.
    alternatives = tuple(
        group
        for group in ranked[1:]
        if quality(group) == quality(best)
    )

    return DiscoveryResult(
        setups=best,
        matched=actual & combined_roles,
        missing=combined_roles - actual,
        additional=actual - combined_roles,
        alternatives=alternatives,
    )


def main():
    """Demonstrate discovery using fictional role setups."""

    role_setups = {
        "READER": {
            "VIEW",
        },
        "EDITOR": {
            "VIEW",
            "EDIT",
        },
        "REPORTER": {
            "VIEW",
            "EXPORT",
        },
        "ADMIN": {
            "VIEW",
            "EDIT",
            "DELETE",
            "CONFIGURE",
        },
    }

    actual_roles = {
        "VIEW",
        "EDIT",
        "EXPORT",
    }

    result = discover_roles(actual_roles, role_setups)

    print("ROLE DISCOVERY DEMONSTRATION")
    print("=" * 40)

    if result is None:
        print("No matching role setups found.")
        return

    print("Suggested setups:", ", ".join(result.setups))
    print("Matched roles:", sorted(result.matched))
    print("Missing roles:", sorted(result.missing))
    print("Additional roles:", sorted(result.additional))
    print("Exact match:", result.exact_match)
    print("Equally ranked alternatives:", result.alternatives)
    print("Ambiguous recommendation:", result.needs_review)

    print("\nAuthorization requires independent review.")


if __name__ == "__main__":
    main()
