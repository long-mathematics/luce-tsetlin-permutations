# Inverse Luce calibration research prototype

This directory contains a research note with proofs, a NumPy/SciPy prototype,
and reproducible validation tests. This is not an interval-certified or
production-ready sampling package.

## Files

- `research_note.md`: quantitative curvature theorem; safe Newton damping;
  uniform bulk spectral approximation; matrix-free formulas; certification.
- `prototype.py`: all-marginal and Hessian-vector computation; dense small-case
  calibration; matrix-free, mean-threshold-preconditioned Newton-CG calibration.
- `validate.py`: independent exhaustive-enumeration checks, curvature-bound
  checks, calibration examples, and spectral/preconditioner checks.
- `validation_results.json`: results obtained in this investigation.

## Requirements and use

The prototype was tested with Python, NumPy 2.3.5, and SciPy 1.17.0. It uses
standard NumPy operations and SciPy quadrature nodes, root finding, and linear
algebra. It does not require a GPU.

Run the full tests from this directory:

```sh
OPENBLAS_NUM_THREADS=1 python validate.py
```

The test script writes `validation_results.json` alongside itself.

```python
import numpy as np
from prototype import calibrate_cg, inclusion

p = np.array([0.2, 0.4, 0.6, 0.8])
theta, history = calibrate_cg(p)
weights = np.exp(theta - theta.max())
print(weights)
print(inclusion(theta, k=2))

rng = np.random.default_rng(42)
sample = rng.choice(len(p), size=2, replace=False,
                    p=weights / weights.sum())
```

The computed target match is numerical, not exact or formally certified.

## Limitations

All inputs to calibration must currently be strictly between zero and one,
with an integer sum. Exact boundary preprocessing, rigorous interval
quadrature, adaptive precision, and FFT product trees are described in the
note but are not implemented. Quadrature order must be checked as N and weight
heterogeneity increase. The vectorized prefix/tangent tables use substantial
memory when N and min(k,N-k) are large. Very large log-weight spreads can exceed
floating-point range. The dense calibration routine is only for small tests;
`calibrate_cg` does not construct an N by N Hessian.

Existence and uniqueness of inverse order sampling, the classical initial
weights `-log(1-p)`, and the general ingredients of perturbed optimization,
Poisson-binomial recursion, and Newton-CG are prior work. The candidate
contributions are the quantitative specialization and the combination of
provable conditioning, faster derivatives, and validated numerical guarantees.
Publication novelty remains unestablished.
