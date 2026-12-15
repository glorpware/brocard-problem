# N4 continuation — joint law of shift size and gcd

This continuation works at the natural logarithmic scale of **all** positive
representations, and then at the rare small-gcd scale. It uses the exact
factor-pair bijection and local gcd formulas in
[N4.8–N4.12](N4-factorial-gcd-spectrum.md). No abc assumption is needed.

Status: written derivations awaiting a separate hostile referee (heuristic);
the finite comparisons in N4.17 are computed. No new theorem is claimed
formalized. No claim of novelty is made. In particular the related I4 branch
studies coprime splits; the unconditional joint law here is for all divisors,
and the conditional result below transports the sign law to varying gcd strata.

## Setup

Let $n\ge4$, $H=n!/4$, and sample a positive representation $m>t\ge1$ of
$m^2-t^2=n!$ uniformly. Equivalently, choose a divisor $u$ of $H$ uniformly,
set $v=H/u$, and take $m=u+v,t=|v-u|$. As in N4.8, $H$ is nonsquare,
so forgetting the ordering of $u,v$ gives each representation twice.
Let $G=\gcd(m,t)$ and

$$
a_{n,p}=v_p(H),\qquad
b_{n,p}=\frac{a_{n,p}\log p}{2n},\qquad
b_p=\frac{\log p}{2(p-1)}.
$$

Here $b_{n,p}=0$ for $p>n$. All sums indexed by $p$ are over primes.
Write $\mu_n=\mathbb E\log G$ and define the signed, shift, and centered
gcd coordinates

$$
X_n=\frac{\log(v/u)}{2n},\qquad
W_n=\frac1n\log\frac{t}{\sqrt H},\qquad
Y_n=\frac{\log G-\mu_n}{n}.
$$

The sign of $X_n$ depends on the auxiliary ordering; $W_n$ and $Y_n$
do not.

### N4.4 Joint limit at the natural scale

Plain statement: set

$$
\kappa=\frac{\log2+\pi^2/8-1}{4}.
$$

For independent $U_p$ uniform on $[-1,1]$, put

$$
X=\sum_p b_p U_p,\qquad
Y=-\sum_p b_p(|U_p|-1/2).
$$

These centered series converge in $L^2$ and in every finite $L^r$,
$r\ge1$. Then

$$
\mu_n=\tfrac14\log H-\kappa n+o(n),\qquad
\left(W_n,\frac{\log G-\tfrac14\log H}{n}+\kappa\right)
\Longrightarrow (|X|,Y).
$$

In fact the exactly centered pair $(W_n,Y_n)$ admits a coupling converging
in $L^r$ for every fixed $r\ge1$. The limit is dependent and non-Gaussian;
N4.15 establishes its density and N4.14 its moment structure.

Proof idea: uniform divisors are independent uniform exponent allocations,
not sign allocations. Center the absolute exponent difference at each
prime, couple the discrete grids to continuous uniform variables, and
control the nonlinear shift transform even when the two divisors are close.

**Exact mean.** Write $a=a_{n,p}$ and $J_p=v_p(u)$, uniform on
$\lbrace0,\ldots,a\rbrace$ independently. Set $A_p=a-2J_p$. By N4.9

$$
v_p(G)=\frac{a-|A_p|}{2}
  +\mathbf1_{\lbrace p=2,\ 2J_p=a\rbrace}.
$$

For $a=2r$ or $2r+1$ respectively, direct summation gives

$$
\mathbb E|A_p|=\frac{2r(r+1)}{2r+1}\quad\text{or}\quad r+1.
$$

Define $\delta_a=\mathbb E|A_p|-a/2$. Thus $\delta_a=1/2$
for odd $a$ and $a/(2(a+1))$ for even $a$. The exact formula is

$$
\mu_n=\frac14\log H
-\frac12\sum_{p\le n}\delta_{a_{n,p}}\log p
+\frac{\mathbf1_{\lbrace a_{n,2}\text{ even}\rbrace}\log2}{a_{n,2}+1}.
\tag{1}
$$

