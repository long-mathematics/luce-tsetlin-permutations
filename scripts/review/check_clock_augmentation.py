"""Exact finite checks for weighted cycle and CLIMB augmentation identities.

These checks corroborate finite identities; they are not asymptotic proofs."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import permutations, product
from math import factorial, prod, sqrt
import json


def cycle_masks(p):
    seen = set()
    cycles = []
    for start in range(len(p)):
        if start in seen:
            continue
        mask = 0
        v = start
        while v not in seen:
            seen.add(v)
            mask |= 1 << v
            v = p[v]
        cycles.append(mask)
    return cycles


def profiles(n):
    return {
        "uniform": [1] * n,
        "linear": list(range(1, n + 1)),
        "quadratic": [i * i for i in range(1, n + 1)],
        "geometric": [3**i for i in range(n)],
        "one_billion_to_one": [10**9] + [1] * (n - 1),
        "alternating": [1000 if i % 2 == 0 else 1 for i in range(n)],
        "single_atom": [1] + [0] * (n - 1),
        "primes": [2, 3, 5, 7, 11, 13, 17][:n],
    }


def check_cycles():
    theta_values = [F(3, 10), F(1), F(2), F(5)]
    permutation_count = 0
    shortmass_checks = 0
    law_profile_checks = 0
    discrepancy_checks = 0
    max_discrepancy_ratio = (0.0, None)
    nontrivial_ratios = {str(theta): (F(0), None) for theta in theta_values}
    for n in range(1, 8):
        counts = Counter()
        normalizer_counts = Counter()
        for p in permutations(range(n)):
            cycles = cycle_masks(p)
            normalizer_counts[len(cycles)] += 1
            for mask in cycles:
                counts[len(cycles), mask] += 1
            permutation_count += 1
        coefficients = {}
        for theta in theta_values:
            normalizer = sum(c * theta**k for k, c in normalizer_counts.items())
            assert normalizer == prod(theta + j for j in range(n))
            by_mask = defaultdict(F)
            for (k, mask), c in counts.items():
                by_mask[mask] += c * theta**k / normalizer
            coefficients[theta] = by_mask
        for name, w in profiles(n).items():
            W = sum(w)
            masses = {
                mask: F(sum(w[i] for i in range(n) if mask >> i & 1), W)
                for mask in range(1, 1 << n)
            }
            for theta in theta_values:
                increments = defaultdict(F)
                for mask, c in coefficients[theta].items():
                    increments[masses[mask]] += masses[mask] * c
                lhs = F(0)
                for threshold, jump in sorted(increments.items()):
                    lhs += jump
                    bound = max(F(1), theta) * threshold
                    assert lhs <= bound, (n, name, theta, threshold, lhs, bound)
                    shortmass_checks += 1
                    if 0 < bound < 1:
                        ratio = lhs / bound
                        key = str(theta)
                        if ratio > nontrivial_ratios[key][0]:
                            nontrivial_ratios[key] = (
                                ratio, [n, name, str(threshold)]
                            )
                assert lhs == 1
                law_profile_checks += 1
            discrepancy = sum(
                c * abs(masses[mask] - F(mask.bit_count(), n))
                for mask, c in coefficients[F(1)].items()
            )
            energy = sum((F(x, W) - F(1, n)) ** 2 for x in w)
            assert discrepancy**2 <= 4 * energy, (n, name, discrepancy, energy)
            discrepancy_checks += 1
            if energy:
                ratio = float(discrepancy) / (2 * sqrt(float(energy)))
                if ratio > max_discrepancy_ratio[0]:
                    max_discrepancy_ratio = (ratio, [n, name])
    return {
        "permutations_enumerated": permutation_count,
        "ewens_law_profile_cases": law_profile_checks,
        "shortmass_threshold_checks": shortmass_checks,
        "threshold_scope": "All attained subset masses; suffices for all real thresholds between jumps.",
        "theta_values": [str(t) for t in theta_values],
        "max_nontrivial_shortmass_ratio": {
            theta: {"ratio": str(ratio), "case": case}
            for theta, (ratio, case) in nontrivial_ratios.items()
        },
        "uniform_same_cycle_l1_cases": discrepancy_checks,
        "max_l1_ratio_to_bound": max_discrepancy_ratio,
    }


def rate_profiles(n):
    return [
        [F(i) for i in range(1, n + 1)],
        [F(3**i) for i in range(n)],
        [F(1, 2), F(5, 3), F(7, 2), F(13, 3)][:n],
    ]


def check_climb():
    histogram_laws = 0
    histogram_probability_checks = 0
    slice_models = 0
    slice_cells = 0
    feasible_cells = 0
    slice_probability_checks = 0
    for n in (3, 4):
        for rates in rate_profiles(n):
            for C in range(1, n + 1):
                injections = list(permutations(range(n), C))
                climb = {
                    phi: prod(rates[phi[r - 1]] ** r for r in range(1, C + 1))
                    for phi in injections
                }
                Z = sum(climb.values())
                for t in (F(1, 3), F(1), F(5, 2)):
                    poisson_weights = {}
                    for phi in injections:
                        counts = [0] * n
                        for r, i in enumerate(phi, 1):
                            counts[i] = r
                        poisson_weights[phi] = prod(
                            (t * rates[i]) ** counts[i] / factorial(counts[i])
                            for i in range(n)
                        )
                    PZ = sum(poisson_weights.values())
                    for phi in injections:
                        assert poisson_weights[phi] / PZ == climb[phi] / Z
                        histogram_probability_checks += 1
                    histogram_laws += 1
                for b in (list(range(1, C + 1)), [2] * C, [3, 1, 4, 2][:C]):
                    weights = {
                        phi: prod(rates[phi[r]] ** b[r] for r in range(C))
                        for phi in injections
                    }
                    Zb = sum(weights.values())
                    cuts = [sorted({F(0)} | {x ** exponent for x in rates}) for exponent in b]
                    cells = [
                        [(a + z) / 2 for a, z in zip(cut, cut[1:])]
                        for cut in cuts
                    ]
                    for u in product(*cells):
                        slice_cells += 1
                        eligible = [
                            {i for i in range(n) if u[r] < rates[i] ** b[r]}
                            for r in range(C)
                        ]
                        compatible = [
                            phi for phi in injections
                            if all(phi[r] in eligible[r] for r in range(C))
                        ]
                        if not compatible:
                            continue
                        feasible_cells += 1
                        row_order = sorted(range(C), key=lambda r: len(eligible[r]))
                        for phi in compatible:
                            joint = (weights[phi] / Zb) / weights[phi]
                            assert joint == F(1, Zb)
                            used = set()
                            sequential_probability = F(1)
                            for r in row_order:
                                choices = eligible[r] - used
                                assert phi[r] in choices
                                sequential_probability /= len(choices)
                                used.add(phi[r])
                            assert sequential_probability == F(1, len(compatible))
                            slice_probability_checks += 1
                    slice_models += 1
    return {
        "n_values": [3, 4],
        "capacities": "Every C from 1 through n",
        "histogram_conditional_laws": histogram_laws,
        "histogram_assignment_probability_checks": histogram_probability_checks,
        "slice_models": slice_models,
        "slice_parameter_cells": slice_cells,
        "slice_feasible_cells": feasible_cells,
        "slice_assignment_probability_checks": slice_probability_checks,
        "slice_cell_scope": "Every open threshold cell; omitted boundaries have probability zero.",
    }


if __name__ == "__main__":
    result = {"cycles": check_cycles(), "climb": check_climb(), "all_assertions_passed": True}
    print(json.dumps(result, indent=2))
