# Mathematical dependency map

This is the canonical dependency map for the active Luce/Tsetlin manuscript series. The machine-readable document graph is `papers.json`; this file explains the exact theorem/module edges and the review boundary behind those graph entries.

## Dependency semantics

A document-level edge A → B means that active manuscript A imports a named mathematical result or interface from active manuscript B. Citations for historical context, standard external literature, later applications, or duplicated self-contained preliminaries are **not** document dependency edges.

The endpoint short-cycle paper imports nine numbered results from the endpoint-regular manuscript. The other endpoint and boundary papers contain their own proof inputs.

The frozen monolith and historical rejected candidates are provenance, never active dependencies.

## Canonical document graph

The rows are in exactly the `papers.json` order.

| ID | Active-paper dependencies |
| --- | --- |
| `mesoscopic-switching` | None |
| `erdos-turan-order` | `mesoscopic-switching` |
| `sharp-order-edgeworth` | `mesoscopic-switching`, `erdos-turan-order` |
| `functional-erdos-turan` | `mesoscopic-switching`, `erdos-turan-order` |
| `total-cycle-edgeworth` | `mesoscopic-switching`, `erdos-turan-order`, `sharp-order-edgeworth`, `mod-poisson` |
| `mod-poisson` | `mesoscopic-switching`, `regular-profile-cycles`, `macroscopic-pd` |
| `independence-peeling` | `mesoscopic-switching`, `regular-profile-cycles`, `macroscopic-pd`, `sharp-order-edgeworth`, `sukhatme-total-cycles` |
| `boundary-laws` | None |
| `bottom-window-universality` | None |
| `sukhatme-fixed-points` | None |
| `endpoint-regular-universality` | None |
| `global-endpoint-poisson` | None |
| `endpoint-short-cycles` | `endpoint-regular-universality` |
| `regular-profile-cycles` | None |
| `macroscopic-pd` | None |

| `stratified-hammersley-lis` | None |
| `sukhatme-total-cycles` | `endpoint-short-cycles` |
| `sukhatme-order` | `sukhatme-total-cycles` |
| `luce-lis-fluctuations` | `stratified-hammersley-lis` |
| `regular-lis-fluctuations` | `luce-lis-fluctuations` |
| `gamma-common-base-cycles` | `macroscopic-pd` |

The graph is acyclic. Repository tests reject unknown document IDs and dependency cycles.

## Module-level dependency register

### Gamma and common-base rankings

The [companion](papers/gamma-common-base-cycles/gamma-common-base-cycles.tex) uses the weighted uniform-permutation interface `macroscopic-pd:lem:prefix-rounding` and reproduces its proof. The source theorem `thm:colour-rate` and lemmas `lem:colour-moments` and `lem:transfer-order` identify the exponential antecedents. The companion derives the marked moments in its own model and proves its physical-order transfer. Its count and endpoint results have proofs in the companion. The [audit](audits/gamma-common-base-cycles.md) records the source revision and the literature comparison.

Its new `cor:cycle-tilt` imports `macroscopic-pd:prop:tilt-transfer`, a finite completion/moment interface. The companion's own `lem:marks` verifies that interface for a full band with overlap bounded below. At common Gamma shape $α$, the overlap is the rate ratio to power $α$. The source citation explicitly identifies the post-v3 revision; the published v3 is not credited with this later theorem.

### Positive cycle tilts

The [cycle-tilt audit](audits/cycle-tilted-pd.md) records the precise chain:

