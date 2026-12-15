# How many Wilson tests can the same prime pass?

[PRO-02, L14–16](2026-12-12-pro-02-fundamental-unit.md) treats each
fixed offset and computes the joint density of the first three.
[PRO-04, L13](2026-12-12-pro-04-square-neighbor.md) shows why even
an arbitrary congruence table cannot classify the second offset.
We combine the two arguments for an arbitrary finite list. These
are informal AI deductions. All prime densities below are
unconditional natural densities in the specified set of primes.
In particular, we take a density at each **fixed** window length
before varying that length.

## 1. Statement

For a prime $p>H+4$ and $1\le d\le H$ let $T_d(p)$ mean

$$
4u^2(u^2-1)\equiv (p-d)!\pmod p
                  \quad\text{for some }u\in\mathbb F_p.
$$

This is necessary at index $p-d$ for a solution with $(m+1)/2$
square. The tests concern **different indices at one prime**.
Write $\delta_H$ for the density of primes passing them all.
For $H\ge5$ let $Q_H$ be the odd primes $q\le H-2$,
$r=|Q_H|$ and $b$ the number of these primes with $q!+1$ square.
Then

$$
2^{3-2H}\ \le\ \delta_H
             \ \le\ \tfrac{3}{16}(5/8)^{r-b}(1/2)^b
             \ \le\ \tfrac{3}{16}(5/8)^r.                         \tag{1}
$$

In **any** reduced progression $c\bmod M$ the relative density
has the upper bound $(5/8)^{r-b}(1/2)^b$ after omitting the
$q\mid M$ from $Q_H$ and recalculating $r,b$. In particular
for every fixed progression the upper bound tends to zero.
The bound needs no prior estimate on Brown indices.

The following complementary assertion holds on a more restricted
progression. Retain the offsets

$$
\mathcal D=\lbrace2\rbrace
  \ \cup\ \lbrace q+1,q+2:q\in Q_H\rbrace.                                  \tag{2}
$$

Here we use all of $Q_H$, with no deletion for a progression.
Put $m_d=d-1$, $F_d=m_d!$, $\epsilon_d=(-1)^d$, and

$$
M_H=16\prod_{\substack{\ell\ {\rm odd\ prime}\\
      \ell\mid\prod_{d\in\mathcal D} F_d(F_d+\epsilon_d)}}\ell .
$$

Among primes $p\equiv1\bmod M$ for **any multiple** $M$ of $M_H$,
the $1+2r$ test bits in (2) are independent fair bits. In this
progression the ordinary square tests at the same offsets all pass.
Thus arbitrarily many independent quartic decisions remain even
after prescribing the split classes at all their quadratic inputs.

## 2. A rank calculation for the commutator

Wilson gives the target $r_d=\epsilon_d/F_d$. Put
$a_d=1+r_d,\ b_d=-r_d$. For $d=2$ or $d\ge4$, PRO-02-L14 gives the
dihedral group of order eight of the splitting field $K_d$ of

$$
4X^4-4X^2-r_d .
$$

Specifically the four roots can be written $\pm\alpha,\pm\beta$,
where $\alpha^2=(1+\sqrt{a_d})/2$, $\beta=\sqrt{b_d}/(2\alpha)$.
The quotient acting on $\sqrt{a_d},\sqrt{b_d}$ is the full group
of order four. Its kernel is the center, whose nonidentity element
$z_d$ negates both pairs.

Take a finite set $I$ of such offsets and form the compositum $K$
of the $K_d$, optionally with any finite abelian Galois extension
of $\mathbb Q$. Let $G$ be its Galois group. Use squareclasses in
$\mathbb Q^\times/\mathbb Q^{\times2}$, written additively over
$\mathbb F_2$, with labels $-1$ and the rational primes as basis.
Let $V$ be the span of $[a_d],[b_d]$ for $d\in I$.

**Claim.** The image of the commutator subgroup in the product
of centers, using $z_d$ as the 1 bit, has dimension

$$
\operatorname{rank}\lbrace[a_d]\wedge[b_d]:d\in I\rbrace
                          \quad\text{in }\bigwedge^2 V.           \tag{3}
$$

In fact the image equals the column space of the matrix with
these exterior products as rows in a basis. The restriction
is injective on the commutator since the added extension is
abelian.

Indeed the image of $G$ on the square roots is $V^\vee$. To see
surjectivity, a proper subgroup would be killed by a nonzero
$v\in V$. A square root representing $v$ would then be fixed by all
automorphisms, contrary to its nonsquare class. In each dihedral
group, lifts of a basis of the quotient fail to commute, since they
generate together with the center. Their commutator is $z_d$.
The commutator is alternating and bilinear on the quotient because
all commutators are central. Therefore for restrictions $\sigma,\tau$
in $V^\vee$ its bit at $d$ is

