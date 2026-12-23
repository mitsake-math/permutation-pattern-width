# Unbounded width ratios in two binary orders

**Research draft • 23 December 2026**

For a finite ranked interval let $w$ be its width (largest antichain size) and $R$ its largest rank size. We answer the bounded-ratio question of Hughes [1, §6] negatively in each of two restricted classes.

**Theorem A.** In each class there is an explicit family $I_n$ with $w(I_n)/R(I_n)=\Theta(\sqrt n)$.

1. Every permutation in the interval has exactly one descent. The intervals are shellable by Smith [2].
2. Every permutation is layered with every decreasing layer of size at most two. Equivalently, the top avoids $231,312,321$.

The two restrictions are separate. In both families the rank difference is $5n+12$. The top lengths are $22n+11$ and $22n+10$, respectively.

## Two interpretations of a binary word

For $g=0$ use ordinary subword order (deletions). A word containing 21 as a subsequence represents the permutation obtained by listing the positions of 1 in increasing order, then the positions of 2 in increasing order. There is precisely one descent at the join. The descent recovers the split, hence the word. An occurrence of a one-descent permutation must use the two runs of the host in this order with the split at the same boundary between runs. Thus containment is exactly ordinary subword order. Every intermediate permutation has exactly one descent since the bottom does and the top has just one. This is the one-descent specialization of Smith's correspondence [2].

For $g=1$ also permit lowering a 2 to a 1. A word now represents the direct sum of descending layers of the indicated sizes. Deletion shrinks or removes layers and preserves every ascent between surviving layers, giving exactly this order [3, §7]. Every such permutation avoids the three indicated patterns. Conversely avoiding 231 and 312 gives a layered permutation, and avoiding 321 bounds each layer by two.

In either interpretation denote the order by $\preceq$, the rank by $|z|_g=\text{length}(z)+g\#_2(z)$, and the relative rank polynomial by

$$
 F(l,t)=\sum_{l\preceq z\preceq t}x^{|z|_g-|l|_g}.
$$

The polynomial is zero for incompatible endpoints. Each word is counted once.

## The two alignments

Let $a=5-g$ and put

$$
 X=1^a2{}1^a,\quad Y=1^{9-g},\quad S=Y,\quad T=1^{6-g}.
$$

Use $J$ to join a list of words by a single 2 between consecutive words. Take

$$
 L=J((S,T)^n),\qquad U=J((X,Y)^n,X).
$$

Here list powers mean repetition. Call the inserted twos **markers**, as distinct from twos inside $X$. Number the upper gaps $0,\ldots,2n$ and the upper markers $1,\ldots,2n$, so marker $j$ precedes gap $j$.

For later use, the following argument allows any nonempty unary lower gaps that fit both kinds of upper gap and whose lengths exceed the prefix before the last internal two of $X$ and the suffix after the first internal two. Here this holds since $6-g>a$.

In any embedding of $L$ in $U$, lower marker $j$ lands no earlier than upper marker $j$ and no later than upper marker $j+1$. Indeed the leftmost greedy embedding takes the first of these, by the prefix condition, and the rightmost takes the second by the suffix condition. In particular **odd** lower markers can only use one of those two true markers, since upper gap $j$ is then $Y$. Their choices are first unshifted, then shifted. To see this, if odd $j$ uses upper marker $j+1$, the next lower marker cannot use the internal two in gap $j+1$ because its preceding gap must still fit. It must therefore use marker $j+2$, and induction continues to the right.

Between adjacent odd markers in the same alignment, the intervening even marker is consequently forced to the indicated true marker. In the unshifted alignment, a putative internal two immediately before the right boundary leaves too little room for the last lower gap. In the shifted alignment the prefix condition rules out the internal two immediately after the left boundary. There is at most one exceptional section between odd markers, counting also the initial and final sections.

The regular two-gap polynomials in the unshifted and shifted alignments are