| Result | Exact inputs | Dependency boundary |
| --- | --- | --- |
| `macroscopic-pd:lem:tilted-sampling` | A uniform conditional path permutation, its exact cycle-count factor, and Ewens sampling consistency | Finite identity for any positive parameter; Cauchy–Schwarz transfers an original bad-event probability. |
| `macroscopic-pd:prop:tilt-transfer` | Bounded expected closed mass, linear expected squared path mass, and an exponential lower tail for the path count | Jensen and a bounded reveal density prove the whole $0<q\le1$ range internally. No mod-Poisson input. |
| `macroscopic-pd:cor:tilted-pd` | Its own `lem:colour-moments`, with all labels active | Comparable exponential rates; no new active-paper edge. |
| `gamma-common-base-cycles:cor:cycle-tilt` | Its own `lem:marks` and `macroscopic-pd:prop:tilt-transfer` | Full overlap bounded below; fixed-shape comparable Gamma is a specialization. |
| `mod-poisson:cor:tilted-pd-above-one` | Its own `cor:real-growth` and `eq:exponents`; `macroscopic-pd:lem:colour-moments` and `lem:tilted-sampling` | The real theorem controls $G_n(q)$ and $G_n(q^2)$ up to the explicit upper endpoint. The tilted corollary is not a premise of either analytic theorem. |

The document graph stays acyclic: `macroscopic-pd` remains self-contained, while both companions use its finite interfaces. The original mod-Poisson profile theorem still has only its two named imported asymptotic inputs. Pagano's Cohen–Lenstra second-moment work is a methodological stimulus for inspecting weighted exceptional sets, not a mathematical dependency.

### Stable and degenerate subsequence fluctuations

