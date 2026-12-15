# Joint bounds on each sign

Take a sufficiently large hypothetical Brown index $n$, so
$n!+1=m^2$, $a=(m-1)/2$, $b=a+1$, $m>0$.
Use [E3.102–107](E-signed-radical.md), including its notation
for each sign $D=\pm1$. Thus $\rho_D,w_D$ are the rank and
nullity of the Cassels–Tate pairing on the full dual Selmer
space of the curve $C_D:y^2=x(x^2-2Dm x+D^2)$.
Put

$$
L=\log n,\quad l=\log L,\quad G=l^2/L^3,\quad P=n/L,\quad
 u=(\log2)/2,\quad z=(1-\log2)/2.
$$

Write $U,Z$ for the counts of odd primes $3\bmod4$ with
respectively odd and even **positive** valuation in $n!$.
They are asymptotic to $uP,zP$.

### E3.120 A quantitative bound on a single sign

**Plain statement:** For any fixed $\epsilon>0$ there is a
constant $c_\epsilon>0$ such that at every sufficiently large
Brown index, either both ranks $\rho_D$ are at least
$c_\epsilon\sqrt n\thinspace G$, or some sign satisfies

$$
\min(\rho_D,w_D)\ge (u-\epsilon)P .
$$

In particular there is a single sign with
$\rho_D\gg\sqrt n\thinspace G$ and $w_D\ge Z/2+1$. This requires
no hypothesis on character zeros.

**Proof idea:** A small rank forces a small exceptional count
on the column side. This makes the row set large, so the
quantitative product estimate bounds the number of regular
columns as well. At the opposite sign these two constraints
give a large exceptional block and a large radical. Otherwise
use the lower bound for the sum of the two radicals.

**Lean:** Uncompiled drafts.

- [`Brocard.Draft.Frey.reverse_sign`](../lean/drafts/SingleSign.lean) — Opposite-sign rank and nullity from a small rank, assuming the corresponding rectangle and supply estimates.
- [`Brocard.Draft.Frey.select_sign`](../lean/drafts/SingleSign.lean) — Combining the two directions with the sum of nullities to obtain one common sign.

**Proof.** Fix $0<d<\min(\epsilon/3,u/2)$. By
[E3.117](E-rank-endpoint.md), with $x=y=1$ and both densities
$d$, any rectangle of disjoint sets of odd primes through $n$ of
sizes at least $dP$ has rank at least $c_\epsilon\sqrt n\thinspace G$
for a suitable positive constant. Suppose at one sign
$\rho_D<c_\epsilon\sqrt n\thinspace G$. Use $i$ for the column side
and $j$ for the row side as in E3.106.

By [E3.96](E-pair-of-signs.md) the exceptional population $t_i$
is at most $\rho_D+2=o(P)$. Thus $c_j\ge t_j=(u+o(1))P>dP$,
where $c_j$ counts the odd prime factors on that side. The count
$f_i$ of regular columns must be below $dP$, for otherwise twice
the rank just obtained minus two already exceeds $\rho_D$,
again by E3.96. It follows that

$$
c_i\le Z+t_i+f_i\le(z+d+o(1))P,\qquad
 f_j\ge (1/2-d+o(1))P.
$$

At the other sign we have $\rho_{-D}\ge t_j-2$ by E3.96 and
$w_{-D}\ge f_j-c_i-O(1)$ by (3) of E3.105. This gives the
second alternative since $1/2-z=u$.

Now fix $\epsilon$ with $0<\epsilon<u-z/2$. In the first
alternative take the larger radical, of dimension at least
$Z/2+1$ by (4) of E3.105. In the second use the indicated sign
and $P/(\sqrt n\thinspace G)\to\infty$. The meanings for the elementary
summand and the four-to-two image are the same as in E3.106.
The image still includes rational classes.

### E3.123 The total dimension and the auxiliary prime

**Plain statement:** For some absolute $c_0>0$ and all sufficiently
large Brown indices, one can take

$$
s_++s_-\ge U+c_0 n^{1/3}G
$$

in [E3.97](E-pair-of-signs.md). For a possibly smaller absolute
$c_0>0$, the auxiliary curve of
[E3.101](E-prime-twist.md) can have an orthogonal elementary
summand of dimension at least $k+c_0 n^{1/3}G$, where $k$
counts all odd primes of odd valuation. The same size restriction
$n<\ell$ and $\log\ell\le(5.18\log2+o(1))n$ holds.

