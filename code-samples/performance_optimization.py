"""
Performance Optimization - Portfolio Example

Project: PeopleSoft Security Audit
Version: 1.0.0

Demonstrates bitmask-based role comparison, memoization,
and reuse of equivalent role assignment calculations.

This standalone example uses synthetic data and illustrates
optimization techniques employed by the Batch Audit engine.

Benchmark results from this example are independent of the
original application's performance measurements.
"""

from functools import lru_cache
from time import perf_counter
from random import Random


def compare_sets(actual, expected):
    """Baseline comparison using mathematical set operations."""

    return (
        len(actual & expected),
        len(expected - actual),
        len(actual - expected),
    )


class OptimizedRoleComparator:
    """Compare role assignments using integer bitmasks."""

    def __init__(self, role_catalog):
        self.role_bits = {
            role: 1 << index
            for index, role in enumerate(sorted(set(role_catalog)))
        }

    def encode(self, roles):
        """Convert a collection of roles into an integer bitmask."""

        mask = 0

        for role in roles:
            mask |= self.role_bits[role]

        return mask

    @staticmethod
    @lru_cache(maxsize=4096)
    def compare_masks(actual_mask, expected_mask):
        """Compare encoded roles and cache equivalent results."""

        matched = (actual_mask & expected_mask).bit_count()

        missing = (
            expected_mask & ~actual_mask
        ).bit_count()

        additional = (
            actual_mask & ~expected_mask
        ).bit_count()

        return matched, missing, additional


def generate_demo_data():
    """Generate reproducible fictional role assignments."""

    rng = Random(42)

    role_catalog = [
        f"DEMO_ROLE_{index:03d}"
        for index in range(120)
    ]

    # Generate reusable role assignment profiles.
    profiles = [
        frozenset(rng.sample(role_catalog, 20))
        for _ in range(40)
    ]

    # Simulate users with overlapping assignment profiles.
    users = [
        rng.choice(profiles)
        for _ in range(1000)
    ]

    # Generate fictional expected role setups.
    setups = [
        frozenset(rng.sample(role_catalog, 15))
        for _ in range(40)
    ]

    return role_catalog, users, setups


def run_benchmark():
    """Compare baseline and optimized implementations."""

    catalog, users, setups = generate_demo_data()

    # Baseline: repeat set operations for every comparison.
    start = perf_counter()

    baseline_results = [
        compare_sets(actual, expected)
        for actual in users
        for expected in setups
    ]

    baseline_time = perf_counter() - start

    # Optimized: encode reusable role collections and cache
    # equivalent bitmask comparisons.
    start = perf_counter()

    comparator = OptimizedRoleComparator(catalog)
    comparator.compare_masks.cache_clear()

    encoded_profiles = {
        roles: comparator.encode(roles)
        for roles in set(users)
    }

    encoded_users = [
        encoded_profiles[roles]
        for roles in users
    ]

    encoded_setups = [
        comparator.encode(roles)
        for roles in setups
    ]

    optimized_results = [
        comparator.compare_masks(actual, expected)
        for actual in encoded_users
        for expected in encoded_setups
    ]

    optimized_time = perf_counter() - start

    # Validate every comparison result.
    equivalent = baseline_results == optimized_results

    if not equivalent:
        raise AssertionError(
            "Optimized results differ from baseline results."
        )

    cache = comparator.compare_masks.cache_info()

    print("PERFORMANCE OPTIMIZATION DEMONSTRATION")
    print("=" * 45)

    print(f"Users: {len(users):,}")
    print(f"Role setups: {len(setups):,}")
    print(f"Unique user profiles: {len(set(users)):,}")
    print(f"Comparisons: {len(baseline_results):,}")

    print("\nEXECUTION TIMES")
    print(f"Baseline: {baseline_time:.6f} seconds")
    print(f"Optimized: {optimized_time:.6f} seconds")

    if optimized_time > 0 and baseline_time > 0:
        speedup = baseline_time / optimized_time

        reduction = (
            1 - optimized_time / baseline_time
        ) * 100

        print(f"Speedup: {speedup:.2f}x")
        print(f"Time reduction: {reduction:.2f}%")

    print("\nCACHE STATISTICS")
    print(f"Cache hits: {cache.hits:,}")
    print(f"Cache misses: {cache.misses:,}")

    print("\nVALIDATION")
    print(f"Identical comparison results: {equivalent}")

    print(
        "\nTiming results vary by hardware and runtime."
    )


if __name__ == "__main__":
    run_benchmark()
