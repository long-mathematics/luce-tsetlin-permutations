# Cycle-type mixing for a conjugated Luce product

November 2026 research draft. The finite character identity is checked. The proposed asymptotic below is conditional on the higher-rank and parity estimates in the final section.

The supporting [sharp-rate supplement](https://github.com/1337isnot1337/solved-conjectures/blob/main/results/feray-conjugate-power-word/SHARP-RATE.md) now proves, for independent uniform $\sigma,τ$,

$$
d_{\mathrm{TV}}\left(
\mathcal L(\sigma τ\sigma^2τ^2),
\mathrm{Unif}(S_n)
\right)=
\frac{e^{-1}}{n-1}+O(n^{-2}).
$$

### A sharp Luce extension

Let $L_n$ be a Luce permutation with a positive continuous rate profile, for example

$$
\theta_{n,i}
=a_n\bigl(f(i/n)+\varepsilon_{n,i}\bigr),
\qquad
\min f>0,\qquad
\max_i|\varepsilon_{n,i}|\to0.
$$

Let $Y_n$ be independent and uniform on $S_n$, and define

$$
W_n=L_n^2Y_n^{-1}L_nY_n.
$$

Our [regular-profile cycle theorem](https://github.com/long-mathematics/luce-tsetlin-permutations/blob/main/papers/regular-profile-cycles/regular-profile-cycles.tex) gives independent Poisson limits, with convergence of all fixed mixed factorial moments,

$$
(C_1(L_n),C_2(L_n))
\Rightarrow
(\mathrm{Pois}(\lambda_1),\mathrm{Pois}(\lambda_2)).
$$

Define

$$
c_f=
\lambda_1+(\lambda_1-1)^2
+2(\lambda_1-1)\lambda_2=
1+(\lambda_1-1)(\lambda_1+2\lambda_2).
\qquad (5)
$$

Combining our theorem with their sharp character argument gives

$$
d_{\mathrm{TV}}\left(
\mathcal L(\mathrm{type}(W_n)),
\mathcal L(\mathrm{type}(U_n))
\right)=
\frac{e^{-1}|c_f|}{n}+o(n^{-1}),
\qquad (6)
$$

where $U_n$ is uniform on $S_n$.

Thus **our first two Luce cycle intensities determine the leading deviation of this word’s cycle type from uniformity**.

For uniform rates, $\lambda_1=1$ and $\lambda_2=1/2$, so $c_f=1$, recovering their leading constant.

### Why this works

Introduce an independent uniform relabeling $R_n$. Then

$$
R_n^{-1}W_nR_n=
(R_n^{-1}L_n^2R_n)
\bigl((Y_nR_n)^{-1}L_n(Y_nR_n)\bigr).
$$

Conditional on $L_n$, the two factors are independent uniform conjugacy-class elements, because $R_n$ and $Y_nR_n$ are independent uniforms.

For every irreducible character $χ$,

$$
\mathbb Eχ(R_n^{-1}W_nR_n)=
\frac{\mathbb E[χ(L_n^2)χ(L_n)]}{d_χ}.
\qquad (7)
$$

For the standard character $χ=C_1-1$, use

$$
C_1(L_n^2)=C_1(L_n)+2C_2(L_n).
$$

Its coefficient is therefore $c_n/(n-1)$, where

$$
c_n=
\mathbb E\left[
(C_1(L_n)-1)^2+
2(C_1(L_n)-1)C_2(L_n)
\right].
$$

Our mixed-moment theorem gives $c_n\to c_f$.

The remaining ingredients also match:

- Our [crude exponential-moment bound](https://github.com/long-mathematics/luce-tsetlin-permutations/blob/main/papers/mod-poisson/luce_mod_poisson.tex) makes permutations with more than $K\log n$ cycles polynomially rare, to any prescribed order.
- Their character estimates control the higher representation ranks.
- The rank-two terms involve only bounded moments of $C_1,C_2,C_4$, supplied by our theorem.
- Parity terms are exponentially small. For comparable rates, all exponential clock densities contain a common component; exchanging two unmarked clocks from that component preserves prescribed cycles and reverses the permutation sign.

More precisely, for the independently relabeled word $V_n=R_n^{-1}W_nR_n$,

$$
\lVert
\frac{d\mathcal L(V_n)}{dU_n}
-1-\frac{c_n}{n-1}(C_1-1)
\rVert_{L^1(U_n)}
=O(n^{-2}).
$$

The uniform fixed-point identity

$$
\mathbb E_{U_n}|C_1-1|
=2\mathrm{Pr}_{U_n}(C_1=0)\to2e^{-1}
$$

then gives (6).

### The scope matters

For $W_n$ itself, (6) concerns **cycle type**. Full-permutation total variation follows after the explicit independent relabeling.

Also, $Y_n$ must remain a uniform independent conjugator. This does not justify replacing both $\sigma,τ$ in the original word by independent Luce permutations: the change of variables used in their proof would then lose its independence properties.

If $c_f=0$, the conclusion is $o(1/n)$. An $O(n^{-2})$ conclusion would additionally require a rate for $c_n\to0$.

The higher-character and parity estimates above are proof targets for independent review. The finite identity check covers the standard-character term.
