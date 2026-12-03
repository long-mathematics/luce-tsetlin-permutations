# Clock augmentation: research handoff and program map

Prepared 2 December 2026 for continuation by independent research agents.

## Start here

This investigation was prompted by Adam Guetz's [Cycles of Luce Permutations Along a Temperature Path](https://learnedresponselabs.github.io/papers/luce_cycles_temperature_path.html), particularly its two-clock deadline representation, simultaneous eligible-head switching and weighted short-cycle mass bound. Credit Guetz for that stimulus and cite the specific results used. The elementary beta-gamma, Poisson bridge and auxiliary-variable identities have older antecedents; this note does not claim historical priority for them.

The source inventory for this review is the 20 active manuscripts at commit `2f4eb0266ac35bd1db23cde6621ef305ca30cbca`. Nineteen have publication records in `papers.json`; the direct Sukhatme fixed-point manuscript is a working companion. The review reads the current versions, including the newer Sukhatme total-count/order papers and LIS fluctuation papers. It is a methods and research-transfer review, not a new audit of every theorem in the library.

Two companion notes contain the mathematical work:

- [Total cycle count and macroscopic partition independence](count_partition_independence.md): complete proofs of a count-preserving weight comparison, a finite uniform-permutation decorrelation bound, and a broad Luce independence theorem, with ordinary and fixed-power Sukhatme corollaries.
- [Clock augmentation and Gamma ranking models](clock_augmentation_and_gamma_races.md): shifted auxiliaries and their optimality within a stated class; fixed versus random extra clocks; capacitated bridges; common-shape Gamma and common-base exponential-tilt universality; eligible-head Ewens identities and weighted short-cycle bounds.

These are research-note results derived and cross-checked during this review. The count–partition theorem and its Sukhatme corollaries are now integrated in Section 5 of the independence manuscript. The [Gamma audit](../audits/gamma-common-base-cycles.md) records the common-base transfer and literature comparison. The [cycle-tilt audit](../audits/cycle-tilted-pd.md) records the fixed-parameter results and growing-sample bound. The remaining work packages below identify the open questions. The status of a conjectural research target must not be changed merely because its finite conditional representation is exact.

## What the current library already proves

| Program | Current interface | Consequence for new research |
| --- | --- | --- |
| Sharp comparable-rate order | `sharp-order-edgeworth`, Section 9, `thm:multiclock`: a rate-oriented switch on $q+1$ coordinates for each fixed $q$ | More than two coordinates are already used. Auxiliary arrivals are a different operation. Growing $q$ is a real remaining extension. |
| Macroscopic cycles | `macroscopic-pd`, `thm:colour-rate`, `lem:colour-moments`, `lem:prefix-rounding` | The ranked error is already of optimal order $(1+\log n)/n$ for a fixed rate ratio. New methods should improve scope, conditional statements or constants rather than advertise a new optimal order. |
| Uniform component and analytic transforms | `mod-poisson`, `lem:thinning`, `prop:residual-mgf` | The global exact cycle-polynomial factor and residual exponential moment remain essential. Local switches alone do not prove complex mod-Poisson convergence. |
| Independence and peeling | `independence-peeling`, `lem:finite-deletion` and Section 5 | The deletion quantifier is fixed. Growing windows and complex-tilted joint transforms are still separate problems. The new count/PD theorem covers a different useful interface. |
| Mesoscopic mixing | `mesoscopic-switching`, `prop:endpoint-mixing` | The number of marked endpoints is fixed and the estimate is coarse-conditional mean total variation. Neither growing marks nor arbitrary residual histories follows automatically. |
| Singular endpoint counts | `sukhatme-total-cycles`, Theorems 1.1 and 5.1; endpoint local/global/short-cycle papers | Total-count Gaussian/Poisson limits for fixed powers are already present. Combining them with the new count-preserving theorem gives a joint count/PD result. |
| Arithmetic order | `sukhatme-order`, `lem:weighted-cycle-masses`, `prop:comparison` | Physical cycle lengths and prime-power overlap estimates remain necessary; a fair connectivity switch is insufficient for the least common multiple. |
| Increasing subsequences | First-order Hammersley paper plus both current LIS fluctuation papers | Do not list already settled fixed-profile fluctuations as open. A temperature-path intermediate-span problem needs a separate variational and fluctuation analysis. Cycle switches do not preserve LIS. |
| Bottom-window universality | The PD law concerns normalized clock values | Do not identify this law with the macroscopic permutation-cycle PD law. |

