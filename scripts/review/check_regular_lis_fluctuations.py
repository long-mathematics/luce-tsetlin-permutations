"""Check the action-time examples, six-row LIS distribution and cut upcrossings."""

import argparse
from bisect import bisect_left
from collections import defaultdict
from fractions import Fraction
from itertools import permutations
from math import comb
import json
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.linalg import eigh_tridiagonal


def action_example(slope):
    def rate(s):
        return 1 + slope * s

    def survival_integral(s):
        return (1 - s) * (1 + slope * (1 + s) / 2)

    def clock(s):
        return np.log((1 + slope * (1 + s) / 2) / ((1 + slope / 2) * (1 - s))) / (1 + slope)

    def unnormalized_speed(s):
        return survival_integral(s) * np.exp(rate(s) * clock(s)) / rate(s)

    inverse_d_squared = quad(unnormalized_speed, 0, 1, epsabs=1e-11)[0]
    d = inverse_d_squared**-0.5

    # The two Jacobians multiply rho/d² to R.
    def transformed_density(u, v):
        return rate(u) * np.exp(-rate(u) * clock(v)) * unnormalized_speed(u) / survival_integral(v)

    def potential(s):
        return -2 * slope / survival_integral(s)

    def displacement(s):
        return s * (1 - s)

    predicted = quad(lambda s: (1 - 2*s)**2 + potential(s) * displacement(s)**2, 0, 1)[0]

    def path_score(epsilon):
        def integrand(s):
            shift = epsilon * displacement(s)
            return np.sqrt(transformed_density(s+shift, s-shift) * (1-(epsilon*(1-2*s))**2))
        return 2 * d * quad(integrand, 0, 1, epsabs=1e-12)[0]

    epsilon = 0.001
    measured = (2 * d - (path_score(epsilon) + path_score(-epsilon)) / 2) / (d * epsilon**2)
    assert abs(measured-predicted) < 5e-6
    grid = np.arange(1, 600) / 600
    curvature = np.max(np.abs(transformed_density(grid, grid) - 1))
    assert curvature < 1e-12
    diagonal = 2*600**2 + potential(grid)
    eigenvalue = eigh_tridiagonal(diagonal, np.full(598, -600.0**2), select="i",
                                  select_range=(0, 0), eigvals_only=True)[0]
    assert eigenvalue > 0
    return dict(action_time_slope=slope, shape_coefficient=2*d, dirichlet_test=predicted,
                measured_test=measured, first_discrete_eigenvalue=float(eigenvalue))


def exact_lis_law(rates):
    """Update patience-sorting pile tops in the residual-clock race."""
    n = len(rates)
    full = (1 << n) - 1
    states = {(0, 0): Fraction(1)}
    for _ in range(n):
        next_states = defaultdict(Fraction)
        for (used, tops), mass in states.items():
            remaining = [i for i in range(n) if not used & (1 << i)]
            total = sum(rates[i] for i in remaining)
            for i in remaining:
                label = 1 << i
                greater_tops = tops & ~(label - 1)
                next_top = greater_tops & -greater_tops
                key = (used | label, (tops ^ next_top) | label)
                next_states[key] += mass * Fraction(rates[i], total)
        states = next_states
    probabilities = defaultdict(Fraction)
    for (used, tops), mass in states.items():
        assert used == full
        probabilities[tops.bit_count()] += mass
    return dict(sorted(probabilities.items()))


def lis_length(labels):
    tops = []
    for label in labels:
        i = bisect_left(tops, label)
        if i == len(tops):
            tops.append(label)
        else:
            tops[i] = label
    return len(tops)


def check_cut(order, cut, best):
    # Time is the rank of a clock, so the walks change at one row at a time.
    left, right = [], []
    for time in range(len(order) + 1):
        left.append(lis_length(i for i in order[:time] if i < cut))
        right.append(lis_length(i for i in order[time:] if i >= cut))
    score = [a + b for a, b in zip(left, right)]
    assert max(score) == best
    records = [(t, left[t]) for t in range(1, len(score)) if left[t] > left[t-1]]
    counts = {}
    level_four_starts = 0
    for threshold in range(1, len(order) + 2):
        crossings = sum(a < threshold <= b for a, b in zip(score, score[1:]))
        assert crossings == sum(right[t] == threshold - level for t, level in records)
        assert (best < threshold) == (right[0] < threshold and crossings == 0)
        counts[threshold] = crossings
        if threshold == 4:
            flags = [right[t] == threshold - level for t, level in records]
            level_four_starts = sum(flag and (i == 0 or not flags[i-1])
                                   for i, flag in enumerate(flags))
    return counts, level_four_starts


def check_exact_law():
    rates = (3, 1, 4, 2, 6, 5)
    direct = defaultdict(Fraction)
    crossing_law = defaultdict(Fraction)
    cluster_law = defaultdict(Fraction)
    for order in permutations(range(len(rates))):
        remaining = sum(rates)
        mass = Fraction(1)
        for i in order:
            mass *= Fraction(rates[i], remaining)
            remaining -= rates[i]
        positions = [order.index(i) for i in range(len(rates))]
        # Direct subset definition in label order, independent of pile updates.
        best = 0
        for mask in range(1, 1 << len(rates)):
            subset = [x for j, x in enumerate(positions) if mask & (1 << j)]
            if all(a < b for a, b in zip(subset, subset[1:])):
                best = max(best, len(subset))
        direct[best] += mass
        counts, starts = check_cut(order, 3, best)
        crossing_law[counts[4]] += mass
        cluster_law[starts] += mass
    law = exact_lis_law(rates)
    assert law == direct and sum(law.values()) == 1
    assert crossing_law[2] == Fraction(112893667, 14665931280)
    assert crossing_law[3] == Fraction(1, 5670)
    # At level four the right block alone has too few rows to reach the level.
    moments = [sum(comb(u, r)*mass for u, mass in crossing_law.items()) for r in range(4)]
    assert sum((-1)**r * moment for r, moment in enumerate(moments)) == sum(
        mass for length, mass in law.items() if length < 4
    )
    assert max(cluster_law) == 2 and cluster_law[0] == crossing_law[0]
    assert cluster_law[2] == Fraction(83, 192780)
    return ({str(length): str(probability) for length, probability in law.items()},
            {str(count): str(mass) for count, mass in sorted(crossing_law.items())})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    law, crossings = check_exact_law()
    report = dict(scope="Finite checks of the normalization, second variation, exact LIS distribution and upcrossing counts.",
                  exact_six_row_lis_distribution=law,
                  middle_cut_level_four_upcrossings=crossings,
                  examples=[action_example(b) for b in (-0.5, 0.0, 0.6, 1.0)])
    text = json.dumps(report, indent=2) + "\n"
    print(text, end="")
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(text)


if __name__ == "__main__":
    main()
