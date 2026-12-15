# Short lists and the effect of a balance requirement

Take the [list model](B-reconstruction-cover.md). An assignment
has signs $\epsilon_p$ for the prime powers of $N=n!/4$,
with weights $b_p=v_p(N)\log p/n$. Here $q\ge1$ counts guesses. For a list of $q$
guesses let $c_{i,p}\in[-1,1]$ be the signed fraction of
available precision in guess $i$. At depth $j-1$ the values
$c_{i,p}=\xi_p g_p/(j e_p)$ include $0,1,-1$. For any nonempty
family $\mathcal F$ define its guaranteed score

$$
D_q(\mathcal F)=\max_{\text{lists of }q}
 \min_{\epsilon\in\mathcal F}
 \max_{1\le i\le q}\left|\sum_{p\le n}c_{i,p}b_p\epsilon_p\right|.
$$

The notation suppresses $n,j$. A list of at most $q$ guesses covering the family at
threshold $u$ exists exactly when $D_q(\mathcal F)>u$.
A list may repeat guesses.

### B8.140 Rounding a bounded number of rows

**Plain statement:** Given $m$ columns in $\mathbb R^q$ and
coefficients in $[-1,1]$ one can keep their linear combination
fixed and leave at most $q$ coefficients strictly inside that
interval. Rounding each remaining coefficient to a nearest sign
then changes each row by at most the sum of the $q$ largest
column norms, or all of them if $m<q$, using the maximum norm.

**Proof idea:** If too many coefficients are free, their
columns have a linear dependence. Move in this direction until
one more coefficient reaches an endpoint. Each final move to
a nearer sign costs at most one column norm.

**Lean:** Uncompiled drafts.

- [`Brocard.Draft.Cover.first_face`](../lean/drafts/CoverFace.lean) — A step to an endpoint without leaving the cube.
- [`Brocard.Draft.Cover.few_interior`](../lean/drafts/CoverInterior.lean) — Use dependence to leave at most the ambient dimension many free coefficients.
- [`Brocard.Draft.Cover.round_columns`](../lean/drafts/CoverRound.lean) — Simultaneous rounding with the sum of norms on some subset of at most that size.

**Proof.** Restrict the dependence to the free coordinates,
leaving the endpoints unchanged. A nonzero direction can be
followed for a positive finite distance to the first face
of the box, and every step reduces the number of free
coordinates. This proves termination after at most $m$
steps. Apply the triangle inequality to the last rounding.

### B8.141 The first four list sizes without a filter

**Plain statement:** Let $w_1\ge w_2\ge\cdots$ be the factorial
weights $b_p$ in decreasing order padded with zeros. For all
assignments $\mathcal A$, every $n\ge4$ and every depth,

$$
D_1(\mathcal A)=w_1,\qquad
 D_2(\mathcal A)=D_3(\mathcal A)=w_1+w_2,\qquad
 D_4(\mathcal A)=w_1+w_2+w_3.
$$

All are attained using only full or zero precisions.

**Proof idea:** Guess every relative sign pattern of the first
one, two or three blocks. For the converse round a zero linear
combination in as many rows as there are guesses. When three
or four signs remain free, each row can rule out at most two
vertices of their cube unless the closest vertex already works.

**Lean:** Uncompiled drafts.

- [`Brocard.Draft.Cover.nearest_bound`](../lean/drafts/CoverRound.lean) — Error in the nearest vertex with the exact absolute values of the unrounded coefficients.
- [`Brocard.Draft.Cover.forbidden_card`](../lean/drafts/CoverCorners.lean) — Two exclusion directions and the impossibility of three mutually adjacent corners.
- [`Brocard.Draft.Cover.row_card`](../lean/drafts/CoverRow.lean) — At most two forbidden vertices for a row with small center.
- [`Brocard.Draft.Cover.small_centers`](../lean/drafts/CoverVertex.lean) — A common vertex for all such rows when 2q<2^q.

**Proof.** For the lower bounds, $2^{r-1}$ guesses cover
the first $r$ signs up to simultaneous reversal with all later
weights omitted. Ignore padded coordinates or repeat guesses.
For upper bounds apply B8.140 starting at all coefficients
zero, with columns $(c_{i,p}b_p) _ {i=1}^q$. For $q=1,2$
the rounding bound suffices. For $q=3,4$ it suffices unless
exactly $q$ coordinates remain free.

In this last case reorder their weight bounds
$a_1\ge\cdots\ge a_q$ and put $W=\sum_{i<q}a_i$.
The interior coefficients are $x_i$. Rounding to the nearest
sign works if $\sum_i a_i|x_i|\ge a_q$, since the total
change is then at most $W$. Otherwise in each row the linear
form $F$ on these $q$ coordinates has $|F(x)|<a_q$.
The final row sum at any vertex $v$ is $F(v)-F(x)$.

