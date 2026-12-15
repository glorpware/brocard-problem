# T — Connections to other fields

For the integer equation $n!+1=m^2$, the three known indices are $4,5,7$. Two
connections below give necessary conditions on any further solution. Two comparison
families change the factorial itself and show how changing the algebra changes the answer.

| Field | What a solution would give | What can be decided |
| --- | --- | --- |
| Smooth numbers and the $S$-unit equation | Consecutive $n$-smooth integers of size about $\sqrt{n!}/2$ | A published table excludes a finite interval. A uniform height estimate would imply finiteness. |
| Elliptic curves and rational cubes | A point of infinite order at a prescribed coordinate on a Mordell curve, and an explicit sum of two rational cubes | Rank zero excludes an index. Two adjacent factorials illustrate the information lost by retaining only the rank. |
| Finite linear groups | The ordinary factorial arises by specializing a normalized group-order polynomial | In dimension two the unnormalized order plus one is square only over the field with three elements. |
| Polynomial arithmetic over finite fields | Carlitz's factorial supports an independently classified square-shift equation | Odd characteristic and characteristic two give different answers. See the updated [F4.1](F-models.md#f41-takedas-polynomial-analogue). |

## T1 — How large can two consecutive smooth numbers be?

A positive integer is $B$-smooth if each of its prime divisors is at most $B$.
For integer $B\ge2$, let $H(B)$ be the largest **lower** member of a $B$-smooth
pair $(r,r+1)$. Such a maximum exists by Størmer's theorem. Equivalently, the two
members solve the equation $v-u=1$ in positive integers supported on a fixed
set of primes. Here the set grows with $n$. This sharpens the question in C2
and E2 from counting pairs to bounding their size. [C2](C-analytic.md) · [E2](E-geometry.md) · [Lehmer, §§1–2 and Table A](https://doi.org/10.1215/ijm/1256067456)

### T1.1 A height threshold sufficient for finiteness

**Plain statement:** If $\limsup_{B\to\infty}\log H(B)/(B\log B)<1/2$, only
finitely many $n$ solve the integer equation. The strict bound on $H$ is an open
hypothesis. The implication has a reviewed written proof.

**Proof idea:** At a solution with $n\ge4$, [A1.1](A-arithmetic.md#a11-equivalence-with-two-consecutive-factors)
gives $r=(m-1)/2$ and $4r(r+1)=n!$. Thus $r\le H(n)$. Along any unbounded
sequence of solutions, $r=(\sqrt{n!+1}-1)/2$ and Stirling's formula gives
$\log r=\tfrac12\log(n!)-\log 2+o(1)\sim\tfrac12 n\log n$. Such a
sequence forces the global limsup to be at least $1/2$. A non-strict upper bound
at $1/2$ leaves this possibility open.

**A finite application.** Lehmer's Table A gives $H(41)=63\thinspace927\thinspace525\thinspace375$.
For $23\le n\le42$ the prime divisors of $n!$ are all at most $41$. Hence a
solution would require $n!\le4H(41)(H(41)+1)$. In fact,

$$
4H(41)(H(41)+1)=16\thinspace346\thinspace914\thinspace002\thinspace540\thinspace785\thinspace664\thinspace000
< 25\thinspace852\thinspace016\thinspace738\thinspace884\thinspace976\thinspace640\thinspace000=23!.
$$

This recovers an interval already covered by P3 using one table entry. At $43$
a new prime enters the factorial. The published maximum, including its
exhaustiveness, is the input to the argument. [Lehmer, Theorem 7 and Table A, pp. 65–66](https://doi.org/10.1215/ijm/1256067456)

**Distance to an unconditional result.** Let $P^+(a)$ be the greatest prime
divisor of $a>1$. Pasten's Corollary 1.5 applied to the coprime pair $(1,r)$ gives
$P^+(r(r+1))\gg (\log\log r)^2/\log\log\log r$ for large $r$. At factorial
size the bound is of order $(\log n)^2/\log\log n$, which is compatible with
$P^+(r(r+1))\le n$. A uniform lower bound $P^+(r(r+1))\ge c\log r$ with
$c>0$ would already suffice. Mulder, Sterner and van Woerden obtain
$\log H(B)\sim2e\sqrt B$ **assuming their Heuristic 3.1**. That estimate would
meet the threshold, with no explicit integer cutoff. [Pasten, Corollary 1.5](https://arxiv.org/pdf/2312.03566#page=3) · [Mulder, Sterner and van Woerden, Theorem 1.1 and Heuristic 3.1](https://doi.org/10.1007/s40993-026-00821-3)

The [complete smooth-neighbour catalogue experiment](T-smooth-profiles.md) tests which factorial valuations survive after removing the height equality.

## T2 — The prescribed point on a Mordell curve

Write $n!=d u^3$ uniquely with $d,u>0$ and $d$ cube-free, by reducing each
prime exponent modulo three. The elliptic curve is $E_d:Y^2=X^3+d^2$.
Its coefficient and the required first coordinate play different roles.

### T2.1 Integral points at the required coordinate

**Plain statement:** For integers $d\ne0,u$, the number $d u^3+1$ is a square
if and only if $E_d$ has an integral point with $X=du$.

**Proof idea:** A square root $m$ gives $Y=dm$. Conversely, at $X=du$ one has
$Y^2=d^2(d u^3+1)$, so $d^2\mid Y^2$ implies $d\mid Y$. Dividing by $d^2$
recovers the integer square. At factorial indices either sign gives the same
positive square root.

**Lean:** `Brocard.mordell_prescribed_coordinate` in [MordellCoordinate.lean](../lean/Brocard/T/MordellCoordinate.lean).

### T2.2 Positive rank is necessary

**Plain statement:** A solution with $n\ge3$ yields a rational point of
infinite order on $E_d$. A certified rank of zero therefore excludes every
index with this $d$. The rank implication has a reviewed written proof.

**Proof idea:** The discriminant is $-432d^4\ne0$. The Nagell–Lutz theorem says
that a rational torsion point with nonzero ordinate on $Y^2=X^3+AX+B$, for
integral $A,B$, has $Y^2\mid 4A^3+27B^2$. At $(du,dm)$ this would give
$m^2\mid27d^2$. Every prime dividing $3d$ divides $n!$, whereas $m^2=n!+1$,
so $\gcd(m,3d)=1$. This would force $m=1$. [Nekovář, Theorem 3.2.6 (Lutz, Nagell), p. 51](https://webusers.imj-prg.fr/~jan.nekovar/co/ln/el/el2.pdf#page=51)

| $n$ | $d$ | $u$ | Required $X$ | What happens |
| ---: | ---: | ---: | ---: | --- |
| 4 | 3 | 2 | 6 | $(6,15)$ lies on $E_3$. |
| 5 | 15 | 2 | 30 | $(30,165)$ lies on $E_{15}$. |
| 7 | 630 | 2 | 1260 | $(1260,44730)$ gives positive rank on $E_{630}$. |
| 8 | 630 | 4 | 2520 | The same curve has positive rank, but $200^2<8!+1<201^2$. |

Bennett and Ghadermarzi classified the integral points of $Y^2=X^3+k$ for all
nonzero integers $|k|\le10^7$. Here $k=d^2$, so their range covers $d\le3162$.
Every prime in $(n/2,n]$ occurs once in $n!$ and divides $d$. Bertrand's
postulate then gives $d>n/2$ for $n\ge3$. A fixed catalogue covers only bounded
indices. [Bennett and Ghadermarzi, equation (1.1) and §2](https://personal.math.ubc.ca/~bennett/BeGh-LMSJCM-2015.pdf)

### T2.3 Twice the cube-free part is a sum of rational cubes

**Plain statement:** Whenever $m^2-1=d u^3$ over the rationals and $u\ne0$,
there are rational $a,b$ with $a^3+b^3=2d$. A proof that $2d$ is not such a
sum excludes the corresponding factorial indices.

**Proof idea:** Set $x=(m+1)/u$ and $y=(m-1)/u$. Then $xy(x-y)=2d$.
For integral $2d$, the forward direction of Jha, Majumdar and Sury's
Lemma 1.14 applies. The Lean proof constructs witnesses even for rational $d$.
Put $s=9(m^2-1)$, $t=m^3-9m$ and $D=3u(m^2+3)$. The two witnesses are
$(s+t)/D$ and $(s-t)/D$. Expanding their cubes verifies the identity.
At $n=4$ this gives $6=(37/21)^3+(17/21)^3$. [Jha, Majumdar and Sury, Lemma 1.14, p. 4664](https://www.isibang.ac.in/~sury/jms.pdf#page=8)

**Lean:** `Brocard.double_coefficient_cube_sum` in [RationalCubeSum.lean](../lean/Brocard/T/RationalCubeSum.lean).

A worked table lookup uses $11!=23100\cdot12^3$. A solution would make
$2d=8\cdot5775$ a rational cube sum. Dividing each witness by two would
give a cube sum for $5775$. The external table for $x^3+y^3=h$ reports
rank zero and trivial torsion at $h=5775$, so its entry excludes this
possibility. This application takes the table entry as input. [Rational points on cubic curves, row 5775](https://www.kaynet.or.jp/~kay/misc/nna10000.html)

## T3 — Group orders and generalized factorials

For $S=\lbrace1,q,q^2,\ldots\rbrace$ and integer $q\ge2$, Bhargava's generalized factorial
of index $k$ is $P_k(q)=\prod_{i=0}^{k-1}(q^k-q^i)$. For prime powers $q$, this
is $|\mathrm{GL} _ k(\mathbb F_q)|$. After choosing $i$ independent columns, their
span has $q^i$ elements, leaving $q^k-q^i$ choices for the next column.
The direct link back to $k!$ is the polynomial identity

$$
P_k(q)=q^{k(k-1)/2}(q-1)^k\prod_{j=1}^{k}(1+q+\cdots+q^{j-1}).
$$

At $q=1$ the product on the right after the two prefactors is $k!$.
Dividing away those prefactors changes the square-shift equation. [Bhargava, Example 18 and §10](https://doi.org/10.2307/2695734) · [Earlier F5 lead](F-models.md)

### T3.1 Complete classification in dimension two

**Plain statement:** For every integer $q\ge2$, $N=(q^2-1)(q^2-q)+1$ is a
square exactly when $q=3$. Thus $|\mathrm{GL} _ 2(\mathbb F_3)|+1=49$ is the
unique solution in this finite-group family.

**Proof idea:** Let $K=2q^2-q-1$. Expansion gives
$4N-(K-1)^2=3q^2$ and $K^2-4N=(q-3)(q+1)$. For $q\ge4$, $4N$ lies strictly
between the consecutive squares $(K-1)^2$ and $K^2$. If $N=m^2$, then $4N$
would itself be a square. The two boundary values of $N$ are $7$ and $49$.
Fixing the dimension gives one polynomial to bound as $q$ varies. In the
ordinary factorial equation the length of the product varies.

**Lean:** `Brocard.generalLinearTwo_square_iff` in [GeneralLinearTwo.lean](../lean/Brocard/T/GeneralLinearTwo.lean).
The theorem covers the integer polynomial. Counting columns supplies its group interpretation.

## Open research questions

1. Can the height bound in T1.1 be proved for a narrower family of smooth neighbours?
   A factorial pair must place each prime in $(n/2,n]$ on exactly one side with
   exponent one. This gives a precise restriction to retain when comparing an
   extremal smooth-twin calculation with the existing prime-block conditions in A3.
2. Which cube-free parts of factorials admit a uniform rank-zero or cube-sum
   obstruction? For an individual $d$, descent can give a rank upper bound.
   A positive bound needs more work. The shared $d$ for $7!$ and $8!$ tests any
   proposed converse.
3. For fixed dimension four, which integer values $q\ge2$ make $P_4(q)+1$ a
   square? Expanding its square root at infinity gives a candidate pair of
   polynomial bounds. To classify a family one must control the remainder and
   check the finite range where those bounds overlap a square.
