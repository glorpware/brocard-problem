# Independent review of the Wilson smooth-density certificate

**Date:** 2026-12-13. **Reviewer:** a separate OpenAI research agent.
**Verdict: passed.** Claims **B3.73--78 and B3.80** pass independent review
of their proofs, quantifiers, and English statements. The finite scalar
inequalities recorded as **B3.79** also pass the independent checks below.
This is an AI review, not human review or a Lean verification. The companion
manuscript was read in full after the independent derivations.

The review covers the candidate argument in
[the smooth-density note](2026-12-13-wilson-smooth-density.md) and its use of
[the independence note](2026-12-12-wilson-independence.md) and
[the spacing note](2026-12-12-wilson-spacing.md). The reviewer independently
rederived the cost inequality, its integral, the optimized residual bound,
and the final margin. Two different exact rational evaluations of logarithms
give positive margins. No failed inference was found in the argument reviewed.

## 1. The logarithmic cost is nonnegative and pays for every list

Put

$$
L=\log(2b),\qquad B=(1+b+L)/2,\qquad y=2-B,
\qquad A=(B-b)^2,
$$

and, for $1/2\le t\le1$, put

$$
f(t)=A-(B-t)^2+b\max\{\log(b/t),0\}.
$$

Both certificates satisfy $1/2<b<1$, $1<B<5/4$, and $B^2<2b$.
Below $b$,

$$
t f'(t)=2Bt-2t^2-b
       =-2(t-B/2)^2+B^2/2-b<0.
$$

Above $b$, $f'(t)=2(B-t)>0$. Since $f(b)=0$, this proves $f(t)\ge0$
on the entire interval, including the point $b$.

For every finite list $t_1,\ldots,t_k\in[1/2,1]$ one has

$$
\left(B-\sum_i t_i\right)^2\ge A-\sum_i f(t_i).                 \tag{R1}
$$

For an empty list, $(B-b)^2\le B^2$ follows from $0<b<2B$.
For one member the inequality follows immediately from the nonnegative
logarithmic term in $f$. For two members $t,u$, the slack is

$$
f(t)+f(u)-A+(B-t-u)^2
 =2tu-b(1+L)
  +b\bigl(\max\{\log(b/t),0\}+\max\{\log(b/u),0\}\bigr).
$$

Replacing the positive-part logarithms with the untruncated logarithms
only decreases this expression. With $z=2tu/b$, the resulting lower
bound is $b(z-1-\log z)\ge0$.

Finally, once there are two members, their sum $S$ is at least one.
Adding another member $t\ge1/2$ changes the square on the left by

$$
t(2S-2B+t)\ge t(5/2-2B)>0.
$$

The corresponding new cost $f(t)$ is nonnegative. This proves induction
to every larger list. In particular the proof does not silently assume
that a smooth integer has at most two large prime factors. Repeated
prime factors are separate entries of the list and are covered as well.

## 2. Passing from the list inequality to a uniform smooth-set bound

Keep $c>1$ fixed and $H=\lfloor c\sqrt N\rfloor$. Let an interval inside
$(N,N+H]$ have length $M\ge\kappa H$, with fixed $\kappa>0$. Use the
weights $T,U$ of the independence note and let $a$ indicate a set of
$H$-smooth members, thinned to density $r+O(1/M)$.

At a selected integer, list every prime factor above $\sqrt H$ with its
multiplicity and put $t_i=\log q_i/\log H$. Then

$$
U-y=B-\sum_i t_i-E(n)+o(1),\qquad
E(n)=\sum_{q\le\sqrt H}(v_q(n)-1)_+\frac{\log q}{\log H}.
$$

The $o(1)$ is uniform, since $\log n/\log H=2+o(1)$ throughout the
block. All quantities inside the squares are bounded there, so their
replacement costs $O(E(n)+o(1))$. The mean of $E$ is $o(1)$.
After applying (R1), nonnegativity of $f$ permits replacing the selected
prime-factor cost by the cost over the entire interval. This gives

$$
\mathbb E[a(U-y)^2]\ge rA-I+o(1),
\qquad I=\int_{1/2}^1\frac{f(t)}t\,dt.                       \tag{R2}
$$

Direct integration, with the logarithmic part supported on $[1/2,b]$,
gives

