# A width theorem for distinct subsequences and bounded descents

Research draft · 23 December 2026

Letters are compared by equality. A subword means a subsequence, with arbitrary deletions allowed. Let $P(W)$ be the poset of **distinct** subwords of $W$, including the empty one, ordered by the same relation. Put $M=|P(W)|$, and denote width by $w$ and the largest number of elements of any one length by $R$. Write the nonempty host as $W=a_1^{t_1}\cdots a_m^{t_m}$ with consecutive letters distinct and $t_i>0$. Define $S=\sum_i t_i^2$.

**Theorem D.** Uniformly over all finite words, with no bound on the alphabet,

$$
  R(P(W)) \asymp w(P(W)) \asymp M/\sqrt S .
$$

All comparison constants here are absolute. For the uniform random subword its length variance is $O(S)$. With $1+S$ in place of $S$ these statements about width and ranks also include the empty host.

**Corollary.** For classical permutation intervals $I=[\sigma,\tau]$, put $d=\operatorname{des}(\tau)$ and $b=|\sigma|$. Then

$$
 w(I)/R(I)\le C\,3^{3(2d+b)/2}.
$$

In particular the ratio is bounded on principal downsets with bounded descent count. The same holds using the number of ascents, or either statistic on the inverse. The exponential dependence is only a convenient bound. The previous [binary constructions](../second/binary.md) show that the bottom length cannot simply be dropped from a bound for arbitrary intervals, already at $d=1$.

## 1. The reverse exposure of the greedy embedding

Use the unique leftmost greedy occurrence for every subword. It takes a prefix of each host run. Let $Y_i$ be its prefix length in run $i$. All feasible vectors are equiprobable. A position set is greedy precisely when between any two successive selected positions there is no skipped copy of the letter at the second, with the same condition before the first.

Before run $i$ let $M_0$ be the number of prefix subwords. At least $F\ge M_0/2$ of them can be followed greedily by the first letter of run $i$. Indeed the only excluded prefix subwords end their greedy embedding strictly before the last earlier copy of $a_i$. If that copy exists, the prefix before it can be extended by either it or the next letter, which differs from it. The resulting two sets are disjoint, each as large as the excluded set. With no earlier copy there is no exclusion.

Condition on any feasible vector strictly to the right of run $i$. If the next selected letter is $a_i$, the run must be full. Otherwise, each positive length $1,\ldots,t_i$ allows exactly the same $F$ prefixes. This follows from the skipped-letter test, since the fixed suffix itself is feasible. Zero allows at most $M_0$ prefixes. Hence

$$
 \Pr(Y_i\ge h\mid Y_{>i})\ \ge\ (t_i-h+1)/(t_i+2)
 \ \ge\ 1/(h+2)\ \ge\ 3^{-h}\quad(1\le h\le t_i).
 \tag{1}
$$

Also, conditional on a positive length, the remaining prefix law is independent of the exposed suffix. These facts are about runs. A specified individual position need not be selected with constant probability.

For $i<j$, start with any two feasible suffixes from run $j$ onwards. Couple the successive reverse exposures using a common uniform number for the positive-length decision. At every intermediate run both are positive with probability at least $1/3$, after which the remaining prefixes can be coupled identically. Thus the range of possible conditional means of $Y_i$ is at most $t_i(2/3)^{j-i-1}$. Multiplication by $Y_j$ and averaging gives

$$
 |\operatorname{Cov}(Y_i,Y_j)|\le t_i t_j(2/3)^{j-i-1}.
$$

As $\sum_i t_i t_{i+h}\le S$ for each shift $h$, the variance of the sum is at most $7S$. Chebyshev's inequality puts a constant fraction of the mass in $O(\sqrt S)$ lengths. This proves the lower bound on $R$.

## 2. A fact about chain products

A product of chains of sizes $l_j$ has width fraction at most

$$
 C_0 (1+\textstyle\sum_j(l_j^2-1))^{-1/2}. \tag{2}
$$

Here and below a width fraction means width divided by cardinality. For completeness, its width is the central rank size by a symmetric chain decomposition. A rectangle of two chains is peeled into symmetric chains by taking the bottom row then the right column, and iterating on the smaller rectangle. Apply this to each chain when adding a factor. The normalized rank sizes are the law of a sum of independent uniforms on the chains, of variance $V=\sum(l_j^2-1)/12$. They form a log-concave sequence. Indeed each uniform mass sequence has a Toeplitz matrix $(p_{j-i})$ with nonnegative minors of order two. This property is preserved under convolution by matrix multiplication and Cauchy–Binet, and adjacent minors give log-concavity.

If the maximum mass is $p$, at distance $h=\lceil 2/p\rceil$ in either direction from a mode the mass is at most $p/2$ by unimodality and total mass one. By log-concavity at distances from $kh$ to $(k+1)h-1$ it is at most $p\,2^{-k}$, with missing terms taken as zero. The second moment around the mode is therefore $O(ph^3)=O(p^{-2})$. This proves (2).

