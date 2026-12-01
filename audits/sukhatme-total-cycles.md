# Total cycles of a Sukhatme permutation

The manuscript addresses the total number of cycles for rates $n,n-1,...,1$. The main statement is convergence in total variation to a Poisson law with parameter $c\log n$, where $c$ is specified by a convergent convolution series. It includes a lattice local central limit law and leading mean and variance. The total count for the exactly specified power rates has the same distributional conclusions with a power-dependent coefficient. The general endpoint-regular corollary establishes a first-order law.

## Proof checks

| Part | Point checked |
| --- | --- |
| Common-rate marking | For a mark of rate $h$, its joint subdensity is a constant times $i e^{-hx}$ on eligible ordinary terminal labels. Conditioning on the unlabeled ordered marked clocks leaves a uniform assignment. Contracting the fixed paths gives a uniform permutation conditional on the environment. |
| Long cycles | The edge into a cycle's maximum has a uniformly positive chance of detection on a good clock event. A positive proportion of the contracted paths in a small shell visit forbidden labels. The uniform deletion calculation bounds the total number of original vertices on safe cycles. Two disjoint colors give the corresponding bound in the bulk. |
| Mean-square trimming | Counting ordered pairs on distinct safe cycles controls both cycles of long physical length and cycles entering the lowest labels from a higher shell. The discarded count has norm smaller than the square root of the logarithm. Short cycles meeting a red mark contract into short cycles of a uniform permutation. |
| Consecutive rank demands | After deleting specified sources, consecutive ranks can require several exponential clocks in the same background gap. The ordered simplex contributes a factorial denominator. The normalized gaps have independent exponential laws conditional on the sequence of background labels. This gives the joint estimate even when the number of demands is of order $(\log n)^2$. |
| Summation and centering | Conjugation by a fractional power gives row norm strictly below one. Repeated vertices cost a summable inverse-square error. The translation loss at both ends of the logarithmic interval is summable over all lengths. The polynomial cutoff in the first two moments gives the sharper deterministic centering error. |
| Full law | The contracted count can be coupled to an independent uniform-permutation count with deterministic size. Conditional Fourier decay of that component makes the lattice inversion uniform. The local theorem and tightness give the total-variation statement. |
| Generality | For fixed powers the deterministic time at terminal rank $b$ is proportional to the corresponding inverse power of $b$. Strict log convexity of the gamma function gives the tilted contraction. General endpoint-regular rates use the fixed-length moments from the endpoint short-cycle paper only for the law of large numbers. |

The new proof and draft were produced with OpenAI Codex. Independent AI-assisted readings checked the contraction, shell bounds, marked insertion, moment summation, smoothing and fixed-power extension. The comparisons are mathematical proof checks, numerical consistency checks and manuscript validation. Human or formal verification of the complete new proof has not been recorded.

## Finite checks

The [verification program](../scripts/review/check_sukhatme_total.py) enumerates uniform permutations through eight labels and checks the contracted-path factorial identity. It compares all 1,600 selected edge assignments in the small exponential race with independent ordered-simplex integrations, including consecutive ranks. Fourier quadrature on three tilt lines and positive real-space convolution independently give the same coefficient, 1.6408032948326, to the displayed numerical precision. These numerical digits supplement the exact series definition.

## Earlier results and scope

Chatterjee, Diaconis and Kim ask about the number of cycles on p. 140. Borga, Chatterjee and Diaconis discuss total and joint cycle counts in §5.2. Sellke and Wang prove Gaussian limits for fixed collections of lengths in sampled power profiles, including the ordinary Sukhatme case; their joint-insertion method and convolution coefficients are credited. The earlier endpoint paper treats fixed lengths on moving windows. The additional step here is summation through a growing set of lengths and control of the remaining cycles. The unmarked clock component and the uniformly comparable-rate count laws also have distinct earlier sources. [Chatterjee–Diaconis–Kim](https://doi.org/10.1016/j.jalgebra.2023.08.009) · [Borga–Chatterjee–Diaconis](https://arxiv.org/html/2509.07729v3#S5.SS2) · [Sellke–Wang](https://github.com/jamiewang713/Lean_Luce/blob/385ad1efa1f49293f2689ecb22fb33e3e749ca47/fixed_points_sampled_profile.tex) · [Endpoint cycles](https://hexagonmath.org/abs/2612.00083v1) · [Uniform component](https://hexagonmath.org/abs/2612.00053v1) · [Comparable-rate counts](https://hexagonmath.org/abs/2612.00054v1).

After this count manuscript was completed, a [separate manuscript on permutation order](../output/pdf/sukhatme-order.pdf) established its distribution for ordinary Sukhatme rates. The present theorem also leaves quantitative rates for the total-variation approximation open.
