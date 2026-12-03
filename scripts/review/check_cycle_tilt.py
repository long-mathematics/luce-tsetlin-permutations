"""Exact finite corroboration for cycle tilts and sampled Ewens partitions.

Permutation enumeration is compared with an independent Chinese restaurant
recursion and the Ewens partition formula. Artificial mixtures of reveals test
the change of measure before completion; they are not simulations of a clock
model. These checks do not prove the asymptotic theorem or its moment inputs.
"""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import cache
from itertools import combinations, permutations, product
import json
from math import comb, factorial, prod


PARAMETERS = (Q(1, 3), Q(1, 2), Q(1), Q(3, 2))


def cycle_labels(permutation):
    """Find components by following the actual directed permutation edges."""
    labels = [-1] * len(permutation)
    count = 0
    for start in range(len(permutation)):
        if labels[start] >= 0:
            continue
        vertex = start
        while labels[vertex] < 0:
            labels[vertex] = count
            vertex = permutation[vertex]
        count += 1
    return tuple(labels), count


def signature(labels):
    """Canonical restricted-growth encoding of a labelled set partition."""
    names = {}
    return tuple(names.setdefault(label, len(names)) for label in labels)


def rising(q, n):
    return prod((q + j for j in range(n)), start=Q(1))


@cache
def restaurant(q, r):
    """Chinese restaurant recursion, independent of permutation enumeration."""
    law = {(): Q(1)}
    for i in range(r):
        after = defaultdict(Q)
        for partition, chance in law.items():
            sizes = Counter(partition)
            for block, size in sizes.items():
                after[partition + (block,)] += chance * size / (q + i)
            after[partition + (len(sizes),)] += chance * q / (q + i)
        law = dict(after)
    assert sum(law.values()) == 1
    for partition, chance in law.items():
        sizes = Counter(partition).values()
        eppf = q ** len(sizes) * prod(factorial(k - 1) for k in sizes)
        assert chance == eppf / rising(q, r)
    return law


@cache
def permutation_data(n):
    return tuple((p, *cycle_labels(p)) for p in permutations(range(n)))


def total_variation(left, right):
    return sum(abs(left.get(k, 0) - right.get(k, 0))
               for k in left.keys() | right.keys()) / 2


def check_projectivity():
    normalizers = restrictions = comparisons = 0
    for n in range(7):
        data = permutation_data(n)
        cycle_counts = Counter(count for _, _, count in data)
        for q in PARAMETERS:
            enumerated = sum(multiplicity * q ** k
                             for k, multiplicity in cycle_counts.items())
            assert enumerated == rising(q, n)
            normalizers += 1
        # Every subset, including empty/nonconsecutive subsets, is inspected.
        for r in range(n + 1):
            for selected in combinations(range(n), r):
                counts = Counter((k, signature(labels[i] for i in selected))
                                 for _, labels, k in data)
                for q in PARAMETERS:
                    law = defaultdict(Q)
                    for (k, partition), multiplicity in counts.items():
                        law[partition] += multiplicity * q ** k / rising(q, n)
                    assert dict(law) == restaurant(q, r), (n, q, selected)
                    comparisons += len(law)
                    restrictions += 1
    return {"permutations": sum(factorial(n) for n in range(7)),
            "normalizer_checks": normalizers,
            "restricted_partition_laws": restrictions,
            "partition_probability_checks": comparisons}


def expand_paths(path_lengths, closed_lengths, tau):
    """Expand paths and add their final edges according to tau."""
    n = sum(path_lengths) + sum(closed_lengths)
    edges = [-1] * n
    path_of = [-1] * n
    paths = []
    offset = 0
    for path_id, length in enumerate(path_lengths):
        vertices = tuple(range(offset, offset + length))
        paths.append(vertices)
        for vertex in vertices:
            path_of[vertex] = path_id
        for left, right in zip(vertices, vertices[1:]):
            edges[left] = right
        offset += length
    for i, vertices in enumerate(paths):
        edges[vertices[-1]] = paths[tau[i]][0]
    for length in closed_lengths:
        vertices = tuple(range(offset, offset + length))
        for left, right in zip(vertices, vertices[1:] + vertices[:1]):
            edges[left] = right
        offset += length
    assert sorted(edges) == list(range(n))
    return tuple(edges), tuple(path_of)


@cache
def fiber_counts(path_lengths, closed_lengths, r, replace):
    """Integer counts by completion cycle count and physical sample partition."""
    n = sum(path_lengths) + sum(closed_lengths)
    samples = tuple(product(range(n), repeat=r) if replace
                    else permutations(range(n), r))
    _, path_of = expand_paths(path_lengths, closed_lengths,
                             tuple(range(len(path_lengths))))
    good = {sample: (all(path_of[v] >= 0 for v in sample)
                     and len({path_of[v] for v in sample}) == r)
            for sample in samples}
    counts, good_counts = Counter(), Counter()
    identities = 0
    for tau, _, k in permutation_data(len(path_lengths)):
        physical, _ = expand_paths(path_lengths, closed_lengths, tau)
        labels, physical_k = cycle_labels(physical)
        assert physical_k == len(closed_lengths) + k
        identities += 1
        for sample in samples:
            key = (k, signature(labels[v] for v in sample))
            counts[key] += 1
            if good[sample]:
                good_counts[key] += 1
    bad = 1 - Q(sum(good.values()), len(samples))
    return counts, good_counts, bad, len(samples), identities