For each fixed integer $k\ge1$, all primes in
$(n/(k+1),n/k]$ eventually have $p^2>n$, and their factorial
valuation is exactly $k$. The prime number theorem
($\theta(z)=\sum_{p\le z}\log p\sim z$) gives the limiting
normalized log weight of this band as $1/(k(k+1))$.
For any fixed $K$ the omitted primes $p\le n/(K+1)$ contribute at most
$\theta(n/(K+1))/(2n)$ to the normalized sum of $\delta_a\log p$.
Taking $n\to\infty$ first, then $K\to\infty$, proves

$$
\frac1n\sum_{p\le n}\delta_{a_{n,p}}\log p
\longrightarrow
\sum_{k=1}^\infty\frac{\delta_k}{k(k+1)}
=\frac12-\frac12\sum_{r\ge1}\frac1{2r(2r+1)^2}.
$$

The last sum equals $2-\log2-\pi^2/8$: expand its summand as
$1/(2r)-1/(2r+1)-1/(2r+1)^2$, and use the alternating harmonic
series and the odd reciprocal squares. This proves (1)'s asserted
centering constant (approximately $0.23171193$).
The $p=2$ correction in (1) is negligible, not silently discarded
in the finite formula.

**Common probability space and convergence.** Take independent uniform
$V_p\in[0,1)$, and for $p\le n$ put

$$
J_{n,p}=\lfloor(a_{n,p}+1)V_p\rfloor,\quad
U_{n,p}=1-2J_{n,p}/a_{n,p},\quad U_p=1-2V_p.
$$

Every $a_{n,p}$ with $p\le n$ is positive. Each grid variable is
symmetric with mean zero and $|U_{n,p}-U_p|\le2/a_{n,p}$.
Legendre's formula implies $0\le b_{n,p}\le b_p$ and
$b_{n,p}\to b_p$ at fixed $p$. More precisely, the floor-sum
error in $v_p(n!)$ is at most $\lfloor\log_p n\rfloor+2$:
sum the at most $\lfloor\log_p n\rfloor$ fractional parts and
bound the remaining geometric tail by $p/(p-1)\le2$.
The subtraction of 2 at $p=2$ changes the error by at most 2.
Consequently for $p\le n$

$$
|b_{n,p}U_{n,p}-b_pU_p|
 \le d_{n,p}:=(b_p-b_{n,p})+\log p/n
 =O(\log n/n).
$$

For $p>n$ take $d_{n,p}=b_p$. Since $\sum b_p^2<\infty$,
the centered independent series for $X,Y$ exist in $L^2$.
By the PNT, $\pi(n)=O(n/\log n)$ and partial summation gives
$\sum_{p>n}b_p^2=O(\log n/n)$. Thus

$$
\sum_p d_{n,p}^2=O(\log n/n).
\tag{2}
$$

The exact finite coordinates are

$$
X_n=\sum_{p\le n}b_{n,p}U_{n,p},
\quad
Y_n=-\sum_{p\le n}b_{n,p}(|U_{n,p}|-\mathbb E|U_{n,p}|)
 +\frac{\log2}{n}(I_n-\mathbb EI_n),
$$

where $I_n=\mathbf1_{\lbrace2J_{n,2}=a_{n,2}\rbrace}$.
Each difference summand for $X_n-X$ is centered and bounded by
$d_{n,p}$; for $Y_n-Y$ before the last correction it is centered
and bounded by $2d_{n,p}$ by the Lipschitz property of absolute value.

For clarity, a centered random variable bounded by $D$ in absolute
value has $\mathbb E e^{sZ}\le\cosh(sD)\le e^{s^2D^2/2}$:
use the chord bound for the exponential on $[-D,D]$.
Multiplication for independent summands and Fatou along an almost-surely
convergent subsequence of the $L^2$ partial sums give the same bound for
the infinite series. Chernoff and integration of the tail then bound
its $L^r$ norm by $C_r(\sum D_p^2)^{1/2}$ for every fixed $r\ge1$.
This applies both to the limiting series and the coupling errors.
By (2) the norms of $X_n-X$ and $Y_n-Y$ are
$O_r(\sqrt{\log n/n})$, including the bounded correction at 2.

