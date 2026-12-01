#!/usr/bin/env python3
"""Numerical checks of the ordinary Sukhatme LIS geodesic. Requires NumPy and SciPy."""

from bisect import bisect_left
from fractions import Fraction
from itertools import permutations

import argparse
import json
import math
from pathlib import Path

import numpy as np
from scipy.integrate import quad, solve_ivp


def require(condition, message):
    if not condition:
        raise ValueError(message)


def slope_solution(epsilon):
    """Follow the stable graph z(v) backwards using v as the independent variable."""
    def slope(v, z):
        return z * (v + z - 3) / (z - v)

    sol = solve_ivp(slope, (1.5 - epsilon, 0), [1.5 + epsilon / 2],
                    method="DOP853", rtol=2e-13, atol=1e-14, dense_output=True)
    require(sol.success, sol.message)
    v = np.linspace(0.01, 1.49, 101)
    step = 1e-4
    z = sol.sol(v)[0]
    derivative = (sol.sol(v + step)[0] - sol.sol(v - step)[0]) / (2 * step)
    residual = np.max(np.abs(derivative - slope(v, z)))
    require(residual < 1e-7, "stable graph finite-difference ODE check failed")
    require(np.all((1.5 < z) & (z < 3 - v) & (derivative < 0)),
            "stable branch left the trapping region")
    z_zero = float(sol.sol(0)[0])
    return z_zero, float(residual)


def time_and_clock_action(epsilon):
    """Integrate in backwards time, then quadrature in the original label coordinate."""
    v_end = 1.5 - epsilon
    z_end = 1.5 + epsilon / 2
    c_equilibrium = 1.5 * math.exp(-1.5)
    future_action = 4 * math.sqrt(c_equilibrium)

    def backwards(time, state):
        v, z, future = state
        return v - z, -z * (v + z - 3), 2 * math.sqrt(z * math.exp(-v)) - future / 2

    def initial_label(time, state):
        return state[0]

    initial_label.terminal = True
    initial_label.direction = -1
    sol = solve_ivp(backwards, (0, 50), (v_end, z_end, future_action),
                    method="DOP853", events=initial_label, rtol=2e-13,
                    atol=1e-14, dense_output=True)
    require(sol.success and len(sol.t_events[0]) == 1, "time orbit did not reach the left boundary")
    horizon = float(sol.t_events[0][0])
    _, z_zero, integrated_action = sol.sol(horizon)
    x_end = -math.expm1(-horizon)

    def clock_graph(x):
        u = 1 - x
        v, z, _ = sol.sol(horizon + np.log(u))
        return v / u, z / (u * u)

    # Raw-clock integrand uses t and dt/dx in physical x coordinates.
    def density(x):
        t, dt_dx = clock_graph(x)
        return 2 * math.sqrt((1 - x) * math.exp(-(1 - x) * t) * dt_dx)

    # Splitting at the dyadic abscissae resolves the narrow endpoint region.
    dyadic = [1 - 2.0 ** (-j) for j in range(1, 80) if 1 - 2.0 ** (-j) < x_end]
    bounds = [0, *dyadic, x_end]
    finite_action = sum(quad(density, lo, hi, epsabs=2e-12, epsrel=2e-12)[0]
                        for lo, hi in zip(bounds, bounds[1:]))
    tail = math.exp(-horizon / 2) * future_action
    clock_action = finite_action + tail
    grid = np.linspace(0, horizon, 151)
    v, z, _ = sol.sol(grid)
    require(np.all((v > -1e-9) & (z > 1.5) & (v + z < 3)),
            "backwards-time orbit left the trapping region")
    require(abs(clock_action - integrated_action) < 2e-9,
            "physical clock quadrature disagrees with the integrated control payoff")
    # Compare the actual density to its tangent product on and off the graph.
    labels = 1 - np.exp(-np.linspace(0, 0.95 * horizon, 51))
    clocks, slopes = clock_graph(labels)
    rates = 1 - labels
    diagonal_log_density = np.log(rates) - rates * clocks
    log_a = (diagonal_log_density + np.log(slopes)) / 2
    log_b = (diagonal_log_density - np.log(slopes)) / 2
    log_ratio = np.log(rates[:, None]) - rates[:, None] * clocks - log_a[:, None] - log_b
    require(np.max(log_ratio) < 1e-10, "clock density exceeded the separable upper bound")
    require(np.max(np.abs(np.diag(log_ratio))) < 1e-11, "envelope missed the maximizing curve")
    require(np.max(log_ratio[~np.eye(len(labels), dtype=bool)]) < 0,
            "off-curve density did not decrease for ordinary weights")
    # The backward value is twice the undiscounted remaining action.
    # Multiplying k by the squared remaining action time cancels d and the depth.
    sample_time = horizon * 0.2
    v_near_end, _, future = sol.sol(sample_time)
    scaled_potential = 0.5 * math.exp(v_near_end) * future ** 2
    require(abs(scaled_potential - 12) < 2e-3,
            "terminal quadratic penalty coefficient did not approach twelve")
    return {"z_at_zero_time_ode": float(z_zero), "truncated_log_time": horizon,
            "tangent_product_comparisons": int(log_ratio.size),
            "terminal_scaled_penalty": float(scaled_potential),
            "action_from_discounted_payoff_ode": float(integrated_action),
            "physical_clock_action_before_cutoff": finite_action,
            "equilibrium_tail_approximation": tail, "physical_action_with_tail": clock_action}


