# Submission review, 30 November 2026

The [1 December review of the eleven remaining drafts](remaining-manuscripts-2026-12-01.md) identifies nine standalone papers, the two companions withheld from separate submission, and the scope of their answers to open questions.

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

**Readiness:** proof, bibliography, PDF and repository checks completed; published as [hexagon:2612.00049v1](https://hexagonmath.org/abs/2612.00049v1). This is a partial answer for comparable arrays, not a solution of all cycle questions for arbitrary weights.

### Total-cycle approximations and mod-Poisson

The complete total-cycle source and the complete mod-Poisson source were read. The selected modules supplying polynomial switching accuracy and fixed-order multi-clock domination were checked directly in the sharp-order source; the full arithmetic part of that paper remains pending. The total-cycle proof correctly keeps the omitted count as a passive mark, transfers the mean by the switch identity rather than total variation, transfers higher moments using global moment bounds, and retains the exact lattice phase. The Fourier endpoint cancellation, midpoint polynomial, variance correction, and leading Kolmogorov constant were checked.

For mod-Poisson, the review checked the real-fugacity row insertion, distribution-free root averaging, finite one-root endpoint comparison, truncation-uniform observable bound, summable tilted means, common-rate uniform component, residual exponential integrability, and the uniform analytic/cumulant theorem. The profile part's trace-class series, marked saddle, rank-one determinant, residual-tail removal, and uniform complex passage were also checked. Its microscopic input has now been reviewed; its macroscopic root theorem has now passed this review's full proof check, as recorded below. An undefined `b` in the rank-one functional was corrected to `v`.

**Strengthening:** combining the independently proved uniform analytic theorem with the total-cycle expansion at order two higher removes all log-log losses at each fixed order. The exact-mean Poisson error becomes O(1/log n), the second signed and midpoint errors become O((log n)^(-3/2)), and the mean and variance-minus-mean corrections are bounded for arbitrary comparable arrays. This is now proved as a separate corollary with an explicit theorem-level dependency; it does not use the profile or macroscopic asymptotics. Stale open-question language now points to the companion's identified profile limits. The source still states its earlier transfer estimates to expose the deduction.

**Readiness:** total-cycle mathematical candidate after final reference and PDF checks; mod-Poisson is now a mathematical candidate following the completed macroscopic input review, subject to remaining references and submission checks. No full review of sharp logarithmic order is claimed from its selected input modules alone.

### Spectral macroscopic PD/GEM

The complete active spectral source has now received a fresh proof pass. The channel factorization, marked-measure compactness, finite slab compression, permanent-minor bounds, adaptive relative-prefix estimate, late-row contraction, scale-sensitive resolvent, stopped root-avoiding law, conditional root CDF, joint-event deletion bound, cutoff propagation, and residual-mass upgrade to ell-one were checked. The regularly varying and dyadic gap proofs and the slowly varying no-gap theorem also pass this review. No fatal gap was identified.

Three local details are made explicit: choose the flatness constant at most log 2; use the pre-stopping index in the relative-prefix argument; and separate large m from the finitely many small m when expanding the harmonic product (which can have zero factors at small m). Kingman's page range 1–22 includes the discussion; that is now stated rather than treating the differing publisher article-only range 1–15 as a broken citation.

The theorem resolves the macroscopic and longest-cycle questions for Sukhatme rates, every deterministic rearrangement of those rates, and the stated spectral classes. It does not resolve arbitrary positive arrays, gap necessity, or multiscale spectra. The original-measure comparable-rate root limit required by mod-Poisson is now checked, clearing that mathematical dependency. The stronger conditional interfaces for independence/peeling are also checked here, but that dependent manuscript still needs its own full proof pass. All 18 bibliography entries were checked against publisher, author, arXiv, or pinned repository records; the recent Luce/PD searches revealed no additional direct overlap beyond the distinctions already recorded. All 26 pages of the revised PDF were visually inspected. The source, deterministic build, 57 tests, and six registered finite consistency programs pass.

### Scalar logarithmic order

The complete scalar Erdős–Turán source was read, including its fixed-ratio hypotheses, quantitative one/two-root interface, shared-clock second moment, truncation optimization, dyadic weighted summability, imaginary-axis differential equation, characteristic-function integration, rate-oriented three-clock change of measure, target-mark multiplicities, selected maximum-rate tail bound, and von-Mangoldt product–LCM reduction. No fatal gap was identified. In particular, the maximum-rate endpoint is reindexed through a fixed permutation power within each of six classes, so adaptive selection does not justify a false independent-clock bound. The arithmetic cutoff ensures every pair falls inside the proved total-length range. This completes the scalar arithmetic dependency review; it does not certify the separate sharp-order paper's stronger nonlinear arithmetic claims.

Two consequences are now explicit. Evaluating the weighted differential equation at zero and restoring the omitted cycles yields `E log ord = (log n)^2/2 + o((log n)^(3/2))`, exact-mean centering of the same CLT, and an L1 first-order law. Uniformity over deterministic vectors in each fixed ratio class gives a conditional CLT in probability for independent random environments with tight rate ratios, followed by the unconditional CLT. Tightness alone is not claimed to transfer moments. The convention relating rank permutations to their inverse Luce label lists is stated.

The introduction identifies the actual permutation-order question in CDK, and limits its resolution to the comparable class. The obsolete monolithic source described as “under referee revision” is removed. The switching dependency now cites its exact reviewed source at `d7ebdd8` and drops the author's internal “Conjecture 13.1” numbering. The quantitative supplement is pinned but remains a separate review target. The eleven retained references were checked against primary publications, publisher/author records, and pinned sources; current Luce/Tsetlin/arithmetic-order searches did not identify another direct overlap. That search is not a priority certification. The 57 repository tests and all 16 deterministic/frozen-document checks pass. All 16 revised scalar-order pages were visually inspected, with enlarged inspection of the new corollaries. The existing exhaustive switching-identity and residual-set checks also pass; they supplement the asymptotic proof.

### Functional count/order limits

The entire active proof, including the abstract transfer appendix, was read on 1 December. The review checked unweighted dyadic intensity summation, the strict good-split cutoff, exceptional-source Hölder control, the Campbell identity for all bounded configuration tests, the dimension-free first-difference Stein factor, the independent-Poisson martingale covariance and Lindeberg conditions, harmonic-measure convergence for bounded Riemann-integrable weights, uniform omitted-range restoration, direct mean control, and monotone product–LCM transfer. No fatal gap was identified. The process-transfer citation now points to the approximation with matching means a(n,r), rather than its subsequently simplified 1/r version.

Three consequences were made explicit: uniform exact-mean centering of both paths; conditional process convergence in probability for independent random rates with tight ratios, including conditional-mean centering; and the empirical logarithmic cycle-length Brownian bridge, independent of the limiting endpoint count. The random-rate result does not assert unconditional moment asymptotics. The mean proof uses the absolute switch error, not unbounded-statistic transfer from TV.

All fourteen bibliography entries were checked against primary publisher records or exact repository versions. DeLaurentis–Pittel (1985) is added for the classical uniform-permutation Brownian process, empirical bridge, and functional route to Erdős–Turán; those phenomena are not presented as new. The extension is to arbitrary comparable Luce arrays through marked switching and a growing-vector total-variation theorem. The actual Chatterjee–Diaconis–Kim cycle/order questions are highlighted with this restricted scope. Stale companion titles and unspecified versions are replaced by pinned sources. The analytic companion's established profile constants and cumulant conclusions are acknowledged as separate results, with no dependency cycle.

**Validation:** all 57 repository tests and all 16 deterministic document/frozen-archive checks pass. All 22 revised pages were visually inspected, including enlarged inspection of the new random-environment and bridge corollaries. Every pinned source link resolves at its cited commit. This review is internal and AI-assisted, not independent external refereeing or formal verification.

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
| Regular-profile cycles | Fixed-point and joint short-cycle Poisson limits; their Theorems 1.3–1.4 include our bounded continuous-profile class | Published: [hexagon:2612.00051v1](https://hexagonmath.org/abs/2612.00051v1) |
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

The official arXiv author search identifies the radial LRU paper as [arXiv:2605.26107v1](https://arxiv.org/abs/2605.26107), first submitted 25 May 2026. No other matching title in the two-repository collection was found in the seventeen returned records. The authenticated Hexagon account's complete nine-entry submission list, including pending and published entries, contained no matching manuscript when inspected on 1 December UTC (30 November local). No draft or deposit had been created at that initial inspection. The subsequent mesoscopic submission is recorded below; other candidate titles still require a final duplicate check before deposit.

### Luce manuscript coverage

Hexagon's [official policy](https://hexagonmath.org/about) explicitly permits posting a work to both Hexagon and arXiv. At the author's request, already-arXiv papers remain candidates for Hexagon deposit after review; the existing identifier will be linked. This does not itself choose a license or resolve contributor declarations.

| Manuscript | This review's current coverage | Submission |
| --- | --- | --- |
| Mesoscopic switching | Full proof pass; separated-scale extension added | Published: [hexagon:2612.00049v1](https://hexagonmath.org/abs/2612.00049v1) |
| Erdős–Turán order | Full proof and references checked; exact-mean/L1 and random-rate consequences added | Published as [2612.00066v1](https://hexagonmath.org/abs/2612.00066v1) |
| Sharp order Edgeworth | Imported-interface inspection only; arithmetic proof pending | Hold |
| Functional Erdős–Turán | Full proof and references checked; uniform exact means, random environments, and empirical bridge added | Published as [2612.00067v1](https://hexagonmath.org/abs/2612.00067v1) |
| Total-cycle Edgeworth | Full proof and actual imported modules checked; log-free strengthening added | Published: [hexagon:2612.00054v1](https://hexagonmath.org/abs/2612.00054v1) |
| Mod-Poisson | Full proof and both microscopic/macroscopic inputs checked | Published: [hexagon:2612.00053v1](https://hexagonmath.org/abs/2612.00053v1) |
| Independence/peeling | Full proof and actual input interfaces checked; complex PD cutoff domain enlarged | Published: [hexagon:2612.00055v1](https://hexagonmath.org/abs/2612.00055v1) |
| Boundary laws | Full proof pass; repairs, attribution, and two counterexamples added | Hold for final prior-work assessment |
| Bottom-window universality | Dependency map and bibliography inventory; full proof pass pending | Hold |
| Sukhatme fixed points | Historical audit read; external overlap discovered; proof pass pending | Hold |
| Endpoint-regular universality | Hypotheses/preliminaries inspected; full proof and overlap comparison pending | Hold |
| Global endpoint Poisson | Dependency map inspected; full proof and overlap comparison pending | Hold |
| Endpoint short cycles | Dependency map inspected; full proof and overlap comparison pending | Hold |
| Regular-profile cycles | Full proof pass; explicit trace bound and spatial sparse-entry law added; overlap compared | Published: [hexagon:2612.00051v1](https://hexagonmath.org/abs/2612.00051v1) |
| Spectral PD/GEM | Full proof, references and revised PDF checked | Published: [hexagon:2612.00052v1](https://hexagonmath.org/abs/2612.00052v1) |
| Stratified Hammersley/LIS | Current literature comparison and attribution revised; full proof pass pending | Hold |

## Reproducibility and submission record

The baseline 57 repository tests passed after the first source changes. The current batch passes all 57 repository tests, all 16 deterministic PDF checks, and all six registered mathematical verification programs in the matching Ubuntu 24.04 environment. All pages of the twelve changed PDFs were visually inspected; dense new arguments and the relocated regular-profile paragraph received enlarged-page inspection. No clipping, missing glyphs, or unresolved references were found. Current hashes are recorded in `output/pdf/manifest.json`. The first batch passed remote CI and was merged in PR #37 at d7ebdd8; the companion-repository first batch passed CI and was merged in PR #14 at 9077dde. The 1 December follow-up requires its own committed-head CI. Compilation alone does not verify a proof. Submission declarations, author understanding, and license are not inferred from an AI audit. Submitted, processing, and publicly live are distinct states. No automation or publication claim has been created.

The host's pdfTeX 1.40.28 did not reproduce the CI snapshots. An isolated Ubuntu 24.04 environment with the workflow's package set was prepared, and its rebuild of the unchanged order paper matched the committed SHA-256 exactly (`459ae2a13d023557c30cc9a55343a0128f8582c8df74dabb47a0baeb02d31301`). The changed PDFs were generated and byte-checked with that matching environment, without weakening the repository's byte-level check.


## 1 December follow-up

The regular-profile concentration citation now points to Petrov's Chapters III and VII, distinguishing inequalities from local-limit background. The archival recovery test explicitly reverses this one bibliographic replacement; frozen sources are unchanged.

### Independence and peeling

The complete manuscript and its actual imported interfaces have now been checked. The finite prescribed-cycle deletion preserves square matching rows, its cutoff hierarchy controls all propagated coefficients, and the weighted good-slab argument uses unconditional second moments rather than conditioning a good-event probability on a rare cycle. The passive-mark Stein comparison, both exceptional annular sets, stage-uniform errors, fixed-order moment/cumulant transfer, and backward summability pass. The PD factorial measure, cutoff recurrence, Dickman identification and Cauchy differentiation also pass. The Dickman density is indeed Theorem 1.1 of Caravenna–Sun–Zygouras, verified in arXiv:1805.01465v4.

**Strengthening:** the same derivative estimate gives locally uniform analytic convergence on the parabolic domain `|w| - Re(w) < 1`, with error `O_K(epsilon^(1-a_K))` for `a_K=max_K(|w|-Re(w))`. In particular the error is `O(epsilon)` on every bounded nonnegative real interval. This concerns the limiting PD partition only. The existing disk and cumulant estimates follow. The classical scale-invariant Poisson conditioning representations of Arratia–Barbour–Tavaré (1999) are now cited, and a stray rho in the annular error list is corrected to omega. Companion citations now point to the reviewed 89b1a7c revision and use the corrected mesoscopic title.

### Mesoscopic submission

After explicit private-upload and final-submission approvals, Hexagon received the exact d7ebdd8 source on **1 December 2026, 04:17:38 UTC**, assigning **hexagon:2612.00049v1**. The ZIP and extracted source hashes matched, static precheck had no warnings, and the 29-page server preview succeeded. The receipt status is **processing**; public release has not yet been confirmed. The public-safe provenance and hashes are recorded in `submissions/mesoscopic-2612.00049v1.json`. The author selected CC BY 4.0 and supplied standing declarations of mixed text origin, some human understanding, GPT and Claude use, plus disclosure of this Codex revision. These answers apply to later papers without asking again; they do not replace manuscript-specific readiness review.


### Reference reconciliation for the next submission batch

The regular-profile, total-cycle, mod-Poisson, spectral, and independence bibliographies were checked against the identified primary records and internal sources. Framework references were distinguished from proof inputs: the manuscripts prove the required Stein first-difference bounds, moment inequality, Fourier/smoothing lemmas, and cutoff recurrence internally. The DLMF gamma-ratio formulas are 5.11.12–13; the Diaconis seminar record is 4 December 2025. Publisher records confirm the Barbour–Brown, Barbour–Kowalski–Nikeghbali, Kowalski–Nikeghbali, Mukherjee, Nikeghbali–Zeindler, Hoeffding, Kingman, Plackett, Rényi, Ewens and Sukhatme metadata. McCullagh's author-hosted paper confirms the Kolassa–McCullagh reference.

One internal mod-Poisson citation could not be matched to a source under its printed unpublished-manuscript title anywhere in the checked repository history. It is replaced with the actual versioned `notes/working/profile-mod-poisson.md` note, and the surrounding claim now matches that note. This does not assert the unpublished manuscript never existed. It removes an unverifiable reference from the submission copy and changes no proof input. Companion links and the mesoscopic title are updated to the reviewed revision.

Recent-topic searches inspected the latest arXiv Luce, Tsetlin, LRU and coupon-collector results and Hexagon's complete returned Luce, Tsetlin, residual-mass, LRU, coupon and permutation searches (71 permutation records). No further directly overlapping result was identified for this batch. Tsetlin machines, group coupon drawings, and application-specific LLM cache eviction are different models. This is a dated literature search, not a guarantee of exhaustive coverage.

The final follow-up build passes all 57 tests, all 16 deterministic PDF checks and all six registered consistency programs. The PD numerical recurrence check now covers ten real/complex parameters, including points outside the original radius-one-half disk. All 18 pages of the revised independence PDF and the changed mod-Poisson pages were visually inspected; the spectral and regular-profile changed pages were inspected separately. Remote CI must still pass on the final PR head.

## Five-paper Hexagon submission batch, 1 December UTC

The regular-profile, spectral macroscopic-PD, analytic mod-Poisson, total-cycle Edgeworth, and independence/peeling papers were submitted from commit `4edcdfc55b6f4eacbe8b7b603bb84c40a1df37dc` after the author separately approved private upload and final submission. All five server prechecks were warning-free, all private compile previews succeeded, and uploaded ZIP/TeX hashes matched the approved sources. All 109 server PDF pages were rendered and visually inspected. Four extracted texts matched after whitespace normalization; the mod-Poisson extraction merely reversed the reading order of the numerator and denominator of 3/4 in (4.9), with both renderings correct.

The complete signed-in eleven-entry account list was refreshed before the remaining private uploads: nine unrelated published papers, this audit's submitted mesoscopic paper, and this audit's new uncommitted regular-profile draft. No prior submission of any of the five was present. Public title/topic and contributor searches likewise found no earlier matching record.

- Microscopic Cycles and Sparse Entries for Regular Luce Profiles: `hexagon:2612.00051v1`, processing; [receipt record](../submissions/regular-profile-cycles-2612.00051v1.json).
- Spectral Poisson–Dirichlet Universality for Luce Permutations under Arbitrary Rate Arrangements: `hexagon:2612.00052v1`, processing; [receipt record](../submissions/macroscopic-pd-2612.00052v1.json).
- An Exact Uniform Component and Analytic Mod-Poisson Convergence for Luce Permutations: `hexagon:2612.00053v1`, processing; [receipt record](../submissions/mod-poisson-2612.00053v1.json).
- Poisson Approximation and Lattice Edgeworth Expansions for Total Luce Cycles: `hexagon:2612.00054v1`, processing; [receipt record](../submissions/total-cycle-edgeworth-2612.00054v1.json).
- Microscopic–Macroscopic Independence and Poisson Peeling for Luce Permutations: `hexagon:2612.00055v1`, processing; [receipt record](../submissions/independence-peeling-2612.00055v1.json).

The standing mixed-text-origin, partial-human-understanding, GPT/Claude development and Codex-audit disclosures, CC BY 4.0, and the author's four explicit confirmations apply to each. Processing receipts are not evidence of publication. Public status must be checked before marking a paper live.

## Order submissions and public-release reconciliation, 1 December

After explicit private-upload and separate final approvals, the scalar and functional order papers were submitted as `2612.00066v1` at 05:34:22 UTC and `2612.00067v1` at 05:34:31 UTC. Both use exact source commit `4742c844e06e3710867e32454418c96686b100a0`. The two prechecks were warning-free; source hashes and metadata matched; all 38 server-preview pages were reviewed. The few extraction-order differences in fractions, a prime, and superscripts were resolved by enlarged paired renders. The public-safe receipts retain the exact ZIP, bundle, and server source-tree hashes.

The public API now confirms release of all six earlier Luce cycle deposits: `2612.00049v1` and `2612.00051v1` through `2612.00055v1`. Titles, identifiers, licenses, public URLs, and publication timestamps were reconciled against their receipts. At that check the two order papers were still in screening. No manuscript source was changed in this status update.

At the author's request, the broader audit pauses after these submissions and repository updates. The bottom-window source has been read in full, but its fresh reference/strengthening review is unfinished and no new version has been prepared. The remaining coverage boundaries above stay in force.

## Public release on 1 December 2026

- An Erdős–Turán Law for Comparable-Rate Luce Permutations appeared at 2026-12-01 06:16:39 UTC. [2612.00066v1](https://hexagonmath.org/abs/2612.00066v1)
- Functional Erdős–Turán and Total-Cycle Laws for Comparable-Rate Luce Permutations appeared at 2026-12-01 06:16:33 UTC. [2612.00067v1](https://hexagonmath.org/abs/2612.00067v1)
