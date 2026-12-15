# A logarithmic prime budget for independent Wilson rows

**Research date:** 13 December 2026. **Status:** written deductions passed
[independent AI review](2026-12-13-wilson-smooth-density-review.md). No human
review, Lean compilation or axiom audit is claimed.
Exact scalar checks are recorded separately as B3.79. No claim of literature
priority is made.

The open target is the uniform width of a block whose signed factorial rows

$$
W_j=j!(j!+\sigma_j),\qquad \sigma_j\in\lbrace-1,1\rbrace,
$$

are independent in $\mathbb Q^\times/(\mathbb Q^\times)^2$. The earlier
[B3.48–51 argument](2026-12-12-wilson-spacing.md) bounds nonconsecutive smooth
representatives by $(17/40+o(1))H$, giving the width constant
$\sqrt{40/17}$. We replace its large-prime cost by an explicit logarithmic
function. This improves the representative density to $4247/10000$, and
the unrestricted smooth density from $4/9$ to $2211/5000$.

The numerical improvement is small. The reusable part is the complete
selected-variance inequality and the prime-cost certificate, including a proof
that the latter controls all collections of large prime factors.

| Claim | Conclusion | Additional hypothesis |
| --- | --- | --- |
| B3.73 | Selected-variance and logarithmic prime-cost certificate | None |
| B3.74 | Nonconsecutive smooth density at most $4247/10000+o(1)$ | None |
| B3.75 | Unrestricted smooth density at most $2211/5000+o(1)$ | None |
| B3.76 | Full-block independence for $c<\sqrt{10000/4247}$, and the fixed-block sign law | None |
| B3.77 | Full-block independence for $c<\sqrt{20000/4247}$ | Ordinary integer abc, `Brocard.AbcBound` |
| B3.78 | Fixed-spacing independence for $c<\sqrt{5000/2211}$ | None |
| B3.80 | An equality model for the prime-cost lower bound | Abstract resource model, not actual integers |

All asymptotic statements concern sufficiently large starts, without a numerical
onset. The fixed-block prime-density conclusion fixes the block **before**
taking the prime limit. These statements do not exclude an individual new
Brown index.

## 1. Uniform arithmetic inputs

Fix $c>1$, put $H=\lfloor c\sqrt N\rfloor$, and let $I$ be an
interval of $M$ consecutive integers inside $(N,N+H]$, where
$M/H\ge\delta>0$ for a fixed $\delta$. A number is $H$-smooth if all
its prime divisors are at most $H$. All error terms are uniform over these
intervals and their selected subsets.

Write $\mathbb E$ for the uniform average on $I$, and define

$$
T(n)=\sum_{p\le H}\frac{v_p(n)\log p}{\log H},\qquad
U(n)=\sum_{p\le\sqrt H,\ p\mid n}\frac{\log p}{\log H}.
\tag{1}
$$

