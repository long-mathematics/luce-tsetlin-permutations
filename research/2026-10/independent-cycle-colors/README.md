# Independent colors on permutation cycles

The October discussion of juggling and Tsetlin-library papers observed a direct consequence of marking labels in a stationary permutation. Suppose a random permutation has $K_n$ cycles. Conditional on the permutation, attach independent uniform colors from the additive group of order $p$ to its labels. A cycle's color is the sum of its label colors modulo $p$. Write $K_{n,a}$ for the number of cycles of color $a$.

**Finite identity.** The cycle sums use disjoint sets of marks and each contains a uniform mark independent of the others. They are therefore independent and uniform given the permutation. Their conditional law depends only on the number of cycles. The vector of color counts given $K_n=k$ is multinomial with $k$ trials and all probabilities $1/p$. In particular, writing $t=p^{-1}\sum_a z_a$ gives

$$
\mathbb{E}\prod_a z_a^{K_{n,a}}=\mathbb{E} t^{K_n}.
$$

**Analytic consequence.** Apply the [univariate mod-Poisson theorem](../../../papers/mod-poisson/luce_mod_poisson.tex) under its positive continuous profile and rate-array assumptions. On the same neighborhood of $1$ for $t$,

$$
e^{-(t-1)\log n}\mathbb{E}\prod_a z_a^{K_{n,a}}
\longrightarrow \frac{\exp(A_f(t-1))}{\Gamma(t)}.
$$

This substitution inherits the univariate theorem's locally uniform convergence. Differentiation at $1$ gives, with $M_n=\log n+\gamma+A_f$,

$$
\mathbb{E} K_{n,a}=M_n/p+o(1),\qquad
\mathrm{Var}K_{n,a}=M_n/p-\zeta(2)/p^2+o(1).
$$

Distinct colors have limiting covariance $-\zeta(2)/p^2$. Indeed at finite $n$ their covariance is $(\mathrm{Var}K_n-\mathbb{E} K_n)/p^2$ by conditioning. The negative term thus comes from the second factorial cumulant of the original count. A fixed short-cycle Poisson limit splits into independent Poisson colors, and converging ranked macroscopic lengths can likewise carry independent uniform marks when restricted to any fixed number of ranked cycles.

The marking assumption is essential. Rates or recolorings depending on the permutation can change the conditional mark law. These are consequences of the original theorem under an independent marking, with its [proof and scope](../../../audits/mod-poisson-proof-audit.md).

Run `python3 verify.py` to compare the conditional count distributions against exact enumeration of label colors for every cycle type through order six, using two and three colors.
