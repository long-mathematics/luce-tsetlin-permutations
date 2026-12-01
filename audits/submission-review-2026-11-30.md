# Submission review, 30 November 2026

This is a live, evidence-based internal review, not independent refereeing or formal verification. The starting repository revision is `24be08fabda1ceb6c8d27ac70afe611644c7ec63`. A prior audit's verdict is evidence to revisit, not a substitute for reading the active proof. No submission or publication is recorded without a receipt.

## Completed end-to-end proof reviews

### Regular-profile cycles and sparse entries

The full active proof was read: the fixed-dimensional tilted LLT, compact saddle geometry, integrated determinant cancellation, deletion/gap envelopes, endpoint and target-collision summability, fixed mixed factorial moments, discrete total variation, Hilbert–Schmidt cyclic trace, peripheral spectrum, sparse entries, and deterministic overlaps. No fatal gap was identified. The archived mathematical blocks and six earlier clarification groups remain recoverable without modification.

Two new consequences are proved outside the archived blocks. The common minorization of the Luce kernel gives an explicit nontrivial spectral bound `1-m/M`, and hence `|r lambda_r-1| <= (M/m-1)(1-m/M)^(r-2)` for `r>=2`, with the constant-profile case treated directly. Boundedness of nonzero-eigenvalue eigenfunctions is justified before using oscillation contraction. The sparse-entry theorem is upgraded to a spatial Poisson random measure, by mixed factorial moments on disjoint continuity sets and tightness of total mass. Neither result permits growing cycle lengths.

The independent Poisson cycle theorem overlaps Sellke–Wang's more general finite-mean theorem. This overlap is now acknowledged, while the integrated-saddle/gap-envelope method, trace results, and sparse-entry conclusions are retained as reasons to assess the manuscript for release. **Readiness:** mathematical candidate, subject to final bibliography, rendering, repository checks, and submission declarations.

### Mesoscopic switching

The entire active source was read, including all conditional-exposure arguments. No fatal gap was identified in this pass. The review checked:

- The exact ordered-pair involution, its Radon–Nikodym factor, and the multiplicity `r(n-r)`.
- Selected-factor tail control by reindexing a permutation-invariant root set; the strict moment threshold remains essential.
- Conditional permanental factorization and hereditary flatness after compatible assignments.
- The interval-uniform Bernoulli occupancy estimates, prefix-depletion bounds averaged over independent uniform roots, and the source/target residual invariant.
- Reset-kernel minorization and approximate stationarity, cemetery and tail costs, and averaging from the exposed-prefix sigma-field to the coarse environment. No conditioning on all exact clocks is substituted.
- Exact-clock observables recovered by block coarsening. Shared clocks give the fresh-pair second moment, not the square of its mean; the separate variance bound closes the concentration argument.
- Truncation before removing the moment cutoff, the tilted partition-function lower bound, exceptional-split control, and the Laplace-functional passage.
- Free-depth admissibility, the logarithmic specialization, and fixed-number-of-roots quantifiers.

The title and main theorem no longer call the result “Conjecture 13.1” without attribution: that number belonged to the author's archived draft, not to CDK or BCD. Both collaborations' actual cycle questions are now cited.

**Strengthening:** the new `cor:separated-scales` gives mutually independent scale-invariant Poisson processes at any fixed number of asymptotically separated mesoscopic scales. Its joint Laplace proof uses the same uniform intensity estimate on the enclosing mesoscopic window, bounded total harmonic mass of the tested supports, and an exceptional root event of size at most a constant times the largest scale divided by n. It does not claim independence for a growing number of scales.

**Readiness:** mathematical candidate, subject to final bibliography, PDF, repository checks and submission declarations. This is a partial answer for comparable arrays, not a solution of all cycle questions for arbitrary weights.

### Total-cycle approximations and mod-Poisson

The complete total-cycle source and the complete mod-Poisson source were read. The selected modules supplying polynomial switching accuracy and fixed-order multi-clock domination were checked directly in the sharp-order source; the full arithmetic part of that paper remains pending. The total-cycle proof correctly keeps the omitted count as a passive mark, transfers the mean by the switch identity rather than total variation, transfers higher moments using global moment bounds, and retains the exact lattice phase. The Fourier endpoint cancellation, midpoint polynomial, variance correction, and leading Kolmogorov constant were checked.