**The shift coordinate is not simply the log-ratio.** Exactly,

$$
W_n=|X_n|+\frac1n\log(1-e^{-2n|X_n|}).
\tag{3}
$$

There is no zero of $X_n$ since $H$ is nonsquare. On
$|X_n|\ge1/n$ the absolute correction in (3) is at most
$-\log(1-e^{-2})/n$. On $|X_n|<1/n$ it is at most
$1/n+\log H/(2n)\le1/n+\tfrac12\log n$, because the integer $t$
is at least one. Conditionally on all exponent allocations except
at 2, $X_n$ lies on a uniform grid of $a_{n,2}+1$ points of
spacing $\log2/n$. At most four grid points are in the latter interval,
and $a_{n,2}+1\ge\lfloor n/2\rfloor-1$.
Its probability is $O(1/n)$, without any independence assumption
about the divisor size. Thus the correction in (3) has $L^r$ norm
$O_r(n^{-1}+\log n/n^{1/r})$. This proves the asserted all-finite-moment
convergence for $(W_n,Y_n)$, with a quantitative bound for exact
centering. The asymptotic centering differs by a deterministic $o(1)$.
It also gives $\log G/(n\log n)\to1/4$ in probability.

### N4.14 Exact finite moment coefficients and limiting dependence

Plain statement: the local signed difference and gcd exponent have explicit
rational moments, including a nonpositive mixed covariance at each prime.
For $n\ge6$, $\operatorname{Cov}(X_n^2,Y_n)<0$.
In the limit,

$$
\mathbb EX^2=\tfrac13\sum_p b_p^2,\quad
\mathbb EY^2=\tfrac1{12}\sum_p b_p^2,\quad
\mathbb E[XY]=0,\quad
\boxed{\operatorname{Cov}(X^2,Y)=-\tfrac1{12}\sum_p b_p^3<0.}
$$

In particular $|X|$ and $Y$ are dependent. By N4.4 the same mixed
covariance is the limit of $\operatorname{Cov}(W_n^2,Y_n)$.
The signed marginal and the centered gcd marginal are not Gaussian.

Proof idea: expand the moments using independent centered summands and
use symmetry to eliminate cross terms; compute the remaining local
uniform moments.

Here are the exact finite formulas. Let $J$ be uniform on $0,\ldots,a$,
$A=a-2J$, $B=(a-|A|)/2$ with the additional central correction
$\mathbf1_{\lbrace2J=a\rbrace}$ only at prime 2. Write $M=\mathbb E|A|$,
$C=a(a+2)/3$ and let $\epsilon$ be one if the correction applies
and $a$ is even, zero otherwise. Then

$$
\mathbb EA=\mathbb E(AB)=0,\quad \mathbb EA^2=C,\quad
\mathbb EB=(a-M)/2+\epsilon/(a+1),
$$

$$
\mathbb EB^2=(a^2-2aM+C)/4+\epsilon.
$$

The correction to $\mathbb EB^2$ is exactly one when active:
the midpoint's squared exponent increases by $a+1$ on one
of $a+1$ equally likely grid points.
Using the sums of first, second and third powers (or the sums of
odd cubes for odd $a$) gives

$$
\operatorname{Cov}(A^2,B)=
\begin{cases}
-2r^2(r+1)^2/[3(2r+1)]-\epsilon C/(a+1),&a=2r,\\
-r(r+1)(r+2)/3,&a=2r+1.
\end{cases}
\tag{4}
$$

For example in the even case $\mathbb E|A|^3= 4r^2(r+1)^2/(2r+1)$; subtract $CM$, then multiply by $-1/2$.
The central correction has $A=0$, so subtracts $\epsilon C/(a+1)$.
In the odd case $\mathbb E|A|^3=(r+1)(2(r+1)^2-1)$
gives the second line. Formula (4) is negative for $a\ge2$
and zero for $a=1$. For independent prime allocations and arbitrary
real weights $w_p$,