**Proof idea:** Apply the estimate on two orientations once
to the regular primes and once to the odd primes of even
valuation. In the first application add the exceptional
dimensions. In the second choose only the even indices of a
suitable minor and use the same prime prescription as before.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.Frey.large_representative`](../lean/drafts/LargeRepresentative.lean) — The residue count ensuring that the selected progression omits all primes through n.

**Proof.** With $B=1$ and no deletions, take $S$ to be the
primes $1\bmod4$ in (3) of
[E3.121](E-factorial-endpoint.md). This gives
$\max(j_+,j_-)\gg n^{1/3}G$, so (2) of E3.97 gives the
sum bound for the dimensions of the two summands.

Next choose $S$ by even valuation. The same bound in E3.121
gives rank $\gg n^{1/3}G$ against the opposite side.
Transposition does not change rank, and quadratic reciprocity
costs at most one as in E3.101. Thus the even rows of the
starting matrix in E3.100 admit a minor of order
$h=\lfloor c n^{1/3}G\rfloor$ for some fixed $c>0$. Use
this $h$ in the rest of the proof of E3.101. Only $k+2h$
signs at most need prescribing and $h=o(n/L)$, so the same
bound on the modulus and hence on the prime holds. The
dimension $k+h-2$ suffices after reducing the constant.
The two applications need not use the same direction.

### E3.124 A lower bound for each sign separately

**Plain statement:** Put

$$
\beta=2-\sqrt3,\qquad e=\frac2{1+\beta}=1+\frac1{\sqrt3},
 \qquad H=n^\beta\frac{l^e}{L^{1+e}} .
$$

For each sign $D=\pm1$ at every sufficiently large Brown
index, $\rho_D\gg H$. Each two-primary Tate–Shafarevich group
has an orthogonal elementary direct summand of dimension
at least a fixed positive multiple of $H$.

**Proof idea:** If the exceptional count is at least $H$, its
block gives the result directly. Otherwise the adjustable
regular cutoff gives a larger prime scale by a logarithmic
factor. The derivative of the resulting rank exponent determines
the powers of both logarithms in $H$.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.CrossResidue.critical_scale`](../lean/drafts/CriticalScale.lean) — The cutoff expansion with exact quadratic remainder and the equality of log powers.

**Proof.** Use the orientation corresponding to $D$.
If its exceptional count $t_i\ge H$, then
$\rho_D\ge t_i-2$ by E3.96. Otherwise apply
[E3.122](E-factorial-endpoint.md) with this $H$,
$\lambda=1/5$, $B=1$ and no deletions. We have
$n^{1/5}\le H\le n^{4/5}$ eventually. Write
$r=(1-\beta)/2$, so $r/(1+r)=\beta$ and
$1/(1+r)^2=2\beta$. The cutoff is

$$
\log X=r L+\tfrac e2(l-\log l).
$$

Taylor expansion with second derivative $O(1/L)$ for
$s\mapsto Ls/(L+s)$ on $s\ge0$ gives

$$
\frac{L\log X}{L+\log X}
 =\beta L+e\beta(l-\log l)+O(l^2/L).
$$

The rank bound (4) of E3.122 is therefore at least a positive
constant times

$$
n^\beta (L/l)^{e\beta}G=H
$$

because $e\beta=2-e$. E3.96 gives twice this regular rank
minus at most two, which suffices. In both cases the bound
comes from the summand constructed there.

### E3.125 The auxiliary endpoint under Dirichlet GRH

**Plain statement:** Assume [Dirichlet GRH, B3.15](B-witness-scales.md).
For the auxiliary summand in E3.123 one can take $\ell>n$
with $\log\ell\le (2(\log2)^2+o(1)) n/L$.

**Proof idea:** Prescribe the signs at the same $k$ primes and
on the chosen minor. Count only these signs for the character
estimate. The minor adds a negligible fraction to the count.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.Frey.prescription`](../lean/drafts/PrimePrescription.lean) — A finite sign prescription from uniform product estimates. The hypothesis on character sums is external.

**Proof.** In [E3.103](E-prime-twist.md) the estimate for
$s$ prescribed signs and a class modulo eight is uniform in
the set of primes from $[1,n]$. The prescription of E3.123
has $k\le s\le k+2h$, hence $s=(\log2+o(1))n/L$. Use the
same proof of E3.103 with this value of $s$. All the local
conditions and the chosen minor are unchanged.