$$
I=B-\frac38-b(1+L)\log2+\frac b2L^2.                         \tag{R3}
$$

This calculation was checked independently by expanding the polynomial
part first and using $A-B^2=-b(1+L)$.

The uniform error estimates are sufficient. Counting multiples of every
$q^a$ has error at most one. For $T$, their total normalized rounding
error is

$$
O\!\left(\frac{\pi(H)\log(N+H)}{M\log H}\right)=o(1).
$$

The prime-power main terms beyond the first powers are
$O(1/\log H)$. For the cost above $\sqrt H$, the boundedness of $f$
and $t>1/2$ give the same conclusion for unweighted multiplicities.
The first-power cost tends to (R3) by partial summation of the prime
number theorem. None of these estimates assumes a prime number theorem
in intervals of length $\sqrt N$.

## 3. The optimized residual bound

Write

$$
D=1+\lambda^2,\qquad G=(1+\lambda)^2,\qquad A_0=D-Gr,
\qquad X=\mathbb E(aU).
$$

The first moments and $U\le T$ imply $X\ge2r-1/2+o(1)$.
The covariance calculations give
$\mathbb EU=1/2+o(1)$, $\mathbb E(U-\mathbb EU)^2=1/8+o(1)$,
and vanishing covariance at each fixed nonzero shift. For

$$
V(n)=\sum_{d\ge0}(-\lambda)^d(U(n-d)-\mathbb EU),
$$

one therefore has $\mathbb EV^2=1/[8(1-\lambda^2)]+o(1)$.
Uniform boundedness of $U$ justifies the truncation and the subsequent
limit in this infinite sum, including on the finite cycle.

Introduce an arbitrary positive scale $\tau$ into the residual:

$$
R(n)=V(n)-\tau a(n)-\tau\lambda a(n+1)
                 +\tau(1+\lambda)r.
$$

For a cyclically nonconsecutive set, the selected-point identity and
the disjoint pairs $\{n-1,n\}$ give the second-moment upper bound

$$
\begin{split}
\mathbb E[a(U-y)^2]\le {}&
\frac{D}{8(1-\lambda^2)}
+G r^2 A_0\tau^2+G r^2\tau\\
&+(1-2y-2\tau Gr)X+r(y^2-1/4)+o(1).                         \tag{R4}
\end{split}
$$

For $\lambda=0$ the same formula holds for every selected set, without
a nonconsecutiveness assumption: the shift term disappears entirely.

The coefficient of $X$ is strictly negative. Indeed it is
$2B-3-2\tau Gr<-1/2$, using $B<5/4$ and $\tau>0$.
It is consequently valid to substitute $X=2r-1/2$ on the right.
For $A_0>0$ and $r>1/3$, minimizing the resulting quadratic gives

$$
\tau=\frac{3r-1}{2rA_0},\qquad
\mathcal C=\frac D{8(1-\lambda^2)}
             -\frac{G(3r-1)^2}{4A_0}.
$$

Thus (R4) becomes

$$
\mathbb E[a(U-y)^2]
\le\mathcal C+(1-2y)(2r-1/2)+r(y^2-1/4)+o(1).               \tag{R5}
$$

Subtracting (R5) from (R2) and simplifying gives precisely

$$
\Delta=\frac{9r}{4}-\frac98
 +b(1+L)(\log2-r)-\frac b2L^2-\mathcal C.                    \tag{R6}
$$

All signs, the scale optimization, and the substitution direction in
this calculation were independently checked. In particular this is a
scale optimization of a proved upper bound; it does not assume equality
in Cauchy--Schwarz or in the first-moment estimate.

## 4. Two independent exact rational checks

The parameters and some exact checks are:

| Set | $r$ | $\lambda$ | $b$ | $A_0$ | $\tau$ |
|---|---:|---:|---:|---:|---:|
| Nonconsecutive | $4247/10000$ | $103/250$ | $171/200$ | $201875577/625000000$ | $856562500000/857365575519$ |
| Unrestricted | $2211/5000$ | $0$ | $413/500$ | $2789/5000$ | $4082500/6166479$ |

Both checks verify $A_0,\tau>0$, $0\le\lambda<1$, $1/2<b<1$,
$1<B<5/4$, $B^2<2b$, and the negative coefficient of $X$.