$$
\begin{aligned}
 P&=F(T,Y)F(S,X)=1+4x+5x^2+5x^3+4x^4+x^5,\\
 Q&=F(T,X)F(S,Y)=1+6x+5x^2+4x^3+3x^4+x^5.
\end{aligned}
$$

For example $F(S,X)=1+3x+x^2$, $F(T,Y)=1+x+x^2+x^3$, and $F(S,Y)=1$. For $F(T,X)$ the words with no two are unary, with excess lengths 0 through 4. When a two is retained, delete $d=0,\ldots,4$ ones from the two sides in $d+1$ ways, contributing $(d+1)x^{5-d}$. Both $P,Q$ have mass 20, with mean ranks $5/2$ and $9/4$ respectively.

## Exact count by greedy embeddings

For $L\preceq z\preceq U$, use the **composition** of the leftmost greedy embeddings $L\to z$ and $z\to U$ to identify the shift. This is an embedding of $L$ in $U$. It need not be the leftmost embedding of $L$ in $U$.

For a section followed by a matched terminal marker, let $l,t$ be the bottom and top strings strictly inside the section. Write $t^-$ for the prefix strictly before the last 2 of $t$. Define

$$
 E(l,t)=F(l,t)-x^{1+g}F(l2,t),\qquad G(l,t)=E(l,t)-E(l,t^-).
$$

For an interior word $v$, we need $l2\to v2$ and $v2\to t2$ to greedily finish on the appended 2. The first condition is $l\preceq v$ and $l2\npreceq v$. The second is $v\preceq t$ and $v\npreceq t^-$. These are precisely the two subtractions above. The formula for $G$ is used only when $t$ contains a 2. At the right end of the entire word there is no terminal condition, so use $F$.

In a regular section its forced internal marker cuts the word into independent gaps. Every intermediate choice in those gaps also works greedily. In fact an internal two of an upper gap has too short a prefix to be used as the next boundary, even after restricting to any intermediate subword. Once the two embeddings have both reached a specified marker, the greedy tests restart independently on the remaining strings.

Define

$$
\begin{aligned}
 A &= G(S,X2Y)F(T,X),\\
 B &= F(S,X)F(T,Y2X),\\
 C &= F(S,X)G(T2S,Y2X2Y)F(T,X).
\end{aligned}
$$

The shift occurs before the first odd marker, after the last, or between two odd markers. These three alternatives give the exact identity

$$
 F(L,U)=A Q^{n-1}+B P^{n-1}
      + C\sum_{i=0}^{n-2}P^i Q^{n-2-i}. \tag{1}
$$

The sum is empty for $n=1$. In the last case the exceptional top segment is $Y2X2Y$, spanning two intervening true markers. The greedy tests avoid counting alternative embeddings of a single word twice. For varying lower gaps, replace each regular factor and each exceptional factor by the one with its actual lower gaps. The order of the outer products is unchanged.

| Order | $A(1)$ | $B(1)$ | $C(1)$ |
|---|---:|---:|---:|
| Ordinary | 5320 | 2185 | 170900 |
| Generalized | 4380 | 1670 | 146600 |

These small integer counts are evaluated in binary.py by an earliest-embedding recurrence independent of the section split. From any host index, for each possible next letter use the first compatible position. Track the longest prefix of the lower word greedily matched by the current word. Accept a path when this prefix is the entire lower word. Each accepted word has exactly one path. The qualitative ratio result needs only that these factors are fixed and finite. In particular, for an independent proof of the upper bound on the rank sizes one can drop the terminal tests and allow all choices $F$ at the exceptional section. Every element is still covered and the three multipliers are still bounded independently of $n$. In the width upper bound, choose any representative in this larger collection for each antichain element. Comparable representatives have comparable images, which is all the Boolean cube argument needs.

## Largest rank asymptotics

Set $S_m=\sum_{i=0}^{m-1}P^iQ^{m-1-i}$. We have

