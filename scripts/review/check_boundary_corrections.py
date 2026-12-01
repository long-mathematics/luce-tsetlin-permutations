#!/usr/bin/env python3
"""Exact finite checks and numerical counterexample limits; not proof verification."""
from fractions import Fraction as F
from itertools import permutations, combinations
from math import comb, exp, factorial, log1p, fsum
import json


def check_array(raw):
    n = len(raw)
    weights = [F(x, sum(raw)) for x in raw]
    cases = 0
    for k in range(1, n + 1):
        total_p = F(0)
        total_q = F(0)
        positive_tv = F(0)
        defect = F(0)
        for labels in permutations(range(n), k):
            p = q = F(1)
            mass = F(1)
            for i in labels:
                p *= weights[i] / mass
                q *= weights[i]
                mass -= weights[i]
            total_p += p
            total_q += q
            positive_tv += abs(p - q)
            defect = max(defect, 1 - q / p)
        assert total_p == 1
        tv = (positive_tv + 1 - total_q) / 2
        elementary = sum((product(weights[i] for i in labels)
                          for labels in combinations(range(n), k)), F(0))
        assert tv == 1 - factorial(k) * elementary
        prefix = F(0)
        complements = []
        prefixes = []
        for w in sorted(weights, reverse=True)[:k - 1]:
            prefix += w
            prefixes.append(prefix)
            complements.append(1 - prefix)
        assert defect == 1 - product(complements)
        if k >= 2:
            s, c = float(sum(prefixes)), float(prefixes[-1])
            assert 1 - exp(-s) <= float(defect) + 1e-14
            assert float(defect) <= 1 - exp(-s / (1 - c)) + 1e-14
            s2 = sum(w * w for w in weights)
            s3 = sum(w ** 3 for w in weights)
            lam = F(comb(k, 2)) * s2
            b = comb(k, 2) * ((2*k-3)*s2*s2 + 2*(k-2)*s3)
            bound = min(1, 1 / float(lam)) * float(b)
            assert abs(float(tv) - (1-exp(-float(lam)))) <= bound + 1e-14
        cases += 1
    return cases


def product(values):
    out = F(1)
    for value in values:
        out *= value
    return out


cases = sum(check_array(raw) for n in range(2, 7) for raw in
            ([1]*n, list(range(1, n+1)), [1 if i % 2 else 7 for i in range(n)]))
cases += check_array([49, 49, 2])
assert F(4949, 5000) > 1 - exp(-2.94)

# In the heavy-atom construction, no collision requires zero or one heavy draw.
# Background draws must be distinct; these two probabilities are computed exactly
# as products, evaluated stably in logarithms. The asymptotic argument is in TeX.
limits = []
for k in [10, 100, 1000, 10000]:
    population = k**3 - 1
    bg_k = fsum(log1p(-i/population) for i in range(k))
    bg_prev = fsum(log1p(-i/population) for i in range(k-1))
    no_collision = exp(k*log1p(-1/k) + bg_k)
    no_collision += exp((k-1)*log1p(-1/k) + bg_prev)
    lam = comb(k, 2) * (1/k**2 + (1-1/k)**2/population)
    limits.append(dict(k=k, collision_mean=lam, no_collision=no_collision))
assert abs(limits[-1]['no_collision'] - 2/exp(1)) < 1e-4
assert abs(limits[-1]['no_collision'] - exp(-0.5)) > 0.1
print(json.dumps(dict(status='passed', exact_array_window_cases=cases,
                     heavy_atom_limits=limits,
                     scope='Finite consistency checks only; not an asymptotic proof.'), indent=2))
