# Increasing subsequences for positive regular rate profiles

The manuscript treats a fixed positive continuously differentiable rate function sampled on the deterministic grid. It also treats a fixed-size independent sample from its Luce permuton. The comparison uses the deterministic variational shape as the center. [Manuscript](../papers/regular-lis-fluctuations/regular-lis-fluctuations.tex)

## Relation to the original question

Chatterjee, Diaconis and Kim ask for the distribution of the longest increasing subsequence on page 140. Borga and Dubach give first-order results for overlapping profiles and discuss fluctuations in §1.6. The ordinary Sukhatme law is in Theorem 17.1 of the companion manuscript. The new positive-profile paper gives a full distribution for all profiles whose maximizing curves are stable, and a different behavior at the shape center for profiles admitting a degenerate global maximizer. The distribution around a refined center in the latter regime is open. Under the program's five-statistic, two-regime convention, the count of fully resolved distributional cases remains nine of ten. [Original question](https://doi.org/10.1016/j.jalgebra.2023.08.009) · [Borga and Dubach](https://arxiv.org/abs/2610.30382v2) · [Ordinary Sukhatme theorem](../papers/luce-lis-fluctuations/luce-lis-fluctuations.tex)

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
- At a degenerate maximizer the positive Jacobi direction gives many nearly optimal paths. A Galilean change on time slabs gives a separate check of divergence. Conditional clocks and disjoint Poisson restrictions supply independent interior trials. Two-sided estimates give excess of order $n^{1/6}(\log n)^{2/3}$ with high probability and in mean. The upper bound divides the raw clock into bands of unit height and narrows label intervals at late times. The lower bound uses logarithmically many cells per candidate and chooses among disjoint candidates before revealing the endpoint clocks. An independent review checked the uniform rectangle tail and both grid rounding errors. [Löwe–Merkl upper moderate deviations](https://pure.tue.nl/ws/files/3380521/553767.pdf) The finer, centered limiting law is unresolved.

The [numerical check](../scripts/review/check_regular_lis_fluctuations.py) uses a family with explicit action-time clocks. It checks the transformed density on the diagonal, the second variation against direct perturbations of the original action, and a discretized Dirichlet eigenvalue for four rate profiles, including both signs and the factor-two threshold. It also computes an exact finite LIS distribution. In the exponential race the next unseen label is drawn with probability proportional to its remaining rate. Recording the seen-label set and the patience-sorting pile tops permits prefixes with the same state to be combined. The six-label calculation agrees entry by entry with direct summation over all 720 clock orders and enumeration of every candidate subsequence.

Codex generated the arguments and manuscript text. Separate AI reviews challenged the variational geometry, the signed excursions, the terminal bound, the degeneracy construction and the passage-law comparisons. Complete independent human proof review is outstanding. The local checks and repository CI check reproducibility and finite identities.

## Related results

The homogeneous Poisson metric and its uniform estimates come from Dauvergne and Virág. The continuum path estimates and skew stationarity use the directed landscape of Dauvergne, Ortmann and Virág. Integrable inhomogeneous geometric last-passage models and a time-dependent quadratic potential in finite-temperature KPZ have related features under different model assumptions. [Poisson metric convergence](https://arxiv.org/abs/2104.08210v4) · [Directed landscape](https://arxiv.org/abs/1812.00309) · [Inhomogeneous geometric model](https://arxiv.org/abs/2610.38646) · [Quadratic KPZ potential](https://arxiv.org/abs/1909.11557)

Basu and Bhattacharjee prove leading asymptotics for large maxima of the stationary Airy processes. Chen and Pu identify a Gumbel law for the maximum of the Airy₁ process. Applying such an extreme-value theorem here would require the tail and neighboring-exceedance probabilities for Luce paths forced through nearby crossing heights, with accuracy on a growing interval. No identification with either stationary Airy process is known in this work. [Airy extrema](https://arxiv.org/abs/2406.11826) · [Chen and Pu, November 2026](https://arxiv.org/abs/2611.23658)

## Counting high crossings at a cut

The factorial-moment method used for [short cycles](https://hexagonmath.org/abs/2612.00083v1) has an exact finite analogue for the remaining LIS problem. Fix a cut after label $m$, an integer threshold $u\ge1$, and independent exponential row clocks $T_i$ of arbitrary positive rates. For clock height $t$, let $A(t)$ be the LIS of left labels with $T_i\le t$ and $B(t)$ the LIS of right labels with $T_i>t$. Each LIS is calculated in label order with increasing clock values. The whole processes $A$ and $B$ are independent. Joining chains at the cut gives $L_n=\max_{t\ge0}(A(t)+B(t))$. Every increasing chain can be split at a height between its left and right clocks. Empty halves are allowed.

Write $H_j$ for the first height at which $A$ reaches $j$, taking $+\infty$ if it never does. At distinct clocks the sum can increase only at one of the $H_j$, by one. Let $q=\min(m,u)$. For $1\le j\le q$ put $I_j=1$ if $H_j<\infty$ and $B(H_j)=u-j$, and put $I_j=0$ otherwise. The number of upcrossings from $u-1$ to $u$ is exactly $U=\sum_j I_j$. The event $L_n<u$ occurs exactly when $B(0)<u$ and $U=0$.

Let $M_r$ be the expected number of $r$-element subsets of the upcrossings, counting only outcomes with $B(0)<u$. Then the exact lower-tail probability is $\sum_{r=0}^q(-1)^rM_r$, by inclusion-exclusion. The zeroth term is $\mathbb P(B(0)<u)$. For $r\ge1$ let $J$ range over the increasing $r$-tuples of distinct indices in the first $q$ levels. Let $F_J$ be the joint measure of the corresponding left record heights, restricted to finite coordinates. Conditioning on these heights and using independence gives

$$
M_r=\sum_J\int\mathbb P\left(B(0)<u, B(t_k)=u-j_k\text{ for all }k\right)dF_J(t).
$$

Truncating at one and two gives lower and upper bounds, respectively, for the lower-tail probability. There is also an exact way to group repeated crossings. For an integer $d\ge1$, retain a crossing $I_j=1$ only when none of the preceding $d$ indices was a crossing. The retained count is zero exactly when $U=0$, since the first crossing is always retained. Two retained indices are more than $d$ apart. For $d=1$ the retained count is $U-\sum_{j=2}^q I_{j-1}I_j$. Its expectation removes the adjacent-pair contribution explicitly. Inclusion-exclusion now involves separated starts of groups. The size of the remaining joint probabilities is an asymptotic problem.

The right-hand probability brings the caching result back into play. At one height $t$, right labels survive independently with probabilities $e^{-t\theta_i}$. Given the survivor set, subtracting $t$ leaves independent exponentials of the original rates. Thus $B(t)$ has the ordinary Luce LIS law on that random subset in its inherited label order. For two heights these subsets are nested and their orders share clocks. Estimating this joint probability at the extreme threshold is a concrete target for the unresolved distribution. The finite identity alone supplies no extreme-value limit.

One bound controls several record jumps occurring in an unusually short clock interval. Condition on the left labels and suppose $H_j=t<H_{j+d}=s<\infty$. For both indices to be upcrossings, the right length must drop by exactly $d$. Among any longest right chain at $t$, at least $d$ of its labels must then have clocks in $(t,s]$, since all its remaining labels still give a chain at $s$. For any specified $d$ increasing right labels, the integral over increasing clocks in this interval is at most the simplex volume $(s-t)^d/d!$ times the product of their densities at $t$. Summing the products over label sets is bounded by the $d$th power of their sum divided by $d!$. Set $V(t)=\sum_{i>m}\theta_i e^{-t\theta_i}$. The resulting conditional bound is

$$
\mathbb P(I_jI_{j+d}=1\mid\text{left clocks})\le\min\left(1,\frac{[(s-t)V(t)]^d}{(d!)^2}\right).
$$

At spacings for which the right side equals one, stronger information about the high winning chains is needed.

For rates $(3,1,4,2,6,5)$, the middle cut and threshold four, summing the exponential-race weights over all 720 orderings gives $\mathbb P(U=2)=112893667/14665931280$ and $\mathbb P(U=3)=1/5670$. For example, in clock order $(1,2,4,3,6,5)$, the successive scores are $2,3,4,3,4,4,3$. The numerical program verifies the threshold identity at every possible level on these six labels. Multiple crossings of one threshold already matter in this example.

On this example the first two Bonferroni bounds with the original upcrossings are approximately $[0.866102,0.874329]$. Keeping only starts of consecutive runs gives $[0.873722,0.874152]$. With at most three left records there are at most two such starts, so the second upper bound is exact.

A separate first-moment check conditions on the left clock order. The waiting times to successive left records are sums of the corresponding independent exponential race spacings. Expanding the survivor-subset probabilities on the right gives a finite sum of exponentials in the clock height. Integrating term by term against the left record heights uses the Laplace transforms of the race spacings. This gives $\mathbb E U=610942069/4562734176$ at level four, agreeing with direct enumeration.