def evaluate_counts(counts, q, number_paths, sample_count):
    law = defaultdict(Q)
    denominator = rising(q, number_paths) * sample_count
    for (k, partition), multiplicity in counts.items():
        law[partition] += multiplicity * q ** k / denominator
    return dict(law)


def check_physical_samples():
    # Include N=0, one path, nonuniform lengths, closed cycles and all singleton
    # paths. A sixth-path case is also used by the reveal mixture below.
    profiles = (((), (1, 2, 3)), ((1,), ()), ((2,), (1,)),
                ((1, 2, 4), ()), ((1, 3, 2), (2, 1)),
                ((1, 1, 1, 1), (1,)), ((1, 1, 4, 2), (3,)),
                ((1, 2, 3, 1, 2), (1,)),
                ((1,) * 6, ()), ((1, 3), (2,)), ((2, 2, 1), (1,)))
    law_checks = identity_checks = 0
    maximum_tv = Q(0)
    for paths, closed in profiles:
        n = sum(paths) + sum(closed)
        for r in range(1, min(n, 3) + 1):
            data = {replace: fiber_counts(paths, closed, r, replace)
                    for replace in (False, True)}
            bad = data[False][2]
            closed_hit = Q(r * sum(closed), n)
            path_collision = (Q(comb(r, 2) * sum(w * (w - 1) for w in paths),
                                n * (n - 1)) if n > 1 else Q(0))
            assert bad <= closed_hit + path_collision
            repeated_label = 1 - Q(prod(range(n - r + 1, n + 1)), n ** r)
            assert repeated_label <= Q(comb(r, 2), n)
            assert data[True][2] <= bad + repeated_label
            for q in PARAMETERS:
                target = restaurant(q, r)
                laws = {}
                for replace, (counts, good_counts, failure, size, _) in data.items():
                    law = evaluate_counts(counts, q, len(paths), size)
                    good_law = evaluate_counts(good_counts, q, len(paths), size)
                    assert sum(law.values()) == 1
                    for partition in target.keys() | good_law.keys():
                        assert good_law.get(partition, 0) == (
                            1 - failure) * target.get(partition, 0)
                    tv = total_variation(law, target)
                    assert tv <= failure
                    maximum_tv = max(maximum_tv, tv)
                    laws[replace] = law
                    law_checks += 1
                assert total_variation(laws[True], laws[False]) <= repeated_label
                assert total_variation(laws[True], target) <= bad + Q(comb(r, 2), n)
            identity_checks += sum(row[4] for row in data.values())
    return {"path_and_closed_cycle_profiles": len(profiles),
            "physical_partition_laws": law_checks,
            "expanded_permutation_cycle_identities": identity_checks,
            "largest_total_variation_in_examples": str(maximum_tv)}


def check_reveal_mixtures():
    # Every reveal has six physical vertices, but different path/closed counts.
    reveals = ((Q(1, 2), (1,) * 6, ()),
               (Q(1, 6), (1, 3), (2,)),
               (Q(1, 4), (), (1, 2, 3)),
               (Q(1, 12), (2, 2, 1), (1,)))
    assert sum(weight for weight, _, _ in reveals) == 1
    tests = 0
    for q in PARAMETERS:
        averaged = []
        direct = []
        second = Q(0)
        for weight, paths, closed in reveals:
            npaths, c = len(paths), len(closed)
            averaged.append(weight * q ** c * rising(q, npaths) / factorial(npaths))
            row = sum(q ** cycle_labels(expand_paths(paths, closed, tau)[0])[1]
                      for tau, _, _ in permutation_data(npaths))
            direct.append(weight * row / factorial(npaths))
            second += weight * q ** (2 * c) * rising(q * q, npaths) / factorial(npaths)
        assert averaged == direct
        normalizer = sum(direct)
        if q <= 1:
            assert normalizer >= rising(q, 6) / factorial(6) * sum(
                weight * q ** len(closed) for weight, _, closed in reveals)
        tilted_reveal = [mass / normalizer for mass in direct]
        assert sum(tilted_reveal) == 1
        full_l2 = second / normalizer ** 2
        direct_l2 = sum(
            weight / factorial(len(paths)) * sum(
                (q ** cycle_labels(expand_paths(paths, closed, tau)[0])[1]
                 / normalizer) ** 2
                for tau, _, _ in permutation_data(len(paths)))
            for weight, paths, closed in reveals)
        assert full_l2 == direct_l2
        reveal_l2 = sum(prob ** 2 / base[0]
                        for prob, base in zip(tilted_reveal, reveals))
        assert reveal_l2 <= full_l2
        for r in (1, 2, 3):
            law = defaultdict(Q)
            tilted_failure = Q(0)
            for chance, (_, paths, closed) in zip(tilted_reveal, reveals):
                counts, _, failure, size, _ = fiber_counts(paths, closed, r, False)
                for partition, value in evaluate_counts(counts, q, len(paths), size).items():
                    law[partition] += chance * value
                tilted_failure += chance * failure
            assert total_variation(dict(law), restaurant(q, r)) <= tilted_failure
            tests += 1
    return {"mixture_reveals": len(reveals), "tilted_mixture_partition_laws": tests,
            "normalizer_and_second_moment_checks": len(PARAMETERS)}


if __name__ == "__main__":
    result = {"parameters": [str(q) for q in PARAMETERS],
              "projectivity": check_projectivity(),
              "physical_samples": check_physical_samples(),
              "reveal_mixtures": check_reveal_mixtures(),
              "all_assertions_passed": True,
              "scope": "Exact finite corroboration, not an asymptotic or formal proof."}
    print(json.dumps(result, indent=2))
