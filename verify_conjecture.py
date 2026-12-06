"""
Exact Rational Verification for the Vallés Eight-Toss Conjecture
Author: Juan Vallés Ramírez (2026)
DOI: https://doi.org

Computes exact rational values of:
  - A_n: Expected longest consecutive run in unrestricted binary words of length 2n
  - B_n: Expected longest consecutive run in balanced binary words (n zeros, n ones)
  - D_n = A_n - B_n

Verifies that D_n <= 119/160 for all 1 <= n <= N_MAX, with equality iff n = 4,
and checks strict monotonicity D_{n+1} < D_n for all n >= 4.
"""

from fractions import Fraction
import math
import time


def count_unrestricted_max_run_at_most(length: int, max_run: int) -> int:
    """
    Returns the number of binary words w in {0, 1}^length with L(w) <= max_run.
    Uses the standard k-step Fibonacci recurrence:
      dp[i] = number of words of length i with no run > max_run.
    """
    if max_run <= 0:
        return 0
    if length <= max_run:
        return 1 << length

    # dp[i] for i = 0..length; starts with single-symbol run of length 1..max_run
    dp = [0] * (length + 1)
    dp[0] = 1
    for i in range(1, max_run + 1):
        dp[i] = 1 << i

    # For i > max_run, append an opposite-bit block of length 1..max_run
    window_sum = sum(dp[i - max_run : i])
    for i in range(max_run + 1, length + 1):
        dp[i] = window_sum
        window_sum = window_sum - dp[i - max_run] + dp[i]

    return dp[length]


def count_balanced_max_run_at_most(n: int, max_run: int) -> int:
    """
    Returns the number of balanced binary words (n zeros, n ones) with L(w) <= max_run.
    Uses bounded integer compositions:
      ways[b][z] = number of ways to partition z identical items into b blocks
                   each of size 1..max_run.
    """
    if max_run <= 0:
        return 0
    if max_run >= n:
        return math.comb(2 * n, n)

    # Minimum blocks needed so no block exceeds max_run
    min_blocks = (n + max_run - 1) // max_run

    # DP table: ways[b][s] = compositions of s into b parts in {1, ..., max_run}
    ways = [[0] * (n + 1) for _ in range(n + 1)]
    ways[0][0] = 1

    for b in range(1, n + 1):
        # Prefix sums allow O(1) transition per state
        prefix = [0] * (n + 2)
        for s in range(n + 1):
            prefix[s + 1] = prefix[s] + ways[b - 1][s]
        for s in range(b, min(n, b * max_run) + 1):
            low = max(0, s - max_run)
            ways[b][s] = prefix[s] - prefix[low]

    # Alternating runs of 0s and 1s differ in block count by at most 1:
    #   - Equal block counts (b, b): can start with 0 or 1 -> factor of 2
    #   - Differing block counts (b, b-1) or (b-1, b): 1 ordering each -> factor of 2
    total = 0
    for b in range(min_blocks, n + 1):
        w_b = ways[b][n]
        if w_b:
            total += 2 * w_b * w_b
            if b - 1 >= min_blocks and ways[b - 1][n]:
                total += 2 * w_b * ways[b - 1][n]

    return total


def expected_unrestricted(n: int) -> Fraction:
    """Computes exact A_n = E[L(w)] over all 2^(2n) words."""
    length = 2 * n
    total_words = 1 << length
    # E[L] = sum_{k=0}^{2n-1} P(L > k) = sum_{k=0}^{2n-1} (1 - count(L <= k) / 2^(2n))
    sum_exceed = sum(
        total_words - count_unrestricted_max_run_at_most(length, k)
        for k in range(length)
    )
    return Fraction(sum_exceed, total_words)


def expected_balanced(n: int) -> Fraction:
    """Computes exact B_n = E[L(w) | |w|_1 = n] over all C(2n, n) balanced words."""
    total_balanced = math.comb(2 * n, n)
    sum_exceed = sum(
        total_balanced - count_balanced_max_run_at_most(n, k)
        for k in range(n)
    )
    return Fraction(sum_exceed, total_balanced)


def verify(n_max: int = 100, print_table_up_to: int = 10) -> None:
    start_time = time.perf_counter()
    conjecture_bound = Fraction(119, 160)

    print(f"Verifying the Vallés Eight-Toss Conjecture for 1 <= n <= {n_max}...\n")
    print(f"{'n':>3} | {'2n':>4} | {'A_n (exact)':>18} | {'B_n (exact)':>18} | {'D_n (decimal)':>13}")
    print("-" * 68)

    prev_d = None
    max_d = Fraction(0, 1)
    max_n = 0

    for n in range(1, n_max + 1):
        a_n = expected_unrestricted(n)
        b_n = expected_balanced(n)
        d_n = a_n - b_n

        if d_n > max_d:
            max_d = d_n
            max_n = n

        # Assert global upper bound D_n <= 119/160 (strict for n != 4)
        if n == 4:
            assert d_n == conjecture_bound, f"Expected D_4 == 119/160, got {d_n}"
        else:
            assert d_n < conjecture_bound, f"Counterexample at n={n}: D_n = {d_n} >= 119/160"

        # Assert strict unimodality: increasing for n <= 4, strictly decreasing for n >= 4
        if prev_d is not None:
            if n <= 4:
                assert d_n > prev_d, f"Expected strict increase at n={n}: {d_n} <= {prev_d}"
            else:
                assert d_n < prev_d, f"Expected strict decrease at n={n}: {d_n} >= {prev_d}"

        if n <= print_table_up_to or n in (25, 50, 75, 100):
            a_str = f"{a_n.numerator}/{a_n.denominator}" if len(str(a_n)) <= 18 else "(large rational)"
            b_str = f"{b_n.numerator}/{b_n.denominator}" if len(str(b_n)) <= 18 else "(large rational)"
            print(f"{n:>3} | {2*n:>4} | {a_str:>18} | {b_str:>18} | {float(d_n):>13.8f}")

        prev_d = d_n

    elapsed = time.perf_counter() - start_time
    print("-" * 68)
    print(f"\nSUCCESS: Verified all 1 <= n <= {n_max} in {elapsed:.2f}s.")
    print(f"Global maximum: D_{max_n} = {max_d} = {float(max_d):.8f}")
    print("Strict unimodality (increasing for n <= 4, strictly decreasing for n >= 4) holds throughout.")


if __name__ == "__main__":
    verify(n_max=100, print_table_up_to=10)
