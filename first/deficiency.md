# The exponential growth rate of maximum principal Sperner deficiency

Research draft · 23 December 2026

Let $D(\tau)$ be the set of distinct classical patterns of $\tau$, including the empty permutation, ordered by containment. Write $w$ for width and $R$ for the largest rank size. This note addresses the growth question in Hughes [1, §6] for principal downsets.

**Theorem 2.** For all sufficiently large $N$, some $\tau\in S_N$ satisfies

$$
 w(D(\tau))-R(D(\tau))\ge c\,2^N/N^{3/2}
$$

for an absolute $c>0$. Consequently the maximum deficiency $\Delta_N$ satisfies

$$
 \Omega(2^N/N^{3/2})\le \Delta_N\le \binom N{\lfloor N/2\rfloor},
 \qquad \lim_{N\to\infty}\Delta_N^{1/N}=2.
$$

The upper bound follows by choosing one occurrence of each member of an antichain in the top permutation. The resulting subsets are an antichain in the Boolean lattice. There remains a factor of order $N$ between the bounds. This result also bounds the maximum over arbitrary intervals with top length $N$. It does not imply an unbounded ratio on principal downsets.

## 1. A fixed suffix

Use the two-leader permutation of Hughes [1, Theorem 4] at $k=5$. Let $T$ start with $23,11$ followed by all remaining integers in $[34]$ in decreasing order. Let $D=D(T)$ and let $J\subseteq D$ consist of words decreasing after the first entry, including the empty permutation. Deleting entries preserves this condition, so $J$ is an order ideal. For $E=D,J$ put $a_E=|E|$, $b_E=\sum_{\beta\in E}|\beta|$.

| Set | Count $a_E$ | Length sum $b_E$ | Mean length |
|---|---:|---:|---:|
| $D$ | 1969 | 35981 | $3271/179$ |
| $J$ | 396 | 7546 | $343/18$ |

Here is an independent derivation. Keeping both leaders and $x,y,z$ entries from the three bands above 23, between the leaders, and below 11 gives $0\le x,y\le11$ and $0\le z\le10$. If $x+y>0$ the second entry is followed by an ascent. Such patterns lie outside $J$ and recover the three counts from the relative positions of the leaders in value order. Each has length $2+x+y+z$. If $x+y=0$ the pattern is decreasing.

Within $J$ there is one decreasing pattern of each length 0 through 32. All other patterns come from a single leader with $p\ge1$ selected tail entries above and $q\ge0$ below. Their distinct pairs form the union of $[1,11]\times[0,21]$ and $[1,22]\times[0,10]$ in integer coordinates, of length $1+p+q$. Summing these counts and lengths gives the table. The script independently generates every pattern by deletion.

## 2. A prefix with many distinguishable subpatterns

Set $m=N-34$. We adapt the grid method of Albert, Coleman, Flynn and Leader [2] to preserve sum indecomposability after one deletion. Take $a=\lfloor\sqrt m\rfloor$, $b=\lceil m/a\rceil$ and an $a$-column, $b$-row grid. Remove $ab-m<a$ cells in distinct rows and distinct columns, for example on the diagonal. Order the remaining cells by increasing column and, within each column, decreasing row. Assign values in increasing row order and, within a row, decreasing column. This defines a permutation $V_m$ on the $m$ cells.

Call a subset good if it has at least two selected cells in **each half of every row and each half of every column**, splitting the original index ranges into two nearly equal consecutive halves. Each of the $2a+2b$ halves has $\Omega(\sqrt m)$ available cells. A uniformly random subset misses the requirement in a fixed half of size $h$ with probability $(1+h)2^{-h}$. By a union bound, there are at most

$$
 B_m=2^m\exp(-\Omega(\sqrt m))
$$

bad subsets.

A good pattern uniquely identifies its subset. The maximal decreasing runs recover the columns, since the last selected entry in each column is in the lower half of rows and the first in the next column is in the upper half. Decreasing runs of the inverse similarly recover the rows. The row and column labels of each point recover the subset.

