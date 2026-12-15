# Prescribing elementary and order-four summands at the same time

Use [E3.129](E-common-second.md). Thus $B\ge2$, $a=B^2-1$,
$b=B^2$, $32\mid ab$. Require an odd prime $3\bmod4$ of odd
valuation in $a$. The curves are

$$
C_D:y^2=x(x^2-2D(2B^2-1)x+1),\qquad D=\pm1 .
$$

This is a related family with consecutive factors. Its connection
to a Brown index requires the additional equation
$4B^2(B^2-1)=n!$. We do not assume that equation here.

### E3.130 A single rectangular matrix for both orders

**Plain statement:** Take sets $P,Q,R$ of primes $1\bmod8$
dividing $B-1,B+1,B$ respectively. Write

$$
M=([q/p]) _ {p\in P,\ q\in Q\cup R},\qquad
 u=\operatorname{rank} M,\qquad r=\operatorname{rank} M_R,
$$

using binary Legendre symbols and the restriction to columns in
$R$. Let $h$ count the distinct odd prime factors of $B$ outside
$R$, and set $v=\max(0,u-|R|-h)$. For **each** sign $D$ the
two-primary Tate–Shafarevich group of $C_D$ has an orthogonal
direct summand with perfect pairing of the form

$$
(\mathbb Z/2\mathbb Z)^{2r}\ \oplus\space
 (\mathbb Z/4\mathbb Z)^{2v}.                              \tag{1}
$$

The two displayed parts can be taken orthogonal to one another.

**Proof idea:** The columns for primes of $B$ give a first
nondegenerate block. Use the remaining rank on $B-1$ against
$B+1$, correcting the latter vectors on the first side to meet
the residue tests. Each additional condition can cost at most
two dimensions in this second alternating form. Lift it using
the image and adjointness argument for order four.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.Frey.corrected_cross`](../lean/drafts/CorrectedCross.lean) — Rank after imposing the row test and restricting to correctable columns, before further conditions.

**Proof.** First use the classes supported on $P$ and $R$.
All their generators are regular and already meet the parity
constraints in the proof of [E3.96](E-pair-of-signs.md).
The two diagonal blocks vanish, and the cross block at either
sign is $M_R$ or its transpose by quadratic reciprocity.
A nonsingular minor of order $r$ therefore splits off a
nondegenerate elementary summand of dimension $2r$ at each
sign, without the parity loss needed for general rows.

Now view the binary spaces on $P,Q$ as spaces of squareclasses.
On their sum the formula on the right of
[E3.129, (1)](E-common-second.md) has zero diagonal blocks
and cross block $M_Q$. Indeed the $P$ block uses only units
at the odd primes of $B+1$. On the $Q$ block all other places
contribute one, including two and infinity, so the whole product
is one by Hilbert reciprocity. On a pair $p\in P,q\in Q$ the
only contribution is $(p/q)=(q/p)$. See [Sutherland, Lecture
10, Theorems 10.7 and 10.11](https://math.mit.edu/classes/18.782/2013fa/LectureNotes10.pdf#page=2)
for the odd formula and product law. This is an ambient form.
Its identification with the second pairing is only needed
after imposing the tests at $B$.

On the $P$ side take the space $K$ of products square at every
prime in $R$. The cross rank of $K$ against all of $Q$ is
$u-r$. Indeed projection of the row image of $M$ to the $R$
coordinates has rank $r$, and its kernel consists exactly of
the responses to $Q$ from $K$. To correct a product on $Q$
so that it is square at $R$, multiply by a product on $P$.
The obstruction takes values in the quotient of the $R$ space
by the row image of $M_R$, of dimension $|R|-r$. Thus a
subspace of $Q$ of codimension at most $|R|-r$ admits a
linear correction, by choosing preimages for a basis.
This leaves cross rank at least $u-|R|$ against $K$, since
the $P$ block is zero. The matrix on $K$ and the corrected
vectors has rank at least $2\max(0,u-|R|)$, by restricting to
a nonsingular cross minor and using the zero block on $K$.

The tests at the other odd primes of $B$ cost at most $h$
more dimensions of the domain. Restricting a bilinear form
to a subspace of codimension at most $h$ loses at most $2h$
in rank by removing rows and columns in an adapted basis.
All products here are already one modulo eight, so we have
reached $H_0$ of E3.129. The actual second pairing on each
sign has rank at least $2v$. Apply [E3.127](E-order-four.md)
to a nondegenerate subspace of dimension $2v$, obtained by
taking that many coordinates in a symplectic basis modulo
the radical and lifting them. The construction there makes the
lifts orthogonal to the elementary summand. This proves (1)
also when either part is empty.
