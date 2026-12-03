# Scoped review of the clock augmentation research notes

Prepared 2 December 2026. This records a mathematical derivation and AI-assisted cross-check for research continuation, not external refereeing or formal verification.

**Integration update, 3 December 2026.** The statements below preserve the original review snapshot, including its then-open tilted good-event problem and unchanged-manuscript boundary. The [Gamma/common-base companion](../papers/gamma-common-base-cycles/gamma-common-base-cycles.tex) now integrates the common-base transfer. The [cycle-tilt audit](cycle-tilted-pd.md) separately checks the new spectral transfer proposition, its Gamma application, and the exponential extension above parameter one. At fixed full overlap, every fixed $0<q\le1$ now has the tilted PD(0,q)/GEM(0,q) limit and sampled-partition TV error $O(r^2/n)$. General complex tilts and the other recorded exploration problems retain their separate status. These additions do not retrospectively change the claims of the original review or published versions.

## Scope and source revision

The reviewed baseline is `2f4eb0266ac35bd1db23cde6621ef305ca30cbca`. The inventory covers the current 20 active manuscripts and their dependency/status documents. Focused source inspection covers the complete two-colour proof and finite bound in `macroscopic-pd`, the exact conditional path construction and marginal limits in `sukhatme-total-cycles`, the existing count/order joint theorem, and the fixed-order switching and independence interfaces.

Adam Guetz's [temperature-path paper](https://learnedresponselabs.github.io/papers/luce_cycles_temperature_path.html) prompted the investigation. The new notes attribute his finite deadline and switching constructions. General augmentation and Poisson bridge principles have older antecedents, recorded in the notes. A comprehensive priority search has not been completed.

## Conclusions checked

| Result | Review conclusion | Dependency or limitation |
| --- | --- | --- |
| Shifted auxiliary exponential | Joint density factors with a common ordered-slot factor, so exact uniform deadline matching is preserved | Common shift cannot exceed the minimum rate; equality uses infinite deadlines |
| Optimality of maximal shift | Conditional survival bound holds throughout the stated common-reference one-sided class | Does not optimize all auxiliary representations or all explorations |
| Fixed additional arrivals | Beta residual powers produce a weighted assignment; the two-label counterexample is exact | Fully eligible heads no longer guarantee a fair switch |
| Full Poisson bridge and Gamma augmentation | Capacitated matching and common-shape Gamma deadline identities follow from joint densities | Projecting first occurrences does not preserve every switch |
| Gamma/common-base PD theorem | Every use of exponentiality in the two-colour finite proof is replaced by the marked density and its one-point/distinct-pair witness moments | General-base overlap is the normalizer ratio; scale normalization needs separate justification outside Gamma |
| Uniform count/partition decorrelation | Conditional cycle deletion, harmonic expectations and residual mass prove the finite bound uniformly in the permutation size | The count parameter approaches one on the unit circle for the independence application |
| Same-cycle weight comparison | Uniform subset variance and sorting contraction prove the bound while preserving the exact count | Zero-weight cycles remain part of the separately recorded count |
| Rate-band count/PD theorem | The actual colour exposure keeps every original cycle and supplies the needed path-mass bounds | No independent count-only replacement may be used for the joint partition |
| Sukhatme corollary | Current fixed-power marginal count theorem plus the rate-band condition gives the Gaussian/PD product limit | Relies on the existing marginal theorem; no new marginal count coefficient is asserted |
| Eligible-head Ewens fibers | Conditioning all other images leaves a finite Ewens law under a positive tilt | Tilted good-event estimates and complex integrability are still needed |
| Weighted Ewens short mass | Subset-cycle domination for parameter at least one; recursive-forest refinement below one | The bound is homogeneous in arbitrary nonnegative weights |

The root derivations and parallel mathematical reviews independently checked the three count-preserving lemmas, the band application, and the Gamma/common-base substitutions. No gap was found in these stated derivations. Their integration should still receive a fresh independent review, especially the conditioning interfaces and current source hypotheses.

## Exact finite corroboration

Run `python3 scripts/review/check_clock_augmentation.py`. The check is also registered in `verification.json`, so `make verify` runs it with the other finite consistency programs.

- All 5,913 permutations for sizes one through seven are enumerated.
- Eight weight profiles include a billion-to-one disparity and a single positive atom with zero-weight labels.
- Four Ewens parameters produce 224 law/profile cases and 3,220 threshold checks of the weighted short-cycle mass inequality.
- There are 56 same-cycle weight/cardinality comparisons, checked by an exact squared inequality.
- CLIMB checks cover 63 conditioned histogram laws and 711 assignment probabilities, plus 63 slice models and all 3,411 open parameter cells, of which 1,989 are feasible. They check 9,180 conditional assignment probabilities and the sequential sampler.

The assertions use rational arithmetic. A floating-point ratio is printed only as a descriptive diagnostic. Enumeration is finite corroboration, not an asymptotic proof, and is not described as Lean or formal verification.

## Integration boundary

The new files are research notes and a handoff index. Canonical manuscript sources, PDFs, catalog publication records and archived files are unchanged. One stale status sentence is corrected to match the already-existing quantitative PD theorem. New research-note dependencies are recorded separately from active-paper dependencies.

Future integration must preserve exact-mean conventions where required, fixed versus growing quantifiers, the common exposure used for joint observables, and the distinction between an exact conditional identity and a high-probability model-specific estimate. The related repository notes retain their unresolved monotonicity, signed remainder, calibration and simultaneous-coupling tasks.