Moreover, the first entry exceeds the last even after deletion of any one entry. Thus the prefix pattern is nonempty and sum indecomposable, and stays so after one deletion. A direct sum $\alpha\oplus\beta$ places the entries of $\alpha$ first and below all of $\beta$. A nontrivial direct sum would have first entry smaller than last. For any such sum with nonempty indecomposable $\alpha$, its first component is recovered by cutting at the shortest nonempty initial segment whose values form an initial interval starting at 1.

## 3. Two adjacent ranks

Take $\tau=V_m\oplus T$. Define

$$
 f_E(r)=\sum_{\beta\in E}\binom m{r-|\beta|},
$$

with out-of-range coefficients zero. Every pattern of $\tau$ has a representation by a prefix subset and a suffix pattern. Therefore $R(D(\tau))\le\max_r f_D(r)$. Among representations with a good prefix the pairs give distinct patterns by the recoverability just proved.

Write $h=\lfloor m/2\rfloor$, $\epsilon=m/2-h$, $M=\binom mh$. For bounded integral $z$ the ratio of successive binomial coefficients, multiplied a fixed number of times, gives

$$
 \binom m{h+z}=M\left[1-\frac{2}{m}\big((z-\epsilon)^2-\epsilon^2\big)+O(m^{-2})\right].
$$

For example the step from $z$ to $z+1$ has ratio $(m-h-z)/(h+z+1)=1-2(2z+1-2\epsilon)/m+O(m^{-2})$. The expansion follows in both directions from $z=0$.

A maximum of $f_D$ lies in $[h,h+35]$, since every binomial summand is nondecreasing before this window and nonincreasing afterwards. Inside it, to first order one minimizes $\sum_{\beta\in D}(j-\epsilon-|\beta|)^2$ for $r=h+j$. The real minimizer is $b_D/a_D+\epsilon$. For both parities it has a unique nearest integer. The finite window makes the error uniform, so for large $m$ a maximizing rank is

$$
 r_*=h+j_*,\qquad j_*=18\text{ for even }m,\quad j_*=19\text{ for odd }m.
$$

For $J$, the gain in moving up one rank is

$$
 f_J(r_*+1)-f_J(r_*)=\frac{4M}{m}\left[b_J-a_J(j_*+1/2-\epsilon)\right]+O(M/m^2).
$$

The bracket is 220 for even $m$ and 22 for odd $m$. Both are positive.

Choose all good-prefix patterns at rank $r_*$ whose suffix is in $D\setminus J$, and all good-prefix patterns at rank $r_*+1$ whose suffix is in $J$. These form an antichain. Indeed a comparison between the two ranks must delete exactly one entry of the higher pattern. Deleting from its suffix keeps that suffix in the ideal $J$. Deleting from its prefix leaves the prefix indecomposable, so the recovered suffix is unchanged. In both cases the lower selected pattern would have its suffix in $J$, a contradiction.

At most $|D|B_m$ representations were lost by requiring good prefixes, since each suffix belongs to exactly one of the two groups. Thus

$$
 w(D(\tau))-R(D(\tau))\ge f_J(r_*+1)-f_J(r_*)-|D|B_m
 =\Omega(M/m).
$$

Since $M=\Theta(2^m/\sqrt m)$ and $m=N-34$, this proves the result.

## Sources

1. T. B. Hughes, [Non-Sperner Intervals and Unbounded Exact Deficiency in the Classical Permutation Pattern Poset](https://hexagonmath.org/2612.03234v1), §6 and the two-leader construction in Theorem 4.
2. M. H. Albert, M. Coleman, R. Flynn and I. Leader, [Permutations Containing Many Patterns](https://arxiv.org/abs/math/0609771), Annals of Combinatorics 11 (2007), 265–270. The good-subset argument above is given in full with a one-deletion condition.
