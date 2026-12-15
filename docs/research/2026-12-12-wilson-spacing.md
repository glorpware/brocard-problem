# Width and spacing of independent Wilson rows

**PRO-13.** For arbitrary signs $\sigma_j=\pm1$ write
$W_j=j!(j!+\sigma_j)$. Independence means that the product over
every nonempty subset of rows is a nonsquare. The following are
independently AI-reviewed deductions, with no numerical onset.
They strengthen [B3.43–46](2026-12-12-wilson-independence.md), whose
equation and section numbers are used below.

| Rows in $[N,N+H]$ | $H$ | Fixed $c$ allowed for all sufficiently large $N$ |
| --- | --- | --- |
| All | $\lfloor c\sqrt N\rfloor$ | $0<c<\sqrt{40/17}$ |
| All, assuming ordinary integer abc | $\lfloor c\sqrt N\rfloor$ | $0<c<\sqrt{80/17}$ |
| Minimum spacing fixed $s\ge1$ | $\lfloor c\sqrt{sN}\rfloor$ | $0<c<3/2$ |
| Minimum spacing $s\to\infty$, $s\le N^{1-\epsilon}$ for fixed $\epsilon>0$ | $\lfloor c\sqrt{sN}\rfloor$ | $0<c<\sqrt3$ |

In the last two rows the bound applies to each subset with the stated
minimum spacing. A condition on the **mean** of the paired gaps would
have to hold on the support of each alleged relation. A mean computed
only on the whole family would be insufficient for this proof.
See [the two-prime argument](2026-12-12-wilson-jumps.md) for the
extension of the last row to all $s\le N$.

We recall the key constraints. A prime between $(N+H)/2$ and $N$
forces a relation to involve an even number $2m$ of rows when $H=o(N)$.
The signed expansion B3.43 then gives
$\log N!<m(\log 4+H\log(N+H))$, so $\liminf mH/N\ge1$.
Pair the selected indices in order. The increments from $a+1$ to $b$
in each pair $a<b$ form a union $\mathcal T$ of $m$ separated runs.
Its product has even valuation at every prime through $N$. When
$H^2>N+H$, all but $o(H)$ members are $H$-smooth by the argument of
§3 of the independence note.

## 1. A uniform 17/40 bound for nonconsecutive smooth integers

Keep $H=\lfloor c\sqrt N\rfloor$, $c>1$ fixed. Average over any
interval of $M\asymp H$ consecutive integers in $(N,N+H]$.
As in §3.1 of the independence note, let $T$ count the prime factors
through $H$ with multiplicities and $U$ those through $\sqrt H$
without multiplicities, each prime $q$ weighted by $\log q/\log H$.
Thus $\mathbb E T=1+o(1)$, $\mathbb E U=1/2+o(1)$ and $Z=U-\mathbb E U$
satisfies (4), with limiting variance $1/8$ and vanishing covariance
for each fixed nonzero cyclic shift. We use only the prime number
theorem and the elementary moment calculations already given there.

The idea is to preserve the error in the filtered covariance inequality.
On the selected smooth integers this error has to reflect variation in
the contribution of the small primes. There are too few primes above
$\sqrt H$ to give two of them to every selected integer, even counting
multiplicity. A selected integer receiving just one must get considerable
weight from its smaller factors.

### Bounds on the selected second moment

Suppose along a subsequence there are nonconsecutive smooth sets of
density at least $r=17/40$. Thin to $\lfloor rM\rfloor$ elements and,
if needed, remove one endpoint to keep nonconsecutiveness on the cycle.
Let $a$ be this indicator, so $\mathbb E a=r+o(1)$, and put $X=\mathbb E(aU)$.
Since $U\le T$ and $T=2+o(1)$ on the set, we have
$X\ge2r-1/2+o(1)=7/20+o(1)$.

Use $\lambda=2/5$, $D=1+\lambda^2$ and

$$
V(n)=\sum_{d\ge0}(-\lambda)^d Z(n-d),\qquad
 R(n)=V(n)-a(n)-\lambda a(n+1)+(1+\lambda)r .
$$

Then $V(n)+\lambda V(n-1)=Z(n)$, and (4) gives
$\mathbb E V^2=1/(8(1-\lambda^2))+o(1)$ by absolute convergence.
Expanding the square using $a(n)a(n+1)=0$ yields

$$
\mathbb E R^2=\frac1{8(1-\lambda^2)}
   +r(D-(1+\lambda)^2r)-2X+r+o(1).
$$

At a selected $n$ we have $R(n)+\lambda R(n-1)=U(n)-u+o(1)$, with
$u=1/2+D-(1+\lambda)^2r=827/1000$. The pairs $\lbrace n-1,n\rbrace$ are disjoint.
Cauchy–Schwarz therefore bounds $\mathbb E[a(U-u)^2]\le D\mathbb E R^2+o(1)$.
For $y=2/3$, expanding at $u$ gives

