# Theorem status

Status date: 1 December 2026.

This is the canonical theorem/review map for the active Luce/Tsetlin manuscript series. It separates **catalog status** (the machine-readable state in `papers.json`) from **mathematical review state**. Neither an internal audit nor CI is independent external refereeing or formal verification.

## Status vocabulary

The catalog uses exactly three active-document states:

- **`imported`**: provenance-preserved active source; no new full-paper review is implied.
- **`current-research`**: an active integrated research manuscript whose proof dependencies and review boundary are documented.
- **`working`**: an active manuscript that has not yet been promoted to current-research status.

The human review state is more precise:

- **Scoped review only**: named modules or interfaces have been checked, but no full-paper audit is claimed.
- **Current research / integrated review**: the active proof and named dependency interfaces are documented, but no end-to-end adversarial audit is claimed.
- **Audit passed, repairs pending**: an adversarial audit found no fatal gap, but its localized clarifications have deliberately not yet been applied; the catalog therefore remains `working`.
- **Audited current manuscript**: an adversarial audit found no fatal gap, all approved localized repairs were applied, and regression checks preserve theorem scope.
- **Historical rejected candidate**: preserved provenance that is explicitly excluded from active dependency chains.
- **Open**: a conjecture or research target not promoted as a theorem.

## Canonical manuscript-level map

The rows below are in the same order as `papers.json`. Every active manuscript appears exactly once.

