# Odd-degree Fermat twists, isogeny fields and two density formulas

**Informal AI mathematics, December 12, 2026.** This note continues
[the geometry supplement](2026-12-12-geometry-supplement.md) and
[the quartic comparison](2026-12-12-quartic-endpoint.md). It uses no
conjectural input. See [E2.28–31](../../branches/E-isogeny-fields.md) for the review.
No human or Lean verification is claimed.

Let $r\ge3$ be odd. For a **Brown index** $j\ge4$ write
$j!+1=m_j^2$, $m_j>0$, and put
$a_j=(m_j-1)/2$, $b_j=a_j+1$, $N_j=a_jb_j=j!/4$. Consider

$$
C_j:\ b_jY^r-a_jX^r=Z^r.
$$

Write $D_r(k,n)$ for the least degree over $\mathbb Q$ of a number
field over which the Jacobians of $C_k,C_n$ are isogenous. There is
no condition on polarizations or on the degree of the map.

For **every odd $r\ge5$** and **every Brown pair $k<n$**, §2 gives
an exact formula using just six pairs of valuation vectors. The
same least field degree suffices for an isomorphism of the curves.
Here are the answers for the known pairs, together with the relative
Dirichlet density $\delta_r$ of primes that distinguish the two
point counts **modulo $r^2$** among primes splitting completely in
any fixed finite abelian $K/\mathbb Q$ containing $\mu_r$, the
$r$-th roots of unity.

| $(k,n)$ | $D_r(k,n)$ | $\delta_r$ |
|---|---:|---:|
| $(4,5)$ | $r^2$ | $(r-1)(6r-11)/r^3$ |
| $(4,7)$ | $r^2$ | $(r-1)(6r-11)/r^3$ |
| $(5,7)$ | $r^2/\gcd(r,3)$ | $(r-1)(4r-6)/r^3$ |

In degree three the entries are $3$ and $4/9$ in all three rows.
Section 6 also decides isogeny over a *specified* number field.
Section 7 gives a separate local test over number fields for two
quartic algebras. None of these comparisons excludes a Brown index.

## 1. Exact counts for the known pairs

Adjoin to $K$ the real $r$-th roots of the four neighbors $a_j,b_j$
to obtain $F$. This field is Galois over $\mathbb Q$. Fix a primitive
$r$-th root $\zeta$ of unity. For a monomial $u$ in the neighbors
with integer exponents define the additive character
$\chi_u:H=\operatorname{Gal}(F/K)\to\mathbb Z/r$ by
$\sigma(u^{1/r})/u^{1/r}=\zeta^{\chi_u(\sigma)}$.
Products of radicands give sums of characters.

For odd $r$, $\chi_u=0$ forces $u$ to be a rational $r$-th power.
Indeed the real root then belongs to $K$. Its conjugates are real
since complex conjugation is central, and the real root is unique.
For $(4,5),(4,7),(5,7)$ respectively, use characters $(x,y,z)$ of

$$
(2,3,5),\qquad (2,3,35),\qquad (5,6,35).
$$

They give a bijection $H\to(\mathbb Z/r)^3$. They determine the
fourth character, respectively $x+y,2(x+y),2y$, hence separate
points. A relation would give a rational $r$-th power. Valuation at
the largest prime forces the last coefficient to vanish modulo $r$,
then the first two squarefree entries have disjoint supports.
Thus all three coefficients vanish and we have $r^3$ distinct
characters. Since distinct complex characters are orthogonal by
translation, $|H|\ge r^3$, proving surjectivity.

Exclude the primes dividing $rN_nN_k$ and those ramified in $F$.
At a rational prime $p$ split completely in $K$, the count on $C_j$
over $\mathbb F_p$ divided by $r$ is congruent modulo $r$ to

$$
S(\chi_{a_j},\chi_{b_j}),\qquad
S(x,y)=[x=0]+[y=0]+[x=y],
$$

