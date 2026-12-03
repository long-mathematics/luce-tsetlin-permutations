# Count-preserving uniform paths and independence of total count from macroscopic cycles

## Status, provenance, and intended use

Research note prepared on 2026-12-02. This is a derived result with a complete proposed proof, pending independent mathematical review and integration. It is not a published theorem, a change to a manuscript, or a promotion of a repository theorem-status entry.

The source audit is pinned to repository commit `2f4eb0266ac35bd1db23cde6621ef305ca30cbca`. The argument combines an exact representation already present in the current manuscripts with two elementary uniform-permutation lemmas. The count-preserving comparison in Lemma 2 below is the additional bridge. The investigation was prompted by Adam Guetz's common-clock extension, but the theorem in this note does not require his temperature-path estimates or any claim that they have been fully verified.

The main consequence is that the existing ordinary and fixed-power Sukhatme total-count Gaussian limits are independent of the full limiting Poisson–Dirichlet cycle partition. More generally, the argument transfers any existing divergent-scale total-count limit under a broad rate-band condition. It does not establish a new marginal total-count law.

### Exact source interfaces

| Current source | Exact interface used | Limitation to preserve |
| --- | --- | --- |
| [Macroscopic PD source](https://github.com/long-mathematics/luce-tsetlin-permutations/blob/2f4eb0266ac35bd1db23cde6621ef305ca30cbca/papers/macroscopic-pd/spectral-poisson-dirichlet-luce.tex) | `lem:colour-moments`, “Colour bounds for active mass”: exact conditional uniform path permutation, positive active path masses, mass and second-moment bounds | Active masses disregard exceptional vertices; the underlying permutation and its total count are unchanged |
| Same source | `lem:prefix-rounding` at unit weights: expected ranked distance to PD at most the harmonic number divided by the number of paths | Used only for a marginal expectation; a fresh coupling cannot replace the original path permutation in a joint count argument |
| Same source | `thm:main-spectral`, `cor:subsequential-spectral`, and the direct marking proof | Establish the current qualitative macroscopic hypothesis; the present band condition covers it |
| [Sukhatme total-count source](https://github.com/long-mathematics/luce-tsetlin-permutations/blob/2f4eb0266ac35bd1db23cde6621ef305ca30cbca/papers/sukhatme-total-cycles/sukhatme-total-cycles.tex) | Section 2, “A conditional uniform permutation”: exact total count equals intact-cycle count plus the count of the same uniform permutation of physical paths | Every original intact cycle is counted, including cycles with no active vertices |
| Same source | `thm:main` and `thm:powers`: ordinary and fixed-power total-count limits | These supply the marginal limit; the present note supplies joint independence |
| Same source | `eq:independent-core` and its following paragraph | Its later independent Bernoulli construction is explicitly only a coupling of counts and must not be used to couple physical partitions |
| [Independence and peeling source](https://github.com/long-mathematics/luce-tsetlin-permutations/blob/2f4eb0266ac35bd1db23cde6621ef305ca30cbca/papers/independence-peeling/luce_independence_peeling.tex) | “Scope and further questions” distinguishes positive-profile independence from singular endpoint questions | The present result addresses total-count fluctuations versus PD, not every singular microscopic or tilted joint statement |

## Notation

A mass partition is a nonincreasing nonnegative sequence with total mass one, with the usual sequence norm denoted by $\lVert x\rVert_1$. Write $\mathcal S$ for this space. Sorting a sequence is denoted by a superscript $↓$. Sorting contracts the distance in this norm.

Let $τ_m$ be a uniform permutation of $m$ labels. Write $K_m$ for its number of cycles and $P_m$ for its ranked cycle lengths divided by $m$. Define the harmonic numbers by

$$
h_m=\sum_{j=1}^m\frac1j,\qquad h_0=0.
$$

For $m=0$, set $K_0=0$ and assign $P_0$ any fixed deterministic mass partition. This convention is used only on events where the marked path list is empty.

All test functions below are real functions on $\mathcal S$ satisfying $|F|\le1$ and Lipschitz constant at most one. This class is sufficient to identify the limiting law jointly with real characteristic functions.

## Lemma 1: uniform finite-size count–partition decorrelation

For every integer $m\ge0$, every integer $r\ge1$, and every complex $z$ with $|z|=1$,

$$
\left|\mathbb E[z^{K_m}F(P_m)]-\mathbb E[z^{K_m}]\mathbb E[F(P_m)]\right|
\le 2r|z-1|+2^{1-r}.
$$

### Proof

The case $m=0$ is immediate. Suppose $m\ge1$. Reveal cycles successively by choosing a uniformly random remaining label and revealing its entire cycle. Stop after $r$ cycles or on exhaustion. Let $q\le r$ be the number revealed and let $R$ be the number of remaining labels. Conditional on this reveal, the residual permutation is uniform on its remaining labels.

The count generating function of a uniform permutation is

$$
\phi_m(z)=\mathbb E[z^{K_m}]=\prod_{j=1}^m\left(1+\frac{z-1}{j}\right),\qquad \phi_0(z)=1.
$$

The usual Bernoulli construction of uniform cycle counts couples the counts at deterministic sizes $a\le b$ by independent indicators of means $1/j$. Since $|z^v-z^w|\le|z-1||v-w|$ for nonnegative integers $v,w$,

$$
|\phi_a(z)-\phi_b(z)|\le|z-1|(h_b-h_a).
$$

Conditional on the cycle reveal, the full count generating function is $z^q\phi_R(z)$. Also,

$$
h_m=\mathbb E[q+h_R],\qquad \mathbb E[h_m-h_R]=\mathbb E q\le r.
$$

These identities follow by conditioning the total count, whose mean is $h_m$. Therefore

$$
|z^q\phi_R(z)-\phi_m(z)|\le |z-1|(q+h_m-h_R).
$$

For every reveal-measurable random variable $A$ with $|A|\le1$, this gives

$$
\left|\mathbb E[z^{K_m}A]-\phi_m(z)\mathbb E A\right|\le2r|z-1|.
$$

Extend $F$ to nonincreasing subprobability sequences with the same bound and Lipschitz constant. The real McShane extension followed by clipping to $[-1,1]$ does this. Apply the preceding inequality to the extension evaluated at the sorted list of the revealed cycle lengths divided by $m$, with zeros appended.

For a uniform permutation on $k\ge1$ labels, the cycle of a uniformly chosen label has length uniform on $1,⋯,k$. Its expected residual size is $(k-1)/2$. Thus the expected residual mass after $r$ reveals is at most $2^{-r}$. The full partition and its truncated list differ in sequence norm by $R/m$. Replacing the truncated test by $F(P_m)$ in the mixed expectation and in the product of expectations costs at most $2\mathbb E[R/m]\le2^{1-r}$. This proves the lemma.

### Why the uniformity matters

No relation between $r$ and $m$ is required. The bound can be applied after conditioning on a random path count, even when the intact-cycle count is complicated or has no known conditional limit.

## Lemma 2: changing path weights on the same permutation

Fix $M\ge1$ and nonnegative weights $w_1,⋯,w_M$ with total $W>0$. For the same uniform permutation $τ_M$, define

$$
Q=\left(\frac{\sum_{i\in C}w_i}{W}: C\text{ is a cycle of }τ_M\right)^{↓},\qquad
P=\left(\frac{|C|}{M}: C\text{ is a cycle of }τ_M\right)^{↓}.
$$

Then

$$
\mathbb E\lVert Q-P\rVert_1
\le2\sqrt{\sum_{i=1}^M\left(\frac{w_i}{W}-\frac1M\right)^2}
\le2\sqrt{\frac{\sum_{i=1}^Mw_i^2}{W^2}}.
$$

The number of cycles is exactly preserved in this comparison: both partitions are functions of the same cycle sets.

### Proof

The case $M=1$ is immediate. For $M\ge2$, put

$$
b_i=\frac{w_i}{W}-\frac1M,\qquad S=\sum_{i=1}^Mb_i^2.
$$

Then $\sum_i b_i=0$. If $B$ is a uniformly sampled subset of $k$ labels, sampling without replacement gives

$$
\mathbb E\left(\sum_{i\in B}b_i\right)^2=\frac{k(M-k)}{M(M-1)}S.
$$

A specified subset of size $k$ is one cycle with probability $(k-1)!(M-k)!/M!$. Consequently the expected number of cycles of size $k$ is $1/k$, and their sets are uniformly distributed over subsets of that size. Before sorting, pair each weighted cycle with its own unweighted cycle. Cauchy–Schwarz and sorting contraction give

$$
\mathbb E\lVert Q-P\rVert_1
\le\sum_{k=1}^M\frac1k\sqrt{\frac{k(M-k)}{M(M-1)}S}
\le\sqrt{\frac SM}\sum_{k=1}^{M-1}\frac1{\sqrt k}
\le2\sqrt S.
$$

Finally, $S=\sum_iw_i^2/W^2-1/M$. This proves both inequalities.

## The exact Luce representation used here

Consider a Luce permutation on $n$ labels with arbitrary positive rates $\lambda_1,⋯,\lambda_n$. The arrangement of the rates among labels is unrestricted. Fix a band $[a,b]$, with $0<a\le b$, and set

$$
I=\lbrace i:a\le\lambda_i\le b\rbrace,\qquad m=|I|,\qquad u=a/b,\qquad d=1-m/n.
$$

Let $T_i$ be the exponential clock of label $i$ and let $\sigma$ be the label-to-rank permutation. Give active mass one to each vertex in $G=\sigma(I)$ and active mass zero to every other vertex. For each eligible label, independently conditional on all clocks, color its outgoing edge red or blue, each with probability

$$
\frac12\mathrm{exp}(-(b-\lambda_i)T_i).
$$

All other edges are uncolored. Let $M$ be the number of colored edges and $N$ the number of red edges. Reveal the red source labels, the labeled clocks outside that set, and the ordered but unlabeled red clock values. Denote this information by $\mathcal G$.

The marked subdensity for a specified color is $(\lambda_i/2)\mathrm{exp}(-bt)$. Thus, given the red set, its clocks are identically distributed exponential clocks of rate $b$, independently of the other clocks. Their assignment to the red target ranks is uniform after the ordered values have been revealed.

Deleting the red edges leaves intact cycles and exactly $N$ directed paths, allowing single-vertex paths. All nonred edges and all path vertex sets are fixed by $\mathcal G$. Restoring the red edges closes these paths by a conditionally uniform permutation $τ_N$. If $D$ is the number of intact original cycles, then the exact identity is

$$
K_n=D+K(τ_N).
$$

Here $D$ counts every intact original cycle, including cycles containing no active vertices. There is no deletion or replacement of exceptional labels in this identity.

The active target set $G$ is also fixed by $\mathcal G$: it is the union of the red targets and the known targets of the nonred sources in $I$. Each path starts at a red target, so every path has positive active mass. Write $w_j$ for these active path masses, $H$ for the active mass of the intact cycles, and

$$
W=\sum_{j=1}^Nw_j=m-H,\qquad S_2=\sum_{j=1}^Nw_j^2.
$$

The current `lem:colour-moments` proves

$$
\mathbb E M=\sum_{i\in I}\lambda_i/b,\qquad \mathbb E N=\frac12\mathbb E M,\qquad \mathbb E H\le2/u,
$$

$$
\mathbb E S_2\le m+4\mathbb E M/u^2\le5m/u^2,\qquad
\mathbb P(N<\mathbb E M/4)\le\mathrm{exp}(-\mathbb E M/16).
$$

In particular, $\mathbb E M\ge mu$.

### Passing from physical mass to the same unweighted path partition

Let $P_n$ now denote the ranked physical cycle lengths of the original Luce permutation divided by $n$. Let $Q$ be the ranked active masses of cycles meeting red, normalized by $W$. When $W=0$, set $Q=P_0$.

Deleting inactive mass and the active mass of intact cycles retains total mass $W/n$. Renormalizing the retained mass and sorting costs at most twice the mass removed. Hence, including the case $W=0$,

$$
\lVert P_n-Q\rVert_1\le2(d+H/n).
$$

Let $P_N$ be the unweighted normalized partition of the same $τ_N$, with the earlier convention for $N=0$. On $W\ge m/2$, Lemma 2 gives conditional expected error at most $4\sqrt{S_2}/m$. On the complement, the distance is at most two and Markov's inequality gives

$$
\mathbb P(W<m/2)=\mathbb P(H>m/2)\le4/(mu).
$$

Therefore, for $m>0$,

$$
\mathbb E\lVert P_n-P_N\rVert_1
\le2d+\frac4{nu}+\frac{4\sqrt5}{u\sqrt m}+\frac8{mu}.
$$

For $d\le1/2$, a universal constant $C$ bounds the right-hand side by

$$
C\left(d+\frac1{u\sqrt n}\right).
$$

This is the required joint comparison. The original total count still equals $D+K(τ_N)$ throughout.

## Theorem: any divergent-scale total-count limit is independent of PD

For each $n$, suppose a Luce rate array has a band $[a_n,b_n]$ such that the fraction $d_n$ of labels outside the band and its ratio $u_n=a_n/b_n$ satisfy

$$
d_n\longrightarrow0,\qquad nu_n^2\longrightarrow\infty.
$$

Let $α_n$ be deterministic real centers and let $s_n>0$ satisfy $s_n\longrightarrow\infty$. Suppose the total cycle count has a limiting law

$$
\frac{K_n-α_n}{s_n}\Rightarrow Z.
$$

Then, in the product of the real line and the mass-partition space with its sequence norm,

$$
\left(\frac{K_n-α_n}{s_n},P_n\right)\Rightarrow(Z,P),\qquad P\sim\mathrm{PD}(1),
$$

where $Z$ and $P$ are independent.

### Proof

Use the preceding red construction for each band. Its same-permutation comparison tends to zero in expectation. Also $mu\longrightarrow\infty$, because eventually $m\ge n/2$, $0<u\le1$, and $nu^2\longrightarrow\infty$. The lower-tail estimate therefore gives $N\longrightarrow\infty$ in probability.

Fix $t$ and put $z_n=\mathrm{exp}(it/s_n)$. Conditional on $\mathcal G$, the path permutation is uniform and

$$
\mathrm{exp}\left(it\frac{K_n-α_n}{s_n}\right)
=\mathrm{exp}\left(it\frac{D-α_n}{s_n}\right)z_n^{K(τ_N)}.
$$

The first factor is measurable with respect to $\mathcal G$ and has modulus one. Lemma 1 therefore applies conditionally, uniformly in the random value of $N$ and the values of all path masses.

Set $f_j=\mathbb E F(P_j)$ and $c_F=\mathbb E F(P)$ for $P\sim\mathrm{PD}(1)$. The classical uniform-permutation convergence gives $f_j\longrightarrow c_F$. Since $N\longrightarrow\infty$ in probability and $|f_j-c_F|\le2$,

$$
\mathbb E|f_N-c_F|\longrightarrow0.
$$

Combining this fact with the same-permutation comparison and Lemma 1, for each fixed $r$,

$$
\mathrm{limsup}_{n\to\infty}\left|
\mathbb E\left[\mathrm{exp}\left(it\frac{K_n-α_n}{s_n}\right)F(P_n)\right]
-\mathbb E\left[\mathrm{exp}\left(it\frac{K_n-α_n}{s_n}\right)\right]c_F
\right|\le2^{1-r}.
$$

Send $r$ to infinity. The same comparison proves the marginal convergence of $P_n$ to PD, so the two marginal laws are tight. Every joint subsequential limit has the displayed factorization for every real $t$ and every bounded Lipschitz $F$, which identifies the independent product law.

No conditional limit theorem for $D$ has been used. Its fluctuations may be as large as, or larger than, those of the uniform path count.

## Finite factorization estimate

The proof also provides a finite estimate useful for future quantitative work. There is a universal constant $C$ such that, whenever $n\ge2$ and $d\le1/2$, for every real $t,α$, every $s>0$, every integer $r\ge1$, and every test $F$ as above,

$$
\left|
\mathbb E\left[\mathrm{exp}\left(it\frac{K_n-α}{s}\right)F(P_n)\right]
-\mathbb E\left[\mathrm{exp}\left(it\frac{K_n-α}{s}\right)\right]\mathbb E F(P)
\right|
\le C\left(d+\frac1{u\sqrt n}\right)+2r|\mathrm{exp}(it/s)-1|+2^{1-r},
$$

where $P\sim\mathrm{PD}(1)$.

To verify the remaining marginal term quantitatively, use `lem:prefix-rounding` with unit weights:

$$
|f_j-c_F|\le h_j/j\qquad(j\ge1).
$$

On $N\ge\mathbb E M/4$, this is at most $4(1+\log n)/(mu)$. The complement contributes at most $2\mathrm{exp}(-mu/16)$. Both terms are bounded by a universal constant times $1/(u\sqrt n)$ when $m\ge n/2$. This proves the estimate.

For $s\ge2$, choosing $r$ of order $\log s$ makes the final two terms of order $(1+|t|)\log(s)/s$. This is a factorization error, not a quantitative bound for convergence of the marginal normalized count to its limiting distribution.

## Corollary: ordinary and fixed-power Sukhatme counts

Fix $γ>0$ and give label $i$ rate $(n+1-i)^γ$. The current `thm:powers` defines

$$
d_γ=\Gamma(1+1/γ),\qquad p_γ(x)=γd_γ^γ\mathrm{exp}(γx)\mathrm{exp}(-d_γ^γ\mathrm{exp}(γx)),
$$

$$
B_γ=\sum_{j\ge1}\frac{p_γ^{*j}(0)}j,\qquad c_γ=1+B_γ.
$$

Here $p_γ^{*j}$ is the $j$-fold convolution. That theorem supplies the marginal standard normal limit after centering at $c_γ\log n$ and scaling by $\sqrt{c_γ\log n}$.

Choose a terminal-coordinate band above a fraction $δ_n=n^{-ε}$, where $ε>0$ and $2γε<1$. Its rate ratio is $u_n=δ_n^γ$, its omitted fraction is at most $δ_n$, and $nu_n^2\longrightarrow\infty$. The theorem therefore gives

$$
\left(\frac{K_n-c_γ\log n}{\sqrt{c_γ\log n}},P_n\right)\Rightarrow(Z,P),
$$

where $Z$ is standard normal, $P\sim\mathrm{PD}(1)$, and they are independent. Ordinary Sukhatme is the case $γ=1$, with the existing source coefficient $c_1=1.6408032948⋯$.

This is the principal concrete addition supplied by this note. It uses the current marginal count theorem without changing its proof or asserting a new count coefficient.

## Relation to the current qualitative macroscopic hypothesis

Suppose the empirical laws of the maximum-normalized rates converge weakly to a law with no atom at zero, as in `thm:main-spectral`. Take $b_n$ to be the maximum rate and $a_n=b_n n^{-1/4}$. Then $u_n=n^{-1/4}$ and $nu_n^2=\sqrt n$.

The fraction of normalized rates below $n^{-1/4}$ tends to zero: first bound it by the fraction below a fixed small continuity threshold, use weak convergence, and then send that threshold to zero. Thus the present theorem covers the entire qualitative hypothesis whenever a divergent-scale total-count limit is available. The same subsequence argument covers `cor:subsequential-spectral`.

The band formulation can also ignore a vanishing fraction of exceptionally large rates, so it is not restricted to normalization by the absolute maximum.

## Observable vectors and limits of the transfer

### Reveal-measurable additional observables

Let $Y_n$ be a fixed-dimensional vector measurable with respect to the same red reveal. The proof is unchanged after multiplying by $\mathrm{exp}(iv·Y_n)$, because this additional factor is reveal measurable and has modulus one. Consequently, if

$$
\left(\frac{K_n-α_n}{s_n},Y_n\right)\Rightarrow(Z,Y),
$$

then the joint limit with $P_n$ is $(Z,Y,P)$, with $P$ independent of the entire pair $(Z,Y)$. The same assertion holds if $Y_n$ can be approximated in probability by a reveal-measurable vector. A pre-existing joint marginal limit is required; separate scalar limits are insufficient.

### Fixed short-cycle vectors at divergent scales

Let $C_j$ be the number of physical cycles of length $j$ and let $D_j$ count such cycles avoiding red. The latter are reveal measurable. For fixed $R$,

$$
0\le\sum_{j=1}^R(C_j-D_j)
\le J_R(τ_N).
$$

Here $J_R(τ_N)$ counts path cycles of cardinality at most $R$. Its conditional mean is at most $h_R$, uniformly in $N$. This is the same domination used in the source's `prop:trim`: contracting a cycle cannot increase its length. Therefore a fixed short-cycle vector divided by divergent scales is asymptotically reveal measurable.

This observation transfers an established joint Gaussian law of total and fixed short-cycle counts to independence from PD. It does not by itself prove that joint Gaussian law. It also does not handle unscaled Poisson short-cycle counts, because an error of bounded mean need not vanish without divergent normalization.

### What is not concluded

- No new marginal total-count limit is obtained for general slowly varying singular endpoint families.
- No fixed real or complex cycle tilt is handled. The proof uses phases of modulus one approaching one; it supplies no tilted integrability estimate.
- No growing-dimensional microscopic vector, growing deletion history, or moving-window joint law is asserted.
- No joint process result along a shared-clock temperature path is asserted. A one-permutation factorization does not imply independence for an entire family of coupled permutations.
- No order or LIS conclusion follows directly. Those observables need their own comparison with the same marked-path construction.
- The fixed positive-profile Poisson-vector/PD independence theorem already in `independence-peeling` is a separate established result. This note must not be described as proving it for the first time.

## Concrete tasks for the next agent

### 1. Independently review the theorem before integration

Check both uniform-permutation lemmas, the conditioning sigma field, the case of an empty path list, the deletion-and-renormalization bound, and the two limits in the characteristic-function argument. Check that the current source still matches the pinned interfaces before integrating anything.

Acceptance criteria: every bound in the theorem and the finite factorization estimate is verified from the stated assumptions; all comparisons use the same $τ_N$; no count-only Bernoulli replacement is used for partitions; and an independent review records either approval or a precise correction. A numerical experiment alone is not a proof check.

### 2. Choose an integration location and update scope narrowly

After independent review, decide whether the abstract theorem belongs beside the color-moment lemma in the macroscopic paper or in the independence paper, with a Sukhatme corollary pointing to the total-count manuscript. Preserve the separation between the abstract transfer theorem and the existing marginal count results.

Acceptance criteria: the new statement specifies topology, rate-band hypotheses, divergent scale, and exact marginal-limit assumption; the singular scope discussion is narrowed only for the result actually proved; unrelated growing-window and tilted questions remain open; and publication metadata is unchanged unless separately authorized.

### 3. Establish the joint total/short-count marginal Gaussian law

The current total-count proof offers a concrete route. In the growing-window statistic of `prop:core`, partition cycles into finitely many fixed-length classes and their complement. Adapt the prescribed-loop and intersection estimates behind `eq:core-factorials` to mixed factorial moments. Use `prop:trim` and the fixed-length red-hit domination to pass back to the original counts.

Acceptance criteria: prove mixed factorial-moment errors strong enough for centered moments, rather than only leading factorial moments; obtain centering errors smaller than $\sqrt{\log n}$; prove joint convergence with the uniform path count; and check the fixed-power modification. Only then invoke the vector transfer above.

The expected covariance pattern, to be verified, is variance $c_γ$ for the total count divided by $\sqrt{\log n}$, variance $p_γ^{*j}(0)/j$ for the corresponding fixed-length count, zero covariance between distinct fixed lengths, and covariance $p_γ^{*j}(0)/j$ between total count and length $j$. This is a research target, not a theorem asserted in this note.

### 4. Assess the existing joint count/order Gaussian law

The [current order source](https://github.com/long-mathematics/luce-tsetlin-permutations/blob/2f4eb0266ac35bd1db23cde6621ef305ca30cbca/papers/sukhatme-order/sukhatme-order.tex) already has `thm:joint` and a mean-square comparison `eq:coupling` to the log product of the same uniform path permutation. A natural further result is independence of that existing Gaussian pair from PD.

Acceptance criteria: prove the uniform count/log-product pair is jointly independent of its macroscopic partition at the stated scales; ensure the physical-partition comparison and the order comparison use a compatible single marking construction; and control every normalization and exceptional event. Do not infer this from separate count/PD and order/PD statements.

### 5. Keep the common-clock program separate

If using additional exponential clocks or Guetz's eligible-head symmetries to study several temperatures, formulate the joint conditional object explicitly. Identify whether a single uniform residual permutation, several dependent residual permutations, or only local matching fibers are available.

Acceptance criteria: a multi-temperature claim must have a joint conditional law and a verified simultaneous error estimate. Reapplying the present theorem independently at each temperature is not enough.
