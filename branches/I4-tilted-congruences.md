# Congruences after changing the sign probabilities

We use the [factorial weights](I4-tilted-splits.md)
$b_p=v_p(N)\log p/n$ with $N=n!/4=DE$, $\gcd(D,E)=1$.
Take $X=\sum_{p\le n}\epsilon_p b_p=\log(E/D)/n$.
For an integer $B\mid N$, $B\ge1$, take the unit residue
$\mathcal R=E-D\bmod B$ or the multiplicative
[assignment target](A-assignment-lists.md) of $(D,E)$ modulo
$B$. Use either of the following ranges, writing $h\to0$ for
an interval **length**.

- **Unconditional.** Use the parameters and modulus conditions
  of [I4.31](I4-phase-bounds.md), with $h\ge e^{-aH_1}$.
  Use its $\alpha$.
- **Conditional.** Assume [Dirichlet GRH, B3.15](B-witness-scales.md).
  Allow any $B\mid N$ with
  $\log B+\log(1/h)\le a\sqrt n$ for a fixed
  $0<a<A$ from [I4.29](I4-terminal-characters.md).
  No restriction on the prime support is needed.

### I4.32 A local law with biased signs

**Plain statement:** Let $y\to\infty$, $y=o(n)$, $t=y/\log y$,
$h\sqrt t\to0$. One may prescribe any signs through $z=o(y)$.
Give each remaining sign independently probability proportional
to $\exp(t r_p b_p\epsilon_p)$ for any $-1\le r_p\le1$. Write
$\mu=\mathbb E X$. For an interval $J$ of length $h$ with
left endpoint $x$ and any unit $w$ put

$$
P=\frac{\varphi(B)}{h\sqrt t}\Pr(X\in J,\ \mathcal R=w).
$$

In the unconditional range assume also $y\le n^\alpha$ or
$B=1$. Then uniformly in the data, with either endpoint convention,

$$
P\le\frac1{\sqrt{2\pi}}+o(1),\qquad
 P=\frac{e^{-t(x-\mu)^2/2}}{\sqrt{2\pi}}+o(1)
       \quad\text{if all free }|r_p|=1. \tag{1}
$$

Without the extra condition on $y,B$ in the unconditional
range, $P\le n^{O(1)}$ still holds. For the original **fair**
signs with no prescriptions, in either range and for any
allowed $h\to0$,

$$
\frac{\varphi(B)}h\Pr(X\in J,\ \mathcal R=w)=f(x)+o(1), \tag{2}
$$

where $f$ is the positive density of I4.4. This last formula
does not use $t$.

**Proof idea:** An exponential bias changes signs near small
primes substantially. The large primes stay random enough to
separate the residues. In the central frequency range, increasing
the magnitude of any bias can only increase the absolute
characteristic function of the log ratio. The maximal biases
give a Gaussian after centering. Smooth the intervals just enough
to use the character estimates in their stated ranges.

**Lean:** Uncompiled drafts.

- [`Brocard.Draft.Split.chord_loss`](../lean/drafts/MixedDecay.lean) — Exact loss in squared modulus for a single two-point factor.
- [`Brocard.Draft.Split.mixed_decay`](../lean/drafts/MixedDecay.lean) — Product bound for unequal biases.

**Frequencies.** Put $L=\log n$. Choose a small fixed
$\eta>0$ with $a+2\eta$ still in range. In the unconditional
case set $T=\exp((a+\eta)H_1)$, and in the conditional case
$T=h^{-1}\exp(\eta\sqrt n)$. Write

$$
F_\chi(s)=\mathbb E[\chi(\mathcal R)e^{isX}]
$$

for each character of the unit group. For nonprincipal $\chi$
first condition on the signs at primes of $B$. As in
[the joint law, §3](../docs/research/2026-12-11-joint-local.md),
each still free block changes the phase by the factor
$\psi(p)^{e_p}e^{2is b_p}$ on changing from minus to plus.
For the multiplicative target $\psi=\chi$. For the difference,
invert just the components where $E$ vanishes locally. The
order is unchanged. A factor with phase change $u$ of modulus
one and plus probability $\beta$ has squared magnitude

$$
|1-\beta+\beta u|^2
   =1-\beta(1-\beta)|1-u|^2,\qquad
 4\beta(1-\beta)=1/\cosh^2(t r_p b_p).
$$

