# Square neighbors from powers of a single prime

Use [E3.129](E-common-second.md) with
$a=B^2-1$, $b=B^2$, $B\ge2$ and the two signs $D=\pm1$.
Write $X_D$ for the two-primary Tate–Shafarevich group of
$C_D:y^2=x(x^2-2D(2B^2-1)x+1)$ over $\mathbb Q$.
These examples isolate the contribution from primes of $B-1$
and $B+1$. They do not assume $4ab$ is a factorial.

### E3.134 A fixed block starting at 4096

**Plain statement:** For $B=2^{12m}$ with $m\ge1$ odd and
$7\nmid m$, each $X_D$ contains a perfect orthogonal direct
summand

$$
(\mathbb Z/2\mathbb Z)^2\ \oplus\ (\mathbb Z/4\mathbb Z)^2 .
$$

The first block comes from $2,5$ and the second from the triples
$(65,65,1),(17,17,1)$.

**Proof idea:** Both signs allow the first two classes, with
one nontrivial pairing between them. The factorization at 4096
keeps the three primes for the second test on their prescribed
sides at every indicated exponent. A single nonsquare modulo
seventeen gives the second pair.

**Lean:** Uncompiled drafts.

- [`Brocard.Draft.Frey.power_witness`](../lean/drafts/PowerWitness.lean) — Congruences modulo 65 and 17 and exact valuation at seven for the odd exponents.
- [`Brocard.Draft.Frey.power_symbols`](../lean/drafts/PowerWitness.lean) — Legendre symbols at five and seventeen.

**Proof.** We have

$$
4096-1=3^2\cdot5\cdot7\cdot13,\qquad
 4096+1=17\cdot241 .
$$

Thus $5,13$ divide $B-1$ and $17$ divides $B+1$. The geometric
sum $(B-1)/4095$ is congruent to $m\bmod7$, so $v_7(a)=1$.
In particular the transfer hypothesis in [E3.127](E-order-four.md)
holds, and $32\mid b$.

At the positive sign the two classes $2,5$ are in the full
dual-isogeny space by [E3.66](E-selmer-growth.md). The odd part
of $b$ is one. Their first pairing is $(2/5)=-1$ by
[E3.72, (16.3)](../docs/research/web-frey-two-selmer-growth.md).
At the negative sign both also belong by
[E3.102](E-signed-radical.md), with $\eta_a=1$ since
$a\equiv3\bmod4$. The product of E3.104 on this pair is
again $(2/5)=-1$. Hence an elementary pair splits off at
each sign by the argument of E3.96.

For the next step $65$ and $17$ are both one modulo eight, and
their primes are one modulo four. There are no odd prime factors
of $B$. Thus they are in $H_0$ of E3.129. In its product the
only nontrivial symbol is

$$
(65,17) _ {17}=(65/17)=(14/17)=-1 ,
$$

since $14^2\equiv9$, $14^4\equiv13$ and $14^8\equiv-1$
modulo $17$. This nondegenerate pair lifts by E3.127 to the
order-four summand, with the stated orthogonality.

### E3.135 Many powers of three with large order-four summands

**Plain statement:** For fixed $0<\gamma<1/2$ and all large $X$,
there are at least $X^{1-2\gamma-o(1)}$ distinct positive odd
integers $m\in[X/2,X]$ for which $B=3^{4m}$ gives **each**
$X_D$ a perfect orthogonal summand $(\mathbb Z/4\mathbb Z)^s$
with $s\ge\gamma\log X/\log\log X$.

**Proof idea:** The two residue classes of primes used for the
rectangle distinguish whether three is a square. The order of
three then gives opposite signs for the prescribed power at the
two sets. A common odd multiple of the needed exponents leaves
many choices of $m$, and a congruence modulo four takes care of
the hypothesis for the negative curve.

**Lean:** Uncompiled drafts.

- [`Brocard.Draft.Frey.odd_multiple_column`](../lean/drafts/PrimePowerColumn.lean) — The residue at an odd multiple of the specified exponent.
- [`Brocard.Draft.Frey.power_three_dyadic`](../lean/drafts/PrimePowerColumn.lean) — The congruence modulo 64 for exponents three modulo four.

**Proof.** Put $k=\lceil\gamma\log X/(2\log\log X)\rceil+1$ and
$Y=\lceil k^2(\log k)^6\rceil$. Use primes through $Y$ congruent
to $25$ and $41$ modulo $48$ as rows and columns respectively.
Both sets have size $\gg Y/\log Y$ by
[B8.78](B-valuation-support.md) with a single valuation class.
As in [E3.131](E-many-minors.md), [E3.117](E-rank-endpoint.md)
gives rank greater than $k$ for large $X$. Fix one nonsingular
minor of order $k$ with prime sets $P,Q$.

Each selected prime $p$ is $9\bmod16$, so $u_p=(p-1)/8$ is
odd. Put $M=\prod_{p\in P\cup Q} u_p$. For any odd $m$ divisible
by $M$, Euler's criterion and reciprocity give

$$
3^{4m}\equiv (3/p)^{m/u_p}=(p/3)\pmod p .
$$

This is $1$ for $p\in P$ and $-1$ for $p\in Q$. In addition
take $m\equiv3\bmod4$. Since $81=1+16\cdot5$,
$(B-1)/16\equiv5m\equiv3\bmod4$. This odd number has a prime
$3\bmod4$ to odd exponent. The prime is absent from $B+1$.
Also $B^2-1$ is divisible by $32$. In
[E3.130](E-both-orders.md) use $R=\varnothing$, $h=1$, $u=k$,
so $s=2(k-1)$ works on both signs.

Finally $M\le Y^{2k}=X^{2\gamma+o(1)}$, and the conditions on
$m$ specify one class modulo $4M$ since $M$ is odd. Counting
in $[X/2,X]$ proves the result. Here the size parameter is
the exponent of three, unlike the parameter $B$ in
[E3.133](E-many-order-four.md).
