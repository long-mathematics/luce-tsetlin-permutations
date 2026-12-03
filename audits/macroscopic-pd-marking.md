# The two-colour proof of Poisson–Dirichlet universality

**3 December 2026 addition.** Section 11 now uses the same full-band moment interface to prove cycle-tilted PD(0,q) and physical GEM(0,q) limits for every fixed $0<q\le1$, with sample-partition error $O(r^2/n)$. The new conditional-completion, normalizer and weighted-exceptional-set arguments are reviewed separately in the [cycle-tilt audit](cycle-tilted-pd.md). The earlier original-measure proof and published-version record below retain their stated scope.

The [manuscript](../papers/macroscopic-pd/spectral-poisson-dirichlet-luce.tex) gives a direct proof of Theorem 1.1 after Corollary 1.7. Section 10 gives finite estimates. The [published v2](https://hexagonmath.org/abs/2612.00052v2) already resolved the longest-cycle question of Chatterjee, Diaconis and Kim in its stated rate class. This revision supplies a different proof and quantitative information.

## Direct proof

1. Multiplying each eligible source density by its union-mark probability leaves a multiple of a single exponential density. The uniform matching remains random after revealing marked source labels, all unmarked clocks and the sorted **unlabeled** marked times. Each remaining path runs from a marked target to a marked source. Cutting one colour or their union gives two distinct exposures.
2. On a short cycle with a good source the red-free event can be charged to a blue witness. The charge costs the reciprocal of the lower bound on its colour probability. Short marked cycles have expected physical mass at most the total path weight times the probability that a specified path belongs to a short cycle of the uniform permutation. Fix the clock cutoff first, then the cycle-length cutoff and send the clock cutoff to infinity last.
3. Condition on all clocks when bounding arcs without red. Each candidate arc is then fixed and contains independent marks. Its vertices exceed its edge count by one. An arc of macroscopic length must have many late clocks or avoid marks on many independent early clocks.
4. The paintbox acts on paths. Conditional variance is bounded by the largest path weight divided by total path weight. The expected GEM tail removes the truncation. Size-biased deletion chooses a uniform physical vertex, which gives the uniform-root statement.

## Finite estimates

- Give positive mass to the **targets** of eligible sources. The red reveal determines their set, and every red path starts at one. There is no zero-weight path to delete. Once both colours are pooled, transporting the fair coins to the targets keeps them independent of the uniform permutation.
- One marked target controls the expected red-free mass. For two distinct targets use a directed interval excluding the start and including the end, then impose blue at both ends. The averaged weight involves two distinct exponential clocks. A diagonal exponential second moment would require a stronger lower-rate condition. Cases with zero or one pooled mark are handled before dividing by the number of marks.
- Rounding a mass-uniform cut to the end of a uniformly ordered prefix reproduces the mass-biased cycle subset law. Its last label is size-biased within that subset. Summing overshoots over the unordered cycles gives the harmonic bound. A separate insertion calculation charges the first red-free cycle to recover physical GEM order at the sharp comparable-rate scale.
- A size-biased pick from PD(1) is uniform, which gives its intensity dx/x. Distance to the nearest lattice point forces the logarithmic lower bound for any integer partition. The equal-rate comparison and its literature are explicitly credited to Arratia, Barbour and Tavaré.
- A finite empirical tail bound gives a rate after optimizing the lower band edge. The gap estimate uses the noise moment generating function of log Exp(1) and a dyadic moment recursion. A vanishing block of extremely slow rates verifies that even a limiting point mass at one gives no universal rate on its own. The growing log-linear result gives a sufficient range; the transition remains open.

## Scope and validation

Claude proposed the two-colour argument. Codex and parallel AI reviewers checked the conditional laws, derived the finite estimates and compared independently derived proofs. An independent human proof review has not been reported. The [finite consistency program](../scripts/macroscopic-pd/check_colours.py) enumerates prefixes, marked permutations, and four-clock races using exact rational arithmetic. These calculations test finite identities. The asymptotic and conditioning arguments above carry the mathematical proof.

The channel results stay with the direct proof. Sections 2–6 provide residual factorization, a conditional root CDF and stability under deletion on good slab data. The [independence paper](https://hexagonmath.org/abs/2612.00055v1) uses these stronger statements. Sections 7–9 study the spectral gap itself. The [migration map](../papers/macroscopic-pd/THEOREM_MIGRATION.md) records the preserved interfaces.
