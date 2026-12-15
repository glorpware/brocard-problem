# An integer test for the central value at 4096

Consider the positive sign in the [4096 example](E-4096.md).
Set $B=4096$, $b=B^2=2^{24}$, $a=b-1$. Translate $E_+$ by
$z=x+b$, giving

$$
E:\quad y^2=z(z-1)(z-b).
$$

This is the curve isogenous to $C_+$ by the edge of E3.66.
The local calculation, the finite experiment and the implication
from an integer inequality have separate records.

Define $a_1=1$ and the multiplicative sequence $a_n$ as follows.
Put $a_2=0$ and $a_p=1$ at the primes $3,5,7,13,17,241$.
For any other prime put

$$
a_p=-\sum_{z\bmod p}\left(\frac{z(z-1)(z-b)}p\right).
$$

Set $c_p=0$ at the seven exceptional primes including two and $p$
elsewhere. For $j\ge1$ set
$a_{p^{j+1}}=a_p a_{p^j}-c_p a_{p^{j-1}}$.

### E3.140 The conductor and sign for the positive example

**Plain statement:** For $E$ the conductor is $N=89\thinspace478\thinspace480$,
the global root number is $+1$ and the Dirichlet coefficients
of $L(E,s)$ are the $a_n$ above. They satisfy $|a_n|\le n$.

**Proof idea:** At odd primes of bad reduction the tangent cone
splits. At two start with the multiplicative curve in the other
sign and twist by minus one. Twisting raises the conductor exponent
from one to four and leaves the local root number at minus one.
The Euler product then gives an elementary coefficient bound.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.Frey.euler_coefficient`](../lean/drafts/EulerCoefficient.lean) — Good-prime recurrence bound from the prime trace bound.

**Proof.** The displayed curve has discriminant $16b^2(b-1)^2$.
By the factorization in [E3.138](E-4096.md), at odd primes the
only bad ones are the six listed. At each such prime the cubic
has a double root at one with remaining factor one there.
The model has $c_4=16(b^2-b+1)$ a unit, and the node has distinct
rational tangents. Thus the reduction is split multiplicative,
with conductor exponent one.

At two consider the twist by $-1$, written as $w^2=x(x+1)(x+b)$.
Setting $x=4X$, $w=8Y+4X$ gives

$$
Y^2+XY=X^3+(b/4)X^2+(b/16)X .
$$

Here $c_4=b^2-b+1$ is a unit and the discriminant is
$b^2(b-1)^2/256$ of valuation forty. Thus this twist has
split multiplicative reduction at two, since the tangent cone
is $Y(Y+X)$. Twist back by $-1$.
By Barrios et al., Proposition 3.5 and Theorem 5.1,
[Table 5](https://arxiv.org/pdf/2501.03209#page=18), row $I_{n>0}$ with $d\equiv3\bmod4$,
the original $E$ has type $I_{44}^\ast$ and conductor exponent
four. One may first pass to a strongly minimal model by that
proposition, since the conductor entry in this row depends
only on the type and $d\bmod4$. This gives
$N=16\cdot3\cdot5\cdot7\cdot13\cdot17\cdot241$.

The reduction at two is additive and potentially multiplicative.
For the model in $z$,

$$
c_6=64(1+b)^3-288b(1+b),\qquad c_6/64\equiv1\bmod4.
$$

Thus its local root number is $-1$ by Cowland Kellock and
Dokchitser, [Theorem 2.3(vi)](https://arxiv.org/pdf/2303.07883#page=5).
The real place and each of the six split multiplicative primes
also give $-1$, all remaining places $+1$. This gives global sign
$+1$ by their Definition 2.1, Remark 2.2 and Theorem 2.3(i)–(iii).

Counting the two possible square roots with multiplicity
$1+(\cdot/p)$ at good primes gives the formula for $a_p$,
including a single root at zero. The bad coefficients and
recurrence follow from Sutherland,
[§§24.7–24.8](https://math.mit.edu/classes/18.783/2025/LectureNotes24.pdf#page=12).
At a good prime the summand at zero vanishes, so $|a_p|\le p-1$.
Induction gives
$|a_{p^{j+1}}|\le(p-1)p^j+p\thinspace p^{j-1}=p^{j+1}$.
The other prime powers have coefficients of magnitude at most
one. Multiplicativity proves the bound.

### E3.141 Exact lower sums for the finite prefix

**Plain statement:** With $H=12\thinspace800$ put

$$
F_m=\sum_{n=1}^m\lfloor4096 a_n/n\rfloor .
$$

Two integer calculations give $\min_{1\le m\le H} F_m=4096$
and $F_H=33509$. This record is a finite computation.

**Proof idea:** Use two independent computations of the finite
test. One starts from point counts, the other from a coefficient
in a polynomial over the prime field. Compare every term and
every partial sum with exact arithmetic. The separate proof
of E3.142 takes the prefix inequality as an input.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.Frey.unique_even_trace`](../lean/drafts/EvenTrace.lean) — Uniqueness of the even lift of a residue in the open trace interval, without evaluating the table.