**Method one: rational logarithm series.** For $x>1$ set
$z=(x-1)/(x+1)$. The first sixteen terms of

$$
\log x=2\sum_{k\ge0}\frac{z^{2k+1}}{2k+1}
$$

give a lower bound. Adding
$2z^{33}/[33(1-z^2)]$ gives an upper bound. Evaluating (R6) by directed
rational interval operations gives

$$
\frac{14801550}{10^{12}}<\Delta_{\rm nonconsecutive}
                  <\frac{14801551}{10^{12}},
\qquad
\frac{20493229}{10^{12}}<\Delta_{\rm unrestricted}
                  <\frac{20493230}{10^{12}}.
$$

**Method two: rational quadrature, without the logarithm series.**
Integrate $1/x$ on $[1,x_0]$ using 256 equal rational panels. Convexity
of $1/x$ makes the composite midpoint sum a lower bound and the
composite trapezoid sum an upper bound. Inserting these intervals in
the same margin formula gives

$$
\frac{13933}{10^9}<\Delta_{\rm nonconsecutive}
                 <\frac{16248}{10^9},
\qquad
\frac{19724}{10^9}<\Delta_{\rm unrestricted}
                 <\frac{21819}{10^9}.
$$

Both methods prove strict positivity by rational arithmetic alone.
The wider second enclosure is sufficient and independently confirms
the sign of the narrow first one.

Here is the independent review calculation, using only Python's
standard library. It does not import the project certificate code.

```python
from fractions import Fraction as Q


def series_log(x, terms=16):
    z = (x - 1) / (x + 1)
    lo = 2 * sum(
        (z ** (2 * k + 1) / Q(2 * k + 1) for k in range(terms)), Q(0)
    )
    hi = lo + 2 * z ** (2 * terms + 1) / ((2 * terms + 1) * (1 - z * z))
    return lo, hi


def quadrature_log(x, pieces=256):
    h = (x - 1) / pieces
    lo = h * sum(
        (1 / (1 + (Q(i) + Q(1, 2)) * h) for i in range(pieces)), Q(0)
    )
    hi = h * (
        (1 + 1 / x) / 2
        + sum((1 / (1 + i * h) for i in range(1, pieces)), Q(0))
    )
    return lo, hi


parameters = [
    (Q(4247, 10000), Q(103, 250), Q(171, 200)),
    (Q(2211, 5000), Q(0), Q(413, 500)),
]
for log_bounds in (series_log, quadrature_log):
    qlo, qhi = log_bounds(Q(2))
    for r, lam, b in parameters:
        llo, lhi = log_bounds(2 * b)
        blo, bhi = (1 + b + llo) / 2, (1 + b + lhi) / 2
        d, g = 1 + lam * lam, (1 + lam) ** 2
        a0 = d - g * r
        tau = (3 * r - 1) / (2 * r * a0)
        core = d / (8 * (1 - lam * lam)) - g * (3 * r - 1) ** 2 / (4 * a0)
        assert Q(1, 2) < b < 1 and 0 <= lam < 1 and a0 > 0 and tau > 0
        assert 1 < blo and bhi < Q(5, 4) and bhi * bhi < 2 * b
        assert qlo > r and 2 * bhi - 3 - 2 * tau * g * r < 0
        lower = (
            9 * r / 4 - Q(9, 8)
            + b * (1 + llo) * (qlo - r) - b * lhi * lhi / 2 - core
        )
        upper = (
            9 * r / 4 - Q(9, 8)
            + b * (1 + lhi) * (qhi - r) - b * llo * llo / 2 - core
        )
        assert 0 < lower <= upper
```

## 5. Endpoints, covariance, and the Wilson transfer

The foundational uniformity checks also pass. Distinct primes through
$\sqrt H$ give a total second-moment CRT error
$O(\pi(\sqrt H)^2/M)=o(1)$. For a fixed nonzero shift, the equal-prime
terms only involve primes dividing that shift, apart from a vanishing
$1/q^2$ correction. The cyclic correction changes only a bounded
number of bounded entries. Removing one selected endpoint suffices to
make an ordinary nonconsecutive set cyclically nonconsecutive.

