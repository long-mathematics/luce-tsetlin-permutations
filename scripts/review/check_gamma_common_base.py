"""Finite checks for the Gamma/common-base cycle manuscript."""
from fractions import Fraction as Q
from functools import cache
from itertools import combinations, product
from math import exp, factorial, gamma

import numpy as np
from scipy.integrate import quad
from scipy.special import gammaincc


def multiply(left, right):
    result = [Q(0)] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] += a * b
    return result


def integral(coefficients, rate):
    """Laplace integral of a polynomial, for an exactly rational rate."""
    return sum(c * Q(factorial(k), rate ** (k + 1))
               for k, c in enumerate(coefficients))


def phase_rank(shapes, rates, label):
    """Descending rank by an independent first-step Poisson race recurrence."""
    n = len(shapes)

    @cache
    def visit(remaining):
        active = [j for j in range(n) if remaining[j]]
        total = sum(rates[j] for j in active)
        ranks = [Q(0)] * n
        for j in active:
            chance = Q(rates[j], total)
            if j == label and remaining[j] == 1:
                ranks[len(active) - 1] += chance
            else:
                after = list(remaining)
                after[j] -= 1
                for k, p in enumerate(visit(tuple(after))):
                    ranks[k] += chance * p
        return tuple(ranks)

    return visit(shapes)


def integrated_rank(shapes, rates, label):
    """Rank PGF given the clock, integrated termwise across survival subsets."""
    n = len(shapes)
    others = tuple(j for j in range(n) if j != label)
    density = [Q(0)] * (shapes[label] - 1)
    density.append(Q(rates[label] ** shapes[label], factorial(shapes[label] - 1)))
    result = [Q(0)] * n
    # Expand the factors 1+(z-1)Q_j(t) of the descending rank-minus-one PGF.
    for size in range(n):
        for selected in combinations(others, size):
            polynomial = density
            rate = rates[label]
            for j in selected:
                survival = [Q(rates[j] ** k, factorial(k)) for k in range(shapes[j])]
                polynomial = multiply(polynomial, survival)
                rate += rates[j]
            coefficient = integral(polynomial, rate)
            basis = [Q(1)]
            for _ in selected:
                basis = multiply(basis, [-1, 1])
            for k, value in enumerate(basis):
                result[k] += coefficient * value
    return tuple(result)


def finite_checks():
    rates = (1, 2, 3, 5)
    rank_cases = 0
    for shapes in ((1, 1, 1, 1), (2, 2, 2, 2), (3, 3, 3, 3), (1, 3, 2, 1)):
        for i in range(len(rates)):
            law = integrated_rank(shapes, rates, i)
            assert law == phase_rank(shapes, rates, i)
            assert min(law) >= 0 and sum(law) == 1
            rank_cases += len(law)

    # h(t)=1+3t+2t^2, with shape/rate mixture weights computed before marking.
    base = (1, 3, 2)
    a, b = 1, 5
    marked = []
    for x in rates:
        weights = [Q(c * factorial(k), x ** (k + 1)) / integral(base, x)
                   for k, c in enumerate(base)]
        by_shape = [w * Q(x, b) ** (k + 1) for k, w in enumerate(weights)]
        p_row = sum(by_shape)
        assert p_row == integral(base, b) / integral(base, x)
        marked.append([w / p_row for w in by_shape])
    assert all(w == marked[0] for w in marked)
    p = integral(base, b) / integral(base, a)
    moments = [Q(b, a) ** (k + 1) for k in range(len(base))]
    assert sum(w * v for w, v in zip(marked[0], moments)) == 1 / p
    pair = sum(marked[0][j] * marked[1][k] * moments[j] * moments[k]
               for j, k in product(range(len(base)), repeat=2))
    assert pair == 1 / p ** 2
    assert b - 2 * (b - a) < 0  # The same-clock squared witness diverges.
    print(f"{rank_cases} exact rank probabilities agree; mixed-base overlap {p}.")


def finite_endpoint(n, i, k, shape, power):
    """Integrate the finite conditional Poisson-binomial mass in terminal coordinates."""
    indices = np.delete(np.arange(1, n + 1, dtype=float), i - 1)
    scaled_rates = (indices / i) ** power

    def integrand(y):
        survival = gammaincc(shape, y * scaled_rates)
        coeff = np.zeros(k)
        coeff[0] = 1
        for q in survival:
            coeff[1:] = (1 - q) * coeff[1:] + q * coeff[:-1]
            coeff[0] *= 1 - q
        return y ** (shape - 1) * exp(-y) / gamma(shape) * coeff[-1]

    saddle = (gamma(shape + 1 / power) / gamma(shape) * i / k) ** power
    # Splitting about the limiting saddle keeps narrow finite peaks visible.
    left, e1 = quad(integrand, 0, saddle, epsabs=1e-10)
    right, e2 = quad(integrand, saddle, np.inf, epsabs=1e-10)
    assert i * (e1 + e2) < 1e-5
    limit = power * saddle ** shape * exp(-saddle) / gamma(shape) * i / k
    return i * (left + right), limit


def main():
    finite_checks()
    for shape, power, k in ((0.7, 1.0, 32), (2.0, 1.0, 32), (1.5, 1.5, 48)):
        actual, limit = finite_endpoint(512, 32, k, shape, power)
        print(f"shape={shape:g} power={power:g} k/i={k/32:g}: "
              f"finite i*P={actual:.7f}, limit={limit:.7f}")
        assert abs(actual - limit) < 0.03 * limit


if __name__ == "__main__":
    main()