For mod-Poisson, the review checked the real-fugacity row insertion, distribution-free root averaging, finite one-root endpoint comparison, truncation-uniform observable bound, summable tilted means, common-rate uniform component, residual exponential integrability, and the uniform analytic/cumulant theorem. The profile part's trace-class series, marked saddle, rank-one determinant, residual-tail removal, and uniform complex passage were also checked. Its microscopic input has now been reviewed; its macroscopic root theorem still awaits this review's full proof pass. An undefined `b` in the rank-one functional was corrected to `v`.

**Strengthening:** combining the independently proved uniform analytic theorem with the total-cycle expansion at order two higher removes all log-log losses at each fixed order. The exact-mean Poisson error becomes O(1/log n), the second signed and midpoint errors become O((log n)^(-3/2)), and the mean and variance-minus-mean corrections are bounded for arbitrary comparable arrays. This is now proved as a separate corollary with an explicit theorem-level dependency; it does not use the profile or macroscopic asymptotics. Stale open-question language now points to the companion's identified profile limits. The source still states its earlier transfer estimates to expose the deduction.

**Readiness:** total-cycle mathematical candidate after final reference and PDF checks; mod-Poisson profile submission waits for the macroscopic input review. No full review of sharp logarithmic order is claimed from its selected input modules alone.

### Boundary laws

All statements and proofs in the short standalone manuscript were read. The exponential identity, implantation, exact boundary identities, dominated-convergence limit, leakage partition, and logarithmic series test are valid under their stated hypotheses. The six historical clarifications were applied with recoverable archival markers. Infinite-product positivity and the integral test are proved directly; Borel–Cantelli and Tonelli now have specific textbook section references.

**Attribution correction:** the exact top-window total-variation formula, including its elementary-symmetric-polynomial expression, already occurs in CDK's proof of Theorem 3.2 and Remark 3.6(b). Their Theorem 4.2 supplies the bottom-window criterion and limiting integral for increasing rates. These are now expressly acknowledged. The added value of the terminal result is the exact defective mass for arbitrary rate orderings, not a new discovery of the tightness criterion.

**New corrections to explicitly identified source statements:**

- In CDK arXiv v1, the individual-weight hypothesis of Theorem 3.1 does not ensure that every prefix lies in the range of the logarithm inequality used. Rates `(49,49,2)/100`, with `n=k=3`, give exact defect `4949/5000`, larger than the printed bound. A prefix-sum hypothesis repairs that bound; a more general bound is supplied.
- The collision-mean hypothesis of Theorem 3.2 alone is insufficient. With `k=floor(n^(1/3))`, one weight `1/k` and the remaining mass uniform, the mean tends to `1/2`, while the no-collision probability tends to `2/e`, not `exp(-1/2)`. The paper includes a proof and the standard Arratia–Goldstein–Gordon quantitative zero-collision estimate. The small-atom condition `k max(weight) -> 0`, together with bounded collision mean, suffices.

