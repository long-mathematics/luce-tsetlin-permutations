"""Exact single and paired upcrossing probabilities for a finite Luce clock race."""

from bisect import bisect_left
from collections import defaultdict
from fractions import Fraction
from itertools import permutations
from math import exp, factorial, prod

import numpy as np
from scipy.special import jv


def prefix_lengths(order):
    tops = []
    lengths = [0]
    for label in order:
        j = bisect_left(tops, label)
        if j == len(tops):
            tops.append(label)
        else:
            tops[j] = label
        lengths.append(len(tops))
    return lengths


def suffix_rates(order, rates):
    totals = [0] * (len(order) + 1)
    for i in reversed(range(len(order))):
        totals[i] = totals[i + 1] + rates[order[i]]
    return totals


def orders(labels, rates):
    for order in permutations(labels):
        totals = suffix_rates(order, rates)
        mass = prod(Fraction(rates[v], totals[i]) for i, v in enumerate(order))
        yield order, totals, mass


def split_law(rates, cut, threshold):
    """Integrate all interleavings conditional on each block's internal clock order.

    A set bit at position j-1 records an upcrossing at the left record j.
    The second key is the event that the score starts at or above threshold.
    """
    result = defaultdict(Fraction)
    left = list(orders(range(cut), rates))
    right = list(orders(range(cut, len(rates)), rates))
    for x, x_rates, x_mass in left:
        a = prefix_lengths(x)
        for y, y_rates, y_mass in right:
            b = prefix_lengths(-i for i in reversed(y))[::-1]
            states = {(0, 0): Fraction(1)}
            for elapsed in range(len(rates)):
                next_states = defaultdict(Fraction)
                for (i, mask), mass in states.items():
                    j = elapsed - i
                    total = x_rates[i] + y_rates[j]
                    if i < len(x):
                        up = a[i] + b[j] < threshold <= a[i+1] + b[j]
                        new_mask = mask | (1 << a[i]) if up else mask
                        next_states[i+1, new_mask] += mass * Fraction(x_rates[i], total)
                    if j < len(y):
                        next_states[i, mask] += mass * Fraction(y_rates[j], total)
                states = next_states
            for (_, mask), mass in states.items():
                result[b[0] >= threshold, mask] += x_mass * y_mass * mass
    return dict(result)


def direct_law(rates, cut, threshold):
    """Sum the full permutation weights and inspect each actual sequence of clocks."""
    result = defaultdict(Fraction)
    for order, _, mass in orders(range(len(rates)), rates):
        score = []
        record = []
        for t in range(len(rates) + 1):
            l = prefix_lengths(i for i in order[:t] if i < cut)[-1]
            r = prefix_lengths(i for i in order[t:] if i >= cut)[-1]
            score.append(l + r)
            record.append(l)
        mask = sum(1 << (record[t]-1) for t in range(1, len(score))
                   if score[t-1] < threshold <= score[t])
        assert (max(score) >= threshold) == (prefix_lengths(order)[-1] >= threshold)
        result[score[0] >= threshold, mask] += mass
    return dict(result)


def check_pivotal_counts():
    """Check Poisson deletion by whole permutations and the homogeneous Bessel formula."""
    mean = 0.25
    t = mean**0.5
    max_size = 7
    previous_tail = defaultdict(Fraction)
    mass_at_length = defaultdict(float)
    pivotal_mass = defaultdict(float)
    for size in range(1, max_size + 1):
        masses = defaultdict(int)
        pivotals = defaultdict(int)
        for order in permutations(range(size)):
            length = prefix_lengths(order)[-1]
            masses[length] += 1
            for index in range(size):
                shortened = order[:index] + order[index + 1:]
                pivotals[length] += prefix_lengths(shortened)[-1] < length
        tail = defaultdict(Fraction)
        count = factorial(size)
        poisson_weight = exp(-mean) * mean**size / count
        for k in reversed(range(1, size + 1)):
            tail[k] = tail[k + 1] + Fraction(masses[k], count)
            assert Fraction(pivotals[k], count) == size * (tail[k] - previous_tail[k])
            mass_at_length[k] += poisson_weight * masses[k] / count
            pivotal_mass[k] += poisson_weight * pivotals[k] / count
        previous_tail = tail

    missing_mass = mean**(max_size + 1) / factorial(max_size + 1) / (1 - mean / (max_size + 2))
    for k in (1, 2, 3):
        indices = np.arange(k - 1, k + 19)
        orders = indices[:, None] + np.arange(1, 22)
        basis = jv(orders, 2*t)
        complement = np.eye(len(indices)) - basis @ basis.T
        gap_probability = np.linalg.det(complement)
        a = jv(indices + 1, 2*t)
        b = jv(indices, 2*t)
        resolved_a = np.linalg.solve(complement, a)
        predicted_mass = gap_probability * (resolved_a @ a)
        predicted_pivotal_mass = t * gap_probability * (resolved_a @ b)
        assert abs(predicted_mass - mass_at_length[k]) < missing_mass + 1e-12
        assert abs(predicted_pivotal_mass - pivotal_mass[k]) < k * missing_mass + 1e-12
    print("Uniform pivotal counts agree with exact deletion through seven rows and the Bessel benchmark.")


def main():
    check_pivotal_counts()
    rates = (3, 1, 4, 2, 6, 5)
    for cut, threshold in ((0, 2), (6, 4), (3, 3), (3, 4), (3, 5), (2, 7)):
        exact = split_law(rates, cut, threshold)
        assert exact == direct_law(rates, cut, threshold)
        assert sum(exact.values()) == 1
    law = split_law(rates, 3, 4)
    for mask in (1, 2, 4, 3, 5, 6, 7):
        prob = sum(p for (_, active), p in law.items() if active & mask == mask)
        print(f"Required record mask {mask:03b}: {prob} ({float(prob):.8f})")
    rates = (1, 1, 300, 3000)
    tails = []
    for k in (2, 3, 4):
        law = split_law(rates, 2, k)
        tails.append(sum(v for (initial, mask), v in law.items() if initial or mask))
    assert tails == [Fraction(136801, 249301),
                     Fraction(810869795732331, 12273697441646051411),
                     Fraction(1, 119898922)]
    assert tails[1]**2 < tails[0]*tails[2]
    print("Four-row survival probabilities:", *(str(v) for v in tails))


if __name__ == "__main__":
    main()
