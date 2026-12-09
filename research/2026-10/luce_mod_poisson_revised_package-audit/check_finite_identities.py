#!/usr/bin/env python3
"""Finite checks for the Luce mod-Poisson draft (not an asymptotic proof).

Run: python verification/check_finite_identities.py
Python 3.10+ and NumPy are sufficient. Random tests use a fixed seed.
"""
from __future__ import annotations

from collections import Counter
from fractions import Fraction
from itertools import permutations
from math import prod
import random
import numpy as np


def cycle_blocks(p: tuple[int, ...]) -> list[set[int]]:
    seen: set[int] = set()
    out: list[set[int]] = []
    for x in range(len(p)):
        if x in seen:
            continue
        block: set[int] = set()
        y = x
        while y not in seen:
            seen.add(y)
            block.add(y)
            y = p[y]
        out.append(block)
    return out


def cycle_count(p: tuple[int, ...]) -> int:
    return len(cycle_blocks(p))


def stirling_cycle_histogram(n: int) -> Counter:
    row = [1]
    for m in range(1, n + 1):
        new = [0] * (m + 1)
        for k, val in enumerate(row):
            new[k] += (m - 1) * val
            new[k + 1] += val
        row = new
    return Counter({k: val for k, val in enumerate(row) if val})


def check_uniform_component(max_n: int = 6) -> int:
    """Check every residual-source subset and fixed complementary assignment."""
    total = 0
    for n in range(1, max_n + 1):
        groups: dict[tuple, tuple[int, Counter]] = {}
        for p in permutations(range(n)):
            blocks = cycle_blocks(p)
            for mask in range(1 << n):
                selected = {i for i in range(n) if (mask >> i) & 1}
                key = (mask, tuple(p[i] for i in range(n) if i not in selected))
                residual_cycles = sum(not (block & selected) for block in blocks)
                old, histogram = groups.setdefault(key, (residual_cycles, Counter()))
                if old != residual_cycles:
                    raise AssertionError(("D not fixed by complement", n, key))
                histogram[len(blocks) - residual_cycles] += 1
        for (mask, _), (_, histogram) in groups.items():
            if histogram != stirling_cycle_histogram(mask.bit_count()):
                raise AssertionError(("conditional cycle histogram", n, mask))
        total += len(groups)
        print(f"uniform core n={n}: {len(groups)} classes PASS", flush=True)
    print(f"uniform core total: {total} exact conditional classes PASS", flush=True)
    return total


def check_insertion(max_n: int = 7) -> int:
    """Exhaustively verify the singleton-insertion bijection and cycle decrement."""
    count = 0
    for n in range(2, max_n + 1):
        for g in permutations(range(n)):
            kg = cycle_count(g)
            inverse = [0] * n
            for i, j in enumerate(g):
                inverse[j] = i
            for x in range(n):
                if g[x] != x:
                    continue
                for j in range(n):
                    if j == x:
                        continue
                    v = inverse[j]
                    new = list(g)
                    new[x], new[v] = new[v], new[x]
                    if new[x] != j or cycle_count(tuple(new)) != kg - 1:
                        raise AssertionError(("insertion cycle change", g, x, j))
                    inverse_new = [0] * n
                    for i, target in enumerate(new):
                        inverse_new[target] = i
                    w = inverse_new[x]
                    new[x], new[w] = new[w], new[x]
                    if tuple(new) != g:
                        raise AssertionError(("insertion inverse", g, x, j))
                    count += 1
    print(f"singleton insertion: {count} exact marked bijections PASS", flush=True)
    return count


def check_master_switch(max_n: int = 6) -> int:
    """Verify forward splitting and inverse merging with the marked endpoint."""
    checks = 0
    for n in range(2, max_n + 1):
        for sigma in permutations(range(n)):
            blocks = cycle_blocks(sigma)
            containing = {x: block for block in blocks for x in block}
            for i in range(n):
                j = i
                for r in range(1, len(containing[i])):
                    j = sigma[j]
                    new = list(sigma)
                    new[i], new[j] = new[j], new[i]
                    after = cycle_blocks(tuple(new))
                    rcycle = next(block for block in after if j in block)
                    if len(rcycle) != r or i in rcycle or len(after) != len(blocks)+1:
                        raise AssertionError(("marked master switch", sigma, i, r))
                    # Swapping the same sources recovers the original permutation.
                    new[i], new[j] = new[j], new[i]
                    if tuple(new) != sigma:
                        raise AssertionError("switch inverse failed")
                    checks += 1
    print(f"master switch: {checks} exact marked splits PASS", flush=True)
    return checks


