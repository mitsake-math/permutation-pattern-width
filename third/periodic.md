# A persistent relative gain for principal downsets with one descent

Research draft · 23 December 2026

For $N=7n+r$ with $0\le r<7$, $n\ge1$, let $\tau_N$ be the permutation listing the multiples of 7 up to $N$ in increasing order, then all other numbers in increasing order. It has one descent. For a one-descent pattern $\pi$ write $L(\pi)=|\pi|$ and $J(\pi)$ for the position of its descent, or equivalently the length of its first increasing run.

**Theorem F.** In $D(\tau_N)$ let $A_N$ be a largest set obtained by taking the one-descent patterns satisfying

$$
 h\le 8L+19J\le h+7
$$

for one integer $h$. Then $A_N$ is an antichain and

$$
 \lim_{N\to\infty}\frac{|A_N|}{R(D(\tau_N))}
 =\sqrt{\frac{2496}{2135}}=1.0812431045\ldots .
$$

In particular the liminf of the maximum principal width ratio over **each** top length is at least this constant. By [Theorem D](words.md) the supremum for tops with one descent is finite. We do not identify it or assert that this particular band maximizes width.

## 1. A finite example

For $N=56$ the peak is at length 33 with $1\,878\,811$ patterns. Taking $393\le 8L+19J\le400$ gives the following eight groups.

| $L$ | $J$ | Count |
|---:|---:|---:|
|31|8|392848|
|33|7|733566|
|35|6|524206|
|38|5|191459|
|40|4|44435|
|42|3|6497|
|45|2|483|
|47|1|22|
|**Total**| |**1893516**|

This exceeds the largest rank by 14,705. All the counts can be obtained either by the two-polynomial recurrence below or by propagating $(L,J)$ counts along greedy next-letter transitions, keeping track of whether 21 has appeared. Both are implemented.

There is also a direct count for the table. With $n=8,r=0$ each word has the unique form $2^{x_1}1\cdots 2^{x_J}1\,2^z$, all exponents nonnegative. Count the integer vectors with

$$
 z+\sum_i x_i=L-J,\qquad \sum_i x_i>0,\qquad
 \left\lceil z/6\right\rceil+\sum_i\max(1,\lceil x_i/6\rceil)\le8.
$$

The last test counts periods consumed greedily. Even if $x_i=0$ the next one requires a new period. The positive sum is exactly the condition for a 21 subsequence.

## 2. Distinct subwords

The word for $\tau_N$ is $W=(2^6 1)^n2^r$, read in increasing order of value. Its subwords containing 21 correspond bijectively to one-descent patterns, with $J$ counting ones. Indeed the descent forces the split of any occurrence across the two increasing runs. Thus $J$ cannot decrease on going to a larger one-descent pattern. A strict comparison raises $L$ by at least one, so the score increases by at least eight. This proves the antichain claim.

There are $O(N^2)$ subwords without 21, all of the form $1^i2^j$. The corresponding permutations are increasing and give one pattern at each length from zero through $6n+r$, since the maximal number of twos following $i$ ones is $6(n-i)+r$. The polynomial correction is negligible in the limits below. We count all subwords once, irrespective of their occurrence multiplicities.

## 3. Two generating functions and their exponential growth

Give each letter a factor $x$ and each one an extra factor $z$. Let $A,B$ count nonempty subwords ending in 2 and 1. Both start at zero. Appending a host letter 2 replaces $A$ by $x(1+A+B)$ and leaves $B$ unchanged. Every new or old word ending in 2 has a unique predecessor after removing its final letter. A host 1 replaces $B$ by $xz(1+A+B)$. Thus one full period acts by an affine transformation on $(A,B)^T$ with linear part

$$
 M=\begin{pmatrix}
 x^6 & H\\
 xz x^6 & xz(1+H)
 \end{pmatrix},
 \qquad H=x+x^2+\cdots+x^6 .
$$

Its constant column is $(H,xz(1+H))^T$. Sum $1+A+B$ after the $r$ terminal updates to get $F_{n,r}(x,z)$. At $(1,1)$ the Perron eigenvalue is $\rho=4+\sqrt{15}$, strictly larger than the other eigenvalue and than 1. Adjoining the constant coordinate adds only the eigenvalue 1. With $x=e^t,z=e^u$, in a fixed complex neighborhood of zero we obtain

$$
 F_{n,r}(e^t,e^u)=c_r(t,u)\lambda(t,u)^n+O((\rho-\epsilon)^n),
$$