| ID | Manuscript | Catalog status | Review state | Principal theorem package and scope |
| --- | --- | --- | --- | --- |
| `mesoscopic-switching` | Mesoscopic cycles of comparable-rate Luce permutations | `current-research` | End-to-end internal review, 30 November 2026 | For arbitrary comparable-rate triangular arrays, mesoscopic first moments are asymptotic to 1/r uniformly for r→∞ with r=o(n), and rescaled mesoscopic cycle lengths converge to the scale-invariant Poisson process. The marked switch, selected-factor estimates, finite-endpoint comparison, intensity concentration, and tilted Laplace-functional proof have been reviewed end to end. A new corollary gives joint independence across any fixed number of asymptotically separated mesoscopic scales. |
| `erdos-turan-order` | An Erdős–Turán Law for Comparable-Rate Luce Permutations | `current-research` | Complete internal proof review, 1 December 2026 | The logarithmic-order CLT holds for arbitrary comparable arrays, with exact-mean centering and an L1 first-order law. Independent random environments with tight rate ratios have conditional Gaussian convergence in probability. The three-clock identity and product–LCM bound are checked; no sharp-order arithmetic conclusion is imported. |
| `sharp-order-edgeworth` | A Sharp Berry–Esseen Theorem and First Edgeworth Expansion for the Erdős–Turán Law of Comparable-Rate Luce Permutations | `current-research` | [Internal proof review, 1 December 2026](audits/order-and-lis-submission-review-2026-12-01.md) | For any fixed comparability ratio and exact-mean centering, the first CDF correction has uniform error of order $L^{-3/5}(\log L)^{1/5}$, with $L=\log n$. The sharp Kolmogorov constant is $\sqrt{3}/(8\sqrt{2\pi})$. |
| `functional-erdos-turan` | Functional Erdős–Turán and Total-Cycle Laws for Luce Permutations | `current-research` | Complete internal proof review, 1 December 2026 | Bivariate functional count/order limit, uniform exact-mean centering, bounded logarithmic-scale Gaussian field, and empirical Brownian bridge. Independent random environments with tight rate ratios satisfy conditional process convergence in probability. Count-only and arithmetic order branches retain distinct dependencies. |
| `total-cycle-edgeworth` | Poisson Approximation and Lattice Edgeworth Expansions for Total Luce Cycles | `current-research` | Current research / integrated review | Gives exact-mean Poisson approximation, sharp normal approximation, first and second lattice Edgeworth expansions, variance control, and the fixed-order signed Poisson--Charlier hierarchy. Expansion order is fixed; no analytic mod-Poisson residue or limiting profile mean constant is inferred. The 30 November review adds log-free fixed-order errors using the independent uniform analytic theorem: Poisson error O(1/log n), second signed error O((log n)^(-3/2)), and bounded mean and variance-minus-mean corrections. |
| `mod-poisson` | An Exact Uniform Component and Analytic Mod-Poisson Convergence for Luce Permutations | `current-research` | Internally audited draft, with exact companion inputs and remaining external-review boundary recorded | Uniform local complex bound for arbitrary comparable rates; analytic mod-Poisson convergence for positive continuous profiles; exact-mean universal residue and universal fixed higher factorial cumulants. |
| `independence-peeling` | Microscopic–Macroscopic Independence and Poisson Peeling for Luce Permutations | `current-research` | Internally audited; targeted conditional-interface and switching review recorded | Under regular positive profiles, fixed short-cycle vectors and the entire ranked PD(1) partition converge jointly and independently, with mixed factorial moments. Comparable rates suffice for the finite two-annulus passive-mark comparison and fixed-order scalar peeling. The independent appendix now gives the analytic PD cutoff law on `|w| - Re(w) < 1`, with O(epsilon) error on bounded nonnegative real intervals. |
| `boundary-laws` | Boundary Laws for Luce Rankings | `current-research` | Audited, version-specific comparison | Joint pathwise convergence identifies all retained labels and all escape heights. Camarri and Pitman give a sharp small-atom criterion for the Luce top window. The two counterexamples address the hypotheses printed on page 147 of CDK and in arXiv v1. The majorization direction in Remark 3.6(b) is clarified. |
| `bottom-window-universality` | Bottom-Window Universality for Permuton-Sampled Luce Permutations | `current-research` | Internally audited; prior-work and proof-scope review recorded | At an isolated regularly varying vanishing endpoint, the normalized clock sequence converges almost surely in c-zero and in the sharp summable ell-p range. Fixed bottom windows stabilize under the Poisson-spacings coupling and converge in quenched and annealed total variation. The paper also gives last-label laws and tails, a clock-value Poisson–Dirichlet corollary, exact-profile comparison, and a marked Gaussian critical limit, a rigorous crossing of the two last-label probabilities, and a multiple-side superposition theorem. |
| `sukhatme-fixed-points` | Sukhatme Fixed Points and the Terminal Poisson Process | `working` | Audited specialization; standalone deposit held | Direct proof for linear rates. All main conclusions specialize from the endpoint-regular manuscript. Hold as a repository companion. |
| `endpoint-regular-universality` | Local Poisson Limits for Fixed Points of Endpoint-Regular Luce Permutations | `current-research` | Internally audited and strengthened | Local Poisson fixed points, displacement, tangent measure and almost-sure stabilization of direct and inverse microscopic ranks under common exponential clocks. |
| `global-endpoint-poisson` | Poisson Approximation for the Total Number of Fixed Points of Endpoint-Regular Luce Permutations | `current-research` | Internally audited and strengthened | Quantitative approximation of the divergent fixed-point count by a Poisson law with exact mean, with total-variation error of order $1/\sqrt{\log n}$. The standardized count is asymptotically normal. Includes the Sukhatme case of BCD §5.2. |
| `endpoint-short-cycles` | Short Cycles in Logarithmic Windows of Endpoint-Regular Luce Permutations | `current-research` | Internally audited and strengthened | Fixed-length convolution coefficients and joint factorial-moment asymptotics on arbitrary intervals of diverging logarithmic width, with a uniform bound on cycles crossing a given cutoff. Partial result for the joint-cycle question of BCD §5.2. |
| `regular-profile-cycles` | Microscopic Cycles and Sparse Entries for Regular Luce Profiles | `current-research` | **Audited current manuscript** | Under the exact sampled positive continuous-profile hypothesis, fixed cycle vectors converge to independent Poisson laws with cyclic-trace means; the means approach 1/r exponentially. The same paper gives diagonal-band, sparse-entry, thin-graph, deterministic-overlap, and transverse-curve laws. Audit-approved clarifications were applied and regression-checked. The 30 November full proof review adds an explicit rate-ratio trace bound and a spatial sparse-entry Poisson theorem, with the fixed-cycle scope retained and Sellke–Wang overlap acknowledged. |
| `macroscopic-pd` | Poisson–Dirichlet Universality for Luce Permutations with No Limiting Rate Mass at Zero | `current-research` | **Audited current manuscript** | The no-atom-at-zero criterion gives GEM(1) and PD(1) convergence in ell-one and a uniform-root Uniform(0,1) limit for arbitrary deterministic rate assignments. Its subsequential form recovers all comparable arrays. Positive-index regularly varying spectra, including every Sukhatme rearrangement, satisfy the criterion. The dyadic-gap and slowly varying no-gap results are proved theorems. |

