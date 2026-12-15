# Taking part of a prime power

The optimum in [B8.116](B-optimal-cutoff.md) was over products of
**whole** selected blocks. Adjacency still assigns an entire prime
power of $N$ to one side. The auxiliary divisor $V$ that we use to
read that assignment need not contain all of it. This distinction
changes the boundary constant.

### B8.121 The lift with shared primes

**Plain statement:** Let $N=UV=DE$ with positive integer factors,
$V>1$ and $\sigma=E-D=\pm1$. Set $z=\gcd(D,V)$, $q=V/z$,
$a=E/q$, $b=\sigma a$. For every $k\ge1$, with $r_0=0$ and
$r_{j+1}=V r_j^2-U$,

$$
V^k\mid z^k(b-r_k z).
$$

Even if $\gcd(U,V)>1$, the reduced signed fraction $b/z$ is
recoverable by B8.99 when $z\le Z$, $|b|\le H$ and
$V^k>2HZ^{2k+1}$.

**Proof idea:** The recurrence in B8.98 gains a full cofactor at
each step without dividing modulo any prime. The determinant and
continued fraction argument in B8.99 needs a reduced slope. It
does not require the known residue to be a unit.

**Lean:** Uncompiled drafts.

- [`Brocard.Draft.Support.shared_lift`](../lean/drafts/SupportSharedLift.lean) — Forward divisibility without a coprimality hypothesis on U,V.
- [`Brocard.Draft.Support.shared_unique`](../lean/drafts/SupportSharedLift.lean) — Equal slopes under the power bound. Reconstruction is separate.

**Proof.** Since $D,E$ are coprime, $V=zq$ with $q\mid E$,
and $U=a(D/z)$. Thus $a,z$ are coprime, though $a,q$ need
not be. Put $d_j=b-r_j z$. Then $Vb^2-Uz^2=bz$, so
$d_{j+1}=q d_j(b+r_j z)$. This proves the divisibility by
induction.

For clarity, write $M=V^k$, $R_k=r_k\bmod M$ and take
$x=z^{k+1}$, $y=bz^k$. The conditions
$1\le x\le Z^{k+1}$, $0<|y|\le H Z^k$, $M\mid y-R_kx$
are exactly those used in the determinant and recovery proof of
[B8.99](B-support-reconstruction.md). The determinant is divisible
by $M$ and smaller than $M$ in magnitude, so the slope is unique.
In fact $t=(R_k x-y)/M$ satisfies $q^k t=R_k z-b$.
Hence $\gcd(t,z)=1$ and $t/x$ is already reduced. Its error
$|y|/(Mx)$ is strictly below $1/(2x^2)$, so the convergent
criterion used there applies. If $R_k=0$ there is no such nonzero
$y$. Reduce the recovered slope to determine $b,z$ and test
the two factors directly. No exact valuation or converse
divisibility at shared primes is asserted.

In particular let $R=\lfloor\sqrt N\rfloor+1$. For an actual
split $a=Ez/V\le RZ/V$. Thus

$$
(V/Z^2)^{k+1}>2R \tag{1}
$$

suffices with $H=\lfloor RZ/V\rfloor$, just as in B8.118.
If that floor vanishes there is no split satisfying the bounds.

For example $U=V=3$, $a=q=3$, $z=1$ and a proposed positive
sign give $d_1=6$. This passes divisibility by three while
$E-D-1=9-1-1=7$ is prime to three.

### B8.122 A cap on the largest blocks

**Plain statement:** Let $p_i$ be distinct primes and
$w_i=e_i\log p_i$ in nonincreasing order, $1\le i\le L$, with
positive integer exponents $e_i$.
Choose $V=\prod_i p_i^{f_i}$ with integers $0\le f_i\le e_i$.
Let $Z$ be the largest product of at most $K$ of these chosen
powers, for an integer $K$ with $0\le2K\le L$.
Writing $T(s)=\sum_{i>s}w_i$, one has

$$
T(2K)-\sum_{i=1}^{2K}\log p_i
 \le \max_{(f_i)} \log(V/Z^2)\le T(2K). \tag{2}
$$

**Proof idea:** Whatever the choices, twice the costliest $K$
absorb the full contribution of the originally heaviest $2K$.
Cap those $2K$ at a common weight. Rounding down to a power
of their own prime costs less than one logarithm apiece.

**Lean:** Uncompiled drafts.

- [`Brocard.Draft.Support.cap_upper`](../lean/drafts/SupportCap.lean) — The top two sets cover the loss for every choice of powers.
- [`Brocard.Draft.Support.cap_lower`](../lean/drafts/SupportCap.lean) — The logarithmic lower bound given the rounded weights and cost.

**Proof.** For the upper bound partition the first $2K$ indices
into two sets of size $K$. Their chosen weights add to at most
$2\log Z$. The remaining chosen weights add to at most $T(2K)$.
For $K=0$ take all the powers. Otherwise set $B=p_{2K}^{e_{2K}}$.
For each $i\le2K$ take the largest power of $p_i$ at most $B$.
This is allowed and exceeds $B/p_i$. Use full powers thereafter.
Every chosen weight is at most $\log B$, so $\log Z\le K\log B$.
Subtracting twice this upper bound from the total proves (2).
The construction uses only integer comparisons.

### B8.123 An exact finite optimization

**Plain statement:** For the powers in B8.122 and any integer
$0\le K\le L$,

$$
\max_{(f_i)} V/Z^2 =
 \max_{P\in\mathcal P} P^{-2K}
 \prod_{i=1}^L \max_{0\le j\le e_i}
       \min(p_i^j,P^2/p_i^j),\qquad
 \mathcal P=\lbrace1\rbrace\cup\lbrace p_i^j:1\le j\le e_i,\ 1\le i\le L\rbrace.
