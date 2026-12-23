# Arbitrary lower-half rank laws in both binary orders

Use the two interpretations of a binary word and the marker decomposition from [binary.md](binary.md). Choose a distinct intermediate permutation $Z$ uniformly from an interval $[L,U]$ and define its normalized rank as

$$
 H=\frac{|Z|_g-|L|_g}{|U|_g-|L|_g}.
$$

**Theorem B.** For either $g=0$ or $g=1$, every probability law supported on $[0,1/2]$ occurs as a weak limit of $H$ for a sequence of intervals with rank difference tending to infinity.

This does not assert convergence of individual rank counts or a classification of all possible limits. The earlier $[1/2,9/16]$ construction used a different set of intervals. The two statements alone do not give arbitrary mixtures across the two ranges.

## 1. One upper gap with widely separated twos

Fix a positive integer $p$. Take an upper gap $X$ with $p$ twos and $p+1$ equal runs of $b$ ones, including the ends. Put $W=(p+1)b+gp$. This is the maximum number of ones obtainable from $X$. For $0\le h<b$ the polynomial above the lower gap $1^{W-h}$ is

$$
 F_h(x)=\sum_{j=0}^p\binom pj\sum_{d=0}^h\binom{d+j}{j}x^{h-d+j}. \tag{1}
$$

To see this, retain $j$ twos. In the ordinary order delete the other twos. In the generalized order lower them to ones before any further deletions. The maximum possible number of ones is then $W-gj$. The word may lose $d\le h$ of these ones, in any distribution among the $j+1$ runs. Each run can accommodate all $h$ deletions. In the generalized order the lower word requires at least $W-h$ letters in total, and in the ordinary order it requires at least $W-h$ ones. Both yield the same bound on $d$ and the same exponent $h-d+j$.

There is no multiplicity from choosing the twos. For a given ordinal among the retained twos, different choices of its original index have maximal possible preceding one counts separated by at least $b$. The loss in any such count is at most $h<b$. Thus each retained two's original index is recoverable.

Write $A(h)=F_h(1)$ and $m(h)=F_h'(1)/F_h(1)$. As $h$ grows with fixed $p$, taking $b$ sufficiently large for each experiment,

$$
 A(h)=\sum_{j=0}^p\binom pj\binom{h+j+1}{j+1}
 \sim\frac{h^{p+1}}{(p+1)!},\qquad
 m(h)=\frac{h}{p+2}+O_p(1).
$$

The first identity is the hockey-stick sum. For the second, conditional on $j=p$, the $p+1$ deletion counts together with unused allowance $h-d$ form a uniformly chosen weak composition of $h$ into $p+2$ parts. The expected unused allowance is $h/(p+2)$. The remaining choices of $j$ have total probability $O_p(1/h)$ and all ranks are at most $h+p$.

## 2. Choosing the alignments

Fix a large integer $k$ and set

$$
 d_- = \lfloor k^{1+1/p}/2\rfloor,\qquad
 d_+ = \lceil 2k^{1+1/p}\rceil,\qquad b>k+d_++p+2.
$$

Take $Y=S=1^{W-k}$ and $T_d=1^{W-k-d}$ with $d\in\{d_-,d_+,0\}$. The guard condition in binary.md holds because even the shortest lower gap is longer than the entire portion preceding the last internal two of $X$ and the portion following its first.

Use upper gaps $(X,Y)^{M+1},X$ and lower gaps $S,(T_{d_i},S)_{i=1}^M,T_0$, with the same single 2 as join. For a regular section $(T_d,S)$ the two alignments have the following data.

| Quantity | Left / unshifted | Right / shifted |
|---|---:|---:|
| Number of choices | $a_d=(d+1)A(k)$ | $b_d=A(k+d)$ |
| Mean excess | $u_d=d/2+m(k)$ | $v_d=m(k+d)$ |
| Maximum excess | $D_d=d+k+p$ | $D_d=d+k+p$ |

Let $r_d=a_d/b_d$. Then $r_0=1$, and as $k\to\infty$ with $p$ fixed we have $r_{d_-}\to2^p$ and $r_{d_+}\to2^{-p}$. This follows by substituting $d\sim c k^{1+1/p}$ in the formula for $A$. In particular the two logarithms have opposite signs. For both nonzero choices,

$$
 u_d/D_d\to 1/2,\qquad v_d/D_d\to 1/(p+2).
$$

## 3. Controlling both mass and location

In this step fix $p,k,b$ with the strict ratio inequalities. Put $B=\prod_i b_{d_i}$ and let $h_i=\prod_{j<i} r_{d_j}$. By the exact greedy decomposition, the number of words assigned to a switch inside section $i$, divided by $B$, equals

