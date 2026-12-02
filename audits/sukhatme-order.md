# The order of a Sukhatme permutation

Theorem 1.1 supplies a distributional answer to the permutation-order question on p. 140 of Chatterjee, Diaconis and Kim for the ordinary weights. The order is the least common multiple of the original cycle lengths. Its logarithm has the classical Erdős–Turán center and leading variance. The centered process truncated at original lengths converges to Brownian motion at cubed time. Both statements hold for deterministic monotone terminal rates satisfying the stated two-sided power bounds. For fixed power rates the last theorem also gives the joint Gaussian limit with the total cycle count. [Manuscript](../output/pdf/sukhatme-order.pdf) · [Original question](https://doi.org/10.1016/j.jalgebra.2023.08.009)

## Proof checks

| Step | What the check establishes |
| --- | --- |
| Marked paths | Their number is linear with exponentially high probability. Conditional on the marked labels, the other labeled clocks and the ordered marked clocks, the paths have fixed positive integer lengths and a uniform permutation closes them into cycles. |
| Physical lengths | Counting ordered cycles and choosing the first weight of a random prefix and the last weight of a disjoint suffix bounds the expected number of cycles of a given mass and the expected number of ordered distinct pairs with prescribed masses. The argument includes equal masses and blocks exhausting all paths. |
| Common prime powers | The two mass bounds control both the low prime powers in the product-to-LCM discrepancy and the probability that a high prime power occurs in two different cycles. A fourth-moment bound on the number of uniform cycles controls the latter event in mean square. Only the average path length needs a bound. |
| Red-free cycles | The two-sided power comparison supplies the shell and bulk estimates of the total-cycle paper before any fixed-length limit is used. Integration of the long-cycle count bounds controls the additional log order. |
| Functional limit | The maximum stretch of a cycle and the maximum uniform cycle count in a short logarithmic interval control the difference between truncation by physical length and by path count. The comparison is uniform through the saturation point of the smaller contracted permutation. |
| Joint count and order | Conditioning makes the uniform count and its log product jointly Gaussian in the limit, independently of the residual. The fixed-power total-count theorem identifies the extra Gaussian variance. Second moments give convergence of the actual covariance. |

The new proof and draft were generated with OpenAI Codex. Independent AI-assisted readings checked the prefix and suffix identities, the arithmetic discrepancy, the shell bounds, the functional comparison and the covariance. A complete independent human proof review is outstanding.

## Finite verification and overlap

The [finite program](../scripts/review/check_sukhatme_order.py) enumerates 5,913 uniformly weighted-label permutations for seven weight vectors. It checks both exact cycle-counting identities and the resulting mass bounds. For small linear and quadratic Luce races it computes exact rational probabilities for all mark patterns. All 1,755 resulting partial graphs have uniform completions. In 401 of the examples with marks, a red-free cycle changes the order.

The order and functional papers already on Hexagon assume a bounded ratio across the whole array. The ordinary ratio grows as the size of the permutation. The total-cycle manuscript supplies the residual estimates, while the arithmetic argument here addresses the effect of summing path lengths before taking least common multiples. Treatments by Storm and Zeindler and by Gnedin, Iksanov and Marynych concern different distributions on cycle structures. [Comparable-rate order](https://hexagonmath.org/abs/2612.00066v1) · [Comparable-rate process](https://hexagonmath.org/abs/2612.00067v1) · [Total-cycle manuscript](../output/pdf/sukhatme-total-cycles.pdf) · [Cycle-weighted laws](https://arxiv.org/abs/1505.04547) · [Bernoulli-sieve order](https://arxiv.org/abs/1104.4953)

The current release is a GitHub research manuscript. The mean order itself, higher-order corrections to the log-order law, and arrays outside the stated hypotheses require further analysis.

### Final submission review, 1 December 2026

The scalar and functional log-order laws use the conditional uniform permutation of paths, an average bound on their physical lengths and cancellation of repeated prime powers. The joint theorem additionally uses the fixed-power total-count limit. The cited total-count source and its submission candidate have identical TeX bytes. An independent enumeration through nine labels recovered the covariance formula for the truncated log products and total count. The revised introduction cites the sharp bounded-ratio result, and the references give published versions of the cycle-weighted and stick-breaking comparisons. The order paper is ready for submission and the public Hexagon author and title searches found no matching deposit. The expected order itself is a separate problem. The review used AI. [Comparable-rate sharp law](https://hexagonmath.org/abs/2612.00085v1) · [Storm and Zeindler](https://doi.org/10.1214/EJP.v20-4331) · [Gnedin, Iksanov and Marynych](https://doi.org/10.1017/S0963548312000247).
