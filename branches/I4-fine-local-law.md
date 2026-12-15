# I4 continuation — Fine local laws and arbitrary prime-prefix assignments

Date: 2026-12-09. Parent: 8d48a17725817c8266d0c225bf225751458cbe76.
This is a written-proof draft extending [the I4 study](I4-random-coprime-splits.md).
No new claim is marked derived/formalized in the registry: independent
referee agents, the local repository checkout, and the pinned Lean toolchain
are unavailable in this session. The written proofs below have been
self-checked, not independently refereed. All conclusions are unconditional;
no RH or abc is used. No priority claim is made.

## 1. Statements

Use the ordered uniform coprime split of $N_n=n!/4$ and the normalized
logarithmic ratio $X_n=\log(v/u)/n$ from I4.4. Write $b_{n,p}$ for its
prime weights, $X$ for the limit, $f$ for its positive bounded analytic
density, and $\phi_n(t)=\prod_{p\le n}\cos(tb_{n,p})$.
Let $L=\log n$ and, for $n$ sufficiently large, put

$$
Q_n=L^{3/2}/\sqrt{\log L},\qquad \tau_\ast = 133.66^{-1/2}.
$$

**Fine local law.** Fix $0<\tau<\tau_\ast$. Put $T_n=\exp(\tau Q_n)$.
If $w_n>0$, $w_n\to0$, and $w_nT_n\to\infty$, then

$$
\sup_{x\in\mathbb R}\left|
\frac{\Pr(x<X_n\le x+w_n)}{w_n}-f(x)\right|\longrightarrow0.
$$

In particular, this proves the fixed $0<b<3/2$ width range
$w_n\ge \exp(-(\log n)^b)$ of R4.3 for the normalized variable.
More precisely it covers $w_n\ge\exp(-\kappa Q_n)$ for every fixed
$0<\kappa<\tau_\ast$. Endpoints can also be included or omitted; the smoothing
argument below bounds the discrepancy uniformly for all such intervals.

**Terminal-band targeting.** For each fixed $0<a<1/2$ and
$0<\kappa<\tau_\ast$, all sufficiently large $n$ have the following property:
every real $x\in[-a,a]$ is approximated within $\exp(-\kappa Q_n)$ by a
signed sum of the weights of primes in $(\lfloor n/2\rfloor,2\lfloor n/2\rfloor]$.
These prime blocks have exponent one. The threshold in $n$ is uniform in $x$.

**Sharp prefix threshold with fine completion.** Let

$$
c_\ast=\exp(\gamma-1/2)\simeq1.08027503.
$$

For any fixed $0<c<c_\ast$ and $0<\kappa<\tau_\ast$, every assignment of all
prime-power blocks with $p\le c\sqrt n$ to the two factors extends, for all
sufficiently large $n$, to an ordered coprime split with

$$
|X_n|\le \exp(-\kappa Q_n).
$$

For every fixed $c>c_\ast$ there are assignments (all those blocks to one
factor) for which every completion satisfies

$$
|X_n|\ge 2\log(c/c_\ast)+o(1).
$$

The boundary $c=c_\ast$ is not decided. This strengthens the mass-capacity
heuristic R4.4: the positive side is a construction by existence of a
terminal-band sum, not only an inequality of total available weights.

These statements do not decide the Brocard unit-gap event.

## 2. Published inputs and frequency conventions

