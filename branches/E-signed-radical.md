# How much survives the first pairing?

Use the two signs in [E3.96–97](E-pair-of-signs.md) for
$b=a+1$, $a>0$, $32\mid N=ab$, $m=2a+1$. For $i=a,b$ write

- $P_i$ for the odd prime factors of $i$, $c_i=|P_i|$,
- $R_i$ for its prime factors $1\bmod4$, $f_i=|R_i|$,
- $T_i$ for those $3\bmod4$ with odd valuation, $t_i=|T_i|$,
- $\eta_i=t_i\bmod2$ and $\delta_i=\mathbf1_{2\mid i}$.

Assume $U=t_a+t_b>0$. This holds at every sufficiently large
Brown index by [E3.71](E-selmer-growth.md) and is used for the
negative sign. Below $D=\pm1$. We use the twist notation of
[E3.93](E-twist-pairing.md), with $\pm$ as subscripts for
$D=1,-1$ respectively. We now take the **full** dual Selmer
space $V_D^\ast=\operatorname{Sel} _ {\widehat\phi_D}(C_D/\mathbb Q)$.
Write $W_D$ for the radical of its Cassels–Tate form and
$w_D=\dim W_D$. Dimensions are over the binary field.

### E3.102 Full negative-sign space and both radicals

**Plain statement:** For either sign the $\phi_D$-Selmer group
of $E_D$ is zero. The full dual space at negative sign consists of
positive squareclasses on $\lbrace2\rbrace\cup P_b\cup R_a\cup T_a$,
subject only to odd part one modulo four when $\eta_a=0$. Thus

$$
\dim V_-^\ast=c_b+f_a+t_a+\eta_a.
$$

For either sign, writing $r_D$ for the common Mordell–Weil rank,

$$
\begin{aligned}
 w_D&=\dim\operatorname{Sel} _ 2(E_D)
      =r_D+2+\dim\operatorname{Sha}(E_D)[2],\\
 w_D-1&=\dim\operatorname{im}(
   \operatorname{Sel} _ 4(C_D)\to\operatorname{Sel} _ 2(C_D)),\\
 \dim\operatorname{Sha}(E_D)[2]&=
     \dim\big(2\operatorname{Sha}(C_D)[4]\big).
 \end{aligned} \tag{1}
$$