evaluated at Frobenius. Brackets denote indicators. Points with
three nonzero coordinates form free orbits of size $r^2$ under
independent scalings of $X,Y$. Each coordinate line contributes
$r$ points precisely when its power test passes. The three tests are
for $a_j,b_j,a_j/b_j$ since $-1$ is an odd power. Frobenius fixes one
root precisely when it fixes them all. These conditions are invariant
under conjugation. By [Sutherland, Theorem 28.9](https://math.mit.edu/classes/18.785/2021fa/LectureNotes28.pdf#page=6)
the relative density is therefore the probability of distinct
residues for independent uniform $x,y,z$. Divide by $[K:\mathbb Q]$
for the absolute density.

When $r\ge5$ the sums lie in $[0,3]$, so compare them as integers.
For the first two pairs put $s=x+y$ and take $w=z$ or $z/2$,
respectively. Conditional on $s$, the sums are $S(x,s-x),S(w,s)$
with $x,w$ independent uniform. At $s=0$ these are $3[x=0]$ and
$1+2[w=0]$, equal with probability $1/r^2$. At $s\ne0$ the first
equals one at exactly $0,s,s/2$, the second at $0,s$. Otherwise
each is zero. Thus

$$
\delta_r=\frac1r(1-r^{-2})+\frac{r-1}{r}\frac{5r-12}{r^2}.
$$

For $(5,7)$ compare $S(x,y),S(z/2,y)$. At $y=0$ they disagree with
probability $2(r-1)/r^2$. Otherwise both are independent indicators
of probability $2/r$, giving

$$
\delta_r=\frac1r\frac{2(r-1)}{r^2}+\frac{r-1}{r}\frac{4(r-2)}{r^2}.
$$

These simplify to the table. At $r=3$ we have
$S(x,y)\equiv[x+y\ne0]\pmod3$. The two product characters
$\chi_{N_k},\chi_{N_n}$ are independent since the second has
$z$-coefficient one and the first is $x+y$. Exactly four of nine
pairs of values have one zero.

## 2. Field degrees for all pairs

For a number field $T$ and $c=(c_1,c_2,c_3)\in(T^\times)^3$ write
$C(c)$ for $\sum_i c_i X_i^r=0$ and $J(c)$ for its Jacobian.
Given another triple $c'$ and a permutation $\pi$, set

$$
v_i=c' _ i/c_{\pi(i)},\qquad A_\pi=v_1/v_3,\qquad B_\pi=v_2/v_3.
$$

**Descent theorem.** For odd $r\ge5$, if $J(c')$ and $J(c)$ are
isogenous over $T$, there is a permutation $\pi$ for which $A_\pi$
and $B_\pi$ are both $r$-th powers in $L=T(\mu_r)$. Thus the curves
are isomorphic over $L$. Send the $i$-th coordinate to position
$\pi(i)$ after scaling by an $r$-th root of $v_i/v_3$.
Sections 3–5 prove the necessity. If the two roots already belong
to $T$, this gives a curve and a Jacobian isomorphism over $T$.

**Rational coefficients.** For odd $r\ge5$ and $c,c'$ over $\mathbb Q$ put

$$
m_\pi=\operatorname{card}\langle A_\pi,B_\pi\rangle
\quad\text{in }\mathbb Q^\times/(\mathbb Q^\times)^r.
$$

The possible degrees of isogeny fields are exactly the union of the
positive multiples of the six $m_\pi$. The same holds for fields of
curve isomorphism. In particular the minimum is $\min_\pi m_\pi$.

Indeed set $K=\mathbb Q(\mu_r)$ and let $E$ be generated over
$\mathbb Q$ by the two real roots for one permutation. Their
monomials span a space of dimension at most $m_\pi$ since monomials
in the same class differ by a rational factor. This space is a field
by multiplication and finite dimension. On the other hand the
characters of $\operatorname{Gal}(KE/K)$ arising from these monomials
form a group of order $m_\pi$ by the real-root argument of §1.
Consequently $m_\pi\le[KE:K]\le[E:\mathbb Q]\le m_\pi$. If the
matching works over $L$, then $KE\subseteq L$ since all choices
of roots belong to $L$. Hence

$$
m_\pi\mid [L:K]=[T:T\cap K]\mid [T:\mathbb Q].
$$

Conversely $E$ realizes this matching, and it has extensions of any
positive degree $d$ by taking a $d$-th root of an element of valuation
one at a finite place and using Eisenstein's criterion.

**Brown pairs in odd degree $r\ge5$.** Take $c=(-a_k,b_k,-1)$,
$c'=(-a_n,b_n,-1)$.
Define $u_p=v_p(A_\pi)$ and $w_p=v_p(B_\pi)$ for rational primes $p$.
Then

$$
g_\pi=\gcd\bigl(r,\ u_p w_q-u_q w_p\text{ for all }p,q\bigr),
\qquad
D_r(k,n)=\frac{r^2}{\max_\pi g_\pi},\qquad m_\pi=\frac{r^2}{g_\pi}.
\tag{1}
$$

In particular $r$ divides every isogeny field degree. Only primes
appearing in the two ratios need be used.

For each prime $\ell\mid r$, some entry of the two valuation vectors
is nonzero modulo $\ell$. Otherwise at each prime the valuation
triples of $c'$ and permuted $c$ differ by a common translation
modulo $\ell$. In each triple at least two entries vanish by
coprimality. The translation must be zero. Thus $N_n/N_k=n!/k!$
would be an $\ell$-th power. For $n-k\ge2$ this contradicts
[Erdős and Selfridge, Theorem 1](https://users.renyi.hu/~p_erdos/1975-46.pdf#page=1).
For $n=k+1$ the reviewed [C5.86](../../ai/C5.86.md) gives just
$4,5$, with quotient $5$. Its [proof](2026-12-12-adjacent-determinants.md)
uses [Berndt and Galway, p. 41 at (2)](https://doi.org/10.1023/A:1009873805276)
through $10^9$ ([P2.1](../../ai/P2.1.md)).

Signs are odd powers, so the two columns modulo $r$ compute $m_\pi$.
Modulo $\ell^e\parallel r$, use the unit entry as pivot. Invertible
row and column operations make one column a coordinate vector and
clear its row in the other. The remaining entries generate the ideal
of the original two-row determinants, since each operation and its
inverse express the new minors as combinations of the old. Thus the
two independent column orders are $\ell^e$ and
$\ell^e/\gcd(\ell^e,g_\pi)$. Multiplying over $\ell$ proves (1).

In the known pairs $n$ itself is prime, with $u_n=1,w_n=0$.
Hence $g_\pi$ is the gcd of $r$ and the exponents of $|B_\pi|$.
Using $|B_\pi|=b_n|c_{\pi(3)}|/|c_{\pi(2)}|$, the gcds of those
exponents alone in permutation order $123,132,213,231,312,321$ are

$$
(1,1,1,1,2,2),\quad (1,1,1,1,1,1),\quad (1,3,1,1,1,1)
$$

respectively. This gives the opening degrees, each dividing all
field degrees in its row.

For general rational triples the minimum need not divide every
degree. At $r=35$, take $c=(2,3,1)$ and
$c'=(2^{21}3^{15},2^{15}3^{21},1)$. The identity and the transposition
of the first two positions give $m_\pi=7,5$ respectively by taking
valuations at $2,3$. Modulo five the valuation pairs of $c'$ agree
with those of $c$ in order, and modulo seven they agree in swapped
order. No nonzero translation preserves the three distinct pairs
at either prime, since it would have orbits of length five or seven.
Thus all other $m_\pi$ are divisible by both primes.

**Descent to $T$ for prime powers.** If $r=p^e$ with $p$ odd, then
$T^\times\cap (L^\times)^r=(T^\times)^r$.
To see this, write $G=\operatorname{Gal}(L/T)$ as a subgroup
of $(\mathbb Z/r)^\times$ via its action on $\zeta$. For a root $z$
write $u(z)=\zeta^{f(u)}z$. Replacing $z$ by $\zeta^b z$ adds
$(u-1)b$ to $f(u)$. Commutativity gives
$(u-1)f(v)=(v-1)f(u)$. If some $u-1$ is a unit we can make $f(u)=0$,
which kills all $f(v)$.

Otherwise, for nontrivial $G$ take $u$ minimizing
$s=v_p(u-1)<e$ among nonidentity elements, using integer lifts.
Here $s\ge1$. The binomial expansion gives
$v_p(u^{p^j}-1)=s+j$ by induction. Hence $u$ generates $G$, since
its order $m=p^{e-s}$ counts all units congruent to one modulo $p^s$.
Now $(1+u+\cdots+u^{m-1})f(u)=0$ modulo $p^e$. The multiplier has
valuation $e-s$, so $p^s\mid f(u)$ and we can again make $f(u)=0$.
This proves the assertion. Thus in these degrees $r\ge5$ isogeny over
$T$ is equivalent to curve isomorphism over $T$.

## 3. What an isogeny preserves

We give the character argument, including the case of two permutation
orbits in one Hodge type. It develops [§3 of the geometry
supplement](2026-12-12-geometry-supplement.md).

Fix $T,c,c',L$ as in §2, odd $r\ge3$ and an embedding in $\mathbb C$. Adjoin
$r$-th roots of the six coefficients to $L$. On the Galois group
over $L$ of this extension, let $X=(x_1,x_2,x_3)$ and $Y=(y_1,y_2,y_3)$
be the characters of the chosen roots for $c$ and $c'$, respectively,
as in §1. Let $M$ be the finite group of all such $\mathbb Z/r$-valued
characters, written additively.
Say two triples are equivalent if one is a permutation of the other
plus a common translation in $M$. This is precisely the desired
matching in §2, because equality of the three character differences
means the two normalized roots are fixed over $L$.

Let $P$ be the Fermat curve $\sum X_i^r=0$ and $J$ its Jacobian.
On $H^1(P,\mathbb C)$ the diagonal $r$-th roots of unity have
one-dimensional eigenlines labeled by triples
$\alpha=(i,j,l)$ of nonzero residues of sum zero modulo $r$.
The line is holomorphic exactly when the least positive residues
sum to $r$, by [Aoki, Theorem 1.1(i) and Corollary 1.2](https://archive.mpim-bonn.mpg.de/id/eprint/1240/1/preprint_1989_82.pdf#page=9).
Use the same lines on $H^1(J,\mathbb C)$ by the period description
of [Milne, Theorem 2.5](https://www.jmilne.org/math/xnotes/JVs.pdf#page=8).
Integration identifies the homology lattices and the holomorphic
forms. Changing the base point translates the target, acting trivially
on cohomology.

The **type** of $\alpha$ lists the residue sums of $t\alpha$ for
all units $t$ modulo $r$. A geometric endomorphism of $J$ preserves
each type on pullback. Indeed it preserves the two Hodge summands
and has a rational matrix on rational cohomology. For $v\in(\mathbb Z/r)^3$
let $d_v$ scale coordinate $i$ by $\zeta^{v_i}$. The projector

$$
P_\alpha=r^{-3}\sum_v\zeta^{-\alpha\cdot v}d_v^\ast
$$

has coefficients in $K=\mathbb Q(\zeta)$. Conjugating matrices by
$\zeta\mapsto\zeta^t$ sends a nonzero block from $\alpha$ to $\beta$
to a nonzero block from $t\alpha$ to $t\beta$. Their Hodge summands
must agree for every $t$.

For a permutation orbit $O$ let $W_O(X)$ be the multiset of
$\alpha\cdot X$ for $\alpha\in O$, counting each distinct triple
once. Translation of $X$ changes no weight. We need two consequences.

1. For a type consisting of one orbit $O$,
   $W_O(X)=W_O(Y)$.
2. For a type consisting of two orbits $O,R$ there exists $z\in M$
   with

   $$W_O(X)\sqcup (W_R(X)+z)=W_O(Y)\sqcup (W_R(Y)+z). \tag{2}$$

To prove them, take the pullback algebra of geometric endomorphisms
of $J$ over $\overline{\mathbb Q}$ with rational coefficients and
extend scalars to $K$. Its Betti realization remains injective, since
a homomorphism of complex tori is determined by the map of lattices.
Each projected space $P_\beta\mathcal E P_\alpha$ in this algebra
$\mathcal E$ has dimension at most one over $K$, since the projectors
already have rank one over $K$.

Now use a different action. An automorphism $g$ fixing $L$ conjugates
the defining coefficients of geometric maps, fixing the added scalars
and diagonal projectors. It acts by a scalar on any nonzero projected
space. Composing on either side with permutations defined over $L$
identifies these actions for all entries between the same two
permutation orbits. Within one orbit the projected permutation spans
the space, so the scalar is one. When both directions occur between
two orbits their scalars are reciprocal. Indeed we can align the
intermediate lines by permutation, and composing two nonzero maps
between lines in reverse directions gives a nonzero diagonal entry.

Identify each twist with $P$ by multiplying coordinates by the chosen
roots, using the induced maps on Jacobians. Transport an isogeny
$J(c')\to J(c)$ over $T$ to an endomorphism $\Phi$ of $J$. Then
$g\Phi=d_X(g)\Phi d_Y(g)^{-1}$, where $d_X(g)$ is diagonal with
entries $\zeta^{x_i(g)}$, and similarly for $Y$. Thus on a nonzero
pullback block from $\alpha$ to $\beta$ the scalar just computed is

$$
\zeta^{\alpha\cdot X(g)-\beta\cdot Y(g)}.
$$

Here $X(g),Y(g)$ use the restriction of $g$ to the field of the
roots. This holds for every $g$ fixing $L$. The pullback is invertible,
so the determinant on each type matches source lines to target lines
through nonzero blocks. A match within one orbit preserves the weight.
If two orbits exchange lines, they do so in both directions. The
common difference from $O$ to $R$ defines $z$ in (2), and the reverse
difference is $-z$. With no exchange take $z=0$.

**Degree three.** The line $(1,1,1)$ is alone in its type. Thus the
product ratio $\prod_i c' _ i/\prod_i c_i$ must be a cube in $L$, hence
in $T$ by §2. Conversely choose cube roots of the three coefficient
ratios with product in $T$. The resulting diagonal curve isomorphism
induces a Jacobian isomorphism over $T$. Its conjugates differ by
diagonal cube roots of product one, acting trivially on both
$(1,1,1)$ and $(2,2,2)$, hence on the Jacobian by faithfulness.
Here and in §6, Galois invariance gives descent by
[Stacks, Lemma 35.35.11 and Remark 35.35.12](https://stacks.math.columbia.edu/tag/040L)
over a finite Galois field of definition.
For Brown pairs the product ratio $n!/k!$ is not a cube by §2.
Adjoining its cube root gives degree three, which divides every
isogeny field degree.

### Which types are needed?

For odd $r\ge5$ outside $9,15,21$, the type of $(1,1,-2)$ has one
orbit. When $3\mid r$ and $r\ge27$, we also use the single orbit
of $(1,3,-4)$ and, if $\gcd(r,35)>1$, that of $(1,9,-10)$.

Here is the verification. When $\beta$ has the type of a listed
$\alpha$, concatenate $\alpha$ with $-\beta$. These are two
zero-sum triples with total residue sum $3r$ after every unit
multiplication. The sextuple is primitive since it contains one.
Outside [Aoki's exceptional list](https://archive.mpim-bonn.mpg.de/id/eprint/1240/1/preprint_1989_82.pdf#page=4),
whose odd entries are $3,9,15,21,39$, apply [Theorem 0.3](https://archive.mpim-bonn.mpg.de/id/eprint/1240/1/preprint_1989_82.pdf#page=6).
For odd $r$ only (1) and (9) there are possible. In (1) the entries
come in opposite pairs. Each pair crosses the two triples since
their coordinates are nonzero, proving the assertion. In (9) write
$r=3h$. The six entries are

$$
a,\quad 2a,\quad -3a,\quad h+a,\quad 2h+a,\quad -2a.
$$

Here $h\ge9$ and $a$ is a unit modulo $h$ since one entry is one.
The multipliers $1,2,-3,-2$ are distinct modulo $h$, and the three
lifts of $a$ are distinct modulo $r$. This rules out two ones.

For $(1,t,-1-t)$ with $t=3$ the entries are distinct modulo $h$
since their pairwise differences have magnitudes $2,5,7$. For $t=9$
in the indicated range, $h$ is a multiple of five or seven and
$h\ge15$, so it divides none of $8,11,19$. Thus at most one lift
of $a$ occurs. The opposite pair $2a,-2a$ cannot occur together.
The triple must use a lift of $a$, one of $\pm2a$ and $-3a$.
The negative choice would force $h\mid4a$. The positive choice
forces the lift to be $a$ and gives a doubling pair $a,2a$. Neither
listed triple contains one modulo $r$, by direct subtraction
($r\ge27$ for $t=3$ and $r\ge45$ for $t=9$).

For the remaining small types the following is an exhaustive
certificate. Start with $1\le i\le\lfloor r/3\rfloor$,
$i\le j\le\lfloor(r-i)/2\rfloor$, $l=r-i-j$. This gives all unordered
triples with initial residue sum $r$. For each successive unit
$1<t<r/2$ retain a triple if
$(ti\bmod r)+(tj\bmod r)<r$ has the same truth value as for the
first triple in the row. These are all the tests since negating a
unit complements the condition. The counts include the initial list.

| $r$ | Units after $1$ | Counts | All surviving unordered triples |
|---|---|---|---|
| 9 | $2,4$ | $7,3,1$ | $(3,3,3)$ |
| 9 | $2,4$ | $7,4,2$ | $(1,1,7),(1,3,5)$ |
| 15 | $2,4,7$ | $19,7,3,1$ | $(5,5,5)$ |
| 15 | $2,4,7$ | $19,12,8,2$ | $(1,1,13),(1,5,9)$ |
| 15 | $2,4,7$ | $19,12,4,2$ | $(3,3,9),(1,3,11)$ |
| 21 | $2,4,5,8,10$ | $37,12,3,2,1,1$ | $(7,7,7)$ |
| 21 | $2,4,5,8,10$ | $37,25,9,5,2,1$ | $(3,3,15)$ |
| 21 | $2,4,5,8,10$ | $37,25,16,8,4,1$ | $(1,6,14)$ |
| 39 | $2,4,5,7,8,10,11,14,16,17,19$ | $127,37,12,6,3,2,2,2,1,1,1,1$ | $(13,13,13)$ |
| 39 | $2,4,5,7,8,10,11,14,16,17,19$ | $127,90,65,37,18,13,11,8,4,3,1,1$ | $(1,1,37)$ |
| 39 | $2,4,5,7,8,10,11,14,16,17,19$ | $127,90,65,37,18,13,2,2,1,1,1,1$ | $(1,3,35)$ |

## 4. Recovering a triple from single-orbit types

Write $S_X=\sum x_i$ and put

$$
A(X)=\lbrace S_X-3x_i:1\le i\le3\rbrace
$$

as a multiset. Assume first $r\notin\lbrace9,15,21\rbrace$, $r$ odd and
$r\ge5$. The orbit of $(1,1,-2)$ gives $A(X)=A(Y)$. Match the
three entries by permuting $Y$, and translate the two triples
separately so $x_3=y_3=0$. Now $S_X=S_Y$ and

$$
X=(x,y,0),\qquad Y=(x+e,y-e,0),\qquad 3e=0.
$$

This suffices if $3\nmid r$. Suppose $e\ne0$, so $3\mid r$ and
$r\ge27$. Use $t=3$ and, when $\gcd(r,35)>1$, also $t=9$.

Let $P,Q$ be the weight multisets of $X$ for the even and odd
permutations of $(1,t,-1-t)$ respectively. Passing to $Y$ adds $e$
to every weight in $P$ and subtracts $e$ from each in $Q$, since
$t\equiv0\bmod3$. Thus

$$
P\sqcup Q=(P+e)\sqcup(Q-e).
$$

Regard multisets as multiplicity functions. The signed difference
$P-(Q-e)$ is invariant under translation by $e$.

**If this difference is nonzero**, both its positive and negative
parts have mass at least three, since each is constant on cosets of
$\langle e\rangle$. Both masses are at most three. Hence $P$ and
$Q$ are each one whole coset, without repetition. The sum of the
three weights in each is zero, so every weight is killed by three.
Swapping two coefficients shows $3(t-1)(x_i-x_j)=0$ and
$3(t+2)(x_i-x_j)=0$ for every pair. Since $\gcd(t-1,t+2)=1$,
we have $3x=3y=0$. Now $P=\lbrace x,y-x,-y\rbrace$, so $x+y=e$ or $-e$
by distinctness. In the first case $Y$ is a permutation of $X-x$,
and in the second of $X-y$.

**Otherwise match $P$ to $Q$** with each matched weight increasing
by $e$. Every such bijection of labeled permutations is obtained
either by swapping two fixed positions or by swapping two fixed
coefficient values. Indeed left and right multiplication by
transpositions give six different bijections. Equality between the
two kinds would force a transposition to commute with a three-cycle.

For a fixed swap of positions $i,j$, the three increases are
$x_i-x_j$ times $t-1,-1-2t,t+2$ up to an overall sign. Two
multipliers differ by three, so $3(x_i-x_j)=0$. Write $X'$ for
$X$ with the positions swapped. The entries of $Y-X'$ are all
killed by three, and every even weight on $Y-X'$ is zero. Modulo
three the coefficient triples are the cyclic rotations of
$(1,0,-1)$, so $Y-X'$ is constant. This gives equivalence.

It remains only that for **every** $t$ used the matching swaps two
fixed coefficient values. Then for a signed difference $s$ of
these coefficients we have

$$
s(x_1-x_2)=s(x_2-x_3)=s(x_3-x_1)=e
$$

after choosing the sign. Thus $3s$ kills $x,y$. For $t=3$ the
possible magnitudes are $2,5,7$. If needed $t=9$ gives $8,11,19$.
No odd prime divides a choice from each list. Since $r$ is odd,
this gives $3x=3y=0$ in every case. The multiplier $s$ is a unit
modulo three, so the cyclic differences are equal, giving $y=-x$.
Now $P$ has three copies of $x$ and $Q$ three of $-x$. Hence
$e=-2x=x$ and $Y$ just interchanges $x,y$. This proves the theorem
in all these degrees.

## 5. Degrees 9, 15 and 21

We first record a fact about triples in any finite abelian group of
odd order. In addition to $A(X)$ form the six ordered differences

$$
D(X)=\lbrace x_i-x_j:i\ne j\rbrace.
$$

If both $D$ and $A$ agree for two triples, they are equivalent.
In fact the three directed edges around each triangle sum to zero.
Equality of $D$ matches their values up to signs and reordering.
The edges whose signs change must sum to zero since two is invertible.
If just one changes it is zero, and if two change the third is zero.
Thus a common sign suffices. Reordering the three edges amounts to a
cyclic rotation or reversal, so the vertices agree up to translation,
permutation and possibly negation. In the last case $A(X)=-A(X)$.
This multiset of size three must contain zero. Some $x_i$ is then
the midpoint of the other two, so $X$ and $-X$ are equivalent.

**Degrees 9 and 15.** Write $r=3h$ with $h=3$ or $5$. The singleton
type $(h,h,h)$ gives $hS_X=hS_Y$. The other orbit in the type of
$(1,1,-2)$ is $(1,h,2h-1)$. Its six weights on $X$ are
$hS_X+(h-1)D(X)$. Write $\Delta A=A(X)-A(Y)$ and
$\Delta D=D(X)-D(Y)$ as signed multiplicity functions. By (2),
$\Delta A$ is the negative of a translate of the image of
$\Delta D$ under multiplication by $h-1$, a unit modulo $r$.

Put $H=\lbrace v\in M:hv=0\rbrace$. As $3M\subseteq H$ and $S_X-S_Y\in H$,
$\Delta A$ is supported on one coset of $H$. Thus so is $\Delta D$.
Since $\Delta D$ is invariant under negation and $M/H$ has odd
order, it vanishes outside $H$.

If the three entries of $X$ are distinct modulo $H$, all six
differences lie outside $H$, so $D$ agrees in full. If exactly two
entries coincide modulo $H$, the four differences outside $H$ are
$u,v,-u,-v$ with $u,v$ in the same nonzero coset. The opposite
coset is distinct, so the remaining differences $\pm(u-v)$ are
determined as well. In both cases $\Delta D=0$ forces $\Delta A=0$,
giving equivalence by the preceding fact.

Otherwise translate both triples into $H$, possible since neither
has any difference outside $H$. For $r=9$, $A(X)$ now consists of
three copies of $S_X$, and likewise for $Y$. If the sums differ, $\Delta A$ has
one positive and one negative location. Yet it is invariant under a
reflection $v\mapsto 2z-v$ as a translate of a negation-invariant
function. Such a reflection has only one fixed point, a contradiction.
Hence $\Delta A=\Delta D=0$.

For $r=15$ use the type consisting of $(3,3,9)$ and $(1,3,11)$.
Modulo five the former is $3(1,1,-2)$ and the latter is $(1,-2,1)$.
Thus the first orbit gives the image of $A$ under multiplication by
three, the second two copies of $A$. By (2) the sum of absolute
multiplicities of $\Delta A$ equals twice itself, since multiplication
by three is injective on $H$ and translation preserves this sum.
So $\Delta A=0$, giving equivalence since three is invertible on $H$.

**Degree 21.** Write the entries of $X$ as $(u_i,v_i)$ in the
components killed by three and seven respectively. Use primes on
these letters for $Y$. The orbit of $(3,3,15)=3(1,1,-2)\bmod21$
allows us to match $v_i'=v_i$ by permutation and translation,
since three is invertible on the second component. The singleton
$(7,7,7)$ gives $\sum u_i=\sum u_i'$. Finally $(1,6,14)$ gives the
same multiset on the two sides of the six pairs

$$
(u_i-u_k,\ v_i-v_j),\qquad i,j,k\text{ distinct}.
$$

If all $v_i$ agree, we know all six differences of the $u_i$, and
$A$ for this component is three copies of $\sum_i u_i$. Apply
the initial fact. If $v_1=v_2\ne v_3$,
the pairs with second coordinate $v_3-v_1$ recover
$\lbrace u_3-u_1,u_3-u_2\rbrace$, enough up to interchanging positions one
and two. For distinct $v_i$ the six ordered differences distinguish
all six pairs unless one $v_i$ is a midpoint, as follows by equating
two differences. In that case label $v_1-v_2=v_2-v_3=w\ne0$.
The values $2w,-2w$ occur once each, recovering
$u_1-u_2,u_3-u_2$. In every case the triples are equivalent.
This completes the proof of §2.

## 6. Isogeny over a specified number field

The field degree formula in §2 allows the field to vary. Here is an
exact test when $T$ is fixed. For the two triples over $T$ of §2,
let $r\ge3$ be odd and write $L_d=T(\mu_d)$. Then $J(c')$ and
$J(c)$ are isogenous over $T$ if and only if both conditions hold.

* For **each** $d\mid r$ with $d\ge5$, there is a permutation $\pi_d$
  for which $A_{\pi_d},B_{\pi_d}$ are $d$-th powers in $L_d$. The
  permutation may depend on $d$.
* If $3\mid r$, the product ratio $\prod_i c' _ i/\prod_i c_i$ is
  a cube in $T$.

**Which orders can mix?** For two lines of the same type let
$m$ be the least common multiple of the additive orders of their
labels. Divide both labels by $r/m$ and work modulo $m$. The types
still agree since every unit modulo $m$ lifts to one modulo $r$.
Their orders are unchanged and the resulting sextuple as in §3 is
primitive by definition of $m$.

If the two orders differ, they must be $m$ and $m/3$, with
$3\nmid(m/3)$. Indeed outside the exceptional list in §3, Aoki's
case (1) gives equal orders. In case (9) write $m=3h$ as there.
Primitivity gives $\gcd(a,h)=1$. The triple containing the displayed
$2a$ cannot contain $-2a$, nor can its two other entries both
reduce to $a$ modulo $h$, since $h\nmid4a$. Thus it must contain
$-3a$ and the lift $a$ itself. Its order is $m/\gcd(a,3)$, while
the complementary triple has order $m$ since
$\gcd(h+a,2h+a)=1$. If $3\mid a$ then $3\nmid h$.
For $m=3$ there is nothing to check. For $m=9,15,21,39$ the only
possibility needing exclusion is an order-three label matching
a higher order. The order-three labels are $\pm(m/3,m/3,m/3)$,
each alone in its type by the table in §3 and negation.

**Necessity.** Let $d>1$ divide $r$. Suppose first $3\mid d$ or
$3\nmid r$. The lines whose labels have order dividing $d$ form
entire types. Indeed if the smaller of two different orders divides
$d$, the missing factor three is already in $d$ and is coprime to
that smaller order. The transported isogeny is invertible on their
sum. Their labels are $(r/d)\alpha$ for the degree $d$ labels
$\alpha$, with the same type comparisons by lifting units.

We may therefore run §§3–5 on precisely these lines in degree $d$.
To see the field of definition carefully, let the absolute Galois
group of $T$ act on the endomorphism algebra by conjugating geometric
maps, **fixing the added scalars** in $K=\mathbb Q(\zeta_r)$.
If $g(\zeta_r)=\zeta_r^u$, the diagonal maps are raised to their
$u$-th powers, so the character average $P_\lambda$ goes to
$P_{u^{-1}\lambda}$. All the selected projectors are fixed over
$L_d$. The multipliers in §3 on these lines use only the characters
of $d$-th roots, obtained by raising the chosen $r$-th roots to
$r/d$. Thus the single-orbit and two-orbit rules hold over $L_d$
and give the required test, including the cubic argument at $d=3$.

If $3\mid r$ but $3\nmid d$ and $d\ge5$, apply this to $3d$.
The resulting ratios have $d$-th roots in $L_{3d}$. Since
$[L_{3d}:L_d]\le2$ is coprime to $d$, taking norms and using
Bézout's identity gives $d$-th roots in $L_d$.

**Sufficiency.** For each $d\mid r$, $d\ge5$, construct a geometric
isomorphism $f_d:C(c')\to C(c)$ in degree $r$ using $\pi_d$.
Choose scalings $\rho_i$ with $\rho_i^r=v_i/v_3$ and
$\rho_i^{r/d}\in L_d$ by extracting $(r/d)$-th roots of the
given $d$-th roots. At $d=3$, when needed, take the identity
permutation, use $\rho_i^r=c' _ i/c_i$, and choose the roots so that
$(\prod_i\rho_i)^{r/3}\in T$. This is possible by adjusting one
root by an $r$-th root of unity.

Use $f_d$ also for the induced Jacobian map. The same diagonal
projectors work on every twist, since the identifications with the
Fermat curve commute with diagonal scalings. For each label $\lambda$
of exact order $d$ on $J(c)$ the projected pullback $f_d^\ast P_\lambda$
is fixed over $L_d$ in the rational space of geometric homomorphisms
extended to $K$, with the action just described. For $d\ge5$
a conjugate of $f_d$ over $L_d$ differs by diagonal factors whose
$(r/d)$-th powers are one, so they act trivially on that line.
For $d=3$ the product of those powers is one, which suffices
since the labels have three equal entries.

The stabilizer of $P_\lambda$ is exactly the absolute Galois group
of $L_d$, by the formula for $u^{-1}\lambda$. Sum the conjugates
of $f_d^\ast P_\lambda$ over lifts of the elements of
$\operatorname{Gal}(L_d/T)$. The sum is invariant and uses each
line in that orbit once. Sum in turn over the orbits of all labels.
Each source line contributes one nonzero entry. Its target label
is obtained by the same permutation for all lines of order $d$,
because conjugation changes only the scalings. Thus the whole
matrix is invertible.

Finally expand this invariant map in a rational basis of $K$.
Its coefficients are rational combinations of homomorphisms defined
over $T$, by clearing denominators and Galois descent. The determinant
of their general linear combination on cohomology is a nonzero
polynomial, since the original combination is invertible. It remains
nonzero at some integer tuple, as the integers are infinite. Clear
denominators again. The resulting homomorphism over $T$ is an isogeny
since it is invertible on rational first homology.

**Why the smaller divisors matter.** Set $r=21$,
$K=\mathbb Q(\zeta_{21})$, $\alpha=\sqrt[3]2$ real and $E=K(\alpha)$.
The real-root argument of §1 gives $[E:K]=3$. Let $T$ be the fixed
field of the order-three automorphism of $E$ sending
$\zeta_{21}\mapsto\zeta_{21}^4$ and $\alpha\mapsto\zeta_3\alpha$.
These prescriptions respect the minimal polynomial and fix $\zeta_3$.
Since $[E:T]=3$ and $\zeta_{21}\notin T$, we have $L_{21}=E$.
Take $c=(1,1,1)$. For $c'=(2^7,1,1)$ the tests at $21$ and $7$
pass since $\alpha^{21}=2^7$. The product ratio fails the cubic
test since $2^7=4^3\cdot2$ and no cube root of two is fixed.

With $c'=(2^7,2^{-7},1)$ all tests pass, so the Jacobians are
isogenous over $T$. The curves are not isomorphic there. Every
geometric isomorphism is a permutation and diagonal scaling by
the Fermat automorphism theorem of [Bolaños Ortiz, Díaz and Romero
Rojas, §3 and Theorem 3.1](https://dialnet.unirioja.es/descarga/articulo/5752623.pdf#page=3),
after one such identification. Over $T$ its scaling ratios would
belong to $T$, since each is the constant quotient of a pair of
corresponding coordinate ratios. One would satisfy $z^{21}=2^7$.
But $z^3/2$ would be a seventh root of unity in $T$, necessarily
one by the fourth-power action. This again requires a cube root
of two in $T$.

## 7. A separate local comparison of quartic algebras

Let $K$ be a number field and let $a,b\in K^\times$ be arbitrary.
Put $N=ab$ and compare

$$
K[X]/(X^4-N),\qquad K[Y]/(Y^4-a/b).
$$

They are isomorphic over $K$ if and only if they are isomorphic at
all completions. In the case of global failure the Dirichlet density
of finite places of failure is

$$
\frac1{[K(\mathrm i):K]\thinspace2^d},\qquad
d=\dim_{\mathbb F_2}\langle[a],[b]\rangle
\text{ in }K(\mathrm i)^\times/K(\mathrm i)^{\times2}.
\tag{3}
$$

**Algebra test.** Over any characteristic-zero field the criterion
is that one of $a,-a,b,-b$ be a square, including when the algebras
are products of fields. If $t^2=\pm b$ take $Y=X/t$. If $t^2=\pm a$
take $Y=t/X$. Each image generates.

Conversely, if $N$ is nonsquare, write $x$ for the class of $X$,
$s=x^2$ and $E=K(s)$. If the first algebra is a field, any generating
image $y=u+vx$ with $u,v\in E$ satisfies $by^2=\pm s$. Thus $uv=0$,
$v\ne0$, and $v^2=\pm1/b$. A scalar is square in $E$ exactly when
it or its quotient by $N$ is square in $K$, by squaring in the basis
$1,s$. This proves necessity. If the first algebra is a product then
$s$ is square in $E$. The second algebra, presented over $E$ by
$Y^2=s/b$ via $s\mapsto bY^2$, must also split. Hence $b$ is square
in $E$ and the same test applies.

If $N=s^2$ in $K$, the two pairs of quadratic factors have square
classes $[s],[-s]$ and $[s/b],[-s/b]$. An algebra isomorphism
preserves the multiset of classes since a nonsplit factor determines
its quadratic field and a split one contributes two copies of $K$.
Thus $b$ or $-b$ is square.

**Counting the failures.** Put $L=K(\mathrm i)$. The criterion means
$a$ or $b$ is square in $L$, by the same quadratic basis argument
if $L\ne K$. If the test fails, both classes in $L$ are nonzero.
The field $F=L(\sqrt a,\sqrt b)$ has degree $2^d$ over $L$ and
there is exactly one element of $\operatorname{Gal}(F/L)$ negating
both roots. Indeed independent classes give two independent signs
by the quadratic basis test. Equal nonzero classes give a single
common sign. This element is central in $\operatorname{Gal}(F/K)$
since the latter acts by signs on all three square roots.

Exclude places above two, zeros or poles of $a,b$, and ramified
places. At the others square tests on units reduce to the residue
field by Hensel lifting. If Frobenius moves $\mathrm i$, then $-1$
is nonsquare there and either $a$ or $-a$ is square. If Frobenius
fixes $\mathrm i$, failure means both $a,b$ are nonsquare, exactly
the element just described. [Sutherland, Theorem 28.9](https://math.mit.edu/classes/18.785/2021fa/LectureNotes28.pdf#page=6)
gives (3). Its positivity proves the local-to-global direction.

**Example.** For $(a,b)=(7,8)$ over $\mathbb Q$ the two fields are
generated by fourth roots of $56$ and $14$, scaling the second root
by two. Both polynomials are Eisenstein at seven. The classes of
$7,8$ are independent over $\mathbb Q(\mathrm i)$ since none of
$7,8,56$ is a rational square up to sign. Thus the failure density
is $1/8$. The test passes at two since $-7\equiv1\bmod8$ is a
$2$-adic square. For $j\ge3$ adding $2^{j-1}$ to an odd root
modulo $2^j$ toggles the next bit of its square. Make this adjustment
when needed to obtain a convergent sequence with square tending to $-7$.
The test passes at seven since $8\equiv1\bmod7$. At five it
fails since $-1$ is square and $7,8$ are both nonsquare.

The fields even have the same discriminant $-2^{11}7^3$. For
$X^4-14$ the power basis is maximal at two and seven. With valuation
normalized by $v(p)=1$, the four powers from zero to three have
distinct valuations $0,1/4,1/2,3/4$, so an integral linear combination
over $\mathbb Q_p$ must have integral coefficients. The polynomial
discriminant is $-256\cdot14^3$ by the derivative formula. Both
polynomial discriminants are supported only at two and seven, where
the local fields agree. Both fields have one complex pair, giving
the same sign. Checking just the primes of the discriminant misses
the distinction.

## References

* Noboru Aoki (1991), [Simple factors of the Jacobian of a Fermat curve and the Picard number of a product of Fermat curves](https://doi.org/10.2307/2374786),
  *American Journal of Mathematics* **113**, 779–833. Numbering from
  [MPI/89-82](https://archive.mpim-bonn.mpg.de/id/eprint/1240/1/preprint_1989_82.pdf),
  §0, Theorem 0.3 and §1, Theorem 1.1(i) and Corollary 1.2.
* Bruce C. Berndt and William F. Galway (2000), [On the Brocard–Ramanujan Diophantine equation](https://doi.org/10.1023/A:1009873805276) $n!+1=m^2$,
  *Ramanujan Journal* **4**, 41–42, p. 41 at (2).
* Marby Bolaños Ortiz, Maribel Díaz and Martha Romero Rojas (2016),
  [The group of automorphisms of the Fermat curve](https://doi.org/10.18273/revint.v34n2-2016002),
  *Revista Integración* **34**, 133–138, §3 and Theorem 3.1.
* Paul Erdős and John L. Selfridge (1975), [The product of consecutive integers is never a power](https://doi.org/10.1215/ijm/1256050816),
  *Illinois Journal of Mathematics* **19**, 292–301, Theorem 1.
* James S. Milne (1986), [Jacobian varieties](https://doi.org/10.1007/978-1-4613-8655-1_7),
  *Arithmetic Geometry*, Springer, 167–212, §2, Theorem 2.5.
* The Stacks Project Authors, *The Stacks Project*, Descent,
  [Lemma 35.35.11](https://stacks.math.columbia.edu/tag/02W0)
  and [Remark 35.35.12](https://stacks.math.columbia.edu/tag/040L).
* Andrew V. Sutherland (2021), [Global class field theory, the Chebotarev density theorem](https://math.mit.edu/classes/18.785/2021fa/LectureNotes28.pdf#page=6),
  MIT 18.785, Lecture 28, §28.5, Theorem 28.9.
