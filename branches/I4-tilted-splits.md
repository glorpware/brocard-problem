# Rare imbalances in one factorial

Take $N=n!/4$, $n\ge4$. Write $b_p=v_p(N)\log p/n$ for
$p\le n$ and $a_p=\log p/(p-1)$. In a uniform ordered coprime
split $DE=N$, assign the sign $\epsilon_p=1$ when $p\mid E$ and
$-1$ otherwise. They are independent and fair.
Put

$$
X_Y=\sum_{p\le Y}b_p\epsilon_p,\qquad
 K_Y(t)=\log\mathbb E e^{tX_Y}=\sum_{p\le Y}\log\cosh(t b_p),
 \qquad 2\le Y\le n.
$$

Thus $X_n=\log(E/D)/n$. We work at **one index at a time**,
as in [I4.4](I4-random-coprime-splits.md). Compare the limiting
model and parity signs over *different* indices in
[A7.20](../docs/research/2026-12-11-growing.md), §4.
The estimates here will measure how many assignments one modular
guess can cover. This distribution says nothing about the likelihood
that a given integer is a Brown index.

### I4.27 Exponential moments with a moving prime cutoff

**Plain statement:** Suppose $y\to\infty$, $y=o(Y)$, $Y\le n$.
At $t=y/\log y$,

$$
K_Y'(t)=\log(4y/\pi)+o(1),\qquad
 t K_Y''(t)\to1,\qquad
 K_Y'(t)-K_Y(t)/t\to1. \tag{1}
$$

These limits hold for every such pair of moving cutoffs.