The sums are over primes. On an $H$-smooth number in $I$,
$T(n)=\log n/\log H=2+o(1)$. Also $0\le U\le T$, and the calculations
from [the independence note, §3.1](2026-12-12-wilson-independence.md#31-a-uniform-estimate-for-nonconsecutive-smooth-integers)
give

$$
\mathbb ET=1+o(1),\qquad \mathbb EU=\tfrac12+o(1),\qquad
\mathbb E(U-\mathbb EU)^2=\tfrac18+o(1).
\tag{2}
$$

For every fixed nonzero integer $d$, with cyclic indexing of $I$,

$$
\mathbb E[(U(n)-\mathbb EU)(U(n+d)-\mathbb EU)]=o(1).
\tag{3}
$$

Indeed, simultaneous divisibility by distinct primes $p,q\le\sqrt H$
has frequency $1/(pq)+O(1/M)$, by the Chinese remainder theorem. The total
rounding error is $O(\pi(\sqrt H)^2/M)=o(1)$. At a nonzero fixed shift
equal-prime terms coincide only when the prime divides the shift, contributing
$o(1)$. At shift zero the diagonal variance is
$\sum_{p\le\sqrt H}(\log p)^2/(p\log^2H)=1/8+o(1)$.
The main terms follow by partial summation of the
[prime number theorem, DLMF 27.2.3](https://dlmf.nist.gov/27.2#E3).
Cyclic endpoint changes cost $o(1)$, since $U$ is uniformly bounded.

Repeated small prime factors have negligible average contribution:

$$
E_0(n)=\sum_{p\le\sqrt H}(v_p(n)-1) _ +\frac{\log p}{\log H},
\qquad \mathbb E E_0=o(1).
\tag{4}
$$

The prime-power main terms use the convergent sum
$\sum_p\log p/(p(p-1))$, divided by $\log H$. Counting each prime
power with error at most one contributes $o(1)$, as in the computation
for $T$.

Let $a$ indicate a selected smooth set of density $\rho+o(1)$, with
$1/3<\rho<1/2$, and put $X=\mathbb E(aU)$. Since
$(1-a)U\le(1-a)T$,

$$
X\ge X_0+o(1),\qquad X_0=2\rho-\tfrac12.
\tag{5}
$$

A larger selected set can be thinned to $\lfloor\rho M\rfloor$ elements,
preserving smoothness and, when needed, nonconsecutiveness.

## 2. B3.73: an upper bound for the selected second moment

First suppose no two selected integers are consecutive. Deleting at most one
endpoint ensures this also on the cycle. Fix $0\le\lambda<1$, and write

$$
D=1+\lambda^2,\quad L_\lambda=1+\lambda,\quad
A_0=D-L_\lambda^2\rho>0.
$$

For $Z=U-\mathbb EU$, form the absolutely convergent cyclic filter
$V(n)=\sum_{d\ge0}(-\lambda)^d Z(n-d)$. Then
$V(n)+\lambda V(n-1)=Z(n)$, and (2)–(3), first for a fixed truncation
and then for its vanishing tail, imply

$$
\mathbb EV^2=\frac1{8(1-\lambda^2)}+o(1).
\tag{6}
$$

Introduce $\alpha>0$ and the residual

$$
R(n)=V(n)-\alpha(a(n)+\lambda a(n+1)-L_\lambda\mathbb Ea).
$$

Nonconsecutiveness and the filter identity give

$$
\mathbb ER^2=\frac1{8(1-\lambda^2)}+\alpha^2\rho A_0
-2\alpha(X-\rho/2)+o(1).
\tag{7}
$$

At a selected $n$, its neighboring indicators vanish. With
$u=1/2+\alpha A_0$, we have
$R(n)+\lambda R(n-1)=U(n)-u+o(1)$. The pairs $\lbrace n-1,n\rbrace$ attached
to selected positions are disjoint. Cauchy–Schwarz on those pairs yields

$$
\mathbb E[a(U-u)^2]\le D\mathbb ER^2+o(1).
\tag{8}
$$

Expanding around a real number $y>1/2$ proves

$$
\begin{aligned}
\mathbb E[a(U-y)^2]\le{}&
D\left(\frac1{8(1-\lambda^2)}+\alpha^2\rho A_0
-2\alpha(X-\rho/2)\right)\\
&+2(u-y)X+\rho(y^2-u^2)+o(1).
\end{aligned}
\tag{9}
$$

Its coefficient of $X$ is $1-2y-2\alpha L_\lambda^2\rho<0$, so
(5) permits replacement by $X_0$. The resulting quadratic in $\alpha$
is minimized at $\alpha_0=(3\rho-1)/(2\rho A_0)>0$. Define

$$
K(\rho,\lambda)=\frac{D}{8(1-\lambda^2)}
-\frac{L_\lambda^2(3\rho-1)^2}{4A_0}.
\tag{10}
$$

The selected-variance certificate is

$$
\boxed{\mathbb E[a(U-y)^2]\le K(\rho,\lambda)
+(1-2y)(2\rho-1/2)+\rho(y^2-1/4)+o(1).}
\tag{11}
$$

When $\lambda=0$, only the single selected position is used in (8).
No nonconsecutiveness is required. Equivalently, that case follows by
Cauchy–Schwarz on the complement of the selection. This is used in B3.75.

## 3. B3.73: a logarithmic cost for every prime-factor configuration

Choose $1/2<b<1$, and set

$$
L=\log(2b),\qquad B=(1+b+L)/2,\qquad y=2-B,
\qquad A=(B-b)^2.
\tag{12}
$$

Require the explicit side conditions

$$
1<B\le\tfrac54,\qquad B^2<2b.
\tag{13}
$$

They hold for both choices in §4 and imply $y>1/2$. For
$1/2\le t\le1$, put

$$
f(t)=A-(B-t)^2+b\max\lbrace\log(b/t),0\rbrace.
\tag{14}
$$

Equivalently,

$$
f(t)=\begin{cases}
2B(t-b)-(t^2-b^2)-b\log(t/b),&1/2\le t\le b,\\
A-(B-t)^2,&b\le t\le1.
\end{cases}
\tag{15}
$$

This function is nonnegative. It vanishes at $b$. To the left,
$f'(t)=2(B-t-b/(2t))<0$, since
$t+b/(2t)\ge\sqrt{2b}>B$. To the right,
$f'(t)=2(B-t)>0$, since $B>1$.

### The pointwise budget

For every finite list $t_1,\ldots,t_k\in[1/2,1]$, including the empty
list,

$$
\boxed{\left(B-\sum_{i=1}^k t_i\right)^2
\ge A-\sum_{i=1}^k f(t_i).}
\tag{16}
$$

For $k=0$, use $B^2\ge A$. For $k=1$, use (14). For two
factors, remove the positive-part truncation and put
$g(t)=A-(B-t)^2+b\log(b/t)\le f(t)$. The identity
$2B=1+b+\log(2b)$ gives, with $z=2ts/b>0$,

$$
g(t)+g(s)+(B-t-s)^2-A=b(z-1-\log z)\ge0.
\tag{17}
$$

The last step is $\log z\le z-1$. Thus the two-factor case holds
regardless of which pieces of (15) contain the arguments.

For the induction from $k\ge2$, write $S=\sum_{i=1}^k t_i\ge1$
and add $t\ge1/2$. The change in the square is

$$
(B-S-t)^2-(B-S)^2=t(2S-2B+t)\ge t(5/2-2B)\ge0.
$$

Since $f(t)\ge0$, (16) follows for every $k$. Only the first four
cases are needed here, but the complete statement avoids a hidden restriction
on multiplicities.

### Averaging the cost over primes

At a selected smooth integer, list the prime factors in $(\sqrt H,H]$
with multiplicity, and put $t_i=\log p_i/\log H$. By (1) and (4),

$$
U(n)=2-\sum_i t_i+O(E_0(n)+\eta_N),\qquad
\eta_N=\sup_{N<n\le N+H}|\log n/\log H-2|=o(1).
$$

All quantities inside the squares are bounded. Apply (16) and average:

$$
\mathbb E[a(U-y)^2]\ge\rho A-
\mathbb E\sum_{\sqrt H<p\le H}v_p(n)
f\left(\frac{\log p}{\log H}\right)+o(1).
\tag{18}
$$

Removing $a$ from the cost is valid because $f\ge0$. The first-power
terms have limiting measure $dt/t$; higher powers and rounding errors
are $o(1)$. This follows by the prime-power count in §1 and partial
summation of the prime number theorem. Therefore

$$
\boxed{\mathbb E[a(U-y)^2]\ge\rho A-I(b)+o(1),\qquad
I(b)=\int_{1/2}^1f(t)\thinspace\frac{dt}{t}.}
\tag{19}
$$

Integrating the two pieces gives

$$
I(b)=B-\frac38-b(1+L)\log2+\frac b2L^2.
\tag{20}
$$

The cost retains the constraints from configurations with two large factors.
The earlier constant floor for that case paid a larger cost across the entire
prime interval.

## 4. B3.74–75: strict contradictions with rational parameters

Subtract (11) from (19). Equations (12) and (20) simplify the difference to

$$
\mathcal G(\rho,\lambda,b)=\frac{9\rho}4-\frac98
+b(1+L)(\log2-\rho)-\frac b2L^2-K(\rho,\lambda).
\tag{21}
$$

A positive value contradicts selected density $\rho+o(1)$. We use

| Selection | $\rho$ | $\lambda$ | $b$ | Rigorous lower margin |
| --- | ---: | ---: | ---: | ---: |
| No consecutive members | $4247/10000$ | $103/250$ | $171/200$ | $14/1000000$ |
| Arbitrary smooth members | $2211/5000$ | $0$ | $413/500$ | $20/1000000$ |

Consequently, uniformly for the intervals in §1,

$$
|\mathcal R|\le(4247/10000+o(1))M
\tag{22}
$$

for nonconsecutive smooth sets, and

$$
\operatorname{card}\lbrace n\in I:n\text{ is }H\text{-smooth}\rbrace
\le(2211/5000+o(1))M
\tag{23}
$$

without a spacing restriction. These improve $17/40$ and $4/9$,
respectively.

**Exact numerical evidence.** For rational $q>1$, put
$z=(q-1)/(q+1)$. The elementary series bound

$$
2\sum_{j=0}^{m-1}\frac{z^{2j+1}}{2j+1}<\log q<
2\sum_{j=0}^{m-1}\frac{z^{2j+1}}{2j+1}
+\frac{2z^{2m+1}}{(2m+1)(1-z^2)}
\tag{24}
$$

with $m=12$ already verifies (13) and both margins using rational
arithmetic. The first margin is between $0.0000148015503723$ and
$0.0000148015505122$; the second is between $0.0000204932293222$
and $0.0000204932294541$. These decimal intervals are summaries, not
the arithmetic certificate. B3.79 records the independent exact checks and
their reproduction. They certify finite scalar inequalities, not a finite
search in $N$.

## 5. B3.76: independence of every sufficiently late full block

Fix

$$
0<c<\sqrt{10000/4247},\qquad H=\lfloor c\sqrt N\rfloor.
$$

For all sufficiently large $N$, and arbitrary signs $\sigma_j$, the
rows $W_j$, $N\le j\le N+H$, are independent modulo rational squares.

We give the deduction from the
[signed expansion B3.43](2026-12-12-wilson-independence.md). A prime between
$(N+H)/2$ and $N$ has valuation one in each factorial in the block
and valuation zero in each shifted factorial. It forces any purported square
relation to contain an even number $2m$ of rows. The prime exists for
large $N$ by the prime number theorem.

Order the selected indices $j_1<\cdots<j_{2m}$, and apply B3.43 with
$F=j_1!$, ratios $j_i!/j_1!$, and largest ratio $L_\ast$. Successive
ratios exceed 32 for large $N$, and $L_\ast\le(N+H)^H$. Therefore

$$
\log N!<m\big(\log4+H\log(N+H)\big),\qquad
\liminf\frac{mH}{N}\ge1.
\tag{25}
$$

Pair the selected indices in order. Their increment set is the union of
separated runs

$$
\mathcal T=\bigcup_{i=1}^m\lbrace j_{2i-1}+1,\ldots,j_{2i}\rbrace.
$$

Its product has even valuation at every prime at most $N$. When
$H^2>N+H$, a prime in $(H,N]$ can occur in at most one increment,
with valuation one, so it cannot occur at all. Any remaining increment
that is not $H$-smooth must itself be a prime greater than $N$.
There are $o(H)$ such primes uniformly: for each fixed product of small
primes, sieve the interval by its residue classes, then let that fixed
product grow. The resulting upper proportion tends to zero.

Discard the $o(H)$ runs consisting entirely of these exceptional
primes, and choose one smooth representative from every other run.
Representatives in different runs cannot be consecutive. Equation (22)
therefore gives $m\le(4247/10000+o(1))H$. Together with (25), this
would force $1\le(4247/10000)c^2$, a contradiction. When $c\le1$,
enlarge the block to a fixed constant between 1 and the asserted threshold
before applying this proof.

For each fixed independent block of $d$ rows, every prescribed pattern
of Legendre symbols has relative prime density $2^{-d}$, as in B3.47.
Expansion of the pattern indicator leaves one constant term; every other
product is a nonprincipal quadratic character by independence. The prime
number theorem in fixed progressions makes its prime average zero. The
finitely many primes dividing the row product do not affect the density.
For $\sigma_j=-(-1)^j$, the all-negative pattern excludes the candidate
indices $p-1-N-H,\ldots,p-1-N$. This gives no first-prime bound and no
assertion about a block that changes with that prime.

## 6. B3.77: the ordinary-abc extension

**Assume ordinary integer abc, in the precise formulation
`Brocard.AbcBound`.** No numerical constant, effective version, or announced
theorem is used. Under this hypothesis the conclusion of §5 holds for

$$
0<c<\sqrt{20000/4247}.
\tag{26}
$$

Here is the median argument with its constants and dependencies. Put
$\rho=4247/10000$, and let $\mathcal A$ be the selected indices in a
purported square relation. The bound (22), applied on every subinterval of
length comparable to $H$, gives for every fixed $\epsilon>0$, uniformly
over all subintervals $J$,

$$
|\mathcal A\cap J|\le2\rho|J|+\epsilon H
\tag{27}
$$

when $N$ is large. At most two paired runs meet the boundary of $J$;
the other pairs contribute two endpoints and one smooth representative.
The $o(H)$ exceptional prime increments are absorbed in the error. For
intervals shorter than a sufficiently small fixed multiple of $H$, the
trivial endpoint count supplies (27).

A median $j\in\mathcal A$ minimizes the sum of distances. Comparing it
with the midpoint of the full block and integrating the number of selected
indices outside a centered interval, equation (27) gives

$$
\sum_{i\in\mathcal A}|i-j|
\le(\rho/2+O(\epsilon)+o(1))H^2.
\tag{28}
$$

Write $f_i=i!+\sigma_i$, and let $U_j^\ast$ be the product of primes
having valuation exactly one in $f_j$. Ordinary abc applied to the
consecutive integers $j!$ and $f_j$ gives
$\log\operatorname{rad}(f_j)\sim j\log j$. Explicitly, for every fixed
$\gamma>0$, its constant $K_\gamma$ gives

$$
\log\operatorname{rad}(f_j)
\ge\frac{\log j!-\log K_\gamma}{1+\gamma}
-\sum_{p\le j}\log p.
$$

The last sum is $O(j)$. Let $\gamma$ tend to zero after the large-
$N$ limit. Since
$f_j/U_j^\ast\le(f_j/\operatorname{rad}(f_j))^2$, this proves
$\log U_j^\ast\sim j\log j$, uniformly within the block.

Every prime of $f_j$ exceeds $j$. Removing primes that could divide
one of the factorials costs at most $H\log(N+H)$ in logarithmic mass.
For $i\ne j$, a common divisor of $f_i$ and $f_j$ divides the
ratio of the larger factorial to the smaller, plus or minus one. Hence

$$
\log\gcd(f_i,f_j)\le |i-j|\log(N+H)+\log2.
$$

By (28), removing all primes shared with another shifted factorial costs
at most $(\rho/2+O(\epsilon)+o(1))H^2\log(N+H)$. If
$c^2<2/\rho$, choose $\epsilon$ small enough. Positive logarithmic
mass remains from $U_j^\ast$. A surviving prime has valuation one in
exactly one row of the relation, contradicting squareness.

The hypothesis `habc : Brocard.AbcBound` must remain explicit in any formal
statement of this extension. All other results of this note are unconditional.

## 7. B3.78: fixed minimum spacing

Fix a positive integer $s$ and

$$
0<c<\sqrt{5000/2211},\qquad H=\lfloor c\sqrt{sN}\rfloor.
\tag{29}
$$

For all sufficiently large $N$, every subset of $[N,N+H]$ with
minimum spacing at least $s$ gives independent signed Wilson rows.
This is a fixed $s$ statement. The existing growing-spacing theorem
B3.54, with constant $\sqrt3$, is a different result and is unchanged.

Repeat §5. Each paired run has length at least $s$, so
$ms\le|\mathcal T|$. All but $o(H)$ increments are smooth. By (23),

$$
ms\le(2211/5000+o(1))H.
$$

Together with (25) and $H^2/(sN)\to c^2$, this contradicts (29).
If necessary, enlarge $c$ slightly while remaining below the claimed
threshold, so that $H^2>N+H$. For $s=1$, use the stronger full-block
constant in §5.

## 8. B3.80: an equality model and the remaining limits

The proof uses the rational parameters in §4. Floating-point discovery is
unnecessary for replay. For fixed $\rho,\lambda$, the derivative of
the $b$-dependent part of (21) factors as

$$
(L+2)(\log2-\rho-L/2).
$$

Its critical point in the admissible range is $b=2\exp(-2\rho)$.
Numerical optimization of this one-parameter family and the filter places
the separated threshold near $0.424696445$. This is an exploratory
location within the displayed family, not a proof of optimality over possible
methods. The rounded value $4247/10000$ leaves a positive rationally
checked margin.

There is an exact equality model for the **prime-cost lower bound**. Let
$b$ satisfy (13), and let $\rho=\tfrac12\log(2/b)$; equivalently,
$b=2\exp(-2\rho)$. Allow abstract configurations of large-prime logarithms,
with total usage measure at most $dt/t$ on $[1/2,1]$. Use singleton
configurations $t\in[b,1]$, with measure $dt/t$, and paired configurations

$$
\left(t,\frac{b}{2t}\right),\qquad 1/2\le t\le b,
$$

with half-measure $dt/(2t)$. The pair map preserves $dt/t$ and exchanges
the endpoints. This collection uses exactly all the allowed prime measure.
Its total configuration mass is

$$
-\log b+\tfrac12\log(2b)=\tfrac12\log(2/b)=\rho.
$$

Every singleton attains equality in (16), and every pair has product $b/2$
and attains equality in (17). Its mean contribution of the small-prime
weight $2-\sum t_i$ is $2\rho-1/2$. It therefore attains (19) in
this relaxed resource model. Merely adding further consequences of the same
configuration inequalities cannot improve that lower bound. This equality
model is not asserted to come from actual integers and does not realize all
the covariance or nonconsecutiveness constraints.

The work identifies what further information is missing: additional prime
ranges, higher moments, or stronger arithmetic restrictions on the paired
increment runs may improve the estimates. It provides no effective onset,
first-prime estimate for a sign word, moving-block prime law, or exclusion at
every individual factorial index. In particular it does not solve the
Brocard–Ramanujan problem.

## Sources and evidence boundaries

- [B3.43–47 and their proof](2026-12-12-wilson-independence.md): signed
  expansion, prime-coordinate reduction, ordinary-abc median argument, and
  fixed-family sign law.
- [B3.48–51 and their proof](2026-12-12-wilson-spacing.md): the earlier
  $17/40$ and $4/9$ density constants and the spacing reduction.
- [B3.52–54](2026-12-12-wilson-jumps.md): the distinct growing-spacing and
  integer-left-inverse results, which are not strengthened here.
- [NIST DLMF §27.2, equation 27.2.3](https://dlmf.nist.gov/27.2#E3): the prime
  number theorem used through partial summation. The covariance estimates,
  logarithmic budget, integral, and parameter inequalities are proved above.
- B3.79 records independent exact scalar arithmetic, distinct from the
  written proof and from any Lean verification. No large-index scan is used.

The independent review covers the translation from the analytic estimates
to the English statements, as well as the algebra. A formal scalar lemma or
an exact numerical check alone does not formalize the prime number theorem,
the asymptotic moment calculations, or the full Wilson independence theorem.
