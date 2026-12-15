# Tuning one side with small primes

Keep $b_p=v_p(n!/4)\log p/n$, $a_p=\log p/(p-1)$ and
$y\to\infty$ with $y=o(n)$ from
[I4.27](I4-tilted-splits.md). Put $Z=y^{3/4}$.

### I4.33 A prefix sum just above half the tail threshold

**Plain statement:** Given $r=\frac12\log y+O(1)$, there is a
set $S$ of primes through $2Z$ such that

$$
0<\sum_{p\in S}b_p-r=o((\log y)/y).
$$

Moreover every prime through $2Z$ has
$(y/\log y)b_p\gg y^{1/4}$. Thus one can make the excess
very small using only signs that are strongly biased in the
full weighting $e^{tX_n-K_n(t)}$ of I4.28.

**Proof idea:** Reserve many disjoint pairs of nearby primes.
Take one member of each pair and then add the first few primes
until just before passing the desired value. Changing which
member of a pair is used makes a much smaller step. The total
available adjustment exceeds the initial shortfall.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.Split.swap_prefix`](../lean/drafts/PrefixSwap.lean) — The strict crossing by switching pairs. Prime estimates are separate.

**An elementary counting bound.** Any interval of length
$D\to\infty$ contains $O(D/\log D)$ primes, uniformly in its
position. Here is a proof to specify exactly the input. Take
$R=\lfloor D^{1/5}\rfloor$, let $\mu$ denote the Möbius
function and put

$$
G=\sum_{r\le R}\mu(r)^2/\varphi(r),\qquad
 u_r=\frac{\mu(r)}{\varphi(r)G},\qquad
 \lambda_d=d\sum_{k\le R/d}\mu(k)u_{kd}\quad(d\le R).
$$

Then $G\ge\sum_{m\le R}1/m$ by grouping all integers by
their radical. For squarefree $r$ the reciprocal sum over the
positive integers with radical $r$ is $1/\varphi(r)$ by
geometric series. We have $\lambda_1=1$, $|\lambda_d|\le d$
and $\sum_{r\mid d,\ d\le R}\lambda_d/d=u_r$ by the divisor
sum of $\mu$. Thus

$$
\sum_{d,e\le R}\frac{\lambda_d\lambda_e}{\operatorname{lcm}(d,e)}
  =\sum_{r\le R}\varphi(r)u_r^2=1/G
$$

by $\sum_{r\mid m}\varphi(r)=m$. Sum
$(\sum_{d\mid m,\ d\le R}\lambda_d)^2$ over integers in the
interval. This counts each prime above $R$ with weight one
and gives $D/G+O(R^4)$ after expansion. The at most $R$
smaller primes do not affect the bound.

**Fine adjustments.** Put

$$
\eta=\max\lbrace(\log y)^{-1/2},(y\log n/(n\log y))^{1/2}\rbrace,
 \qquad H=\eta Z^2/y.
$$

Here $\eta\to0$ by I4.27, $H=y^{1/2+o(1)}$.
Partition $(Z,2Z]$ into intervals of length $H$, allowing
a shorter final interval. Repeatedly pair the extreme
remaining primes in each interval while they differ by at
least $\delta H$, with $\delta>0$ a sufficiently small fixed
constant. The unused primes in each interval lie in a segment
of length $\delta H$. By the preceding bound they number
$O(\delta H/\log y)$ per interval, with an absolute constant
for sufficiently large $y$ depending on $\delta$. Since there
are $\sim Z/\log Z$ primes in total, we get $\gg Z/\log y$
disjoint pairs.

For each such $p<q$, the derivative of $\log x/(x-1)$ on
this band gives

$$
a_p-a_q\asymp H\log y/Z^2=\eta\log y/y.
$$

By I4.27 the replacement error in using $b_p,b_q$ is
$O((\log n)/n)=O(\eta^2\log y/y)$, so all increments
$b_p-b_q$ are positive and of the same order as displayed.
Their sum is $\gg\eta Z/y$.

**Selecting the primes.** Start with the larger prime in
each pair, of total weight $O(1)$ by I4.27. Add primes in
increasing order from two, stopping before the first one
that would exceed $r$. This occurs above $y^{2/5}$ and
below $y^{3/5}$ by (2) of I4.27. In particular both pools
are disjoint. The shortfall is $O((\log y)/y^{2/5})$,
smaller than the total available increments. Switch pairs in
any order up to and including the first strict crossing.
The last increment bounds the excess as asserted. Finally
$a_p$ decreases, so even at $2Z$ its order is
$(\log y)/Z$. The factorial replacement error is smaller,
proving the uniform lower bound on the individual weights.