$$
\sigma(a_d)\tau(b_d)+\sigma(b_d)\tau(a_d).
$$

Evaluating on pairs of dual basis vectors gives the columns, and
every commutator is a sum of these columns. This proves (3).

A useful special case is that a **single** dihedral offset has
both outcomes even in the primes $1\bmod M$, for every $M$.
Use the cyclotomic extension of conductor $M$ as the abelian part.
The identity and the central sign change occur with trivial
cyclotomic restriction. Chebotarev gives each positive density,
generalizing PRO-04-L13 beyond the second offset. With a modulus
forcing both squareclasses to split, these outcomes have relative
density $1/2$ each.

## 3. Two new coordinates at an odd prime

The exterior products in (3) for $I=\mathcal D$ are linearly
independent. First work modulo $[-1]$, that is, take the
exterior square of $V$ mapped to the rational squareclass space
with $[-1]$ set to zero. This removes $d=2$, whose row before
projection is $[2]\wedge[-1]$. It also removes $d=q+1$ when
$q!+1$ is square, whose row is $[q!]\wedge[-1]$.
Order the remaining rows by increasing $q$.
For the pair indexed by $q$ project onto the coordinates
$\lbrace q,\ell\rbrace$ with $\ell>q+1$. Every earlier row vanishes in this
projection. Indeed $b_d$ on an earlier row has no prime divisor
exceeding $q-1$, even though $a_d$ can have large prime factors.

On both new rows $v_q(b_d)$ is odd, and $b_d$ has no large prime
divisor in the projection. Thus the projected vectors are exactly
the parities of the prime exponents of

$$
q!+1\quad(d=q+1),\qquad (q+1)!-1\quad(d=q+2)
$$

above $q+1$. All prime factors are in that range, since $q+1$ is
composite. The second integer is 2 modulo 3 and cannot be square.
The first row remains only when its integer is nonsquare.
For $q\ge5$ the two odd integers are respectively 1 and 7 modulo 8,
and so cannot have the same squareclass. For $q=3$ they are 7 and
23. Thus the one or two remaining new rows are independent
in this projection. A relation would have to vanish at the
largest $q$ it used, proving independence modulo $[-1]$.
The rows removed at the start are themselves independent in the
original space. A relation using any $[q!]\wedge[-1]$ has an
uncancelled coordinate $\lbrace q,-1\rbrace$ at its largest such prime.
The row $[2]\wedge[-1]$ cannot vanish by itself.

