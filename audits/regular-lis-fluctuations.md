# Increasing subsequences for positive regular rate profiles

The manuscript treats a fixed positive continuously differentiable rate function sampled on the deterministic grid. It also treats a fixed-size independent sample from its Luce permuton. The stable law uses the deterministic variational shape as its center. At a degenerate global maximizer the larger correction and its fine centering are essential. [Manuscript](../papers/regular-lis-fluctuations/regular-lis-fluctuations.tex)

## Explicit centering for the critical three-plateau profile

The discontinuous example has rates $1,3,1$ and specific label widths proportional to $A_{\ast}^2,1,C_{\ast}^2$. Write $d=J_{\ast}/2$, $N=nd^2$, and $E=N^{1/6}$. The exceedance prefactor $\mathcal A$ is approximately 0.0205844461. Let $H$ solve

$$
 \mathcal A N^{1/12}H^{-11/8}e^{-4H^{3/2}/3}=1.
$$

The original deterministic rows, the fixed-size independent sample and the Poisson model have the standard Gumbel limit centered at $2\sqrt N+EH$ with scale $E/(2\sqrt H)$. With $b=(\log N/16)^{2/3}$, the correction to $b$ is $[(\log\mathcal A)/2-(11/16)\log b]/\sqrt b+o(1/\sqrt b)$. The exact coefficient is the action-derivative expression in the paper. The decimal is a numerical check of that expression. The named parameters $A_{\ast},C_{\ast}$ specify the widths in this example. [Manuscript](../papers/regular-lis-fluctuations/regular-lis-fluctuations.tex)

| Part of the new proof | Checks |
| --- | --- |
| Two fixed cut clocks | The independent homogeneous rectangle saddle gives a survival of order $h^{-3}e^{-4h^{3/2}/3}$. On the two outside plateaus, the two-time Plancherel covariance supplies the extra decay in pin separation while retaining this prefactor. The middle plateau needs only its one-point tails, even when both endpoints move. |
| Entire gate boxes and their multiplicities | For two candidate boxes each exterior plateau uses a shared added strip. Comparing a target box between two homogeneous squares preserves its internal dependence. Endpoint tangents cancel only after summing over both sides of each cut. The first-row comparison controls the resulting small height shift in relative probability. Second Bonferroni bounds on separated boxes and integration of the two-dimensional free Gaussian yield the local intensity factor 64 after the large-box limit. |
| Quartic saddle and the full sample | Integration follows the curved conditional optimum of the second gate. Its normal Gaussian width and the first gate’s quartic width give the power $H^{-11/8}$. Uniform collar bounds allow comparisons at shifted thresholds before summation over independent core strips. The deterministic rows and fixed-size model follow by subsampling within plateaus. |