## Immediate mathematical additions

### 1. Total count independent of the macroscopic partition

The count note proves the following consequence of the actual two-colour construction. Suppose a band $[a_n,b_n]$ contains a fraction $1-d_n$ of the rates, with $d_n\to0$ and $n(a_n/b_n)^2\to\infty$. Write $K_n$ for total cycles and $P_n$ for ranked normalized cycle lengths. If $s_n\to\infty$ and

$$
(K_n-c_n)/s_n\Rightarrow Z,
$$

then

$$
((K_n-c_n)/s_n,P_n)\Rightarrow(Z,P),\qquad P\sim\mathrm{PD}(1),
$$

with independence. This covers the current qualitative no-atom-at-zero spectral class and fixed positive powers of Sukhatme rates. No negligibility of the closed-cycle count on the count scale is required.

The proof keeps the original permutation and the exact identity $K_n=D_n+K(τ_{N_n})$. It compares weighted and unweighted sizes on the same cycles of the same uniform permutation. Replacing the latter count by unrelated independent Bernoulli variables would lose the needed joint coupling.

The note also explains how normalized fixed short-cycle counts can be included in factorization, and separates this from identifying their joint marginal limit.

### 2. More clocks, with the conditioning specified

For original exponential clocks, a fixed later endpoint gives beta weights and generally destroys the fair switch. There are three useful alternatives:

- A geometrically randomized number of extra arrivals realizes an auxiliary exponential of rate $\theta_i-c$, preserving uniform deadline matching and enlarging deadlines when $0<c<\min_i\theta_i$.
- Retaining all intermediate arrivals gives a uniform capacitated matching. Projection to first occurrences is nonlinear and does not preserve all cycle-switch identities.
- Ranking common-shape Gamma clocks and adding one final exponential gives exact uniform deadlines. The current two-colour proof also extends to these Gamma ranking models, with effective band parameter $(a/b)^α$ for common shape $α$.

The maximal global shift is optimal within a precisely stated common-reference one-sided augmentation class. In the geometric critical bulk it improves expected active counts by only an exponentially small relative amount. It therefore does not by itself prove Guetz's marked-path averaging hypothesis. Local-bin shifts and enlarged bridge explorations require further analysis.

### 3. Several marks and positive cycle tilts

An eligible set of $r$ path heads has an exactly uniform induced permutation after conditioning on the other edges. Under positive cycle fugacity $z$, this induced law is exactly $\mathrm{Ewens}(z)$. The weighted short-cycle mass estimate extends to Ewens parameter $\theta>0$ with constant $\max(1,\theta)$.

These identities support sampled-partition proofs, conditional independence and positive tilted estimates. Complex generating parameters give algebraic identities, not probability measures. Outside the fixed-overlap parameter ranges established below, the required tilted bad-event estimates and integrability bounds remain separate proof obligations.

**Update, 3 December 2026:** the fixed-overlap positive-tilt gap is now resolved. The [spectral manuscript](../papers/macroscopic-pd/spectral-poisson-dirichlet-luce.tex) proves `lem:tilted-sampling`, `prop:tilt-transfer` and `cor:tilted-pd`: for each fixed $0<q\le1$, the tilted limits are PD(0,q) and GEM(0,q), with $O(r^2/n)$ sampled-partition TV error. The [Gamma companion](../papers/gamma-common-base-cycles/gamma-common-base-cycles.tex), `cor:cycle-tilt`, gives the same conclusion at full overlap bounded below, including comparable common-shape Gamma races. The [mod-Poisson manuscript](../papers/mod-poisson/luce_mod_poisson.tex), `cor:tilted-pd-above-one`, supplies a small explicit interval above one for exponential clocks. The [audit](../audits/cycle-tilted-pd.md) records exact dependencies and the improvement over the initially proposed Cauchy–Schwarz rate. The remaining targets below retain their separate status.

## Independent-agent work packages

Each package is intentionally narrow enough for an independent checkout or worktree. Coordinate any changes to common status files through a final integration PR.

