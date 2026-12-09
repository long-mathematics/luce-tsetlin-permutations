# Luce/Tsetlin Permutations

Limit laws for Luce/Tsetlin permutations, including cycle statistics, Poisson–Dirichlet universality, longest increasing subsequences, switching methods, and Erdős–Turán theorems.

Manuscript author: **Christopher D. Long**.

## Clock augmentation research handoff

[Research map and independent-agent work packages](notes/clock_research_handoff.md) collect the follow-up to Adam Guetz's temperature-path extension. The companion notes give complete derived proofs for [total count/PD independence](notes/count_partition_independence.md) and [clock augmentation and Gamma ranking universality](notes/clock_augmentation_and_gamma_races.md), with explicit remaining questions and related-repository handoffs. Section 5 of the [independence manuscript](output/pdf/luce-independence-peeling.pdf) now contains the reviewed count–partition theorem and both Sukhatme corollaries. The [proof audit](audits/count-partition-independence.md) records the exact inputs and scope. The [Gamma companion](output/pdf/gamma-common-base-cycles.pdf) integrates the common-base transfer and computes the power-law fixed-point coefficient.

### Cycle-tilted PD laws

The [cycle-tilt proof audit](audits/cycle-tilted-pd.md) records the new fixed-parameter corollaries. For comparable exponential rates and each fixed $0<q\le1$, weighting by $q^{K_n}$ gives ranked $\mathrm{PD}(0,q)$ and physical size-biased $\mathrm{GEM}(0,q)$ limits. The cycle partition of $r$ uniformly sampled labels is within $C_{\kappa,q}r^2/n$ of the Ewens sampling law, allowing $r=o(\sqrt n)$. The [macroscopic manuscript](papers/macroscopic-pd/spectral-poisson-dirichlet-luce.tex) proves the finite reveal-transfer interface; the [Gamma companion](papers/gamma-common-base-cycles/gamma-common-base-cycles.tex) applies it to common-shape Gamma races and full bands with overlap bounded below. The [mod-Poisson companion](papers/mod-poisson/luce_mod_poisson.tex) gives an additional explicit interval above $q=1$ using its independent real-growth estimate. The [Hexagon submission table](#hexagon-submissions-and-publications) records these results in Macroscopic PD v4, Gamma rankings v1, and Mod-Poisson v2.

## Questions raised in the Diaconis collaborations

[Chatterjee–Diaconis–Kim, *Enumerative Theory for the Tsetlin Library* (2024)](https://doi.org/10.1016/j.jalgebra.2023.08.009) asks about fixed points, cycles, the longest cycle, permutation order, and longest increasing subsequences. [Borga–Chatterjee–Diaconis, *Permuton and Local Limits for the Luce Model* (2026), §5.2](https://arxiv.org/html/2509.07729v3#S5.SS2) explicitly conjectures a Poisson fixed-point limit and raises further cycle-count questions. The following manuscripts give asymptotic answers **under the stated rate hypotheses**, not for arbitrary positive-weight arrays.

- **Fixed points when the diagonal integral is finite (CDK and BCD §5.2)** — Borga, Chatterjee and Diaconis conjecture a Poisson limit with mean $\int_0^1 ρ(x,x)\mathrm{d}x$ for limiting permuton density $ρ$. The conjecture holds for sampled positive continuous rate profiles. Permuton convergence alone is insufficient even when $ρ(x,y)=1$. For any $m_n\to\infty$ with $m_n=o(n)$, Proposition 3.1 of *Boundary Laws* constructs Luce weights that fix the first $m_n$ labels with probability tending to one and still have the uniform permuton limit. This refutes the unrestricted finite-diagonal conjecture. [BCD §5.2](https://arxiv.org/html/2509.07729v3#S5.SS2) · [Microscopic Cycles and Sparse Entries](output/pdf/regular-profile-cycles.pdf) · [Boundary Laws, p. 2](output/pdf/boundary-laws.pdf#page=2).
- **Joint cycle structure (BCD §5.2)** — [Microscopic Cycles and Sparse Entries](output/pdf/regular-profile-cycles.pdf); [Independence and Poisson Peeling](output/pdf/luce-independence-peeling.pdf). For regular positive profiles, independent Poisson limits for fixed short-cycle vectors, jointly independent of the entire ranked PD(1) partition. No simultaneous growing-window joint limit is claimed.
- **Divergent fixed-point counts for Sukhatme weights (BCD §5.2)** — the mean grows as $e^{-1}\log n$ and the whole count admits a quantitative exact-mean Poisson approximation. Sellke and Wang also obtain a joint Gaussian limit with explicit centering on this profile. [Global endpoint theorem](output/pdf/global-endpoint-poisson.pdf) · [Literature comparison](audits/endpoint-family-2026-12-01.md).
- **Longest and macroscopic cycles (CDK)** — [Poisson–Dirichlet Universality](output/pdf/spectral-poisson-dirichlet-luce.pdf). When every limiting maximum-normalized rate law gives zero mass to zero, ranked normalized cycles converge to PD(1) and size-biased cycles to GEM(1). This covers uniformly comparable arrays and every deterministic rearrangement of Sukhatme and positive-index regularly varying rate spectra; the longest-cycle law and all positive moments follow.
- **Total number of cycles (CDK; BCD §5.2)** — [Analytic Mod-Poisson Convergence](output/pdf/luce-mod-poisson.pdf); [Total-Cycle Poisson and Edgeworth Approximations](output/pdf/total-cycle-edgeworth.pdf). Analytic mod-Poisson limit near z = 1 for regular positive profiles; quantitative exact-mean Poisson and lattice normal approximations for comparable rates. For ordinary Sukhatme weights the total count approaches a Poisson law in total variation, with parameter $c\log n$ and $c$ approximately 1.6408032948. The count also satisfies a lattice local central limit theorem. Fixed positive powers have the same conclusions with an explicit coefficient. [Sukhatme total-cycle theorem](output/pdf/sukhatme-total-cycles.pdf) · [Proof audit](audits/sukhatme-total-cycles.md).
- **Permutation order (CDK)** — [Erdős–Turán Law](output/pdf/luce-erdos-turan.pdf); [Sharp Order Edgeworth Expansion](output/pdf/luce-edgeworth.pdf). Erdős–Turán central limit law and quantitative refinements for comparable rates. For ordinary Sukhatme weights the new paper proves the classical log-order law, with leading center one half the squared logarithm of the size and variance one third the cubed logarithm. It gives a functional law for truncation by original cycle length and extends to monotone rates with two-sided power bounds. [Sukhatme order theorem](output/pdf/sukhatme-order.pdf) · [Proof audit](audits/sukhatme-order.md).
- **Longest increasing subsequences (CDK; BCD §5.3)** — [Stratified Hammersley Laws](output/pdf/stratified-hammersley-laws-luce.pdf). A full first-order shape theorem holds for positive continuous Luce profiles, with robust extensions to comparable-rate sparse errors. A dyadic endpoint estimate proves the LIS and LDS laws at scale $\sqrt n$ for both Sukhatme rate orientations. For the ordinary Sukhatme weights, the GitHub manuscript gives the limiting law of the full LIS, with convergence of moments. At its exact variational center (approximately $3.07154\sqrt n$) the fluctuations have scale $n^{1/6}$. The law is the maximum of directed-landscape path length minus an explicitly specified quadratic penalty. In unit action time its coefficient is asymptotic to $12/(1-s)^2$ as the path reaches the slowest rows. The same description holds for all fixed positive powers and positive nonincreasing C¹ profiles. The limit is strictly smaller than homogeneous GUE Tracy–Widom in the given coupling, center and scale for every nonconstant profile in this class. The paper also identifies the laws for all two-rate and finite nonincreasing step profiles. The companion on general positive profiles below identifies when multiple paths compete and when the variational center needs a larger correction. [Edge fluctuations and maximizing curves](output/pdf/luce-lis-fluctuations.pdf) · [Proof and scope](audits/luce-lis-fluctuations.md).
- **Bottom cards of a permuton sample versus the exact profile model (BCD §2.4)** — [Bottom-Window Universality](output/pdf/bottom_window_luce.pdf). At an isolated regularly varying vanishing endpoint, fixed bottom windows converge to a race with Poisson-arrival rates, while exact profile grids have deterministic power rates. A separate grid-profile condition ensures a common limiting permuton.

For any fixed positive C¹ rate profile, the longest increasing subsequence now has a limiting fluctuation law. When all maximizing curves are stable, their independent directed-landscape scores give the limit after centering at the variational shape. A largest-to-smallest rate ratio at most two guarantees a unique stable curve. When at least one global maximizer is degenerate, the limit is **standard Gumbel**. The center is the first integer at which the expected number of retained crossing intervals with a higher score falls to one or below. An equivalent limit uses the median of the actual length. The largest order of contact determines the leading shift above the shape. For the smooth quartic example its coefficient is $16^{-2/3}$ in global edge units. For the discontinuous three-plateau example with rates $1,3,1$ and critical widths, the paper also determines the logarithmic correction and the constant on the Gumbel scale. Its exceedance prefactor is approximately 0.0205844461. For a fixed smooth profile, the proposed explicit constants remain conditional. [Stable and degenerate fluctuations](output/pdf/regular-lis-fluctuations.pdf) · [Proof, normalization and literature audit](audits/regular-lis-fluctuations.md).

**This completes 10 of 10 cases at the manuscript stage** under the program’s convention of five statistics (fixed points, total cycles, longest cycle, permutation order and longest increasing subsequence) in two regimes (ordinary Sukhatme weights and fixed regular positive profiles, under each paper’s hypotheses). The count tracks distributional answers to the questions raised by Chatterjee, Diaconis and Kim. The new Gumbel proof received separate AI-assisted readings and awaits independent human proof review. [Theorem status](THEOREM_STATUS.md) · [Original questions, p. 140](https://doi.org/10.1016/j.jalgebra.2023.08.009).

The stratified Hammersley paper establishes first-order limits. The two subsequent LIS manuscripts give fluctuation results under the rate and stability hypotheses above. The full RSK surface and a distributional law for unrestricted arrays remain open.

## Hexagon submissions and publications

The table tracks each submitted version. Before submitting an update, look up the paper in [the catalog](papers.json) and compare the manuscript checksum with its latest receipt. Check the existing submission’s status on Hexagon. Use that same work’s revision process for a new edition. Published identifiers link to the verified public record. Each receipt identifies the submitted Git commit and records hashes for the source archive, reviewed bundle, and server source tree. The [30 November review](audits/submission-review-2026-11-30.md) records the initial submission decisions, literature comparisons, and development chronology. The [1 December review](audits/remaining-manuscripts-2026-12-01.md) records the decisions for the remaining Luce manuscripts and the related shuffle repository.

On 3 December 2026, all 20 submitted manuscripts matched their latest deposited sources. Hexagon showed 16 latest editions publicly available and four in moderation. The four are the first Gamma rankings edition and revisions of three existing works. The direct Sukhatme fixed-point proof remains a repository companion because the general endpoint paper contains its headline limits. [Endpoint disposition](audits/endpoint-family-2026-12-01.md)

| Paper | Hexagon identifier | Status | Source-bound receipt |
| --- | --- | --- | --- |
| Mesoscopic cycles of comparable-rate Luce permutations | [2612.00049v1](https://hexagonmath.org/abs/2612.00049v1) | Published | [Receipt](submissions/mesoscopic-2612.00049v1.json) |
| Microscopic Cycles and Sparse Entries for Regular Luce Profiles | [2612.00051v1](https://hexagonmath.org/abs/2612.00051v1) | Published | [Receipt](submissions/regular-profile-cycles-2612.00051v1.json) |
| Spectral Poisson–Dirichlet Universality for Luce Permutations under Arbitrary Rate Arrangements | [2612.00052v1](https://hexagonmath.org/abs/2612.00052v1) | Published | [Receipt](submissions/macroscopic-pd-2612.00052v1.json) |
| Poisson–Dirichlet Universality for Luce Permutations with No Limiting Rate Mass at Zero (revision) | [2612.00052v2](https://hexagonmath.org/abs/2612.00052v2) | Published | [Receipt](submissions/macroscopic-pd-2612.00052v2.json) |
| Poisson–Dirichlet Universality for Luce Permutations with No Limiting Rate Mass at Zero (two-colour revision) | [2612.00052v3](https://hexagonmath.org/abs/2612.00052v3) | Published | [Receipt](submissions/macroscopic-pd-2612.00052v3.json) |
| Poisson–Dirichlet Universality for Luce Permutations with No Limiting Rate Mass at Zero | `2612.00052v4` | Submitted · under moderation | [Receipt](submissions/macroscopic-pd-2612.00052v4.json) |
| An Exact Uniform Component and Analytic Mod-Poisson Convergence for Luce Permutations | [2612.00053v1](https://hexagonmath.org/abs/2612.00053v1) | Published | [Receipt](submissions/mod-poisson-2612.00053v1.json) |
| An Exact Uniform Component and Analytic Mod-Poisson Convergence for Luce Permutations | `2612.00053v2` | Submitted · under moderation | [Receipt](submissions/mod-poisson-2612.00053v2.json) |
| Poisson Approximation and Lattice Edgeworth Expansions for Total Luce Cycles | [2612.00054v1](https://hexagonmath.org/abs/2612.00054v1) | Published | [Receipt](submissions/total-cycle-edgeworth-2612.00054v1.json) |
| Microscopic–Macroscopic Independence and Poisson Peeling for Luce Permutations | [2612.00055v1](https://hexagonmath.org/abs/2612.00055v1) | Published | [Receipt](submissions/independence-peeling-2612.00055v1.json) |
| Microscopic–Macroscopic Independence and Poisson Peeling for Luce Permutations | `2612.00055v2` | Submitted · under moderation | [Receipt](submissions/independence-peeling-2612.00055v2.json) |
| An Erdős–Turán Law for Comparable-Rate Luce Permutations | [2612.00066v1](https://hexagonmath.org/abs/2612.00066v1) | Published | [Receipt](submissions/erdos-turan-order-2612.00066v1.json) |
| Functional Erdős–Turán and Total-Cycle Laws for Luce Permutations | [2612.00067v1](https://hexagonmath.org/abs/2612.00067v1) | Published | [Receipt](submissions/functional-erdos-turan-2612.00067v1.json) |
| Boundary Laws for Luce Rankings | [2612.00078v1](https://hexagonmath.org/abs/2612.00078v1) | Published | [Receipt](submissions/boundary-laws-2612.00078v1.json) |
| Bottom-Window Universality for Permuton-Sampled Luce Permutations | [2612.00079v1](https://hexagonmath.org/abs/2612.00079v1) | Published | [Receipt](submissions/bottom-window-universality-2612.00079v1.json) |
| Stratified Hammersley Laws for Luce Permutations | [2612.00080v1](https://hexagonmath.org/abs/2612.00080v1) | Published | [Receipt](submissions/stratified-hammersley-lis-2612.00080v1.json) |
| Local Poisson Limits for Fixed Points of Endpoint-Regular Luce Permutations | [2612.00081v1](https://hexagonmath.org/abs/2612.00081v1) | Published | [Receipt](submissions/endpoint-regular-universality-2612.00081v1.json) |
| Poisson Approximation for the Total Number of Fixed Points of Endpoint-Regular Luce Permutations | [2612.00082v1](https://hexagonmath.org/abs/2612.00082v1) | Published | [Receipt](submissions/global-endpoint-poisson-2612.00082v1.json) |
| Short Cycles in Logarithmic Windows of Endpoint-Regular Luce Permutations | [2612.00083v1](https://hexagonmath.org/abs/2612.00083v1) | Published | [Receipt](submissions/endpoint-short-cycles-2612.00083v1.json) |
| A Sharp Berry–Esseen Theorem and First Edgeworth Expansion for the Erdős–Turán Law of Comparable-Rate Luce Permutations | [2612.00085v1](https://hexagonmath.org/abs/2612.00085v1) | Published | [Receipt](submissions/sharp-order-edgeworth-2612.00085v1.json) |
| The total number of cycles of a Sukhatme permutation | [2612.00167v1](https://hexagonmath.org/abs/2612.00167v1) | Published | [Receipt](submissions/sukhatme-total-cycles-2612.00167v1.json) |
| The order of a Sukhatme permutation | [2612.00168v1](https://hexagonmath.org/abs/2612.00168v1) | Published | [Receipt](submissions/sukhatme-order-2612.00168v1.json) |
| Edge fluctuations and maximizing curves for Luce increasing subsequences | [2612.00169v1](https://hexagonmath.org/abs/2612.00169v1) | Published | [Receipt](submissions/luce-lis-fluctuations-2612.00169v1.json) |
| Stable and degenerate fluctuations of increasing subsequences in Luce permutations | [2612.00170v1](https://hexagonmath.org/abs/2612.00170v1) | Published | [Receipt](submissions/regular-lis-fluctuations-2612.00170v1.json) |
| Cycle laws for Gamma rankings and common-base exponential tilts | `2612.00344v1` | Submitted · under moderation | [Receipt](submissions/gamma-common-base-cycles-2612.00344v1.json) |

## Current manuscripts

- **Cycle laws for Gamma rankings and common-base exponential tilts** — [PDF](output/pdf/gamma-common-base-cycles.pdf) · [Source](papers/gamma-common-base-cycles/gamma-common-base-cycles.tex) · [Proof and literature audit](audits/gamma-common-base-cycles.md).

- **Stable and degenerate fluctuations of increasing subsequences in Luce permutations** — [PDF](output/pdf/regular-lis-fluctuations.pdf) · [Source](papers/regular-lis-fluctuations/regular-lis-fluctuations.tex) · GitHub research manuscript.

- **Mesoscopic cycles of comparable-rate Luce permutations** — [PDF](output/pdf/mesoscopic-luce-cycles.pdf) · [Source](papers/mesoscopic-switching/mesoscopic-luce-cycles.tex) · *current-research; reviewed 30 November*
- **An Erdős–Turán Law for Comparable-Rate Luce Permutations** — [PDF](output/pdf/luce-erdos-turan.pdf) · [Source](papers/erdos-turan-order/luce-erdos-turan.tex) · *current-research*
- **A Sharp Berry–Esseen Theorem and First Edgeworth Expansion for the Erdős–Turán Law of Comparable-Rate Luce Permutations** — [PDF](output/pdf/luce-edgeworth.pdf) · [Source](papers/sharp-order-edgeworth/luce-edgeworth.tex) · *current-research; internally audited*
- **Functional Erdős–Turán and Total-Cycle Laws for Luce Permutations** — [PDF](output/pdf/functional-luce-erdos-turan.pdf) · [Source](papers/functional-erdos-turan/functional-luce-erdos-turan.tex) · *current-research*
- **Poisson Approximation and Lattice Edgeworth Expansions for Total Luce Cycles** — [PDF](output/pdf/total-cycle-edgeworth.pdf) · [Source](papers/total-cycle-edgeworth/total-cycle-edgeworth.tex) · *current-research*
- **An Exact Uniform Component and Analytic Mod-Poisson Convergence for Luce Permutations** — [PDF](output/pdf/luce-mod-poisson.pdf) · [Source](papers/mod-poisson/luce_mod_poisson.tex) · *current-research; internally audited*
- **Microscopic–Macroscopic Independence and Poisson Peeling for Luce Permutations** — [PDF](output/pdf/luce-independence-peeling.pdf) · [Source](papers/independence-peeling/luce_independence_peeling.tex) · *current-research; internally audited*
- **Boundary Laws for Luce Rankings** — [PDF](output/pdf/boundary-laws.pdf) · [Source](papers/boundary-laws/boundary-laws.tex) · *audited current-research manuscript*
- **Bottom-Window Universality for Permuton-Sampled Luce Permutations** — [PDF](output/pdf/bottom_window_luce.pdf) · [Source](papers/bottom-window-universality/bottom_window_luce.tex) · *current-research; internally audited*
- **Sukhatme Fixed Points and the Terminal Poisson Process** — [PDF](output/pdf/sukhatme-fixed-points.pdf) · [Source](papers/sukhatme-fixed-points/sukhatme-fixed-points.tex) · *audited specialization; standalone deposit held*
- **Local Poisson Limits for Fixed Points of Endpoint-Regular Luce Permutations** — [PDF](output/pdf/endpoint-regular-universality.pdf) · [Source](papers/endpoint-regular-universality/endpoint-regular-universality.tex) · *internally audited and strengthened*
- **Poisson Approximation for the Total Number of Fixed Points of Endpoint-Regular Luce Permutations** — [PDF](output/pdf/global-endpoint-poisson.pdf) · [Source](papers/global-endpoint-poisson/global-endpoint-poisson.tex) · *internally audited and strengthened*
- **Short Cycles in Logarithmic Windows of Endpoint-Regular Luce Permutations** — [PDF](output/pdf/endpoint-short-cycles.pdf) · [Source](papers/endpoint-short-cycles/endpoint-short-cycles.tex) · *internally audited and strengthened*
- **Microscopic Cycles and Sparse Entries for Regular Luce Profiles** — [PDF](output/pdf/regular-profile-cycles.pdf) · [Source](papers/regular-profile-cycles/regular-profile-cycles.tex) · *audited current manuscript*
- **Poisson–Dirichlet Universality for Luce Permutations with No Limiting Rate Mass at Zero** — [PDF](output/pdf/spectral-poisson-dirichlet-luce.pdf) · [Source](papers/macroscopic-pd/spectral-poisson-dirichlet-luce.tex) · *audited current manuscript*

- **Stratified Hammersley Laws for Luce Permutations** — [PDF](output/pdf/stratified-hammersley-laws-luce.pdf) · [Source](papers/stratified-hammersley-lis/stratified-hammersley-laws-luce.tex) · *current-research; internally audited*

The **139-page original research draft** is preserved as [PDF](archive/6178a99/output/pdf/luce-boundary-cycle-laws.pdf) and [LaTeX](archive/6178a99/papers/01-luce-boundary-cycle-laws/luce-boundary-cycle-laws.tex). It is an immutable provenance source, not an active monolithic editing target. Every principal theorem-and-proof package has now been assigned to a standalone paper. The regular-profile paper and the comparable-rate PD/GEM predecessor completed extraction, internal proof audit, and localized repair. The spectral PD/GEM manuscript now supersedes that predecessor, reproduces its proof framework, and extends its scope through a channel criterion; the earlier source and PDF remain [preserved](archive/macroscopic-pd-comparable/README.md). The independently developed stratified-Hammersley/LIS paper has also been registered, audited, and locally repaired; it is not an extraction from the archived monolith. The five thematic papers have standalone extractions and internal audits. The 1 December audits document the boundary corrections and endpoint revisions. Three general endpoint papers have public Hexagon editions, and the direct Sukhatme proof is retained here as a companion. [Boundary review](audits/boundary-review-2026-12-01.md) · [Endpoint review](audits/endpoint-family-2026-12-01.md). See the [consolidated migration table](notes/migration-plan.md), theorem-specific audit files under [`audits/`](audits/), and old-label/new-label maps under the corresponding paper directories. No principal theorem remains only in the monolith.

## Paper summaries

### Mesoscopic cycles of comparable-rate Luce permutations

[PDF](output/pdf/mesoscopic-luce-cycles.pdf) · [LaTeX](papers/mesoscopic-switching/mesoscopic-luce-cycles.tex)

For arbitrary triangular arrays of positive rates with a fixed largest-to-smallest ratio, this paper proves the mesoscopic uniform-permutation law

$$
\mathbb E C_{n,r}\sim \frac1r
$$


uniformly whenever the cycle length tends to infinity but remains $o(n)$. More generally, if $a_n\to\infty$ and $a_n=o(n)$, the point process of cycle lengths divided by $a_n$ converges vaguely to the scale-invariant Poisson process with intensity $dx/x$.

The proof develops the switching calculus used throughout the later series: a marked involutive clock-swap identity, selected-factor moment bounds, and a finite-endpoint mixing theorem in mean conditional total variation. It proves the short-root estimate internally and therefore does not depend on the macroscopic Poisson–Dirichlet theorem.

**Status:** full internal proof review completed on 30 November 2026. A new corollary proves joint independence at any fixed number of separated mesoscopic scales. Published on Hexagon on 1 December 2026 as [2612.00049v1](https://hexagonmath.org/abs/2612.00049v1).

### An Erdős–Turán law for comparable-rate Luce permutations

[PDF](output/pdf/luce-erdos-turan.pdf) · [LaTeX](papers/erdos-turan-order/luce-erdos-turan.tex)

This paper proves that the classical Erdős–Turán central limit theorem for permutation order survives throughout the comparable-rate Luce class, with no limiting rate profile:

$$
\frac{\log\mathrm{ord}(\sigma_n)-\frac12(\log n)^2}
{\sqrt{\frac13(\log n)^3}}
\Rightarrow N(0,1).
$$


The additive cycle-product statistic is handled by the marked switching theory, while an exact rate-oriented three-clock identity controls the arithmetic difference between the product and least common multiple of the cycle lengths through a uniform two-cycle factorial-moment estimate.

**Status:** the complete proof and its switching interfaces passed the 1 December internal review. New corollaries give exact-mean centering, an $L^1$ first-order law, and conditional Gaussian convergence for independent random rate environments with tight rate ratios. This answers the CDK permutation-order question for comparable arrays; unbounded deterministic rate ratios remain outside the theorem.

### A Sharp Berry–Esseen Theorem and First Edgeworth Expansion for the Erdős–Turán Law of Comparable-Rate Luce Permutations

[PDF](output/pdf/luce-edgeworth.pdf) · [LaTeX](papers/sharp-order-edgeworth/luce-edgeworth.tex)

This quantitative supplement strengthens the scalar Erdős–Turán law. Writing $O_n=\mathrm{ord}(\sigma_n)$, $m_n=\mathbb E\log O_n$, and $L=\log n$, it states

$$
d_{\mathrm K}\left(
\frac{\log O_n-m_n}{\sqrt{L^3/3}},N(0,1)
\right)
\le \frac{C_\kappa}{\sqrt L},
$$


together with the first Edgeworth correction

$$
\mathbb P\left\lbrace
\frac{\log O_n-m_n}{\sqrt{L^3/3}}\le x
\right\rbrace
= \Phi(x)-\frac{\sqrt3}{8}(x^2-1)\varphi(x)L^{-1/2}
+O_\kappa\left(L^{-3/5}(\log L)^{1/5}\right).
$$


The proof combines polynomial endpoint control, prime-power linearization, compound-Poisson approximation, an extended Fourier window, and bounds for the nonlinear arithmetic remainder.

The 1 December audit covered the full nonlinear arithmetic argument. Optimizing its prime-power cutoff gives the displayed error and the sharp Kolmogorov constant $\sqrt{3}/(8\sqrt{2\pi})$. Zacharovas obtained the same first correction and a sharper remainder for the uniform permutation. The result here uses the exact mean for each comparable-rate array and refines the comparable-rate answer to the order-distribution question of Chatterjee, Diaconis and Kim (p. 140). [Proof and literature audit](audits/order-and-lis-submission-review-2026-12-01.md).

### Functional Erdős–Turán and total-cycle laws

[PDF](output/pdf/functional-luce-erdos-turan.pdf) · [LaTeX](papers/functional-erdos-turan/functional-luce-erdos-turan.tex)

For arbitrary comparable-rate triangular arrays, define the cycle-count and truncated-order processes by

$$
K_n(t)=\sum_{r\le n^t}C_{n,r},
\qquad
\mathcal O_n(t)=\log\mathrm{lcm}\lbrace r\le n^t:C_{n,r}>0\rbrace.
$$


This paper proves their joint functional convergence to the common Brownian field

$$
\left(
\frac{K_n(t)-t\log n}{\sqrt{\log n}},
\frac{\mathcal O_n(t)-\frac12t^2(\log n)^2}
{\sqrt{\frac13(\log n)^3}}
\right)
\Rightarrow
\left(W(t),\sqrt3\int_0^t udW(u)\right).
$$


In particular it gives the total-cycle CLT and the joint endpoint Gaussian law, whose cycle-count/order correlation is $\sqrt3/2$.

The main intermediate theorem is a growing-dimensional product-Poisson approximation for all cycle counts in a logarithmically truncated window. It is obtained from the marked switching identity by an approximate Campbell formula and configuration-space Poisson Stein method, after which short and long cycles are restored.

The 1 December revision makes uniform exact-mean centering explicit, extends conditional process convergence to independent random rates with tight maximum-to-minimum ratios, and gives the empirical logarithmic cycle-length Brownian bridge. The classical uniform-permutation process and bridge results of DeLaurentis–Pittel are expressly credited.

**Status:** complete internal proof and reference review, with exact upstream interfaces recorded. The joint limit partially answers the cycle/order questions of Chatterjee–Diaconis–Kim for comparable rates; it does not cover arbitrary positive arrays.

### Poisson approximation and lattice Edgeworth expansions for total Luce cycles

[PDF](output/pdf/total-cycle-edgeworth.pdf) · [LaTeX](papers/total-cycle-edgeworth/total-cycle-edgeworth.tex)

Let $K_n$ be the total number of cycles and $\mu_n=\mathbb E K_n$. For comparable-rate Luce permutations this paper proves the stronger exact-mean Poisson approximation

$$
d_{\mathrm{TV}}\left(\mathcal L(K_n),\mathrm{Pois}(\mu_n)\right)
= O_\kappa\left(\frac{1}{\log n}\right),
$$


which yields the sharp Berry–Esseen order $(\log n)^{-1/2}$. Its first lattice Edgeworth expansion determines the exact leading Kolmogorov constant $2/(3\sqrt{2\pi})$.

The paper also gives bounded mean and variance-minus-mean corrections, a continuity-corrected second-order lattice expansion with error $O_\kappa((\log n)^{-3/2})$ retaining the exact coefficient $\mathrm{Var}K_n-\mu_n$, and signed Poisson–Charlier approximations at every fixed order. The new final corollary combines the switching expansion with the independently proved uniform analytic theorem to remove every fixed-order log-log loss. The proof uses a passive-mark Poisson core from the switching theory and discrete Poisson smoothing; it does not use the nonlinear arithmetic analysis required for logarithmic permutation order.

**Status:** current research manuscript. Exact-mean centering and the lattice phase are essential for its quantitative expansions. The later [analytic mod-Poisson paper](output/pdf/luce-mod-poisson.pdf) establishes the profile-dependent mean and limiting higher factorial cumulants under regular positive profiles.

### Analytic mod-Poisson convergence for Luce permutations

[PDF](output/pdf/luce-mod-poisson.pdf) · [LaTeX](papers/mod-poisson/luce_mod_poisson.tex)

For arbitrary comparable-rate triangular arrays, the paper proves a uniform complex normal-family bound near z = 1 for the normalized total-cycle generating function. For positive continuous rate profiles, it proves locally uniform analytic mod-Poisson convergence on a fixed complex neighborhood of z = 1:

$$
n^{1-z}\mathbb{E} z^{K_n}\longrightarrow
\frac{e^{A_f(z-1)}}{\Gamma(z)}.
$$

The profile correction is the Fredholm determinant constant; after centering by the exact mean, the analytic residue is universal on that neighborhood. Neither convergence on the full imaginary axis nor an identified residue for arbitrary comparable arrays without a limiting profile is asserted. The proof uses an exact uniform-clock component, a summable real-fugacity switching estimate, and the residual marked-cycle Poisson limit. Its model-specific asymptotic inputs are the regular-profile local-entry/envelope theorem and the macroscopic uniform-root law; the marked switching identity is cited from the mesoscopic manuscript. It does not assume the earlier higher-factorial-cumulant result.

**Status:** internally audited current-research manuscript, not independently refereed. See the [proof and dependency audit](audits/mod-poisson-proof-audit.md).

### Microscopic–macroscopic independence and Poisson peeling

[PDF](output/pdf/luce-independence-peeling.pdf) · [LaTeX](papers/independence-peeling/luce_independence_peeling.tex)

Under a positive continuous rate profile, every fixed vector of short-cycle counts is asymptotically independent of the entire ranked macroscopic PD(1) partition. The result includes mixed factorial-moment factorization and uniform mixed moments for macroscopic threshold counts. Its finite-deletion proof uses conditional regular-history estimates, not just the marginal PD limit.

Section 5 gives a finite factorization estimate for the total count and the ranked partition. It yields independent Gaussian and PD(1) limits for the ordinary Sukhatme rates and each fixed positive power with its own deterministic centering. [Proof audit](audits/count-partition-independence.md).

For arbitrary comparable-rate arrays, a quantitative two-annulus Poisson comparison retains the remaining count as a passive mark. The iterated conclusion is a scalar convolution approximation, not simultaneous independence of all original annular counts. An appendix gives an analytic cutoff law for the limiting PD(1) partition on the complex domain $|w|-\mathrm{Re}(w)<1$, with a uniform $O(\epsilon)$ error on bounded nonnegative real intervals. This is a threshold error for the limiting partition, not a finite-size Luce convergence rate.

**Status:** internally audited current-research manuscript. The scalar total-cycle mean shift and mod-Poisson theorem are cited for context, not rederived or imported as premises. See the [targeted proof audit](audits/independence-peeling-proof-audit.md) and [dependency map](DEPENDENCIES.md).

### Boundary laws for Luce rankings

[PDF](output/pdf/boundary-laws.pdf) · [LaTeX](papers/boundary-laws/boundary-laws.tex)

This paper isolates the finite top-window identities and infinite bottom-window leakage theory from the archived monolith. It proves that the exact top-window total-variation distance equals the collision probability of the corresponding product sample, gives the exact one-sided relative defect, and identifies the total mass lost by a limiting bottom-window law. A vanishing-block construction records why permuton convergence alone cannot control microscopic statistics.

The bottom labels and clock heights converge jointly, including coordinates that escape every finite set. A sharp small-atom criterion for the top-window birthday approximation follows from Camarri and Pitman. Two counterexamples concern Theorems 3.1 and 3.2 on page 147 of the published CDK paper and in its preprint. Remark 3.6(a) already points to heavy-atom limits. See the [December proof and literature review](audits/boundary-review-2026-12-01.md).

### Bottom-window universality for permuton-sampled Luce permutations

[PDF](output/pdf/bottom_window_luce.pdf) · [LaTeX](papers/bottom-window-universality/bottom_window_luce.tex)

For a measurable profile regularly varying with positive index at an isolated vanishing endpoint, normalized permuton-sample clocks converge almost surely in $c_0$ to independent exponential marks divided by the corresponding powers of Poisson arrival times. For p at least one, convergence holds in $\ell^p$ exactly when p times the endpoint index exceeds one. Every fixed bottom window eventually agrees under the coupling, yielding both quenched and annealed total-variation convergence. The exact profile-grid limit instead uses powers of the deterministic label lattice; the stated grid-profile approximation is a separate sufficient condition for identifying its permuton with the sampled one.

The paper gives the last-label distribution and its stretched-exponential tail, the large-exponent exact-versus-sampled comparison, a proof of a crossing of the last-label probabilities above exponent one, and joint Gaussian log-label fluctuations independent of the critical extreme-clock heights. Several vanishing sides yield a superposition of independent races when their relative rate scales converge. The Poisson–Dirichlet corollary concerns normalized clock values. The power-law last-pick construction and linear last-label constant recover earlier results of Pitman--Tran, and the logarithmic scalar-tail calculation uses the Weibull-product asymptotic of Arendarczyk--Dębicki. These relationships are recorded explicitly in the manuscript and its audit.

**Status:** internally audited current-research manuscript. All proof inputs are external standard results or arguments supplied in the paper; it has no active-paper dependencies. See the [proof and scope audit](audits/bottom-window-universality-proof-audit.md).

### Sukhatme fixed points and the terminal Poisson process

[PDF](output/pdf/sukhatme-fixed-points.pdf) · [LaTeX](papers/sukhatme-fixed-points/sukhatme-fixed-points.tex)

For the singular decreasing-rate profile, this paper proves logarithmic fixed-point growth, a local terminal Poisson point process on logarithmic coordinates, and all fixed factorial-moment asymptotics. Its proof combines a death-process envelope with anisotropic saddle and local-limit analysis.

Direct proof for linear rates. All main conclusions specialize from the endpoint-regular manuscript. Hold as a repository companion. [Audit and version comparison](audits/endpoint-family-2026-12-01.md).

### Local Poisson Limits for Fixed Points of Endpoint-Regular Luce Permutations

[PDF](output/pdf/endpoint-regular-universality.pdf) · [LaTeX](papers/endpoint-regular-universality/endpoint-regular-universality.tex)

For uniformly endpoint-regularly varying terminal arrays, the paper proves a logarithmic fixed-point Poisson process, displacement and tangent-measure laws, a multiplicative endpoint kernel, and a microscopic endpoint permutation limit. Its proof uses endpoint-specific anisotropic saddle and local-limit analysis.

Local Poisson fixed points, displacement, tangent measure and almost-sure stabilization of direct and inverse microscopic ranks under common exponential clocks. [Audit and version comparison](audits/endpoint-family-2026-12-01.md).

### Poisson Approximation for the Total Number of Fixed Points of Endpoint-Regular Luce Permutations

[PDF](output/pdf/global-endpoint-poisson.pdf) · [LaTeX](papers/global-endpoint-poisson/global-endpoint-poisson.tex)

This paper strengthens the endpoint fixed-point theory to a global total-variation Poisson approximation with exact mean. Its Stein--Chen proof constructs an approximate Palm coupling by terminal-rank transposition and controls the likelihood ratio, quantitative saddle error, and two-cycle correction.

Quantitative approximation of the divergent fixed-point count by a Poisson law with exact mean, with total-variation error of order $1/\sqrt{\log n}$. The standardized count is asymptotically normal. Includes the Sukhatme case of BCD §5.2. [Audit and version comparison](audits/endpoint-family-2026-12-01.md).

### Short Cycles in Logarithmic Windows of Endpoint-Regular Luce Permutations

[PDF](output/pdf/endpoint-short-cycles.pdf) · [LaTeX](papers/endpoint-short-cycles/endpoint-short-cycles.tex)

This paper proves the joint law of every fixed collection of short cycle lengths in the endpoint-singular regime. Their expectations grow logarithmically with constants given by convolution traces of the endpoint kernel, and the normalized cycle counts converge jointly to one.

Fixed-length convolution coefficients and joint factorial-moment asymptotics on arbitrary intervals of diverging logarithmic width, with a uniform bound on cycles crossing a given cutoff. Partial result for the joint-cycle question of BCD §5.2. [Audit and version comparison](audits/endpoint-family-2026-12-01.md).

### Microscopic cycles and sparse entries for regular Luce profiles

[PDF](output/pdf/regular-profile-cycles.pdf) · [LaTeX](papers/regular-profile-cycles/regular-profile-cycles.tex)

For sampled positive continuous profiles

$$
\theta_{n,i}=a_n\bigl(f(i/n)+\varepsilon_{n,i}\bigr),
\qquad
\max_i|\varepsilon_{n,i}|\to0,
$$


this paper proves joint independent Poisson limits for every fixed vector of cycle counts. Their means are cyclic traces of the microscopic Luce kernel, and those limiting means satisfy

$$
\lambda_r=\frac1r+O\left(\frac{q^r}{r}\right)
$$


for some $q<1$ depending on the limiting profile.

The same local-entry theory yields fixed-width diagonal-band Poisson laws, sparse-entry and thin-graph laws, deterministic-permutation overlap laws, and a transverse thin-curve theorem. The proof develops the separated bulk local estimate together with endpoint, collision, gap, and target-crowding envelopes sufficient to sum fixed factorial moments globally.

**Status:** audited current manuscript. The October extraction was checked against the frozen monolith. The 30 November review added the explicit trace bound and the spatial sparse-entry theorem. [Review and repair record](audits/regular-profile-repair-record.md).

### Poisson–Dirichlet universality under arbitrary rate arrangements

[PDF](output/pdf/spectral-poisson-dirichlet-luce.pdf) · [LaTeX](papers/macroscopic-pd/spectral-poisson-dirichlet-luce.tex)

Normalize each rate vector by its largest rate, and let $ν_n$ be the empirical distribution of the normalized rates. If $ν_n$ converges weakly to a law $ν$ with no atom at zero, then ranked normalized cycle lengths converge in $\ell^1$ to $\mathrm{PD}(1)$, the size-biased deletion sequence converges in $\ell^1$ to $\mathrm{GEM}(1)$, and a uniform-root cycle fraction converges to $\mathrm{Unif}(0,1)$. The rates may be assigned to labels in any deterministic order. The same conclusions hold when every subsequential empirical limit gives zero mass to zero.

The criterion recovers the complete comparable-rate theorem and proves the macroscopic and longest-cycle limits for every rearrangement of the Sukhatme rates, power spectra, and positive regularly varying spectra of positive index. The longest normalized cycle has convergence of every positive moment. A random-environment corollary gives conditional convergence in probability when random rates, independent of the exponential variables, have empirical laws converging in probability to a deterministic qualifying limit.

A bounded occupation estimate for injective paths controls every finite slab partition. It gives conditional root and deletion estimates and a regeneration proof. It requires no Hilbert–Schmidt assumption. Two further theorems establish a gap from geometric bounds on successive dyadic shell masses and prove that an eventually positive, slowly varying lower tail tending to zero has channel norm one. Corollary 9.3 answers both parts of Question 9.3 of the [published first version](https://hexagonmath.org/abs/2612.00052v1) in the negative. With an atom at zero, two arrangements of the same two-rate spectrum give different limits.

The repository revision gives a direct two-colour proof of the marginal laws. For any fixed rate ratio the Wasserstein error in the ell-one metric has sharp order (log n)/n for both ranked and size-biased cycles. A trimmed rate band gives finite bounds for power spectra and a sufficient growth range for log-linear spectra. The spectral proofs and conditional estimates used in the independence paper remain in Sections 2–9. [Two-colour proof audit](audits/macroscopic-pd-marking.md). The Hexagon table above records the deposited versions. It supersedes the [comparable-rate predecessor](archive/macroscopic-pd-comparable/README.md), which remains immutable provenance. See the [spectral proof and integration audit](audits/spectral-pd-proof-audit.md) and [theorem migration map](papers/macroscopic-pd/THEOREM_MIGRATION.md). The broader marginal cycle theorem does not extend the hypotheses of the microscopic, mod-Poisson, or independence papers.

### Stratified Hammersley Laws for Luce Permutations

[PDF](output/pdf/stratified-hammersley-laws-luce.pdf) · [LaTeX](papers/stratified-hammersley-lis/stratified-hammersley-laws-luce.tex)

A row-stratified Hammersley theorem gives the full longest-chain field for independent continuous points with exactly one point per deterministic vertical fibre, under uniform convergence to a continuous row density. The field converges uniformly with fixed-deviation exponential tails, all finite moments, and localization of near-maximal chains. Ranking independent scores transfers this result to regular Luce profiles and Gaussian Thurstone–Mosteller rankings. Under positive continuous Luce profiles and uniformly comparable sparse profile errors, the normalized LIS and LDS have deterministic variational limits.

For endpoint-degenerate profiles with dyadically comparable terminal rates, the increasing and reflected decreasing shape fields converge uniformly on the closed square, with a truncation error of order $\sqrt{δ}$ when the last fraction $δ$ of labels is removed. This includes the decreasing-rate Sukhatme profile. Reversal gives both terminal constants for increasing Sukhatme rates. An explicit trial path gives the rigorous lower bound $\mathcal L_{\mathrm{Suk}}>3.0602$. For geometric weights $α^{n-i+1}$, $α>1$, the LIS divided by $n$ converges to a speed strictly between zero and one.

These first-order laws partially answer the LIS questions of Chatterjee, Diaconis and Kim and of Borga, Chatterjee and Diaconis. Borga and Dubach independently obtained the ordinary Sukhatme LIS constant. Their logarithmic-block theorem covers arbitrary nonincreasing arrays. The subsequent manuscripts identify fluctuations for ordinary Sukhatme weights and for all fixed positive C¹ profiles. A degenerate global optimum gives a logarithmic shift above the shape and a standard Gumbel law about the implicit center. The separate discontinuous three-plateau example has an explicit center on the fluctuation scale. The full RSK surface is another open question. [Ordinary weights](audits/luce-lis-fluctuations.md) · [Positive profiles](audits/regular-lis-fluctuations.md). [Borga and Dubach](https://arxiv.org/abs/2610.30382v2) · [1 December proof and literature audit](audits/order-and-lis-submission-review-2026-12-01.md) · [October proof record](audits/stratified-hammersley-proof-audit.md).

## Preservation and review

The initial import pins the original collection at commit `6178a99a8f2ee7b6416edd026e7780b9b8fa9fa0`. Original sources, PDFs, licenses, and historical audits are immutable hash-checked archival records. The invalid historical total-cycle candidate remains separate from the later functional and quantitative proofs. Five frozen Markdown files retain original GitHub rendering or link defects. The archive manifest pins their bytes. For the current results, use the [active manuscripts](#current-manuscripts). The [file-by-file rendering review](https://github.com/long-mathematics/luce-tsetlin-permutations/pull/74) identifies the affected originals.

The regular-profile paper preserves the archived blocks and earlier clarifications. Its 30 November review adds an explicit trace bound and a spatial sparse-entry Poisson theorem outside those blocks, and compares the overlapping Sellke–Wang results. Its audit covers the separated local estimate, endpoint/collision envelopes, improper integrability, factorial moments, total variation, long traces, sparse entries, and deterministic overlaps; its localized repairs are recorded and regression-checked. The comparable-rate PD/GEM extraction and its six localized repairs remain hash-checked historical records. The spectral replacement retains that framework and adds the channel factorization, late-row contraction, regularly varying gap, and proved dyadic and slowly varying boundary results. Its five mathematical repairs and downstream interface migration are documented separately. The historical extraction checks continue to run against the preserved predecessor, while the active spectral source has its own scope and reference checks. This remains an internal review, not formal verification or independent external refereeing.

[Preservation manifest](archive/manifest.json) · [Import mapping](notes/import-record.json) · [Source proof notes](archive/total-cycle-source-notes/README.md) · [Total-cycle integration audit](audits/total-cycle-integration.md) · [PD/GEM extraction record](audits/macroscopic-pd-extraction.md) · [PD/GEM proof audit](audits/macroscopic-pd-proof-audit.md) · [PD/GEM repair record](audits/macroscopic-pd-repair-record.md) · [Spectral PD/GEM audit](audits/spectral-pd-proof-audit.md) · [Theorem migration map](papers/macroscopic-pd/THEOREM_MIGRATION.md) · [Migration plan](notes/migration-plan.md)

Compilation, finite computations, extraction regression checks, and CI are not independent refereeing, novelty certification, or formal verification. Formalization has not started in this repository.

## Related collection

The original [Nonuniform Random Permutations](https://github.com/long-mathematics/nonuniform-random-permutations) repository retains the historical snapshots and now points here as the canonical editing destination for the migrated Luce series. Riffle, shelf, Thorp, and caching manuscripts remain there. Preserved copies are not independent editing targets.

## Build and checks

On Debian/Ubuntu install `latexmk`, `texlive-latex-extra`, `texlive-fonts-recommended`, `texlive-science`, `lmodern`, `poppler-utils`, `python3`, `python3-numpy`, `python3-scipy`, `python3-sympy`, and `make`.

```sh
make test       # catalog, dependency, status, links, extraction, and regression checks
make pdf        # refresh deterministic active PDF snapshots
make check      # frozen hashes and byte-identical active PDF rebuilds
make verify     # exact finite and numerical consistency programs
```

With the same TeX toolchain, snapshot builds are independent of the checkout directory. The builder fixes the default PDF identifier metadata while respecting explicit identifier settings in a manuscript.

Every active source and PDF is recorded in [the PDF manifest](output/pdf/manifest.json). Review logs are uploaded as CI artifacts. The catalog is [papers.json](papers.json). See [contribution rules](CONTRIBUTING.md) and [license scope](LICENSE.md).

[October 2026 research sources and verification code](research/2026-10/README.md).
