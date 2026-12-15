# Sharp support with a prescribed gap residue

Use [B8.132](B-sharp-balance.md) for the notation.
In particular $N=n!/4$, $L=\log n$, $M=\log L$.
Fix a selector of fraction $\rho>1/2$, $x\ge0$ and
$b=1-1/(2\rho)$, so $X=c n^b$ for the positive constant
there. By the sharp limits we mean (1) in that file.
They measure the distance from the reference split and
the number of prime blocks of the selector in $D$.

### B8.146 Tuning the ratio in a coset

**Plain statement:** Let $B\mid N$ and let
$Q=(\mathbb Z/B)^\times/H$ be a quotient with all element
orders bounded by a fixed constant and $1+\log |Q|=n^{o(1)}$.
Suppose a set $\mathcal R$ of at most $n^{o(1)}$ primes
$n^\delta<p\le n$ for fixed $\delta>0$ gives every element of
$Q$ by subset products of their blocks, and all primes of $B$
are uniformly $o(\min(X,n^\delta))$.
For any prescribed unit $w$, one can attain the sharp limits
with $B\mid D$, $E\in wH$ modulo $B$, and the same freedom to
choose the imbalance after fixing the top primes as in B8.132.

Precisely, given $0<\xi<1$ and $A_n=o(n)$ with $A_n\ge0$,
freeze the sides of all primes at least $\xi n$ and of
$\mathcal R$ first. Among the frozen primes outside
$\mathcal R$ every selected block is in $E$, every other one
in $D$. For each real $|s|\le A_n$ the split $DE=N$ can then
be completed with

$$
0\le\log(E/D)-s\le n^{b/4}.
$$

The limits hold uniformly in the unit, target and choices of
subsets of $\mathcal R$ realizing the required correction.

**Proof idea:** All the unit information that must survive
tuning is in $Q$. Reserve a few primes to correct the coset
once at the start. Make subsequent adjustments in groups
whose product projects to the identity in $Q$. Their size
is controlled even when the full unit group contains
elements of very large order.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.Support.tune_coset`](../lean/drafts/SupportCoset.lean) — One tuning band in the quotient with the correction supplied.

**Proof.** Use the initial split of B8.132 at
$X'=X(1-\epsilon_n)$ with the two exchanges of width
$x/\rho$ on the logarithmic scale. As there, before any
correction $\log(E/D)=-2n\rho\log(1-\epsilon_n)+o(n)$
uniformly for $0\le\epsilon_n\le1/2$. The sharp limits
hold when $\epsilon_n\to0$. All blocks of $E$ are at
primes above a fixed positive multiple of $X$.
Thus $B\mid D$ and $E$ is a unit modulo $B$.

Put all of $\mathcal R$ in $D$ and call the current
other factor $E_0$. Transfer to $E_0$ any subset of
$\mathcal R$ with product projecting to $w E_0^{-1}H$.
Every block in the set has log weight
$O(n^{1-\delta}L)$ by the geometric bound on factorial
valuations. The correction costs
$O(n^{1-\delta+o(1)}L)=o(n)$ in log weight and
$n^{o(1)}=o(X/\log X)$ in count.
It leaves $B\mid D$ since every prime in $\mathcal R$
is a unit modulo $B$.
Choose $\epsilon_n\to0$ slowly enough that
$n\epsilon_n$ dominates this uniform cost, the initial
error and $1+A_n$. The log ratio is then $o(n)$ and
above $A_n$. Freeze all the indicated primes now.

Use exactly the bands from $C n^b$ through $C n^{1-b/8}$
in B8.132, always omitting $\mathcal R$. The available
selected blocks on the $E$ side in each band still have
log weight $(\rho\log2+o(1))n$. By
[I4.36](I4-two-bands.md) one can partition them into
groups of product one in $Q$ of size at most $n^{b/32}$,
apart from fewer than that many unused blocks. The
hypothesis on $1+\log|Q|$ makes the cubic bound sufficient.
The unused weight is $o(n)$. The same stopping rule as
in B8.132 moves groups to $D$, preserving $EH=wH$.
The first band moves $o(n^b/L)$ blocks, subsequent
ones $O(n^{b/3+b/32})$ each, and the last excess is
$O(n^{5b/32}L)$. All moved weight is $o(n)$. This proves
the assertion, including both sharp limits.

### B8.147 Arbitrary units at high precision with sharp support

**Plain statement:** Let $\lambda=1$ for $\rho<1$ and
$\lambda=1/2$ for $\rho=1$. Put $H_0=L^2/M$,
$H_1=L^{5/2}/M^{3/2}$. Take fixed parameters

$$
0<c_0<1/(2\log2),\qquad 0\le b_0<\lambda/4,\qquad
 0<\tau<A_\lambda(b_0)
   =\sqrt{2/(133.66\lambda)}(\lambda/4-b_0)^{3/2}.
$$

Let $B\mid N$ have $\log B\le b_0 H_0$ with every prime
factor at most $c_0 LM$. For all sufficiently large $n$,
for any unit $w$ modulo $B$ and $h=\exp(-\tau H_1)$,
the sharp limits are attained by coprime splits $DE=N$ with

$$
B\mid D,\qquad E-D\equiv\Phi\equiv w\bmod B,\qquad
 h<\log(E/D)<2h,\qquad E-D>1.
$$

This is unconditional and uniform over a family whose size
has logarithm at least $(1-o(1))n M/L^2$ if $\rho<1$ and
$(1/2-o(1))\sqrt n/L$ if $\rho=1$.

**Proof idea:** Use primes from a single unselected cell
for most of the changes when such a cell exists. Add some
terminal primes, allowing far fewer changes among them.
The two bands together can match a precise interval and
any desired adjustment in a subgroup. The quotient left
to B8.146 has bounded exponent, which avoids a restriction
on the orders of the full unit group.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.Support.finish_target`](../lean/drafts/SupportTarget.lean) — The exact residue multiplier, interval and growing gap test given existence of the moves.

