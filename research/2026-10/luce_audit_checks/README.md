# Finite checks for the Luce mod-Poisson audit

These scripts check finite algebraic parts of the argument, not its asymptotic estimates.

- `check_uniform_core.py`: exhaustive enumeration for n=1,...,6. For each residual source set and each fixed complementary partial permutation, verifies that the remaining cycle polynomial equals the uniform-permutation polynomial after removing the fixed outside cycles. All 15,125 conditional completion classes passed.
- `check_tilted_row.py`: reproducible numerical tests of the exceptional/nonexceptional destination odds inequality in the contracted single-row model, for row sizes 2,...,7, real fugacities 0.6, 1.0, 1.8, and 10 random clock/rate configurations per size. All 3,360 tested inequalities passed. This script requires NumPy; it is not an exact-arithmetic certificate.

Run with Python 3. Neither script modifies any repository or persistent source file.
