# Sharp leading terms for a family of principal downsets

**Research draft • 23 December 2026**

Let $D(\pi)$ consist of the distinct classical patterns of $\pi$, including the empty permutation. Write $w$ for width and $R$ for largest rank size. Hughes [1, §6] asks about the maximum deficiency $\Delta_N=\max_{\pi\in S_N}(w(D(\pi))-R(D(\pi)))$.

**Theorem C.** There are explicit permutations $\pi_N$ of every sufficiently large length $N$ satisfying, along each parity,

$$
 w(D(\pi_N))-R(D(\pi_N))
 \sim 2\sqrt{2/\pi}\,c_N\frac{2^N}{N^{3/2}},\qquad
 c_N=\begin{cases}
 459/2^{22}&N\text{ even},\\
 1330/2^{24}&N\text{ odd}.
 \end{cases}
$$

The lower bounds use only small downset counts. The matching constants for these specific families use six finite certificates. In particular $\liminf N^{3/2}2^{-N}\Delta_N\ge 2\sqrt{2/\pi}\,(1330/2^{24})$. A universal upper bound is still $\binom{N}{\lfloor N/2\rfloor}$, by lifting any antichain to one subset of positions for each pattern. The gap of order $N$ for unrestricted $\Delta_N$ remains.

## 1. A transfer principle for two fixed outer permutations

For fixed permutations $A,B$ (either may be empty) put $P=D(A)\times D(B)$ with product order and rank $r(\alpha,\beta)=|\alpha|+|\beta|$. Let $t=|A|+|B|$ and $m=N-t$. The direct sum $A\oplus V_m\oplus B$ uses those successive position blocks in increasing value ranges.

Build $V_m$ as follows, adapting the grid of Albert, Coleman, Flynn and Leader [2]. Use $a=\lfloor\sqrt m\rfloor$ columns and $b=\lceil m/a\rceil$ rows. Remove $ab-m<a$ cells along the diagonal. Order the remaining cells by increasing column, breaking ties by decreasing row. Assign the values in increasing row order, breaking ties by decreasing column.

Call a subset good if each half of each row and each half of each column contains at least $t+2$ selected cells, using two nearly equal consecutive halves of each original coordinate range. A uniform random subset fails this test with probability $\exp(-\Omega_t(\sqrt m))$, by summing the first $t+2$ binomial masses in each half and taking a union bound. There are at most $E_m=2^m\exp(-\Omega_t(\sqrt m))$ bad subsets.

Even after deleting up to $t+1$ selected cells of a good subset, every row and column meets both halves. Thus the maximal decreasing runs of the pattern recover the columns, and those of its inverse recover the rows. Indeed successive columns have an ascent across the boundary, and similarly for rows in the inverse. The two labels of each point recover the actual subset. Moreover the first selected value exceeds the last, so the pattern is sum indecomposable. For large $m$ it has length greater than $t$.

A permutation's unique direct sum decomposition is obtained by cutting after every prefix whose values are an initial interval starting at 1. Thus in $\alpha\oplus\gamma\oplus\beta$ with a good middle pattern, the only component longer than $t$ is the middle one. It identifies the three factors uniquely, including after up to $t+1$ deletions.

Let $\mathcal B_m$ denote the Boolean lattice of subsets of $[m]$. Mapping $(S,(\alpha,\beta))$ to $\alpha\oplus\operatorname{pat}(V_m|_S)\oplus\beta$ is an order-preserving, rank-preserving surjection from $\mathcal B_m\times P$ to the principal downset of our permutation. Consequently both width and largest rank size of the image are bounded above by the corresponding product values. Each image rank also has at least its product size minus $|P|E_m$, by restricting to good middles.

## 2. Computing the product width to second order

Write $h=\lfloor m/2\rfloor$, $e=m\bmod 2$, $M=\binom mh$. In $\mathcal B_m\times P$ consider a uniformly random maximal Boolean chain crossed with $P$. A given point with Boolean size $k$ is sampled with probability $1/\binom mk$. Weight it by $\binom mk$ when sampled. For any antichain the expected sampled weight equals its size.

The largest possible sampled weight is the maximum weight of an antichain in the product of the size chain $0,\ldots,m$ with $P$, weighting $(k,p)$ by $\binom mk$. Conversely any such chain-product antichain can be expanded to all Boolean sets of each selected size, producing that exact size in the original product. This proves equality.

For large $m$ an optimum must use each $p$ once. It can use it at most once, and omitting one gives at most $(|P|-1)M$, whereas taking $k=h-r(p)$ for all $p$ gives $(|P|-o(1))M$. Write the chosen size as

$$
 k_p=h+s(p)-r(p).
$$

For $p<q$ we need $k_p>k_q$. Because the product $P$ is graded and all covers increase rank by one, this is equivalent to $s$ being integer-valued and order reversing in the weak sense. Clipping $s$ to $[0,t+1]$ preserves this property and can only move the binomial weights closer to a maximum. This clipping also works for a single rank, which has constant $s$.

The selected total ranks are $h+s(p)$ and span at most $t+1$. Restricting this product antichain to good middles therefore gives an antichain in the image. A comparison there would delete at most $t+1$ entries, so the unique long component still identifies the middle after deletion and recovers its subset. The resulting two triples would be comparable in the product. We have proved that width, just like largest rank size, differs from the product value by at most $|P|E_m$.

For bounded integral $z$, expansion of the consecutive binomial ratios yields

