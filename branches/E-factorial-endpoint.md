# Endpoint bounds for the factorial splitting problem

Use $L=\log n$, $l=\log L$ and

$$
G(n)=l^2/L^3,\qquad N=n!/4,\quad W=\log N.
$$

Let $ab=N$, $(a,b)=1$ be positive integers. We impose

$$
|\log a-W/2|\le B n
 \tag{1}
$$

for a fixed $B\ge0$, and allow removal of odd primes of total
weight at most $B n$ in statements about the prime sets. Each
prime $p$ has weight $e_p\log p$ with $e_p=v_p(N)$, and all
odd primes through $n$ divide exactly one side. Condition (1)
is stronger than the limiting balance in
[E3.76](E-cross-residue-rank.md), and holds for the consecutive
neighbors of a Brown index, for example with $B=1$.
Write $P_a,P_b$ for the remaining odd primes on the two sides.

### E3.119 Retaining primes after deletions of bounded weight

**Plain statement:** Let $S$ be a nonempty fixed selection of
cells as in [B8.78–81](B-valuation-support.md), of fraction
$\alpha$. Thus a cell fixes a reduced class of $p$ modulo $d$
and $e_p\bmod h$ for fixed $d,h$. After the allowed deletions,

$$
|S\cap(P_a\cup P_b)|\gg_{S,B} n/L .
$$

If $\alpha>1/2$, put $r=1-1/(2\alpha)$. There exists a fixed
$c>0$ depending only on $S,B$ such that on **each** side
$i=a,b$ the remaining primes in $S\cap P_i$ above $c n^r$
have total weight at least $n$, for all sufficiently large $n$.