$$
\mathbb E[a(U-y)^2]\le
 D\left(\frac1{8(1-\lambda^2)}+r(D-(1+\lambda)^2r)-2X+r\right)
 +2(u-y)X+r(y^2-u^2)+o(1)
 \le\frac{63711761}{2520000000}+o(1)<\frac{26}{1000}
$$

eventually, using $X\ge7/20+o(1)$ since its coefficient is negative.

For the reverse inequality let $t_q=\log q/\log H$ for primes $q$.
Take $b=17/20$ and $A=(2-y-b)^2=841/3600$.
Let $k$ count the prime factors in $(\sqrt H,H]$ with multiplicity.
On each selected integer,

$$
(U-y)^2\ \ge\ (2-k)A
 -\sum_{\sqrt H<q\le H}v_q(n)\big[A-(2-y-t_q)^2\big] _ +
 -O(E(n)+\eta_N),
$$

where $E(n)=\sum_{q\le\sqrt H}(v_q(n)-1) _ +t_q$ and
$\eta_N=\sup_{N<n\le N+H}|\log n/\log H-2|=o(1)$.
Indeed for $k=0$ use $(2-y)^2\ge2A$. For $k=1$ the first two
terms on the right give $\min(A,(2-y-t_q)^2)$ for the single prime.
Both cases use $U=2-\sum_{\sqrt H<q\le H} v_q(n)t_q+O(E(n)+\eta_N)$
and boundedness. For $k\ge2$ the proposed lower bound is nonpositive.

We have $\mathbb E E(n)=o(1)$ by the same prime-power estimate as for $T$.
Averaging and bounding both prime costs over the entire interval, the
prime number theorem and partial summation give

$$
\mathbb E[a(U-y)^2]\ge
 (2r-\log2)A-\int_b^1\frac{A-(2-y-t)^2}{t}\thinspace dt+o(1).
$$

Indeed $t_q>1/2$ bounds the unweighted prime-power and rounding errors
by twice their weighted counterparts. The first-power sums over
$q$ have measure $dt/t$ in the limit.
The integral is

$$
(A-(2-y)^2)\log(20/17)+2(2-y)(1-b)-(1-b^2)/2.
$$

Using $\log2<694/1000$ and $\log(20/17)>1625/10000$ gives a lower
bound $62689/2400000+o(1)>26/1000$ eventually, a contradiction.
For the log inequalities use
$\log((1+z)/(1-z))=2\sum_{j\ge0}z^{2j+1}/(2j+1)$.
At $z=1/3$ take three terms and bound the tail by
$2z^7/(7(1-z^2))$. At $z=3/37$ take only the first two terms.
Thus the uniform representative bound is $17/40+o(1)$.

For the two logarithm estimates the upper polynomial bound is
$23581/34020$ and the lower partial sum is $8232/50653$.
All the numerical comparisons here are elementary rational inequalities.

### Application to the full block

Choose one smooth member from each run of $\mathcal T$ when possible.
These representatives are nonconsecutive. Thus $m\le(17/40+o(1))H$
and (2) forces $1\le(17/40)c^2$ in the limit. The result for $c\le1$
follows by enlargement. For the conditional extension, the same count
on subintervals replaces the representative bound in §4 of the
independence note. Use $\rho=17/40$ there. Splitting at any endpoint
costs at most one pair. This gives the threshold $\sqrt{2/\rho}$ under
ordinary integer abc. The almost-all estimates of B3.45–46 are unchanged.

## 2. Fixed gaps

For each fixed positive integer $s$ and $H=\lfloor c\sqrt{sN}\rfloor$,
$0<c<3/2$ suffices under the mean paired gap restriction on a relation, hence for
arbitrary subsets with minimum spacing $s$. For $s=1$ the stronger
nonconsecutive representative estimate in §1 supersedes this.

In fact the total number of smooth integers on any interval as in §3.1
is at most $(4/9+o(1))M$ even without requiring nonconsecutiveness.
To see this take a subset of smooth integers of limiting density
$r=4/9$ by thinning if necessary. Write $a$ for its indicator, $X=\mathbb E(aU)\ge2r-1/2+o(1)$ and $y=2/3$. Then by Cauchy–Schwarz on the complement
and (4),

$$
\mathbb E[a(U-y)^2]\le
 3/8-\frac{(1/2-X)^2}{1-r}-2yX+ry^2+o(1)
 \le 103/3240+o(1).
$$

The quadratic decreases for $X\ge2r-1/2$. The lower estimate from
§1, which uses only smoothness, with exactly the same
$y,b,A$ and log bounds, is $2281303/64800000+o(1)$, strictly larger.
This proves the total count.
Now $ms\le|\mathcal T|\le(4/9+o(1))H$, so $mH/N\le(4/9)c^2+o(1)$
contradicts (2). Here we may first increase $c$ to exceed one to keep
$H^2>N+H$ as in the independence note.

## 3. Growing gaps and local averaging