**Computation.** Run the [script](../scripts/geometry/frey_central_sum.py)
from the project repository.

```sh
nice -n 19 ionice -c3 python3 -I scripts/geometry/frey_central_sum.py
```

1. Count the fibers of $x(x+a)(x+b)$ modulo each good prime,
   with $z=x+b$. Use a divisor sieve and the Euler recurrence
   to build all coefficients.
2. At a good prime let $h=(p-1)/2$. Euler's criterion and
   the sum of powers over the residue field give

   $$a_p\equiv [z^{2h}]\thinspace\big(z(z-1)(z-b)\big)^h =(-1)^h\sum_{i=0}^h\binom hi^2 b^i\pmod p.$$

   Only degree $2h$ contributes among degrees $h$ through $3h$.
   There is a unique even lift in $(-p,p)$. The actual sum is
   even because there are three distinct zeros and $p-3$ other
   terms equal to plus or minus one. Factor each index by trial
   division and evaluate the coefficient of $T^j$ in
   $(1-a_pT+c_pT^2)^{-1}$ as
   $\sum_{i=0}^{\lfloor j/2\rfloor}\binom{j-i}{i}(-c_p)^i a_p^{j-2i}$
   by expanding in $a_pT-c_pT^2$.

The script compares every coefficient and every floor sum,
using integer division and independently the floor of an exact
rational. The [tests](../tests/test_frey_central_sum.py)
include direct point enumeration at five small primes, a sign
change, a missing endpoint, a corrupted final coefficient and
a common error in the first three terms that violates the lower
bound.

### E3.142 From an integer inequality to rank zero

**Plain statement:** For $H=12\thinspace800$, suppose $F_m\ge4096$
for $1\le m\le H$. Then $L(E,1)>0$, both $E$ and $C_+$
have Mordell–Weil rank zero, and both have finite two-primary
Tate–Shafarevich groups. The premise is a finite integer test,
recorded separately in E3.141.

**Proof idea:** Modularity and the positive sign express half
the central value as an exponentially weighted sum. The lower
bound for the unweighted partial sums gives a lower bound for
its initial segment by summation by parts. The coefficient
bound controls the tail. Apply the analytic rank zero theorem
over the rationals.

**Lean:** Uncompiled drafts.

- [`Brocard.Draft.Frey.prefix_floor`](../lean/drafts/PrefixFloor.lean) — The floor inequality for one prefix.
- [`Brocard.Draft.Frey.weighted_prefix`](../lean/drafts/PrefixFloor.lean) — Transfer from all unweighted lower bounds to the geometric prefix.
- [`Brocard.Draft.Frey.central_weight`](../lean/drafts/CentralWeight.lean) — Exponential weight and strict tail inequality for this conductor and cutoff.
- [`Brocard.Draft.Frey.weighted_positive`](../lean/drafts/CentralPositive.lean) — Positivity of a real series by a prefix estimate and a geometric lower bound for the tail.
- [`Brocard.Draft.Frey.central_positive`](../lean/drafts/CentralPositive.lean) — Positive central value given the normalized series identity, the coefficient lower bound and the integer test.

