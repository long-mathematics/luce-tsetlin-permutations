#!/usr/bin/env python3
"""Exact finite checks for permutation order after Luce path contraction."""

import argparse
import itertools
import math
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path


def cycles(image):
    """Return the disjoint cycles of a permutation of range(len(image))."""
    seen = set()
    result = []
    for source in range(len(image)):
        if source in seen:
            continue
        cycle = []
        item = source
        while item not in seen:
            seen.add(item)
            cycle.append(item)
            item = image[item]
        assert item == source
        result.append(cycle)
    return result


def prime_powers(limit):
    for prime in range(2, limit + 1):
        if any(prime % d == 0 for d in range(2, math.isqrt(prime) + 1)):
            continue
        power = prime
        while power <= limit:
            yield prime, power
            power *= prime


def check_weighted_cycles(weights):
    """Compare cycle enumeration with subset sums, before summing over sizes."""
    n = len(weights)
    size = math.factorial(n)
    prime_divisors = list(prime_powers(sum(weights)))
    cycle_counts, pair_counts = Counter(), Counter()
    prefixes, rooted_prefixes = Counter(), Counter()
    ends, rooted_ends = Counter(), Counter()

    for image in itertools.permutations(range(n)):
        observed = [(len(c), sum(weights[i] for i in c)) for c in cycles(image)]
        cycle_counts.update(observed)
        for first, (r, k) in enumerate(observed):
            for second, (s, l) in enumerate(observed):
                if first != second:
                    pair_counts[r, s, k, l] += 1

        masses = [mass for _, mass in observed]
        repeated_factors = 1
        for prime, power in prime_divisors:
            hits = sum(mass % power == 0 for mass in masses)
            repeated_factors *= prime ** max(0, hits - 1)
        assert math.prod(masses) == math.lcm(*masses) * repeated_factors

        # Independently interpret the same enumeration as a uniform order of
        # the labeled weights. Equal-valued items retain their distinct labels.
        ordered = [weights[i] for i in image]
        prefix = list(itertools.accumulate(ordered, initial=0))
        suffix = list(itertools.accumulate(reversed(ordered), initial=0))
        for r in range(1, n + 1):
            k = prefix[r]
            prefixes[r, k] += 1
            rooted_prefixes[r, k] += ordered[0]
            for s in range(1, n - r + 1):
                key = (r, s, k, suffix[s])
                ends[key] += 1
                rooted_ends[key] += ordered[0] * ordered[-1]

    assert cycle_counts.keys() == prefixes.keys()
    for (r, k), count in prefixes.items():
        assert r * cycle_counts[r, k] == count
        assert r * rooted_prefixes[r, k] == k * count
    assert pair_counts.keys() == ends.keys()
    for (r, s, k, l), count in ends.items():
        assert r * s * pair_counts[r, s, k, l] == count
        assert r * s * rooted_ends[r, s, k, l] == k * l * count

    singles, pairs = Counter(), Counter()
    for (_, k), count in cycle_counts.items():
        singles[k] += count
    for (_, _, k, l), count in pair_counts.items():
        pairs[k, l] += count
    mean = Fraction(sum(weights), n)
    for k, count in singles.items():
        assert k * count <= size * mean
    if n >= 2:
        root_pair = Fraction(sum(weights)**2 - sum(w*w for w in weights), n*(n-1))
        assert root_pair <= mean**2
        for (k, l), count in pairs.items():
            assert k * l * count <= size * root_pair
        assert any(k == l for k, l in pairs) or len(set(weights)) == n
    return size, len(ends), sum(k == l for _, _, k, l in ends)


def race_probability(arrival, rates):
    """Probability of this complete increasing exponential-clock order."""
    remaining = sum(rates)
    probability = Fraction(1)
    for i in arrival:
        probability *= Fraction(rates[i], remaining)
        remaining -= rates[i]
    return probability


def exact_red_probabilities(arrival, rates, common):
    """Joint law of the given arrival order and each exact subset of red labels."""
    n = len(rates)
    probabilities = []
    for mask in range(1 << n):
        # Red subdensity is rate_i/3 * exp(-common*t). To require that all
        # labels in mask are red, replace their laws by Exp(common), then
        # multiply by their marginal red probabilities.
        adjusted = list(rates)
        coefficient = Fraction(1)
        for i, rate in enumerate(rates):
            if mask & (1 << i):
                adjusted[i] = common
                coefficient *= Fraction(rate, 3 * common)
        probabilities.append(coefficient * race_probability(arrival, adjusted))
    # Invert the subset sums to impose "exactly mask".
    for i in range(n):
        bit = 1 << i
        for mask in range(1 << n):
            if not mask & bit:
                probabilities[mask] -= probabilities[mask | bit]
    assert all(p > 0 for p in probabilities)
    assert sum(probabilities) == race_probability(arrival, rates)
    return probabilities