### L1. Audit and integrate count/partition independence

**Completed.** [The L1 audit](../audits/count-partition-independence.md) records Theorem 5.1, its two supporting lemmas and Corollaries 5.4–5.5.

**Read:** `notes/count_partition_independence.md`, `papers/macroscopic-pd/spectral-poisson-dirichlet-luce.tex`, `papers/sukhatme-total-cycles/sukhatme-total-cycles.tex`, and `papers/independence-peeling/luce_independence_peeling.tex`.

**Task:** audit the new finite coupling and characteristic-function estimate; integrate a self-contained joint-limit theorem in the appropriate manuscript or a short companion; spell out the ordinary and fixed-power Sukhatme normalization. Decide how much of the short-cycle vector factorization is useful without assuming an unproved joint marginal theorem.

**Completion:** exact source labels and hypotheses, independent proof review, precise centering, a literature comparison, and updated dependency/status records only after integration. The current note already supplies a proof; do not spend the entire task searching for a new approach.

### L2. Gamma and common-base ranking universality

**Completed in a companion manuscript.** The [paper](../papers/gamma-common-base-cycles/gamma-common-base-cycles.tex) and [proof and literature audit](../audits/gamma-common-base-cycles.md) cover the common-base band theorem, its scale limitation, total counts at fixed overlap, and the decreasing-power Gamma fixed-point coefficient.

**Read:** the clock note and the complete two-colour proof, including the weighted-prefix step.

**Task:** independently check every substitution in the common-base theorem, especially $p=Z(b)/Z(a)$, then develop a publishable statement for common-shape Gamma races. Investigate whether total-count or endpoint constants can also be derived; those are not supplied by the PD transfer.

**Completion:** a full theorem with finite bound and proof, a clear definition of the changed ranking model, and a careful distinction between scale-invariant Gamma families and a general base density. Do not import a maximum-normalized spectral criterion for a general base without justification.

### L3. Local augmentation and temperature-path averaging

**Read:** Guetz's current source, its exact deadline lemmas, the explicit marked eligibility residual and the stated marked-path averaging hypothesis; then the shifted-clock section of the clock note.

**Task:** construct an adapted local-bin shift or full-arrival bridge exploration that improves a particular marked eligibility or averaging estimate. Quantify selection denominators and bin boundaries. Try to establish a critical two-root statistic or a growing-mark estimate before asserting a full limiting mass partition.

**Completion:** an explicit estimate with all error terms, or a counterexample/obstruction. Larger deadlines alone are not evidence of a stronger closure bound. Do not describe the critical law as proved from a conditional formula.

### L4. Tilted and growing-mark independence

**Partially completed.** The sampled-partition problem for fixed $q$ is proved in the ranges just listed, with $r=o(\sqrt n)$ for $0<q\le1$. This uses uniform physical samples under the original two-colour reveal. It does not assert estimates for arbitrary prescribed roots or deletion histories, a complex tilted joint law, or a parameter $q_n$ growing with $n$.

**Read:** the eligible-head Ewens section, `mod-poisson`, `independence-peeling`, and the existing fixed-order multi-clock theorem.

**Remaining task:** extend beyond the proved parameter ranges, control a complex joint cycle-count/partition transform, or obtain uniform estimates for a varying cycle parameter. Track the deterioration with the mark count, overlap and tilt. Preserve the completed uniform-sample result rather than restating its old bad-event gap as open.

**Completion:** a theorem whose conditioning, allowed history, range of marks and integrability assumptions are explicit. An identity on a good fibre without a tilted bad-event bound is an intermediate lemma.

## Related repository handoffs

