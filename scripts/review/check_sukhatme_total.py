#!/usr/bin/env python3
"""Offline finite checks for ordinary Sukhatme cycle counts. Requires NumPy and SciPy."""
import argparse
import itertools
import math
from fractions import Fraction
from pathlib import Path

import numpy as np
import scipy
from scipy.integrate import quad
from scipy.special import gamma, k0


def cycles(perm):
    """Map every vertex of a permutation to the index of its cycle."""
    component = [-1] * len(perm)
    count = 0
    for i in range(len(perm)):
        if component[i] < 0:
            j = i
            while component[j] < 0:
                component[j] = count
                j = perm[j]
            count += 1
    return component, count


def path_checks():
    cases = enumerated = 0
    for n in range(1, 9):
        pairs = [(f, s) for f in range(n) for s in range(1, min(3, n-f)+1)]
        successes = dict.fromkeys(pairs, 0)
        for perm in itertools.permutations(range(n)):
            group, _ = cycles(perm)
            enumerated += 1
            for f, s in pairs:
                selected = set(group[f:f+s])
                if len(selected) == s and selected.isdisjoint(group[:f]):
                    successes[f, s] += 1
        for (f, s), count in successes.items():
            assert Fraction(count, math.factorial(n)) == Fraction(math.factorial(f), math.factorial(f+s))
            cases += 1
    return f"Contraction: all {enumerated:,} permutations for N=1,...,8; {cases} choices of (N,F,s), s=1,...,3. Every distinct-cycle/avoidance probability agreed exactly with F!/(F+s)!."


def race_orders(rates):
    """PL probabilities; returned order is in INCREASING e^(-X), i.e. terminal rank."""
    result = []
    for order in itertools.permutations(range(len(rates))):
        mass, remaining = Fraction(1), sum(rates)
        for j in order:
            mass *= Fraction(rates[j], remaining)
            remaining -= rates[j]
        result.append((order[::-1], mass))
    assert sum(prob for _, prob in result) == 1
    return result


def gap_polynomial(rates):
    """Exact ordered beta-density integral on l<u1<...<um<r, as powers of r."""
    poly = {0: Fraction(1)}
    for rate in rates:
        after = {}
        for degree, coefficient in poly.items():
            term = coefficient * Fraction(rate, degree+rate)
            after[degree+rate] = after.get(degree+rate, 0) + term
            after[0] = after.get(0, 0) - term
        poly = after
    # Each pair means c * (left endpoint)^(sum(rates)-d) * (right endpoint)^d.
    return [(sum(rates)-degree, degree, c) for degree, c in poly.items() if c]


def simplex_integral(rates, ranks):
    """Integrate inserted clocks on the actual shared gaps, then integrate the background."""
    background = [i for i in range(len(rates)) if i not in ranks.values()]
    gaps = [[]]
    for pos in range(len(rates)):  # terminal ranks increase with U_i=e^(-X_i)
        if pos in ranks:
            gaps[-1].append(rates[ranks[pos]])
        else:
            gaps.append([])
    polys = [gap_polynomial(gap) for gap in gaps]
    total = Fraction()
    for selection in itertools.product(*polys):
        powers = [0] * (len(background)+2)
        coefficient = Fraction(1)
        for j, (left, right, c) in enumerate(selection):
            powers[j] += left
            powers[j+1] += right
            coefficient *= c
        if powers[0]:
            continue  # the lower endpoint is zero; the upper endpoint is one
        for order in itertools.permutations(background):
            # On 0<u_1<...<u_m<1 the integral of a monomial times
            # the beta(a_i,1) densities is a product of reciprocal prefix powers.
            prob, prefix = coefficient, 0
            for j, i in enumerate(order, 1):
                prefix += rates[i] + powers[j]
                prob *= Fraction(rates[i], prefix)
            total += prob
    return total


def insertion_checks():
    cases = consecutive = shared_three = 0
    for rates in [(1, 2, 3, 4, 5), (3, 1, 7, 4, 2)]:
        exact = race_orders(rates)
        for s in (2, 3):
            for labels in itertools.combinations(range(5), s):
                for target in itertools.permutations(range(5), s):
                    ranks = dict(zip(target, labels))
                    mass = sum(p for perm, p in exact if all(perm[b] == i for b, i in ranks.items()))
                    assert mass == simplex_integral(rates, ranks), (rates, ranks)
                    cases += 1
                    adjacent = [b+1 in ranks for b in ranks]
                    consecutive += any(adjacent)
                    shared_three += s == 3 and max(target)-min(target) == 2
    return f"Gap insertion: {cases:,} exact rational comparisons against full exponential-race enumeration for two rate vectors at n=5, prescribing 2 or 3 labeled ranks. {consecutive:,} contained adjacent targets; {shared_three:,} put 3 clocks in one gap. All agreed, including endpoints and overlapping source/target sets."