**Proof.** Use E3.140 and let $f$ be the associated weight two
newform of level $N$, by Sutherland, Theorem 24.33 and the
paragraph after Definition 24.32. Put $q=\exp(-2\pi/\sqrt N)$.
The sign in Corollary 24.34 is $+1$, so the Fricke eigenvalue
is $-1$ by Cremona, (2.8.6). With (2.8.5) this gives

$$
\frac{\sqrt N}{2\pi} L(E,1)
   =\int_0^\infty f(iy/\sqrt N)\thinspace dy
   =2\int_1^\infty f(iy/\sqrt N)\thinspace dy.
$$

Indeed $f(i/(y\sqrt N))=y^2 f(iy/\sqrt N)$.
Integrate the Fourier expansion on $[1,\infty)$ term by term.
The integral of the absolute values of the terms sums to at
most $(\sqrt N/(2\pi))\sum_{n\ge1}q^n$ by E3.140. Hence

$$
\tfrac12 L(E,1)=\sum_{n\ge1}(a_n/n)q^n .
$$

Write $S_m=\sum_{n=1}^m a_n/n$. Under the premise,
$S_m\ge F_m/4096\ge1$ through $H$. Therefore

$$
\sum_{n=1}^H (a_n/n) q^n
   = S_H q^H+\sum_{m=1}^{H-1}S_m(q^m-q^{m+1})\ge q .
$$

The omitted terms have absolute sum at most $q^{H+1}/(1-q)$.
We have $0<q<1600/1601$ because $\pi>3$,
$\sqrt N<9600$ and $\exp(u)\ge 1+u$. Also

$$
(1+1/1600)^{1600}
 \ge \sum_{j=0}^4\binom{1600}{j}1600^{-j} > 8/3,
 \qquad (8/3)^8>1601 .
$$

Thus $q^H<1/1601<1-q$ and the tail is smaller than $q$.

Apply Gross, Theorem 3.3(1)–(2) over $\mathbb Q$
(Gross–Zagier and Kolyvagin). The analytic rank is zero,
so the rank is zero and the Tate–Shafarevich group of $E$ is
finite. Isogenous curves have equal rank. On the two-primary
groups, $\phi(X_E)=2X_C$ by [E3.75](E-selmer-growth.md)
and $X_C[2]$ is finite by the two-Selmer bound, so $X_C$ is
finite. This argument needs no formula for its order.

## Sources

- Alexander J. Barrios, Manami Roy, Nandita Sahajpal, Darwin
  Tallana, Bella Tobin and Hanneke Wiersema, *Local data of elliptic
  curves under quadratic twist*, Research in Number Theory (2025),
  [Proposition 3.5 and Theorem 5.1, Table 5](https://arxiv.org/abs/2501.03209),
  [journal version](https://doi.org/10.1007/s40993-025-00650-w).
- Lilybelle Cowland Kellock and Vladimir Dokchitser, *Root numbers
  and parity phenomena*, 2023 preprint, [§§2.1–2.2, Definition 2.1,
  Remark 2.2 and Theorem 2.3](https://arxiv.org/abs/2303.07883).
- Andrew V. Sutherland, *Elliptic Curves*, MIT 18.783 (2025),
  [Lecture 24, §§24.7–24.9, Definition 24.32, Theorem 24.33 and
  Corollary 24.34](https://math.mit.edu/classes/18.783/2025/LectureNotes24.pdf#page=13).
- John E. Cremona, *Algorithms for Modular Elliptic Curves*,
  Cambridge University Press, 2nd ed. (1997),
  [§2.8, (2.8.5)–(2.8.6)](https://wstein.org/edu/Fall2003/252/references/cremona-algs/Cremona-Algorithms_for_modular_elliptic_curves.pdf#page=30)
  and [§2.13](https://wstein.org/edu/Fall2003/252/references/cremona-algs/Cremona-Algorithms_for_modular_elliptic_curves.pdf#page=43).
- Benedict H. Gross, *Lectures on the Conjecture of Birch and
  Swinnerton-Dyer*, IAS/Park City Mathematics Series, author
  notes (2009), [Theorem 3.3, p. 27](https://abel.math.harvard.edu/~gross/preprints/lectures-pcmi.pdf#page=27).
