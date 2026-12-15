# Counting exceptional windows across all starts

Fix a positive integer $m$. In this note a hit at $i$ means an
occurrence of a specified **unit** residue of $(i!)^m$ modulo $p^j$,
where $p$ is prime and $j\ge1$. In particular $0\le i<p$.
The target can differ between windows and between prime powers.
Write $I(n,H)=\lbrace n,\ldots,n+H\rbrace$ for nonnegative integers $n,H$.

[W1.5](W-shifted-factorial-independence.md) bounds one prime at one
fixed width for $m=1$. Here we count over **all** starts for a given
width and also allow powers. We use the determinant argument from
[U1.23](U-reflected-gap.md) with ordinary evaluation rows. These
AI-written arguments are independent of abc and zero hypotheses.

### W1.15 When the two block equations have a common complex root

**Plain statement:** For gaps $a,b\ge1$ put $s=a+b$ and

$$
F(Z)=\left(\prod_{r=0}^{a-1}(Z-r)\right)^m-1,\qquad
 G(Z)=\left(\prod_{t=1}^b(Z+t)\right)^m-1.
$$

The two polynomials have a common complex root exactly when
$a=b=1$ and $6\mid m$. Otherwise the absolute determinant
$R_{a,b}$ of multiplication by $G$ on $\mathbb Z[Z]/(F)$ satisfies

$$
1\le R_{a,b}\le (s+1)^{m^2ab}.
$$

**Proof idea:** A common root and every one of its conjugates must
lie in the open vertical strip between the two nearest nodes.
Extra factors on either side would give a nonzero algebraic integer
with all conjugates strictly inside the unit disk. The two remaining
unit-circle equations specify the primitive cube roots.

**Lean:** Uncompiled drafts.

- [`Brocard.Draft.FactorialGaps.common_root_gaps`](../lean/drafts/PowerBlockRoots.lean) — The necessary condition in a number field containing the integral root.
- [`Brocard.Draft.FactorialGaps.exceptional_complex_root`](../lean/drafts/PowerBlockRoots.lean) — The converse via a primitive cube root.

**Proof.** Let $\alpha$ be a common root. If $\Re\alpha\ge0$,
then $|\alpha+1|>1$ unless $\alpha=0$, which is impossible by $F$.
The other factors on the right have modulus greater than one.
Likewise $\Re\alpha\le-1$ is impossible using $G(-1)=-1$ and $F$.
Hence $-1<\Re\alpha<0$. Every factor other than $\alpha$ on the
left and $\alpha+1$ on the right has modulus strictly greater than
one. If $a>1$, every conjugate of $\alpha$ has modulus less than
one, impossible since the product of those conjugates is a nonzero
integer up to sign. Indeed the monic minimal polynomial divides the
monic integer polynomial $F$ and has integer coefficients by Gauss's
lemma. If $b>1$ use $\alpha+1$ instead.

For $a=b=1$, $|\alpha|=|\alpha+1|=1$ gives
$\alpha^2+\alpha+1=0$. Now $\alpha$ has order three and
$\alpha+1=-\alpha^2$ has order six, proving both directions.

The matrix of multiplication by $Z$ in the power basis is the
companion matrix of $F$. Triangularizing it over $\mathbb C$ gives
the determinant in the statement as $\left|\prod_{F(\alpha)=0} G(\alpha)\right|$, counting multiplicities. At any root of $F$
some $|\alpha-r|$ is at most one. Hence $|\alpha+t|\le1+r+t\le s$,
and $|G(\alpha)|\le s^{mb}+1\le(s+1)^{mb}$. There are $ma$ factors.
The excluded case is exactly the case of zero determinant.

### W1.16 One determinant pays for every starting index

**Plain statement:** Outside the exception of W1.15 let $e_p(x;a,b)$
count levels $j\ge1$ at which $x,x+a,x+s$ hit the same unit residue
modulo $p^j$. Then

$$
\prod_{x\ge0}\prod_p p^{e_p(x;a,b)}\mid R_{a,b}.              \tag{1}
$$

In particular this product is finite. At the excluded gaps and powers
there are triples of equal units modulo arbitrarily large primes,
at unbounded starts.