The principal input beyond I4 is Kevin Ford, *Vinogradov's Integral and
Bounds for the Riemann Zeta Function*, Proc. London Math. Soc. (3) 85
(2002), 565–633, DOI [10.1112/S0024611502013655](https://doi.org/10.1112/S0024611502013655).
[Author's full text, p. 4, Theorem 2](https://www.ford126.web.illinois.edu/wwwpapers/zetabd.pdf#page=4)
was inspected visually; for integers $M\ge2$ and real $s\ge M$ it gives

$$
\left|\sum_{M<m\le 2M}m^{is}\right|
\le 9.463M\exp\left(-\frac{(\log M)^3}{133.66(\log s)^2}\right). \tag{1}
$$

The paper states the estimate for $(m+u)^{-is}$ with $0<u\le1$ and
partial upper endpoint at most $2M$; take $u\downarrow0$ in the finite
sum and complex conjugate. It is an integer sum, not a prime sum.
For the prefix constant we also use the PNT with its classical error
term (Ford, author text p. 2, item (ii), gives a stronger version),
and [DLMF 25.2.4](https://dlmf.nist.gov/25.2.E4) for the Laurent
expansion of zeta at 1. The ordinary PNT and Stirling formula are
as in I4.6. Only these statements and their relevant adjacent text
are claimed as inspected, not the entirety of Ford's proof.

All characteristic functions use the convention $\mathbb E e^{itX}$.
Distance to the nearest multiple of $\pi$ is denoted $d_\pi$; distance
to the nearest integer is denoted $\Vert\cdot\Vert_{\mathbb R/\mathbb Z}$.

## 3. Nonresonance of terminal-band prime phases

Let $M=\lfloor n/2\rfloor$ and $B=\lbrace p:M<p\le2M,\ p\text{ prime}\rbrace$.
Each such prime exceeds $n/2$ and is at most $n$; for large $n$ its
factorial exponent is one. If $n$ is odd, the possible additional
prime $n$ is simply not used in $B$. By the PNT,
$|B|\sim n/(2L)$.

We prove, uniformly for

$$
n/(100L)\le |t|\le T_n,
$$

that at least $n/(4L)$ primes of $B$ satisfy

$$
d_\pi(t\log p/n)\ge c_0/L^2 \tag{2}
$$

for an absolute $c_0>0$ and all sufficiently large $n$ (depending
on $\tau$). It suffices to consider positive $t$.

### 3.1 Intermediate frequencies: count all integers

For $n/(100L)\le t\le n^{3/2}$ set $\alpha=t/n$ and
$r=\min(\alpha,1)/(1000 L)$. The phase $\alpha\log x$ on
$(M,2M]$ has range length $\alpha\log 2$. The inverse image of
distance at most $r$ from a multiple of $\pi$ consists of at most
$\alpha+2$ intervals, each of length at most $2rn/\alpha$:
the derivative is at least $\alpha/n$. The number of integers
in these intervals is at most

$$
(\alpha+2)(2rn/\alpha+1)
\le 6n/(1000 L)+\alpha+2.
$$

Here $(\alpha+2)\min(\alpha,1)/\alpha\le3$, and
$\alpha\le\sqrt n=o(n/L)$. Thus at most $(0.006+o(1))n/L$
integers are bad. In particular the same upper bound holds for
bad primes, without any theorem on primes in short intervals.
Subtract from $|B|\sim n/(2L)$; at least $n/(4L)$ primes are good.
Also $r\ge 1/(100000L^2)$ eventually.

### 3.2 High frequencies: Fejer majorization and Ford's integer sum

For $n^{3/2}\le t\le T_n$, take $H=\lceil100L\rceil$. Define

$$
F_H(z)=H^{-1}\left|\sum_{j=0}^{H-1}e^{2\pi ijz}\right|^2
=1+2\sum_{h=1}^{H-1}(1-h/H)\cos(2\pi hz).
$$

For $\Vert z\Vert_{\mathbb R/\mathbb Z}\le1/(2H)$, the sine formula and
$|\sin\pi H z|\ge 2H\Vert z\Vert$, $|\sin\pi z|\le\pi\Vert z\Vert$ give
$F_H(z)\ge4H/\pi^2$, including the value at integers by continuity.

Take $z_m=t\log m/(\pi n)$ for $M<m\le2M$. The number of integers
with $d_\pi(t\log m/n)\le\pi/(2H)$ is at most

$$
\frac{\pi^2}{4H}\left(M+2\sum_{h=1}^{H-1}|S_h|\right),
\qquad S_h=\sum_{M<m\le2M}m^{2iht/n}. \tag{3}
$$

We show $\max_{h<H}|S_h|=o(n/L)$ uniformly in the indicated $t$.
Put $s=2ht/n\ge2\sqrt n$.

If $s<M$, write $z_m'=e^{is\log m}$ and
$\Delta_m=s\log(1+1/m)\in[s/(2M+1),1]$. The increments decrease,
and $q_m=(e^{i\Delta_m}-1)^{-1}$ has constant real part $-1/2$
and monotone imaginary part $-\tfrac12\cot(\Delta_m/2)$.
Using $z_m'=q_m(z_{m+1}'-z_m')$ and telescoping by parts bounds
the sum by the two endpoint magnitudes plus total variation of
$q_m$, all $O(M/s)$. This is $O(\sqrt n)=o(n/L)$.
The possible extra term at $2M+1$ only occurs in the endpoint
expression, which has modulus one.

If $s\ge M$, (1) applies. Uniformly in the range

$$
\log s\le \tau Q_n+O(\log L),\qquad
\frac{(\log M)^3}{133.66(\log s)^2}
\ge \left(\frac1{133.66\tau^2}+o(1)\right)\log L.
$$

Because $\tau<\tau_\ast$, the coefficient exceeds one by a fixed
positive amount. Hence (1) gives $o(n/L)$, as required.

In (3) the main term is at most $(\pi^2/800+o(1))n/L$,
and the sum term is $o(n/L)$ after division by $H$.
The same bad-count bound applies to primes. Again at least
$n/(4L)$ primes are good, and $\pi/(2H)\gg 1/L\gg1/L^2$.
Together with section 3.1 this proves (2). This step is the
reason for the $3/2$ exponent: the Ford saving must dominate
$1/L$, and $\log s$ may be as large as a constant times
$L^{3/2}/\sqrt{\log L}$.

For a phase with distance $d$ to $\pi\mathbb Z$,
$|\cos(\text{phase})|\le e^{-d^2/2}$ for $0\le d\le\pi/2$.
Discarding all other factors yields

$$
|\phi_n(t)|\le \exp(-C n/L^5)
\quad(n/(100L)\le |t|\le T_n), \tag{4}
$$

for an absolute $C>0$ once $n$ is sufficiently large for (2).
In particular $T_n\exp(-C n/L^5)\to0$. No estimate on
frequencies beyond $T_n$ is asserted.

## 4. Lower frequencies

For $t$ sufficiently large and $t\le n/(100L)$, put $y=4t\log t$.
Then $2y\le n$ eventually (indeed $\log t\le L$). For primes
$y<p\le2y$, the I4 inequalities and $\lfloor n/p\rfloor\ge n/(2p)$
give

$$
\frac{\log p}{2p}\le b_{n,p}\le \frac{\log p}{p-1}.
$$

Thus $tb_{n,p}\ge1/16$ and $tb_{n,p}\le1/2$ for all sufficiently
large $t$, uniformly in $n$ in this range. The PNT gives
$\operatorname{card}\lbrace p:y<p\le2y\rbrace\gg y/\log y\gg t$, with absolute constants.
This proves $|\phi_n(t)|\le e^{-c_1 t}$ on that range for a
fixed $c_1>0$. The same holds at negative $t$ by symmetry.
At bounded frequencies use the trivial bound one.

Combining with (4) and pointwise $\phi_n\to\phi$ from I4.4,
we obtain

$$
\int_{\mathbb R}|\mathbf1_{[-T_n,T_n]}(t)\phi_n(t)-\phi(t)|\thinspace dt
\longrightarrow0. \tag{5}
$$

For clarity, split at a fixed large $A$, use dominated convergence
on $[-A,A]$, the exponential majorant between $A$ and $n/(100L)$,
and (4) up to $T_n$. The limiting tail of $\phi$ is integrable by
I4.4. First let $n\to\infty$, then $A\to\infty$. This avoids
assuming an integrable characteristic function for the discrete
finite distribution over the entire real line.

## 5. Removing the smoothing: uniform interval estimates

Here is a reusable smoothing lemma. Suppose a probability law $\mu$
has characteristic function $\chi$, and
$\int_{-T}^T|\chi(t)|\thinspace dt\le A$ for $T>0$. Take the nonnegative
probability density

$$
K(x)=c_K(\sin(x/4)/(x/4))^4,
$$

with the value at zero defined by continuity. Its Fourier transform
vanishes outside $[-1,1]$: the sinc factor is the characteristic
function of a uniform variable on $[-1/4,1/4]$, and the fourth power
corresponds to the convolution of four such uniform laws. Fourier
inversion gives the asserted support under the convention above.
Also $K$ is bounded below by a positive constant on $[-1,1]$
and has finite first absolute moment. Put $K_T(x)=T K(Tx)$.

The smoothed density $g_T=\mu\ast K_T$ has supremum at most $A/(2\pi)$
by Fourier inversion and $|\widehat K|\le1$.
Since $K_T(x-y)\ge c T$ if $|x-y|\le1/T$,

$$
\sup_x \mu([x-1/T,x+1/T])\ll A/T.
$$

Covering any interval of length $2d$ by at most $2Td+2$ such
intervals shows its mass is $O(A(d+1/T))$.
Let $U$ be independent with density $K_T$. For any interval $I$,
the indicators of $Y\in I$ and $Y+U\in I$ can differ only within
distance $|U|$ of an endpoint, for $Y$ of law $\mu$. Averaging the
mass bound over $U$ and using $\mathbb E|U|=O(1/T)$ gives

$$
\sup_I|\mu(I)-\int_I g_T(x)\thinspace dx|\ll A/T. \tag{6}
$$

The estimate includes any convention for the endpoints, since closed
tolerance intervals were used.

For $\mu=\mathcal L(X_n)$ and $T=T_n$, (5) gives bounded $A$
uniformly in $n$. Also
$\widehat K(t/T_n)\to1$ at fixed $t$, with modulus at most one.
Using (5), dominated convergence against the integrable $\phi$,
and Fourier inversion, $\Vert g_{n,T_n}-f\Vert_\infty\to0$.
Consequently (6) and uniform continuity of $f$ (its derivative is
bounded by I4.4) imply

$$
\sup_x\left|\frac{\mu_n((x,x+w])}{w}-f(x)\right|
\le O((wT_n)^{-1})+\Vert g_{n,T_n}-f\Vert_\infty+\Vert f'\Vert_\infty w/2.
$$

This proves the fine local law. In particular for any fixed
$0<b<3/2$, $L^b=o(Q_n)$; for any $\kappa<\tau<\tau_\ast$,
$w_n\ge e^{-\kappa Q_n}$ also implies $w_nT_n\to\infty$.

## 6. Biased signs on the terminal band

This step is separate from the uniform law of section 5. Set
$w_p=\log p/n$ for $p\in B$, and $S=\sum_{p\in B}w_p\to1/2$.
For fixed $0<a<1/2$, a desired target $x\in[-a,a]$ is the exact
mean of $Y=\sum_{p\in B}\epsilon_p w_p$ if we choose independent
signs with common mean $\mu=x/S$. There is a fixed $\rho<1$
with $|\mu|\le\rho$ for all sufficiently large $n$, uniformly in $x$.
Every possible terminal-band assignment still has positive probability.

Put $\sigma^2=(1-\mu^2)\sum_{p\in B}w_p^2\asymp_\rho L/n$,
and $Z=(Y-x)/\sigma$. We show that the standardized finite laws
obey the same smoothing conclusion, with cutoff $\sigma T_n$,
uniformly in $|\mu|\le\rho$.

At fixed standardized frequency $z$, each centered summand of $Z$
has absolute value at most $2\max w_p/\sigma=O_\rho(\sqrt{L/n})$.
Their variances sum to one. Taylor expansion of their characteristic
functions to second order gives convergence of the product to
$e^{-z^2/2}$ uniformly in $\mu$ on bounded $z$-intervals: the sum
of cubic remainders is $O(|z|^3\max w_p/\sigma)$, and the sum of
squares of the individual second-order terms tends to zero.
The argument is the elementary infinitesimal-summand proof of the CLT,
not a normal approximation for the full split with its fixed small-prime weights.

The modulus of each uncentered sign factor at frequency $t$ is

$$
|\cos(tw_p)+i\mu\sin(tw_p)|
=\sqrt{1-(1-\mu^2)\sin^2(tw_p)}.
$$

Centering changes only a phase. For $|t|\le n/(100L)$, use
$|\sin(tw_p)|\ge c|tw_p|$ and $1-u\le e^{-u}$, obtaining
a bound $e^{-c'\sigma^2t^2}=e^{-c'z^2}$ with $z=\sigma t$.
For $n/(100L)\le|t|\le T_n$, (2) yields a product bound
$e^{-C_\rho n/L^5}$ by the same inequality and
$|\sin(tw_p)|\ge 2 d_\pi(tw_p)/\pi$.
These constants are uniform in $|\mu|\le\rho$.
The integral of the latter bound over a standardized interval
of length $2\sigma T_n$ tends to zero; the lower-frequency
Gaussian majorant is integrable and $\sigma n/(100L)\to\infty$.

Thus the truncated standardized characteristic functions converge
in $L^1$ to $e^{-z^2/2}$ uniformly in $\mu$, by exactly the split
of integrals in (5). Apply (6) to $Z$ with cutoff $\sigma T_n$.
The smoothed standardized densities converge uniformly to the
standard normal density, uniformly in $\mu$. With
$h_n=e^{-\kappa Q_n}$ and $\kappa<\tau<\tau_\ast$ we have
$h_n/\sigma\to0$ and $h_n T_n\to\infty$. Hence

$$
\Pr(|Y-x|\le h_n)=
\frac{2h_n}{\sigma}\big((2\pi)^{-1/2}+o(1)\big)
$$

uniformly in $x\in[-a,a]$ (with the varying $\sigma$ as specified).
The smoothing error is $O(1/(\sigma T_n))$, negligible relative
to $h_n/\sigma$. This probability is strictly positive eventually,
proving the terminal-band targeting statement. It is a statement
about support, not about uniform probabilities of such targets
under the unbiased distribution.

## 7. Exact threshold for assigning small prime blocks

For $y=c\sqrt n$ let $A_n(y)=\sum_{p\le y}b_{n,p}$ be the
total mass of the fixed prefix, and
$D_n=\sum_{p\le n}b_{n,p}=\log(n!/4)/n=L-1+o(1)$.
The digit bound in I4.6 gives

$$
A_n(y)=\sum_{p\le y}\frac{\log p}{p-1}+o(1).
$$

Indeed each coefficient difference is at most $\log(n+1)/n$
plus the correction at two, and there are at most $y=O(\sqrt n)$
such primes.

For completeness the needed constant in this prime sum is

$$
\sum_{p\le y}\frac{\log p}{p-1}=\log y-\gamma+o(1). \tag{7}
$$

Here is a derivation, not an appeal to the weaker $O(1)$ Mertens
estimate. The classical PNT error for $\pi(x)$, by partial
summation and removal of prime powers, gives
$\psi(x)=\sum_{m\le x}\Lambda(m)=x+O(x/\log^2 x)$.
More explicitly, use the error $O(x/\log^4 x)$ for $\pi(x)$
from the stronger cited estimate, giving
$\theta(x)=x+O(x/\log^3 x)$; higher prime powers contribute
$O(\sqrt{x}\log^2 x)$.
Partial summation then shows
$B(y)=\sum_{m\le y}\Lambda(m)/m-\log y$ tends to a constant $C$:
the error integral $\int_2^\infty(\psi(t)-t)t^{-2}dt$ converges.
For real $s>0$, the Euler product gives

$$
-\frac{\zeta'(1+s)}{\zeta(1+s)}
=s\int_1^\infty\left(\log u+B(u)\right)u^{-1-s}du
=1/s+C+o(1)
$$

as $s\downarrow0$, since $B(e^v)\to C$ and the normalized
exponential density $s e^{-sv}$ escapes every bounded interval.
The Laurent expansion $\zeta(1+s)=1/s+\gamma+O(s)$, differentiated
as an analytic Laurent expansion, gives $1/s-\gamma+O(s)$ for
the logarithmic derivative with the minus sign. Therefore $C=-\gamma$.
The difference between $\sum_{p\le y}\log p/(p-1)$ and the
sum of $\Lambda(m)/m$ through $y$ is nonnegative and $o(1)$:
for $p\le\sqrt y$ the omitted geometric powers contribute
at most $2\log p/y$ each, and for $p>\sqrt y$ their total is
$O(\sum_{m>\sqrt y}\log m/m^2)=o(1)$. This proves (7).

Combining (7) with Stirling gives

$$
2A_n(c\sqrt n)-D_n=2\log c-2\gamma+1+o(1)
=2\log(c/c_\ast)+o(1). \tag{8}
$$

For $c>c_\ast$, assigning all fixed blocks with the same sign
gives absolute imbalance at least $2A_n-D_n$ for every completion,
proving necessity.

Now suppose $0<c<c_\ast$ and put $\delta=\log(c_\ast/c)>0$.
For large $n$ the prefix and $B$ are disjoint. Partition remaining
primes into the terminal band $B$ and a middle set. Its total
mass is $C_n=D_n-A_n-S$ and its largest individual weight is
at most $\sup_{p>c\sqrt n}a_p=o(1)$. For any prescribed prefix
signed sum $s$ with $|s|\le A_n$, choose a middle signed sum
$r$ within $o(1)$ of the closest point to $-s$ in $[-C_n,C_n]$.
This elementary approximation follows by starting with all
middle signs negative and successively flipping them in any order:
the cumulative sums run monotonically from $-C_n$ to $C_n$ with
gaps at most twice the largest weight. The error is uniform in $s$.

By (8),

$$
|s+r|\le\max(0,A_n-C_n)+o(1)
=\max(0,S-2\delta)+o(1).
$$

Choose a constant $a$ strictly between $\max(0,1/2-2\delta)$
and $1/2$. For large $n$ every such residual is in $[-a,a]$.
Use the terminal-band targeting theorem to find signs giving
a band sum within $h_n$ of $-(s+r)$. This yields a full split
with $|X_n|\le h_n$, uniformly for every prefix assignment.
No effective finite cutoff for this assertion is extracted here.

As a corollary, for any fixed $0<\kappa<\tau_\ast$ and $0<c<c_\ast$,
all sufficiently large $n$ admit a completion of every prefix
assignment up to $c\sqrt n$ with

$$
\frac{|v-u|}{\sqrt{N_n}}\le \exp(-\kappa Q_n). \tag{9}
$$

To see the slight distinction between (9) and the normalized
log-ratio theorem, choose $\kappa'$ strictly between $\kappa$
and $\tau_\ast$, apply the theorem at $\kappa'$, and use
$|v-u|/\sqrt{N_n}=2\sinh(n|X_n|/2)$.
Since $L=o(Q_n)$, the factor $n$ and the bounded sinh correction
are absorbed in the margin $\kappa'-\kappa$.
This is a superpolynomial relative-gap bound, not an absolute
gap bound tending to one.

## 8. Exact finite mass-threshold checks

The finite mass threshold is the last prime $q$ such that the
product of all full blocks at primes at most $q$, squared, is
at most $N_n$. If $r$ is the next prime, its inclusion violates
that inequality. This is the exact threshold for the capacity
inequality $2A_n(y)\le D_n$, not the exact finite threshold for
microscopic balancing. In particular no finite row establishes
the asymptotic completion theorem.

Two integer methods agree at 18 selected indices from 4 through
200000 (see [certificate](../docs/certificates/i4-prefix-threshold.json)).
Method A uses sieve-generated primes, Legendre floor sums, the
factorial, and squared comparisons. Method B uses trial-generated
primes, digit-sum valuations, balanced product reconstruction,
and complementary factor comparisons. Both reconstruct exactly
the same $N_n$. The program rejects disagreement.
Selected values:

| n | Last non-overweight prime | First overweight prime |
|---:|---:|---:|
| 100 | 5 | 7 |
| 1000 | 23 | 29 |
| 10000 | 97 | 101 |
| 50000 | 223 | 227 |
| 100000 | 313 | 317 |
| 200000 | 449 | 457 |

The convergence to $c_\ast\sqrt n$ need not be fast or monotone.
The finite rows are not a fit or a proof of the asymptotic.
The script was run with its default indices twice, yielding
byte-for-byte identical JSON. Python compilation succeeded.
An additional direct factorization of $n!/4$ for every $4\le n\le100$
and exact integer square-root comparisons agreed with both methods.
The two main algorithms and parameters are retained in the script;
no large computation extending the main Brocard census was attempted.

Reproduce:
    python3 scripts/probability/prefix_threshold_check.py --output docs/certificates/i4-prefix-threshold.json

Certificate SHA-256:
2adfc90840e7e8ecabf8ce0b6b895bc4dd5189b6c0161a65fb49af249f76128b

## 9. Self-audit, boundaries, and research status

* The high-frequency argument counts integers, then takes a subset
  of primes; it does not replace a prime exponential sum by an
  unjustified bound on its complex-valued integer analogue.
* The low and intermediate ranges overlap at $n/(100L)$ and
  the intermediate and high ranges at $n^{3/2}$; the published
  Ford bound is used only when $s\ge M$. The monotone-increment
  proof covers smaller $s$ in the high range.
* The condition $\tau<\tau_\ast$ is strict, so the saving in (1)
  dominates $L^{-1}$ even with the ceiling in $H$ and the
  factor $2h/n$ in the frequency. No endpoint $\tau=\tau_\ast$
  or full width $\exp(-L^{3/2})$ is proved.
* Smoothing is removed at cost $O(1/T_n)$, rather than assuming
  a discrete distribution has a density. The biased-sign version
  rescales that cost by $\sigma$ and uses a uniform central limit
  argument only for the terminal band.
* Equation (8) uses an actual constant-term Mertens estimate
  derived from the strong PNT and Laurent expansion, not merely
  the usual bounded-error estimate. The prefix boundary itself
  remains unresolved.
* The atom obstruction I4.9 remains intact. Even the improved
  cutoff has logarithm $O(L^{3/2})$, whereas the Brown unit-gap
  window has negative logarithm of order $nL$. Equation (9)
  still permits enormous absolute gaps.
* The older value $f(0)\approx0.32086$ is not certified here.
  No claims about novelty or a new classification are made.

This session found the remote I4 branch unchanged at its prior commit.
The changed heads A9 (3797ebe), E6 (8725131), N4 (80a946d),
R1 (d9902ae), and abc-radical-gap-profile (cb1dfbd) were compared
against the earlier main base; their changed research files did not
develop the selected I4/R4 topic. R1's edits of the unit-shift document
concern R1, not R4. This is an audit of visible committed work only.

Native Git access failed (DNS resolution for github.com), and the
previous local checkout is not mounted in this session. Publication
uses the authenticated GitHub connector and an atomic fast-forward
ref update. The Python script and certificate were run in the available
container, but the complete project tests, pinned lint/type checks,
claims CLI regeneration and Lean build were not rerun. The prior
claim statuses and generated index are preserved; this note is
linked as a continuation draft, with no new claim IDs reserved.
The standalone [FineLocalLawDraft.lean](../lean/FineLocalLawDraft.lean)
contains an auxiliary finite product inequality only and is unbuilt.
It does not formalize the analytic arguments or introduce a new axiom.
Independent subagent/referee tools are not available in this session;
the self-audit above is not a hostile-referee pass. The earlier I4
certified claims and their evidence are not changed.

## Further continuation (unreviewed draft)

[Joint logarithmic local laws and exact congruences](I4-joint-residue-law.md) extends the Fourier estimates to character twists, proves a joint gap local law and arbitrary-prefix completion with congruences, and records the full prime-power residue-support obstruction. The new finite evidence has been run and replayed. Independent proof review and Lean verification are still pending; registry statuses are unchanged.
