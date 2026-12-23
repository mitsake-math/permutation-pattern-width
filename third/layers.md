# Bounded layer sizes give bounded principal width ratios

Research draft · 23 December 2026

A layered permutation is a direct sum of decreasing permutations. Encode their lengths by a word $W$ of positive integers. Deleting entries shrinks or removes layers and surviving layers remain separated by ascents. Thus its principal downset is the set $D(W)$ of different words obtained by deletion and lowering positive letters, including the empty word, ordered by these operations [1]. Rank here means the sum of the letters.

**Theorem E.** Fix $K\ge1$. For every word on $1,\ldots,K$, set

$$
 s(W)=\#\{i: W_i>1\} + \sum_{\text{maximal runs of ones}}(\text{run length})^2.
$$

If $M=|D(W)|$, then for the uniform rank $r$,

$$
 \operatorname{Var}(r)=O_K(s(W)),\qquad
 R(D(W))\asymp_K w(D(W))\asymp_K M/\sqrt{1+s(W)}.
$$

The constants may depend on $K$. This includes arbitrary numbers of size-two layers, a class with [unbounded ratios for general intervals](../second/binary.md). It does not settle the case of unrestricted layer sizes.

## 1. Product estimate

Suppose finite nontrivial posets $P_i$ with parameters $s_i\ge1$ have width fractions at most both $A/\sqrt{s_i}$ and $1-\eta$ for fixed $A$ and $\eta>0$. Then their product has width fraction $O_{A,\eta}(1/\sqrt{\sum s_i})$.

To see this, partition each factor into a minimum number of chains by Dilworth's theorem. Let $L_i$ be the size of the chain containing a uniform random element, independently across the factors. Then $\mathbf E(1/L_i)$ is exactly the width fraction, and $\Pr(L_i\ge2)\ge\eta$. For $0\le u\le1$ put

$$
 \phi_i(u)=\mathbf E\exp(-u^2(L_i^2-1)).
$$

We claim $\phi_i(u)\le(1+c u^2s_i)^{-1/2}$ with $c>0$ depending only on $A,\eta$. First, with probability bounded below, $L_i^2-1\ge c_1s_i$ for some $c_1>0$. For $s_i\ge16A^2$ use Markov on $1/L_i$ at $2A/\sqrt{s_i}$, and for smaller $s_i$ use $L_i\ge2$ (increase $A$ to at least 1). Hence $1-\phi_i(u)\ge c_2\min(u^2s_i,1)$. Second, for $u>0$ we have $\phi_i(u)\le e A/(u\sqrt{s_i})$ by $e^{-v^2}\le1/v$. For $u\sqrt{s_i}\ge2eA$ the latter gives the claim with $c\le1/(2e^2 A^2)$. On the remaining bounded range use the former and decrease $c$ using $1-(1+x)^{-1/2}\le x/2$.

Put $B=\sum s_i$. If some $s_i\ge B/2$, fix the other coordinates and apply the single-factor bound. Otherwise split the indices into two groups each with sum at least $B/4$ by stopping at the first time the running sum reaches $B/4$. Apply (2) of [words.md](words.md) inside each box of chains and average. Since $(1+z)^{-1/2}\le e\int_0^1 e^{-u^2z}\,du$ for $z\ge0$ by integrating up to $(1+z)^{-1/2}$, the width fraction is at most

$$
 C\int_0^1\prod_i\phi_i(u)\,du
 \le C\int_0^1\frac{du}{1+cBu^2/4}=O_{A,\eta}(B^{-1/2}).
$$

The middle bound uses $\prod(1+x_i)\ge1+\sum x_i$ separately in each group. Singleton factors with parameter zero can always be omitted.

## 2. The factorization

Induct on $K$. At $K=1$ a word of length $l$ gives a chain of $l+1$ points. The empty word at any stage is trivial. If the maximum letter is less than $K$ use induction. Otherwise write

$$
 W=G_1\,K\,G_2\,K\cdots G_m\,K\,G_{m+1}
$$

with gaps over $1,\ldots,K-1$, possibly empty. Use the greedy embedding matching each target letter to the first available host letter at least as large. It cannot skip a $K$ while the target has any letters left.