**Proof idea:** Cancel the starting factorials in each of two
intervals. Each resulting evaluation row extracts a whole prime
power from the determinant. At a fixed prime the middle indices of
the triples are distinct modulo that prime. This allows all rows to
be used together.

**Lean:** Uncompiled drafts.

- [`Brocard.Draft.FactorialGaps.determinant_evaluations`](../lean/drafts/DeterminantRows.lean) — Row extraction at one prime, assuming the column evaluations. This permits different exponents.
- [`Brocard.Draft.FactorialGaps.arbitrarily_late_triple`](../lean/drafts/SixthPowerTriples.lean) — An exceptional triple beyond each prescribed starting bound.

**Proof.** The levels form an initial segment. For a positive count,
$p>x+s$. Put $z=x+a$. The two block ratios show that $F(z),G(z)$
both vanish at each such level, and this condition suffices when
$p>x+s$. The count is finite since $G(z)>0$. For fixed $p$ let
$x$ run over all starts of positive count. Their $z$ are distinct
roots of the monic $F$ modulo $p$, so there are at most $ma$ of them.

Take the multiplication matrix defining $R_{a,b}$. Each row
$(1,z,\ldots,z^{ma-1})$ annihilates it modulo $p^{e_p(x;a,b)}$.
Reduction of $G$ times a basis monomial modulo the monic $F$ does
not change evaluation at that precision. The rows are independent
modulo $p$ by the Vandermonde determinant on the first columns.
Extend them to an integer square matrix invertible modulo $p$.
Left multiplication now gives all the indicated row factors in the
determinant at once. In particular every prime used divides the same
nonzero integer, proving finiteness and (1).

For the exception take $C=t!$ with $t\ge3$ and any prime $p$ dividing
$C^2+C+1$. Then $p>t$. The least positive residue $z$ of $C$ lies
between $2$ and $p-2$, since $p>3$. We have $z^3=1$ and
$z+1=-z^2$ modulo $p$. For $6\mid m$ the indices $z-1,z,z+1$ give
the required triple. A bounded $z$ cannot serve unbounded primes.
The example concerns arbitrary unit residues. It makes no claim that
the common residue is $-1$.

Write $u=2$ if $6\nmid m$ and $u=3$ otherwise.
Let $k_{p,j}(n,H)$ be the largest number of hits in $I(n,H)$
for one unit residue at that prime power, taken as zero if none.
Let $K_m(n,H)=\max_{p,j}k_{p,j}(n,H)$. These integer maxima exist
since all counts are between zero and $H+1$.
Write $x_+=\max(x,0)$. A star on a gap sum or product omits
$(a,b)=(1,1)$ only if $6\mid m$.

### W1.17 A simultaneous bound for all powers, residues and starts

**Plain statement:** For integers $2\le D\le H$ put $w=0$ if $D=H$ and
$w=\lfloor uH/(D+1)\rfloor$ otherwise. Then

$$
\prod_{n\ge0}\prod_p p^{\sum_{j\ge1}(k_{p,j}(n,H)-u-w) _ +}
 \ \mid\space
 C_m(H,D):=\prod_{a+b\le D}^{\ast}R_{a,b}^{\thinspace H+1-a-b}.            \tag{2}
$$

In particular a prime power exceeding
$(H+1)^{m^2\lfloor H^2/4\rfloor}$ has no unit residue with more
than $u$ occurrences in any such window.