It follows that in this family all central sign changes occur
independently, **with trivial restriction to any added abelian field**.
This is a statement about the group. To pass to primes we use
[Serre (1981), §2.1, Theorem 1, p. 131](https://www.numdam.org/article/PMIHES_1981__54__123_0.pdf#page=10).
All events used below are invariant under conjugacy, so one may
compute their densities by sampling a uniform group element.
The finitely many denominator, discriminant and ramification
exceptions do not affect densities. A prime gives a root exactly
when its Frobenius fixes one of the roots after these exceptions
are removed, by reduction in a splitting field. At offset 1
apply this to the squarefree part of the polynomial with the
same roots.

For the assertion following (2), add $\mathbb Q(\zeta_M)$.
All the input signs are positive on primes $1\bmod M$ by quadratic
reciprocity. Thus all possible dihedral restrictions are central
on the subgroup with trivial cyclotomic component. Indeed every
ambient conjugacy class contained in that kernel occurs at primes.
By (3) and independence, every central pattern occurs with the
same frequency. Only the identity in each center fixes a root.

## 4. Counting without a large progression

For the lower bound in (1), fix a root at offset 3. It generates
the real quartic subfield of the sixteenth cyclotomic field, which
contains $\sqrt2$, and hence provides a root at offset 1 as well.
Over that field a root at offset 2 costs degree at most two, by the
formula for $\alpha^2$. Choosing one root for each of $4,\ldots,H$
costs at most a factor four per offset. The pointwise stabilizer
of all the chosen roots therefore has index at most
$8\cdot4^{H-3}$. Its union of conjugates consists of successful
elements, giving the lower bound. This avoids paying for splitting
every quartic completely.

For an upper bound in a progression keep both rows for each $q$
after the stated omission of primes dividing $M$. Condition on the
given progression. In the Galois group also retain, as abelian
data, the residue of $p$ modulo 16 and all odd primes through $H$,
as well as the quadratic inputs for the selected rows and $d=2$.
In a row with $(b_d/p)=1$, either $(a_d/p)=-1$ and the ordinary
test already fails, or both are $+1$ and only half the central
choices permit a root. Thus the conditional probability of joint
success on the pairs is at most

$$
2^{-\operatorname{card}\lbrace d\ {\rm in\ pairs}:(b_d/p)=1\rbrace}
   \prod_{\substack{q\ {\rm retained}\cr q!+1\ {\rm square}}}
                         {\bf1} _ {(q!/p)=1}.                      \tag{4}
$$

The extra factor is necessary because $a_{q+1}$ then has class
$[q!]$. This holds on each nonempty fiber of the abelian data by
(3), with no assumption that the quadratic inputs are independent.
We may now forget every sign except those in (4) and $p\bmod16$,
since these determine the bound.

Read the small-prime symbols $(q/p)$ for increasing $q$. Each
retained $q$ has a uniform independent sign conditional on the
residue modulo 16, the prescribed progression and all the smaller
prime residues. This follows by the Chinese remainder theorem,
quadratic reciprocity and uniformity in the reduced classes, also
a special case of the same density theorem. At $q$ the two inputs
$b_d$ are $-q!$ and $(q+1)!$ up to squares. Each sign is the
fresh sign times a previously determined one, since $q+1$ is
composite. The two signs are opposite or equal, so the mean of
their joint power-of-two factor in (4) is respectively $1/2$ or
$(1+1/4)/2=5/8$. When $q!+1$ is square, the indicator alone
bounds the mean by $1/2$. Average first at the largest $q$, then
backwards. This proves the progression bound uniformly in each
compatible residue modulo 16.

In the unrestricted case we may also insist on $T_1,T_2,T_3$.
The first and third require $p\equiv\pm1\bmod16$. At $-1$ the
second passes automatically. At $+1$ it costs a factor $1/2$,
since its independent central change is available on every
abelian fiber together with all the paired changes. These are
the only costs for the first three by PRO-02-L1. Averaging the
additional factor over the eight odd residues gives
$(1+1/2)/8=3/16$, proving (1).

A useful version counts failures. In each retained $q+2$ row at
least the cases with $(b_d/p)=1$ and the wrong central lift must
be charged as failures. Formally, conditional on the abelian data
one can couple the failure indicators to independent fair bits
on the rows with $(b_d/p)=1$, with the failures dominating these
bits. On a row where $a_d$ is nonsquare failure is certain and
either bit is allowed. The $r$ symbols for these $q+2$ rows are
independent fair signs by the triangular argument above. Hence
among primes in the progression the number of failures in these
$r$ tests stochastically dominates $\operatorname{Binomial}(r,1/4)$.
This means an inequality of limiting proportions for every threshold
at each fixed $H$.

One can use **both** rows of a pair. In the fixed-window limiting
law the number of retained pairs with a failure stochastically
dominates $\operatorname{Binomial}(r,3/8)$. More precisely if $L$
counts individual failures in the $2r$ rows, then

$$
\mathbb E z^L\le\left(\frac{5+2z+z^2}{8}\right)^r
                     \quad(0\le z\le1),                         \tag{5}
$$

where $0^0=1$. Indeed the same independent fair coins can be
assigned to every row, charging a failure for an unfavorable
coin at a positive $b_d$ symbol. The joint law of these coins is
independent of all abelian data, including all $a_d$ symbols.
After forgetting those symbols, expose residues in increasing
order as before. Conditional on the past the charged count at
the new pair has generating function $(1+z)/2$ for opposite
signs and $(5+2z+z^2)/8$ for equal signs. In the latter case
half the time no coins are used and half the time both are.
The probability of any charge is thus at least $3/8$. Thinning
conditionally to probability $3/8$ constructs the independent
Bernoulli lower bounds. The second generating function exceeds
the first by $(1-z)^2/8$, so iteration proves (5). In particular
for fixed $0<\epsilon<1/2$ the limiting probability that
$L\le(1/2-\epsilon)r$ is at most $\exp(-c_\epsilon r)$ for
some $c_\epsilon>0$. Use (5) with $z<1$ sufficiently close to
one, since the base on the right has derivative $1/2$ at one
and Markov costs $z^{-(1/2-\epsilon)r}$.

In particular, take **any** integer window $H(p)\to\infty$ with
$H(p)<p-4$. In any fixed reduced progression, the proportion of
primes with at most $k$ failures in the window tends to zero for
each fixed $k$. Indeed eventually the window contains any prescribed
fixed prefix. The upper limiting proportion is bounded by the
binomial lower tail for that prefix. Now let the prefix grow. This
gives no rate depending on the moving length.

**Scope and sources.** The density theorem used with PRO-02
and PRO-04 is in Jean-Pierre Serre (1981),
[*Quelques applications du théorème de densité de Chebotarev*](https://doi.org/10.1007/BF02698692),
Publ. Math. IHÉS **54**, 123–201, §2.1, Theorem 1. There is no uniform
Chebotarev estimate here. Even knowing that many of these indices
usually fail the quartic test does not determine the test at a
specified index. One remaining problem is to exploit the special
dependence of the **other** offsets, where several values of $d-1$
can share their largest prime.