**Proof idea:** One odd valuation at a prime congruent to three
excludes the negative global class in the first descent. At
infinity the negative parameter now requires positivity in the
dual descent. Compute the remaining local constraints and then
use the isogeny sequences and the radical property. No finiteness
of the Tate–Shafarevich groups is needed.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.Frey.torsion_image`](../lean/drafts/TorsionImage.lean) — Image of two-torsion as doubles of four-torsion under the two maps, assuming injectivity and surjectivity.

**Proof.** For the positive sign see [E3.66, 72 and 75](E-selmer-growth.md).
At either sign the Kummer image on $C_D$ has even valuations
at every finite place by the argument in E3.93. Only $\pm1$
are possible globally. A prime in $T_a\cup T_b$ has trivial
local image by E3.93 and $-1$ is a nonsquare there.

For $D=-1$ put $A=-b$, $B=-a$, so $B=A+1$, $A+B=-m$.
At infinity $C_-$ has the point $(-1,2\sqrt a)$, so the dual
condition is positivity. At odd primes on the indicated support
the image on $C_-$ is trivial by E3.93. At an odd $p\mid N$
outside it we have $p\mid a$, $p\equiv3\bmod4$ and
$F=4N=p^{2j}z$ with $j>0$, $p\nmid z$. The image contains
a nonsquare unit. Indeed choose $s$ with $s^2-z$ nonsquare
modulo $p$. Such an $s$ exists because $t^2=s^2-z$ has
$p-1$ pairs of residues, by factoring $s^2-t^2$. Then
$x=-m+p^j s$ is a nonsquare unit and $x(s^2-z)$ is square locally.
This gives a point of $C_-$ as in [FS3](../docs/research/web-frey-two-selmer-growth.md).
Thus duality forces even valuation at $p$. At odd $p\nmid N$
the equation on $E_-$ itself forces even $x$-valuation by its
unit leading and trailing coefficients. Every unit class is
allowed there by E3.93's orthogonality argument.

At two only $1,-1$ can occur on $C_-$. If $b$ is even,
$-m\equiv1\bmod8$, giving just $1$, and $\eta_a=1$.
For even $a$ repeat (5.4) of FS5 with $B=-a$. A point
$x=-u^2$ for odd $u$ requires

$$
a=\left(\frac{y}{2u^2}\right)^2+
      \left(\frac{u^2-1}{2u}\right)^2.
$$

Conversely, in a representation $a=X^2+Y^2$ over
$\mathbb Q_2$ both coordinates belong to $4\mathbb Z_2$
by $v_2(a)\ge5$ and the valuation calculation in FS4.
Take $u=Y+\sqrt{1+Y^2}$ and $y=2u^2X$. Thus the additional
class occurs exactly when the odd part of $a$ is one modulo
four, or $\eta_a=0$, by [E3.69](E-selmer-growth.md).
Its orthogonal complement imposes the stated condition. When
imposed it costs one dimension since $U>0$.

For (1) use [Fisher, §1, (1) and the two displayed sequences
around it](https://arxiv.org/pdf/1509.03234#page=2) and
[§3, Theorem 3.1](https://arxiv.org/pdf/1509.03234#page=6),
with references as in E3.93. The sequences and radical
statements were checked in the preprint. Taking his isogeny
to be $\widehat\phi_D$ identifies $W_D$ with
$\operatorname{Sel} _ 2(E_D)$ since the opposite Selmer group
is zero. The three rational roots on $E_D$ give rational
two-torsion dimension two. With his isogeny $\phi_D$ the
map $V_D^\ast\to\operatorname{Sel} _ 2(C_D)$ is onto, with kernel
the Kummer class of $(0,0)$ on $E_D$, namely $[D^2N]=[N]$.
This is a nonzero rational line since $U>0$. The pairing is
pulled back along this map by the natural maps to
$\operatorname{Sha}(C_D)$. Its radical downstairs is the
four-to-two image by the multiplication-by-two case in
Fisher §1. Finally $\phi_D$ is injective on
$\operatorname{Sha}(E_D)$ by its zero Selmer group.
Its dual is onto on the other Tate–Shafarevich group by
Theorem 3.1(ii). Hence
$\phi_D(\operatorname{Sha}(E_D))=2\operatorname{Sha}(C_D)$.
Taking two-torsion gives the last line of (1).

### E3.104 The full negative-sign form

**Plain statement:** For $d,e$ in $V_-^\ast$ write
$\alpha_q(d)=v_q(d)\bmod2$ and $d_q=d/q^{v_q(d)}$ for a positive
squarefree representative, and similarly for $e$. Then the pairing
is

$$
\prod_{q\mid a}
 (d_q/q)^{\alpha_q(e)}(e_q/q)^{\alpha_q(d)}. \tag{2}
$$

Here $(z/2)=(-1)^{(z^2-1)/8}$ on odd units, and the product is
over prime divisors, including two when $a$ is even. In particular
the classes supported on $b$ are isotropic. The classes supported
on $R_a$ and on two if $a$ is even pair trivially against every
class supported on $a$.

**Proof idea:** Translate the two negative neighbors in their
natural order, using $-b$ first. The signed local calculations
at odd places remain valid. At two the norm argument distinguishes
the possible signs of the pushout function. Reciprocity then
cancels all places away from $a$.

**Lean:** Uncompiled drafts.

- [`Brocard.Draft.Frey.regular_pair`](../lean/drafts/NegativePair.lean) — The off-diagonal product for primes on the same side, including the prime two.
- [`Brocard.Draft.Frey.negative_dyadic`](../lean/drafts/NegativePair.lean) — The norm identity in the negative-square branch of the dyadic calculation.

**Proof.** Use $A=-b$, $B=-a$ and the pushout $x+A$ instead
of $x-a$. This also pulls back from a two-torsion point
mapping to the dual generator by E3.93–94. The real symbol is
trivial since $e>0$. At odd primes the proof in §14.2 of
[the Selmer paper](../docs/research/web-frey-two-selmer-growth.md)
or E3.94 uses only $B-A=1$, the local supports and the valuations.
Thus on $b$ the symbol is $(d,e) _ p$, on $a$ it is
$(-1)^{(p-1)\alpha_p(d)\alpha_p(e)/2}$, and elsewhere one.
The case of $p\equiv3\bmod4$ with even valuation on $a$
uses that neither class is divisible by $p$.

Write $\chi(d)$ for the parity of the number of prime factors
$3\bmod4$ in $d$, so $(d,-1) _ 2=(-1)^{\chi(d)}$. When $b$ is
even the same two ranges for $v_2(x)$ as in E3.94 show
$[x+A]=[d]$. When $a$ is even they give $[x+A]=[1]$ or
$[-1]$. We claim the resulting symbol for even $a$ is
$(-1)^{\chi(d)\chi(e)}$. If $\eta_a=0$ this follows at once
from E3.102. Otherwise $b=s^2$ locally since $b\equiv1\bmod32$,
and $\chi(a)=1$ where we use the squareclass of $a$. When
$x+A=t^2$, $x=s^2+t^2$ gives $\chi(d)=0$ by E3.69. When
$x+A=-t^2$, the curve equation gives

$$
a/x=1+(y/(xt))^2,
$$

so $\chi(d)=1$. As usual generic points avoid zero denominators.

Multiply the local product by $\prod_v(d,e) _ v=1$.
All places outside $a$ cancel. At each odd prime of $a$ this
removes the diagonal sign in (14.8), and at two if $a$ is even
it removes the first sign in (14.9). This leaves exactly (2).
For products supported on $b$ both exponents vanish at each
prime of $a$. Among different prime generators on $a$ the
off-diagonal exponents come from $(p/q)(q/p)$, trivial if
either prime is one modulo four, and also for a pair involving
two by the definition of $(z/2)$. Thus the stated products are
orthogonal, even when some individual primes $3\bmod4$ are
unavailable singly.

### E3.105 A lower bound for the two radicals

**Plain statement:** Put $\sigma_i=1$ if $i$ is nonsquare and
zero otherwise. Write

$$
l_+=c_a+\delta_a+1-\eta_b,\qquad
 l_-=c_b+\delta_b-1+\eta_a,\qquad
 g_i=f_i+\delta_i.
$$

Then

$$
\begin{aligned}
 w_+&\ge\max\lbrace2,\ l_+-g_b-t_b+2\sigma_b,\ g_b-l_++2\rbrace,\\
 w_-&\ge\max\lbrace2,\ l_--g_a-t_a+2\sigma_a,\space
                      g_a-c_b-\delta_b+2\sigma_b\rbrace.
 \end{aligned} \tag{3}
$$

In particular if $Z$ counts odd primes $3\bmod4$ of **even positive**
valuation in $N$, then

$$
w_++w_-\ge Z+\eta_a-\eta_b+2\sigma_a+2\sigma_b. \tag{4}
$$

**Proof idea:** The lower side in each orientation is isotropic.
A rational torsion image can enlarge it by one. Isotropic spaces
larger than half the ambient dimension force a radical. A second
bound comes from the columns that pair only with the lower side.
The sum counts the primes that occur as rows in one orientation
and are ineligible as columns in the other.

**Lean:** Uncompiled drafts.

- [`Brocard.Draft.Frey.isotropic_radical`](../lean/drafts/IsotropicRadical.lean) — The lower bound on nullity from an isotropic subspace, with no nondegeneracy assumption.
- [`Brocard.Draft.Frey.radical_sum`](../lean/drafts/RadicalSum.lean) — The sum of the two isotropic bounds, with the parity and nonsquare contributions.

**Proof.** In an alternating space of dimension $v$, an
isotropic space of dimension $l$ lies in its own orthogonal
complement. Pairing it with the quotient by itself has rank at
most $v-l$. Hence the radical has dimension at least $2l-v$.
The lower bounds of two in (3) follow from (1).

For $D=1$ use the basis in [§16 of the Selmer paper](../docs/research/web-frey-two-selmer-growth.md).
The lower subspace consists of classes supported on $a$ and
the sign, subject to the dyadic condition. It is isotropic,
of dimension $l_+$, and $\dim V_+^\ast=l_++g_b+t_b$.
Here $\varepsilon=\eta_b$ since $b$ is positive. The
two-torsion point $(-b,0)$ on $E_+$ gives the rational class
$[-b]$ in the radical. If $b$ is nonsquare it has a nonzero
upper coordinate. Adjoin it in that case to get dimension
$l_++\sigma_b$. This proves the first nonconstant bound.
The $g_b$ regular columns including two if present pair
only with the lower subspace. The nonzero rational class
$[-a]$ is in that subspace and the radical. So the map from
these regular columns to the dual of the lower subspace has
rank at most $l_+-1$. Its kernel and the independent class
$[-a]$ give the remaining bound.

For $D=-1$, the subspace supported on $b$ is isotropic by
E3.104 and has dimension at least $l_-$ by E3.102. The full
dimension is $l_-+g_a+t_a$. If $a$ is nonsquare, adjoin the
independent radical class $[a]$ from $(a,0)$ on $E_-$.
This gives the second term for $w_-$. The $g_a$ regular
coordinates on $a$ belong to the full space and annihilate
every class supported on $a$ by E3.104. Their pairing thus
factors through projection onto the $c_b+\delta_b$ coordinates
of $b$, even if the parity condition couples the two sides.
If $b$ is nonsquare the projection contains the nonzero class
of $[b]$, a rational radical vector. The rank is at most
$c_b+\delta_b-\sigma_b$. Add $[b]$ to the resulting kernel
when nonzero to obtain the last bound. Rational points are
in the radical throughout because the pairing is pulled back
from the Tate–Shafarevich group.

Finally $c_a+c_b=f_a+f_b+t_a+t_b+Z$. Add the two bounds
obtained from the isotropic subspaces to get (4). Note that
$\eta_a\ge\eta_b$ as in E3.97, and $\sigma_a+\sigma_b\ge1$
because distinct positive squares cannot be consecutive.

### E3.106 One sign with both a large pairing and a large radical

**Plain statement:** At a Brown index $n$ set $P=n/\log n$,
$u=(\log2)/2$, $z=(1-\log2)/2$ and let $\rho_D$ be the pairing
rank on $V_D^\ast$. For every fixed $0<\tau<1/2$, at all sufficiently
large such indices one can choose a **single** sign $D$ with

$$
\rho_D>n^\tau,\qquad w_D\ge Z/2+1=(z/2+o(1))P. \tag{5}
$$

Thus for the same $C_D$ there is an orthogonal elementary summand
of dimension greater than $n^\tau$ and the four-to-two Selmer
image has dimension at least $Z/2$. Across both signs,

$$
\sum_{D=\pm1}
 \left(r_D+\dim\big(2\operatorname{Sha}(C_D)[4]\big)\right)
 \ge Z-2=(z+o(1))P. \tag{6}
$$

**Proof idea:** If both signs give the desired pairing bound,
take the larger radical. Otherwise a small pairing leaves few
exceptional primes on its column side. Many primes on the row
side force few regular columns as well. Reversing the orientation
then gives both a large exceptional block and a large radical
from regular columns.

**Lean:** Uncompiled drafts.

- [`Brocard.Draft.Frey.survivors`](../lean/drafts/RadicalSum.lean) — The aggregate lower bound for Mordell–Weil ranks and doubles, given the Kummer equalities.
- [`Brocard.Draft.Frey.reverse_sign`](../lean/drafts/SingleSign.lean) — Opposite-sign rank and nullity from a small rank, assuming the corresponding rectangle and supply estimates.

**Proof.** By [E3.71](E-selmer-growth.md) and the fixed-progression
prime count, $U\sim uP$, $Z\sim zP$, $f_a+f_b\sim P/2$.
In particular $U>0$ eventually. Use (4) and (1) for (6).
If both ranks exceed $n^\tau$, (4) gives (5) since
$\eta_a\ge\eta_b$ and at least one $\sigma_i$ is one.

Consider a sign with $\rho_D\le n^\tau$. In its orientation
let $i$ denote the column side and $j$ the row side, so
$(i,j)=(b,a)$ at positive sign and $(a,b)$ at negative sign.
Then [E3.96](E-pair-of-signs.md) gives $t_i\le n^\tau+2$,
so $t_j\sim uP$. In particular $c_j\ge(u-o(1))P$.
We must have $f_i=o(P)$. Otherwise pass to a subsequence
with $f_i\gg P$. Use the product argument of
[E3.77–78](E-cross-residue-rank.md) on the $c_j$ rows
and $f_i$ regular columns, bounding each prime by $n$.
For any $\tau<\lambda<1/2$ the log counts of products of
$\lfloor n^\lambda\rfloor$ distinct primes are each at least
$(1-\lambda-o(1))n^\lambda\log n$. Since $2\lambda<1$,
E3.77 gives regular rank $\gg_\lambda n^\lambda\log n$,
contradicting E3.96.

Thus $c_i\le Z+o(P)$ and $f_j=(1/2+o(1))P$. At the other
sign $-D$ the exceptional block gives
$\rho_{-D}\ge t_j-2=(u+o(1))P$ and the regular-column
bound in (3) gives $w_{-D}\ge f_j-c_i-O(1)\ge(u-o(1))P$.
Since $u>z/2$ this proves (5). A complement to the radical
splits off as in E3.96 and (1) gives the lifting dimension.

The sign in (5) may vary with $n$. The count of surviving
classes includes rational classes. Even a large radical
does not alone force order-four elements of the
Tate–Shafarevich group.

### E3.107 The same sign under a character hypothesis

**Plain statement:** Assume [Dirichlet GRH, B3.15](B-witness-scales.md).
Take $A=E(3)/\sqrt3>19/20$ from [E3.88](E-character-rank.md).
For every fixed $0<c<A/(4\log2)$ and every sufficiently large
Brown index, (5) holds with $\rho_D>c\sqrt n$.

**Proof idea:** At a sign of small pairing rank, the union of
the rows and regular columns accounts for nearly all the eligible
smoothed mass. If both sets contain a positive fraction of
the primes, use products on one set and a character estimate
on the other. Otherwise the opposite sign works as before.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.Frey.reverse_sign`](../lean/drafts/SingleSign.lean) — Opposite-sign rank and nullity from a small rank, assuming the corresponding rectangle and supply estimates.