def check():
    results = []
    for epsilon in (1e-5, 1e-7):
        z_zero, residual = slope_solution(epsilon)
        speed = 2 * math.sqrt(z_zero)
        second = time_and_clock_action(epsilon)
        require(abs(second["z_at_zero_time_ode"] - z_zero) < 1e-9,
                "stable graph and time-integrated initial conditions disagree")
        require(abs(second["physical_action_with_tail"] - speed) < 2e-7,
                "calibration and raw-clock action disagree")
        require(3.07153 < speed < 3.07155, "speed outside independently recorded numerical range")
        results.append({"stable_endpoint_displacement": epsilon, "z_at_zero_graph_ode": z_zero,
                        "calibrated_speed": speed, "max_graph_derivative_residual": residual, **second})
    require(abs(results[0]["calibrated_speed"] - results[1]["calibrated_speed"]) < 1e-9,
            "speed not stable under terminal displacement refinement")
    return {"check": "ordinary Sukhatme LIS geodesic", "results": results,
            "scope": "Numerical consistency checks; no certified decimal precision or fluctuation-law test."}


def lis_length(word):
    """Patience sorting gives the length of the longest increasing subsequence."""
    tails = []
    for value in word:
        position = bisect_left(tails, value)
        if position == len(tails):
            tails.append(value)
        else:
            tails[position] = value
    return len(tails)


def check_split():
    """Exact threshold decomposition; weight an actual six-label exponential race."""
    tested = 0
    for n in range(2, 8):
        for ranks in permutations(range(n)):
            cut = n // 2
            split = max(
                lis_length(v for v in ranks[:cut] if v < threshold)
                + lis_length(v for v in ranks[cut:] if v >= threshold)
                for threshold in range(n + 1)
            )
            require(split == lis_length(ranks), "threshold decomposition failed")
            tested += 1
    rates = (1, 1, 1, 1, 1, 4)
    equal_probability = Fraction(0)
    total = Fraction(0)
    for order in permutations(range(len(rates))):
        prob = Fraction(1)
        left = sum(rates)
        ranks = [0] * len(rates)
        for rank, label in enumerate(order):
            prob *= Fraction(rates[label], left)
            left -= rates[label]
            ranks[label] = rank
        total += prob
        if lis_length(ranks) == lis_length(ranks[:-1]):
            equal_probability += prob
    require(total == 1 and equal_probability == Fraction(133, 144), "two-block race probability mismatch")
    return {"permutations_for_split_identity": tested, "six_label_first_block_equality": str(equal_probability)}


def check_three_block_curvature():
    """Compare the three-block shape Hessian against the two interface corrections."""
    rates = np.array([3.0, 1.7, 0.8])
    cuts = np.array([0.4, 1.3])
    shifts = np.array([0.7, -0.3])
    def masses(times):
        boundaries = np.r_[0, times, np.inf]
        return np.exp(-rates * boundaries[:-1]) - np.exp(-rates * boundaries[1:])

    mass = masses(cuts)
    left = rates[:-1] * np.exp(-rates[:-1] * cuts)
    right = rates[1:] * np.exp(-rates[1:] * cuts)
    ratios = np.r_[1, np.cumprod(left / right)]
    proportions = ratios ** 2 * mass
    proportions /= proportions.sum()
    w = np.sqrt(proportions[:-1] / mass[:-1]) * left
    require(np.allclose(w, np.sqrt(proportions[1:] / mass[1:]) * right),
            "chosen block proportions do not give stationary cuts")

    def shape(t):
        return 2 * np.sqrt(proportions * masses(t)).sum()

    step = 2e-4
    half_hessian = (shape(cuts + step * shifts) - 2 * shape(cuts)
                    + shape(cuts - step * shifts)) / (2 * step ** 2)
    times = np.sqrt(proportions * mass)
    y = w * shifts / 2
    quadratic_cost = np.sum(2 * np.diff(rates) * y ** 2 / w)
    landscape_parabolas = np.sum(np.diff(np.r_[0, y, 0]) ** 2 / times)
    residual = abs(half_hessian + landscape_parabolas - quadratic_cost)
    require(residual < 1e-7 and quadratic_cost < 0 and half_hessian < 0,
            "three-block curvature disagrees with landscape correction")
    return {"rates": rates.tolist(), "cut_times": cuts.tolist(),
            "two_interface_correction": float(quadratic_cost),
            "finite_difference_residual": float(residual)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="also write the JSON report here")
    args = parser.parse_args()
    results = check()
    results["two_block_exact_checks"] = check_split()
    results["three_block_curvature"] = check_three_block_curvature()
    report = json.dumps(results, indent=2, allow_nan=False) + "\n"
    print(report, end="")
    if args.output is not None:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(report, encoding="utf-8")


if __name__ == "__main__":
    main()