The comparison is explicitly with [arXiv:2306.16521v1](https://arxiv.org/html/2306.16521v1). Do not assert that these are uncorrected errors in the journal version without examining that version. The novelty assessment and journal comparison remain open; the manuscript is still `working`.

## Current literature and overlap

### Development chronology and independent proofs

The author reports that most results were developed months before the recent literature comparisons. Overlap alone is not a reason to withhold a correct, useful paper. Release decisions consider independent methods, hypotheses, conclusions, and expository value as well as novelty of the principal limit law.

The checked records distinguish manuscript dates, Git author/committer dates, and first public postings. They do not establish a first-public-release date merely from a Git timestamp:

- The upstream research archive has a commit dated 9 October 2026, [9a39d845](https://github.com/long-mathematics/nonuniform-random-permutations/commit/9a39d845cab9c864ec71a40f2240e6c8754af62c). The current repository preserves the complete earlier endpoint and cycle source at the pinned upstream revision. Its July audit bears the manuscript date 18 July 2026; that document concerns a rejected candidate and is not evidence that its rejected proofs were valid.
- The independently developed LIS source has a repository commit dated 20 October 2026, [40afaeb](https://github.com/long-mathematics/luce-tsetlin-permutations/commit/40afaeb), before Borga–Dubach's 21 October arXiv posting. The paper now records this precise chronology and acknowledges the common conclusions without surrendering its independent development or distinct methods.
- Sellke–Wang's inspected source is pinned to commit `385ad1efa1f49293f2689ecb22fb33e3e749ca47`, whose author and committer dates are 4 October 2026. Its followed file history reaches an August commit. It is newly discovered in this review, not necessarily newly written or newly public. No claim of priority over that manuscript is made from the presently checked dates.

### Theorem-level Sellke–Wang comparison

| Our manuscript | Common conclusions | Distinct scope or method to evaluate for release |
| --- | --- | --- |
| Regular-profile cycles | Fixed-point and joint short-cycle Poisson limits; their Theorems 1.3–1.4 include our bounded continuous-profile class | Integrated lattice saddles and global gap envelopes; spectral trace bounds; sparse-entry, overlap, and spatial Poisson laws |
| Sukhatme fixed points | Leading mean and law of large numbers; their Corollary 1.9 also gives a joint cycle CLT | Direct anisotropic saddle method and Poisson limits on bounded windows of `log(a/b_n)`, distinct from Gaussian counts on `log(a)/log(n)` intervals |
| Endpoint-regular universality | Leading right-power fixed-point means | Globally monotone uniformly regularly varying triangular arrays, slowly varying factors, displacement, tangent measure and microscopic permutation; no claim to cover their left poles |
| Global endpoint Poisson | Fixed-point Gaussian behavior on the common right-power class | Quantitative total variation to a Poisson law with the exact mean, via an approximate-Palm rank transposition; broader regular variation, but no replacement of exact centering by a leading logarithm without another estimate |
| Endpoint short cycles | Return-convolution mean constants and leading laws of large numbers | Their joint CLT is stronger on the common sampled-power class; our array hypotheses, scheduled-deletion envelope and trace method remain distinct. Fixed-order leading moments alone do not imply a CLT |

The four working endpoint manuscripts now include these comparisons and pinned citations. Their new proof reviews and recorded repairs remain outstanding.

Sources checked directly:

| Source | Observation and consequence |
| --- | --- |
| [Borga–Chatterjee–Diaconis, v3](https://arxiv.org/abs/2509.07729v3) | Latest version observed is 29 September 2026; arXiv says accepted in Annals of Applied Probability. Section 5.2 poses fixed-point and joint-cycle questions; Section 5.3 asks about LIS. Keep the distinction between a growing-mean Poisson approximation and convergence to a fixed Poisson law. |
| [Borga–Dubach, v2](https://arxiv.org/abs/2610.30382v2) | Latest observed version is 29 October 2026. Theorem 1.6 treats arbitrary nonincreasing arrays via logarithmic rate blocks. Theorem 1.7 gives the variational LIS limit for nonincreasing C1 profiles with convex negative logarithm and square-root growth; Sukhatme is included. The LIS manuscript now acknowledges this substantive overlap and describes its different hypotheses and additional shape-field, localization, score-ranking, and robustness claims. Those claims still require this review's full proof pass. |
| [Borga–Féray–Winkler, Permutons](https://arxiv.org/abs/2611.12104v1) | Posted 9 November 2026. The survey records Luce permuton and Borga–Dubach LIS results. It is context, not a new proof input. |
| [Sellke–Wang public manuscript](https://github.com/jamiewang713/Lean_Luce/blob/385ad1efa1f49293f2689ecb22fb33e3e749ca47/fixed_points_sampled_profile.tex) | The named authors, all main hypotheses/conclusions, and grid extension were inspected for the comparison above. The repository's Lean claims have not been independently checked in this review. Do not describe its README as formal certification. |
| [Guerder](https://arxiv.org/abs/2603.24127v1) | Random standardized permutations from iid words are a different model. The spectral manuscript already cites this related cycle-limit work. |
| [EMS book record](https://ems.press/books/emm/18/contents) | Confirms that `10.4171/000` is the actual DOI for Arratia–Barbour–Tavaré; it is not a placeholder and was retained. |

Hexagon's own visible search was checked for `Luce`, `Tsetlin`, and `Sukhatme`: respectively zero, one unrelated Gelfand–Tsetlin result, and zero works. This is a dated search result, not proof of absence under every terminology. The authenticated submission page was inspected read-only; no draft was created.

## Coverage ledger

### Additional repository reconciliation

At the author's request, `long-mathematics/nonuniform-random-permutations` was cloned at `87de88f`. Its only changes after the pinned migration baseline `6178a99` are documentation. The five Luce source snapshots (Papers I–IV and the functional working paper) exactly match their archived copies here. No omitted later Luce repair was found.

That repository adds four active subjects and one working strengthening: one-shuffle universality; radial LRU extremality; residual-mass transform order; single-Thorp cycle universality; and one-shuffle Edgeworth/optimality. They remain in their established canonical directories. Their [separate review ledger](https://github.com/long-mathematics/nonuniform-random-permutations/blob/main/notes/submission-review-2026-11-30.md) distinguishes full review from inventory. The residual-mass source has received a full proof pass, a Jensen-based scaling repair, and a new joint increasing-convex-order theorem; final references and checks remain pending. The third-party OpenAI Thorp material is not an authored submission target.

### Existing publication reconciliation

The official arXiv author search identifies the radial LRU paper as [arXiv:2605.26107v1](https://arxiv.org/abs/2605.26107), first submitted 25 May 2026. No other matching title in the two-repository collection was found in the seventeen returned records. The authenticated Hexagon account's complete nine-entry submission list, including pending and published entries, contained no matching manuscript when inspected on 1 December UTC (30 November local). No draft or deposit was created. Recheck before actual deposit; avoid duplicate submissions and record replacements separately.

### Luce manuscript coverage

Hexagon's [official policy](https://hexagonmath.org/about) explicitly permits posting a work to both Hexagon and arXiv. At the author's request, already-arXiv papers remain candidates for Hexagon deposit after review; the existing identifier will be linked. This does not itself choose a license or resolve contributor declarations.

| Manuscript | This review's current coverage | Submission |
| --- | --- | --- |
| Mesoscopic switching | Full proof pass; separated-scale extension added | Candidate; not submitted |
| Erdős–Turán order | Dependency map and bibliography inventory; full proof pass pending | Hold |
| Sharp order Edgeworth | Imported-interface inspection only; arithmetic proof pending | Hold |
| Functional Erdős–Turán | Dependency map inspected; proof pass pending | Hold |
| Total-cycle Edgeworth | Full proof and actual imported modules checked; log-free strengthening added | Candidate; not submitted |
| Mod-Poisson | Full proof read; uniform theorem passed; profile proof pending macroscopic input review | Hold for remaining dependency |
| Independence/peeling | Dependency boundary and passive-mark definitions inspected; full proof pass pending | Hold |
| Boundary laws | Full proof pass; repairs, attribution, and two counterexamples added | Hold for final prior-work assessment |
| Bottom-window universality | Dependency map and bibliography inventory; full proof pass pending | Hold |
| Sukhatme fixed points | Historical audit read; external overlap discovered; proof pass pending | Hold |
| Endpoint-regular universality | Hypotheses/preliminaries inspected; full proof and overlap comparison pending | Hold |
| Global endpoint Poisson | Dependency map inspected; full proof and overlap comparison pending | Hold |
| Endpoint short cycles | Dependency map inspected; full proof and overlap comparison pending | Hold |
| Regular-profile cycles | Full proof pass; explicit trace bound and spatial sparse-entry law added; overlap compared | Candidate; not submitted |
| Spectral PD/GEM | Main scope and literature inspected; full proof pass pending | Hold |
| Stratified Hammersley/LIS | Current literature comparison and attribution revised; full proof pass pending | Hold |

## Reproducibility and submission record

The baseline 57 repository tests passed after the first source changes. The current batch passes all 57 repository tests, all 16 deterministic PDF checks, and all six registered mathematical verification programs in the matching Ubuntu 24.04 environment. All pages of the twelve changed PDFs were visually inspected; dense new arguments and the relocated regular-profile paragraph received enlarged-page inspection. No clipping, missing glyphs, or unresolved references were found. Current hashes are recorded in `output/pdf/manifest.json`. Remote CI is still to be checked for the committed PR head. Compilation alone does not verify a proof. Submission declarations, author understanding, and license are not inferred from an AI audit. Submitted, processing, and publicly live are distinct states. No automation or publication claim has been created.

The host's pdfTeX 1.40.28 did not reproduce the CI snapshots. An isolated Ubuntu 24.04 environment with the workflow's package set was prepared, and its rebuild of the unchanged order paper matched the committed SHA-256 exactly (`459ae2a13d023557c30cc9a55343a0128f8582c8df74dabb47a0baeb02d31301`). The changed PDFs were generated and byte-checked with that matching environment, without weakening the repository's byte-level check.