**Proof.** For $\rho<1$ take a positive fixed valuation $l$
in any unselected cell, and the primes of its prime class
with $p/n$ in a fixed closed subinterval of positive length
in $(1/(l+1),1/l)$. For $\rho=1$ take $l=1$ and all primes
in $(.6n,.9n]$. As in [B8.133](B-sharp-balance.md), this is
a band of $\asymp n/L$ primes with $e_p=l$ eventually,
by the fixed progression prime number theorem used in B8.78.
Let $\nu=b/2$. Apply [I4.38](I4-two-bands.md) to get the
retained union, subgroup $H$ and correcting set $\mathcal R$.
The latter is disjoint from the retained primes and has size
$O((1+\log B)^2)=n^{o(1)}$. Its primes exceed $n^{2\alpha}$
for some fixed $\alpha>0$. Thus B8.146 applies with
$\delta=2\alpha$ since $c_0 LM=o(\min(X,n^{2\alpha}))$.
The quotient has $1+\log|Q|\le1+\log B=n^{o(1)}$.

Set $K=n^\lambda/L^2$, $A_n=3l K L$. Choose $\xi>0$
below the lower endpoints for $p/n$ of both bands. Freeze
the primes in B8.146 with the target $w$. The $m$ retained
primes in the main band all start in $D$ if $\rho<1$,
in $E$ otherwise. Every other retained prime also has
a fixed starting side. Set $\epsilon_p=1$ for a move from
$D$ to $E$ and $-1$ for the reverse. This fixes the law
of [I4.39](I4-two-bands.md) and its $\mu,\sigma$ before
choosing the tuning target. Since $|\mu|\sim2l K L$,
choose $s=-\mu$ in B8.146. For the resulting split
$D_0 E_0=N$ we have

$$
E_0\in wH\bmod B,\qquad r=\log(E_0/D_0),\qquad
 0\le r+\mu\le n^{b/4}=o(\sigma).
$$

Indeed $\sigma\sim2l n^{\lambda/2}$ and $b\le\lambda$.

Use I4.39 with $g=w E_0^{-1}\bmod B$ in $H$ and interval
$(h-r,2h-r)$, whose standardized left endpoint tends to
zero. Flip the blocks in the chosen subset. The new log
ratio is $r+S$, and the new $E$ is congruent to $E_0 W$
modulo $B$. No moved block has a prime in $B$. Thus
$B\mid D$, and both $E-D$ and the multiplicative
[assignment target](A-assignment-lists.md) equal $E$
modulo $B$. The log ratio gives $D\sim\sqrt N$ and
$E-D>Dh\to\infty$.

Distinct subsets give distinct splits. Keep the choices with
at most $n^\nu$ off-band changes. By I4.39 their log count
is asymptotic to $K\log(m/K)$, giving the claimed bounds.
All changes together cost $O((K+n^\nu)L)=o(n)$ in log
weight. The number of selected blocks that change sides is
at most $n^\nu$ if $\rho<1$, and $O(\sqrt n/L^2)$ otherwise.
Both costs in count are $o(X/\log X)$ in their respective
cases, so the sharp limits persist.

**Simultaneous tests.** For instance take $c_0=1/2$,
$b_0=1/16$, $\tau=1/1000$, admissible for both values of
$\lambda$. Use the least common multiple of all integers
through $LM/2$ together with $2^{\lfloor H_0/(32\log2)\rfloor}$.
The modulus divides $N$ eventually by the factorial valuations
and its logarithm is at most $H_0/32+O(LM)$ by the prime
number theorem. For $w=1$ we have the adjacency residue for
every one of these tests on the **same** splits. This includes
the sharp leading count at $x=0$ for the nine cells in
[B8.84](B-valuation-support.md). The extra power of two
alone has unit group exponent larger than any fixed power
of $n$. Indeed $v_2(5^{2^j}-1)=j+2$ by successive squaring.
Thus the earlier Davenport hypothesis of B8.133 would fail
even though all these splits exist.
