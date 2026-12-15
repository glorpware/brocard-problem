# Sharp support at very small relative gaps

Use the definitions in the [support guide](B-valuation-support.md).
Fix a selector of fraction $\rho>1/2$, including possibly all
cells, and a real $x\ge0$. Write

$$
N=n!/4,\quad b=1-1/(2\rho),\quad X=c n^b,\quad
 c=\exp((\kappa+1/2)/\rho),\quad L=\log n,\quad M=\log L.
$$

The reference factor $V$ contains the selected blocks above $X$
and $U=N/V$. For a coprime split $DE=N$ put
$a=\gcd(U,E)$, $z=\gcd(V,D)$ and
$\Delta_n=k_S(D)/(\rho X/\log X)-1$.
The sharp exchange limits of [B8.86](B-valuation-support.md) are

$$
\frac{\log(az)}n\to2x,\qquad
 \Delta_n\to2\cosh(x/\rho)-2. \tag{1}
$$

### B8.132 Tuning the imbalance without changing the residue

**Plain statement:** Suppose $B\mid N$ is supported on primes
$o(X)$, uniformly, and the Davenport constant of its unit group
is at most $n^{b/32}$. For any $A_n\ge0$ with $A_n=o(n)$ and
any fixed $0<\xi<1$, one can first fix the sides of all primes
$\xi n\le p\le n$, then for **any** real $|s|\le A_n$ complete a
split satisfying (1) and

$$
B\mid D,\qquad E\equiv1\bmod B,\qquad
 0\le\log(E/D)-s\le n^{b/4}.
$$

Among the fixed primes all unselected ones lie in $D$ and all
but at most $n^{b/32}$ selected ones lie in $E$. The limits in
(1) hold uniformly over the allowed targets.