$$
 \binom m{h+z}=M\left(1-\frac{2}{m}(z^2-ez)+O_t(m^{-2})\right)
$$

uniformly in the required range. For example, the one-step ratio is $(m-h-z)/(h+z+1)=1-2(2z+1-e)/m+O_t(m^{-2})$, and multiplication or division from $z=0$ gives the claim. Let

$$
 C_e(s)=\sum_{p\in P}\left[(s(p)-r(p))^2-e(s(p)-r(p))\right],
 \qquad
 G_e=\min_{s\ \mathrm{constant}} C_e(s)-\min_{s\ \mathrm{order\ reversing}} C_e(s).
$$

Both minima are over integer values between 0 and $t+1$. The expansion is uniform over this fixed finite collection. Subtracting the two optima gives

$$
 w-R=\frac{2M}{m}G_e+O_{A,B}(M/m^2). \tag{1}
$$

In particular every construction with fixed $A,B$ and this grid has deficiency $O_{A,B}(2^N/N^{3/2})$. Equation (1) computes the exact leading coefficient, possibly zero.

## 3. Three cuts suffice for the examples

For $k=0,\ldots,t$, let $J_k=\{p:s(p)>k\}$. These are nested order ideals. The reduction of $C_e$ from the constant zero function equals

$$
 \sum_{k=0}^t\sum_{p\in J_k}d_k(p),\qquad d_k(p)=2r(p)+e-2k-1.
$$

This follows by telescoping each quadratic separately. Write $q$ for the nearest integer to the mean of $r$ plus $e/2$, a best constant. Neither example is tied. The best constant uses full ideals below $q$ and empty ideals from $q$ on.

We verify three facts for each example. At $q-1$ the full ideal maximizes weight, at $q$ a particular ideal $J$ maximizes weight, and at $q+1$ the empty ideal maximizes weight. Because $d_k$ decreases by 2 per step, the first and last assertions extend outwards to all remaining thresholds. These maximizing ideals are nested. Consequently the optimum is attained by $s=q+\mathbf1_J$, with $G_e=\sum_{p\in J} d_q(p)$.

## 4. The explicit examples

Write $T(n;i,j,k)$ for the permutation beginning with those three distinct values followed by all remaining values in $[n]$ in decreasing order. Here $N$ and $m$ have the same parity.

| $N$ | $A$ | $B$ | $t$ | $q$ |
|---|---|---|---:|---:|
| Even | 132 | $T(19;3,14,8)$ | 22 | 12 |
| Odd | 246153 | $T(18;2,13,7)$ | 24 | 14 |

For both cases let $B_i$ be the standardized result of deleting the entry in **position** $i$ of $B$, numbering from one. Set

$$
 J=D(A)\times\big(D(B_2)\cup D(B_3)\big).
$$

The following counts are obtained by repeated one-entry deletion and standardization with duplicates removed.

| $N$ | Size of $P$ | Rank sum of $P$ | Size of $J$ | Rank sum of $J$ | Weight of $J$ at $q$ |
|---|---:|---:|---:|---:|---:|
| Even | 5595 | 69877 | 1745 | 22042 | 459 |
| Odd | 22932 | 320873 | 7252 | 102193 | 1330 |

For instance the even gain is $2\cdot22042-25\cdot1745=459$. These strictly positive gains alone suffice for the lower bounds by taking the indicated two adjacent ranks. No optimization code is needed for that direction.

For the matching upper bounds, the certified maximum weights of ideals at $q-1,q,q+1$ are $(11069,459,0)$ and $(45514,1330,0)$ respectively. The verification principle is elementary. Transfer nonnegative integer amounts along downward cover edges of $P$. For every ideal the sum of its weights can only increase, since no edge can leave it. The sum of all positive residual weights is therefore an upper bound on the weight of every original ideal. The six lists of transfers in flows.json.gz attain the six bounds, and the displayed ideals attain the same values from below.

The verifier cores.py rebuilds the posets and checks these transfers without solving an optimization problem. Each list uses the edge order in build(), with permutations sorted lexicographically, first varying the left factor along covers and then the right. The optional regeneration command uses the classical maximum-closure reduction [4]. Substitute $M\sim2^m\sqrt{2/(\pi m)}$ and $m=N-t$ into (1) to obtain Theorem C.

## 5. Comparison with the earlier lower bound

The previous construction had $t=34$ with the two-leader suffix of Hughes [1]. Its **exhibited** gains in the units of (1) were 440 and 44. They give constants $440/2^{34}$ and $44/2^{34}$, respectively. The new lower-bound constants are larger by factors $459\cdot2^{12}/440\approx4272.87$ and $1330\cdot2^{10}/44\approx30952.73$. This compares proved asymptotic lower bounds. It makes no claim about improving the order in $N$, the exact optimum for the old family, or a multiplicative gain at each finite length.

## References

1. T. B. Hughes, [Non-Sperner Intervals and Unbounded Exact Deficiency in the Classical Permutation Pattern Poset](https://hexagonmath.org/2612.03234v1), §6.
2. M. H. Albert, M. Coleman, R. Flynn and I. Leader, [Permutations Containing Many Patterns](https://arxiv.org/abs/math/0609771), Annals of Combinatorics 11 (2007), 265–270.
3. The [first research package](../first/deficiency.md) gives the earlier lower bound and the two-leader calculation.
4. J.-C. Picard, [Maximal Closure of a Graph and Applications to Combinatorial Problems](https://doi.org/10.1287/mnsc.22.11.1268), Management Science 22 (1976), 1268–1272.