| `stratified-hammersley-lis` | Stratified Hammersley Laws for Luce Permutations | `current-research` | [Internal proof review, 1 December 2026](audits/order-and-lis-submission-review-2026-12-01.md) | The regular theorem gives both fields and localization. Dyadically comparable endpoint profiles admit uniform increasing and reflected decreasing shape fields on the closed square, fixed-deviation tails, and convergence of all finite moments. Geometric Sukhatme arrays have a deterministic positive linear LIS speed with explicit bounds. |
| `sukhatme-total-cycles` | The total number of cycles of a Sukhatme permutation | `current-research` | [Internal proof audit](audits/sukhatme-total-cycles.md) | For ordinary Sukhatme rates the full count approaches a Poisson law of parameter $c\log n$ in total variation, with a lattice local CLT and matching leading mean and variance. The same holds for fixed positive powers, with power-dependent coefficient. Uniformly endpoint-regular arrays have a first-order law. |
| `sukhatme-order` | The order of a Sukhatme permutation | `current-research` | [Internal proof audit](audits/sukhatme-order.md) | Scalar and functional Erdős–Turán laws for ordinary weights and monotone terminal arrays satisfying two-sided power bounds. Fixed powers have a joint Gaussian count and log-order limit. |
| `luce-lis-fluctuations` | Edge fluctuations and maximizing curves for Luce increasing subsequences | `current-research` | [Internal proof audit](audits/luce-lis-fluctuations.md) | Full limiting distribution and convergence of moments for ordinary Sukhatme weights, fixed positive powers, and positive nonincreasing C¹ profiles. The law uses a standard directed landscape with an explicit quadratic path penalty. Full two-rate fluctuation classification, finite nonincreasing step-profile laws, shape-centered Tracy–Widom convergence for any nonincreasing array of vanishing relative spread, and uniqueness of every finite-value nonincreasing smooth-profile maximizer. |
| `regular-lis-fluctuations` | Stable and degenerate fluctuations of increasing subsequences in Luce permutations | `current-research` | [Internal proof audit](audits/regular-lis-fluctuations.md) | For fixed positive C¹ profiles, all stable maximizing curves have independent directed-landscape contributions. At a degenerate global maximum the exact coefficient of the logarithmic excess is determined by the largest order of contact at the cut. A unique quartic smooth example has coefficient $16^{-2/3}$. One- and two-pin logarithmic probabilities are identified for the original model. When a global maximizer is degenerate, the standard Gumbel law holds about the block-exceedance center for Poisson clocks, the fixed-size independent sample and deterministic rows. For the discontinuous critical three-plateau example the full centering is explicit, including the quartic exceedance prefactor of approximately 0.0205844461. The corresponding smooth-profile prefactor is conditional. |

## Precision and non-claims

The new `mod-poisson` manuscript proves a uniform local analytic bound for arbitrary comparable arrays but identifies its limiting analytic residue only under the sampled positive continuous-profile hypothesis, locally uniformly for complex z near 1. It does not assert convergence on the entire imaginary axis or an identified residue without profile convergence. Its two imported asymptotic theorems are the local-entry/envelope result of `regular-profile-cycles` and the macroscopic uniform-root result of `macroscopic-pd`; the switching identity from `mesoscopic-switching` is a cited finite identity. A manuscript-level internal proof audit and a second focused review found no fatal gap, but neither amounts to independent external refereeing.



