# How far the classes lift at a prime power

Use $B\ge2$, $b=B^2$, $a=B^2-1$, $32\mid ab$ and the curves
$E_D,C_D$ of [E3.129](E-common-second.md), for $D=\pm1$.
For a fixed sign, write $X_D$ for the two-primary Tate–Shafarevich
group of $C_D$ and $r_D$ for the common Mordell–Weil rank.
Write $\rho_D$ for the first pairing rank on the full dual-isogeny
Selmer group and $s_D$ for the ordinary pairing rank on
$\operatorname{Sel} _ 2(E_D)$, both binary. As in
[E3.127](E-order-four.md), $L_j$ is the image from
$\operatorname{Sel} _ {2^j}(C_D)$ in $\operatorname{Sel} _ 2(C_D)$.
These are results on the consecutive family, without a factorial
condition.

### E3.136 The complete second matrix on the positive sign at a power of two

**Plain statement:** Suppose $B=2^k$ with $k\ge3$. Let $c$ be the
number of distinct primes in $a$. Then $\rho_+=2$. The full second
rank $s_+$ is the rank of the pairing of
[E3.128](E-square-pairing.md) on positive squarefree divisors
of $a$ congruent to one modulo eight. We have

$$
r_+ +\dim (4X_+[8])=c-2-s_+ .                              \tag{1}
$$

For $k\ge4$ odd or divisible by four the right side is positive.
In fact the squareclass of $B+1$ lies in the radical of that
restricted matrix and is nonzero.

**Proof idea:** The only possible cross column in the first
pairing is two. Its pairing with three is nontrivial. Two rational
classes complete the indicated subspace to the full first radical.
For the last assertion, test $B+1$ against the primes on the
opposite side, where its residue is two.

**Lean:** Uncompiled drafts.

- [`Brocard.Draft.Frey.odd_power_square`](../lean/drafts/PowerRadical.lean) — An explicit square root from an odd exponent.
- [`Brocard.Draft.Frey.upper_prime_eight`](../lean/drafts/PowerRadical.lean) — An order-eight witness and the congruence of an upper prime.

**Proof.** Since $a\equiv3\bmod4$, there is an odd prime
$3\bmod4$ of odd valuation. In the full positive space of
[E3.66 and E3.72](E-selmer-growth.md), $\varepsilon=0$.
All odd primes are on $a$, and the space has dimension $c+2$.
The first form is zero on the lower primes and sign together.
The remaining class $2$ pairs by $(2/p)$ with the signed prime
generator at $p\mid a$, by [(16.3) of the Selmer paper](../docs/research/web-frey-two-selmer-growth.md).
Since $3\mid a$ this functional is nonzero. Thus $\rho_+=2$
and the first radical has dimension $c$.

The classes $H$ of E3.128 are now precisely the products stated
above. Reduction modulo eight on positive divisors, with
multiplication of squareclasses, is onto the units modulo eight
since $3$ and the class of $a\equiv7\bmod8$ give both generators.
Thus $\dim H=c-2$. By E3.73 the group $H$ lifts to the triples
$(d,d,1)$ in $\operatorname{Sel} _ 2(E_+)$. The rational Kummer
classes $[-b]=[-1]$, $[-a]$ from the two-torsion of $E_+$ are
independent modulo $H$, by the sign and residue of $a$. They
therefore complete $H$ to the whole first radical. Rational
classes pair trivially under the second form, proving the rank
description. Since $ab$ is nonsquare, $C_+$ has precisely one
nonzero rational point of order two. By E3.102 and E3.127,
$\dim L_3=c-1-s_+$. The rational part has dimension $r_++1$,
and the image on $X_+$ is $4X_+[8]$, proving (1).

Let $k\ge4$ and put $e=[B+1]$. This class belongs to $H$ and
is nonzero. If $B+1=z^2$, the positive powers of two $z-1,z+1$
differ by two and must be two and four, giving $k=3$.
Write $d\in H$ as $d_-d_+$ on the primes of $B-1,B+1$.
The part from $d_+$ in E3.128 is one by Hilbert reciprocity
since $B+1$ is positive and square at two, and both arguments
are units at every other odd prime outside $B+1$.
The part from $d_-$ is

$$
\prod_{p\mid d_-}((B+1)/p)=\prod_{p\mid d_-}(2/p)
$$

by the same product law and the odd symbol formula. See
[Sutherland, Lecture 10, Theorems 10.7 and 10.11](https://math.mit.edu/classes/18.782/2013fa/LectureNotes10.pdf#page=2).

If $k$ is odd, two has odd order modulo every $p\mid B-1$,
so all these symbols are one. If $4\mid k$, the order of two
modulo every $p\mid B+1$ divides $2k$ but not $k$, so is
divisible by eight. Such primes are all one modulo eight.
Thus $d_-\equiv d\equiv1\bmod8$ and the product is again
one. This proves the radical assertion and positivity in (1).
A surviving class may come from a rational point.

### E3.137 A vanishing first pairing with unbounded second rank

**Plain statement:** Suppose $B$ is odd and every prime of $B$
is $3\bmod4$. Then $\rho_+=0$ and $L_2=L_1$ on the positive
sign. In particular the exponents in
[E3.135](E-power-neighbors.md) for $B=3^{4m}$ give this
vanishing together with

$$
\dim L_2-\dim L_3 = s_+\ \ge\ \gamma\log X/\log\log X
$$

for the stated number of $m\in[X/2,X]$. No nonzero nondegenerate
elementary summand splits off $X_+$.

**Proof idea:** All the primes on the square side are absent
from the dual-isogeny support. The whole first space is now
isotropic. This leaves the second form free to have large rank,
as witnessed by the prime rectangles for powers of three.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.Frey.zero_first_pairing`](../lean/drafts/ZeroFirst.lean) — Divisibility of the two-torsion implies vanishing of the restricted pairing.

**Proof.** The valuation of every odd prime of $b$ is even.
As all of them are $3\bmod4$, none supplies an upper prime
in E3.66. Two is on the lower side. Thus in (16.2) of the
Selmer paper the upper space is zero. This proves $\rho_+=0$.
The integer $a=B^2-1$ lies strictly between $(B-1)^2$ and $B^2$,
so $ab$ is nonsquare. By E3.72 the whole two-Selmer group
of $C_+$ is the four-to-two image. Thus $X_+[2]=2X_+[4]$,
so any two elements of $X_+[2]$ pair trivially. This excludes
a nonzero nondegenerate elementary summand. In E3.135 the
construction of E3.130 gives a second block of rank at least
$2(k-1)$, with $k$ as in E3.135. The equality with the loss
of dimension is E3.127.
