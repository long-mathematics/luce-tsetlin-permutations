# October 13 total-cycle manuscript

Christopher D. Long’s [original TeX source](profile-total-cycles.tex) and [18-page PDF](profile-total-cycles.pdf) were recovered from the October discussion “Open conjecture headline.” This is the October 13 version of *Profile-Dependent Mean Shifts and Universal Factorial Cumulants for Luce Permutations*. The [October 20 draft](../total-cycles/) has the same title and 22 pages.

The paper derives a profile-dependent mean shift and states fixed-order factorial-cumulant asymptotics using named endpoint and mixed-order inputs. It leaves locally uniform mod-Poisson convergence open. The [current theorem register](../../../../THEOREM_STATUS.md) and subsequent [independence audit](../../../../audits/independence-peeling-proof-audit.md) describe which inputs the maintained manuscripts establish.

Run `python3 ../total-cycles/verify_uniform.py` from this directory for the exact equal-rate specialization. It enumerates all permutations through eight elements, verifies the probability generating polynomial after multiplication by the factorial, and compares the first four factorial cumulants.