Use $t=0$ in this identity for (2). For primes comparable to
$n$ the variances are uniformly bounded below since
$tL/n=o(1)$. No such prime has been prescribed eventually.

In the conditional case I4.30 with $d=1$, $v=2s/n$ gives

$$
|F_\chi(s)|\le\exp(-c_1 n/L)\quad(|s|\le T)
$$

for some $c_1>0$ and all nonprincipal characters. In the
unconditional case apply I4.31 with $\tau=s/n$, using
the original $a,\alpha,\delta,k$ through $|s|=n$ and
the high-frequency assertion with $a+\eta$ above $n$.
For
$n^{1-\delta}\le|s|\le T$ or for order at least $k$ anywhere
through $T$, we have $|F_\chi(s)|\le\exp(-n^{c_2})$ for some
$c_2>0$. In the remaining range of nonprincipal characters,
if $y\le n^\alpha$, all the primes above $n^{2\alpha}$
are free and $t b_p=o(1)$ there. Thus the last estimate of
I4.31 gives the same conclusion, decreasing $c_2$ as needed.
For fair signs with no prescriptions the same argument applies.

These bounds on the products follow from $1-u\le e^{-u}$
for real $u$ and are uniform in the conditioning. They make
the sum of the integrals of $|F_\chi|$ over $[-T,T]$ for
nonprincipal characters $o(1)$, since the factor $2BT$
has logarithm $O(\sqrt n)$ in the conditional case and
$O(H_1)$ in the unconditional case. For $B=1$ there are no
such characters. If we drop the extra condition in the
unconditional case, use the bound one in the remaining range.
There are at most $n^{O(1)}$ characters of order below $k$.
Indeed for $m=k!$ the number of characters of exponent dividing
$m$ equals the index of $m$-th powers in the unit group, hence
the number of roots of $u^m=1$. This is $O_m(1)$ per prime
power by reduction to the field and the principal units.
For odd $p$ the latter group modulo $p^r$ is generated by
$1+p$ of order $p^{r-1}$ by binomial expansion, and for two
use the subgroup one modulo four generated by five when
$r\ge3$. There are $O(L)$ supporting primes. This proves
the polynomial bound on the integral over the remaining
range of length at most $2n$ per character.

**The principal character.** Do not condition on the signs
at the modulus primes here. For $n^{1-\delta}\le|s|\le T$
the integral of the absolute principal transform is $o(1)$.
In the unconditional case use I4.31 with the same division
at $|s|=n$. In the conditional case fix any
$\delta\in(0,1/4)$ and apply I4.30 for $|s|\ge n$, giving
exponential decay in $n/L$ there. For
$n^{1-\delta}\le|s|\le n$, pair primes from two disjoint
fixed subintervals of $(n/2,n]$ of length comparable to $n$
at distance comparable to $n$. There are $\gg n/L$ disjoint
pairs by the prime number theorem. The two phase angles differ
by at least a fixed positive multiple of $n^{-\delta}$ and
at most $2\log 2<\pi$. Hence the product is
$\le\exp(-c_3 n^{1-2\delta}/L)$ there. This last estimate need
only be integrated over a range of length at most $2n$.

For $t\le|s|\le n^{1-\delta}$, take primes between
$10|s|\log|s|$ and $20|s|\log|s|$. They are free since
$t\log t\sim y$. As in I4.31, the phases are separated
from one, with $t b_p$ bounded, giving $O(e^{-c_4|s|})$.
For fair signs this argument works from any sufficiently
large fixed frequency onwards. At bounded frequencies
I4.4 gives convergence to the transform of $f$, hence
integral convergence on the growing range by the bounds
just proved and the integrability in I4.4.

For biased signs let $F_1$ denote the principal transform.
Each free factor has squared magnitude
$1-\sin^2(s b_p)/\cosh^2(t r_p b_p)$, at most its value
for $|r_p|=1$. At these maximal magnitudes the centered
transform satisfies

$$
e^{-is\mu} F_1(s)\to e^{-v^2/2}
       \quad\text{at } s=v\sqrt t\text{ for fixed }v,\qquad
 |F_1(s)|\le e^{-c_5 s^2/t}\quad (|s|\le t).
$$

