# Counting exceptional Brown indices at the square-root scale

Let $n\ge8$ be a Brown index with $a=(m-1)/2$, $b=a+1$,
$m>0$, $n!+1=m^2$. Use
[E3.96](E-pair-of-signs.md) for the splitting and
[E3.102](E-signed-radical.md) for the full pairing notation. On side $i=a,b$ let
$P_i$ be its odd primes, $R_i$ those congruent to $1\bmod4$,
$T_i$ those congruent to $3\bmod4$ with odd valuation in $n!$.
Write $Q_i=R_i\cup T_i$ and $t_i=|T_i|$. For $D=+1$ take
$i=b,j=a$, and for $D=-1$ take $i=a,j=b$. Put

$$
j_D=r(P_j,R_i),\qquad l_D=r(P_j,Q_i),\qquad
 d_D=2\max(0,j_D-1)+2\lfloor\max(0,t_i-1)/2\rfloor
$$

with $r$ as in [E3.150](E-rank-tail.md). Thus $l_+$ is
the rank in [E3.85](E-rank-spacing.md). On
$C_D:y^2=x(x^2-2Dm x+D^2)$ the full dual pairing has
rank $\rho_D\ge d_D$ and the two-primary Tate–Shafarevich
group contains a perfect orthogonal elementary summand
of dimension $d_D$, taking that many dimensions in
symplectic pairs if necessary. Here perfect refers to the
pairing on that summand.

Write $L=\log n$, $M=\log L$, $G=M^2/L^3$. For fixed
$\kappa,C>0$ put $H=C\sqrt n\thinspace G/L^\kappa$. For a property
$\mathcal E$ of Brown indices use the absolute count

$$
\mathcal B(\mathcal E)=
 \limsup_{X\to\infty}\frac{(\log\log X)^2}{(\log X)^3}
   \operatorname{card}\lbrace8\le n\le X:n\text{ Brown and }\mathcal E(n)\rbrace.
$$

Use $\rho_f$ of [B8.148](B-moving-band-kernel.md),
unrelated to $\rho_D$. These arguments are unconditional.
They give no estimate for the proportion of Brown indices
satisfying a property.

### E3.153 Low cross ranks and deletion costs

**Plain statement:** For the three properties in the table,
$\mathcal B(\mathcal E)\le 1/(3\rho_f A^2)$.

| Property $\mathcal E$ | $A$ |
| --- | --- |
| $\min_D r(P_j,P_i)\le H$ | $4\kappa$ |
| $\min_D j_D\le H$ | $2\kappa$ |
| $\min_D l_D\le H$ | $2\kappa+\min(4\kappa,1)/4$ |

For the second property one may permit arbitrary prior
deletions of total block weight at most $\lambda nM$ for
any fixed $0\le\lambda<\kappa$, with the bound in (3) of
E3.152 divided by three and $A=2\kappa$.

**Proof idea:** A low rank passes to the same selection on
both sides. For all primes or for the regular ones use the
two corresponding fractions in the deletion theorem. In
the eligible case one side supplies many rows. The other
is therefore almost absent from two different bands, which
we can test in a common direction.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.CrossResidue.selected_rectangle`](../lean/drafts/SelectedRectangle.lean) — Restricting the binary matrix and choosing one dense side, with the tail implications as inputs.

**Proof.** Apply E3.152 with $h(L)=M$ and fractions $1,1/2$
respectively. For $j_D$ restrict both sides to regular primes,
discarding from the deletion list all primes outside this
selection. Ranks only decrease and the deletion cost does
not increase. Use $I_h(X)\sim(\log X)^3/(3(\log\log X)^2)$
from B8.150. These arguments include either orientation in a
single count.

For the last row use $r(Q_j,Q_i)\le l_D$. By
[E3.119](E-factorial-endpoint.md) the larger of $Q_a,Q_b$
has size $\gg n/L$. Call that side positive, the other
negative. By E3.150 with the count substitute at zero, for
each fixed $0<s<4\kappa$ the eligible primes on the negative
side have mass $o(1)$ in units of $n$ above $n/L^s$.
This conclusion works in either direction of the rectangle.
Use B8.150 with $\beta=1$ on each of two disjoint bands,
regular primes above $n/L^s$ and primes $3\bmod4$ of odd
valuation above $n/L^{\min(s,1)}$. By B8.149 their mass
coefficients are $s/2$ and $\min(s,1)/4$. Let $s\uparrow4\kappa$.

### E3.154 The cost of a small pairing in either direction

**Plain statement:** The same estimate
$\mathcal B(\mathcal E)\le 1/(3\rho_f A^2)$ holds with

$$
\mathcal E:\ \min_D d_D\le H,\qquad A=2\kappa+1/4.
$$

This includes every case with $\min_D\rho_D\le H$.
Outside the counted set both curves have perfect elementary
summands of dimension greater than $H$.

**Proof idea:** A small dimension leaves few exceptional
primes on the column side. This makes the opposite side large
and forces almost all the regular primes in the cutoff band
onto it as well. Test the exceptional primes out to the
full stable cutoff, independently of the regular cutoff.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.Frey.small_pairing_side`](../lean/drafts/SmallPairingSide.lean) — Both finite losses and the size of the prime set on the opposite side.

