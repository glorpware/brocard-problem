# A character count and an all-height rank estimate

The only other project input is the [bound on repeated squareclasses](2026-12-11-binomial.md). All logarithms are natural. The two outside estimates are PNT and the prime-field Weil bound at a polynomial with distinct linear factors.

## Results

Write $L=\log n$, $M=\log L$. For any fixed $c>0$, $K\ge1$, let $\mathcal Q$ be the set of squarefree integers $d$ such that

$$
1<d\le\exp\negthinspace\left(\frac{cL^2}{2\log 2}\right),\quad
 n/3<p\le n^K\ \ (p\mid d),\quad
 \left(\frac{u}{d}\right)=1
 \ \text{for every prime }u\le n/3 .
$$

Our character count is

$$
|\mathcal Q|\le n^{c+o(1)}. \tag{1}
$$

The condition uses the Jacobi symbol, no mutual coprimality within the set. We use near orthogonality at a much longer interval than the guaranteed run of residues. This avoids any assertion that the least nonresidue of each individual conductor is small.

For integers $m\ge2$ satisfying $n!\mid m^2-1$, and any $A\subseteq\lbrace2,\ldots,n-1\rbrace$, put

$$
H_a=2am+a^2+1,\qquad
 \mathcal D=\lbrace I\subseteq A:\textstyle\prod_{a\in I}H_a\text{ is a square}\rbrace.
$$

This is a binary vector space under symmetric difference. Uniformly in $m,A$,

$$
\dim\mathcal D\le(4\log 2+o(1))\thinspace\frac n{\log n}. \tag{2}
$$

There is no upper bound on the height of $m$ or on $(m^2-1)/n!$. This includes all singleton relations. The same coefficient and denominator $\log n$ hold with numerator $T$ in place of $n$ if $A\subseteq[2,\min(T,n-1)]$, $\log T\sim \theta\log n$ for any fixed $0<\theta\le1$, $T\le n$. In particular the full range has rational squareclass rank $n-2-O(n/\log n)$. For Brown indices themselves the smaller-height estimate in [the shifted probe argument](2026-12-11-probe-rank.md) gives a stronger error. No exclusion of individual Brown indices is claimed.