A row forbids $v$ if $|F(v)-F(x)|>W$. Two vertices forbidden
in opposite directions must be antipodal, since differing at
only $q-1$ or fewer positions allows a change of at most $2W$.
Two forbidden in the same direction differ in at most one
position. Otherwise the absolute value of the average of
their two $F$ values is at most $\sum_{i\le q-2}a_i$, and
adding $|F(x)|$ still gives at most $W$. In the first case
no third forbidden vertex is possible, by uniqueness of
the opposite vertex. In the second case three distinct
vertices cannot all be at distance one from each other.
Thus $q$ rows forbid at most $2q<2^q$ vertices. Use any
remaining vertex to obtain the upper bound $W\le\sum_{i<q}w_i$.

### B8.142 Two rows with a common shift in each row

**Plain statement:** For $q\le2$ and any shifts $d_i\in[-1,1]$
there are signs $\epsilon_p$ with

$$
\left|\sum_p(c_{i,p}-d_i)b_p\epsilon_p\right|\le2w_1
 \qquad(1\le i\le q).
$$

This also holds on any subset of the primes.

**Proof idea:** Shifted row coefficients at distinct primes
now lie in a common interval of length $2w_1$. Reduce to
rounding two coordinates. Round randomly but use only three
vertices of the square. For each row fewer than half the
choices can violate the required bound.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.Cover.common_vertex`](../lean/drafts/CoverTriangle.lean) — A common vertex for the two centered coordinates under the stated range condition.

**Proof.** All columns lie coordinatewise in
$[(-1-d_i)w_1,(1-d_i)w_1]$ in row $i$, since the interval
contains zero. Start at zero and apply the first part of
B8.140. With at most one free coordinate nearest rounding
suffices. With two free columns $A,B$, put their interior
coefficients in the form $2r-1,2s-1$ for $r,s\in[0,1]$.
If $r+s\le1$, realize $rA+sB$ as the mean of a distribution
on $0,A,B$, with respective probabilities $1-r-s,r,s$.
If $r+s>1$ do the same on $A,B,A+B$, with probabilities
$1-s,1-r,r+s-1$. In either triangle each coordinate has
range at most $2w_1$, by the bounds on $A,B,A-B$ in
maximum norm.

Relative to its mean, a coordinate can exceed $w_1$ in
magnitude only on one side. Such an event has probability
strictly less than $1/2$, since the opposite deviations have
magnitude at most $w_1$ if this event occurs. Some vertex
therefore works for both rows. Returning to signs doubles
the possible error, giving $2w_1$.

### B8.143 Limiting scores on a narrow window

**Plain statement:** Fix $q\ge1$ and write $a_p=\log p/(p-1)$.
For real $P\ge2$ define

$$
C_q(P)=\max_{|d_i|,|c_{i,p}|\le1}
 \min_{\epsilon_p=\pm1}\max_{i\le q}
 \left|\sum_{p\le P}(c_{i,p}-d_i)a_p\epsilon_p\right|,
 \qquad C_q=\sup_{P\ge2} C_q(P).
$$

Take $\mathcal F$ from B8.137 with any $h\to0$ in the
unconditional range of [I4.32](I4-tilted-congruences.md) or,
**assuming Dirichlet GRH**, in the conditional range. Here
neither $u$ nor $t$ is required. Then $C_q<\infty$, and for
some fixed $\delta>0$, uniformly in targets and $j\ge1$,

$$
C_q-h-O_q(1/j+n^{-\delta})\le D_q(\mathcal F)
       \le C_q+O_q(n^{-\delta}). \tag{1}
$$

In particular $D_q(\mathcal F)\to C_q$ whenever $j\to\infty$.

**Proof idea:** On a narrow window the same constant may be
subtracted from every coefficient in a row at little cost.
Conversely, when a list is given, use the average coefficients
of a large reserve of primes as those constants. Balance the
first primes with this reserve and round the coefficients to
signs. The remaining free primes meet the residue and window
conditions without contributing much to the scores.

**Lean:** Uncompiled drafts.

- [`Brocard.Draft.Cover.tail_loss`](../lean/drafts/CoverLoss.lean) — Quadratic bound for the finite tail log moment.
- [`Brocard.Draft.Cover.reserve_shift`](../lean/drafts/CoverReserve.lean) — The common fractional sign and the resulting shift in every row.

**The finite optimization.** The maximum exists by compactness,
since only finitely many sign patterns occur. The constants
are nondecreasing in $P$ by extending $c_{i,p}=d_i$ at new
primes. They are bounded by $2q\log2$ by B8.140 starting at
zero and using $a_p\le a_2$. More precisely

$$
0\le C_q-C_q(P)\le 2q\log P/(P-1). \tag{2}
$$

For any longer list of primes first choose signs on the
initial primes attaining the minimum for their given rows.
Then use B8.140 from zero for the remainder.

**Scales.** In the unconditional case use $Y=n^\alpha$
for $\alpha$ in I4.31 and take $\delta=\alpha/4$.
Under Dirichlet GRH in the larger range take $Y=n^{7/8}$
and $\delta=1/8$. Set $P=Y^{1/3}$. The following use
[I4.27](I4-tilted-splits.md) and its elementary estimates:

$$
\sum_{p\le P}|a_p-b_p|\ll P(\log n)/n=o(n^{-\delta}),
 \quad \max_{p>P}b_p\ll(\log P)/P=o(n^{-\delta}).
$$

**Lower bound.** Start with rows attaining $C_q(P)$.
Use their coefficients through $P$ and $d_i$ at all later
primes. This adds $d_i X$ to each shifted row, with
$X=\log(E/D)/n\in(0,h)$. Rounding each coefficient to a
legal precision changes a row by at most
$\sum_{p\le n}(\log p)/(jn)=O(1/j)$ by the prime number
theorem. The replacement of $a_p$ by $b_p$ in the first
$P$ range costs $o(n^{-\delta})$. Now use (2).

**Upper bound.** Given any list, take the reserve
$P<p\le Y/2$ of weight $W=\sum b_p$ there. Then
$W\sim(2/3)\log Y$ whereas $\sum_{p\le P} b_p\sim(\log Y)/3$,
by (2) of I4.27. Set $d_i$ to the average of $c_{i,p}$ on
the reserve weighted by $b_p$. Choose initial signs through $P$
as in the minimum defining $C_q(P)$ for these data. If they
contribute $X_1$ to $X$, use the common fractional sign
$-X_1/W$ on the reserve. This makes the combined contribution
to $X$ zero and gives exactly the shifted rows with weights
$b_p$. Their absolute scores are $\le C_q+o(n^{-\delta})$.

Round the reserve by B8.140 for all $q$ scores and $X$
together. The changes are $o_q(n^{-\delta})$. On $Y/2<p\le Y$
the available mass tends to $\log2$. Use a common fractional
sign again to cancel the remaining contribution to $X$.
It changes each score by at most the magnitude canceled.
Another rounding now costs only $O_q((\log Y)/Y)$, leaving
a fixed prefix with $X_0=o(\sqrt V)$ for $V=\log Y/Y$.

We need signs above $Y$ giving both the required window
and small contributions to every score. Use
$h_0=\min(h,n^{-1})$, decreasing the unused constant margin
by enlarging $a$ slightly within its range if needed.
[I4.34](I4-tilted-congruences.md) with this prefix gives
fair probability asymptotic to
$h_0/(\varphi(B)\sqrt{2\pi V})$ for the residue and
$0<X<h_0$. A particular remaining score exceeds
$n^{-\delta}$ in absolute value with probability at most
$2\exp(-c n^{-2\delta}/V)$ for an absolute $c>0$.
Indeed each centered exponential moment is bounded by
$\exp(s^2 b_p^2/2)$ at argument $s$, using
$\log\cosh x\le x^2/2$. Multiply, use $\sum_{p>Y}b_p^2\sim V$
and optimize the exponential bound on each side. The exponent
$n^{-2\delta}/V$ dominates both $\log(B/h_0)$ and one in
each range. Even after summing over $q$ rows this costs less
than the required probability. Thus the family contains a
pattern satisfying the asserted score bound. I4.34 works
with whatever signs the construction selected at primes
dividing $B$ through $Y$.

### B8.144 One and two guesses after filtering

**Plain statement:** In the filtered families of B8.143,
using **Dirichlet GRH** only in its larger range,

$$
D_1(\mathcal F)=2\log2+o(1),\qquad
 D_2(\mathcal F)=2\log2+o(1)
$$

uniformly over all depths. In contrast a third guess can
guarantee at least $\log3+(\log5)/2-o(1)>2\log2$.
For one or two guesses the least sufficient $j$ is asymptotic
to $(\log n)/(4\log2)$. Without filtering, the one-guess
threshold is twice as large to leading order.

**Proof idea:** The two-row rounding gives the upper bound.
Reverse just the sign at two in an otherwise constant guess.
The balance condition turns this into twice the weight at
two. Three pair reversals also force two signs to agree.

**Lean:** Uncompiled drafts.

- [`Brocard.Draft.Cover.one_reversal`](../lean/drafts/CoverPairs.lean) — A single sign reversal.
- [`Brocard.Draft.Cover.pair_reversals`](../lean/drafts/CoverPairs.lean) — The three pair reversals.

**Proof.** Apply B8.142 with $b_p$ there replaced by $a_p$.
Thus $C_1,C_2\le2\log2$, giving the uniform upper bound by
(1). Guess full precisions with minus at two and plus elsewhere.
The score in magnitude is
$|X-2b_2\epsilon_2|\ge2b_2-h$, proving equality to leading
order since $b_2\to\log2$. For three guesses reverse the
signs of each pair among $2,3,5$ in turn. One pair has equal
signs, giving at least twice the sum of the two smaller
weights minus $h$. The strict limiting comparison follows
from $3\sqrt5>4$. Finally $\max b_p\to\log2$ since
$b_2\to a_2$ and $b_p\le a_p\le a_2$. Apply B8.141 and
compare the uniform bounds above with
$u_j=(\log n-1+o(1))/(2j)$. Any fixed relative margin
in $j$ about the stated threshold decides the strict
inequality eventually.