def path_data(fixed):
    """Path lengths indexed by their terminal red labels, and red-free cycles."""
    n = len(fixed)
    red = [i for i, target in enumerate(fixed) if target == -1]
    endpoint = {}
    weights = {}
    visited = set()
    starts = set(range(n)).difference(fixed)
    for start in starts:
        length = 0
        i = start
        while True:
            assert i not in visited
            visited.add(i)
            length += 1
            if fixed[i] == -1:
                break
            i = fixed[i]
        endpoint[start] = i
        weights[i] = length
    assert set(weights) == set(red)

    free_lengths = []
    for start in range(n):
        if start in visited:
            continue
        i, length = start, 0
        while i not in visited:
            visited.add(i)
            length += 1
            i = fixed[i]
        assert i == start
        free_lengths.append(length)
    assert sum(weights.values()) + sum(free_lengths) == n
    return red, endpoint, weights, free_lengths


def check_luce_paths(rates):
    """Integrate clocks and markings, and test the conditional uniform order."""
    n = len(rates)
    common = max(rates)
    marginals = Counter()
    groups = defaultdict(dict)
    red_free_order_changes = 0
    for arrival in itertools.permutations(range(n)):
        image = [0] * n
        for rank, source in enumerate(arrival):
            image[source] = n - rank - 1  # terminal rank, largest clock first
        original = sorted(map(len, cycles(image)))
        probabilities = exact_red_probabilities(arrival, rates, common)
        for mask, probability in enumerate(probabilities):
            marginals[mask] += probability
            fixed = tuple(-1 if mask & (1 << i) else target
                          for i, target in enumerate(image))
            red, endpoint, weights, free = path_data(fixed)
            red_index = {source: j for j, source in enumerate(red)}
            core = tuple(red_index[endpoint[image[i]]] for i in red)
            masses = [sum(weights[red[j]] for j in c) for c in cycles(core)]
            assert sorted(free + masses) == original
            assert math.lcm(*original) == math.lcm(math.lcm(*free), math.lcm(*masses))
            if red and math.lcm(*original) != math.lcm(*masses):
                red_free_order_changes += 1
            # Group by the unmarked edges alone. All matching completions must
            # have equal probability even after integrating over clock values.
            assert core not in groups[fixed]
            groups[fixed][core] = probability

    assert sum(marginals.values()) == 1
    for mask, probability in marginals.items():
        expected = Fraction(1)
        for i, rate in enumerate(rates):
            red_chance = Fraction(rate, 3 * common)
            expected *= red_chance if mask & (1 << i) else 1 - red_chance
        assert probability == expected
    for fixed, completions in groups.items():
        assert len(completions) == math.factorial(fixed.count(-1))
        assert len(set(completions.values())) == 1
    assert red_free_order_changes > 0
    return len(groups), red_free_order_changes


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="also write the report to this file")
    args = parser.parse_args()
    lines = ["Exact weighted permutation and Luce path checks", "", "Weighted cycle bounds"]
    examples = [(3,), (2, 2), (1, 2, 7), (5, 5, 5, 5), (1, 2, 3, 1, 2),
                (1, 8, 1, 8, 1, 8), (1, 1, 1, 1, 1, 1, 22)]
    for weights in examples:
        size, joint, equal = check_weighted_cycles(weights)
        lines.append(f"{weights}: {size} permutations, {joint} joint size/mass cases "
                     f"({equal} with equal masses)")
    lines.extend(["", "Exact red-thinned Luce races"])
    for rates in [(1, 2, 3, 4), (1, 4, 9, 16, 25)]:
        groups, changes = check_luce_paths(rates)
        lines.append(f"{rates}: {groups} partial graphs with uniform completions; "
                     f"{changes} marked examples where a red-free cycle changes the order")
    lines.extend(["", "All finite identities passed."])
    report = "\n".join(lines) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(report, encoding="utf-8")
    print(report, end="")


if __name__ == "__main__":
    main()