The finite verification script recovers the quartic coefficient and the normal curvature from the original two-clock action, then recomputes $\mathcal A$. Finite checks and independent AI readings accompany the argument. A complete independent human proof review remains outstanding. For smooth transitions the clock density varies inside a plateau replacement, and transferring the absolute local intensity remains open. [Reproducible verification](../scripts/review/check_high_lis_crossings.py) · [Borodin–Olshanski, Theorem 3.3](https://arxiv.org/abs/math-ph/0402064)

## Relation to the original question

Chatterjee, Diaconis and Kim ask for the distribution of the longest increasing subsequence on page 140. Borga, Chatterjee and Diaconis discuss increasing subsequences in §5.3. Borga and Dubach give first-order results for overlapping profiles and identify fluctuations as a further question in §1.6. The companion manuscript handles the ordinary Sukhatme rates. The present paper identifies the fluctuation law for every fixed positive C¹ rate profile on the unit interval, including profiles with several maximizing curves. This completes the repository’s ten distributional cases at the manuscript stage. The count covers five statistics in the ordinary Sukhatme and fixed regular positive-profile regimes, subject to each result’s own hypotheses. Unrestricted triangular arrays and the full Robinson–Schensted–Knuth shape remain separate questions. [CDK, p. 140](https://doi.org/10.1016/j.jalgebra.2023.08.009) · [BCD, §5.3](https://arxiv.org/html/2509.07729v3#S5.SS3) · [Borga and Dubach, §1.6](https://arxiv.org/html/2610.30382v2#S1.SS6) · [Ordinary Sukhatme theorem](../papers/luce-lis-fluctuations/luce-lis-fluctuations.tex).

## Finite-model Gumbel theorem

A fixed positive C¹ profile with at least one degenerate global maximizer gives standard Gumbel fluctuations for the LIS. The theorem applies to the original deterministic rows, the fixed-size independent sample and the Poisson clock sample. When all global maximizing curves are stable, the earlier independent directed-landscape limits still describe their competing scores.

Write $J_{\ast}$ for the maximal action, $N=n(J_{\ast}/2)^2$, $E=N^{1/6}$ and $2p\ge4$ for the largest order of contact at the cut. Put $γ=(p-1)/(6p)$ and $b=(3γ\log N/4)^{2/3}$. For each retained interval $I$ near a maximizing branch of that order, let $M_I$ be the greatest score through that interval in the full Poisson clock sample. Define $k_n$ to be the first integer $k$ with $\sum_I\mathbb P(M_I>k)\le1$. With $b_n=(k_n-2\sqrt N)/E$, the paper proves

$$
 b_n=b+O\left(\frac{\log b}{\sqrt b}\right),\qquad
 \mathbb P\left(L_n\le k_n+y\frac{E}{2\sqrt{b_n}}\right)\longrightarrow e^{-e^{-y}}.
$$

Theorem 23.1 gives this limit. Corollary 23.2 also permits centering at any median $m_n$ of the actual length in the chosen sampling model. With $s_n=E/(2\sqrt b)$, one has $(m_n-k_n)/s_n\to-\log(\log 2)$ and $\mathbb P(L_n\le m_n+y s_n)\to 2^{-e^{-y}}$. [Theorem 23.1, p. 78](../output/pdf/regular-lis-fluctuations.pdf#page=78) · [Corollary 23.2, p. 82](../output/pdf/regular-lis-fluctuations.pdf#page=82).

For the smooth rate-ratio-three example the optimal action has quartic contact, $p=2$, giving the leading coefficient $16^{-2/3}$. At a fixed positive smoothing width the finite-model logarithmic and constant corrections remain conditional on a relative estimate of the crossing intensity. These terms can exceed or match the fluctuation scale.

### Proof and independent AI review

| Argument | What the reviewers checked |
| --- | --- |
| Probability of a high score through a specified height | Homogeneous Poisson exponential moments retain the $4/3$ upper-tail cost. Restricting near-optimal paths to narrow tubes changes the cost only by powers of the height. Reviewers checked moving gate extensions, short time intervals and the integrable error at the terminal clock. |
| More than one high crossing | Crossings in separated height intervals need disjoint Poisson noise on part of the path. A joint upper bound gives a strictly larger cost and controls double counting within each retained interval. |
| Dependence of the exceedance probability on the level | Near the initial endpoint, a common homogeneous Poisson process approximates the prefix for all relevant gates. Reviewers checked the allocation of excess between a prefix of shrinking length and the remaining positive-length pieces, including large and negative allocations. Greene’s theorem and disjoint occurrence bound the chance that the second recording row is also high. Translating the first row then raises every gate score simultaneously. The hook-length formula bounds the effect on its probability. |
| Passage to Gumbel and the original permutation | Finite differences of the aggregate log probability give a factor $e^{-y}$ after a threshold shift of $yE/(2\sqrt{b_n})$. Reviewers checked the integer quantile, the order of the comparisons with independent interiors, and the final scalar transfers to the fixed-size and exact-row models. |

Christopher D. Long is the manuscript author. The Gumbel proof and its write-up were developed with Codex in this December revision. Separate AI reviewers challenged the arguments above. The author reports partial human understanding, and a complete independent human proof review remains outstanding. Using exact standard-tableau counts, the finite verification script checks density ratios for two-sided top-row lifts and the accompanying change in the maximum over a fixed barrier. [Recording-row checks](../scripts/review/check_high_lis_crossings.py).

The earlier GitHub version established the leading contact-order correction and high-crossing probabilities. The refined finite-model limit is new to this revision. [Previous manuscript source](https://github.com/long-mathematics/luce-tsetlin-permutations/blob/c3bce964fe51d11fa42af303550419d783bd17d3/papers/regular-lis-fluctuations/regular-lis-fluctuations.tex).

### Literature and deposit comparison, 1 December 2026

- Borga and Dubach establish the growth order for nonincreasing Luce arrays and the first-order variational constant for their profile class, including ordinary Sukhatme weights. Their §1.6 poses the fluctuation problem. The public Hexagon paper *Stratified Hammersley Laws for Luce Permutations* gives the author’s first-order result. Both are credited in the present manuscript. [Borga and Dubach, v2](https://arxiv.org/abs/2610.30382v2) · [Hexagon 2612.00080v1](https://hexagonmath.org/2612.00080v1).
- Chen and Pu’s November preprint proves a Gumbel law with explicit centering for the maximum of the stationary Airy₁ process over an expanding interval. It shares the logarithmic orders and the use of separated exceedances. Here the observable is the LIS in a finite, inhomogeneous Luce sample, and the top-row comparison produces an implicit center from its own interval probabilities. [Chen and Pu](https://arxiv.org/abs/2611.23658) · [Borodin and Olshanski on the homogeneous recording process](https://arxiv.org/abs/math-ph/0402064).
- Baslingker, Krishnapur and Madiman prove log-concavity for Poissonized Plancherel rows, and Yupeng Li’s October preprint proves log-concavity for the fixed-size uniform-permutation LIS counts. The present proof needs a quantitative curvature estimate for a rare crossing selected against an independent inhomogeneous suffix. [Baslingker, Krishnapur and Madiman](https://arxiv.org/abs/2412.15116) · [Li](https://arxiv.org/abs/2610.36483).
- Public arXiv searches for Luce permutations, Luce Gumbel, and the Luce model with increasing subsequences, and Hexagon searches for Luce, Gumbel, longest increasing subsequences and the manuscript title found no earlier deposit of this manuscript or other statement of this finite-profile Gumbel theorem. Hexagon’s other LIS search hit concerns enumerative recurrences. This is a dated public-record search. [arXiv Luce search](https://arxiv.org/search/?query=%22Luce+permutations%22&searchtype=all) · [Hexagon Luce search](https://hexagonmath.org/search?q=Luce) · [Hexagon recurrence paper](https://hexagonmath.org/2611.01350v1).

## Methods shared across the program

| Earlier result | Use in this manuscript |
| --- | --- |
| The stratified Hammersley paper identifies the first-order action. | It specifies the correct leading term and the class of optimizing clock curves. [Published shape theorem](https://hexagonmath.org/abs/2612.00080v1) |
| The companion paper couples exact deterministic rows to independent planar samples and jointly couples Poisson thinnings. | The grid-to-sample error is bounded in each fixed moment norm. Marked upper and lower clouds compare whole competing paths in the same landscape. [Companion manuscript](../papers/luce-lis-fluctuations/luce-lis-fluctuations.tex) |
| Two-rate phase coexistence and the vanishing-rate Sukhatme endpoint | Pinning and trimming both ends separates distinct branches. Dyadic terminal squares control the cost at arbitrarily large clock times. The signed density in an increasing region requires an added upper estimate for transverse excursions. [Companion audit](luce-lis-fluctuations.md) |
| Residual exponential clocks in the cache and coupon processes | A label with rate $f(x)$ has survival weight $e^{-h f(x)}$ at time $h$. Reparametrizing the surviving labels gives a family of Luce profiles along which stationary boundary data can be varied. This elementary identity is used directly. [Residual-clock representation](https://hexagonmath.org/abs/2612.00065v1) |

## Proof checks

- The survival-coordinate action is a concave weighted geometric mean when the largest rate is at most twice the smallest. The equality conditions handle flat pieces even at the ratio-two threshold.
- Compactness of the connecting parameters and analytic dependence on the terminal shooting parameter give finitely many stationary curves for each positive C¹ profile. The terminal coefficient in the Euler equation is singular. Its integrated form is a contraction near the terminal corner even with merely continuous label derivative.
- Varying the terminal parameter gives the unique terminal-vanishing solution of the Jacobi equation, up to scale. A simple shooting root gives a strictly positive Dirichlet form at a global maximizer. For survival reweighting, distinct shots at a common initial height have distinct derivatives of the action.
- For each stable branch the signed passage proof uses homogeneous moderate-deviation estimates on transverse annuli. A vertical change of variables bounds excess clock intensity close to the terminal corner. Pinning before that corner gives the same limit as a terminal homogeneous upper comparison. Trimming to disjoint physical tubes transfers independence between distinct branches. The proof covers arbitrary positive contrasts under the stated stability condition.
- The construction of a degenerate *global* maximizer varies the first plateau width and the rate of a middle plateau. It checks endpoint optima, smoothing, and persistence of ties under a simple shooting root. A null second variation at a nonglobal stationary point does not imply the example.
- At a degenerate maximizer the positive Jacobi direction gives many nearly optimal paths. A Galilean change on time slabs gives a separate check of divergence. Conditional clocks and disjoint Poisson restrictions supply independent interior trials. Two-sided estimates give excess of order $n^{1/6}(\log n)^{2/3}$ with high probability and in mean. The upper bound divides the raw clock into bands of unit height and narrows label intervals at late times. The lower bound uses logarithmically many cells per candidate and chooses among disjoint candidates before revealing the endpoint clocks. An independent review checked the uniform rectangle tail and both grid rounding errors. [Löwe–Merkl upper moderate deviations](https://pure.tue.nl/ws/files/3380521/553767.pdf) The subsequent finite-model Gumbel proof above identifies the law about the implicit center.

The [numerical check](../scripts/review/check_regular_lis_fluctuations.py) uses a family with explicit action-time clocks. It checks the transformed density on the diagonal, the second variation against direct perturbations of the original action, and a discretized Dirichlet eigenvalue for four rate profiles, including both signs and the factor-two threshold. It also computes an exact finite LIS distribution. In the exponential race the next unseen label is drawn with probability proportional to its remaining rate. Recording the seen-label set and the patience-sorting pile tops permits prefixes with the same state to be combined. The six-label calculation agrees entry by entry with direct summation over all 720 clock orders and enumeration of every candidate subsequence.

Codex generated the arguments and manuscript text. Separate AI reviews challenged the variational geometry, the signed excursions, the terminal bound, the degeneracy construction and the passage-law comparisons. Complete independent human proof review is outstanding. The local checks and repository CI check reproducibility and finite identities.

## Related results

The homogeneous Poisson metric and its uniform estimates come from Dauvergne and Virág. The continuum path estimates and skew stationarity use the directed landscape of Dauvergne, Ortmann and Virág. Integrable inhomogeneous geometric last-passage models and a time-dependent quadratic potential in finite-temperature KPZ have related features under different model assumptions. [Poisson metric convergence](https://arxiv.org/abs/2104.08210v4) · [Directed landscape](https://arxiv.org/abs/1812.00309) · [Inhomogeneous geometric model](https://arxiv.org/abs/2610.38646) · [Quadratic KPZ potential](https://arxiv.org/abs/1909.11557)

Basu and Bhattacharjee prove leading asymptotics for large maxima of the stationary Airy processes. Chen and Pu identify a Gumbel law for the maximum of the Airy₁ process. Applying such an extreme-value theorem here would require the tail and neighboring-exceedance probabilities for Luce paths forced through nearby crossing heights, with accuracy on a growing interval. No identification with either stationary Airy process is known in this work. [Airy extrema](https://arxiv.org/abs/2406.11826) · [Chen and Pu, November 2026](https://arxiv.org/abs/2611.23658)

## Counting high crossings at a cut

The factorial-moment method used for [short cycles](https://hexagonmath.org/abs/2612.00083v1) has an exact finite analogue for counting high LIS crossings. Fix a cut after label $m$, an integer threshold $u\ge1$, and independent exponential row clocks $T_i$ of arbitrary positive rates. For clock height $t$, let $A(t)$ be the LIS of left labels with $T_i\le t$ and $B(t)$ the LIS of right labels with $T_i>t$. Each LIS is calculated in label order with increasing clock values. The whole processes $A$ and $B$ are independent. Joining chains at the cut gives $L_n=\max_{t\ge0}(A(t)+B(t))$. Every increasing chain can be split at a height between its left and right clocks. Empty halves are allowed.

Write $H_j$ for the first height at which $A$ reaches $j$, taking $+\infty$ if it never does. At distinct clocks the sum can increase only at one of the $H_j$, by one. Let $q=\min(m,u)$. For $1\le j\le q$ put $I_j=1$ if $H_j<\infty$ and $B(H_j)=u-j$, and put $I_j=0$ otherwise. The number of upcrossings from $u-1$ to $u$ is exactly $U=\sum_j I_j$. The event $L_n<u$ occurs exactly when $B(0)<u$ and $U=0$.

Let $M_r$ be the expected number of $r$-element subsets of the upcrossings, counting only outcomes with $B(0)<u$. Then the exact lower-tail probability is $\sum_{r=0}^q(-1)^rM_r$, by inclusion-exclusion. The zeroth term is $\mathbb P(B(0)<u)$. For $r\ge1$ let $J$ range over the increasing $r$-tuples of distinct indices in the first $q$ levels. Let $F_J$ be the joint measure of the corresponding left record heights, restricted to finite coordinates. Conditioning on these heights and using independence gives

$$
M_r=\sum_J\int\mathbb P\left(B(0)\lt u, B(t_k)=u-j_k\text{ for all }k\right)dF_J(t).
$$

Truncating at one and two gives lower and upper bounds, respectively, for the lower-tail probability. There is also an exact way to group repeated crossings. For an integer $d\ge1$, retain a crossing $I_j=1$ only when none of the preceding $d$ indices was a crossing. The retained count is zero exactly when $U=0$, since the first crossing is always retained. Two retained indices are more than $d$ apart. For $d=1$ the retained count is $U-\sum_{j=2}^q I_{j-1}I_j$. Its expectation removes the adjacent-pair contribution explicitly. Inclusion-exclusion now involves separated starts of groups. The size of the remaining joint probabilities is an asymptotic problem.

The right-hand probability brings the caching result back into play. At one height $t$, right labels survive independently with probabilities $e^{-t\theta_i}$. Given the survivor set, subtracting $t$ leaves independent exponentials of the original rates. Thus $B(t)$ has the ordinary Luce LIS law on that random subset in its inherited label order. For two heights these subsets are nested and their orders share clocks. These joint probabilities remain of interest for computing explicit centering corrections from a local crossing law.

One bound controls several record jumps occurring in an unusually short clock interval. Condition on the left labels and suppose $H_j=t<H_{j+d}=s<\infty$. For both indices to be upcrossings, the right length must drop by exactly $d$. Among any longest right chain at $t$, at least $d$ of its labels must then have clocks in $(t,s]$, since all its remaining labels still give a chain at $s$. For any specified $d$ increasing right labels, the integral over increasing clocks in this interval is at most the simplex volume $(s-t)^d/d!$ times the product of their densities at $t$. Summing the products over label sets is bounded by their sum raised to the power $d$ divided by $d!$. Set $V(t)=\sum_{i>m}\theta_i e^{-t\theta_i}$. The resulting conditional bound is

$$
\mathbb P(I_jI_{j+d}=1\mid\text{left clocks})\le\min\left(1,\frac{[(s-t)V(t)]^d}{(d!)^2}\right).
$$

At spacings for which the right side equals one, stronger information about the high winning chains is needed.

For rates $(3,1,4,2,6,5)$, the middle cut and threshold four, summing the exponential-race weights over all 720 orderings gives $\mathbb P(U=2)=112893667/14665931280$ and $\mathbb P(U=3)=1/5670$. For example, in clock order $(1,2,4,3,6,5)$, the successive scores are $2,3,4,3,4,4,3$. The numerical program verifies the threshold identity at every possible level on these six labels. Multiple crossings of one threshold already matter in this example.

On this example the first two Bonferroni bounds with the original upcrossings are approximately $[0.866102,0.874329]$. Keeping only starts of consecutive runs gives $[0.873722,0.874152]$. With at most three left records there are at most two such starts, so the second upper bound is exact.

A separate first-moment check conditions on the left clock order. The waiting times to successive left records are sums of the corresponding independent exponential race spacings. Expanding the survivor-subset probabilities on the right gives a finite sum of exponentials in the clock height. Integrating term by term against the left record heights uses the Laplace transforms of the race spacings. This gives $\mathbb E U=610942069/4562734176$ at level four, agreeing with direct enumeration.


## Single and joint high scores

The updated paper determines the leading correction in probability and in mean. Write $J_{\ast}$ for the maximum action and $N=n(J_{\ast}/2)^2$. If the optimized action at a cut has a deficit of order $2p_i$ at maximizing height $i$, put $p=\max_i p_i$. The coefficient of $N^{1/6}(\log N)^{2/3}$ is $[(p-1)/(8p)]^{2/3}$. The paper constructs a smooth positive profile with a unique quartic optimum, giving $p=2$ and coefficient $16^{-2/3}$.

The original Poisson, fixed-size and exact-row models have one-pin logarithmic cost $4/3$ for thresholds $h$ in edge units at and above a fixed multiple of $(\log N)^{2/3}$ with $h=N^{o(1)}$. For two prescribed pins separated by a fixed multiple of $\sqrt h$ in edge coordinates, the joint cost is an explicit minimization over an interval containing the cut. Its small-separation expansion begins at $4/3$ with slope two. The cost equals $8/3$ beyond a finite profile-dependent separation. These are logarithms divided by $h^{3/2}$. Equality with twice the single cost leaves the relative error in the product probability undetermined. The proof uses separate homogeneous, extended time slabs to bound random endpoints without conditioning the extension clocks on their passage lengths. For a pair of paths the overlap slabs are charged once and the disjoint ones separately. [Homogeneous upper deviations](https://pure.tue.nl/ws/files/3380521/553767.pdf) · [Metric entropy in the continuum](https://arxiv.org/abs/2405.14924).

At a single height in the continuum crossing field the upper-tail equivalent includes an explicit determinant factor. Testing all nearly high paths against linear shifts reduces its calculation to a Brownian bridge on each side. Independent AI readings checked the sign of the tilt, the cost of low unpenalized scores, the terminal integrability and the two-half convolution. Conditional on the continuum score at zero exceeding $H$, the chance that it also exceeds $H$ at height $t/H$ tends to $2\Phi(-2\sqrt{|t|})$. The proof gives a joint limit at every fixed finite set of offsets using a common Brownian bridge mark and two independent local Brownian increments. Two other AI readings checked the common endpoint extension, shear identification and conditioning on the two half heights. Relative tail estimates at this spacing in the original permutation remain open. [Conditioned polymer paths](https://arxiv.org/abs/2311.12009) · [Homogeneous upper-tail field](https://arxiv.org/abs/2501.00932).

The finite Poisson maximum can be coupled to the maximum over independent groups of nearby crossing heights. The error is smaller in probability than the fine fluctuation scale. Only branches of largest contact order contribute. The hook-length comparison above proves the aggregate exceedance ratio needed for the Gumbel law. Poisson deletion also expresses a one-unit change in the exceedance intensity in terms of pivotal points, keeping the cap scores fixed. Separate asymptotics for the pivotal fraction and intensity derivative in inhomogeneous blocks remain open. [Integrable-ensemble log-concavity](https://arxiv.org/abs/2412.15116) · [Uniform-permutation result](https://arxiv.org/abs/2610.36483).

### Finite probability checks

The [exact clock recursion](../scripts/review/check_high_lis_crossings.py) conditions on the two relative orders and integrates their interleavings. It verifies the full joint law of which records are upcrossings against independent whole-permutation enumeration, including thresholds reached before the first left clock and empty halves. For the six-label example the probabilities of records 1 and 2 both crossing, and records 1 and 3 both crossing, are $17/4312$ and $13/21420$ respectively.

The [sampling program](../scripts/review/sample_quartic_crossings.cpp) uses the unsmoothed three-plateau example as a finite diagnostic. Rates are exactly 1, 3, 1. The plateau counts round the explicit critical proportions, and the pins lie at the critical raw clock and at displacements of half and twice $n^{-1/6}$ from it. In each experiment an independent pilot chose a level just above its empirical 95th percentile for the first pin. The following proportions use 22,000 fresh rankings per size. They concern paths reaching a prescribed score at those clock heights. The subsequent smoothing argument is analytical.

| Rows | Pilot size | Threshold | First pin | First and nearer pin | First and farther pin |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 2,048 | 1,800 | 78 | 903/22,000 | 552/22,000 | 394/22,000 |
| 8,192 | 2,500 | 157 | 1,041/22,000 | 642/22,000 | 447/22,000 |

For 8,192 rows the two joint estimates are 2.92% (95% Wilson interval 2.70–3.15%) and 2.03% (1.85–2.23%). The pseudorandom seeds were 1201202601 and 1201202602. These finite-size counts measure clustering at the stated thresholds. They do not test convergence of an extreme-value law.

### Two tests of possible transfers

In a homogeneous Poisson rectangle of mean $N=t^2$, delete one point from a configuration whose longest chain has length $k$. A deletion decreases the length exactly when the point belongs to every longest chain. Near the upper edge $k=2t+t^{1/3}h$, with $h\to\infty$ and $h=o(t^{2/3})$, the conditional mean number of these common points is asymptotic to $t$. The granular upper-tail hazard is asymptotic to $2\sqrt h/t^{1/3}$. The proof combines Poisson deletion with a rank-one threshold shift and rank-two intensity derivative of the discrete Bessel kernel. Exact enumeration through seven points checks the deletion identity at every length, and an independent finite Poisson calculation checks the kernel index and derivative normalizations. For nonuniform retained blocks the effective pivotal fraction and the variation of the upper tail with intensity are still to be estimated. [Johansson's discrete Bessel kernel](https://annals.math.princeton.edu/2001/153-1/p05).

Even the Poissonized model with a smooth positive profile can fail log-concavity in the score threshold. Take a smooth nondecreasing $\phi$ equal to zero on $[0,p]$ and strictly increasing afterward, and rates $f_K(x)=e^{K\phi(x)}$. Write $q_k(r)=\mathbb P(L\ge k)$ at Poisson mean $r$. For fixed $K$ and $k$, conditioning on the count gives $q_k(r)=r^k a_k(K)/k!+O(r^{k+1})$, where $a_k$ is the chance that all $k$ independent labels in increasing label order have increasing clocks. For $k\ge2$, as $K$ increases this probability tends to $p^k/k!$. If the last label lies above the plateau its clock precedes the penultimate clock with probability tending to one. On the plateau all orders are uniform. Since $a_1=1$, taking first $r\to0^+$ then $K\to\infty$ gives $q_2(r)^2/(q_1(r)q_3(r))\to9p/4$. For $p=1/4$ this is strictly below one. This example concerns small intensities. Local curvature in the specific large-intensity threshold window remains a viable target.

In a calibrated interior chart, write the density as $N R(s+d,s-d)$ with $R=1-k(s)d^2+o(d^2)$ uniformly. On an interval where $|k|$ is bounded below, the negative log of the Hellinger affinity between the native and homogeneous Poisson configurations on $|d|\le w$ has order $Nw^5$, by integrating $N(\sqrt R-1)^2/2$. For $w=N^{-1/6}h^{-1/4}$ and $h$ of order $(\log N)^{2/3}$ this diverges. Replacing the entire configuration on that strip by a homogeneous cloud in total variation cannot transfer the microscopic crossing law. The calculation leaves open a comparison of selected chain scores or of pivotal counts.
