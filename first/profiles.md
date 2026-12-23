# Prescribing the limiting rank distribution of layered intervals

Research draft · 23 December 2026

We use the gap decomposition of [Theorem 1](width.md). This note concerns arbitrary intervals with a layered top. A general counterexample to the classical rank-unimodality conjecture was already reported by [aadrianvv and the Solved Conjectures project](https://itsdavis.com/solved-conjectures/results/mcnamara-steingrimsson-rank-unimodality/). [Farilyaz's smaller witness](https://itsdavis.com/solved-conjectures/results/mcnamara-steingrimsson-rank-unimodality/smaller_witness/) also uses a nonlayered top. The question here is how far rank profiles can vary under the layer-size restriction. This gives no counterexample to the principal-downset conjectures in [Vatter, §2](https://arxiv.org/abs/2602.16355).

**Theorem 3.** Every probability measure supported on $[1/2,9/16]$ is the weak limit of normalized rank distributions of intervals of layered permutations with layers of size at most three. For $[L,U]$ the distribution is that of $(|Z|-|L|)/(|U|-|L|)$ for a uniformly chosen distinct $Z$ in the interval. No optimality of the stated range is asserted.

## Three types of consecutive gap pairs

Keep $X=121$, $Y=111$ and the top $(X3Y3)^nX$. For the bottom choose $n$ pairs of gaps from the table and join all $2n$ gaps by single threes, allowing empty gaps. In an ordinary pair, $a$ counts the choices when aligned to $(X,Y)$ and $b$ when aligned to $(Y,X)$.

| Type | Lower pair | $a$ | $b$ | $a/b$ |
|---|---|---:|---:|---:|
| $Z$ | $(111,e)$ | 8 | 8 | 1 |
| $D$ | $(111,1)$ | 6 | 7 | $6/7$ |
| $U$ | $(1,111)$ | 7 | 6 | $7/6$ |

The counts follow from $|[1,X]|=7$ and $|[1,Y]|=3$. In a $Z$ pair the relative rank means are 2 on the left and $9/4$ on the right.

By (1) of the width note each word has a unique first eligible special slot. Group its two possible slots into one special pair, indexed $i=0,\ldots,n-1$. Factoring out $B=\prod_j b_j$, the exact number assigned to pair $i$ divided by $B$ is

$$
 c_i h_i,\qquad h_i=\prod_{j<i}\frac{a_j}{b_j}.
$$

Indeed all pairs before it use their left alignment, all pairs after it use their right alignment, and $c_i$ is the number of corrected local special-pair choices divided by $b_i$. The correction depends only on the pair type and whether it is first. The constants are bounded, positive, and $c_i=520/8=65$ for every noninitial $Z$. Positivity follows also by taking a special binary gap of length seven, which can fit no ordinary gap.

## Approximating finitely many atoms

Fix positions $0\le t_1<\cdots<t_s\le1$ and positive masses $p_i$ summing to 1. We aim for atoms at $9/16-t_i/16$. Begin with $N$ copies of $Z$. Cut this list at positions $\lfloor Nt_i\rfloor$, and think of its $s+1$ successive stretches as background. Take $K=\lceil 3\log_{7/6}N\rceil$. Replace each background stretch of length $d$, including a zero-length one, by

$$
 D^K Z^d U^K.
$$

Between consecutive replacements insert a block of $\lfloor p_i\sqrt N\rfloor$ copies of $Z$ at the corresponding cut. The new number of pairs is $n=N+O(\sqrt N+\log N)$.

Each replacement starts and ends at height 1. The two geometric sums of heights over its $D$ and $U$ sections are bounded independently of $N$. Its background $Z$ section has height $(6/7)^K\le N^{-3}$. In contrast each inserted block has height 1. Thus the total weights divided by $B$ are $O(1)$ off the inserted blocks and $65\lfloor p_i\sqrt N\rfloor$ in inserted block $i$. The probabilities of assignment to the blocks tend to the prescribed $p_i$.

Conditional on a specified special pair in inserted block $i$, all other pairs are independent with their indicated alignments, by the exact Cartesian products in (1). The special pair has bounded rank contribution. Uniformly in that block there are $Nt_i+o(N)$ ordinary left $Z$ pairs and $N(1-t_i)+o(N)$ ordinary right ones. The total relative rank has mean

$$
 2Nt_i+\tfrac94 N(1-t_i)+o(N)
$$

and variance $O(N)$. The total rank difference is $4N+o(N)$, since each ordinary $Z$ contributes four to the difference and the excess end gap and separator contribute seven in total. Chebyshev's inequality gives convergence in probability within the block to $9/16-t_i/16$. This proves the finite-atomic assertion.

Finite atomic measures are weakly dense on the compact interval, for instance by putting each mesh interval's mass at a representative point. For the $k$th approximation choose a constructed interval with at least $k$ pairs and bounded-Lipschitz distance less than $1/k$ from that approximation. The triangle inequality proves the theorem.

## Consequences and a finite witness

Choose any fixed number of distinct positive-mass atoms in the interior. Take disjoint small neighborhoods of them and intervening intervals of fixed positive length. Each neighborhood eventually contains a rank of probability at least a positive constant times the reciprocal of the rank difference. Each intervening interval contains a rank of probability little-oh of that reciprocal, by averaging. This yields arbitrarily many peaks separated by lower ranks, with possible ties at the tops. The argument does not require a strict single-index maximum in every peak.

For a finite **strict** example take the sequence of pairs $D^{25}Z^{180}U^{25}$. The lengths are 2117 and 2994. Relative ranks 447 and 478 are strict local maxima, with a minimum between them at 463. The valley is approximately 4.03% below the lower peak. Two integer methods in [check.py](check.py) independently reproduce all 878 rank sizes. Full integers for these three ranks appear in [sample.txt](sample.txt).