**Proof idea:** From each maximally repeated residue select triples
by moving through the ordered hits. Their total span is bounded by
$uH$, so only a controlled number can be too wide. A triple fits in
at most $H+1-a-b$ windows. Apply (1) at each pair of gaps.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.FactorialGaps.short_span_count`](../lean/drafts/WindowSpanCount.lean) — The finite estimate on starting ranks at an integer cutoff.

**Proof.** Write the $k$ hits as $x_1<\cdots<x_k$. For $1\le i\le k-u$
use the triple $x_i,x_{i+1},x_{i+u}$. For $u=3$ the second gap
is at least two. Each elementary distance $x_{t+1}-x_t$ occurs
in at most $u$ spans. Thus at most $w$ spans exceed $D$ and the
remaining triples are distinct by their starts. This also covers
$k\le u$, with no triples required. The integrality of $D$ matters.
For example at $m=12$, $p=13$, $H=9$, $n=0$, all ten powers are
$1\bmod13$. Taking $D=29/10$ would give $u+w=9$ while the right
side of (2) would be one, since the only candidate pair is omitted.

For each $n,p,j$ take a maximizing residue. A selected triple of
gaps $a,b$ can be used at most once per window and level. The start
$n$ of a containing window belongs to $[x_i+a+b-H,x_i]$.
Sum this count over levels and starts of the triples, then apply (1).
Equivalently apply this proof to every finite subproduct. The positive
integer on the right of (2) ensures there are only finitely many
nontrivial factors. For the final assertion, a single selected triple
at level $j$ already requires $p^j\mid R_{a,b}$, since lower levels
hold too. Take $D=H$ and use W1.15.

### W1.18 Almost every window has multiplicity at most two or three

**Plain statement:** For integers $N\ge0$ and $2\le D\le H$,

$$
\sum_{n\ge N}(K_m(n,H)-u-w) _ +
 \le \frac{m^2\log(D+1)}{\log(N+3)}
       \sum_{s=2}^D(H+1-s)\binom{s+1}{3}.                     \tag{3}
$$

For fixed $m$ and $H=o(N^{1/5})$, all but $o(N)$ starts in
$[N,2N)$ have multiplicity at most $u$, simultaneously for all
unit residues and prime powers. For $m=1$ the bound is two.

**Proof idea:** Each charged occurrence over a start at least $N$
uses a prime greater than $N+2$. Take logarithms of (2) and sum the
product of the two gaps over each total span. Counting all allowed
window positions gives the fifth power of the width.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.FactorialGaps.window_gap_weight`](../lean/drafts/WindowGapWeight.lean) — The exact binomial sum for D = H.

**Proof.** At every start with positive summand choose a maximizing
prime power. Its common residue occurs at least three times, hence
$p\ge N+3$. Use (2) and the upper bound in W1.15. We may include
the omitted pair in the **upper estimate** by adding its positive
weight. The sum of $a(s-a)$ for $1\le a<s$ is $\binom{s+1}3$.
For $D=H$ two successive sums of binomial coefficients give

$$
\sum_{s=2}^H (H+1-s)\binom{s+1}{3}=\binom{H+3}5 .
$$

Thus the exceptional count is at most
$m^2\binom{H+3}5\log(H+1)/\log(N+3)$, which is $o(N)$ in
the stated range. For $H<2$ no three indices are present.
The count concerns the starting positions. It does not imply the
same result at every start.

### W1.19 A single correction factor for all least common multiples

**Plain statement:** For $H\ge2$ write $P_n,L_n$ for the product
and least common multiple of the $H+1$ terms $(i!)^m+1$ on $I(n,H)$.
Even the product of **all** corrections satisfies

$$
\prod_{n\ge0}\frac{P_n}{\gcd(P_n,L_n^u)}\mid C_m(H,H).
$$

For fixed $m$ and $H=o(N^{1/5})$ this gives $P_n\mid L_n^u$
at all but $o(N)$ starts in $[N,2N)$.

**Proof idea:** Count prime valuations one level at a time.
The least common multiple covers $u$ hits per level until the last
nonempty one. Any excess uses the unit residue $-1$ and is covered
by (2), even after charging every window together.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.FactorialGaps.product_corrections`](../lean/drafts/WindowLcmCorrection.lean) — The passage from a simultaneous valuation bound to product divisibility for every finite family.

**Proof.** For a prime $p$, let $r_j$ be the number of terms
divisible by $p^j$ in this window. Put $v=v_p(L_n)$. Then

$$
v_p\left(P_n/\gcd(P_n,L_n^u)\right)
 =\left(\sum_{j=1}^v(r_j-u)\right) _ +
 \le\sum_{j\ge1}(k_{p,j}(n,H)-u) _ + .
$$

Apply (2) and then W1.18 with $D=H$. This is a different regime
from the all-start estimate in [W1.14](W-long-successors.md).
It bounds shared prime powers. It does not exclude an individual square.
