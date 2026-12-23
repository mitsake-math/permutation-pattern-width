# Width versus the largest rank in permutation pattern intervals

Research draft · 23 December 2026

For a finite ranked poset $I$, let $w(I)$ be its largest antichain size and $R(I)$ its largest rank size. Hughes [1, §6] asks whether $w(I)/R(I)$ is bounded by an absolute constant over all intervals of the classical permutation pattern poset. The following construction gives a negative answer.

**Theorem 1.** There are intervals $I_n$ with endpoint lengths $9n-3$ and $13n+4$ such that

$$
 R(I_n)\sim260\cdot 8^n,\qquad w(I_n)=\Theta(\sqrt n\,8^n).
$$

In particular $w(I_n)/R(I_n)=\Theta(\sqrt n)$. Every member is layered with each decreasing layer of size at most three. The order of growth stated here concerns this specific family. The maximum possible ratio at given length remains undetermined.

## 1. The construction

Write a word of positive integers for the direct sum of decreasing permutations of those lengths. For example, $121$ represents $1\oplus21\oplus1=1324$. Between successive layers there is an ascent. Subsequences therefore give exactly the **generalized subword order** on the words [2, §7]. One may delete letters and decrease surviving letters to any positive value. Write $u\preceq v$ for that order and $|u|$ for the **sum** of the letters. The empty word is $e$. Intervals count distinct words, with no embedding multiplicities.

Let $X=121$, $Y=111$, and use the letter $3$ as a separator. With powers denoting concatenation, put

$$
 L_n=(Y33)^{n-1}Y3,\qquad U_n=(X3Y3)^n X,\qquad I_n=[L_n,U_n],\qquad n\ge1.
$$

There are $2n-1$ threes below and $2n$ above. The lower gaps between threes, including the two ends, are $Y,e,Y,e,\ldots,Y,e$. The upper gaps are $X,Y,X,Y,\ldots,X$. Each lower gap embeds in either type of upper gap. The difference in endpoint lengths is $4n+7$.

A pair of consecutive lower gaps $(Y,e)$ can align to $(X,Y)$ or $(Y,X)$. In relative rank the first alignment has polynomial $P$, the second $Q$,

$$
\begin{aligned}
 P&=(1+x)(1+x+x^2+x^3)=1+2x+2x^2+2x^3+x^4,\\
 Q&=1+x+2x^2+3x^3+x^4.
\end{aligned}
$$

Indeed $[Y,X]=\{111,121\}$ and $[e,X]=\{e,1,11,2,111,12,21,121\}$. Both pairs have eight choices. Their mean relative ranks are $2$ and $9/4$. Two elementary identities will control the entire interval,

$$
 P-Q=x(1-x^2),\qquad P(-1)=Q(-1)=0.
$$

## 2. A gap decomposition with exact overlap correction

This step also works with other lower gaps. Write $s_0,\ldots,s_{m-1}$ for the lower gaps and $t_0,\ldots,t_m$ for the upper gaps. All gaps use only 1 and 2. Assume $s_j\preceq t_j,t_{j+1}$. Let $F(s,t)=\sum_{s\preceq z\preceq t} x^{|z|-|s|}$, $D(t)=F(e,t)$, and define

$$
 A_j=F(s_j,t_j),\quad B_j=F(s_j,t_{j+1}),\quad M_j=F(s_j,t_j3t_{j+1}).
$$

Here $t_j3t_{j+1}$ denotes concatenation with one 3. For each $j$ use ordinary gaps $[s_i,t_i]$ on the left, a single special gap $[s_j,t_j3t_{j+1}]$, and ordinary gaps $[s_i,t_{i+1}]$ on the right. Join them by $m-1$ threes. Call the resulting set $E_j$.

These sets cover the interval. Compose embeddings from bottom to middle to top. All bottom threes must use top threes, leaving exactly one unused at slot $j$, numbered from zero. Any extra middle three must lie in that special gap. Conversely the indicated choices always work. Within fixed $j$ the representation is unique, since the count of threes determines whether there is an internal three, and its index would be $j$.

Assign every word to its **first** eligible $j$. For $j>0$, the part to subtract from the special gap consists of two disjoint cases.

* With no internal three the special word $z$ also fits $t_{j+1}$. This is necessary for any earlier slot and sufficient for slot $j-1$, since the preceding ordinary gap can itself be made special.
* With an internal three, write the special word $a3b$. Earlier eligibility requires $s_j\preceq b$. This again suffices for slot $j-1$, whose merged gap can end in $3a$. Here $a$ is any subword of $t_j$.

Thus $W_0=M_0$ and $W_j=M_j-(1+x^3D(t_j))B_j$ for $j>0$. In particular, all coefficients are nonnegative. The exact relative rank polynomial is

$$
 F(L,U)=\sum_{j=0}^{m-1}\left(\prod_{i<j}A_i\right)W_j\left(\prod_{i>j}B_i\right). \tag{1}
$$

For the main unboundedness conclusion alone one could retain every $M_j$ in (1) and use the resulting coefficientwise upper bound.

## 3. The largest rank

For $I_n$, pair slots $2i$ and $2i+1$ and put $S_n=\sum_{i=0}^{n-1}P^iQ^{n-1-i}$. Before overlap correction the two special polynomials are $F(Y,X3Y)$ and $F(e,Y3X)$. Their coefficient lists in increasing degree are