The general-profile manuscript imports the exact-row comparison, marked Poisson thinning coupling, bounded-window path approximation, dyadic terminal comparison, and two-block phase diagram from the [Sukhatme and monotone-profile paper](papers/luce-lis-fluctuations/luce-lis-fluctuations.tex). The action formula uses the [stratified Hammersley manuscript](papers/stratified-hammersley-lis/stratified-hammersley-laws-luce.tex) through that companion. The finite shooting argument, contrast threshold, positive-profile excursion estimates, competing-branch independence and global degeneracy construction are proved in the new paper. The survival reweighting and cache residual-clock arguments share exponential memorylessness. The sharp native estimates use homogeneous Poisson moderate deviations, together with calibrated thinning and conditional independent clock extensions. The continuum pair calculation uses the metric large-deviation principle of Das, Dauvergne and Virág. The one-point prefactor uses the conditioned-geodesic limit of Ganguly, Hegde and Zhang. The continuum microscopic crossing calculation uses their conditional profile bounds and the upper-tail field of Liu and Zhang. The finite-model Gumbel theorem uses the discrete Bessel kernel to control homogeneous passage moments, path confinement at high scores, and the hook-length formula for translating the first row of Poissonized Plancherel growth on a short homogeneous initial interval. Greene’s theorem and the Poisson disjoint-occurrence inequality separate the first two rows. A two-window upper bound controls repeated observations of one high crossing. The proof obtains the local exceedance ratio for unrestricted intervals before passing to independent Poisson interiors and applying the companion’s scalar model comparisons. The manuscript also gives a deletion identity with frozen cap scores as an alternative way to study pivotal points. For the critical discontinuous $1,3,1$ profile, the three clock CDFs make the separate plateaus exactly homogeneous. The two-time Plancherel kernel of Borodin and Olshanski controls joint exceedances at the outer cuts. Comparing gate boxes with two homogeneous reference squares fixes the absolute intensity, and independence of disjoint Poisson interiors gives the explicit centering for the maximum. The analogous explicit centering for a fixed smooth transition still needs a transfer of this intensity at relative error $o(1)$. [Two-time kernel, Theorem 3.3](https://arxiv.org/abs/math-ph/0402064). [General-profile audit](audits/regular-lis-fluctuations.md).

### Increasing-subsequence fluctuations and maximizing curves

The paper imports the first-order shape formula and dyadic corner moment bound from the stratified Hammersley paper. Borga and Dubach supply the monotone shape formulation and the iid conditional representation. The uniform-edge fluctuation and moment estimates come from Baik, Deift and Johansson. The sharp global variance proof uses the homogeneous Poisson transversal tail from Hammond and Sarkar, Theorem 2.6. Multi-endpoint convergence and uniform passage tails for fixed blocks come from Dauvergne and Virág, arXiv:2104.08210v4, Corollary 13.6 and Theorem 13.8(3). Quastel and Remenik identify the half-line Airy marginal. The comparison of distinct interface rates uses directed-landscape time composition and the local Brownian absolute continuity proved by Corwin and Hammond. The continuum argument also uses full homogeneous hypograph convergence in Dauvergne and Virág and Corollary 10.7 of Dauvergne, Ortmann and Virág for short-time landscape bounds. The common marked-cloud thinning theorem, passage with a continuous potential, singular endpoint cutoff removal, and identification of the Luce potential are internal proofs. The final model-specific transfer uses the paper’s exact-row coupling and moment bounds. The black-noise and KPZ-fixed-point characterization papers are context citations. [Proof audit](audits/luce-lis-fluctuations.md)

### Sukhatme permutation order

The total-cycle paper supplies the common-rate path decomposition and the dyadic bounds for long cycles avoiding the marks. Its fixed-power count limit supplies the residual Gaussian component in the joint theorem. The present manuscript proves the first and second physical-mass estimates, prime-power overlap bound, mean-square comparison, and uniform truncation in original cycle length. The external uniform inputs are the theorems of Erdős–Turán and DeLaurentis–Pittel. [Proof audit](audits/sukhatme-order.md)

### Sukhatme total cycles

The ordinary and fixed-power distribution theorems rederive every probabilistic input. The endpoint-regular corollary uses the full-array rate comparison and fixed-length joint factorial moments from the short-cycle paper. The exact common-rate marking argument is credited to the mod-Poisson paper and reproduced with its conditional permutation law. The comparable-rate cycle-count estimates are not used. [Proof and dependency audit](audits/sukhatme-total-cycles.md)

### `mesoscopic-switching`

No active-paper dependency. The paper proves internally the exact marked swap, selected-factor moment/tail bounds, the short-root estimate, and the free-depth finite-endpoint comparison used later.

Downstream reviewed interfaces include `prop:master-switch` (exact marked switch), `cor:selected-moments` (selected p>1 factor control), `cor:root-crude` (short-root bound), `prop:endpoint-mixing` (fixed one-/two-root endpoint mixing in mean conditional total variation), and `cor:quantitative-truncation-interface` (truncation-uniform consequences). The complete switching manuscript received an end-to-end internal review on 30 November 2026; see the current audit record. The separated-scale corollary is proved internally and adds no dependency.

### `erdos-turan-order` → `mesoscopic-switching`

The scalar logarithmic-order paper imports the marked switching and quantitative finite-endpoint interfaces from the switching manuscript. Its rate-oriented three-clock identity, pair domination, and product--LCM/von-Mangoldt arithmetic reduction are proved in the scalar paper.

The full scalar proof was reviewed on 1 December. Its new mean/L1 corollary follows by evaluating the weighted differential equation at zero and using its internal product--LCM estimate. Its random-environment corollary uses deterministic uniformity over each fixed ratio class and tightness, and adds no proof dependency.

The downstream module used by the functional order coordinate is the scalar paper's product--LCM comparison. The pair bound is also a permitted input to the first quantitative total-cycle transfer.

### `sharp-order-edgeworth` → `mesoscopic-switching`, `erdos-turan-order`

The sharp logarithmic-order supplement imports the switching/free-depth endpoint machinery and scalar-order framework. It proves the stronger quantitative modules reused by the total-cycle paper: polynomial block/intensity control, passive-mark Campbell--Stein/product-Poisson approximation, the fixed-order rate-oriented multi-clock identity, and fixed-order factorial domination.

The [1 December audit](audits/order-and-lis-submission-review-2026-12-01.md) checks the logarithmic-order arithmetic and the optimized cutoff separately from those reused modules. The total-cycle paper does **not** import the sharp-order paper's prime-power linearization, high-frequency arithmetic analysis, nonlinear product--LCM remainder analysis, or final logarithmic-order Edgeworth conclusion.

### `functional-erdos-turan` → `mesoscopic-switching`, `erdos-turan-order`

The count-only functional branch uses switching/free-depth endpoint control, Campbell--Stein, the independent-Poisson functional CLT, and uniform restoration of omitted cycles. It does not need the scalar product--LCM theorem.

The joint logarithmic-order coordinate additionally imports the scalar paper's product--LCM comparison. The total-count mean estimate comes from the exact mean-switch identity rather than from total-variation moment transfer.

The complete functional proof was reviewed on 1 December. Its new uniform exact-mean corollary uses the absolute intermediate mean error, omitted-range expectation bounds, and monotone product–LCM discrepancy. The random-environment extension uses fixed-ratio uniformity and tightness; the empirical bridge uses continuous mapping. Neither adds an active dependency. The mod-Poisson companion and classical DeLaurentis–Pittel theorem are context citations, not imported premises. The switching source is pinned to d7ebdd8 and scalar source to 56c86ff.

### `total-cycle-edgeworth` → `mesoscopic-switching`, `erdos-turan-order`, `sharp-order-edgeworth`, `mod-poisson`

The precise active inputs are:

| Input | Source | Scope actually used |
| --- | --- | --- |
| Exact marked swap and selected tails | `mesoscopic-switching`: `prop:master-switch`, `cor:selected-moments` | Permutation-measurable tests; selected p>1 control depends only on the rate ratio. |
| Internal short-root bound | `mesoscopic-switching`: `cor:root-crude` | No macroscopic PD/GEM input. |
| Free-depth endpoint estimate | `mesoscopic-switching`: `prop:endpoint-mixing` | Fixed one/two roots; mean conditional TV relative to the coarse environment. |
| Uniform truncations | `mesoscopic-switching`: `cor:quantitative-truncation-interface` | One factor costs A times the endpoint error and two factors A-squared; shared-clock fresh second moments are treated as second moments. |
| Pair domination | `erdos-turan-order`: pair corollary | Total prescribed length at most n/2; enough for the first Poisson/Berry–Esseen transfer. |
| Polynomial intensity | `sharp-order-edgeworth`: polynomial block proposition | Linear logarithmic terminal depth; arbitrary fixed logarithmic accuracy. |
| Passive-mark Campbell--Stein | `sharp-order-edgeworth`: passive Stein / polynomial product-Poisson modules | Entire growing core plus an unchanged permutation-measurable mark; no quenched conditioning on that mark. The omitted-count specialization is re-derived in the total-cycle paper. |
| Fixed-order domination | `sharp-order-edgeworth`: multi-clock theorem and factorial-domination corollary | Fixed order q only, total prescribed length at most n/2; used for higher moments and fixed-order expansions. |
| Uniform analytic control | `mod-poisson`: `thm:uniform` | Bounded exact-mean Taylor coefficients at every fixed order; removes log-log losses by applying the existing expansion two orders higher. No profile convergence is needed. |
| Discrete smoothing | internal to `total-cycle-edgeworth` | Taylor, Charlier, and smoothing lemmas are proved in the total-cycle paper and are not a Luce-model dependency. |

At theorem level the total-cycle proof does not use macroscopic PD/GEM or regular-profile asymptotics, or any endpoint-singular extraction. Its added mod-Poisson input is the independently proved uniform theorem, not that paper’s profile theorem. The document-level catalog conservatively includes the mod-Poisson document and its broader dependencies.

### `mod-poisson` → `mesoscopic-switching`, `regular-profile-cycles`, `macroscopic-pd`

The exact marked clock-swap identity is cited from `mesoscopic-switching` (`prop:master-switch`); the new manuscript independently proves its real-fugacity estimates, conditional uniform-component decomposition, and complex generating-function bound. The only imported asymptotic theorems are:

- `regular-profile-cycles`: `prop:bulk-local-final` (separated bulk estimates for **targets**, uniform in source labels), `lem:endpoint-dom`, `lem:collision-dom`, and `cor:endpoint-tightness`. Their envelopes control the marked microscopic factorial-moment sums.
- `macroscopic-pd`: `thm:main-spectral`, `eq:uniform-root-main`, and `cor:comparable`, used only for the original-measure uniform-root cycle-length limit. The comparable-rate corollary covers arrays without an empirical-law limit. No tilted or finite-deletion version is assumed.

The new proof derives the profile mean shift, marked residual Poisson cloud, rank-one Fredholm determinant correction, and locally uniform analytic mod-Poisson limit. Its higher-factorial-cumulant corollary does not import the separate unpublished profile mean-shift/cumulant manuscript. Internal proof checks and finite numerical tests are not independent external refereeing.

### `independence-peeling` → `mesoscopic-switching`, `regular-profile-cycles`, `macroscopic-pd`, `sharp-order-edgeworth`, `sukhatme-total-cycles`

The fixed short-cycle theorem, the peeling estimates and the total-count theorem use the following inputs.

| Result in this manuscript | Exact input | Scope |
| --- | --- | --- |
| Joint short-cycle/partition independence | `regular-profile-cycles`: `thm:regular-cycles`, `prop:regular-cycle-factorial` | Fixed vectors and all fixed mixed factorial moments under a positive continuous profile. |
| Finite-deletion uniformity | `macroscopic-pd`: `lem:residual-factorization`, `prop:uniform-root-fraction`, `lem:deletion-stability`; equations `eq:root-cdf`, `eq:deletion-error`, `eq:deletion-joint` | Under the existing positive-profile hypothesis, conditional uniformity over regular histories on good slab data; the initial bounded-deletion error is propagated explicitly. Unconditional PD/GEM convergence alone is not sufficient. |
| Total count and ranked partition (`thm:count-pd`) | `macroscopic-pd`, v3, `lem:colour-moments` and `lem:prefix-rounding` | The first lemma preserves the physical path cycles. The second supplies the unit-weight marginal expectation. Both uniform-permutation comparisons are proved in Section 5. |
| Ordinary and fixed-power Sukhatme applications | `sukhatme-total-cycles`, v1, `thm:main` and `thm:powers` | The marginal CLTs supply the deterministic center and scale for `cor:ordinary-count-pd` and `cor:power-count-pd` in their given label order. |
| Finite annular passive-mark comparison | `mesoscopic-switching`: `prop:master-switch`, `cor:selected-moments`, `prop:endpoint-mixing`, `cor:quantitative-truncation-interface` | One- and two-root truncated moments, with a finite numerical depth range; absolute switching-intensity error and constants uniform in the truncation level. |
| Iterated fixed-moment/cumulant comparison | `sharp-order-edgeworth`: `cor:factorial-domination`, following `thm:multiclock` | Only fixed-order distinct-cycle domination for total prescribed length at most n/2; no arithmetic order theorem or Edgeworth conclusion is used. |

The unconditional comparable-array input uses `thm:main-spectral` and `cor:comparable`. The conditional proof now uses maximum-normalized clocks and the exact spectral error `delta + 2h + chi_n + sqrt(p_n(D(U)))`. Its empirical clock-tail envelope is `exp(-U/kappa) + epsilon_n^2`. The full product of previously fixed root and deletion coefficients controls propagation through a fixed number of deletions; cutoffs control tails, the mesh controls `2h`, and n is chosen last. These inputs are pinned to spectral-source commit `89b1a7c2582ef99a36fef245dc61c4ce63b7e01b`. These conditional inputs retain the positive-profile scope of the fixed short-cycle theorem.

The PD(1) cutoff appendix uses only the standard size-biased representation and the Dickman density cited there. `total-cycle-edgeworth` is cited for marked-Stein provenance and scalar comparisons; `mod-poisson` is cited only to delimit nonoverlap. Neither is an active dependency. The finite-deletion lemma does not assume uniform good-event probabilities after conditioning on a rare prescribed cycle, and the iterated scalar convolution comparison does not assert simultaneous independence of all actual annular counts.

### `boundary-laws`

No active-paper dependency. The standalone extraction includes the exponential-race identity, vanishing-block implantation, exact top-window likelihood comparison, finite-volume bottom-window convergence, infinite-product criterion, Borel--Cantelli leakage argument, and phase diagram.

The joint escape theorem uses independence and Borel–Cantelli. The necessary and sufficient small-atom condition imports the first-repeat limit in Camarri and Pitman, Theorem 4(i). The counterexamples apply to the journal version of CDK, p. 147, and to arXiv v1. Remark 3.6(a) of CDK already directs readers to Camarri and Pitman. See the [December audit](audits/boundary-review-2026-12-01.md).

### `bottom-window-universality`

No active-paper dependency. The paper supplies the Poisson-spacings coupling, regularly varying endpoint and interior tail bounds, almost-sure c-zero and ell-p convergence, continuity of fixed-window ranking, quenched and annealed total-variation passage, last-label integral and tail analysis, exact-grid comparison, and the logarithmic critical-scale argument.

Its external inputs are the Borga--Chatterjee--Diaconis permuton-sampling representation, Rényi's uniform order-statistic representation, regular-variation uniform convergence and Potter bounds, standard Poisson marking/mapping and iid extreme-value results, and the stable-jump Poisson–Dirichlet identification. Pitman--Tran's last-pick/rank-permutation results are cited for their substantive overlap, including the linear last-label constant; the Arendarczyk--Dębicki Weibull-product lemma supplies the scalar-tail precedent in the critical example. The standalone proofs do not import the boundary extraction or any cycle-limit manuscript. Its Poisson–Dirichlet corollary describes clock shares rather than cycle lengths.

### `sukhatme-fixed-points`

The direct linear-rate derivation is self-contained. Each headline conclusion also follows by specializing the endpoint-regular fixed-point paper to index one. The manuscript is retained as a companion in the repository.

### `endpoint-regular-universality`

The endpoint fixed-point saddle, weighted rate sums, interval-block and covariance estimates, tangent measure, and direct/inverse microscopic stabilization are proved internally. The full-row rate comparison uses Bingham, Goldie and Teugels, Theorem 1.5.6.

### `global-endpoint-poisson`

The scalar rate sums and partial-sum bound are proved in the paper. They feed the one-dimensional saddle, the approximate-Palm likelihood bound and the weighted two-cycle estimate. The stronger total-variation theorem uses the full-row rate comparison. There is no active-manuscript import.

### `endpoint-short-cycles`

The source-to-target saddle and localization import Lemmas 4.1, 4.4, 4.6, 4.9, 4.11, 5.2, 5.3, 5.6 and Proposition 5.18 from [the versioned endpoint-regular paper](https://github.com/long-mathematics/luce-tsetlin-permutations/blob/698ec947be17f38aacd2ee2e4ec3e62fd9948c08/papers/endpoint-regular-universality/endpoint-regular-universality.tex). The scheduled-deletion bound, logarithmic trace, cycle asymptotics, crossing estimate and moving-window theorem are proved in the short-cycle paper.

### `regular-profile-cycles`

No active-paper dependency. Its internal proof chain is: exponential-race/Gumbel identities; Bernoulli concentration and tilted lattice LLT; sampled-profile approximation and regular saddle geometry; cumulative-count LLT, off-saddle exclusion, and integrated saddle; separated bulk multipoint estimate; endpoint/collision/gap/crowding envelopes; fixed and mixed factorial moments with total-variation upgrade; Hilbert--Schmidt kernel and cyclic traces; and diagonal-band, sparse-entry, thin-graph, deterministic-overlap, and transverse-curve applications.

External standard inputs include the identified Luce permuton density, Bernoulli/local-limit background, trace-ideal results, the multivariate method of moments, Scheffé's lemma, and a converging-together criterion. The manuscript supplies references. Its adversarial audit found no fatal gap and all six localized repairs have been applied and regression-checked. A fresh full proof review on 30 November adds `cor:explicit-trace` via a common kernel minorization and bounded eigenfunctions, and `cor:spatial-sparse-entry` via colored factorial moments and tightness. These use only internal results. Sellke–Wang is cited for overlapping results, not as a proof input.

### `macroscopic-pd`

The sole active source is [Poisson–Dirichlet Universality for Luce Permutations with No Limiting Rate Mass at Zero](papers/macroscopic-pd/spectral-poisson-dirichlet-luce.tex). There is no active-paper dependency. The manuscript cites the comparable-rate predecessor for provenance and reproduces the slab, flatness, and regeneration framework it needs.

The direct proof of the marginal PD/GEM theorem uses common-clock marking and the Ewens paintbox. Section 10 proves the two-colour estimates and weighted-prefix coupling internally. The papers on mod-Poisson convergence and Sukhatme cycles and order are cited for the origin of the construction. Their asymptotic conclusions are unnecessary here.

Its conditional proof uses the exponential observation channel; factorization through arbitrary rate-to-label couplings; a marginal stability modulus for bounded occupations under every finite compression; conditional permanental factorization and hereditary flatness; predictable exposure and relative-prefix control; a late-row contraction controlled by total row mass; two-scale orbit balance; stopped root avoidance and the harmonic product; conditional root fractions and deletion stability on good slab data; and a nonlinear cutoff induction with tolerances chosen before each outer cutoff with residual-mass restoration to GEM(1)/PD(1) in ell-one. No Hilbert–Schmidt assumption is used.

The regularly varying gap proof combines its explicit rate-chain kernel, Abelian asymptotics, dyadic lower bounds, and a geometric Poincaré argument. The dyadic-doubling theorem and slowly varying no-gap theorem are proved within the manuscript. The subsequential criterion recovers arbitrary comparable arrays by compact support away from zero. The common-component bound also recovers the original linear conditional estimates.

External standard inputs are weak compactness/disintegration, maximal inequalities, weak convergence and continuous mapping, the bounded-Lipschitz criterion, the GEM/PD relation, and regular-variation background. The five repaired proof points, two theorem promotions, and editorial corrections are recorded in [the spectral audit](audits/spectral-pd-proof-audit.md). The [theorem migration map](papers/macroscopic-pd/THEOREM_MIGRATION.md) identifies every reused conditional interface. The preserved predecessor and original monolith remain provenance, not active dependencies.

### `stratified-hammersley-lis`

No active-paper dependency. The independent-clock representation reduces Luce LIS to a deterministic-fibre point cloud. The manuscript proves the row-stratified shape theorem through a common-core/residual decomposition, uniform-permutation LIS bounds, mesh-based random-exit control, and exact block variational equality. Conditional path localization and independent-score rank transfer are proved internally. The regular-profile Luce shape and robust sparse-error results use that theorem, while the endpoint-degenerate LIS/LDS argument instead adds a dyadic terminal-block exponential-moment estimate and prefix truncation. The singular full-field theorem combines the dyadic estimate with a common population-clock coordinate on all prefixes and a full-sample empirical-rank bound. The geometric speed theorem uses subadditivity and bounded differences. The self-similar Sukhatme estimate and certified decreasing-rate LIS lower bound are internal additions.

External standard inputs include Logan–Shepp/Vershik–Kerov and uniform-permutation fixed-deviation bounds (Deuschel–Zeitouni, or Talagrand plus first-order LIS); standard compactness, concentration, regular variation, and deterministic Hamilton–Jacobi comparison. Mallows-permutation LIS literature is background only. No theorem from `macroscopic-pd`, `regular-profile-cycles`, or `independence-peeling` is imported.

**Review boundary:** the October 13 expanded manuscript received a targeted adversarial audit, its score-to-rank path-localization transfer was repaired using arbitrary monotone interpolants, and the endpoint orientation, ceiling convention, bounded-density independence, and regular-Hamilton–Jacobi specification were clarified. See [the audit record](audits/stratified-hammersley-proof-audit.md). Numerical simulations are not proof; no KPZ/Tracy–Widom assertion is promoted.

## External literature and provenance

Standard external references are not represented as document edges in `papers.json`. Each manuscript is responsible for citing the external probability, analysis, operator-theoretic, or permutation-limit input it actually uses.

The frozen 139-page source under `archive/6178a99/` is an immutable provenance source, not a proof dependency. No active proof may import the historical rejected total-cycle candidate. The short-cycle extraction imports the nine endpoint-regular results listed in its module entry. The other four thematic extractions supply their own proof inputs.

The growing number of uniformly sampled physical labels is an explicit extension in the positive-cycle-tilt interfaces above. It does not supply a theorem for growing prescribed root sets or arbitrary deletion histories. No arbitrary-deletion quenched theorem, profile smoothness assumption for the comparable-rate papers, endpoint-singular input for the regular-profile paper, or mod-Poisson convergence hypothesis has been silently added.

## Open dependency-sensitive targets

The active `mod-poisson` manuscript establishes the sampled positive continuous-profile mean constant, universal fixed higher factorial-cumulant limits, and locally uniform analytic mod-Poisson convergence near z = 1. For arbitrary comparable-rate arrays, it gives a uniform mean-shift bound and local analytic bound without identifying a limiting residue. Open extensions include more general rate-array limits, endpoint-singular profiles, and larger complex domains or full-axis convergence. The new theorem is not an imported premise of its own proof; its actual upstream inputs are recorded above.

The December review checked all four endpoint manuscripts. The direct Sukhatme proof is a repository companion. The endpoint-regular, global Poisson and short-cycle papers have public editions, with the short-cycle imports recorded above. [Endpoint review](audits/endpoint-family-2026-12-01.md).


## Research-note interfaces: clock augmentation

The [handoff index](notes/clock_research_handoff.md) is a continuation map, not a new active-paper dependency. The Gamma companion cites the notes for provenance and proves the required statements in the manuscript.

| Research note | Exact source inputs | Scope |
| --- | --- | --- |
| `notes/count_partition_independence.md` | `macroscopic-pd`: `lem:colour-moments`, `lem:prefix-rounding`; for the power corollary, `sukhatme-total-cycles`: Theorems 1.1 and 5.1 | The same residual permutation preserves total count. Section 5 of `independence-peeling` now proves the weight comparison and finite decorrelation estimate. No count-only Bernoulli replacement is used for the joint law. |
| `notes/clock_augmentation_and_gamma_races.md` | The complete two-colour proof and weighted-prefix coupling in `macroscopic-pd`; Guetz's finite deadline and eligible-head constructions as stimulus and comparison | Shifted auxiliaries and common-base/Gamma extensions are proved in the note. The critical-temperature averaging hypothesis and growing-mark estimates for critical or adapted explorations are not imported as theorems. The proved growing-uniform-physical-sample result is imported only through the canonical cycle-tilt interfaces recorded above. |

The [count–partition audit](audits/count-partition-independence.md) records the completed interface check. The [Gamma audit](audits/gamma-common-base-cycles.md) records the common-base extension, and the [cycle-tilt audit](audits/cycle-tilted-pd.md) covers the later positive-parameter results. Positive-fugacity probabilities do not supply complex-tilt error bounds automatically.