def coefficient(lines):
    # Logarithmic Fourier series on each shifted line, where |Gamma(1+shift+it)|<1.
    values = []
    for shift in (0.25, 0.5, 0.75):
        f = lambda t: -np.log(abs(1-gamma(1+shift+1j*t))) / math.pi
        value, error = quad(f, 0., 36., epsabs=2e-13, epsrel=2e-13)
        values.append(value)
        lines.append(f"Fourier integral at real tilt {shift:.2f}, Im cutoff 36: B={value:.13f}; quadrature error estimate {error:.1e}.")
    assert np.ptp(values) < 4e-12
    b = values[1]
    # Independent real-space convolution of exp(3x/2-e^x), no characteristic function.
    rho = math.sqrt(math.pi)/2
    terms = 220
    for halfwidth, resolution in ((72, 24), (96, 32)):
        x = np.arange(-halfwidth*resolution, halfwidth*resolution+1) / resolution
        v = np.exp(1.5*x-np.exp(x))
        kernel = v[abs(x) <= 35] / resolution
        vals = []
        for r in range(1, terms+1):
            vals.append(v[len(x)//2] / r)
            if r < terms:
                v = np.convolve(v, kernel, mode="same")
        assert abs(vals[0] - math.exp(-1)) < 2e-14 and abs(vals[1]-k0(2)) < 2e-13
        partial = np.cumsum(vals)
        assert abs(partial[-1]-b) < 4e-12
        lines.append(f"Positive real-space convolution, |x|<={halfwidth}, dx=1/{resolution}, step kernel |x|<=35: S_5={partial[4]:.12f}, S_20={partial[19]:.12f}, S_80={partial[79]:.12f}, S_{terms}={partial[-1]:.13f}.")
    tail = (1.5/math.e)**1.5 * rho**terms / ((terms+1)*(1-rho))
    lines.append(f"Analytic checks: b_1=e^(-1)={math.exp(-1):.12f}, b_2=K_0(2)={k0(2):.12f}; the exact untilted series tail beyond r={terms} is at most {tail:.3e} by the positive tilt. Quadrature and grid errors above are numerical, not interval enclosures.")
    return b


def simulation(lines, b, sizes, reps, seed):
    rng = np.random.Generator(np.random.PCG64(seed))
    lines.extend(["",f"Descriptive Monte Carlo only. PCG64 seed {seed}, {reps} independent permutations per n. Rank is counted from the largest exponential clock; inversion preserves cycle count.", "n      mean      mean_SE    sample_var    var_SE   mean/log(n)   var/log(n)"])
    for n in sizes:
        rates = np.arange(1, n+1)
        counts = []
        for _ in range(reps):
            # argsort is the inverse terminal permutation; tolist speeds up pointer traversal.
            p = np.argsort(-rng.exponential(size=n)/rates).tolist()
            counts.append(cycles(p)[1])
        mean, var = np.mean(counts), np.var(counts, ddof=1)
        var_se = np.std((np.asarray(counts)-mean)**2, ddof=1) / math.sqrt(reps)
        lines.append(f"{n:6d} {mean:9.4f} {math.sqrt(var/reps):10.4f} {var:12.4f} {var_se:9.4f} {mean/math.log(n):13.5f} {var/math.log(n):12.5f}")
    lines.append(f"Predicted limiting mean/log(n) and variance/log(n) are 1+B = {1+b:.10f}. Finite-n deviations and Monte Carlo noise preclude a proof or a rate estimate.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--reps", type=int, default=400, help="Replicates per size, or zero to skip Monte Carlo")
    parser.add_argument("--seed", type=int, default=20261201)
    args = parser.parse_args()
    if args.reps == 1 or args.reps < 0:
        parser.error("--reps must be zero or greater than one")
    lines = [f"Run from the repository root: python scripts/review/check_sukhatme_total.py --reps {args.reps} --seed {args.seed}",
             f"NumPy {np.__version__}, SciPy {scipy.__version__}. Approximate Monte Carlo standard errors use the replicates.",
             "", path_checks(), insertion_checks(), ""]
    b = coefficient(lines)
    if args.reps:
        simulation(lines, b, (1000, 10000, 100000), args.reps, args.seed)
    report = "\n".join(lines)+"\n"
    print(report, end="")
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(report)


if __name__ == "__main__":
    main()