## 3. Width from long runs

Assume first that $\sum_{t_i\ge3}t_i^2\ge S/4$. Pick one parity of those indices with sum $B\ge S/8$. Call a picked index free when $0<Y_i<t_i$. Freeze all coordinates except the free ones and record which are free. Each resulting class is a full product of ranges $1,\ldots,t_i-1$ on its free coordinates. Changing any such length affects neither the first selected letter nor whether the last selected run was exhausted in the skipped-letter test. Coordinatewise increases give comparable words, so (2) applies as an upper bound even if there are extra comparisons.

We need many free coordinates by squared length. For a picked $i$, expose the suffix **beyond** $i+1$. For $Y_{i+1}>0$ the allowed positive lengths are all lengths or just the full length, say $q\ge1$ choices. For each, all positive lengths in run $i$ are feasible with the same $F$ prefixes from §1, since $a_i\ne a_{i+1}$. The choices with $Y_i$ at an endpoint contribute at most $2M_0(q+1)$ in total, allowing also zero in the next run. The free choices contribute at least $(t_i-1)qF$. At the final run the same estimates hold directly without the next run. It follows that the conditional free probability is at least $(t_i-1)/(t_i+7)\ge1/5$ and the failure probability is at most $8/t_i$.

Expose the disjoint pairs from right to left, revealing unused intervening runs as needed. Let $X_i$ indicate freedom and $p_i$ be its conditional probability just before this pair is exposed. The centered quantities $t_i^2(X_i-p_i)$ are orthogonal martingale differences. Their sum has variance at most $8\sum t_i^3\le8B^{3/2}$, with sums over picked runs. As $\sum t_i^2p_i\ge B/5$, Chebyshev gives

$$
 \Pr\left(\sum t_i^2 X_i<B/10\right)=O(B^{-1/2}).
$$

Outside this exceptional set, (2) gives width fraction $O(B^{-1/2})$, since $(t_i-1)^2-1\ge t_i^2/3$. Average the class bounds with weights proportional to class sizes.

## 4. Width from short runs

In the remaining case there are more than $3S/16$ runs of size at most two, and fewer than $S/36$ other runs. Group consecutive short runs into disjoint triples inside each stretch. The number $q$ of triples is at least $(3S/16-2(S/36+1))/3$. Bounded $S$ is trivial, so take $q=\Omega(S)$.

In a triple whose two outer runs are full, the middle length can vary freely from zero to its run size. Even at zero the next run is legal because its letter differs from the skipped middle letter. The outer runs isolate this change from the rest of the test. Freeze everything except these middle lengths. Again each class contains a full product order. For any feasible suffix beyond a triple, the conditional probability that both outer runs are full is at least $1/16$ by two applications of (1) with the stronger bound $1/(h+2)$. Expose triples in reverse as in §3. The sum of the centered indicators has variance at most $q$, so the probability of fewer than $q/32$ successes is $O(1/q)$. On the other classes (2) gives width fraction $O(1/\sqrt q)$. This completes Theorem D.

## 5. Passing to permutation intervals

Number the $d+1$ maximal increasing runs of $\tau$ and read the run labels in increasing order of value to form $W$. Decode a word by listing its positions in increasing order of label, breaking ties by increasing position. This maps $P(W)$ onto $D(\tau)$, preserving containment and length. When every adjacent label pair $j+1,j$ occurs in that order as a subsequence, all $d$ run boundaries are descents. The decoded permutation then determines the word uniquely by the same labeling, as in Smith [1]. For $d=0$ decoding is injective as well.

Fix witnesses to those $d$ boundaries in $W$, and also the positions corresponding to any one occurrence of $\sigma$. For each constant-letter run of $W$ let $h_i$ be its number of required positions, counting shared positions only once. Any greedy vector with $Y_i\ge h_i$ for all $i$ contains the prescribed subword, since identical letters inside a run are interchangeable. It decodes injectively into $I$. By (1) this accounts for at least $\delta M$ words where $\delta=3^{-(2d+b)}$. For $d=b=0$ include the empty word. For $d>0$ the witnesses ensure all labels occur.

The length variance bound puts all but $\delta M/2$ words in a window of $O(\sqrt{S/\delta})$ lengths. Therefore $R(I)=\Omega(\delta^{3/2}M/\sqrt S)$. An antichain lifts by choosing any one representative of each element, so $w(I)\le w(P(W))$. This proves the corollary. Complement and inverse preserve pattern containment when applied to both endpoints.

### References

1. J. P. Smith, [Intervals of Permutations with a Fixed Number of Descents Are Shellable](https://arxiv.org/abs/1405.2560), §2.
2. T. B. Hughes, [Non-Sperner Intervals and Unbounded Exact Deficiency in the Classical Permutation Pattern Poset](https://hexagonmath.org/2612.03234v1), §6. The bounded-descent principal question is a restriction of the general interval question.
