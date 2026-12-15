# Absorbing divisor sums at a moving exponent

Use natural logarithms and $\log_j$ for $j$ iterations of
the logarithm. For $0<\theta\le1/8$ set

$$
h=\log(1/\theta),\qquad
 \rho=\theta(1-1/h),\qquad \beta=2\theta^2/h .
$$

Thus $\theta/2\le\rho<\theta$ and $\beta=2\theta(\theta-\rho)$.
For $X\ge1$ write
$D_\rho(X)=\max_{1\le m\le 2X}\sum_{d\mid m}d^{-\rho}$,
where the maximum is over positive integers.

### E3.113 A threshold for the divisor cost

**Plain statement:** There is an absolute $C>0$ such that,
for all sufficiently small $\theta>0$ and

$$
\log_2 X\ge(h+C)/\theta,
$$

we have

$$
D_\rho(X)^4\le X^{\beta/2},\qquad
 X^{-\beta/2}\rho^{-1}(\log X)^3=o(1) .
$$

The limit in the second estimate is uniform over this range as
$\theta\to0$.

**Proof idea:** Primes through $\log X$ contribute at most
their total weighted count. Above that cutoff the budget for
their product limits the number that can occur. Choosing the
threshold with an additive constant in its numerator pays for
all four divisor factors.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.QuadraticSieve.threshold_cost`](../lean/drafts/SieveThreshold.lean) — Uniform absorption of the large-prime term from the running exponent and the stated prime-sum estimates.

**Proof.** Put $L=\log X$, $l=\log L$. Allow arbitrary prime powers by summing geometric series.
Then

$$
\log D_\rho(X)\le
 \max_{m\le2X}\sum_{p\mid m}-\log(1-p^{-\rho}).
$$

For $p\le\sqrt L$ each term is $O(1+h)$, since
$1-2^{-\rho}\gg\rho$. For $p>\sqrt L$ the term is
$\ll p^{-\rho}$ as $\rho l\to\infty$. Up to $L$ the sum of
these powers is $\ll L^{1-\rho}/l$ by the prime count
$\pi(t)\ll t/\log t$ on dyadic intervals, using $\rho\le1/8$
to sum the geometric series. Above $L$ there are at most
$\log(2X)/l$ prime divisors of any admissible $m$. Thus

$$
\log D_\rho(X)\ll(1+h)\sqrt L+L e^{-\rho l}/l
$$

with absolute constant. The first term is $o(\beta L)$
uniformly. For any fixed $C$ and $h\ge C$,

$$
e^{-\rho l}\le e^{-(1-1/h)(h+C)}
 \le e^{2-C}\theta,\qquad 1/l\le\theta/h .
$$

Choose $C$ large enough and then $\theta$ small enough. This
gives $4\log D_\rho(X)\le\beta L/2$. Also
$3l+\log(1/\rho)=o(\beta L)$ since $L=e^l$ and
$l\ge h/\theta$, proving the second assertion.
