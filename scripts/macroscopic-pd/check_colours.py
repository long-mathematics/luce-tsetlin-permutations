"""Independent exact checks of weighted prefix rounding and two-colour target charging."""

from collections import defaultdict
from fractions import Fraction as Q
from functools import cache
from itertools import combinations, permutations, product
from math import comb, factorial, prod


def prefix_check(weights):
    n, total = len(weights), sum(weights)
    subsets, roots, overshoots = defaultdict(Q), defaultdict(Q), defaultdict(Q)
    for order in permutations(range(n)):
        for k in range(1, n + 1):
            b = frozenset(order[:k])
            last = order[k - 1]
            probability = Q(weights[last], total * factorial(n))
            subsets[b] += probability
            roots[b, last] += probability
            overshoots[b] += probability * Q(weights[last], 2)
    for b, mass in subsets.items():
        k, wb = len(b), sum(weights[i] for i in b)
        assert mass == Q(wb, total * k * comb(n, k))
        for i in b:
            assert roots[b, i] == mass * Q(weights[i], wb)
        assert overshoots[b] == mass * Q(sum(weights[i]**2 for i in b), 2 * wb)

    @cache
    def total_rounding(items):
        if not items:
            return Q(0)
        budget = sum(weights[i] for i in items)
        answer = Q(0)
        for k in range(1, len(items) + 1):
            for b in combinations(items, k):
                wb = sum(weights[i] for i in b)
                probability = Q(wb, budget * k * comb(len(items), k))
                rest = tuple(i for i in items if i not in b)
                answer += probability * (Q(sum(weights[i]**2 for i in b), 2 * wb)
                                         + total_rounding(rest))
        return answer

    by_cycles = sum(Q(sum(weights[i]**2 for i in b), 2*sum(weights[i] for i in b))
                    / (len(b) * comb(n, len(b))) for b in subsets)
    assert total_rounding(tuple(range(n))) == by_cycles
    harmonic = sum(Q(1, k) for k in range(1, n + 1))
    assert by_cycles <= harmonic * Q(sum(w*w for w in weights), 2*n)
    return by_cycles


def path_data(sigma, eligible, red):
    targets = {sigma[i] for i in eligible}
    paths = []
    for source in red:
        v = sigma[source]
        path = {v}
        while v not in red:
            v = sigma[v]
            assert v not in path
            path.add(v)
        paths.append(path)
    sizes = [len(p & targets) for p in paths]
    assert all(w >= 1 for w in sizes)
    return len(targets) - sum(sizes), sum(w*w for w in sizes)


def blue_cycle(sigma, start, red):
    v = start
    while v not in red:
        v = sigma[v]
        if v == start:
            return True
    return False


def safe_arc(sigma, start, end, red):
    # The edge entering start is excluded. That entering end is included.
    v = start
    while v not in red:
        v = sigma[v]
        if v == end:
            return True
        if v == start:
            break
    return False


def two_clock_checks(rates, a, b):
    n = len(rates)
    eligible = tuple(i for i, r in enumerate(rates) if a <= r <= b)
    m, u = len(eligible), Q(a, b)
    mass = dust = squared = weighted_dust = weighted_pairs = Q(0)
    expected_union = sum(Q(rates[i], b) for i in eligible)
    saw_changed_target_set = saw_red_start_pair = False
    for order in permutations(range(n)):
        sigma = tuple(order.index(i) for i in range(n))
        saw_changed_target_set |= {sigma[i] for i in eligible} != set(eligible)

        @cache
        def density(union, tilted):
            # Red or blue has density r_i exp(-b t)/2. Unmarked eligible
            # has density r_i[exp(-r_i t)-exp(-b t)]. Integrate each
            # expanded exponential monomial over ordered physical clocks.
            unmarked = set(eligible) - union
            value = Q(0)
            for flags in product((False, True), repeat=len(unmarked)):
                extra = {i for i, yes in zip(sorted(unmarked), flags) if yes}
                exponents = [b if i in (union | extra) else r for i, r in enumerate(rates)]
                for i in tilted:
                    assert i in union
                    exponents[i] -= b - a
                remaining = sum(exponents)
                term = Q((-1)**len(extra) * prod(rates), 2**len(union))
                for i in order:
                    term /= remaining
                    remaining -= exponents[i]
                value += term
            return value

        local_dust = local_sq = local_one_bound = local_two_bound = Q(0)
        for colours in product(range(3), repeat=m):
            red = frozenset(i for i, c in zip(eligible, colours) if c == 1)
            blue = frozenset(i for i, c in zip(eligible, colours) if c == 2)
            union = red | blue
            prob = density(union, frozenset())
            assert prob >= 0
            h, s2 = path_data(sigma, eligible, red)
            mass += prob
            dust += prob * h
            squared += prob * s2
            local_dust += prob * h
            local_sq += prob * (s2 - (m - h))
            for i in blue:
                if blue_cycle(sigma, sigma[i], red):
                    local_one_bound += 2 * density(union, frozenset((i,)))
            for i, j in permutations(blue, 2):
                arcs = (int(safe_arc(sigma, sigma[i], sigma[j], red))
                        + int(safe_arc(sigma, sigma[j], sigma[i], red)))
                if arcs:
                    local_two_bound += 4 * arcs * density(union, frozenset((i,j)))
            if red and s2 > m-h and prob:
                # In a red path containing at least two eligible targets
                # the first target has a red incoming edge.
                saw_red_start_pair = True
        # Neither conversion relies on exchangeability of the native order.
        assert local_dust <= local_one_bound
        assert local_sq <= local_two_bound
        weighted_dust += local_one_bound
        weighted_pairs += local_two_bound
    assert mass == 1
    assert saw_changed_target_set and saw_red_start_pair
    assert dust <= weighted_dust <= 2/u
    assert squared <= m + weighted_pairs <= m + 4*expected_union/u**2
    return dust, squared


def union_arc_checks(m):
    # Fair colours are placed on incoming marked edges at their target.
    one = two = Q(0)
    for pi in permutations(range(m)):
        pred = [pi.index(i) for i in range(m)]
        for c in product((False, True), repeat=m):
            blue_targets = {i for i,v in enumerate(c) if v}
            red_sources = {pred[i] for i in range(m) if i not in blue_targets}
            one += int(blue_cycle(pi, 0, red_sources))
            two += int(0 in blue_targets and 1 in blue_targets
                       and safe_arc(pi, 0, 1, red_sources))
    one /= factorial(m) * 2**m
    two /= factorial(m) * 2**m
    assert one == sum(Q(1, 2**k) for k in range(1, m+1)) / m
    assert two == sum(Q(m-k, m*(m-1)*2**(k+1)) for k in range(1,m))
    return one, two


if __name__ == '__main__':
    for w in [(1,), (1,1,1,1), (1,2,7,3), (5,2,2,1,9)]:
        print('prefix', w, 'exact accumulated overshoot', prefix_check(w))
    for m in range(2, 7):
        print('union arcs',m,*union_arc_checks(m))
    for rates, a, b in [((1,2,3,8),2,3), ((5,1,3,2),1,3), ((2,5,4,8),2,5)]:
        print('native race',rates,(a,b), 'exact E H, E S2',*two_clock_checks(rates,a,b))