For the quantitative total-cycle results, exact-mean centering is essential at the stated precision. The newer `mod-poisson` theorem yields `E K_n = H_n + O(1)` and `Var K_n - E K_n = O(1)` uniformly over comparable-rate arrays. These bounds do not justify replacing the exact mean inside the sharp lattice formulas, because the lattice phase can jump under an arbitrarily small centering error. The second-order Edgeworth formula retains the exact variance-minus-mean coefficient; an arbitrary comparable-rate array need not have a convergent profile or limiting coefficient. Signed approximants are not asserted positive, and the right-continuous lattice phase equals +1/2 at integers.

The regular-profile extraction is not extended to arbitrary comparable arrays, growing cycle lengths, endpoint-singular profiles, or a quantitative total-variation rate. The spectral PD/GEM replacement permits endpoint-singular spectra under the no-atom-at-zero criterion and recovers all comparable-rate arrays through its subsequential form. Its current two-colour theorem supplies a finite rate-band bound and the optimal order $(1+\log n)/n$ for a fixed rate ratio. It does not supply uniformity over arbitrary deletion histories. Its conditional root and deletion estimates apply to the specified regular histories and good slab data. The random-environment corollary concerns rates independent of the exponential variables whose empirical laws converge in probability to a deterministic qualifying limit; conditional convergence is in probability. Neither that corollary nor the broader marginal cycle theorem changes the hypotheses of the regular-profile, mod-Poisson, or independence-peeling manuscripts.

The boundary and endpoint papers completed the December review. Five standalone papers covering boundary laws, the bottom window, local and global fixed points, and short cycles have public receipts. The direct Sukhatme fixed-point draft remains a companion to the endpoint results. [Disposition and scope](audits/remaining-manuscripts-2026-12-01.md) · [Release records](submissions/).

The `independence-peeling` manuscript imports conditional regular-history root and deletion estimates from `macroscopic-pd`, a stronger interface than the unweighted root law used in `mod-poisson`. Its finite-deletion argument is uniform only for a fixed number of prescribed vertices on suitable good slab data. Its two-root absolute switching-intensity estimate is not replaced by the weaker mean-defect estimate used for scalar mod-Poisson growth. The iterated peeling law is scalar; growing windows, simultaneous all-annulus independence, and complex-tilted joint transforms are not asserted. The appendix cutoff error belongs to the limiting PD partition, not to the finite-n Luce partition.

The `bottom-window-universality` theorem assumes a regularly varying profile with a positive index and an essential positive lower bound away from the endpoint. The deterministic grid theorem uses pointwise lower bounds; a separate almost-everywhere grid-profile approximation suffices to identify its permuton with the sampled model. The endpoint hypotheses alone do not guarantee that identification. The Poisson point-process and Poisson–Dirichlet distribution identities are annealed laws of clock values, and the eventual-equality assertion uses the stated Poisson-spacings coupling. The power-law rank-permutation limit and linear last-label constant overlap Pitman--Tran's published results; the logarithmic scalar tail is an instance of the Arendarczyk--Dębicki Weibull-product lemma. The multiple-zero theorem uses convergent relative scales and side-local ranks. Existence of a crossover is proved. Its uniqueness, effective rates, and general critical scales remain open.