**Proof.** Choose $D$ with $d_D\le H$. We have $t_i\le H+2$
and $j_D\le H/2+1$. The primes in $T_i$ above $n/L$
therefore have normalized block weight $O((H+2)L^2/n)=o(1)$,
since their exponent is at most $L$. By
[E3.71](E-selmer-growth.md),
$t_a+t_b\sim(\log2)n/(2L)$, so $|P_j|\ge t_j\gg n/L$.
Use E3.150 on $P_j,R_i$ with the first cutoff replaced by
the count. For every fixed $0<s<4\kappa$ the normalized
block weight from $R_i$ above $n/L^s$ is $o(1)$.
Orient toward $j$ and apply B8.149–150 on those two
progression selections with respective coefficients
$1/4,s/2$ and bias fractions one. Let $s\uparrow4\kappa$.
The implications for both signs follow from E3.96.

### E3.155 Near-linear dimensions on both curves

**Plain statement:** For $0<\delta\le1$ and any fixed
nonnegative $H_0=n L^{-1-\delta+o(1)}$ we have

$$
\mathcal B(\min_D d_D\le H_0)\le \frac{16}{3\rho_f\delta^2}.    \tag{1}
$$

More generally, for any prescribed $H_0=o(n/L)$ there are
$o((\log X)^3)$ exceptions through $X$ to **both** signs
having elementary summands of dimension greater than $H_0$.
At every sufficiently large Brown index outside the respective
exceptional set, at least one of these signs also has a
four-to-two Selmer image of dimension at least $Z/2$,
where $Z\sim(1-\log2)n/(2L)$ counts the primes $3\bmod4$
of even positive valuation. That image includes rational classes.

**Proof idea:** All but at most two of the exceptional
coordinates on a side contribute to the dimension on its
sign. Count the indices where one of those two prime sets
is small. Use the sum of the two radicals for the further
assertion.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.Frey.both_large_blocks`](../lean/drafts/SmallPairingSide.lean) — The two strict dimension bounds and the four-to-two image on a common sign given the radical sum.

**Proof.** With $q=4$ in [B8.151](B-moving-band-kernel.md)
take all odd exponents in class three and no exponents in
class one. The harmonic density of the odd exponents is
$1/2$, giving $d=1/4$. By E3.96 the condition
$\min_D d_D\le H_0$ forces $\min(t_a,t_b)\le H_0+2$.
Apply B8.152 with $h(L)=\log L$. In (1) adding two preserves
the shape of $H_0$, and the integral in B8.150 gives the
factor $1/3$. The arbitrary-envelope assertion follows from
the last part of B8.152 since $H_0+2=o(n/L)$.
For the last conclusion apply (4) of
[E3.105](E-signed-radical.md) as in E3.106. The larger
radical has dimension at least $Z/2+1$ and the image
on its sign has dimension one less by E3.102.

### E3.156 A fixed fraction of the prime count

**Plain statement:** Let $0<\theta<(\log2)/4$. Count
the Brown indices through $X$ with $\min_D d_D\le (\theta+o(1))n/L$ using a fixed error envelope. With
$g_k=1/2$ on odd $k$, zero otherwise, its limsup after
division by $(\log X)^3$ is bounded by (3) of
[B8.155](B-terminal-projection.md) for every fixed finite
set $P$. At $\theta=1/2048$ this limsup is strictly less
than $1/(6\rho_f)$. Thus, outside a set with that upper
count, **both** two-primary Tate–Shafarevich groups
contain perfect elementary summands of dimension exceeding
$n/(2048\log n)$. One sign also has the image bound of E3.155.

**Proof idea:** Count sparse sides in class three modulo
four at odd exponents. Keep the dyadic coordinate as well,
at the cost of two classes. The lower bound on the squared
projection makes this worthwhile at the specified threshold.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.Support.two_dyadic_classes`](../lean/drafts/OddSignalBound.lean) — The strict bound on the count coefficient once the squared projection exceeds two.

**Proof.** As in E3.155 we need only count indices with
$\min(t_a,t_b)\le(\theta+o(1))n/L$ since adding two costs
$o(n/L)$. For these progressions

$$
\sum_{k\ge1}\frac{g_k}{k(k+1)}
 =\tfrac12\sum_{j\ge1}\big(1/(2j-1)-1/(2j)\big)
 =(\log2)/2
$$

as in [E3.71](E-selmer-growth.md). B8.155 therefore applies.
At the indicated $\theta$ take $P=\lbrace2\rbrace$. B8.156 gives
$2/(3\rho_f(Q+\log2)^2)<1/(6\rho_f)$.
For the last assertion use the sum of the radicals exactly
as in E3.155, including finitely many small indices in
the exceptional set when necessary. This does not assert
that any Brown index lies outside the set.
