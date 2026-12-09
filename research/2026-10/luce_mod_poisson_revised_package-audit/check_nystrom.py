#!/usr/bin/env python3
"""Convergence check for f(x)=1+x and extraction rate 2.

Uses Gauss--Legendre Nystrom matrices, not a rigorous discretization error
bound. The rank-one identity is checked from two separately computed matrix
determinants. Small finite-mesh discrepancies are expected because quadrature
makes the row masses of K only approximately one. No Monte Carlo is used.
Requires NumPy and SciPy. Example:
  OPENBLAS_NUM_THREADS=1 python verification/check_nystrom.py
"""
from __future__ import annotations
import argparse
import math
import numpy as np
from scipy.optimize import brentq
from scipy.special import roots_legendre


def evaluate(order: int) -> tuple[float, float, float, float]:
    if order < 8:
        raise ValueError('Quadrature order must be at least 8.')
    x, weights = roots_legendre(order)
    x, weights = (x + 1.0) / 2.0, weights / 2.0
    rates = 1.0 + x

    def distribution(time: float) -> float:
        return float(np.dot(weights, -np.expm1(-rates * time)))

    times = np.array([
        brentq(lambda time: distribution(time) - y,
               0.0, 100.0, xtol=1e-13)
        for y in x
    ])
    decay = np.exp(-rates[:, None] * times[None, :])
    intensity = np.dot(weights * rates, decay)
    kernel = rates[:, None] * decay / intensity[None, :]
    matrix_k = kernel * weights[None, :]
    projection = np.ones((order, 1)) * weights[None, :]
    correction = (rates / 2.0)[:, None] * (
        2.0 * np.exp(-2.0 * times) / intensity * weights
    )[None, :]
    matrix_q = matrix_k - correction
    sign_a, log_a = np.linalg.slogdet(np.eye(order) - matrix_k + projection)
    sign_q, log_q = np.linalg.slogdet(np.eye(order) - matrix_q)
    if sign_a != 1 or sign_q != 1:
        raise ArithmeticError('Expected positive discretized determinants.')
    mean_shift, residual_mean = -float(log_a), -float(log_q)
    identity_error = abs(residual_mean - (mean_shift - math.log(0.75)))
    row_error = float(np.max(np.abs(matrix_k.sum(axis=1) - 1.0)))
    return mean_shift, residual_mean, identity_error, row_error


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--orders', nargs='+', type=int, default=[80, 160, 320, 640])
    args = parser.parse_args()
    print('f(x)=1+x; extraction rate=2; c_star=0.75')
    print('nodes        A_f                Lambda_f          identity error     max row error')
    for order in args.orders:
        af, lam, error, row_error = evaluate(order)
        print(f'{order:5d}  {af: .12f}  {lam: .12f}  {error:.3e}        {row_error:.3e}')
    print('Numerical convergence evidence only; not a proof or a certified error estimate.')


if __name__ == '__main__':
    main()