| Repository and note | Research impact | Agent's next concrete objective |
| --- | --- | --- |
| [CLIMB](https://github.com/long-mathematics/climb-cache-monotonicity/blob/main/research/clock_augmentation.md) | Exact conditioned-Poisson representation and an auxiliary-threshold sampler for product-form injective placements | Derive a useful covariance or stochastic-order identity; test it against the capacity-six transport obstruction. All-capacity monotonicity remains open. |
| [Bounded-batch discovery](https://github.com/long-mathematics/bounded-batch-discovery/blob/main/extensions/incidence_bridges.md) | Batch-type bridges preserve overlap, with exact multi-time PGFs and fixed-size deletion kernels | Attack one signed conditional-switch remainder, or prove a scoped joint process bound. Do not condition species independently. |
| [Partial-population inference](https://github.com/long-mathematics/partial-population-inference/blob/main/research/incidence_bridge_transfer.md) | Exact deletion transfer with observed batch incidence | Specify the observation experiment and target, then construct and verify a calibrated statistic. Marginal species counts are generally insufficient. |
| [Greedy coupon collection](https://github.com/long-mathematics/xu-tang-coupon-collector/blob/f2402c5edfe1391e1964f85728d463c13452c332/notes/joint_copy_thresholds.md) | **X1 complete.** Late arrivals converge to independent Poisson point processes across fixed copy levels. The centered completion times converge to independent shifted Gumbels. [Merged proof, §7](https://github.com/long-mathematics/xu-tang-coupon-collector/blob/f2402c5edfe1391e1964f85728d463c13452c332/paper/extremes_and_moments_in_greedy_coupon_collection.tex#L743) · [Proof audit, §8](https://github.com/long-mathematics/xu-tang-coupon-collector/blob/f2402c5edfe1391e1964f85728d463c13452c332/notes/xu_tang_proof_audit.tex#L321) | Determine how fast the highest copy level can grow with the number of types while a joint approximation remains valid. |

**Scope of X1.** In one greedy keep-one collection with uniform types and a fixed bounded batch law $ν$ of positive mean, the theorem covers levels $1$ through $M$ for every fixed $M$. It applies to sampling with or without replacement. At level $m$ the limiting intensity is $a_ν e^{-x}dx/(m-1)!$, where $a_ν$ is the batch-law constant in the merged proof. Mixed polynomial moments converge for fixed upper ranks and counts in fixed upper-tail intervals. The full sequence also converges in the countable product topology, which tests fixed coordinates. A uniform approximation through $M=M(n)\to\infty$ remains open. It would require control of the unfinished population at the cutoff, the gamma tails and the sum of same-type overlap probabilities across the growing family. [Merged X1 PR](https://github.com/long-mathematics/xu-tang-coupon-collector/pull/3)

Bounded-batch discovery and partial-population inference share a kernel but have different endpoints: one is a probability approximation problem, the other an inferential transfer problem. Agents can work independently if they treat the common exact kernel as a fixed interface.

## Verification and provenance

The new finite inequalities and CLIMB representations were checked by proof and independently by exact enumeration. The reproducible script is `scripts/review/check_clock_augmentation.py` (standard library only). It checks all 5,913 permutations for sizes one through seven, eight weight profiles, four Ewens parameters, 3,220 short-mass thresholds, 56 same-cycle comparisons, and the small CLIMB histogram/slice cases described in its output. These finite checks corroborate the identities; they do not prove an asymptotic theorem.

At the original handoff, all canonical manuscript statements and publication records were unchanged. It records concrete derivations for independent audit and later integration, plus explicit open tasks. Research agents should follow `AGENTS.md` and `CONTRIBUTING.md`, use feature branches, preserve attribution and frozen archives, and avoid promoting a research note into a cited input without auditing its stated interface.

## Primary antecedents to consult

- Adam Guetz, [Cycles of Luce Permutations Along a Temperature Path](https://learnedresponselabs.github.io/papers/luce_cycles_temperature_path.html), with [full source](https://learnedresponselabs.github.io/sources/papers/luce_cycles_temperature_path/main.tex).
- Hans C. Andersen and Persi Diaconis, [Hit and run as a unifying device](https://numdam.org/item/JSFS_2007__148_4_5_0/), 2007, particularly auxiliary variables and restricted permutations.
- Chenyang Zhong, [Mallows permutation models with L1 and L2 distances I: hit and run algorithms and mixing times](https://arxiv.org/abs/2112.13456), 2021, Sections 2 and 3.
- Radford M. Neal, [Slice Sampling](https://arxiv.org/abs/physics/0009028), 2003, for the general augmentation principle.
- Andrii Ilienko, [Limit theorems in the extended coupon collector's problem](https://vmsta.org/journal/VMSTA/article/358/text), Theorems 3 and 6, for the ordinary-coupon joint completion times and unthinned point processes across copy levels.

These references identify close antecedents. They are not an exhaustive priority search.