def check_row_odds() -> int:
    rng = np.random.default_rng(20261020)
    count = 0
    max_log_violation = -float("inf")
    for m in range(2, 8):
        ps = np.array(list(permutations(range(m))), dtype=int)
        ks = np.array([cycle_count(tuple(g)) for g in ps])
        for _ in range(10):
            theta = rng.uniform(1, 4, size=m)
            times = np.sort(rng.uniform(0, 0.06, size=m))
            beta = 4 * float(np.ptp(times))
            destination_times = times[rng.permutation(m)]
            base = -(theta[None, :] * destination_times[ps]).sum(axis=1)
            for z in (0.6, 1.0, 1.8):
                logw = base + ks * np.log(z)
                w = np.exp(logw - logw.max())
                w /= w.sum()
                for x in range(m):
                    prob = np.bincount(ps[:, x], weights=w, minlength=m)
                    for j in range(m):
                        if j == x:
                            continue
                        violation = abs(float(np.log(prob[x] / (z * prob[j])))) - beta
                        max_log_violation = max(max_log_violation, violation)
                        if violation > 1e-11:
                            raise AssertionError(("row odds", m, z, x, j, violation))
                        count += 1
    print(f"tilted row odds: {count} numerical inequalities PASS; "
          f"largest log-bound excess={max_log_violation:.3e}", flush=True)
    return count


def rational_det(matrix: list[list[Fraction]]) -> Fraction:
    a = [row[:] for row in matrix]
    n = len(a)
    result = Fraction(1)
    for j in range(n):
        pivot = next((i for i in range(j, n) if a[i][j]), None)
        if pivot is None:
            return Fraction(0)
        if pivot != j:
            a[pivot], a[j] = a[j], a[pivot]
            result = -result
        value = a[j][j]
        result *= value
        for i in range(j + 1, n):
            factor = a[i][j] / value
            for k in range(j + 1, n):
                a[i][k] -= factor * a[j][k]
            a[i][j] = Fraction(0)
    return result


def check_determinant() -> int:
    """Exact finite-dimensional Schur identity with normalized counting measure."""
    rng = random.Random(20261020)
    count = 0
    for n in range(2, 9):
        for _ in range(8):
            perm1 = list(range(n)); rng.shuffle(perm1)
            perm2 = list(range(n)); rng.shuffle(perm2)
            K = [[Fraction(1, 2*n) + Fraction(int(perm1[i] == j), 4)
                  + Fraction(int(perm2[i] == j), 4)
                  for j in range(n)] for i in range(n)]
            aa = [Fraction(rng.randrange(1, 4), 20) for _ in range(n)]
            braw = [rng.randrange(1, 4) for _ in range(n)]
            bb = [Fraction(n*v, sum(braw)) for v in braw]
            c = sum(aa, Fraction(0)) / n
            Q = [[K[i][j] - aa[i]*bb[j]/n for j in range(n)] for i in range(n)]
            if any(v < 0 for row in Q for v in row):
                raise AssertionError("constructed kernel was not nonnegative")
            left = [[Fraction(int(i == j)) - Q[i][j] for j in range(n)] for i in range(n)]
            right = [[Fraction(int(i == j)) - K[i][j] + Fraction(1, n)
                      for j in range(n)] for i in range(n)]
            if rational_det(left) != c * rational_det(right):
                raise AssertionError(("rank-one determinant identity", n))
            count += 1
    print(f"rank-one determinant: {count} rational matrix identities PASS", flush=True)
    return count


def check_sequential_bound() -> int:
    count = 0
    for n in range(1, 8):
        patterns = [np.ones(n), np.linspace(1, 4, n),
                    np.array([1 + (3*i % 4) for i in range(n)], dtype=float)]
        ps = list(permutations(range(n)))
        ks = np.array([cycle_count(g) for g in ps])
        for rates in patterns:
            masses = []
            for g in ps:
                remaining = float(sum(rates))
                w = 1.0
                for target in g:
                    w *= rates[target] / remaining
                    remaining -= rates[target]
                masses.append(w)
            masses = np.array(masses)
            if not np.isclose(masses.sum(), 1, rtol=1e-10, atol=1e-12):
                raise AssertionError("Luce masses do not sum to one")
            kappa = float(max(rates))
            for z in (1.0, 1.1, 1.8, 3.0):
                G = float(masses @ np.power(z, ks))
                bound = prod(1 + kappa*(z-1)/m for m in range(1, n+1))
                if G > bound*(1+1e-10):
                    raise AssertionError(("sequential upper bound", n, z, G, bound))
                count += 1
    print(f"sequential exponential bound: {count} finite-array evaluations PASS", flush=True)
    return count


def main() -> None:
    print("Finite verification for luce_mod_poisson.tex")
    print("Exact checks and numerical checks are distinguished below.")
    print("These checks do not establish asymptotic estimates or imported theorems.\n")
    check_uniform_component()
    check_insertion()
    check_master_switch()
    check_row_odds()
    check_determinant()
    check_sequential_bound()
    print("\nALL FINITE CHECKS PASSED")


if __name__ == "__main__":
    main()