For $i\le m$ let $E_i$ consist of pairs $(u,b)$ where $u\in D(G_i)$ and $1\le b\le K$, such that $ub$ does not fit in $G_i$. This says precisely that the last letter greedily uses the following $K$. Order these pairs coordinatewise, using generalized subword order for $u$. Every $u$ allows at least $b=K$. Put $d_i=|D(G_i)|$ and $e_i=|E_i|$, so that $d_i\le e_i\le Kd_i$ and $e_i\ge2$. An empty gap gives $K$ options.

Classify target words by the number $j$ of host letters $K$ consumed. By cutting at those greedy matches, class $j$ is in rank-preserving bijection with

$$
 E_1\times\cdots\times E_j\times D(G_{j+1}),\qquad
 M_j=e_1\cdots e_j d_{j+1}\quad(0\le j\le m).
$$

Conversely concatenation restarts the greedy embedding at each matched $K$. Every coordinatewise comparison is a comparison of the concatenations, which suffices for the upper bound.

Write $s_i=1+s(G_i)$ for $i\le m$, $s_{m+1}=s(G_{m+1})$, and $S=\sum s_i=s(W)$. The last class has substantial mass. In detail, for $j<m$,

$$
 \frac{M_j}{M_m}=\frac{d_{j+1}}{e_{j+1}}\,
 \frac{1}{e_{j+2}\cdots e_m d_{m+1}}
 \le 2^{-(m-j-1)}. \tag{1}
$$

Thus $M_m\le M\le3M_m$.

## 3. Width and largest rank

For a coordinate $E_i$ the width fraction is at most $K$ times the width fraction of $D(G_i)$ by fixing $b$ and using $e_i\ge d_i$. By induction this is $O_K(1/\sqrt{s_i})$. It is also bounded away from 1. For large $s_i$ use that same estimate. For bounded $s_i$ the word lengths and hence $e_i$ are bounded in terms of $K$, and there is a comparable pair, either using the copy with $b=K$ or the chain for an empty gap. The same reasoning applies to a nonempty terminal gap with parameter $s(G_{j+1})$. The product estimate shows that class $j$ has width at most

$$
 C_K M_j/\sqrt{B_j}, \qquad
 B_j=1+\sum_{i\le j}s_i+s(G_{j+1}).
$$

The added one covers a singleton product. For $j=m$, $B_j=1+S$. For $j<m$, $S=B_j+\sum_{i=j+2}^{m+1}s_i$. Write $h=m-j-1$. We have $\sqrt{s_i}\le1+|G_i|\le d_i$ as $s(G_i)\le |G_i|^2$, with $|G_i|$ denoting the number of letters. The last inequality follows by taking prefixes. Thus each extra $\sqrt{s_i}$ cancels at most one denominator factor in (1), giving

$$
 \frac{M_j}{M_m}\sqrt{\frac{1+S}{B_j}}
 \le C(1+h)2^{-h}.
$$

Sum to obtain the upper bound on $w$.

A uniform element of $E_i$ has rank $r(u)+b$ of variance $O_K(s_i)$. Indeed each $u$ has multiplicity between 1 and $K$, so the second moment of $r(u)$ around its original mean increases by at most $K$, and $b$ is bounded. In the last class all factors are independent. Its rank variance is $O_K(S)$, so Chebyshev and (1) give $R=\Omega_K(M/\sqrt{1+S})$.

## 4. Variance for the induction

We must also prove the variance estimate on the entire downset, since it was used for smaller alphabets. Every class has conditional variance $O_K(S)$. Let $\mu_j$ be its rank mean. Replacing $D(G_{j+1})$ by $E_{j+1}$ changes the mean by $O_K(\sqrt{s_{j+1}})$ using the same second moment estimate. Each later factor has rank at most $K(1+|G_i|)$. Thus

$$
 |\mu_j-\mu_m|^2\le C_K\left(s_{j+1}+
 (h+1)\sum_{i=j+2}^{m+1}(1+|G_i|)^2\right)
$$

for $j<m$. Multiply by (1). One power of $1+|G_i|$ cancels a denominator factor, and the other is at most $1+S$ because $|G_i|\le s(G_i)$. This gives $O_K((h+1)^2 2^{-h}S)$ since $S\ge1$. The sum is finite uniformly in $m$. The second moment around $\mu_m$ is therefore $O_K(S)$, completing the induction.

## Reference

1. P. R. W. McNamara and E. Steingrímsson, [On the topology of the permutation pattern poset](https://arxiv.org/abs/1305.5569), §7, for the layered permutation correspondence.