For a square relation among the Wilson rows, a prime between
$(N+H)/2$ and $N$ forces an even number of selected rows. Pairing
them in order produces separated increment runs whose product has
even valuation at every prime through $N$. A prime $q>H$ can occur
only once in the entire block, with valuation one, because
$H^2>N+H$. It is therefore forbidden if $q\le N$. If $q>N$, its
multiple in the block must equal $q$ because $N+H<2N$.

These exceptional prime positions are $o(H)$ uniformly, by first
using a fixed finite sieve and then increasing its fixed sieve level.
Every other increment is smooth. Choosing one smooth member from
each possible run gives nonconsecutive representatives; only $o(H)$
runs can fail to supply one. Thus the improved density bound transfers
to the Wilson run count with the claimed error.

The unrestricted density constant applies to the *total length* of
the increment runs for a fixed minimum spacing. This distinction is
necessary: an average gap for the whole family would not constrain
every possible relation support.

The abc transfer also passes. Its selected-row estimate is uniform
on subintervals comparable with $H$; smaller intervals use the trivial
bound. Integration around a median gives the stated $rH^2/2$ distance
budget. Ordinary abc supplies asymptotically full logarithmic mass of
simple prime divisors of either signed shifted factorial. The
common-divisor bound and the removal of primes occurring in another
factorial preserve the strict margin when $c^2r/2<1$.

## 6. B3.80: the equality resource model

The additional equality model in the manuscript also passes. On
$[1/2,b]$, the involution $t\mapsto b/(2t)$ preserves the measure
$dt/t$ and exchanges the endpoints. Giving its paired configurations
the measure $dt/(2t)$ makes their combined usage exactly $dt/t$.
Singletons on $[b,1]$ use the remaining measure exactly. The total
configuration mass is

$$
-\log b+\frac12\log(2b)=\frac12\log(2/b)=r.
$$

Every singleton gives equality in (R1). For each pair, both arguments
are at most $b$ and their product is $b/2$, so no positive-part
truncation is lost and $z=1$ in the pair proof. Each pair also gives
equality. The total large-prime logarithmic weight is
$\int_{1/2}^1t\,dt/t=1/2$, so the model's small-prime first moment is
exactly $2r-1/2$. Consequently it attains the lower bound (R2) at the
stated coupled values of $r,b$.

This is an equality construction for the relaxed prime-resource lower
bound. It is not a construction of integers, and it does not purport
to realize the upper second-moment bound, the shift covariances, or
nonconsecutiveness. The manuscript makes these distinctions. Thus its
limited sharpness conclusion is justified; global optimality of the
method or of the Wilson width is not asserted.

The derivative $(L+2)(\log2-r-L/2)$ and the critical point
$b=2\exp(-2r)$ were independently checked. A separate floating-point
exploration reproduces the stated within-family crossing near
$r=0.424696445$, with $\lambda$ near $0.412072156$. This exploration
is not used in any certified inequality.

## 7. Manuscript and implementation consistency

Both numerical checker implementations were read. The primary program
uses the reduced margin and a positive atanh series. The independent
program uses a different positive logarithm series, evaluates the
original residual before cancellation, and integrates the two cost
pieces separately. Their interval arithmetic, remainder directions,
and parameter checks agree with the reviewed proof. The independent
quadrature check in this review supplies an additional verification
that uses neither logarithm series.

The first twelve-term decimal enclosure should be displayed outward as
$0.0000148015503723<\Delta<0.0000148015505122$. The initially rounded
endpoints were inward at the final displayed decimal. This was a
presentation issue, reported to the author; it does not affect the
strict rational margin or any theorem. The second displayed decimal
enclosure was already outward. The larger rational margins and the
independent enclosures in section 4 are unaffected.

## 8. Scope of the verdict

The two positive margins prove the new uniform asymptotic density
bounds. Combined with the reviewed Wilson reductions, they give the
stated improvements in sufficiently late square-root block widths
and in the fixed-spacing constant. The conditional width keeps
ordinary integer abc explicit.

There is no effective numerical onset, no exclusion of an individual
Brocard index, and no global classification. The prime sign-pattern
density applies after fixing a particular independent block before
taking the prime cutoff to infinity. The review does not justify
uniformity for growing blocks in that prime-density limit. It does
not promote any statement to `formalized`: no pinned Lean build or
axiom audit is part of this review.