Use the variance, third moment and band arguments in
[I4.28](I4-tilted-splits.md). The signs of the biases
do not change the absolute centered moments. Prescribing
primes through $z$ removes $o(t)$ from the variance of $tX$,
as each $x^2/\cosh^2 x$ is bounded and $\pi(z)=o(t)$.
The band $[y,2y]$ is untouched. These estimates give integral
convergence in the variable $v$ up to $T/\sqrt t$, with
exponential control on every remaining range. For arbitrary
biases the upper bound on the integral of the magnitude
follows by comparison to the same maximal biases.

**Smoothing.** Convolve the indicator of $J$ enlarged by
$h/L$ at each end with a nonnegative smooth function of
integral one supported on $[-h/L,h/L]$, rescaled from a
fixed function. Use the shortened interval for a lower
bound. These bracket either endpoint convention. Divide
both by $h$ and translate the left endpoint $x$ of the
original interval to zero. Their transforms are bounded
by $1+2/L$ and converge to one at fixed frequencies in (2)
or at fixed $s/\sqrt t$ in (1). The latter uses
$h\sqrt t\to0$.

Apply character orthogonality for $\mathcal R=w$ and
Fourier inversion to these smooth functions. Above $T$
the total cost after multiplication by $\varphi(B)$
and division by $h$ is

$$
\ll_m BT\thinspace(L/(hT))^m=o(1)
$$

for sufficiently large fixed $m$, by integration by parts.
Indeed $\log(hT)$ is at least $\eta H_1$ or $\eta\sqrt n$,
respectively. Up to $T$ the preceding nonprincipal estimates
apply. In the principal integral for (2) use the inverse
transform of $f$. For (1), substituting $s=v\sqrt t$ cancels
the normalization $\sqrt t$. The absolute integral is then
at most $(2\pi)^{-1}\int e^{-v^2/2}dv+o(1)$, and at maximal
bias the centered Gaussian inversion at $\sqrt t(x-\mu)$
gives the asserted equality. All errors are independent of
the target and the translation since the corresponding
phases have magnitude one.

### I4.34 Prescribing the smaller primes in a fair split

**Plain statement:** Use the two ranges above with their
respective hypotheses, including **Dirichlet GRH** in the
larger range. Prescribe any signs through $Y\to\infty$ with
$Y=o(n)$, also requiring $Y\le n^\alpha$ in the unconditional
range. Let $X_0$ be their contribution, $V=\log Y/Y$ and
$h=o(\sqrt V)$. Under independent fair signs above $Y$,
uniformly in the prescriptions, endpoint conventions and
allowed targets,

$$
\frac{\varphi(B)\sqrt V}{h}\Pr(X\in J,\ \mathcal R=w)
   =\frac1{\sqrt{2\pi}}\exp(-(x-X_0)^2/(2V))+o(1).
$$

**Proof idea:** Under the smaller modulus assumptions this
is a residual case of I4.25 with a suitable prefix exponent.
Using the phase estimates directly gives the stated prefix
range in both cases. Primes of size comparable to $Y$ control
the residual variance. The far end of the factorial is
available for congruences even after prescribing these signs.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.Split.fair_decay`](../lean/drafts/TailCosine.lean) — The central frequency bound with the sum of squared weights.

**Proof.** The nonprincipal estimates of I4.32 are unchanged.
In particular the unconditional bounded-order estimate uses
only primes above $n^{2\alpha}$. For the principal character
we have

$$
\sum_{Y<p\le n} b_p^2\sim V,\qquad
 \max_{Y<p\le n} b_p=O(V).
$$

Indeed $(\log p/(p-1))^2$ has tail $\sim V$ by the prime
number theorem and partial summation. The squared Euclidean
error from I4.27 and the tail beyond $n$ is
$O((\log n)/n)=o(V)$. Thus the centered transform at
$s=v/\sqrt V$ converges to $e^{-v^2/2}$ by the Taylor
expansion of $\log\cos$. For $|s|\le 1/(4V)$ the same
product is bounded in magnitude by $e^{-c_6 s^2 V}$ since
$|s|b_p\le1/2$ eventually. For $1/(4V)\le |s|\le n^{1-\delta}$
the band $[10|s|\log|s|,20|s|\log|s|]$ lies above $Y$
and gives the integrable exponential bound of I4.32. For
$|s|\ge n^{1-\delta}$ through $T$ the top primes are still
free and the bounds there apply, also in case the previous
range is empty. Repeat the smoothing argument with
$1/\sqrt V$ in place of $\sqrt t$.