$$
\operatorname{Cov}\left((\sum_p w_p A_p)^2,\sum_p w_p B_p\right)
=\sum_p w_p^3\operatorname{Cov}(A_p^2,B_p).
$$

Expansion proves this: off-diagonal terms in the square vanish in
the covariance by $\mathbb EA_p=0$ and independence; diagonal terms
paired with a different prime also vanish. Taking $w_p=\log p$ and
dividing by $4n^3$ proves the finite claim because $a_{n,2}\ge2$
at $n\ge6$.

For the limits use $\mathbb EU^2=1/3$, $\mathbb E|U|=1/2$,
$\mathbb E|U|^3=1/4$, and $\operatorname{Var}(|U|)=1/12$.
Thus $\mathbb E[U^2(|U|-1/2)]=1/12$ and
$\mathbb E[U(|U|-1/2)]=0$. First work with finite partial sums
then pass by the $L^r$ estimates of N4.4. For example the
mixed third moment passes by Hölder with $r=3$. The fourth
cumulants of the two signed marginals are

$$
\mathbb EX^4-3(\mathbb EX^2)^2=-\tfrac{2}{15}\sum_p b_p^4,\qquad
\mathbb EY^4-3(\mathbb EY^2)^2=-\tfrac1{120}\sum_p b_p^4.
$$

They are strictly negative, whereas a centered Gaussian has zero
fourth cumulant. Here $1/2-|U|$ is uniform on $[-1/2,1/2]$.
The folded marginal $|X|$ is also non-Gaussian, being nondegenerate
and supported on the nonnegative half-line. Zero signed covariance
does not imply independence; (4) and its limit identify a particular
negative mixed moment rather than just an informal impression of
dependence.

### N4.15 Analytic and everywhere positive joint density of the signed limit

Plain statement: the law of $(X,Y)$ from N4.4 has a bounded, real-analytic
density $f$ on $\mathbb R^2$ that is strictly positive at every point.
Its characteristic function decays exponentially in the Euclidean norm
of its frequency. The law of $(|X|,Y)$ has the folded density
$2f(x,y)$ on $x>0$, by symmetry in the first coordinate.
No analyticity across the edge of this half-plane is asserted.

Proof idea: use many primes in a frequency-dependent band, where the
projection of each two-dimensional uniform variable has uniformly
positive variance and a small characteristic-function argument.
Split into alternating prime subsequences to prove positivity.

Let $Z=(U,1/2-|U|)$ for a uniform $U\in[-1,1]$.
The covariance matrix of $Z$ is diagonal with entries $1/3,1/12$.
For $h=(s,t)$ let $R=\Vert h\Vert_2$. For a positive coefficient $b$
with $bR\le1/4$ and an independent copy $Z'$,

