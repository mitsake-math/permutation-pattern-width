# An interval of limits for actual principal width ratios

Research draft · 23 December 2026

Write $D(T)$ for the distinct classical patterns of $T$, including the empty permutation. For nonempty $T$ define $V_T=\operatorname{Var}(|p|)$ for uniform $p\in D(T)$ and set

$$
 U_T=\min_f\operatorname{Var}(f(p)),
 \qquad f(q)-f(p)\ge1 \text{ whenever } p<q.
$$

These are the ordinary rank variance and the minimum representation variance of a finite poset, respectively. Both are positive, with $U_T\le V_T$. The latter optimization and its connection to widths of powers are classical [2,3].

**Theorem G.** Fix finitely many nonempty permutations $T$ with limiting proportions $\alpha_T$ summing to one. There exist grid inflations with $m$ blocks in these proportions for which the **actual** principal ratio tends to

$$
 \sqrt{\frac{\sum_T\alpha_T V_T}{\sum_T\alpha_T U_T}}. \tag{1}
$$

The conclusion holds for every assignment to the grid cells with those limiting proportions.

**Corollary.** For each $c\in[1,\sqrt{2496/2135}]$ there is a sequence $\pi_N\in S_N$ with

$$
 \lim_{N\to\infty} w(D(\pi_N))/R(D(\pi_N))=c .
$$

The host permutations in the corollary may have many descents. This statement uses an exact width asymptotic for the grid family, in addition to the explicit antichain lower bound of [Theorem F](periodic.md).

## 1. Recovering comparisons in an inflated grid

Use the grid idea of Albert, Coleman, Flynn and Leader [1]. Take $a=\lfloor\sqrt m\rfloor$ columns and $b=\lceil m/a\rceil$ rows, deleting the first $ab-m<a$ diagonal cells. Order the remaining cells in increasing column order, within columns by decreasing row. Give them value ranks by increasing row, within rows by decreasing column. Inflate each cell $i$ to its assigned permutation $T_i$, using consecutive positions and a consecutive value range ordered as prescribed by the cell. Let $t=\max |T_i|$ over the fixed menu.

Concatenating the chosen patterns in their blocks, dropping empty blocks, gives an order-preserving, rank-preserving surjection from $P=\prod_i D(T_i)$ onto the principal downset. A tuple is good if there are at least $t$ occupied cells in each of the first and last quarters of every row and every column. Use the outer $\lfloor a/4\rfloor$ columns and $\lfloor b/4\rfloor$ rows respectively. Under the uniform product measure the cells are occupied independently with probabilities at least $1/2$. Each tested segment contains $\Omega(\sqrt m)$ available cells, so the bad fraction is $\exp(-\Omega_t(\sqrt m))$ by a binomial tail bound and a union bound.

The quotient of a good tuple is the permutation of its occupied cells, one representative per cell. It has exactly $a$ maximal decreasing runs, identified with the columns, and its inverse has exactly $b$ such runs, identified with the rows. This follows from the ascents between successive occupied columns and likewise for rows in the inverse.

In this quotient, any two distinct points differ by more than $t$ in position or in value. A gap of at least two in column or row labels already puts an entire occupied line between them. Otherwise consider consecutive columns with row labels differing by at most one. If the first row label is above the bottom quarter, all the bottom quarter of the first column lies between them in position. If it is in the bottom quarter, all the top quarter of the next column lies between them for large $m$. For points in the same column apply the transposed argument to successive rows.

**Order reflection.** Suppose the images of two good tuples compare. In any embedding choose one representative from each nonempty source block. Their images must be in distinct target blocks, since two points in a common target block are within $t$ in both relative coordinates even after restriction. This gives a quotient embedding. Each ascent of the source quotient must cross at least one target column boundary. There are $a-1$ ascents and only $a-1$ boundaries, forcing every point to keep its column label. Apply the same argument to inverse permutations for row labels. Thus each chosen representative maps into the identical cell. The representatives were arbitrary, so the embedding is coordinatewise on entire blocks.

Consequently the good part maps injectively with its induced order. If $M=|P|$ and $E$ denotes the number of bad tuples, both width and largest rank size of the image are between the corresponding product statistic minus $E$ and the product statistic itself. The upper bounds use one preimage per element, and the lower bounds discard bad tuples. In particular the errors are $o(M/\sqrt m)$.

## 2. A finite-menu product estimate

For clarity we give a proof of the product estimate in the form used here. It is the finite-menu version of the classical asymptotic product theorem [2,3]. Put $\bar U=\sum\alpha_T U_T$, $\bar V=\sum\alpha_T V_T$. Then

$$
 R(P)\sim \frac{M}{\sqrt{2\pi m\bar V}},\qquad
 w(P)\sim \frac{M}{\sqrt{2\pi m\bar U}}.
$$