- $(1,4,11,16,16,11,5,1)$,
- $(1,1,2,4,7,12,16,16,11,5,1)$.

To reproduce these small counts, start with $\{e\}$ and, for each successive letter $d$ of the top, adjoin each existing word followed by any one letter from $1$ to $d$. Keep a set and filter by the lower bound at the end. Alternatively the two totals are bounded by $2^{10}$ each, which suffices for an order bound without any local enumeration.

With the subtraction applied also at zero provisionally, the two special factors become

$$
 W_E=4x+11x^2+15x^3+15x^4+9x^5+2x^6,\qquad
 W_O=4x^4+8x^5+9x^6+9x^7+5x^8+x^9.
$$

Set $H=W_EQ+(1+x)W_O$ and $C=(1+x^3Q)Q$. Restoring the subtraction at zero gives

$$
 F(L_n,U_n)=H S_n+C Q^{n-1},\qquad H(1)=520,\quad C(1)=72. \tag{2}
$$

In particular $|I_n|=(520n+72)8^{n-1}$. Since $x(1-x^2)S_n=P^n-Q^n$, the coefficient of $x^k$ in $S_n$ is the difference of the two coefficient sums up through $k+1$ with parity $k+1$. Each polynomial has equal mass on even and odd indices. Hence

$$
 [x^k]S_n\le 8^n/2.
$$

This already gives $R(I_n)\le269\cdot8^n$. For the precise asymptotic, normalize $P^n,Q^n$ by $8^n$. Their rank variables are sums of independent bounded variables, with means $2n$ and $9n/4$ and variances $O(n)$. At $k=\lfloor17n/8\rfloor+O(1)$, Chebyshev's inequality bounds the upper tail of the former and the lower tail of the latter by $O(1/n)$. Thus $[x^k]S_n=(1/2+o(1))8^n$ throughout any fixed window there.

Finally $Q=(1+x)(1+2x^2+x^3)$. Bounding the largest coefficient of $(1+x)^{n-1}$ by the central binomial coefficient gives $\max_k[x^k]Q^{n-1}=O(8^{n-1}/\sqrt n)$. Equation (2) proves the assertion for $R$.

## 4. A large antichain

Inside $E_j$ require the special gap to use no three and to have **at least four letters**. These choices exist, for instance $1111111$. All ordinary gaps have at most three letters. Every selected word now has exactly $2n-1$ threes. In any comparison those threes must match in order, so each gap must embed in the same indexed gap. Words with long gaps in different slots are incomparable in both directions.

At each slot take a most numerous rank of this restricted family. Their union is an antichain. For a quick lower bound use just the $n$ even slots, fixing their special gap to $1111111$. At slot $2i$ the other choices have polynomial $P^iQ^{n-i}$. This has mass $8^n$, and variance at most $4n$ after normalization, since each summand lies in $[0,4]$. At least $3/4$ of the mass lies within $4\sqrt n$ of the mean, in at most $8\sqrt n+1$ ranks. Consequently

$$
 w(I_n)\ge \frac{3n\,8^n}{4(8\sqrt n+1)}.
$$

For a matching order upper bound, use the cover before overlap correction. The special pair has at most $65\cdot8+2\cdot76=672$ choices across the two slots of any one pair. Each of the other $n-1$ pairs can be partitioned into four comparable pairs. For $P$ vary the $[Y,X]$ factor. For $Q$ use

$$
 (e,1),\quad(11,111),\quad(2,12),\quad(21,121).
$$

Fixing one such pair in each ordinary position gives an order-preserving injection from a Boolean lattice of dimension $n-1$. Extra comparisons can only reduce the possible antichain size. By Sperner's theorem, summing over this cover gives

$$
 w(I_n)\le672n\,4^{n-1}\binom{n-1}{\lfloor(n-1)/2\rfloor}
 =O(\sqrt n\,8^n).
$$

This proves Theorem 1. The argument for unboundedness uses only a cover, the identity for $P-Q$, and the long-gap antichain. It is independent of the exact overlap correction.

## 5. Finite certificate

For a stronger finite lower bound use all long binary special gaps. They fit $X2Y$ or $Y2X$, respectively. Reversal identifies the two sets. Their polynomial by absolute weight minus four is $G=1+5x+9x^2+9x^3+5x^4+x^5$. Write $b(f)$ for a polynomial's largest coefficient. Removing an overall monomial shift separately for each slot, the selected antichain size is

$$
 A_n=\sum_{i=0}^{n-1}\left[b(GP^iQ^{n-i})+b(GP^iQ^{n-1-i}(1+x))\right].
$$

For $n=512$ the endpoint lengths are $4605,6660$. Exact integers in [sample.txt](sample.txt) give $A_n/R(I_n)>1.095431$. This is a lower bound on the ratio. No exact width computation is required.

## Sources

1. T. B. Hughes, [Non-Sperner Intervals and Unbounded Exact Deficiency in the Classical Permutation Pattern Poset](https://hexagonmath.org/2612.03234v1), Hexagon 2612.03234v1, 17 Dec 2026, §6. See also the [companion page](https://mathdiscoveries.org/results/pattern-poset-not-sperner).
2. P. R. W. McNamara and E. Steingrímsson, [On the topology of the permutation pattern poset](https://arxiv.org/abs/1305.5569), JCTA 134 (2015), 1–35, §7 and Question 9.5.