**Proof idea:** Weight each assignment by the exponential of its
imbalance. Well below $y$ the signs then almost always favor the
same side. Around $y$, the prime number theorem turns the correction
to this approximation into an integral. Two constants from the
factorial and the integral cancel, leaving $\log(4/\pi)$.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.Split.signed_log_moment`](../lean/drafts/SplitMoments.lean) — The exact finite moment identity in the existing sign experiment.

**Prime estimates.** We use the prime number theorem as in
[B8.115](B-optimal-cutoff.md), with modulus one. The reference
is Z. Rudnick, *Primes in arithmetic progressions, fixed modulus*,
[course notes (2015), §2 p. 2](https://www.math.tau.ac.il/~rudnick/courses/sieves2015/fixed%20progressions.pdf).
In particular for $z\ge2$ we have
$\sum_{p>z}a_p^2\ll\log z/z$ by summing over doubling intervals.
The geometric series for the factorial valuation gives
$0\le a_p-b_p\ll(\log n)/n$, counting at most $\log n/\log p$
floors, the unused tail and the loss at two. Hence

$$
\sum_{p\le y} b_p=\sum_{p\le y}a_p+o(1)=\log y-\gamma+o(1), \tag{2}
$$

where $\gamma=\lim_m(\sum_{j=1}^m1/j-\log m)$. For the first
error use $y\log n/(n\log y)\to0$, separating $y\le\sqrt n$
from $y>\sqrt n$. To see the second equality set $m=\lfloor y\rfloor$.
Comparing with $\log(m!)/m=\log m-1+o(1)$ by integral bounds,
the contribution to the difference from primes through $\sqrt m$
is $O(\log m/\sqrt m)$. For larger primes the terms of degree
two and higher in $a_p$ also total $O(\log m/\sqrt m)$, using
even all integers. The remaining difference tends to

$$
\lim_m\frac1m\sum_{\sqrt m<p\le m}\lbrace m/p\rbrace\log p
 =\int_0^1\lbrace1/x\rbrace\thinspace dx=1-\gamma.
$$

Here braces denote fractional part. Use the prime number theorem
on a fixed compact subinterval away from zero, with the omitted
initial interval of length $\delta$ costing $O(\delta)$ in the
limit. On $(1/(j+1),1/j]$ the integral is
$\log(1+1/j)-1/(j+1)$.

**Passage to the integrals.** On $\delta y\le p\le A y$ for
fixed $0<\delta<1<A$, we have $t b_p=y/p+o(1)$ uniformly.
The prime count divided by $t$ converges to length in the
variable $p/y$, so bounded piecewise continuous functions with
finitely many jumps on that interval can be summed by integration.
Put $v=t b_p$. For $K_Y'(t)-\sum_{p\le y} b_p$, sum
$v(\tanh v-\mathbf1_{p\le y})/t$. For the other two limits
sum $v^2/\cosh^2 v$ and $v\tanh v-\log\cosh v$, respectively,
each divided by $t$. Before division all three summands are
bounded in absolute value. For the first use boundedness of
$v(1-\tanh v)$ when $p\le y$, and $v\le y/(y-1)$ when
$p>y$ since $\log p/(p-1)$ decreases. For $p>Ay$ all three
are $O(v^2)$.
Thus the two omitted ranges cost $O(\delta)$ and $O(1/A)$ in
limsup, the latter by the prime square sum. Substitute $v=y/p$
in the limiting integrals. For the first correction this gives

$$
J=\int_0^\infty(\tanh v-\mathbf1_{v\ge1})\thinspace\frac{dv}v.
$$

For the variance it gives $\int_0^\infty dv/\cosh^2 v=1$.
For the last limit integrate $(v\tanh v-\log\cosh v)/v^2$ by
parts to obtain the same integral. The numerator is bounded at
infinity and $O(v^2)$ at zero.

**Evaluation.** We include the details of the constant. First,

$$
\int_0^A (1-e^{-w})\thinspace\frac{dw}w-\log A\longrightarrow\gamma.
$$

At an integer $m$ replace $e^{-w}$ by $(1-w/m)^m$ on $[0,m]$.
The resulting integral is the harmonic sum by a geometric
series. The error tends to zero by dominated convergence,
since the difference divided by $w$ is bounded by one on $(0,1)$
and by $e^{-w}/w$ afterwards. Rounding $A$ changes the limit
by zero. Now substitute $w=2v$. The difference
$1-e^{-w}-\tanh(w/2)$ equals

$$
\frac{e^{-w}(1-e^{-w})}{1+e^{-w}}
 =\sum_{r\ge0}e^{-(2r+1)w}(1-e^{-w})^2.
$$

Integrate the nonnegative series against $dw/w$. For the term
with $k=2r+1$, use $(e^{-kw}-e^{-(k+1)w})/w =\int_k^{k+1}e^{-sw}ds$ twice to get
$\log((k+1)^2/(k(k+2)))$. The product through $r=m-1$
is $(\pi/2)I_{2m+1}/I_{2m}$, where
$I_l=\int_0^{\pi/2}\sin^l x\thinspace dx$. This follows by parts from
$I_l=(l-1)I_{l-2}/l$ for $l\ge2$. The ratio tends to one
by $I_{2m+2}\le I_{2m+1}\le I_{2m}$. It follows that
$J=\gamma+\log2-\log(\pi/2)$. Together with (2) this proves (1).

### I4.28 A sharp tail and the cost of reducing weights

**Plain statement:** Let $u\to\infty$ with
$y=(\pi/4)e^u=o(n)$. There is eventually a unique $t>0$
with $K_n'(t)=u$. Put $I=t u-K_n(t)$. Then

$$
t\sim I\sim y/\log y,\qquad
 p_n(u):=\Pr(|X_n|>u)
 \sim\frac{2 e^{-I}}{\sqrt{2\pi t}}. \tag{3}
$$

For any real $|r_p|\le1$, put

$$
S=\sum_{p\le n}r_p b_p\epsilon_p,\quad
 K_r(t)=\sum_{p\le n}\log\cosh(t r_p b_p),\quad
 \Delta=K_n(t)-K_r(t)\ge0.
$$

If $\Delta=o(\sqrt t)$ then $\Pr(|S|>u)/p_n(u)\sim e^{-\Delta}$.
Uniformly over **all** these choices the ratio is $e^{-\Delta}+o(1)$.
The same statements hold with weak inequalities.

**Proof idea:** Make the rare event typical by changing the
probability of each sign. Primes around $y$ keep enough randomness
to give a local Gaussian estimate even in a window of width $1/t$.
Decreasing weights considerably costs too much exponential mass.
Smaller changes preserve the local estimate. Reversing the
probability change gives both the prefactor and the loss.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.Split.untilt`](../lean/drafts/SplitTilt.lean) — The exact finite change of weights on an event.

**Finding the tilt.** Apply I4.27 at $y e^{\pm\eta}$ with any
fixed $\eta>0$. The two derivatives bracket $u$ eventually.
Strict increase and then $\eta\downarrow0$ give $t\sim y/\log y$.
Write $t=z/\log z$ with $z>e$, so $z\sim y$ by the same
bracketing. Apply (1) at $z$ to get $I\sim t$.

**Effects of changing weights.** Absorb all coefficient signs
into the fair signs. Write $v=t b_p$, $w=|r_p|v$ in each
summand, with dependence on $p$ understood. Assume
$\Delta=o(\sqrt t)$. Since $\tanh$ is increasing and concave
on $[0,\infty)$,

$$
\sum_{p\le n}(v-w)\tanh v\le 2\Delta. \tag{4}
$$

Indeed the integral of $\tanh$ over $[w,v]$ is at least the
trapezoid area. Under the probability measure with density
$e^{tS-K_r(t)}$ relative to the fair signs, the signs are
independent with means $\tanh w$. Write $\mathbb E_t$ for
this expectation and $W=t(S-u)$. Then

