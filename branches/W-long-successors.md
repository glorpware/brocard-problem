# How often one prime can recur on a long interval

Here $I=\lbrace n,\ldots,n+H\rbrace$ with $n,H\ge0$. The span is $H$ and the
length is $H+1$. The argument below is AI-written. It extends the
incidence question in [W1.8](W-structural-drafts.md) to long intervals.
For short intervals see [the sharp classification](W-eight-successors.md).
No lower bound on $n$ or on a prime relative to $H$ is needed.

### W1.12 A gap bound for powers of factorials

**Plain statement:** Let $p$ be any prime, $m$ a positive integer and
$z$ a nonzero residue modulo $p$. For each positive integer gap $d$ there
are at most $md$ nonnegative integers $i$ with
$(i!)^m\equiv((i+d)!)^m\equiv z\bmod p$. More generally, replacing
equality to $z$ by the condition that each unpowered factorial belongs
to a fixed nonempty set $C$ of nonzero residues gives the bound
$|C/C|d$, where $C/C$ is the set of quotients of its elements.

**Proof idea:** Every counted index is below $p$. Taking the ratio
of two factorials gives a block product in the starting index.
A monic polynomial for that product bounds the number of different
starting residues, each of which is used only once.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.FactorialGaps.powered_gap`](../lean/drafts/FactorialGapRoots.lean) — The quotient set variant is set_gap.

**Proof.** Write $B_d(X)=\prod_{j=1}^d(X+j)$. Nonvanishing gives
$i<i+d<p$. In the first case $B_d(i)^m=1\bmod p$. The polynomial
$B_d^m-1$ is monic of degree $md$, so has at most $md$ distinct
roots over the field. For the second case take the product of
$B_d(X)-c$ over $c\in C/C$. It too is monic, of degree $|C/C|d$.
The bound counts all pairs, including nonadjacent occurrences.

### W1.13 A finite bound for arbitrary spans

**Plain statement:** For either condition of W1.12 let $T$ consist
of the individual qualifying indices in $I$. Put $k=|T|$, with $b=m$ or $b=|C/C|$ respectively.
Then for every integer $D\ge0$,

$$
(D+1)k\le H+D+1+b\binom{D+2}{3}.
$$

In particular $k\le1+(3^{2/3}/2)b^{1/3}H^{2/3}$
uniformly in $p,n,H$ and the specified residues.

**Proof idea:** Translate the set of hits by all integers from zero
through $D$. They all lie in a slightly larger interval. An intersection
of two translates corresponds to a gap, so W1.12 bounds the penalty
for double counting.

**Lean:** Uncompiled drafts.

- [`Brocard.Draft.FactorialGaps.translate_count`](../lean/drafts/GapTranslateCount.lean) — All integer spans and translation parameters. Rounding the optimal parameter is separate.
- [`Brocard.Draft.FactorialGaps.optimized_count`](../lean/drafts/GapTranslateOptimum.lean) — The exact integer form 8(k−1)³ ≤ 9bH² with natural subtraction, including k = 0.

**Proof.** Each of $T,T+1,\ldots,T+D$ has
size $k$. Their union lies in $[n,n+H+D]$. At a point of multiplicity
$r\ge1$, the surplus $r-1$ is at most $\binom r2$. Two translates
separated by $d$ intersect in at most $bd$ points. Summing gives
the bound since
$\sum_{d=1}^D(D+1-d)d=D(D+1)(D+2)/6$. This includes $D=0$.

After division by $D+1$ put $x=D+1$, so the bound reads
$k\le1+H/x+b(x^2-1)/6$. Take $x$ to be a nearest positive integer
to $y=(3H/b)^{1/3}$ for $H>0$. The difference from the value
at $y$ is exactly $b(x-y)^2(x+2y)/(6x)$. For $y\ge1/2$ we have
$|x-y|\le1/2$ and $x+2y\le4x$. For $y<1/2$ use $x=1$ and
$(1-y)^2(1+2y)\le1$. In both cases the rounding cost is at most
$b/6$. The value at $y$ is $1-b/6+b y^2/2$, giving the result.
At $H=0$ we have $k\le1$ directly.

### W1.14 Products of successors divide a power of their least common multiple

**Plain statement:** Let $m\ge1$, $F_i=(i!)^m+1$, $P=\prod_{i\in I}F_i$
and $L=\operatorname{lcm} _ {i\in I}F_i$. For every integer $D\ge0$,

$$
P\mid L^{\left\lfloor(H+D+1+m\binom{D+2}{3})/(D+1)\right\rfloor}.
$$

For $m=1$ the exponent can also be taken to be
$2\lceil(H+1)/9\rceil$ when $H+1\ge10$.

**Proof idea:** Apply the count with target $-1$ separately at each
prime. The valuation of each term is at most the valuation of the
least common multiple. To get the second choice of exponent, partition
the interval into blocks and treat the only prime with a triple directly.

**Lean:** Uncompiled drafts.

- [`Brocard.Draft.FactorialGaps.power_product`](../lean/drafts/PowerSuccessorLcm.lean) — Integer exponent for each D, using the count powered_count.
- [`Brocard.Draft.ShortBlocks.nine_blocks_product`](../lean/drafts/SuccessorNineBlocks.lean) — The nine-term partition for m = 1 and length at least ten, with prime 23 treated globally.

**Proof.** Every prime divides at most the stated number of factors
by W1.13. Summing its valuations gives the divisibility. For $m=1$
split the indices into consecutive groups of at most nine. By W1.10
any prime other than $23$ divides at most two terms per group.
The prime $23$ occurs at $14,18,22$ only. Indeed indices at least
$23$ are excluded, and the residues of $i!$ starting at zero modulo
$23$ are

$$
1,1,2,6,1,5,7,3,1,9,21,1,12,18,22,8,13,14,22,4,11,1,22.
$$

This list is checked by multiplying each entry by the next index.
There are at least two groups if they are taken in full blocks of
nine followed by the remaining indices, so the bound covers $23$
as well. The exponent in this paragraph would fail for the nine
terms starting at $14$ by W1.11. The bound concerns overlaps, with
no assertion that any individual successor is or is not a square.