where $\lambda$ is the continued leading eigenvalue and $c_r$ is analytic with $c_r(0,0)>0$. This follows by diagonalizing the three distinct eigenvalues locally. At zero the first affine step gives a strictly positive vector in the two counting coordinates and the final summation is positive on the Perron vector. All estimates can be made uniform over the seven remainders.

For clarity, $\det M=x^7 z$ and $\operatorname{tr}M=x^6+z\sum_{i=1}^7x^i$. Set $c=(7/2,1/2)$, $v=(t,u)$ and

$$
 T(v)=\sum_{a\in\{(6,0),(1,1),\ldots,(7,1)\}}e^{(a-c)\cdot v}.
$$

Then $\log\lambda=c\cdot v+\operatorname{arcosh}(T(v)/2)$ on the branch near zero. Its first two derivatives at zero are

$$
 \mu=\left(\tfrac72+\tfrac{\sqrt{15}}5,\ \tfrac12+\tfrac{\sqrt{15}}{10}\right),\qquad
 \Sigma=\frac{\sqrt{15}}{300}
 \begin{pmatrix}312&-19\\-19&8\end{pmatrix}.
$$

For example the Hessian equals $T''(0)/\sqrt{60}-8T'(0)T'(0)^T/60^{3/2}$. Here $T'$ is a column vector. The negative covariance explains the gain. The variance of $L+aJ$ per period is minimized at $a=19/8$. The weight eight lets us retain eight consecutive integer score values at once.

## 4. A local estimate

For $v=(1,0)$ or $(8,19)$ let $Z=v_1 L+v_2 J$ on uniform distinct subwords, with $J$ now the number of ones, and let $s^2=v^T\Sigma v>0$, $m=v\cdot\mu$. Uniformly in integers $q$,

$$
 \Pr(Z=q)=\frac{\exp(-(q-nm)^2/(2ns^2))}{\sqrt{2\pi n s^2}}+o(n^{-1/2}).
$$

Here are the periodicity and error details. On the Fourier circle put $x=e^{iv_1\theta}, z=e^{iv_2\theta}$. When $x\ne1$ the absolute values of the entries of $M$ are bounded by $M(1,1)$ with a strict inequality in the first row. Positivity of $M(1,1)$ gives a strict spectral-radius bound below $\rho$. When $x=1$ the two rows have phases 1 and $z$. Equality in the spectral-radius bound would require equality in both triangle inequalities on a maximizing eigenvector. Its two components must have the same phase and nonzero magnitudes, forcing $z=1$. Both weight vectors are primitive, so the only equality point in $[-\pi,\pi]$ is zero. The extra affine eigenvalue is 1. On any compact arc away from zero, matrix powers are uniformly exponentially smaller than $\rho^n$, for example by a resolvent integral on a fixed circle of intermediate radius.

Near zero the normalized characteristic function has analytic prefactor $c_r(iv\theta)/c_r(0)=1+O(|\theta|)$ multiplying $\exp(n(im\theta-s^2\theta^2/2+O(|\theta|^3)))$, plus an exponentially small error. After centering and scaling $\theta=y/\sqrt n$ the main term is dominated by $C\exp(-s^2 y^2/4)$ for a sufficiently small fixed neighborhood. Dominated convergence gives $L^1$ convergence to the Gaussian Fourier kernel on the expanding scaled arc. Fourier inversion then gives the displayed estimate uniformly in $q$, since the remaining phase has modulus one.

## 5. Comparing sizes

Write $M_n=F_{n,r}(1,1)$. The maximal length count is asymptotic to $M_n/\sqrt{2\pi n\Sigma_{11}}$. The maximal mass of eight consecutive scores is asymptotic to $8M_n/\sqrt{2\pi n\,v^T\Sigma v}$ for $v=(8,19)$. The local estimate gives the upper bounds, and taking the center nearest the mean gives matching lower bounds. Removing the $O(N^2)$ exceptional subwords and inserting the increasing permutations in the rank count does not affect either equivalent. The squared ratio is

$$
 \frac{64\Sigma_{11}}{(8,19)\Sigma(8,19)^T}
 =\frac{312}{312-19^2/8}=\frac{2496}{2135}.
$$

### Context

The one-descent encoding is the two-run case of J. P. Smith, [Intervals of Permutations with a Fixed Number of Descents Are Shellable](https://arxiv.org/abs/1405.2560), §2. For the original questions see T. B. Hughes, [Non-Sperner Intervals and Unbounded Exact Deficiency in the Classical Permutation Pattern Poset](https://hexagonmath.org/2612.03234v1), §6.