For ranks use the lattice local central limit estimate. Each finite factor has positive masses at 0 and 1 so each characteristic function has modulus strictly less than one off zero in $[-\pi,\pi]$. After centering, the logarithm near zero is $-V_T\theta^2/2+O(|\theta|^3)$ uniformly over the finite menu. Multiplication, scaling by $\sqrt m$, and Fourier inversion as in [periodic.md](periodic.md) give a uniform Gaussian approximation with the actual sum of means as center. This proves the first equivalent.

Center each optimal representation $f_T$ at zero. It exists by minimizing squared norm on the nonempty closed feasible polyhedron. For the uniform product write $H=\sum_i f_{T_i}(p_i)$. Every half-open interval of length one in $H$ gives an antichain. By the central limit theorem for bounded independent summands, $H/\sqrt m$ tends to a centered normal of variance $\bar U$. Partition $[-\epsilon\sqrt m,\epsilon\sqrt m)$ into at most $2\epsilon\sqrt m+1$ half-open pieces of length at most one and take the largest. First let $m$ grow and then $\epsilon$ decrease to zero. This gives the asserted lower bound on width.

For the upper bound orient covers upwards. Each centered optimizer $f$ is a nonnegative linear combination of $e_y-e_x$ for tight covers $x<y$ with $f(y)-f(x)=1$. Indeed it minimizes squared norm under the cover inequalities. If it were outside the closed cone of these active normals, a separating direction would have nonnegative inner products with the normals and strictly negative inner product with $f$. A sufficiently small step would preserve feasibility and decrease squared norm. This gives a nonnegative flow whose inflow minus outflow at each vertex is $f$. Taking the inner product with $f$ shows that the sum of edge flows equals $\sum_p f(p)^2$, by tightness. The mean incoming flow per vertex is therefore $U_T$.

Lift these flows along every coordinate fiber. Product divergence in the inflow-minus-outflow convention is $H$. The nonnegative flow on this acyclic orientation splits into upward paths of total weight $M\mathbf E(H_+)$, by connecting negative balances to a common source and positive balances to a common sink and decomposing into paths. Each path hits an antichain at most once, so total incoming flow at an antichain is at most this weight. The central limit theorem and bounded second moments of $H/\sqrt m$ give $\mathbf E(H_+)\sim\sqrt{m\bar U/(2\pi)}$.

At a uniform vertex the incoming flow is a sum of independent bounded quantities with mean $\sum_i U_{T_i}=m\bar U+o(m)$ and variance $O(m)$. Except on an $O_\epsilon(1/m)$ fraction of vertices it is at least $m(\bar U-\epsilon)$ by Chebyshev. Divide the path bound by this threshold and add the exceptional count. Sending $\epsilon$ to zero proves the matching upper bound. Section 1 now proves (1).

## 3. Filling an interval of limits

On the finite host $T=\tau_{7n}$ of [Theorem F](periodic.md), set $J=0$ for increasing patterns and otherwise use the descent position. This is nondecreasing under containment in $D(T)$, so $L+(19/8)J$ is feasible. Differentiating the analytic estimate in that note shows that $(L,J)$ has covariance $n\Sigma+O(1)$ under the uniform word law. Passing to uniform distinct permutations changes each second moment by $o(1)$ since only $O(n^2)$ words are exceptional among exponentially many, and both coordinates are bounded by $7n$. The same exponential error control applies to products of means. Hence

$$
 \liminf_{n\to\infty}\sqrt{V_{\tau_{7n}}/U_{\tau_{7n}}}
 \ge \sqrt{2496/2135}.
$$

For any target strictly between 1 and this endpoint choose one fixed $T$ with $\sqrt{V_T/U_T}$ exceeding the target. Mix it with singleton blocks, for which $U=V=1/4$. Formula (1) varies continuously from 1 to $\sqrt{V_T/U_T}$ and therefore attains the target. To obtain a top of every large length $N$ with desired proportion $\alpha$ of the longer blocks, choose $m$ by rounding $N/(1+(|T|-1)\alpha)$ up to an integer congruent to $N$ modulo $|T|-1$. Use $(N-m)/(|T|-1)$ long blocks and fill the rest with singletons. This is feasible and the desired proportion follows. The target 1 is trivial. For the right endpoint, take a sequence of interior targets converging to it. Switch to the $j$-th construction at strictly increasing thresholds after which its error at every length is below $1/j$. This proves the endpoint by diagonalization.

## References

1. M. H. Albert, M. Coleman, R. Flynn and I. Leader, [Permutations Containing Many Patterns](https://arxiv.org/abs/math/0609771). The extra point here is order reflection for arbitrarily chosen bounded inflations of the grid.
2. K. Engel, [Optimal Representations of Partially Ordered Sets and a Limit Sperner Theorem](https://doi.org/10.1016/S0195-6698(86)80003-8), European Journal of Combinatorics 7 (1986), 287–302.
3. K. Engel, *Sperner Theory*, §7.2, Theorem 7.2.1, including the attribution of the unweighted powers theorem to Alekseev.
