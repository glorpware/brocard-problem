# How many primes must each Brown neighbor use?

**Informal AI mathematics, 12 December 2026.** The [index](../../INDEX.md)
records the review status. The only numerical inputs about actual solutions
are identified in §2. No part uses abc or the announcement hypotheses.
There is no Lean verification of this supplement.

Let $n\ge4$, $m>0$ be integers with

$$
F=n!=m^2-1=4ab,\qquad a=(m-1)/2,\qquad b=a+1.
$$

Since $m$ is odd, $a,b$ are consecutive positive integers. Write
$e_p=v_p(F)$ and $\omega(d)$ for the number of distinct prime divisors
of $d$. Logarithms in the proofs are natural.

* Section 1 gives an explicit bound for either normalized neighbor $a,b$.
  Section 2 converts it into necessary prime counts at four thresholds.
* If $b=t^2$ for an integer $t\ge2$, the counts for $b$ apply to $t$.
  Sections 3–5 study which primes $t-1,t+1$ must contain. For large $n$
  each outer factor has at least a constant times $\sqrt n/\log n$
  prime divisors $p>\sqrt n$ with $e_p$ odd. This last assertion has
  no numerical onset here.

## 1. A finite bound for any permitted support

For a finite set $S$ of forbidden primes let $q_1<q_2<\cdots$ be the
primes outside $S$, and set

$$
C_k(S)=\prod_{i=1}^k q_i^{\thinspace2/(q_i-1)},\qquad C_0(S)=1.
$$

For each of the following choices of $d,r$, if $k=\omega(d)$ and
$p\nmid d$ for all $p\in S$, then

$$
n<\mathrm e\thinspace C_k(S)^r.                 \tag{1}
$$

| Choice of $d$ | $r$ | Range |
|---|---:|---:|
| Either $a$ or $b$ | 1 | $n\ge4$ |
| Either $t-1$ or $t+1$ when $b=t^2$, $t\ge2$ | 2 | $n\ge100$ |
| $(t\pm1)/2$ on a side with $v_2(t\pm1)=1$ in the same case | 2 | $n\ge100$ |

Indeed $d\mid F$. Summing the floors in Legendre's formula in base $p$
gives $e_p=(n-s_p(n))/(p-1)$ where $s_p(n)$ is the digit sum. Thus
$v_p(d)\le (n-1)/(p-1)$. The function $\log x/(x-1)$ decreases on
$x>1$ since $\log x>1-1/x$. It follows that

$$
d^{2r}\le\left(\prod_{p\mid d}p^{2/(p-1)}\right)^{r(n-1)}
          \le C_k(S)^{r(n-1)}.
$$

For the opposite inequality, integrate the concave logarithm on the
unit intervals centered at $1,\ldots,n$. This gives

$$
\log F\ge\int_{1/2}^{n+1/2}\log u\thinspace du
 = n\log(n/\mathrm e)+\tfrac12\log(2n)
      +(n+\tfrac12)\log(1+1/(2n)).
$$

The last term exceeds $1/2$ by the same logarithm inequality. Hence
$F>n\sqrt{2n/\mathrm e}\thinspace(n/\mathrm e)^{n-1}$.

Now $a\ge2$, so $F\le6d^2$ for either neighbor and
$n\sqrt{2n/\mathrm e}>6$ for $n\ge4$. For an upper square,
$F=4t^2(t-1)(t+1)\le48(t-1)^4$ since $t\le2(t-1)$ and
$t+1\le3(t-1)$. Even after removing one factor of two from an
outer factor we have $F\le768d^4$ and $n\sqrt{2n/\mathrm e}>768$
for $n\ge100$. These comparisons prove (1).