$$
\mathbb E_t W=O(\Delta)=o(\sqrt t),\qquad
 \operatorname{Var} _ t W=t^2K_n''(t)+O(\Delta)\sim t.
$$

For these comparisons, the derivatives of $x\tanh x$ and
$x^2/\cosh^2 x$ are $O(\tanh x)$ for $x\ge0$, directly near
zero and by boundedness for $x\ge1$. Use (4), $K_n'(t)=u$
and (1).

**Local estimate at the tilted mean.** Write
$\phi(s)=\mathbb E_t e^{isW}$. The centered term from a
prime has variance $w^2/\cosh^2 w$ and third absolute moment
at most $2w^3/\cosh^2 w$. The latter sum is $O(t)$.
For $p\le z$ use boundedness and the prime count, and
afterwards use $O(v^2)$ and the square sum after (1). Thus

$$
\phi(s/\sqrt t)\longrightarrow e^{-s^2/2}\quad(s\ \text{fixed}).
$$

Indeed expand the centered factors through degree two. The
sum of the absolute remainders is $O_s(t^{-1/2})$ and the
maximum quadratic term is $O_s(1/t)$, justifying passage to
logarithms. The mean contributes a factor tending to one.

For every fixed $A>0$ we also have

$$
|\phi(s)|\le e^{-c_A t s^2}\qquad (|s|\le A) \tag{5}
$$

eventually, with $c_A>0$. The squared magnitude of a prime
factor is $1-\sin^2(sw)/\cosh^2 w$. Take $z\le p\le 2z$,
so $v=z/p+o(1)$ uniformly. Here $\sum(v-w)=o(t)$ by (4).
The sum of $\sin^2(sw)/(s^2\cosh^2 w)$ over that band divided
by $t$ therefore converges uniformly for $|s|\le A$ to

$$
\int_1^2 \frac{\sin^2(s/x)}{s^2\cosh^2(1/x)}\thinspace dx .
$$

At zero use the continuous extension. Uniformity follows
from uniform continuity on the compact range and a finite
mesh in $s$. This strictly positive continuous function has
a positive minimum, proving (5).

Here is the passage to intervals without any assumption on
the spacing of $W$. Define

$$
L_A(x)=\frac1{2\pi}\int_{-A}^A(1-|s|/A)e^{isx}\thinspace ds
       =\frac{A}{2\pi}
          \left(\frac{\sin(Ax/2)}{Ax/2}\right)^2.
$$

It is nonnegative with integral one. For instance insert
$e^{-\epsilon |x|}$ and integrate first in $x$, obtaining
$2\epsilon/(\epsilon^2+s^2)$ inside the integral. Substitution
$s=\epsilon r$ gives the limit one by dominated convergence.
Let $\nu$ be $\sqrt t$ times the tilted law of $W$.
Using (5), substituting $s=r/\sqrt t$ and integrating gives

$$
(\nu\ast L_A)(x)\to1/\sqrt{2\pi}\qquad(x\ \text{fixed}).
$$

The same estimate bounds these convolutions uniformly in $x$
for fixed $A$. Taking $A=1$, the positive minimum of $L_1$
on $[-1,1]$ shows $\nu$ has uniformly bounded mass in every
unit interval.

For continuous compactly supported $f$, it follows that
$\int(f\ast L_A)\thinspace d\nu\to\int f(x)\thinspace dx/\sqrt{2\pi}$ at each
fixed $A>0$. We may then let $A\to\infty$ to remove the
convolution. Indeed $f\ast L_A\to f$ uniformly by scaling, and
outside a fixed interval containing the support with room to
spare the error is $O_f(1/(A(1+x^2)))$, summable against
the unit interval bound. By continuous bracketing at the
endpoints this convergence also holds for bounded intervals,
whether open or closed. Apply it to $e^{-x}\mathbf1_{x>0}$
by truncation, again using the unit interval bound for
the tail. Thus

$$
\sqrt t\thinspace\mathbb E_t[e^{-W}\mathbf1_{W>0}]\to 1/\sqrt{2\pi}
$$

with either endpoint convention. Undoing the tilt multiplies
the expectation by $e^{-I-\Delta}$. Double the result by
symmetry to obtain (3) when $r_p=1$ and the relative comparison
for $\Delta=o(\sqrt t)$.

Finally the exponential moment bound for any coefficients is
$\Pr(|S|\ge u)\le2e^{-I-\Delta}$. For $\Delta\ge\log t$
the ratio to (3) is $O(t^{-1/2})$. Below $\log t$ the relative
comparison applies along every sequence. This proves uniform
additive error for the ratio.