$$
 c_{d_i} h_i,\qquad c_d=F(S,X)(1)\ G(T_d 2 S,Y2X2Y)(1)\ F(T_0,X)(1)/b_d .
$$

Here the notation $(1)$ on a polynomial denotes evaluation at one. The two end alternatives have weights equal to fixed constants times the initial and final heights. All section constants are finite. For positivity use the word $Y2XY$, obtained from the local top $Y2X2Y$ by deleting its second boundary marker. The lower section $T_d 2 S$ fits, but $T_d 2 S 2$ does not. Its first marker can be taken at the first true 2 and every later two in $X$ is too early to follow $S$. There is no two in the final $Y$. Also $Y2XY$ is strictly longer than $Y2X$, the prefix before the last two of the local top. These two exclusions are exactly the terminal tests defining $G$. In particular $c_0>0$.

Construct a background sequence of $N$ nonzero types. Starting at log height zero, choose $d_-$ when the running sum is nonpositive and $d_+$ otherwise. Writing $a=\log r_{d_-}>0$ and $b'= -\log r_{d_+}>0$, all partial sums lie in $[-b',a]$. In every prefix of length $j$, the number of $d_-$ types is $j b'/(a+b')+O(1)$, by solving the linear equation for that sum. Thus for each of $D,u,v$ the prefix sums are $j\bar D+O(1)$, $j\bar u+O(1)$, $j\bar v+O(1)$ with the corresponding frequency averages.

Prescribe $s$ distinct cut positions $0\le t_1<\cdots<t_s\le1$ and positive masses $\lambda_i$ summing to one. Cut the background at $\lfloor Nt_i\rfloor$. In each of its $s+1$ stretches, including empty stretches, do the following.

1. Prepend $\lceil 3\log N/b'\rceil$ copies of $d_+$.
2. Keep the stretch unchanged.
3. Append copies of $d_-$ until the log height first returns to a nonnegative value.

Every stretch starts and ends with height between 1 and $e^a$. Its original background has height $O(N^{-3})$ by bounded prefix discrepancies. The inserted descents and ascents have total height $O(1)$ per stretch by geometric summation and require only $O(\log N)$ sections. At each cut insert $\lfloor\lambda_i\sqrt N/H_i\rfloor$ consecutive zero types, where $H_i$ is the height there. These preserve height. Their total weight after division by $B$ is $c_0\lambda_i\sqrt N+O(1)$ at cut $i$. All other alternatives together have weight $O(1)$. Consequently the probability of a switch in the inserted zero types at cut $i$ tends to $\lambda_i$.

Conditional on the switch section, the remaining sections are independent Cartesian products. Within the inserted block at cut $i$ the mean rank, uniformly over the switch position, is

$$
 N(t_i\bar u+(1-t_i)\bar v)+o(N).
$$

The total rank difference is $N\bar D+o(N)$, and the conditional variance is $O(N)$ because all local lengths are bounded at fixed $p,k,b$. The special section and the ends contribute bounded amounts. By Chebyshev, the limiting law is concentrated at $(t_i\bar u+(1-t_i)\bar v)/\bar D$ with masses $\lambda_i$.

## 4. Passing to the claimed interval

For fixed $p$, as $k$ increases the two endpoint ratios tend to $1/2$ and $1/(p+2)$ since both nonzero types have these same limits. Letting $p$ grow brings the latter to zero. For any finite atomic law on $[0,1/2]$ choose the cuts $t_i$ equal to twice the target locations. Choose $p$ first, then $k$ and the run length, then $N$, so the endpoint error and the finite-construction error tend to zero. For a general probability measure first approximate it by finitely many atoms on a mesh and apply the same diagonal choice, for example in bounded-Lipschitz distance. This proves Theorem B.

For any prescribed number of distinct interior atoms, choose disjoint small neighborhoods and intervening gaps of fixed positive length. The former have positive limiting mass, the latter vanishing mass. Averaging the probabilities over the ranks in each shows arbitrarily many peaks separated by lower ranks, allowing ties at the tops.

## Finite examples

Use the short $X,Y,S,T$ of binary.md. Set $V$ to $S$ with one letter removed. Between the first lower gap $S$ and final gap $T$ use the sequence of pairs

$$
 (S,V)^{40}(T,S)^{200}(V,S)^{40}.
$$

Use the usual alternating upper list with one more gap. In both orders there are 1258 ranks with strict peaks at relative ranks 579 and 619 and a valley at 600. In the ordinary order the endpoint lengths are 4936 and 6193. In the generalized order they are 4935 and 6192. The respective valley sizes are about 92.56% and 92.42% of the smaller peak. See binary.py and binary-full.txt for two distinct computations.