**Proof idea:** Keep a finite list of terminal intervals whose
total weight exceeds the entire deletion budget. Their primes
have bounded valuations, converting the remaining weight into
a count. At the lower cutoff the secondary term for selected
blocks lets us cover both the balance error and the deleted weight
by reducing the cutoff by a constant factor.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.CrossResidue.retained_weight`](../lean/drafts/RetainedWeight.lean) — The surviving count for a selection of terminal intervals after bounded deletions.

**Proof.** Fix one of the selected cells. For every fixed positive
integer $k$ in its valuation class, the primes in its residue class
in $(n/(k+1),n/k]$ have $e_p=k$ for large $n$. By the terminal
interval calculation of B8.78 their number is
$(1+o(1)) n/(\varphi(d) k(k+1)L)$ and they have weight
$(1+o(1)) n/(\varphi(d)(k+1))$. Choose a finite list with sum
of these leading coefficients greater than $B+2$, possible by
divergence on every progression. If the largest chosen $k$ is
$K$, each such prime has weight at most $K L$. Thus the remaining
weight of at least $n$ gives the first bound.

For the second part, the full selected tail at $c n^r$ has
weight

$$
n\big(L/2-\alpha\log c+\kappa+o(1)\big)
$$

by B8.81 with its constant $\kappa$, since $0<r<1$ is fixed.
The opposite side holds at most $W/2+Bn$ before any deletions.
By Stirling, $W/n=L-1+o(1)$. Choose $c$ so small that
$-\alpha\log c+\kappa+1/2-2B>1$, allowing a further $Bn$
loss from deletions. This proves the result on either side.

### E3.121 Two consequences for the cross rectangles

**Plain statement:** Keep (1) and the deletions. Use $r(P,Q)$
from [E3.117](E-rank-endpoint.md). For any fixed selection $S$
of fraction $\alpha>1/2$, put $v=(2\alpha-1)/(4\alpha-1)$.
Then

$$
r(S\cap P_a,S\cap P_b)\gg_{S,B} n^v G(n). \tag{2}
$$

In particular, for eligible primes ($p\equiv1\bmod4$ or $e_p$
odd) the rank of the original odd rectangle on $P_a$ against
eligible primes in $P_b$ is $\gg_B n^{1/4}G(n)$.
Also, for **any** fixed nonempty selector $S$,

$$
\max\lbrace r(P_a,S\cap P_b),r(P_b,S\cap P_a)\rbrace
 \gg_{S,B} n^{1/3} G(n). \tag{3}
$$

**Proof idea:** Choose the side with the larger number of
selected primes. On the other side, use the tail weight of
either the selected primes or all the odd primes. The different
choices of cutoff give the two exponents.

**Lean:** Uncompiled drafts.

- [`Brocard.Draft.CrossResidue.selector_exponent`](../lean/drafts/ShiftedCutoff.lean) — The harmonic exponent for a fixed majority selector.
- [`Brocard.Draft.CrossResidue.shifted_cutoff`](../lean/drafts/ShiftedCutoff.lean) — A constant factor at the prime cutoff costs at most its logarithm in the exponent.

**Proof.** By E3.119 the side with the larger count supplies
$\gg_{S,B} n/L$ selected primes. Under the majority hypothesis
the other side supplies at least $n$ selected weight above
$Y=c n^r$, $r=1-1/(2\alpha)$. Apply [E3.118](E-rank-endpoint.md)
in the indicated row order, using the count option on the
first of these sides. The exponent in the exponential is

$$
\frac{L\log Y}{L+\log Y}=\frac r{1+r}L+O_{S,B}(1),
$$

giving (2). Enlarging the rows preserves the lower bound
and $\alpha=3/4$ for the eligible primes. For (3), put the
more numerous selected primes in the columns and on the other
side apply the tail assertion of E3.119 to **all** odd primes.
Then $r=1/2$, giving $1/3$ as claimed. In both cases one may
use $a$ in E3.118 equal to half the fixed cutoff exponent.

### E3.122 An adjustable cutoff for the regular columns

**Plain statement:** Use either direction, with column side $i$
and row side $j$. Denote by $R_i$ the remaining primes in $P_i$
congruent to one modulo four and by $T_i$ those congruent to
three modulo four with odd $e_p$. Keep (1) and the deletions.
Fix $0<\lambda<1/2$ and suppose

$$
|T_i|\le H,\quad n^\lambda\le H\le n^{1-\lambda}.
$$

With $X=\sqrt{n/(HL)}$ we have uniformly

$$
r(P_j,R_i)\gg_{\lambda,B}
 \exp\left(\frac{L\log X}{L+\log X}\right)G(n).
 \tag{4}
$$

**Proof idea:** Past $HL$, the permitted exceptional columns
cost only $O(n)$ in weight. A regular cutoff a constant times
$X$ makes the two tails together exceed even the maximum weight
of the opposite side by the needed amount. Many exceptional
primes remain on that opposite side, so we can use a count there.

**Lean:** Uncompiled drafts.

- [`Brocard.Draft.CrossResidue.shifted_cutoff`](../lean/drafts/ShiftedCutoff.lean) — A constant factor at the prime cutoff costs at most its logarithm in the exponent.
- [`Brocard.Draft.CrossResidue.regular_weight`](../lean/drafts/ExceptionalCost.lean) — The normalized exceptional weight and the remaining regular budget from the two tails.

**Proof.** The remaining exceptional primes across both sides
number $\gg_B n/L$ by E3.119. Only $o(n/L)$ are on side $i$,
so $|P_j|\gg_B n/L$. Put $Y=HL$ and choose a fixed small $c>0$.
Before any assignments or deletions, the regular primes above
$cX$ together with the exceptional primes above $Y$ have weight

$$
n\left(\frac12\log\frac n{cX}+\frac14\log\frac nY
         +\kappa_R+\kappa_T+o(1)\right)
 = n\left(L/2-\tfrac12\log c+\kappa_R+\kappa_T+o(1)\right)
$$

by [B8.81](B-valuation-support.md). Both cutoffs lie between
$n^{\lambda/4}$ and $n^{1-\lambda/2}$ eventually, uniformly
in $H$. Side $j$ absorbs at most $W/2+Bn$ and deletions at most
$Bn$. On side $i$ each remaining exceptional prime above $Y$
costs at most $2nL/Y$, so their total is at most $2n$.
Choose $c$ so that
$-\tfrac12\log c+\kappa_R+\kappa_T+1/2-2B-2>1$.
Then the remaining regular columns above $cX$ have weight at
least $n$. Apply E3.118 with the count on $P_j$. Replacing
$\log(cX)$ by $\log X$ in the exponent costs $O_B(1)$ by the
derivative bound $0<L^2/(L+s)^2\le1$ for $s\ge0$.
