"""Research prototype for inverse Luce top-k calibration.

Deterministic clock-integral quadrature with simultaneous leave-one-out
Poisson-binomial CDFs and optional exact directional differentiation.
This is floating-point quadrature, NOT an interval-certified implementation.
"""
from __future__ import annotations
import numpy as np
from numpy.typing import ArrayLike
from scipy.special import roots_legendre
from scipy.linalg import null_space


def logtime_rule(theta: ArrayLike, tail: float = 1e-13,
                 order: int = 18) -> tuple[np.ndarray, np.ndarray]:
    """Composite Gauss-Legendre rule; each marginal's omitted tails <= tail.

    Work in x=log(t). This simple rule is for experiments, not guaranteed
    discretization error control. A finer independent rule checks accuracy.
    """
    theta = np.asarray(theta, dtype=float)
    lo = np.log(tail/2) - np.max(theta)
    hi = np.log(np.log(2/tail)) - np.min(theta)
    edges = np.linspace(lo, hi, max(1, int(np.ceil(hi-lo))) + 1)
    x, w = roots_legendre(order)
    mid = (edges[:-1] + edges[1:])/2
    half = (edges[1:] - edges[:-1])/2
    return (mid[:, None] + half[:, None]*x).ravel(), (half[:, None]*w).ravel()


def inclusion(theta: ArrayLike, k: int, *, direction: ArrayLike | None = None,
              rule: tuple[np.ndarray, np.ndarray] | None = None,
              order: int = 18):
    """Return all inclusions, optionally H(theta) @ direction.

    Arithmetic O(Q*N*min(k,N-k)); memory O(Q*N*min(k,N-k)).
    A node-at-a-time/checkpointed implementation can reduce memory.
    Prefix PMFs and suffix CDFs avoid polynomial division and cancellation
    in leave-one-out probabilities. Complementary counts are used for k>N/2;
    this is NOT sampling the complement with reciprocal Luce weights.
    """
    th = np.asarray(theta)
    n = len(th)
    if th.ndim != 1 or not np.all(np.isfinite(th)):
        raise ValueError('theta must be a finite vector')
    if not isinstance(k, (int, np.integer)) or not 1 <= k < n:
        raise ValueError('require integer 1 <= k < len(theta)')
    if direction is not None:
        v = np.asarray(direction, dtype=float)
        if v.shape != th.shape or not np.all(np.isfinite(v)):
            raise ValueError('direction must be a finite vector with theta shape')
    if rule is None:
        rule = logtime_rule(th.real, order=order)
    x, qw = rule
    z = np.exp(x[:, None] + th[None, :])
    survival = np.exp(-z)
    arrived = -np.expm1(-z)
    # a_i = d(1-exp(-w_i*t))/d theta_i
    a = z * survival
    complement = k > n//2
    m = n-k if complement else k
    success, failure = ((survival, arrived) if complement else (arrived, survival))
    dtype = np.result_type(th, float)
    Q = len(x)
    pre = np.zeros((n+1, Q, m), dtype=dtype)
    pre[0, :, 0] = 1
    if direction is not None:
        dsuccess = (-1 if complement else 1) * a * v[None, :]
        dpre = np.zeros_like(pre)
    for i in range(n):
        pp = pre[i]
        shift = np.zeros_like(pp)
        shift[:, 1:] = pp[:, :-1]
        pre[i+1] = failure[:, i, None]*pp + success[:, i, None]*shift
        if direction is not None:
            dpp = dpre[i]
            dshift = np.zeros_like(dpp)
            dshift[:, 1:] = dpp[:, :-1]
            dpre[i+1] = (failure[:, i, None]*dpp + success[:, i, None]*dshift
                         + dsuccess[:, i, None]*(shift-pp))
    suffix = np.ones((Q, m), dtype=dtype)  # empty count CDF
    raw = np.zeros(n, dtype=dtype)
    if direction is not None:
        dsuffix = np.zeros_like(suffix)
        draw = np.zeros(n, dtype=dtype)
    for i in range(n-1, -1, -1):
        cdf = np.sum(pre[i] * suffix[:, ::-1], axis=1)
        raw[i] = np.dot(qw, a[:, i]*cdf)
        if direction is not None:
            dcdf = (np.sum(dpre[i] * suffix[:, ::-1], axis=1)
                    + np.sum(pre[i] * dsuffix[:, ::-1], axis=1))
            da = a[:, i]*(1-z[:, i])*v[i]
            draw[i] = np.dot(qw, da*cdf + a[:, i]*dcdf)
        shift = np.zeros_like(suffix)
        shift[:, 1:] = suffix[:, :-1]
        if direction is not None:
            dshift = np.zeros_like(dsuffix)
            dshift[:, 1:] = dsuffix[:, :-1]
            dsuffix = (failure[:, i, None]*dsuffix + success[:, i, None]*dshift
                        + dsuccess[:, i, None]*(shift-suffix))
        suffix = failure[:, i, None]*suffix + success[:, i, None]*shift
    pi = 1-raw if complement else raw
    if direction is None:
        return pi
    return pi, (-draw if complement else draw)


def hessian(theta: ArrayLike, k: int, *, order: int = 18):
    """Dense Hessian for small-case validation only."""
    theta = np.asarray(theta, dtype=float)
    rule = logtime_rule(theta, order=order)
    n = len(theta)
    H = np.column_stack([inclusion(theta, k, direction=np.eye(n)[i], rule=rule)[1]
                         for i in range(n)])
    return H