Let $s=s(N)$ be positive integers tending to infinity with
$s\le N^{1-\epsilon}$ for some fixed $\epsilon>0$. Fix $0<c<\sqrt3$.
For $H=\lfloor c\sqrt{sN}\rfloor$, every subset of the signed Wilson
rows from $N$ through $N+H$ whose indices have pairwise distances at
least $s$ is independent for all sufficiently large $N$. The signs in
$j!(j!\pm1)$ are arbitrary. This improves the constant $\sqrt2$ from
using spacing alone in (2). For example $s=\lceil N^{1/2}\rceil$
gives diameter asymptotic to $cN^{3/4}$. It does not assert independence
for the intervening rows.

Suppose along a subsequence a nonempty square relation occurs. Pass to
a further subsequence where $\log s/\log H\to\delta<1$. Then
$\log N/\log H\to\beta=2-\delta$ by the choice of $H$.
Since $H=o(N)$ the same prime-coordinate argument still forces an
even number $2m$ of selected rows, and the same expansion (2) requires
$\liminf mH/N\ge1$. Pair the indices in order. It suffices that the
mean gap across these $m$ pairs is at least $s$.
Their increment set $\mathcal T$ is a union of $m$ runs, with
$ms\le|\mathcal T|\le H$. Write $a=1_{\mathcal T}$, extended by zero,
and $\theta=|\mathcal T|/H$. All but $o(H)$ members are $H$-smooth by
the preceding prime-coordinate test, since $H^2>N+H$ eventually and
the exceptional primes are sparse by the fixed sieve.

Average over $N<n\le N+H$. Use $T$ of §3.1 and for fixed
$0<t<(1+\delta)/2$ put

$$
P=H^t,\qquad U(n)=\sum_{q\le P,\ q\mid n}\frac{\log q}{\log H}
$$

over primes. The identical first moment proof gives $\mathbb E T=1+o(1)$,
$\mathbb E U=t+o(1)$, and smoothness gives
$\mathbb E(aT)=\beta\theta+o(1)$.

We claim $\mathbb E(aU)=t\theta+o(1)$. Choose positive integers
$D\to\infty$ with $D=o(s)$ and $P^2\log H=o(HD)$. This is possible
since $P^2\log H/H=o(s)$, for instance take the integer part of
$\sqrt{s(1+P^2\log H/H)}$. Write
$\overline U(n)=D^{-1}\sum_{d=1}^D U(n+d)$.
Shifting $a$ by $d$ changes at most $2m d$ positions. Since $U$ is
bounded on the enlarged interval by $\log(N+H+D)/\log H=O(1)$,

$$
|\mathbb E(aU)-\mathbb E(a\overline U)|\ll mD/H=o(1).
$$

For completeness the needed large-sieve estimate follows by geometric
sums. Write $e(x)=\exp(2\pi i x)$,
$F(x)=D^{-1}\sum_{d=1}^D e(dx)$ and $w_q=\log q/\log H$.
Expand each divisibility indicator by roots of unity to get

$$
\overline U(n)-\sum_{q\le P}w_q/q
 =\sum_{q\le P}\sum_{h=1}^{q-1}b_{h/q}e(nh/q),\qquad
 b_{h/q}=(w_q/q)F(h/q).
$$

For each prime $q$, orthogonality gives
$\sum_{h=1}^{q-1}|F(h/q)|^2\le q/D$ since for each $d\le D$
at most $1+D/q$ choices of $d'$ satisfy $d'\equiv d\bmod q$,
and the zero frequency contributes one. Thus
$\sum_x|b_x|^2\le D^{-1}\sum_{q\le P}w_q^2/q=O(1/D)$
by $w_q\le1$ and the first moment main sum.

These distinct reduced frequencies have circular separation at least
$P^{-2}$. Off-diagonal geometric sums satisfy
$|\mathbb E e(n(x-y))|\le1/(2H\Vert x-y\Vert)$, with $\Vert\cdot\Vert$ distance
to the nearest integer. From each $x$, ordering the other frequencies
on each side around the circle bounds the sum of these estimates by
$O(P^2\log H/H)$ by harmonic summation. Expanding the mean square and
using $2|b_x b_y|\le|b_x|^2+|b_y|^2$ gives

$$
\mathbb E\left|\overline U-\sum_{q\le P}w_q/q\right|^2
 \ll (1+P^2\log H/H)\sum_x|b_x|^2=o(1).
$$

The main sum tends to $t$, proving the claim by Cauchy–Schwarz.

Now $U\le T$ gives
$1+o(1)\ge\beta\theta+t(1-\theta)+o(1)$.
Thus $\limsup\theta\le (1-t)/(\beta-t)$. Letting $t$ increase to
$(1+\delta)/2$ gives $\limsup\theta\le1/3$ since $\beta=2-\delta$.
But $mH/N\le\theta H^2/(sN)$ has limsup at most $c^2/3<1$,
contradicting (2).

## Sources and scope

The [independence note](2026-12-12-wilson-independence.md) gives the
preliminary lemmas, the abc hypothesis and the fixed-family consequence
for varying primes. The prime number theorem is used in the form
[NIST DLMF §27.2(i), (27.2.3)](https://dlmf.nist.gov/27.2#E3).
The estimate on separated frequencies in §3 is proved above.
