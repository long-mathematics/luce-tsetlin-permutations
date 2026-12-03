# Clock augmentation, Gamma races, and exact matching fibers

## Status and purpose

This research note records deductions prompted by Adam Guetz's *Cycles of Luce Permutations Along a Temperature Path*. The density identities, counterexample, optimality statement, Ewens fiber identities, and Gamma proof transfer below have been checked directly. They are research results recorded for further audit, not additions to the claims of an existing paper. Global novelty has not been established.

**Integration update, 3 December 2026.** The common-base transfer is now developed in the [Gamma companion](../papers/gamma-common-base-cycles/gamma-common-base-cycles.tex). The positive-tilt bad-event gap in Section 4 is closed at fixed full overlap for every fixed $0<q\le1$, with sampled-partition TV error $O(r^2/n)$. The [spectral manuscript](../papers/macroscopic-pd/spectral-poisson-dirichlet-luce.tex), `prop:tilt-transfer` and `cor:tilted-pd`, proves the abstract interface and Luce application; the Gamma companion applies it. The [proof audit](../audits/cycle-tilted-pd.md) records a further small interval above one for exponential clocks. The three results were submitted as Macroscopic PD v4, Gamma rankings v1 and Mod-Poisson v2. The [edition history](../README.md#hexagon-submissions-and-publications) tracks their release.

The quantitative transfer uses the two-colour argument in [the macroscopic PD source at commit 2f4eb0266ac35bd1db23cde6621ef305ca30cbca](https://github.com/long-mathematics/luce-tsetlin-permutations/blob/2f4eb0266ac35bd1db23cde6621ef305ca30cbca/papers/macroscopic-pd/spectral-poisson-dirichlet-luce.tex), specifically the lemmas labelled `lem:colour-moments` and `lem:prefix-rounding` and the proof of `thm:colour-rate`. Use that pinned source when checking this note.

Related count-preserving coupling and independence results are in [count_partition_independence.md](count_partition_independence.md).

### Attribution and prior art

Guetz supplies the immediate motivation: his Lemma 10.1 conditions on second arrival times to obtain uniform deadline matchings; Lemmas 10.2–10.3 use eligible heads for exact cycle switching. His weighted completion Lemma 10.8 gives the uniform short-cycle mass inequality extended below. Consult the [paper page](https://learnedresponselabs.github.io/papers/luce_cycles_temperature_path.html) and [LaTeX source](https://learnedresponselabs.github.io/sources/papers/luce_cycles_temperature_path/main.tex).

Auxiliary-variable representations and uniform permutations under position restrictions have substantial antecedents. Relevant primary sources are Andersen and Diaconis, [*Hit and run as a unifying device*](https://numdam.org/item/JSFS_2007__148_4_5_0/), JSFS 148(4), 5–28 (2007), especially Section 3.3, and Zhong, [*Mallows permutation models with L1 and L2 distances I*](https://arxiv.org/html/2112.13456v1), Sections 2.1–2.2. These establish a prior-art context for the augmentation method. This note makes no claim to have invented restricted-permutation sampling or auxiliary uniformization.

## 1. Shifted auxiliaries for the original exponential race

Let independent $T_i$ have law $\mathrm{Exp}(\theta_i)$, with positive deterministic rates. Rank the $T_i$ increasingly and write $t_1<⋯<t_n$ for their ordered values. Fix $c<\min_i\theta_i$ and independently sample

$$
X_i^{(c)}\sim\mathrm{Exp}(\theta_i-c),\qquad S_i^{(c)}=T_i+X_i^{(c)}.
$$

The joint density is

$$
f_i(t,s)=\theta_i(\theta_i-c)e^{-(\theta_i-c)s}e^{-ct}\mathrm1_{\lbrace 0\lt t\lt s\rbrace}.
$$

Conditioning on all endpoints $S_i^{(c)}$ and all ordered first times gives a uniform distribution on the bijections satisfying $t_{\pi(i)}<S_i^{(c)}$. Indeed, the row factors are fixed, while the remaining factor is $e^{-c\sum_jt_j}$, independent of the assignment. Thus Guetz's exact deadline matching extends to every permitted common shift; $c=0$ is his construction.

The endpoint $c=\min_i\theta_i$ is valid if minimum-rate rows receive $X_i^{(c)}=\infty$. Their densities contribute the same factor $e^{-ct}$, so a direct mixed finite/infinite calculation gives the same conclusion. Alternatively, take the increasing limit in $c$.

Under the coupling $X_i^{(c)}=E_i'/(\theta_i-c)$ with independent unit exponentials $E_i'$, all deadlines increase with $c$. Eligibility therefore increases for specified heads in a **fixed revealed graph**. This does not establish monotonicity for an exposure whose graph itself depends on the deadline schedule, or for cycle sizes.

### A useful implementation with more clocks

For $0\le c<\theta_i$, run fresh arrivals of rate $\theta_i$ after $T_i$ and accept each arrival with probability $p_i=1-c/\theta_i$. The number of additional increments is geometric with parameter $p_i$, and their sum has law $\mathrm{Exp}(\theta_i-c)$. A geometrically randomized number of extra clocks therefore preserves exact uniformity and enlarges deadlines.

Condition on the final accepted endpoint, not the number of trials or rejected arrival times. Revealing those additional variables generally reintroduces weights. Minimum-rate rows never accept at the maximal shift and have infinite endpoints.

### Maximality within the common-reference class

Suppose a one-sided augmentation has joint law

$$
h(t)\mathrm1_{\lbrace 0\lt t\lt s\rbrace} dt \mu_i(ds),\qquad g_i(t)=\mu_i((t,\infty]),
$$

where $h$ is positive, locally integrable, and common to all rows. Its original marginal requires $h(t)g_i(t)=\theta_i e^{-\theta_i t}$. Each $g_i$ is decreasing, and

$$
\mathbb P(S_i>s\mid T_i=t)=e^{-\theta_i(s-t)}\frac{h(t)}{h(s)}\qquad(s>t).
$$

Put $c_* =\min_i\theta_i$. Monotonicity for a minimum-rate row forces $h(s)/h(t)\ge e^{-c_*(s-t)}$. Therefore

$$
\mathbb P(S_i>s\mid T_i=t)\le e^{-(\theta_i-c_*)(s-t)}.
$$

The maximal shifted construction attains this bound. It is stochastically optimal **within this stated augmentation class**, not among all conceivable auxiliary representations.

There is also an additive classification. If a positive twice differentiable auxiliary density $k_i$ satisfies $\theta_i e^{-\theta_i t}k_i(s-t)=a_i(s)h(t)$, the mixed derivative of the logarithm forces $(\log k_i)''=0$. Integrability makes $k_i$ exponential. A common $h$ then requires its rate to be $\theta_i-c$ for a common $c$.

### Local shifts and their limitation

After revealing memberships in deterministic time bins, choose a common $c_B$ in each bin, at most the minimum rate of its rows. Conditional on memberships and ordered times, the factor

$$
\prod_B e^{-c_B\sum_{i:T_i\in B}T_i}
$$

is fixed. Each bin therefore retains a uniform deadline matching. The choice of $c_B$ may depend on the conditioning data and already revealed assignments, but not on an unrevealed matching feature.

For a global shift the active-count gain is exactly

$$
\mathbb P(T_i\le t\lt S_i^{(c)})=\theta_i t e^{-\theta_it}\frac{e^{ct}-1}{ct}.
$$

Use the continuous value at $c=0$. For geometric rates normalized to $e^{-d(i-1)}$, the maximal global shift is $e^{-d(n-1)}$. At a bulk time $t≍ e^{d(j-1)}$, its product with $t$ is of order $e^{-d(n-j)}$. In the critical window $nd≍\sqrt n$, this gain is exponentially small away from the slow endpoint. Global deadline enlargement alone therefore does not resolve Guetz's critical averaging hypothesis.

## 2. What fixed additional clocks do

For an integer $m\ge2$, let $E_{i,1},⋯,E_{i,m}$ be independent $\mathrm{Exp}(\theta_i)$ increments, $T_i=E_{i,1}$, and $S_i=\sum_{r=1}^mE_{i,r}$. Then

$$
f_{T_i,S_i}(t,s)=\frac{\theta_i^m}{(m-2)!}e^{-\theta_i s}(s-t)^{m-2}\mathrm1_{\lbrace0\lt t\lt s\rbrace}.
$$

Thus $T_i/S_i$, conditional on $S_i$, is $\mathrm{Beta}(1,m-1)$, and conditioning on ordered original times gives matching weights

$$
\prod_i(S_i-t_{\pi(i)})^{m-2}\mathrm1_{\lbrace t_{\pi(i)}\lt S_i\rbrace}.
$$

For two labels, endpoints $(4,3)$ and ordered original times $(1,2)$ give identity weight $3^{m-2}$ and transposition weight $4^{m-2}$. The conditional two-cycle probability is $4^{m-2}/(3^{m-2}+4^{m-2})$: $1/2$ for two clocks, $4/7$ for three, and $16/25$ for four. Fully eligible heads no longer imply a fair switch.

### Enlarged quota representation

Conditional on arrival number $m$, the first $m-1$ arrivals of each label are uniform order statistics on its endpoint interval. Reveal all $n(m-1)$ intermediate times in one ordered list. Their label word is uniform subject to each label appearing $m-1$ times and every occurrence preceding that label's endpoint. Equivalently, distinguish $m-1$ clones per label and match them uniformly to allowed slots, then forget clone identities. At a descending-slot query the next label is chosen proportionally to its remaining eligible quota.

The original Luce order is obtained from first occurrences. That projection is nonlinear; an exchange of clones need not induce a fair cycle switch of the original permutation. Keeping the actual second arrivals, together with any later arrivals, simply recovers Guetz's original deadlines.

### Gamma races and brackets

For integers $1\le r<m$, the ratio of arrival times at indices $r$ and $m$ is conditionally $\mathrm{Beta}(r,m-r)$. In the assignment likelihood the common factor $t_j^{r-1}$ cancels across ordered slots; the remaining exponent is $m-r-1$. Consequently the **penultimate-arrival ranking** has an exact uniform deadline augmentation for every $m$.

The continuous-shape version is more useful. If $T_i\sim\mathrm{Gamma}(α,\theta_i)$ independently with common $α>0$, adding independent $\mathrm{Exp}(\theta_i)$ variables gives

$$
f_{T_i,S_i}(t,s)=\frac{\theta_i^{α+1}}{\Gamma(α)}t^{α-1}e^{-\theta_i s}\mathrm1_{\lbrace0\lt t\lt s\rbrace}.
$$

The product of powers of the ordered slots cancels, proving exact uniform deadline matching. Shifted rates $\theta_i-c$ work too, with common reference $t^{α-1}e^{-ct}$.

For a middle arrival, conditioning on its previous and next arrival makes it uniform between those endpoints. This gives uniform matching under two-sided interval restrictions. Such boards need not be Ferrers boards: the descending-slot sampler and its uniform candidate rule require a separate argument. These are representations of different rankings, not an enlargement of the original Luce theorem by itself.

### Common-reference families

If $T_i$ has density $h(t)e^{-\theta_i t}/Z(\theta_i)$ on $t>0$, adding an independent $\mathrm{Exp}(\theta_i)$ variable gives joint density $h(t)\theta_i e^{-\theta_i s}/Z(\theta_i)$ below the endpoint. Again the ordered-slot factors cancel.

More generally, if $f_i=h g_i$ with decreasing $g_i$, the Stieltjes construction in Section 1 gives uniform deadline matching. For decreasing original densities one may take $h=1$. These general identities locate exact exchangeability; they do not by themselves supply the exploration estimates needed for a limit theorem.

## 3. Quantitative PD universality for Gamma and exponential-tilt clocks

The following is an actual proof transfer from the pinned macroscopic paper, beyond the representation identities above.

**Theorem (derived transfer).** Let independent clocks have common-reference densities

$$
f_i(t)=\frac{h(t)e^{-\theta_i t}}{Z(\theta_i)},\qquad Z(x)=\int_0^\infty h(t)e^{-xt} dt.
$$

Assume $h\ge0$ is measurable and all required normalizers are finite and positive. Rank the clocks to obtain a permutation. For a band $[a,b]$ with $a\le b$, let $m$ be its number of parameters, $d=1-m/n$, and $p=Z(b)/Z(a)$. Then the ranked normalized cycle partition $L_n^↓$ satisfies

$$
W_1(\mathcal L(L_n^↓),\mathrm{PD}(1))\le\min\left\lbrace2,C\mathrm{inf}_{[a,b]}\left(d+\frac{1+\log n}{np^2}\right)\right\rbrace.
$$

Here $C$ is universal; bands with $0<Z(b)\le Z(a)<\infty$ are allowed. The distance uses $\ell^1$ cost. All arrangements of the parameters are covered.

### Proof transfer with all substitutions

For each source $i$ in the band, independently conditional on its clock, assign red or blue with probability $e^{-(b-\theta_i)T_i}/2$ for each colour. Leave the other sources uncoloured. A specified colour and its time have joint density $h(t)e^{-bt}/(2Z(\theta_i))$. Thus:

1. The union-mark probability of row $i$ is $p_i=Z(b)/Z(\theta_i)\ge p$.
2. Conditional on a colour source set, its times are independent with common density $h(t)e^{-bt}/Z(b)$.
3. The two colours are independent fair coins after exposing their union and its unlabelled ordered times.

Put $G=\sigma(I)$ for the targets of band sources. Give these vertices unit mass and other vertices zero mass. Delete red arrows. Let $N$ count red arrows, $M$ count both colours, $H$ be the $G$-mass of red-free cycles, $w_j$ the $G$-masses of the remaining paths, and $S_2=\sum_jw_j^2$. The following substitutions are exact:

| Quantity | Exponential proof | Common-reference version |
| --- | --- | --- |
| Minimum marking parameter | $u=a/b$ | $p=Z(b)/Z(a)$ |
| Expected marked count | $\sum_i\theta_i/b$ | $\sum_i Z(b)/Z(\theta_i)$ |
| Marked time law | $\mathrm{Exp}(b)$ | $h(t)e^{-bt}/Z(b)$ |
| Witness factor | $B(t)=e^{(b-a)t}$ | Same $B(t)$ |
| Marked mean of $B$ | $u^{-1}$ | $p^{-1}$ |
| Distinct-pair mean of $B_vB_w$ | $u^{-2}$ | $p^{-2}$ |

The last two entries follow by integrating against the marked density and by independence before ordering. They hold conditional on the marked source set, hence on $M$.

Conditional on the red reveal, the final matching is uniform and the path weights are determined. Every path starts at a red target, so $w_j\ge1$. The original witness argument now gives

$$
\mathbb EM=\sum_{i\in I}p_i,\qquad \mu:=\mathbb EN=\mathbb EM/2\ge mp/2,
$$

$$
\mathbb EH\le2/p,\qquad \mathbb ES_2\le m+4\mathbb EM/p^2,\qquad \mathbb P(N\lt \mu/2)\le e^{-\mu/8}.
$$

For completeness, given the clocks a band target is blue with probability at least $1/(2B)$. Under the union reveal, the induced permutation of marked targets is uniform; a specified target belongs to an all-blue marked cycle with probability at most $1/M$. Requiring two endpoints blue costs at most $4B_vB_w$; their intervening marked arc is all blue with probability at most $1/(2(M-1))$. Averaging the one-point and distinct-pair factors gives the two moment bounds. No memoryless-clock property is used here.

Apply the pinned weighted-prefix coupling on $N\ge\mu/2$, then restore inactive mass. For $m\ge n/2$ it gives

$$
W_1\le2e^{-\mu/8}+2d+\frac{2\mathbb EH}{n}+\frac{2(1+\log n)}{n\mu}\mathbb ES_2.
$$

Use $m/\mu\le2/p$ and $\mu\ge np/4$ to obtain the theorem. When $m<n/2$, the trivial distance bound two suffices. This checks every place where the original proof used an exponential density.

### Gamma consequences and count independence

For common-shape Gamma clocks, $h(t)=t^{α-1}$ and $Z(x)=\Gamma(α)x^{-α}$, so

$$
p=(a/b)^α.
$$

The theorem therefore gives the claimed bound with denominator $n(a/b)^{2α}$, with universal $C$. In particular, for fixed $α>0$, a maximum-normalized empirical rate law converging to a law with no atom at zero gives PD(1) under every deterministic arrangement. Retain a fixed lower cutoff, apply the band theorem, and then send the discarded fraction to zero. Physical size-biased convergence to GEM(1) follows from the pinned transfer lemma. General $h$ does not inherit this normalization corollary automatically: its overlap parameter is the actual ratio $Z(b)/Z(a)$.

There is also a count-preserving conclusion under the weaker conditions $d_n\to0$ and $np_n^2\to\infty$. The weights above are $G$-masses, not physical path lengths. Restoring inactive and red-free physical mass costs at most $2(d_n+H/n)$. Moreover $\mathbb ES_2/n^2=O(1/(np_n^2))$, and the conditional total count is exactly the number of previously closed cycles plus the cycle count of the uniform path permutation. The same-permutation weighted coupling in [count_partition_independence.md](count_partition_independence.md) applies. Any established total-count limit at a diverging normalization scale is then independent of the PD partition. This statement does not establish that count limit.

Two explicit consequences may guide numerical checks. For a power spectrum $\theta_i=i^γ$, with fixed $γ>0$ and common fixed shape $α>0$, cutoff optimization gives ranked Wasserstein error

$$
O_{α,γ}\left(\left(\frac{1+\log n}{n}\right)^{1/(1+2αγ)}\right).
$$

For a geometric spectrum $\theta_i=e^{\beta_n i/n}$, every arrangement has PD and GEM limits whenever $\beta_n\ge0$ and $\mathrm{limsup}\beta_n/\log n\le1/(2α)$. To prove the boundary case, discard the lowest fixed fraction $ε$ of rates. The remaining overlap is at least $e^{-α(1-ε)\beta_n}$ up to the harmless rounding of one label, and its squared reciprocal times $(1+\log n)/n$ tends to zero. Send $ε$ to zero afterwards. This is a sufficient logarithmic regime, not a claim about a sharp transition for Gamma races.

For fixed overlap $p>0$, the proof gives $O((1+\log n)/n)$ ranked error. The usual lattice obstruction still applies because all normalized cycle lengths are integer multiples of $1/n$. Thus this order is sharp for that comparable-overlap class. The constants of the finite theorem are uniform in the common shape, but allowing $α=α_n$ to vary requires verifying the resulting overlap condition; fixed-shape corollaries should not be applied unchanged.

The proof dependency is deliberately limited: exact marking, one-point and distinct-pair witness moments, uniform weighted completion, and mass restoration. It does not require Guetz's critical-window estimates or any claim that Gamma races have the Luce exponential-race law. Conversely, the theorem supplies no local cycle-length scale or critical two-point formula for Gamma races.

## 4. Ewens fibers and weighted short-cycle mass

Tilt the joint law by $q^{K(\sigma)}$, with $q>0$. Suppose a reveal leaves $r$ distinct marked paths, all their heads eligible for every remaining slot in one part. Condition additionally on all other free images. The remaining $r!$ completions are permutations of the marked paths. If $C$ counts the fixed closed cycles, the tilt is $q^{C+K(τ)}$. Consequently the induced permutation is exactly $\mathrm{Ewens}(q)$.

For a partition of the marks into blocks $D_1,⋯,D_k$, its conditional probability is

$$
\frac{q^k}{(q)_r}\prod_{j=1}^k(|D_j|-1)!,\qquad (q)_r=q(q+1)⋯(q+r-1).
$$

Two eligible marks therefore share a cycle with probability $1/(q+1)$. This includes Guetz's fair switch at $q=1$. The global tilt destroys the original independence of clocks; these exact conditional identities do not transfer un-tilted good-event probabilities automatically.

For deterministic nonnegative weights $a_1,⋯,a_m$, an $\mathrm{Ewens}(q)$ permutation of $[m]$, and $t\ge0$, one also has

$$
\mathbb E_q\sum_C a(C)\mathrm1_{\lbrace a(C)\le t\rbrace}\le\max(1,q)t.
$$

For $q\ge1$, the probability that a specified $j$-subset forms a cycle, divided by its uniform probability, equals $q\prod_{\ell=m-j}^{m-1}(\ell+1)/(\ell+q)\le q$. Guetz's weighted uniform short-mass bound then applies termwise.

For $0<q\le1$, construct an Ewens partition by independently choosing a uniform predecessor $V_i<i$ and keeping the parent edge with probability $(i-1)/(q+i-1)$. Couple parameters using the same uniforms and predecessors. Increasing $q$ deletes edges and refines blocks. Mass in blocks of mass at most $t$ increases under refinement, so its expectation for $q\le1$ is at most its uniform expectation, at most $t$.

### Sampled-partition transfer criterion

Sample $r$ distinct physical labels uniformly, and expose a residual graph whose entire remaining completion is a uniform permutation on its open paths. Suppose that, on an event measurable in this reveal and the sample, of probability at least $1-ε_{n,r}$, the sampled labels lie on distinct open paths. The induced cycle partition of the samples is then within total variation $ε_{n,r}$ of the cycle partition of a uniform permutation on $r$ labels. Apply sampling consistency to the conditional uniform path permutation: the probability of a specified block partition is $\prod_D(|D|-1)!/r!$, independently of which distinct paths were sampled. Average over the reveal and charge the complement. This formulation avoids revealing other free edges that might join sampled paths; for more general restricted boards, the required conditional completion law must itself be justified.

If $ε_{n,r}\to0$ for every fixed $r$, all sampled partitions converge to the Ewens(1) sampling law. Exchangeable paintbox identification gives the PD(1) limit for ranked masses. Since the identified limit has total mass one, this also removes dust and gives convergence in the $\ell^1$ topology. Sampling with replacement instead costs an additional collision probability at most $r(r-1)/(2n)$.

The same argument gives asymptotic independence from passive reveal-measurable observables whenever they have a limiting law. For a positive global cycle tilt, replace the uniform fiber by $\mathrm{Ewens}(q)$ and measure the failure probability under the tilted law. The necessary high-probability exposure hypothesis is a genuine model-specific estimate; the finite identity alone does not verify it. For growing $r$, both that failure probability and sample collisions must be quantified.

### Resolution at fixed full overlap

Use the full-band red reveal, with $C$ closed cycles, $H$ closed physical mass and $N$ open paths. Put $u_m(t)=(t)_m/m!$, including $u_0(t)=1$. The existing moment and Chernoff bounds give

$$
\mathbb E C\le\mathbb E H\le2/p,\qquad
\mathbb E S_2\le(1+4/p^2)n,\qquad
\mathbb P(N\lt np/4)\le e^{-np/16}.
$$

The exact conditional completion yields $G_n(t)=\mathbb E[t^C u_N(t)]$. For fixed $0<t\le1$, monotonicity of $u_m(t)$ and Jensen give $G_n(t)\ge t^{2/p}u_n(t)$, while the lower tail of $N$ gives the matching upper bound $G_n(t)\le C_{p,t}n^{t-1}$. No independence of $C,N$ is used.

The tilt on the reveal has density $q^C u_N(q)/G_n(q)$. For $0<q\le1$ this is bounded on $N\ge np/4$ and has total mass at most $C_{p,q}n^{1-q}e^{-np/16}$ on the complement. The event that a uniform sample hits closed mass or repeats an open path has original probability $O_p(r^2/n)$ and is reveal-measurable. Its tilted probability is therefore also $O_{p,q}(r^2/n)$. The exact Ewens completion now proves the growing-sample bound and the PD(0,q)/GEM(0,q) limits. Here $p=1/\kappa$ for exponential races and $p=\kappa^{-α}$ for fixed common Gamma shape $α$.

For comparison, applying Cauchy–Schwarz to the full density gives

$$
\mathbb E\left[\left(\frac{q^{K_n}}{G_n(q)}\right)^2\right]
=\frac{G_n(q^2)}{G_n(q)^2}\le C_{p,q}n^{(q-1)^2},\qquad
d_{\mathrm{TV}}\le C_{p,q}r n^{-q(2-q)/2}.
$$

This verifies the initially proposed rate. Integrating the completion first improves it to $C_{p,q}r^2/n$, allowing $r=o(\sqrt n)$ for every fixed $0<q\le1$. The full-density argument remains useful above one: the mod-Poisson manuscript's independent `cor:real-growth` supplies the same normalizer bounds for $1\le t\le s_\kappa=(1+1/(4\kappa))^{1/(4\kappa+1)}$. Its new `cor:tilted-pd-above-one` therefore applies for $1<q\le\sqrt{s_\kappa}$ with the Cauchy–Schwarz rate. The macroscopic proof does not import that companion result.

The expected mass missed by $r$ iid physical samples tends to $q/(q+r)$. This controls ranked tails and physical size-biased tails and gives convergence in $\ell^1$. It is distinct from the mean GEM residual after $r$ distinct cycles, which is $(q/(q+1))^r$.

Reviewing Pagano's [Cohen–Lenstra second-moment argument](https://github.com/google-deepmind/superhuman/blob/main/cohen_lenstra/second_moment_3_torsion.pdf) prompted the question about the mass of a weighted exceptional set. The proof above uses the existing Luce/common-base interfaces and elementary change of measure; Pagano's class-group theorem is not an input. This attribution supplements Guetz's earlier stimulus for the augmentation investigation.

## 5. Work items and acceptance criteria

- **Local shifted exploration.** Specify the reveal and bin-dependent shifts before using conditional uniformity. Acceptance: every choice is measurable in the reveal, all conditional board laws are proved, and a quantitative improvement survives the competing increase in candidate denominators.
- **Gamma manuscript extraction — completed in the companion.** The [Gamma/common-base manuscript](../papers/gamma-common-base-cycles/gamma-common-base-cycles.tex) supplies the full band theorem and proof, retains arbitrary arrangements and exceptional bands in the un-tilted result, and distinguishes Gamma scale invariance from general $h$. Its [scoped proof and literature audit](../audits/gamma-common-base-cycles.md) records the interface checks; independent human review remains outstanding. The later fixed-full-overlap cycle-tilt corollary has its own [proof audit](../audits/cycle-tilted-pd.md).
- **Critical Gamma window.** Determine whether a phase scale analogous to Guetz's is valid for fixed shape. Acceptance: prove new supply and closure estimates; neither the deadline identity nor the finite-band theorem establishes that phase diagram.
- **Quota exploration.** Use the enlarged uniform word to study original first-occurrence ranks. Acceptance: prove the projection identity for the desired statistic and audit any exchange after projection. Clone uniformity alone is insufficient.
- **Growing Ewens parameter.** Establish quantitative marked-path supply and normalization under a global $q_n^{K}$ tilt. Acceptance: control the changed clock law, errors uniformly in $q_n$, and the resulting residual mass. The fixed-fiber formulas are exact for each $q_n$ but do not prove a growing-parameter limit.
- **Critical averaging.** Guetz's explicit critical two-point formula remains conditional. Acceptance: prove the marked-path averaging or residual-vanishing statement itself; additional clocks, numerical agreement, or an exact eligible-head switch do not discharge it.
