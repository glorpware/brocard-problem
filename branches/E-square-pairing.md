# The pairing when the upper neighbor is a square

Take $B\ge2$, $b=B^2$, $a=B^2-1$, with $32\mid ab$.
The curves $E,C$ and the second pairing $\beta_2$ are those of
[E3.126](E-second-pairing.md). Use $+1$ for zero and $-1$ for one
in a binary pairing. At a Brown index this case corresponds to
$n!=4B^2(B-1)(B+1)$, but the formula works for arbitrary such $B$.

Write $A_-,A_+$ for the disjoint sets of odd prime factors of
$B-1,B+1$, respectively. Write $R$ for the primes $1\bmod4$
dividing $B$, and $T$ for the primes $3\bmod4$ of **odd**
valuation in $B$. For unit $x$ at an odd prime $q$ use
$[x/q]=(1-(x/q))/2$ with $(x/q)$ the Legendre symbol.

### E3.128 An explicit formula on the classes supported below the square

**Plain statement:** Let $H$ consist of the positive squarefree
products $d$ of primes in $A_-\cup A_+$ with $d\equiv1\bmod8$
and $(d/q)=1$ for $q\in R$. These conditions are linear on the
binary prime exponents. The triples $(d,d,1)$ belong to
$\operatorname{Sel} _ 2(E)$ and on this subspace

$$
\beta_2(d,e)=
 \prod_{p\in A_+}(d,e) _ p\thinspace
 (-1)^{\sum_{q\in T}[d/q][e/q]}.                         \tag{1}
$$

The symbol in the first product is a quadratic Hilbert symbol.

**Proof idea:** Two conics have immediate rational points because
$b=B^2$. This makes the function in the pairing a product of two
linear factors. At primes dividing $B-1$ their product is locally
square, and at primes dividing $B+1$ it has class $d$. A nonsquare
unit at a prime of $B$ can contribute a correction from its valuation
in $B$.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.Frey.square_tangents`](../lean/drafts/SquareTangents.lean) — Three cleared product identities for the two local tangent lines.

**Proof.** The group operation on $H$ takes the squarefree part
of a product. All the local conditions of [E3.73, §15](../docs/research/web-frey-two-selmer-growth.md)
hold for $u=d$, $v=1$. In particular $d$ is a square at two
and all valuations of $b$ are even. The explicit local image
table there also proves membership directly.

At each place set the projective denominator equal to one, using
generic points. Write the coordinates of the covering as $X,Y,w$,
so

$$
w^2-dY^2=1,\qquad w^2-dX^2=B^2.
$$

On omitting $X,Y$ use the tangents at $(Y,w)=(0,1)$ and
$(X,w)=(0,B)$ respectively. Their lines are $L_1=w-1$ and
$L_2=w-B$. For the triple $(e,e,1)$, (2) of E3.126 therefore
uses just

$$
(F,e) _ p,\qquad F=(w-1)(w-B)
$$

at each place, since $f_1 f_2=L_2/L_1$ has the same class as
$F$. Choose points avoiding zeros of all factors used below.
The real and dyadic symbols are one by the restrictions on $e$.

For odd $p$ use that a unit congruent to one modulo $p$ is
square, and that two units have trivial Hilbert symbol. See [S,
Theorem 10.7] for the odd symbol formula. The calculations
allow common prime divisors of $d$ and $e$.

- For $p\mid B-1$, $F$ is square. If $w$ has negative valuation
  or is integral with $w\not\equiv1\bmod p$, then
  $(w-B)/(w-1)$ is a unit congruent to one. Otherwise replace
  both factors by $dY^2/(w+1)$ and $dX^2/(w+B)$ respectively.
  The two denominators are congruent to two, so their product
  is square.
- For $p\mid B+1$ use $F=dY^2(w-B)/(w+1)$. The ratio is a
  unit congruent to one except possibly when $w$ is integral
  and $w\equiv-1\bmod p$. There use
  $F=dX^2(w-1)/(w+B)$, with both terms in the ratio congruent
  to $-2$. Thus the contribution is $(d,e) _ p$ even for $p\mid d$.
- For $p\nmid aB$ both $d,e$ are units. Negative valuation of
  $w$ gives even valuation of $F$. Otherwise the factors within
  each pair $w\pm1$ and $w\pm B$ cannot vanish together modulo
  $p$, and each pair has a product of even valuation. Thus
  $v_p(F)$ is even.
- For $q\mid B$ odd, $d,e$ are again units. If $q\in R$ the
  second argument is square. Suppose $q\equiv3\bmod4$. Negative
  valuation of $w$ still gives even valuation of $F$. When $d$
  is square at $q$, positive valuation of $w$ is impossible
  from $dY^2=w^2-1$. For $w$ a unit the valuation of $w-1$
  is even and $w-B$ is a unit.
  When $d$ is nonsquare, the valuation of $w^2-dX^2$ equals
  twice the smaller valuation of $w,X$ by reduction after scaling.
  So both are divisible locally by $q^{v_q(B)}$. At least one
  of $w\pm B$ has valuation exactly $v_q(B)$ and the two
  valuations have the same parity since their product is $dX^2$.
  As $w-1$ is a unit, the symbol is $(e/q)^{v_q(B)}$.

Multiplying proves (1). The term from $T$ uses the parity of
$v_q(B)$, which need not be visible from $v_q(b)\bmod2$.

[S] Andrew V. Sutherland, *Introduction to Arithmetic Geometry*,
MIT 18.782 (2013), [Lecture 10, Theorem 10.7](https://math.mit.edu/classes/18.782/2013fa/LectureNotes10.pdf#page=2).
