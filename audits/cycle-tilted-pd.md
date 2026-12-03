# Cycle-tilted Poisson–Dirichlet corollaries

Prepared 3 December 2026. This is a scoped mathematical derivation and two separate AI-assisted proof reviews, together with finite exact corroboration. It is not independent human refereeing or formal verification.

## Repository context and integration

The starting main revision was `db0537d778c38d347e3f92a40f06045a260c1fa5`. At `b9308ab2bcdd912543a9e32add3d5fbb0f1c825c`, [PR #70](https://github.com/long-mathematics/luce-tsetlin-permutations/pull/70) already contained the Gamma/common-base companion and its full marked-moment proof. On 3 December 2026, [PR #72](https://github.com/long-mathematics/luce-tsetlin-permutations/pull/72) merged the cycle-tilted extension into that branch, and #70 brought both results onto main at `aa69cf3589d21daf2a539804b53bebbceff331bf`. [PR #71](https://github.com/long-mathematics/luce-tsetlin-permutations/pull/71) merged the separate X1 handoff. The proof below uses no result from X1.

The [clock-augmentation note, Section 4](../notes/clock_augmentation_and_gamma_races.md) explicitly recorded the missing positive-tilt bad-event estimate. The new results close it at fixed full overlap for every fixed $0<q\le1$. The original Cauchy–Schwarz argument also extends exponential races to a small explicit interval above one.

| Canonical source | New labels | Scope |
| --- | --- | --- |
| [Macroscopic PD manuscript](../papers/macroscopic-pd/spectral-poisson-dirichlet-luce.tex), Section 11 | `lem:tilted-sampling`, `prop:tilt-transfer`, `cor:tilted-pd` | General finite conditional-completion lemma; fixed-overlap transfer below parameter one; comparable-rate exponential application. |
| [Gamma/common-base companion](../papers/gamma-common-base-cycles/gamma-common-base-cycles.tex), Section 4 | `cor:cycle-tilt`, `eq:tilted-sample` | Full bands with normalizer overlap bounded below, including comparable Gamma races of any fixed common shape. |
| [Mod-Poisson manuscript](../papers/mod-poisson/luce_mod_poisson.tex), Section 6 | `cor:tilted-pd-above-one`, `eq:real-two-sided`, `eq:tilted-pd-L2` | Exponential races for $1<q\le\sqrt{s_\kappa}$ with the explicit $s_\kappa$ below. |

The 3 December Hexagon deposits carry these results in [Macroscopic PD v4](../submissions/macroscopic-pd-2612.00052v4.json), [Gamma rankings v1](../submissions/gamma-common-base-cycles-2612.00344v1.json), and [Mod-Poisson v2](../submissions/mod-poisson-2612.00053v2.json). Existing versioned submission receipts and earlier pinned asymptotic-input citations are preserved. Separate bibliography entries identify the new finite interfaces. Both companion citations are pinned to the spectral proof at revision `3fbc6bef0f4cfb20344d3f0282e4caa72abb6783`, distinct from their earlier published-version inputs.

## The proof obligations checked

### 1. Exact completion, with the right sigma-field

The red reveal contains the red source set, the clocks outside that set, and the ordered unlabelled red clock values. It fixes the closed cycles and all directed open paths, but retains the uniform matching of red sources to red targets. Under full activation, path weights are physical vertex counts. Thus, with $C$ closed cycles and $N$ paths,

$$
K_n=C+K(τ_N),\qquad
G_n(t)=\mathbb E[t^C u_N(t)],\qquad u_m(t)=(t)_m/m!,\qquad u_0(t)=1.
$$

Under the global weight $q^{K_n}$ the conditional path permutation is exactly $\mathrm{Ewens}(q)$. The density on the reveal is $q^C u_N(q)/G_n(q)$. None of this asserts independent clocks under the tilted measure. The empty completion has zero path cycles and is explicitly included.

For sampled labels on distinct open paths, use projectivity of the whole conditional Ewens permutation. Do not first fix other free arrows: such extra conditioning can join the sampled paths. The research note's transfer criterion was sharpened to make this distinction explicit.

### 2. Normalizers below parameter one

The exponential `lem:colour-moments` and common-base `lem:marks` give the same full-band interface:

$$
\mathbb E C\le\mathbb E H\le2/p,\qquad
\mathbb E S_2\le(1+4/p^2)n,\qquad
\mathbb P(N\lt np/4)\le e^{-np/16}.
$$

For $0<t\le1$, $u_m(t)$ decreases in $m$ and is bounded above and below by constant multiples of $(m+1)^{t-1}$. Jensen's inequality therefore yields

$$
G_n(t)\ge u_n(t)\mathbb E[t^C]\ge t^{2/p}u_n(t).
$$

On $N\ge np/4$, the integrand is at most $C_{p,t}n^{t-1}$; on the complement it is at most one. The exponential tail gives the matching upper bound. No independence of $C$ and $N$ is assumed. Constants are for fixed $p,t$.

### 3. Weighted exceptional sets and the stronger sample estimate

Let the bad event be a closed-cycle hit or a same-open-path collision in a uniform physical sample. A union bound using $H$ and $S_2$ gives original probability at most $C_pr^2/n$. This event is measurable in the reveal enlarged by the independent sample.

For fixed $0<q\le1$, the reveal density is bounded by $C_{p,q}$ on $N\ge np/4$. The total tilted mass of the complementary event is at most $C_{p,q}n^{1-q}e^{-np/16}$. Hence

$$
d_{\mathrm{TV}}\bigl(\mathcal L_{n,q}(Π_{n,r}),\mathcal E_{q,r}\bigr)
\le\min\lbrace1,C_{p,q}r^2/n\rbrace.
$$

This permits $r=o(\sqrt n)$ for each fixed parameter in the whole interval $(0,1]$. It strengthens the initially proposed full-density estimate

$$
\mathbb E\left[\left(\frac{q^{K_n}}{G_n(q)}\right)^2\right]
=\frac{G_n(q^2)}{G_n(q)^2}\le C_{p,q}n^{(q-1)^2},\qquad
d_{\mathrm{TV}}\le C_{p,q}r n^{-q(2-q)/2}.
$$

The improvement comes from integrating the still-unrevealed completion before transferring this particular event. It does not claim a bounded full density. The checks include $N=0$, $n=1$, and $r=1$; the one-sample partition itself is deterministic. Sampling with replacement costs at most $r(r-1)/(2n)$ and preserves the stronger order.

### 4. Gamma and general bases

The companion's marked density is proportional to $h(t)e^{-bt}$, its union-mark probability is $Z(b)/Z(\theta_i)$, and its one-point and distinct-pair witness means are $1/p$ and $1/p^2$. For all labels in the band and $p\ge p_0>0$, these are exactly the transfer proposition's hypotheses. All parameter arrangements are allowed, and the constants depend on $p_0,q$, not on the base.

For common Gamma shape $α>0$, $Z(x)=\Gamma(α)x^{-α}$, so a rate ratio bounded by $\kappa$ gives $p_0=\kappa^{-α}$. An arbitrary common base does not acquire this scale invariance. The companion's existing counterexample to a rate-ratio-only theorem is retained.

### 5. Topology and physical size bias

Let $M_{n,r}$ be the physical mass missed by $r$ iid labels. The chance that the next label starts a new sampled block is its conditional mean. Ewens consistency gives

$$
\left|\mathbb E_{n,q}M_{n,r}-\frac{q}{q+r}\right|
\le C_{p,q}(r+1)^2/n
$$

for $r<n$. At most $r$ cycles have been seen, so the ranked tail after its largest $r$ cycles is bounded by $M_{n,r}$. In order of first discovery, the residual after $r$ distinct cycles is bounded by the same missing mass. Taking $n$ and then $r$ to infinity establishes the needed mass tightness in $\ell^1$. Finite sampled-partition identification gives PD(0,q), and physical size bias gives GEM(0,q) with Beta(1,q) stick factors. The fraction in a uniform-root cycle has that beta law.

The unseen-mass expression $q/(q+r)$ is not the exact mean tail after $r$ distinct GEM cycles; the latter is $(q/(q+1))^r$. This distinction is explicit in the canonical proof.

### 6. The additional exponential interval above one

The mod-Poisson manuscript's independent `cor:real-growth` and `eq:exponents` give, uniformly on $1\le t\le s_\kappa$,

$$
\log G_n(t)=(t-1)H_n+O_\kappa(1),\qquad
s_\kappa=\left(1+\frac1{4\kappa}\right)^{1/(4\kappa+1)}.
$$

Both $q$ and $q^2$ lie in this interval when $1<q\le\sqrt{s_\kappa}$. The full-density second moment and the original sampled bad-event bound prove TV error $C_{\kappa,q}r n^{-q(2-q)/2}$. The same missing-mass argument gives the PD/GEM limits. The interval is positive and lies below two. No limiting rate profile is required.

This corollary lives in the mod-Poisson document to keep dependencies acyclic. That document imports the finite spectral interfaces; the spectral proof below parameter one imports no mod-Poisson conclusion. Neither analytic theorem uses the new tilted-partition corollary.

## Attribution and remaining questions

Adam Guetz's temperature-path paper supplied the earlier stimulus for the augmentation and eligible-head investigation, as recorded in the research notes. The present transfer grew out of reviewing the [Cohen–Lenstra second-moment paper](https://github.com/google-deepmind/superhuman/blob/main/cohen_lenstra/second_moment_3_torsion.pdf), in the [Pagano/Cogentic collaboration](https://github.com/google-deepmind/superhuman/blob/main/cohen_lenstra/README.md). That review drew attention to weighted exceptional sets. The proof uses the existing Luce/common-base decomposition, Ewens consistency, Jensen and elementary change of measure; no arithmetic-statistics theorem is an input. No global novelty claim is made from this comparison.

The following remain outside the new conclusions: general fixed $q>1$; Gamma tilts above one; varying $q_n$; a tilted no-atom-at-zero spectral criterion with exceptional rates; arbitrary prescribed root sets or deletion histories; and complex tilted partition laws. The growing quantity proved here is the number of uniformly sampled physical labels. No existing microscopic, endpoint, count-centering, or published-version hypothesis is silently broadened.

## Exact finite corroboration

Run `python3 scripts/review/check_cycle_tilt.py`, also registered in `verification.json`. It uses rational arithmetic and independently compares permutation enumeration with Chinese restaurant recursion and the Ewens partition formula.

- 874 permutations, including the empty permutation, give 28 normalizer checks.
- 508 arbitrary marked-subset restrictions give 4,620 partition-probability comparisons.
- Eleven physical path/closed-cycle profiles give 248 sampled-partition laws and 5,462 expanded-permutation cycle-count identities.
- Four artificial reveal laws with differing path and closed-cycle counts give 12 tilted mixture sample checks, including the marginalized density and the full-density second moment.
- Parameters are $1/3,1/2,1,3/2$; profiles include closed cycles, unequal path lengths and empty path lists. Both sampling conventions are checked.

All assertions pass. These tests corroborate finite interfaces, rather than substituting for the asymptotic proof or its marked-moment hypotheses.

## Integration validation

- `make test`: all 61 tests pass, including the cross-checkout PDF reproducibility tests.
- `make verify`: all 15 registered finite consistency programs pass, including the new exact cycle-tilt checker.
- `make pdf`: all 21 active manuscripts compile without the builder's rejected LaTeX diagnostics. The three revised PDFs contain 37 pages (macroscopic PD), 23 pages (mod-Poisson), and 10 pages (Gamma/common-base).
- `make check`: all 21 rebuilt PDFs reproduce their tracked snapshots byte for byte; the catalog, dependency graph, Markdown links and mathematics, source/PDF hashes, and frozen archives pass. The build uses an isolated Ubuntu 24.04-compatible TeX Live 2023 environment matching the repository's CI toolchain.
- Visual review covers every changed macroscopic-PD page, all mod-Poisson pages after insertion and their polished ending, and all Gamma pages. New proof displays and references were checked at full size. Bibliography pagination was adjusted to remove lone-reference pages; there is no clipping, overlap, missing glyph, or unresolved reference in the reviewed output.
- `git diff --check` passes. The other 18 active manuscript snapshots and every frozen archive file remain byte-identical to the starting Gamma branch. Versioned publication receipts are unchanged.

These are repository integration checks and scoped AI-assisted mathematical reviews. The new arguments remain subject to independent human mathematical review.