This replaces the multiplier $4$ in
[PRO-08, §8](2026-12-12-pro-08-integral-points.md) by $\mathrm e$.
For either normalized neighbor, two primes give $n<12\mathrm e$, hence $n\le32$.
For any specified finite supporting set the same argument uses that
set's own product. The asymptotic constants of
[R4.7–8](../../branches/R-factor-support.md) and the exact ranking of
blocks at one fixed $n$ in R4.6 answer different questions. Fixed-support
finiteness for $m\pm1$ is also covered by Abderrahim Makki Naciri
(2025), [On the Brocard–Ramanujan equation with 7-free integers and prime
powers](https://doi.org/10.5281/zenodo.16881781), *Integers* 25, A71,
Theorem 1(ii), p. 2.

## 2. Numerical thresholds and their scope

Each cell is an integer $k$ for which the two strict comparisons

$$
\mathrm e\thinspace C_{k-1}(S)^r<n_0<\mathrm e\thinspace C_k(S)^r     \tag{2}
$$

hold. By (1), every indicated $d$ at **any** $n\ge n_0$ needs
$\omega(d)\ge k$. The second comparison tests the limit of (1).
It says nothing about whether $k$ is attainable.

| $n_0$ | $r$ | $S=\varnothing$ | $\lbrace2\rbrace$ | $\lbrace3\rbrace$ | $\lbrace2,3\rbrace$ |
|---:|---:|---:|---:|---:|---:|
| $10^4$ | 1 | 25 | 44 | 39 | 69 |
| $10^4$ | 2 | 5 | 7 | 7 | 11 |
| $10^5$ | 1 | 66 | 117 | 104 | 187 |
| $10^5$ | 2 | 8 | 12 | 11 | 19 |
| $10^6$ | 1 | 175 | 317 | 279 | 510 |
| $10^6$ | 2 | 12 | 20 | 18 | 31 |
| $10^9$ | 1 | 3630 | 6772 | 5948 | 11133 |
| $10^9$ | 2 | 50 | 89 | 78 | 141 |

**Application to a solution outside the three known pairs.** The
registered [P4](../../ai/P4.md) permits the $10^5$ rows. Using instead
the published search [P2.1](../../ai/P2.1.md) permits the $10^9$ rows.
Bruce C. Berndt and William F. Galway (2000),
[On the Brocard–Ramanujan Diophantine Equation](https://doi.org/10.1023/A:1009873805276) $n!+1=m^2$,
*The Ramanujan Journal* 4, 41–42, p. 41 after (2), report only
$4,5,7$ through $10^9$ using forty primes. Neither the published search
nor P4 was rerun for this note. The $10^6$ row is a threshold comparison
in its own right.

Exactly one normalized neighbor contains 2 and exactly one contains 3.
In **even, odd** order the lower bounds from P4 are $(66,187)$
if the two primes go together and $(104,117)$ if they split.
With P2.1 these become $(3630,11133)$ and $(5948,6772)$ respectively.
For the raw neighbors $m\pm1=2d$, add one to $\omega(d)$ precisely
when $d$ is odd.

When $b=t^2$, the $r=1$ counts hold for $\omega(t)=\omega(b)$.
If $t$ is even, both outer factors are odd and each needs 89 primes
with P2.1. At least one omits 3 as well and needs 141. If $t$ is odd,
one outer valuation at 2 equals one. Dividing that factor by two gives
an odd integer, so the original factor needs 90 primes, or 142 if
it also omits 3. The known upper square is $(n,t)=(7,6)$.

The first $r=1$ row includes the three thresholds of
[PRO-04, §7](2026-12-12-pro-04-square-neighbor.md). In
[B8.40–47](../../branches/B-upper-omission.md) the allocation and
local tests concern which blocks are permitted, B8.45 checks the
initial interval, and B8.46–47 use a comparison with $3678^n$.
Here (1) needs no local eligibility test or finite search. Exact
capacities at a single index can be stronger. For example R4.9
requires 26 primes on either side at $n=10000$ alone.

### Reproducing (2)

Run the [script](../../scripts/arithmetic/support_budget.py) and
[tests](../../tests/test_support_budget.py) from the repository root.

~~~sh
python3 -I scripts/arithmetic/support_budget.py
uv run --frozen --offline --no-sync pytest -q tests/test_support_budget.py
~~~

Two integer methods agree on all 32 cells and both boundary primes in
each cell. The largest pair is $117989,117991$. Both methods stop at
118000 and fail if either strict sign cannot be certified.

1. Sieve the primes. For $1\le a/b\le2$ put $z=(a-b)/(a+b)$ and
   sum $2z^j/j$ for odd $j$ through 25, rounding each term down in
   units of $10^{-14}$. This is the series for $\log(a/b)$ obtained
   by integrating $2/(1-z^2)$. The remaining sum is at most
   $2z^{27}/(27(1-z^2))<2\cdot10^{-14}$ since $z\le1/3$.
   Adding 15 units covers all errors. Reduce each integer by a power
   of two and use the same bounds on $\log2$. Round prime costs
   outwards and use bisection on the lower prefix sums to locate
   $1+r\log C_k(S)>\log n_0$. Check the preceding upper sum.
2. Generate primes by trial division. Use
   $2718281<10^6\mathrm e<2718282$, obtained by summing $1/i!$
   through $i=12$ with remaining sum at most $14/(13\cdot13!)$.
   Compute 44 fractional bits of binary logarithms by squaring the
   mantissa in $[1,2)$, recording one and halving when the square
   reaches two. The initial mantissa is exact. Each operation bounds
   it outwards by integer division on a fixed grid with 112 extra
   bits. An unresolved comparison stops the calculation. Enclose
   $\log_2(n_0/\mathrm e)$ using the two rational endpoints and
   subtract $r\log_2(p^2)/(p-1)$ in prime order until the entire
   remaining interval is negative. Require strict positivity before
   that step.

These are computations of the displayed constants. The implication for
the infinite range comes from (1). Neither method searches for solutions.

## 3. The three factors at an upper square

Assume $b=t^2$ with $t\ge2$. All remaining estimates hold at every
sufficiently large such solution, without assuming any sequence exists.
Set $L=\log n$, $Z=L^{3/4}$, $w_p=e_p\log p/n$ and
$M(U)=\sum_{p\in U}w_p$. Use only odd primes $p\le n$ in these sets.

* $Q_j$ consists of $p\mid t$ with $e_p\equiv j\bmod4$, for $j=0,2$.
  Write $H_j$ for the mass of primes in that class **outside** $Q_j$.
* For $s\in\lbrace-1,1\rbrace$ let $R_s$ consist of $p\mid t+s$ with $e_p$ odd.
  We call these primes ramified as in A6.85. Only their valuation
  description is needed here.

Each odd prime $p\le n$ divides exactly one of $t,t-1,t+1$, since the gcd of
the outer factors divides two. Its valuation there is $e_p/2$ in
the middle and $e_p$ outside. In particular $R_-,R_+$ partition the
odd primes of odd valuation. Integral comparison gives
$\log F/n=L-1+o(1)$ and the equation gives
$\log(t+s)/n=\log t/n+o(1)=(L-1)/4+o(1)$.

By [A7.9](../../ai/A7.9.md) with the improvement of
[A7.13](../../ai/A7.13.md), for $h=2,4$ the mass through any
$1\le y\le n$ in each valuation class modulo $h$ is
$(\log y)/h+O(Z)$. Indeed take the band endpoints $0,\log y/L$,
multiply the error $O(L^{-1/4})$ by $\log F/n$ and discard 2 at
cost $O(1)$. The middle uses only even blocks and has mass
$2\log t/n+O(1)$. Subtraction therefore gives

$$
0\le H_0+H_2=O(Z),\qquad M(Q_j)=L/4+O(Z),\qquad
 M(R_s)=L/4+O(Z).                                                \tag{3}
$$

For the last equality remove from $\log(t+s)/n$ the dyadic mass and
at most $H_0+H_2$ in odd primes of even valuation.

In particular, for an absolute $C$,

$$
|Q_j|\ge n\exp(-CZ),\qquad
          |R_s|\ge\sqrt n\exp(-CZ).                              \tag{4}
$$

For $Q_j$ take $h=4$ and for $R_s$ take $h=2$. In either case all
primes of the relevant class through $y=n^{h/4}\exp(-KZ)$ leave a
shortfall of at least $Z$ in (3) for sufficiently large absolute $K$.
Each larger prime contributes at most $L/(y-1)$. Absorb the resulting
factor $Z/L$ by increasing $C$.

For $Q_2$ this quantifies the cardinality part of
[B8.25](../../ai/B8.25.md). Its fixed progression result has a
different scope. For $R_s$ this sharpens the count in
[A6.85](../../ai/A6.85.md) without using its identification of
the two sets by units. The next steps improve the outer count further.

## 4. A pointwise estimate for large primes

Let $D\ge3$ be a sufficiently large fixed constant,
$J=\lfloor L^D\rfloor$, $x=n/(J+1)$. For $n^{1/3}\le y\le x$,
uniformly as $n$ grows, we have

$$
\sum_{\substack{y<p\le n\cr e_p\ {\rm odd}}} w_p
    =\tfrac12\big(\log(n/y)+\gamma-\log2\big)+o(1),             \tag{5}
$$

where $\gamma$ is Euler's constant. For $j=0,2$ and the larger range
$n^{1/3}\le y\le n$ we also have

$$
\sum_{\substack{y<p\le n\cr e_p\equiv j\pmod4}} w_p
    =\tfrac14\log(n/y)+O(1).                                    \tag{6}
$$

We use the deterministic large-prime argument in
[the proof of A7.27, §4](2026-12-11-uniform-law.md), keeping the
constant at the upper end. The sampled estimates there are unnecessary.
For every fixed $B>0$ we use
$\vartheta(u)=\sum_{p\le u}\log p=u+O_B(u/\log^B u)$.
This follows from Daniel R. Johnston and Andrew Yang (2023),
[Some explicit estimates for the error term in the prime number theorem](https://doi.org/10.1016/j.jmaa.2023.127460),
*J. Math. Anal. Appl.* 527, 127460,
[Corollary 1.2 and Table 1](https://arxiv.org/pdf/2204.01980#page=2),
whose first row gives error at most
$9.40u(\log u)^{1.515}\exp(-0.8274\sqrt{\log u})$ for $u\ge2$.

On $(y,x]$ replacing $w_p$ by $\log p/(p-1)$ costs $O(xL/n)=o(1)$
in total by the digit sum formula. Replacing $p-1$ by $p$ then costs
$O((\log y)/y)$. Partial summation with $\vartheta$ and $B=2$
gives total mass $\log(x/y)+o(1)$. Fourier expansion of the class
indicator divides this by $h$ up to $o(1)$ for $h=2,4$.
Indeed all nonconstant frequencies have distance at least $1/4$
from the integers. Apply [A7.8](../../ai/A7.8.md) with both
parameters one, increasing $D$ as needed. Its lower cutoff is
$n^{o(1)}$, the upper one is at least $x$, and the normalization
by $F/4$ leaves odd primes unchanged.

Above $x>\sqrt n$ only $\lfloor n/p\rfloor$ contributes to $e_p$.
The group where it is $i$, $1\le i\le J$, has mass

$$
\frac i n\big(\vartheta(n/i)-\vartheta(n/(i+1))\big)
        =\frac1{i+1}+O(L^{-D-2})
$$

by the same prime number theorem with $B=D+2$. The errors sum to
$o(1)$. Odd $i$ contribute half the harmonic sum through
$\lceil J/2\rceil$, up to $o(1)$. This is
$(\log J+\gamma-\log2)/2+o(1)$, giving (5). Each fixed class modulo
four contributes $(\log J)/4+O(1)$ by grouping four successive terms.
When $y>x$ use the complete groups up to $\lfloor n/y\rfloor-1$
and at most one partial group of bounded mass. This proves (6).

In particular (6) gives $|Q_j|\gg n\exp(-4H_j)/L$. Take
$y=n\exp(-4H_j-K)$ for a sufficiently large absolute constant $K$.
By (3) this exceeds $n^{1/3}$ eventually, and at least one unit of
mass above $y$ remains after omissions. Each block contributes at
most $L/(y-1)$.

## 5. Ramified primes on each outer side

Put $c=\mathrm e^{\gamma+1/2}/2$. For a fixed sign $s$, take any
fixed finite set $T$ of odd primes dividing the **opposite** factor $t-s$.
One may also include 2 when $t$ is odd and $v_2(t-s)=e_2-3$.
Set

$$
\kappa=c\prod_{p\in T}p^{2/(p-1)}.
$$

For every fixed $0\le\lambda<\kappa$, put
$U=\lbrace p\in R_s:p>\lambda\sqrt n\rbrace$. Then

$$
|U|\ \ge\ (\kappa-\lambda-o(1))\frac{\sqrt n}{L},\qquad
 \sum_{p\in U}\log p\ \ge\space
                \left(\frac{\kappa-\lambda}{2}-o(1)\right)\sqrt n.       \tag{7}
$$

The constants are for solutions satisfying the chosen allocation.
One may always use $T=\varnothing$. In particular $c>1$ since
$\gamma\ge1-\log2$ by integral comparison and $\mathrm e^3>16$.
Taking $\lambda=1$ proves the assertion about primes above $\sqrt n$.
Letting $\lambda$ approach $\kappa$ shows that the largest prime of
$R_s$ is at least $(\kappa-o(1))\sqrt n$.
If $t$ is odd, one outer factor has valuation one and the other
$e_2-3$ at 2. Thus the first side can use $\kappa=4c$.
A factor of 3 in the opposite outer factor multiplies $\kappa$ by
three. Having $3\mid t$ gives no such gain.

**Proof.** Write $T_s(y)=M(\lbrace p\in R_s:p>y\rbrace)$. For
$n^{1/3}\le z\le x$ put

$$
G=\frac{\log(t-s)}n-T_{-s}(z)\ge0.
$$

This measures the part of the opposite factor already spent outside
its large ramified primes. For any
$z\le X\le\min(x,c\sqrt n\exp(2G))$, (5) gives, uniformly on
$z\le y\le X$,

$$
T_s(y)\ge\tfrac12\big(\log(n/y)+\gamma-\log2\big)
                 -(L-1)/4+G+o(1)
          \ge\tfrac12\log(X/y)+o(1).
$$

Indeed $T_{-s}(y)\le T_{-s}(z)$. Integrate the inequality and include
the mass at $z$ with coefficient $z-1$. The result is

$$
(z-1)T_s(z)+\int_z^X T_s(y)\thinspace dy
 \ \ge\ \tfrac12\big(X-z-\log(X/z)\big)-o(X).
$$

Each $p\in R_s$ with $p>z$ contributes exactly
$(\min(p,X)-1)w_p$. This is at most both $\log p$ and $\log X$
by $w_p\le\log p/(p-1)$ and the decrease used in §1.

Finally take $z=\max(n^{1/3},\lambda\sqrt n)$. The fixed primes in
$T$ are eventually below $z$. Each odd one occurs in $t-s$ to
exponent $e_p$ and the allowed loss of three at 2 costs $O(1/n)$.
Thus $G\ge\sum_{p\in T}\log p/(p-1)+o(1)$ by the digit formula.
Choose $X=\min(x,c\sqrt n\exp(2G),\kappa\sqrt n)$, so
$X=(\kappa+o(1))\sqrt n>z$ and $\log X=L/2+O(1)$.
The prime bounds give (7), also when $z$ has discarded extra primes
at $\lambda=0$.

### What the omitted blocks cost

The same calculation works with a varying factor. Put

$$
B_s=\frac{t+s}{\prod_{p\in R_s}p^{e_p}}.
$$

Then $\log(B_+B_-)/n=H_0+H_2+v_2(t^2-1)(\log2)/n=O(Z)$ by (3).
Taking $z=n^{1/3}$ gives $G\ge(\log B_{-s})/n$, so we may use
$X=c\sqrt n\thinspace B_{-s}^{2/n}=n^{1/2+o(1)}$ in the integral bound.
Since $z=o(X)$ and $\log X\sim L/2$, we obtain

$$
|R_s|\ge(c-o(1))B_{-s}^{2/n}\frac{\sqrt n}{L},\qquad
 \omega(t)\gg\frac{n}{L(B_+B_-)^{2/n}}.                         \tag{8}
$$

The second bound uses §4 with the smaller of $H_0,H_2$.

For comparison with [PRO-04, §§4 and 11](2026-12-12-pro-04-square-neighbor.md),
take any product $V$ of distinct odd half-blocks $p^{e_p/2}$ with
$e_p$ even that contains the odd part of $t$. The omitted quotient
$V/(t/2^{v_2(t)})$ splits as $d_-d_+$ by assigning each unused
half-block to the outer factor divisible by $p$. Then $d_s^2\mid B_s$.
The multiplier on the opposite side in (8) is at least $d_s^{4/n}$.
The central bound must also account for the even-valuation blocks
left out of $V$ itself.

The estimates do not decide whether the required blocks can actually
form consecutive factors. The unrestricted equation remains open.