def preconditioner(theta: ArrayLike, k: int):
    """Mean-clock-threshold Laplacian, a rigorously justified bulk asymptotic."""
    from scipy.optimize import brentq
    theta = np.asarray(theta, dtype=float)
    w = np.exp(theta-np.max(theta))
    tau = brentq(lambda t: (-np.expm1(-w*t)).sum()-k,
                 0., -np.log1p(-k/len(w))/np.min(w)*1.00001)
    a = tau*w*np.exp(-tau*w)
    L = np.diag(a) - np.outer(a, a)/a.sum()
    return L, a, tau


def calibrate(target: ArrayLike, *, tolerance: float = 5e-11,
              maxiter: int = 80, order: int = 18):
    """Small-N damped Newton prototype with mathematically justified damping.

    Uses beta=(k+1)*osc(Newton_step), alpha=log1p(beta)/beta.
    Exact-arithmetic theory guarantees descent. Floating-point quadrature
    here is checked, not certified. Dense solves are for validation only;
    production should use the HVP routine with projected/preconditioned CG.
    """
    p = np.asarray(target, dtype=float)
    n = len(p)
    k = int(round(p.sum()))
    if p.ndim != 1 or not np.all((0 < p) & (p < 1)):
        raise ValueError('require all target coordinates in (0,1)')
    if not 1 <= k < n or abs(p.sum()-k) > 1e-10:
        raise ValueError('target sum must be an integer between 1 and N-1')
    th = np.log(-np.log1p(-p))  # classical approximation, not a new inverse formula
    th -= th.mean()
    Q = null_space(np.ones((1,n)))
    history = []
    for iteration in range(maxiter):
        pi = inclusion(th, k, order=order)
        r = pi-p
        err = float(np.max(np.abs(r)))
        if err <= tolerance:
            history.append({'iteration':iteration, 'max_residual':err, 'step':0.})
            return th, history
        H = hessian(th, k, order=order)
        H = (H+H.T)/2
        reduced = Q.T @ H @ Q
        d = -Q @ np.linalg.solve(reduced, Q.T @ r)
        beta = (k+1)*np.ptp(d)
        alpha = np.log1p(beta)/beta if beta else 1.
        history.append({'iteration':iteration, 'max_residual':err, 'step':float(alpha)})
        th += alpha*d
        th -= th.mean()
    raise RuntimeError(f'calibration did not converge in {maxiter} iterations')


def calibrate_cg(target: ArrayLike, *, tolerance: float = 5e-10,
                 maxiter: int = 60, cg_rtol: float = 1e-8, order: int = 18):
    """Matrix-free preconditioned Newton-CG research implementation.

    Only Hessian-vector products are formed. The constant-vector nullspace
    is removed by projection and a rank-one gauge term. Mean-threshold
    preconditioning costs O(N) per application. A safe directional damping
    formula permits inexact Newton directions (in exact oracle arithmetic).
    """
    from scipy.sparse.linalg import LinearOperator, cg
    p = np.asarray(target, dtype=float)
    if p.ndim != 1 or len(p) < 2 or not np.all(np.isfinite(p)):
        raise ValueError('target must be a finite vector of length >= 2')
    n = len(p); k = int(round(p.sum()))
    if not np.all((0 < p) & (p < 1)) or not 1 <= k < n or abs(p.sum()-k) > 1e-10:
        raise ValueError('require 0<p_i<1 and integer target sum in [1,N-1]')
    th = np.log(-np.log1p(-p)); th -= th.mean()
    history = []
    for iteration in range(maxiter):
        rule = logtime_rule(th, order=order)
        pi = inclusion(th, k, rule=rule)
        r = pi-p; err = float(np.max(np.abs(r)))
        if err <= tolerance:
            history.append({'iteration':iteration, 'max_residual':err, 'cg_iterations':0, 'step':0.})
            return th, history
        r -= r.mean()
        _, a, _ = preconditioner(th, k)
        def h_apply(v):
            vp = v-v.mean()
            hv = inclusion(th, k, direction=vp, rule=rule)[1]
            return hv-hv.mean()+v.mean()
        def m_apply(v):
            u = (v-v.mean())/a
            return u-u.mean()+v.mean()
        H = LinearOperator((n,n), matvec=h_apply, dtype=float)
        M = LinearOperator((n,n), matvec=m_apply, dtype=float)
        count=[0]
        def tick(_):
            count[0]+=1
        d, info = cg(H, -r, M=M, rtol=cg_rtol, atol=0.,
                     maxiter=max(50,n), callback=tick)
        if info != 0:
            raise RuntimeError(f'CG did not converge, info={info}')
        d -= d.mean()
        A = float(-r@d); B = float(d@h_apply(d))
        if not A > 0 or not B > 0:
            raise RuntimeError('nonpositive descent or curvature: refine quadrature')
        beta = (k+1)*np.ptp(d)
        alpha = np.log1p(beta*A/B)/beta if beta else A/B
        history.append({'iteration':iteration, 'max_residual':err,
                        'cg_iterations':count[0], 'step':float(alpha)})
        th += alpha*d; th -= th.mean()
    raise RuntimeError('matrix-free calibration did not converge')