**Proof.** Only the case $\rho_D\le c\sqrt n$ for at least one
sign needs a change. Use $i,j$ for its two sides as in E3.106.
Again $t_i\le c\sqrt n+2$ by E3.96. The union of $P_j$ and
$R_i$ contains all primes eligible in E3.88 except at most these
$t_i$ primes. Their omitted mass at $3n$ is $O(\sqrt n\log^2 n)=o(n)$.
Thus the larger of the two masses is at least
$(E(3)/2-o(1))n$.

If $f_i\gg P$ on a subsequence, both sets have size
$n^{1-o(1)}$ there, since $t_j\sim uP$. Pass to a further
subsequence fixing the larger-mass side. Use the proof of
[E3.90](E-character-rank.md) on the rectangle of these two
sets, taking products on the other side. That proof only needs
the two sets of odd primes disjoint and through $n$, their
displayed size and mass, and the rank of their own rectangle.
Thus with $y=1$ and $\mu=E(3)/2$ it gives regular rank at least
$(A/(8\log2)-o(1))\sqrt n$. Twice this rank minus two already
exceeds $c\sqrt n$, contradicting E3.96. So $f_i=o(P)$, and
the opposite sign has $\rho_{-D}$ and $w_{-D}$ both at least
$(u-o(1))P$ as in
E3.106. Since $P/\sqrt n\to\infty$, that proves the result.