$$
 x(2-x^2-x^3)S_m=Q^m-P^m.
$$

The coefficients $d_j$ of $1/(2-x^2-x^3)$ are nonnegative and bounded by $1/2$, by $d_0=1/2$ and $d_j=(d_{j-2}+d_{j-3})/2$ with negative indices zero. They tend to $1/5$ exponentially fast since the denominator is $(1-x)(2+2x+x^2)$ and the other roots have modulus $\sqrt2$.

Each normalized polynomial $P^m/20^m$ or $Q^m/20^m$ has maximal atom $O(m^{-1/2})$. In each independent draw, the masses at 0 and 1 allow a fair bit component of probability $1/10$. With probability $1-O(1/m)$ there are at least $m/20$ such components by Chebyshev. Conditional on the chosen components and other outcomes, use the central binomial bound.

Consequently, uniformly in $k$, replacing $d_j$ by $1/5$ in the coefficient convolution costs $O(20^m/\sqrt m)$ since the errors are summable. Thus $[x^k]S_m/20^m$ equals one fifth of the difference of the two normalized cumulative distributions through $k+1$, up to $O(m^{-1/2})$. This is at most $1/5+o(1)$ and tends to $1/5$ at $k=\lfloor19m/8\rfloor+O(1)$ by Chebyshev, since the two means straddle that window. Applying (1) gives

$$
 R(I_n)\sim \frac{C(1)}{100}20^n
 =\begin{cases}1709\cdot20^n & g=0,\\1466\cdot20^n & g=1.\end{cases}
$$

## Width bounds

Number lower gaps from zero. For each $i=0,\ldots,n-1$, use upper gaps unshifted strictly before gap $2i$ and shifted strictly after it. In gap $2i$ place **twelve ones**, which fit inside $X2Y$ in both orders. Choose independently in every other matched gap, retaining all $2n-1$ lower boundary markers.

The leftmost and rightmost embeddings of the lower markers in any such word agree on all those markers. Indeed each ordinary gap has every internal two protected by short prefixes and suffixes as above, and the twelve-letter gap has no two. Hence in a comparison of two constructed words the markers must map to corresponding markers, by composing with an embedding of the bottom. The long gap cannot embed into any ordinary gap, whose letter count is at most eleven. Different long-gap positions are therefore incomparable. This also makes the chosen gap representations unique.

Within position $2i$ the rank polynomial up to translation is $P^iQ^{n-i}$. The $n$ independent variables are in $[0,5]$, so the variance is at most $25n/4$. At least three quarters of the $20^n$ words lie in at most $10\sqrt n+1$ ranks. Taking one largest rank from each of the $n$ positions proves

$$
 w(I_n)\ge \frac{3n\cdot20^n}{4(10\sqrt n+1)}.
$$

For the upper bound freeze the bounded local choices in (1). The remaining $m=n-O(1)$ ordinary factors are 20-element posets and concatenation preserves order. In each factor pair two comparable elements and leave eighteen singleton chains. In the resulting partition into Boolean cubes a uniformly random element sees dimension distributed as $\mathrm{Bin}(m,1/10)$. The average largest-antichain fraction is $O(m^{-1/2})$ by the same concentration argument and Sperner's theorem. Summing over the $O(n)$ possible sections proves $w(I_n)=O(\sqrt n\,20^n)$.

## Sources

1. T. B. Hughes, [Non-Sperner Intervals and Unbounded Exact Deficiency in the Classical Permutation Pattern Poset](https://hexagonmath.org/2612.03234v1), §6.
2. J. P. Smith, [Intervals of Permutations with a Fixed Number of Descents Are Shellable](https://arxiv.org/abs/1405.2560), §2.
3. P. R. W. McNamara and E. Steingrímsson, [On the topology of the permutation pattern poset](https://arxiv.org/abs/1305.5569), §7.