We use [NIST DLMF §27.2(i), equations 27.2.2–3](https://dlmf.nist.gov/27.2#E3) for PNT and [§27.9, equations 27.9.2–3](https://dlmf.nist.gov/27.9#E2) for quadratic reciprocity and the supplement at 2. Our character sum argument uses the differencing method for smooth squarefree moduli of Graham–Ringrose. For the background, and for the needed Weil bound as explicitly stated, see M.-C. Chang, [Short character sums for composite moduli](https://arxiv.org/pdf/1201.0299#page=6), J. Anal. Math. 123 (2014), [DOI](https://doi.org/10.1007/s11854-014-0012-y), arXiv:1201.0299v2, §1 pp. 6–7, “Weil's Theorem”, and §3 for context. We prove the particular differencing estimate below, with the number of steps depending on $n$.

## Correlations on long intervals

Fix real $b>0$, $0<a<b/\log 2$, $K\ge1$. Suppose

$$
\log X\ge bL^2/M,\qquad 1<q\le\exp(aL^2),
$$

where $q$ is squarefree with all prime factors in $(n/3,n^K]$. For each fixed $A_0>0$ we claim, uniformly in these choices,

$$
X^{-1}\left|\sum_{1\le x\le X}\left(\frac xq\right)\right|
 \ll_{a,b,K,A_0} n^{-A_0}. \tag{3}
$$

We may take integral $X$ throughout, or use intervals containing at most $X$ integers. Choose $0<\delta<1/4$ so that

$$
\frac{a\log 2}{(1-2\delta)b}<1.
$$

If $q<X^{\delta/4}$, periodicity and zero complete sum give (3). Otherwise greedily multiply prime factors until their product $q_0$ first reaches $X^{\delta/4}$. Then $q_0\le X^{\delta/3}$ for all large $n$, since $n^K\le X^{\delta/12}$. Pack the remaining primes greedily into products $q_1,\ldots,q_t\le X^{1-\delta}$. Except possibly the last, each is at least $X^{1-2\delta}$, and

$$
t\le 1+\frac{aM}{(1-2\delta)b},
 \qquad 2^t\ll L^{1-\eta}
$$

for a fixed $\eta>0$. Put $H=\lfloor X^{\delta/2}\rfloor$, so $q_0\le H$, $Hq_i\le X$ for $i\ge1$.

Write $\chi_r(x)=(x/r)$. At a differencing step let $I$ be an interval with at most $X$ integers, $f$ a function of modulus at most 1 and period $q_j$, and $|g|\le1$. Then

$$
\left(\frac{|\sum_{x\in I}f(x)g(x)|}{X}\right)^2
 \le \frac2H+\frac4H\sum_{h=1}^H
 \frac1X\left|\sum_{x\in I\cap(I-hq_j)}
 g(x+h q_j)\overline{g(x)}\right| . \tag{4}
$$

Indeed average the sum over shifts $l q_j$, $1\le l\le H$, using periodicity to fix $f(x)$. Cauchy–Schwarz in $x$ costs at most $2X$ for the union of the shifted intervals. Expand the remaining square, counting $H$ diagonal terms and at most $2H$ ordered pairs at any positive shift difference. This gives (4).

At step $j$, use the factor coming from $\chi_{q_j}$ as $f$, and the rest as $g$. All characters are real and multiplicative, and after previous steps the factor from each remaining prime product is its character at an integral polynomial in $x$, hence periodic. At depth $t$ the argument of $\chi_{q_0}$ is

$$
F_{\bf h}(x)=\prod_{\varepsilon\in\lbrace0,1\rbrace^t}
 (x+\textstyle\sum_i\varepsilon_i h_i q_i),\qquad 1\le h_i\le H .
$$

Let $U_j$ be the mean of the absolute interval sums divided by $X$, over the independent shifts up to step $j$, with $U_0$ the left side of (3). The intervals are the successive intersections in (4), possibly empty. Jensen and (4) give $U_{j-1}^2\le2/H+4U_j$. Hence $U_0\le 8\max(H^{-1},U_t)^{1/2^t}$, by backward induction on $\max(H^{-1},U_j)$ and $\sum_{i\ge1}2^{-i}=1$.

To estimate $U_t$, let $D({\bf h})$ be the product of those $p\mid q_0$ at which some two shifts in $F_{\bf h}$ agree. For each of the other primes the Weil bound for the quadratic character at a product of distinct monic linear factors gives absolute complete sum at most $2^t\sqrt p$. CRT and periodicity, with the trivial estimate at bad primes and an incomplete remainder of length at most $q_0$, give

$$
U_t\le q_0/X+(2^t)^{\omega(q_0)} q_0^{-1/2}
 \mathbb E_{\bf h}\sqrt{D({\bf h})}.
$$

For $d\mid q_0$,

$$
\Pr(d\mid D({\bf h}))\le 2^t\thinspace4^{t\omega(d)}/d.
$$

Indeed at each $p\mid d$ a collision gives one of at most $4^t$ nontrivial homogeneous linear equations over $\mathbf F_p$ in the $h_i$, since $q_i$ is a unit. CRT gives the bound without $2^t$ for uniform residues modulo $d$, and $d\le H$ costs at most 2 per coordinate. When $t=0$ there are no collisions. Thus

$$
\mathbb E\sqrt{D}\le\sum_{d\mid q_0}\sqrt d\Pr(d\mid D)
 \le 2^t\prod_{p\mid q_0}(1+4^t/\sqrt p)=O(2^t).
$$

Here $\omega(q_0)=O(L)$ since $q\le e^{aL^2}$, and $4^t\ll L^2$. Also $(2^t)^{\omega(q_0)}=\exp(O(LM))=X^{o(1)}$. Consequently $U_t\le X^{-\delta/8+o(1)}$, and $(\log X)/2^t\gg L^{1+\eta}/M$ proves (3).

## A common test set

Fix $c'>c$. Choose $b_0,b_1$ and a small $\rho>0$ with

$$
c<b_0<b_1<(1-\rho)c'.
$$

There is an integer $X$ with $\log X\ge b_1 L^2/M$ and a set $S\subseteq[1,X]$ of $n/3$-smooth integers with

$$
|S|\ge X n^{-c'+o(1)}. \tag{5}
$$

Here is an elementary construction. Use $s=\lfloor c'L/M\rfloor$ factors, all primes in $(n^{1-\rho},n/3]$. Their reciprocal sum is bounded below by a positive constant depending on $\rho$, by PNT and partial summation, which give limit $-\log(1-\rho)$. The reciprocal sum of the distinct resulting integers, allowing repeated primes, is at least this constant to the power $s$ divided by $s!$, hence at least $n^{-c'+o(1)}$ since $s\log s=(c'+o(1))L$. There are $O(sL)$ dyadic intervals $(X/2,X]$ meeting the products. Choose one carrying at least the average reciprocal sum. All products exceed $n^{(1-\rho)s}$, and each in the chosen interval contributes at most $2/X$. This proves (5).

For distinct $d,e\in\mathcal Q$ put $r=\gcd(d,e)$, $q=de/r^2$. Then $q>1$ is squarefree, $\log q\le c L^2/\log2$, and $(r,q)=1$. The correlation of $\chi_d,\chi_e$ is the sum of $\chi_q(x){\bf1} _ {(x,r)=1}$. For every fixed $A_0>0$ this is $O(X n^{-A_0})$ on $[1,X]$. Indeed inclusion-exclusion gives at most $2^{\omega(r)}\le n^{C_1}$ sums, with $C_1$ fixed since $r\le d$. For each divisor $v\mid r$ up to $n^{A_0+C_1+2}$ use (3) at length $X/v$, with $b=b_0$, $a=c/\log 2$ and exponent $A_0+C_1+2$, using $\log(X/v)\ge b_0 L^2/M$ for large $n$. Larger $v$ are covered by the trivial estimate $X/v$.

Put $D=|\mathcal Q|$. All the characters equal 1 on $S$, so

$$
|S|D^2\le\sum_{x\le X}\left|\sum_{d\in\mathcal Q}\chi_d(x)\right|^2
 \le XD+O(XD^2 n^{-A_0}).
$$

Taking $A_0>c'+1$, then using (5), gives $D\le n^{c'+o(1)}$. Let $c'$ decrease to $c$ to prove (1).

## Applying the character count to the probe graph

Write $d_a={\rm sf}(H_a)$. For any odd prime $p\le n$, one of the two signs satisfies $m\equiv\epsilon_p\bmod p^{v_p(n!)}$. At 2 take the sign giving $v_2(m-\epsilon_2)\ge v_2(n!)-1$. We have

$$
H_a=(a+\epsilon_p)^2+2a(m-\epsilon_p).
$$

For $5\le p\le n/3$, $t=v_p(a+\epsilon_p)$, one has $\lfloor n/p\rfloor\ge2t+1$. For $t\le1$ use $n\ge3p$, and otherwise $n\ge p^t$, $p^{t-1}\ge2t+1$. Hence $H_a$ has valuation $2t$ and its unit part is a square modulo $p$. For 2 and 3 the same holds for all large $n$, with the unit part even a square modulo 8 at 2, since $v_p(n!)\gg n$ and $t=O(L)$. Thus $d_a$ is squarefree with all prime factors above $n/3$, $d_a\equiv1\bmod8$, and $(d_a/p)=1$ for each odd $p\le n/3$. Quadratic reciprocity gives $(u/d_a)=1$ for every prime $u\le n/3$.

For each $p>n/3$ at most two offsets have $p\mid d_a$. Indeed for $p\le n$ such offsets require $p\mid a+\epsilon_p$ in the range from 1 to $n$. For $p>n$, the congruence $a^2+2ma+1=0\bmod p$ has at most two roots and the offsets are distinct modulo $p$. Join two vertices when both have $p\mid d_a$ for one prime and mark a vertex when it is alone for one prime. Then the permitted subsets of offsets are exactly unions of connected components that contain no mark, by the parity equations. The dimension equals the number of such components. A singleton component without a mark has $d_a=1$, and every such offset gives a singleton.

In an unmarked component every $p\mid d_a$ is paired at some distinct neighbor $b$. If $p\le n$, both $a,b\equiv-\epsilon_p\bmod p$, and if $p>n$, the two distinct roots of the monic quadratic multiply to 1. In either case $p\mid ab-1$. Therefore if all offsets are at most $T\le n$,

$$
d_a\mid\prod_{b\ {\rm adjacent\ to}\ a}(ab-1),\qquad
 \log d_a\le 2\thinspace{\rm deg}(a)\log T, \tag{6}
$$

where degree counts distinct neighbors. In particular every prime factor of $d_a$ here is at most $n^2$.

Fix $c>0$. By (1) with $K=2$, all but at most $n^{c+o(1)}$ nonsquare vertices of unmarked components satisfy

$$
{\rm deg}(a)>\frac{cL^2}{4(\log 2)\log T}.
$$

Indeed all exceptions have $d_a\in\mathcal Q$, and each value $d_a>1$ occurs on at most two vertices, by considering any of its prime factors. Thus there are at most $n^{c+o(1)}$ exceptional nonsingleton components and at most $4(\log 2)|A|\log T/(cL^2)$ others. By [the repeated-class bound](2026-12-11-binomial.md) the number of singleton components is $O(T^{9/10})$, since $\log m\ge\tfrac12\log(n!)\gg nL$. We have proved

$$
\dim\mathcal D \le O(T^{9/10})+ n^{c+o(1)}
       {}+ \frac{4(\log 2)|A|\log T}{cL^2}.
$$

With $T=n$, let $c$ increase to 1 from below. For $\log T\sim\theta L$ let $c$ increase to $\theta$ from below. This proves both forms of (2).

## Scope checks

* In (3) the conditions $a<b/\log2$ and $p\le n^K$ matter. The former keeps the loss $2^t$ below a power $L^{1-\eta}$, while the latter permits splitting the conductor into the required pieces. The pair correlation has up to twice the log conductor of one member of $\mathcal Q$.
* At a bad prime of the terminal polynomial one uses only the trivial bound. The averaging over shifts, including the case of powers repeated modulo small primes, is essential.
* The graph argument for primes below $n$ requires $2\le a\le n-1$ to keep $1\le a+\epsilon_p\le n$. The case $p\mid a-b$ at an internal edge is covered by the congruences to $-\epsilon_p$.
* The singleton case cannot be discarded by the character count since $d=1$ is excluded and can repeat. The analytic part alone bounds the number of nonsingleton unmarked components and their low-degree vertices.