The standalone LIS paper gives a partial, first-order answer to the subsequence questions of Chatterjee–Diaconis–Kim and Borga–Chatterjee–Diaconis. Its ordinary Sukhatme LIS law overlaps [Borga–Dubach, Theorem 1.7](https://arxiv.org/abs/2610.30382v2). The explicit decreasing-rate trial-path bound exceeds 3.0602. Subsequent manuscripts give the [ordinary Sukhatme fluctuation law](audits/luce-lis-fluctuations.md) and [stable and degenerate positive-profile results](audits/regular-lis-fluctuations.md). The positive-profile manuscript proves a Gumbel law at a degenerate maximizer. This completes all ten distributional cases in the program’s five-statistic, two-regime accounting at the manuscript stage. Separate AI-assisted proof reviews are recorded in the positive-profile audit. Independent human proof review is outstanding. [December proof review](audits/order-and-lis-submission-review-2026-12-01.md) · [October localization audit](audits/stratified-hammersley-proof-audit.md).

## Spectral PD/GEM theorem register

The active spectral source retains the full criterion and distinguishes its proved boundary results from its remaining questions:

| Result | Label | Status and scope |
| --- | --- | --- |
| Arrangement-free criterion, Theorem 1.1 | `thm:main-spectral` | **Proved.** Weak convergence of maximum-normalized empirical laws to a law giving zero mass to zero implies the three cycle limits for every deterministic rate arrangement. |
| Subsequential criterion, Corollary 1.2 | `cor:subsequential-spectral` | **Proved.** Every weak subsequential limit must satisfy the criterion; a single limiting law and an extra uniform-gap assumption are unnecessary. |
| Independent random environments, Corollary 1.3 | `cor:random-environment` | **Proved.** Conditional bounded-Lipschitz convergence in probability when rates are independent of the exponential variables and their empirical laws converge in probability to a deterministic qualifying law. |
| Longest cycle, Corollary 1.4 | `cor:longest-cycle` | **Proved.** Convergence to the largest PD(1) part and convergence of every positive moment. |
| Regularly varying gap, Theorem 1.5 | `thm:rv-gap` | **Proved.** A lower tail regularly varying at zero with positive index has a spectral gap. Power and regularly varying rate spectra are covered by Corollaries 1.6–1.7. |
| Comparable arrays, Corollary 8.1 | `cor:comparable` | **Proved.** Recovers the predecessor's full theorem without empirical-law convergence. |
| Dyadic-doubling criterion, Theorem 9.1 | `thm:dyadic-doubling` | **Proved; promoted from conjecture.** Eventually positive shell masses with successive ratios between fixed positive constants strictly below one give a gap, including atomic or singular laws. |
| Slowly varying boundary, Theorem 9.2 | `thm:slow-boundary` | **Proved; promoted from conjecture.** An eventually positive, slowly varying lower tail tending to zero has $q(ν)=1$. Theorem 1.1 still gives PD(1) for every arrangement. |

See the [spectral audit](audits/spectral-pd-proof-audit.md) for the five repaired proof points and the [migration map](papers/macroscopic-pd/THEOREM_MIGRATION.md) for the exact predecessor interfaces.

## Historical material

The original total-cycle / Conjecture 13.2 resolution candidate is a **Historical rejected candidate**. The later Campbell--Stein proof does not reinstate its proposed profile expectation expansion.

The comparable-rate PD/GEM paper is a **superseded, proved predecessor**, preserved with its PDF and extraction map in [the comparable-rate archive](archive/macroscopic-pd-comparable/README.md). It is no longer a separate active paper or an active dependency; its full theorem is recovered by the spectral manuscript. Its historical audit findings and hashes remain valid for that preserved version.

No principal theorem-and-proof package remains only in the frozen 139-page monolith. The monolith-only remainder is introductory, transitional, concluding, or conjectural exposition, as recorded in `notes/migration-plan.md`.

## Open questions

Corollary 9.3 resolves both parts of Question 9.3 of the first Hexagon version. For every limiting rate law with no atom at zero, every deterministic arrangement gives PD(1), including when the channel norm is one. The two-block example establishes the scope of the atom condition. The two-colour revision answers Question 9.7 with finite-array bounds. It proves the optimal order for comparable rates, a polynomial bound under a uniform empirical polynomial tail or an empirical channel gap with bounded log-rate medians, and arbitrarily slow convergence under a limiting-law hypothesis alone. For Question 9.5 it gives a sufficient range up to limsup of the log-linear parameter divided by log n equal to one half. The exact transition, the multiscale endpoint phase (Conjecture 9.6), and the exact power-law gap (Question 9.8) remain open in this paper. The former dyadic and slowly varying conjectures are now Theorems 9.1 and 9.2.

The active `mod-poisson` manuscript establishes the sampled positive continuous-profile mean constant, locally uniform analytic convergence near z = 1, and the limits of every fixed higher factorial cumulant. For arbitrary comparable-rate arrays, it proves uniform bounds on the mean shift and higher factorial cumulants, but not an identified analytic limiting residue. Open extensions include broader rate-array limits, endpoint-singular or discontinuous profiles, and convergence on larger complex domains (including the full imaginary axis in stronger formulations). See the [scope and remaining-questions note](notes/working/profile-mod-poisson.md).

## Review records

The five thematic extractions have paired extraction, provenance, and historical proof-audit records:

| ID | Extraction record | Proof audit | Provenance map |
| --- | --- | --- | --- |
| `boundary-laws` | [record](audits/boundary-laws-extraction.md) | [audit](audits/boundary-laws-proof-audit.md) | [map](papers/boundary-laws/EXTRACTION_MAP.md) |
| `sukhatme-fixed-points` | [record](audits/sukhatme-fixed-points-extraction.md) | [audit](audits/sukhatme-fixed-points-proof-audit.md) | [map](papers/sukhatme-fixed-points/EXTRACTION_MAP.md) |
| `endpoint-regular-universality` | [record](audits/endpoint-regular-universality-extraction.md) | [audit](audits/endpoint-regular-universality-proof-audit.md) | [map](papers/endpoint-regular-universality/EXTRACTION_MAP.md) |
| `global-endpoint-poisson` | [record](audits/global-endpoint-poisson-extraction.md) | [audit](audits/global-endpoint-poisson-proof-audit.md) | [map](papers/global-endpoint-poisson/EXTRACTION_MAP.md) |
| `endpoint-short-cycles` | [record](audits/endpoint-short-cycles-extraction.md) | [audit](audits/endpoint-short-cycles-proof-audit.md) | [map](papers/endpoint-short-cycles/EXTRACTION_MAP.md) |

The regular-profile extraction and the now-preserved comparable-rate PD/GEM predecessor have full historical extraction/audit/repair chains:

| ID | Extraction | Audit | Repair |
| --- | --- | --- | --- |
| `regular-profile-cycles` | [record](audits/regular-profile-extraction.md) | [audit](audits/regular-profile-proof-audit.md) | [repair](audits/regular-profile-repair-record.md) |
| `macroscopic-pd` | [record](audits/macroscopic-pd-extraction.md) | [audit](audits/macroscopic-pd-proof-audit.md) | [repair](audits/macroscopic-pd-repair-record.md) |

The active spectral replacement has a separate [proof and integration audit](audits/spectral-pd-proof-audit.md) and [theorem migration map](papers/macroscopic-pd/THEOREM_MIGRATION.md). The two downstream papers now cite its exact inputs; their theorem hypotheses are unchanged.

The total-cycle integration boundary is recorded in [the integration audit](audits/total-cycle-integration.md), and the preserved source proof notes remain under [`archive/total-cycle-source-notes/`](archive/total-cycle-source-notes/README.md).

The [independence and peeling proof audit](audits/independence-peeling-proof-audit.md) records the conditional input checks, explicit initial-deletion recursion, exceptional splitting sets, and appendix scope.

The [bottom-window universality proof audit](audits/bottom-window-universality-proof-audit.md) records the functional coupling, fixed-window total-variation consequence, prior-work overlap, exact-grid interpretation, last-label tail proof, and critical-scale and conjectural-scope repairs.

Formalization status: **not started in this repository**. CI, deterministic builds, finite exact checks, numerical consistency checks, extraction regression tests, and internal adversarial audits are not Lean verification, novelty certification, or independent peer review.


## Clock augmentation research notes awaiting integration

The [research handoff](notes/clock_research_handoff.md) records derived proofs of a count-preserving total-count/PD independence theorem and a common-base/Gamma extension of the two-colour universality bound. It also records exact shifted-clock, eligible-head Ewens and incidence-bridge identities, with conjectural targets identified separately. These notes are not additions to a published manuscript, are not registered as new papers, and have not received independent human review. Existing manuscript and publication statuses above remain in force. See the [scoped review record](audits/clock_augmentation_review.md) before promoting any note into an input.