$$

For a maximizing $P$, any maximizing choices in the inner problems
give an optimal divisor.

**Proof idea:** For a fixed divisor compare each chosen power
with a common threshold. The excesses bound the product of the
largest $K$ powers, with equality at the order statistic. Holding
the threshold fixed makes the choices at different primes independent.

**Lean:** Uncompiled drafts.

- [`Brocard.Draft.Support.score_at_cut`](../lean/drafts/SupportOptimize.lean) — Exact threshold score at a separating cut.
- [`Brocard.Draft.Support.optimizer_dominates`](../lean/drafts/SupportOptimize.lean) — Comparison using the competitor's cut, given local and outer maximization.

**Proof.** Write $x_i=p_i^{f_i}$. Then for any $P\ge1$,

$$
Z\le P^K\prod_i\max(1,x_i/P),
$$

with equality at the $K$-th largest $x_i$ if $K>0$ and at the
largest element of $\mathcal P$ for $K=0$. Ties do not matter.
Since $x_i/\max(1,x_i/P)^2=\min(x_i,P^2/x_i)$, maximizing over
the finite set of thresholds gives exactly $V/Z^2$. Interchange
the two finite maxima and factor the product. Given $P$, the
inner maximum occurs at the last power below or equal to $P$
or the first above it, if available. Only rational comparisons
are needed.

### B8.124 The optimal constant for partial powers

**Plain statement:** Use the selected blocks of B8.115, with
$n^\eta\le y=o(n)$ and $K\sim\rho y/\log y$. Over all
partial powers in B8.122 the best value is

$$
\max\frac{\log(V/Z^2)}n
 =\rho\log(n/y)+\kappa-\rho\log2+o(1). \tag{3}
$$

The explicit cap in B8.122 attains this up to $o(1)$, and
$\log Z/n=\rho/2+o(1)$ for that cap.

**Proof idea:** The upper bound uses the tail beyond rank $2K$.
Rounding a capped power loses a negligible amount on this scale.
The common cap itself can be read from the slope of the ordered
tail on either side of that rank.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.Support.cap_slope`](../lean/drafts/SupportCapSlope.lean) — The two adjacent means bounding the cap. Passage to the limit is in the text.

**Proof.** By [B8.115](B-optimal-cutoff.md), $L/K\to\infty$
and $T(2K)/n$ is the right side of (3). The error in (2)
divided by $n$ is at most $2K\log n/n=o(1)$ since
$\log y\ge\eta\log n$. For fixed $0<\delta<1$ put
$j=\lfloor\delta K\rfloor$ and sandwich $w_{2K}$ between
the means of the next $j$ weights and the $j$ weights up to
and including rank $2K$. Thus $Kw_{2K}/n$ has lower and
upper limits bounded respectively below and above by

$$
\rho\delta^{-1}\log(1+\delta/2),\qquad
 -\rho\delta^{-1}\log(1-\delta/2).
$$

Let $\delta$ tend to zero. The largest $K$ capped weights have
sum between $K(w_{2K}-\log n)$ and $K w_{2K}$. This proves
the claim about $Z$.

If a Brown neighbor has at most $K$ selected primes, its part
of this $V$ is at most $Z<\sqrt V$ eventually. Thus B8.117
bounds the digit below by $V/Z^2$. For $U=N/V>V$ the least
period is at most $(\rho/\log\varphi+o(1))n$. Shared primes
need no exception here.

### B8.125 Twice the count at fixed depth

**Plain statement:** With $k,b,C_k$ as in B8.119, depth $k$
of the partial-power method suffices eventually at Brown indices
where one neighbor has at most $K$ selected primes and
$\limsup K\log n/n^b<2C_k$. If $\liminf K\log n/n^b>2C_k$
then eventually every allowed choice of exponents fails (1)
for the worst placement of these primes. The boundary at equality
is open for this estimate.

**Proof idea:** The loss in (3) is $\rho\log2$ instead of
$\rho\log4$. It occurs inside a logarithm of a count. Hence
the threshold for the leading count coefficient doubles.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.Support.threshold_margin`](../lean/drafts/SupportThreshold.lean) — The sign of the limiting scalar margin, with loss factor two.

**Proof.** At $K\sim c n^b/\log n$ take $y=(bc/\rho)n^b$.
Then (3) gives for the best choice of partial powers

$$
\frac1n\log\frac{(V/Z^2)^{k+1}}{2R}
 =(k+1)\left(\kappa-\rho\log(2bc/\rho)\right)+\tfrac12+o(1)
 =(k+1)\rho\log(2C_k/c)+o(1).
$$

As in [B8.119](B-optimal-cutoff.md), enlarge or decrease the budget
to a strict intermediate envelope, rounded to integers. In the
first case use the cap for the enlarged budget and B8.121.
In the second case even optimizing over all divisors of the selected product fails the
displayed sufficient test, since increasing the budget can only
increase $Z$ for any fixed divisor. The optimization allows every
placement satisfying the count, without assuming closeness of the
products.

For the [nine cells](B-valuation-support.md) in B8.84, $\rho=9/16$.
At one lift $b=5/9$ and the partial-power threshold is

$$
2C_1=\frac{81}{160}
    \exp\left(\gamma-\frac{\pi}{6}-\frac{\log 2}{3}+\frac49\right),
$$

using the value of $\kappa$ in [JVR §9](../docs/research/web-joint-valuation-residue-support.md). As in the original
reconstruction, a surviving pair must be tested for exact adjacency.