**Proof idea:** Make $E$ slightly too large, preserving its
residue by discarding a short remainder. Work through bands of
increasingly large primes. At each band move whole groups whose
products are one modulo $B$, stopping before the imbalance drops
below the target. Small steps between the exponents ensure that
each stage changes very few blocks on the support scale.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.Support.tune_band`](../lean/drafts/SupportTune.lean) — Stopping before the target with a prefix of identity-product groups in one band.

**Proof.** Start as in [JVR §17.4](../docs/research/web-joint-valuation-residue-support.md).
Replace $X$ by $X'=X(1-\epsilon_n)$ and swap the bands
$(X'e^{-x/\rho},X']$ and $(X',X'e^{x/\rho}]$ of selected
blocks between their two sides. By B8.81 and the count in
JVR (8.1) used for B8.86 the limits (1) are unchanged for $\epsilon_n\to0$,
whereas $\log(E/D)=-2n\rho\log(1-\epsilon_n)+o(n)$ uniformly
for $0\le\epsilon_n\le1/2$. All primes of $E$ exceed a
fixed positive multiple of $X$. In particular $B\mid D$.
Repeatedly extract groups of product one modulo $B$ from $E$.
Move the remainder, of fewer than $n^{b/32}$ blocks, to $D$.
This costs $O(n^{1-b+b/32}L)$ in logarithmic imbalance, by the
factorial valuation bound. Choose $\epsilon_n$ tending to zero
slowly enough that $n\epsilon_n$ dominates that cost, the uniform
error, $A_n$ and one. The resulting imbalance is above $A_n$
and is $o(n)$. Freeze all primes in $[\xi n,n]$ now.

Choose a fixed finite increasing list of exponents from $b$
to $1-b/8$, with successive gaps at most $b/3$. At each
exponent $\alpha$ use the band
$(C n^\alpha,2C n^\alpha]$, taking $C>2ce^{x/\rho}$
fixed. The bands are eventually disjoint and below $\xi n$.
Every selected block there was initially on the $E$ side
before the remainder transfer. The total available log weight is
$(\rho\log2+o(1))n$ in each band, by B8.81. Each block has
weight comparable to $n^{1-\alpha}L$, since the first floor
and the geometric sum bound the valuation on both sides.

Partition the available blocks in that band into groups of at
most $n^{b/32}$ terms of product one modulo $B$, leaving fewer
than that many unused. This follows by finding a nonempty
identity product among the first Davenport-constant many terms
whenever possible. The unused weight is $o(n)$. Transfer groups
from $E$ to $D$ until the next one would put $\log(E/D)$
below $s$. Each band has more than enough weight since the
required decrease is $o(n)$, and a transfer subtracts twice
the group's log weight. The remaining excess is
$O(n^{1-\alpha+b/32}L)$.

The first band transfers $o(n^b/L)$ blocks since the required
weight is $o(n)$. At a later band with preceding exponent
$\alpha'$ it transfers $O(n^{\alpha-\alpha'+b/32})=o(n^b/L)$
blocks by the preceding excess bound and the individual lower
weight. The total weight moved is $o(n)$, preserving (1).
At the last band $1-\alpha+b/32=5b/32<b/4$, as required.

### B8.133 Near-equal false positives at the sharp support bound

**Plain statement:** Keep the hypotheses on $B$ in B8.132 and
require $\log B=o(L^2/M)$. Put $\lambda=1$ if $\rho<1$
and $\lambda=b=1/2$ if $\rho=1$. For each fixed
$0<\tau<\lambda/\sqrt{32\cdot133.66}$ write

$$
h=\exp(-\tau L^{5/2}/M^{3/2}).
$$

For every sufficiently large $n$ there are coprime splits $DE=N$
attaining (1) with

$$
B\mid D,\quad E\equiv1\bmod B,\quad
 h<\log(E/D)<2h,\quad E-D>1. \tag{2}
$$

The limits are uniform in a family whose size has logarithm at least
$(1-o(1))n M/L^2$ for $\rho<1$, or
$(1/2-o(1))\sqrt n/L$ for $\rho=1$.

**Proof idea:** Use a band of unselected prime powers if possible,
so moving them costs no selected primes. If all cells are selected,
reduce the expected number of moves. Precompensate for the expected
logarithmic change by the band construction of B8.132. The joint
law for rare moves can then hit the identity residue and the required
interval together.

**Lean:** Uncompiled drafts.

- [`Brocard.Draft.Support.center_move`](../lean/drafts/SupportBalance.lean) — Standardized interval for the logarithmic change in either direction.
- [`Brocard.Draft.Support.gap_from_log`](../lean/drafts/SupportBalance.lean) — A strict lower bound for the absolute gap. Counts and existence use the written proof.

**Proof.** If $\rho<1$, choose any unselected cell. Fix a positive
integer $l$ in its valuation class. In a fixed closed subinterval
of positive length inside $(1/(l+1),1/l)$ take the primes $p$
with $p/n$ in the subinterval and in the cell's prime class.
There are $\asymp n/L$ by the fixed progression prime number
theorem [used in JVR (6.5)](../docs/research/web-joint-valuation-residue-support.md).
They have $e_p=l$ for all large $n$. If $\rho=1$, instead take
$l=1$ and primes in $(.6n,.9n]$. Set

$$
K=n^\lambda/L^2,\qquad A_n=3lKL=o(n).
$$

Take $\xi>0$ smaller than the lower endpoint of the chosen
scaled band. Use B8.132 to fix all the large primes with this
allowance $A_n$. For $\rho<1$ the entire chosen set lies in
$D$. For $\rho=1$ keep those in $E$, discarding at most
$n^{b/32}$ exceptions. In either case we have $\gg n/L$
primes on a single side and none divides $B$.

Apply [I4.26](I4-product-sums.md) to that set. The unit group
exponent is at most its Davenport constant. Indeed a finite abelian
group contains an element of order its exponent, by combining
elements of maximal prime-power order, and repeating that element
gives the inequality. Thus the exponent is at most
$n^{b/32}\le n^{\lambda/32}$. Use the retained $m\asymp n/L$
primes, the random product $W$, and the mean and deviation
$\mu,\sigma$ there. Put $\varepsilon=1$ if moving from $D$
to $E$, and $-1$ otherwise. Since $\mu\sim2lKL$, B8.132
can now target $s=-\varepsilon\mu$. Before the moves let

$$
r=\log(E/D)+\varepsilon\mu,\qquad 0\le r\le n^{b/4}.
$$

After moving the indicated blocks the log ratio is
$r+\varepsilon(S-\mu)$ with $S=2\log W$. Thus request
$W\equiv1\bmod B$ and use (3) of I4.26 at center
$\varepsilon(3h/2-r)/\sigma$ with radius $h/(2\sigma)$.
The center tends to zero since $\sigma\sim2l n^{\lambda/2}$.
The radius is admissible by slightly increasing $\tau$
within its strict range. The congruences in (2) survive in
either direction of movement.

The count has log asymptotic to $K\log(m/K)$, giving the
two bounds stated above. Distinct subsets give distinct splits.
All moves together change weight by $O(KL)=o(n)$. They change
$k_S(D)$ by zero if $\rho<1$ and by $O(K)=o(X/\log X)$
otherwise. Hence (1) still holds. Finally $D\sim\sqrt N$ and
$E-D>Dh\to\infty$ by the factorial growth of $N$.

**Application to Brocard.** We may take
$B=\operatorname{lcm}(1,\ldots,\lfloor y\rfloor)$ for
$y=\log n\sqrt{\log\log n}$, or even
$y=c'\log n\log\log n/\log\log\log n$ for sufficiently small
$c'>0$ depending on $b$. Use [B8.90](B-valuation-support.md)
with exponent parameter $b/32$ to get the Davenport bound
eventually. Also $\log B=O(y)$ by the prime number theorem,
and $B\mid N$ by the factorial valuations, including the loss
of two at the prime two. For the nine cells of B8.84 and $x=0$,
this gives the sharp leading count $\rho X/\log X$, all gap
congruences through $y$, and a relative error smaller than any
fixed inverse power of $n$ in the **same splits**. The absolute
gap still grows. These conditions alone cannot force adjacency.