$$
|\mathbb E e^{i b h\cdot Z}|^2
=\mathbb E\cos(bh\cdot(Z-Z'))
\le1-\frac{b^2R^2}{24}.
\tag{5}
$$

Indeed $\Vert Z\Vert\le\sqrt5/2$, so the cosine argument has absolute
value below one; use $1-\cos x\ge x^2/4$ there and
$\mathbb E[h\cdot(Z-Z')]^2=2\operatorname{Var}(h\cdot Z)\ge R^2/6$.
The cosine inequality follows, for example, by the alternating Taylor
series on $[-1,1]$. Choose a sufficiently large fixed $A>0$.
For $A R\log R<p\le2A R\log R$, as $R\to\infty$ the quantity
$b_p R$ is between two strictly positive constants depending on $A$
and is at most $1/4$. The PNT supplies $\gg_A R$ primes in this band.
Every corresponding factor in (5) is bounded above by a fixed constant
less than one; all other factors have modulus at most one.
Independence and $L^2$ convergence justify taking the product limit,
so $|\phi(h)|\le e^{-cR}$ for all sufficiently large $R$ and some
$c>0$. No effective value of $c$ is claimed.

The integrable characteristic function gives the continuous density
by Fourier inversion, and the same integral with complex arguments
converges normally in a tube $\Vert\operatorname{Im}z\Vert_2<c$.
For example the density conclusion follows by first convolving
the law with a centered Gaussian of covariance $\eta I$,
using the Gaussian Fourier integral, then taking $\eta\downarrow0$
by dominated convergence and weak convergence. This also gives
nonnegativity of the continuous density. Normal convergence of the
Fourier integral, or differentiation under it followed by the
exponential series bound, proves real analyticity.

For positivity, divide the primes into two alternating subsequences.
Each contains at least half the primes of the relevant band minus one,
so the same exponential-decay argument applies separately. Their independent
sums have continuous nonnegative analytic densities $f_1,f_2$.
Each is nonzero somewhere. A nonzero real-analytic function on
$\mathbb R^2$ has zero set of Lebesgue measure zero: choose $(x_0,y_0)$
where it is nonzero, so the zeros of the nonzero one-variable analytic
function $y\mapsto f_j(x_0,y)$ are at most countable; for each other
$y$, zeros of $x\mapsto f_j(x,y)$ are at most countable.
Fubini proves the assertion. It follows that the convolution
$f_1\ast f_2$ is strictly positive at every point, because it integrates
a positive factor against a probability density outside a null set.
The convolution is continuous (bounded continuous densities, dominated
convergence), so it equals $f$ pointwise. The folding formula uses the
symmetry $U_p\mapsto -U_p$ at every prime.

### N4.16 Small-gcd conditioning recovers a different sign law

Plain statement: let $T_n\ge1$ with $\log T_n=o(n)$. Choose any distribution
of admissible gcd values $G_n\le T_n$, and then sample uniformly from the
representations having that gcd. This includes uniform representation sampling
conditioned on any nonempty set of gcds contained in the window.
For independent fair signs $\sigma_p\in\lbrace-1,1\rbrace$ put

$$
Z_\ast=\sum_p b_p\sigma_p.
$$

Then the conditional signed log-ratio converges to $Z_\ast$ in law uniformly
over the stated gcd mixtures; it admits a coupling with $L^2$ error
$O(\sqrt{\log n/n}+\log T_n/n)$. The shift coordinate $W_n$
converges to $|Z_\ast|$ in law. If a statistic $V_n$ of the sampled gcd
has a distributional limit $V$, then $(V_n,W_n)$ converges in law to
the product law of $V$ and $|Z_\ast|$. In particular, for every fixed
$\alpha>0$, under uniform representation sampling conditioned on
$G\le n^\alpha$,

$$
\boxed{
\left(G/n^\alpha,\ W_n\right)
\Longrightarrow \operatorname{Uniform}[0,1]\otimes\mathcal L(|Z_\ast|).
}
\tag{6}
$$

The sign limit differs from the all-divisor limit: the signed variances
are $\mathbb EZ_\ast^2=\sum b_p^2=3\mathbb EX^2$ (equivalently this is a
factor of three for the second raw moments of their absolute values,
not necessarily their variances).

Proof idea: a prescribed gcd leaves a primitive quotient whose whole
prime-power blocks are freely assigned to two factors. Couple these
assignments to the signs of the unmodified $H$; the total loss of
logarithmic weight is at most $2\log g$ before dividing by $2n$.

For admissible $g$, put $L=n!/g^2$ and $K=L$ if $L$ is odd,
$K=L/4$ otherwise. By N4.8 the reduced quotient is either odd or
divisible by eight. When $L$ is odd one necessarily has
$v_2(g)=v_2(n!)/2\ge2$ and hence $K=4H/g^2$ is an integer
divisor of $H$; in the even case $K=H/g^2$ is also a divisor.
(The inequality $v_2(g)\ge2$ follows because $v_2(n!)\ge3$ is even
in the odd-quotient case.) Both satisfy

$$
K\mid H,\qquad 1\le H/K\le g^2.
$$

For coprime factors $A,C$ of $K$ one has $v/u=C/A$ in either parity
case, since $m\pm t$ are common positive multiples of $A,C$.
As before $K$ is nonsquare, so two orientations give each representation
twice. Write $c_{n,p}(g)=v_p(K)\log p/(2n)$. Then

$$
0\le c_{n,p}(g)\le b_{n,p},\qquad
\sum_{p\le n}(b_{n,p}-c_{n,p}(g))
 =\log(H/K)/(2n)\le\log g/n.
\tag{7}
$$

Choose the gcd first and independent fair signs second, assigning each
complete nonzero block to a side. This is exactly the conditional law,
including a uniform auxiliary ordering. With the same signs define
$Z_n(g)=\sum_{p\le n}c_{n,p}(g)\sigma_p$ and
$Z_n(1)=\sum b_{n,p}\sigma_p$. Inequality (7) gives the deterministic
bound $|Z_n(g)-Z_n(1)|\le\log T_n/n$ for every allowed $g$.
The coefficient error in (2) gives the stated $L^2$ convergence of
$Z_n(1)$ to $Z_\ast$. The series $Z_\ast$ exists in $L^2$.

The limit $Z_\ast$ has no atoms. For any finite set of $k$ primes, the
$2^k$ sign sums are distinct: their equality would give a rational linear
relation among the logarithms of distinct primes, contradicting unique
factorization after clearing denominators and exponentiating.
Condition on the independent remainder of the infinite $L^2$ series:
any proposed atom has probability at most $2^{-k}$. Let $k\to\infty$.
By coupling and continuity at zero, for every tolerance one can discard
an event of arbitrarily small limiting probability on which $|Z_n(G_n)|$
is tiny. On the remainder, (3) tends to zero uniformly. This proves
the weak shift law; the $L^r$ rate for (3) under *unconditioned*
uniform divisor sampling is not transferred to small-gcd sampling
without a separate argument.

The common limiting sign variable is independent of the sampled gcd
for each $n$. If $V_n$ converges in law, the pair $(V_n,|Z_\ast|)$
therefore converges to the product law (e.g. by factorization of the
joint characteristic functions). Its second coordinate differs from
$W_n$ by a quantity tending to zero in probability under the coupling.
Slutsky's theorem gives joint convergence. In (6) use N4.12 for the
first marginal; for all fixed $\alpha>0$, $\log(n^\alpha)=o(n)$.
This result uses the distributional law for coprime block signs, but
proves the transport uniformly for mixtures of gcd strata, including
the exceptional parity branch. No I4 claim is assumed.

### N4.17 Finite exact evidence

The independent algorithms in
[the reproduction script](../scripts/side/factorial_gcd_joint.py)
give the following **finite** checks, not proofs of the analytic limits:

| Scope | Checks | Result |
| --- | ---: | --- |
| $1\le a\le2000$, both parity modes | 4,000 rational moment vectors | Direct finite sums agree with the closed formulas (4) and preceding moments |
| Every $4\le n\le24$, all positive representations | 316,712 exact $(g,v/u)$ records | Ordinary gcds of divisor pairs agree with primitive quotient block splits |
| Same range | 42 global rational moment vectors | Actual factor pairs using two formal prime-log weight choices agree with the local products |
| Same range | 3,229 distinct $(n,g)$ strata | Check $K\mid H$ and coefficient-loss bound $H/K\le g^2$ |

The canonical ASCII records are n,g,numerator,denominator followed by
LF, sorted by increasing n, g and rational v/u. The SHA-256 is
75d14e269e649bc4618526db92341975eb6fefdee657d92158ff7c286c512b08.
No floating-point decisions enter this computation. In the global moment
test the formal weights are $1$ and $p$, not approximated logarithms;
these are two exact specializations of the general finite weighted identity.
The direct factor-pair method computes ordinary gcds, not local gcd
exponents. The second method works on primitive quotients and coprime
block assignments, including the odd-quotient case. Three new focused
[regression tests](../tests/test_factorial_gcd_joint.py) passed under
Python 3.13.5.

Reproduce (standard library only):
~~~sh
python3 scripts/side/factorial_gcd_joint.py --local-through 2000 --pairs-through 24
python3 -m pytest -q tests/test_factorial_gcd_joint.py
~~~

### N4.18 Auxiliary scalar weight-loss inequality

Plain statement: if $c\le b$ and $|s|\le1$ for real numbers $b,c,s$,
then $|bs-cs|\le b-c$.

Proof idea: factor out $s$, use $|b-c|=b-c$, and multiply the
absolute-value bound by the nonnegative difference. Summation gives
the deterministic loss estimate in (7) after the valuation reduction.

Lean: Brocard.GcdJoint.weight_loss in
[the auxiliary file](../lean/Brocard/Side/GcdJointWeightLoss.lean).
The declaration passed the pinned project build and axiom audit. It does not formalize the exponent
reduction, coupling, probability laws or analytic statements.

## Relation to Brocard and scope of verification

At $g=1$, (7) is exact with no loss, but the Brocard event is
$t=1$, corresponding to $W_n=-\log H/(2n)\to-\infty$.
It cannot be recovered from a positive density at zero of the
limiting signed coordinate. The limiting law concerns the logarithmic
scale, not exponentially thin factor-gap windows. In particular (6)
is not a probability about whether a given $n$ solves Brocard's equation.
The exact primitive stratum contains $2^{\pi(n)-1}$ representations
at every $n\ge4$, so there is no cardinality obstruction to $t=1$.

Self-audit (not independent referee): checked the factor of two in the
signed coordinate, both parity branches of the quotient, the midpoint
correction at 2, order of limits in (1), centered independent coupling
errors in (2), the unbounded negative log near the diagonal in (3),
and moment convergence before passing mixed moments to the limit.
The proof of positivity uses two independent analytic densities rather
than merely analyticity of one. The conditional statement requires a
nonempty admissible gcd mixture and $\log T_n=o(n)$; it is weak
convergence at the shift scale, not a shrinking-window relative estimate.
The standard prime number theorem was checked against NIST DLMF
[27.2.3](https://dlmf.nist.gov/27.2.E3), with its theta form obtained
by partial summation. The prior N4.12 smooth-number input is inherited
within its fixed-parameter scope. The publisher record for M. Vose,
*The distribution of divisors of N!*, Acta Arith. 50 (1988), 203–209,
[DOI 10.4064/aa-50-2-203-209](https://doi.org/10.4064/aa-50-2-203-209)
was located, but the full text was inaccessible in this run.
It remains a literature lead, not an input. The usual Fourier inversion,
Slutsky, and elementary moment/tail arguments are used as standard results.

The continuation ran on the existing branch at base
80a946db7cfc8344d1e8460202e61efa757c7fb7. The visible branch list
was rechecked; I4 remains distinct except for the sign-law connection
explicitly acknowledged above. This environment had no prior local
checkout, no direct GitHub DNS access, no subagent execution interface,
no pinned Lean toolchain, and no workspace-level AGENTS/rules files.
The connector is used for the file reads and atomic branch update.
The tested Python script and regression test are matched by Git blob hash.
The full repository test suite and Lean audit were not rerun; this is not
the prior run's verification environment. The written results remain
heuristic pending an independent hostile-referee review. N4.17 records
only the executed finite comparisons. No other branch or main is modified.

Next research targets: quantify the rare small-gcd local law at shrinking
log-ratio widths (with the atom barrier respected); determine whether a
uniform arithmetic obstruction, rather than a limit law, can exclude the
specific consecutive factors; and independently referee N4.4 and
N4.14–N4.16. N4.5–N4.7 remain outside this continuation.

The subsequent [dyadic-gap continuation](N4-dyadic-gap-certificates.md)
addresses the absolute-gap obstruction using exact modular block products
and gcd-adaptive residue certificates; the analytic claims above retain
their own evidence statuses.
