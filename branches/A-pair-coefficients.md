# A family of two assignments of order five halves

Use [the notation for a pair](A-boundary-pairs.md). Thus
$N=GBC$, $C=UV$, $G>B$ and the four pairwise coprime factors are
$G,B,U,V$. For two different assignments the chosen factors are
$b_1=BU$, $b_2=GU$. This AI-written argument concerns the general
unit-residue problem. The resulting moduli need not be factorials.

### A4.84 The full congruences on the two coefficients

**Plain statement:** Assume the pair condition (1) of A4.80 and put
$A=(B^2C+1)/G$. The integer pairs $(u,v)$ satisfying all four split
tests are in bijection with integers $e,f$ satisfying

$$
A\mid f(BU)^3+e,\qquad B\mid fU^3-eA^3.                     \tag{1}
$$

A pair of coordinates represents the required unit target exactly
when it is primitive in addition.

**Proof idea:** Solve one test from each assignment as an equality
with an integer coefficient. The first congruence makes the recovered
coordinates integral. A test at the loss product gives the second
congruence, and the remaining tests then follow on each factor.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.UnitHeight.Pair.coefficient_tests`](../lean/drafts/UnitHeightCoefficients.lean) — Both directions for integral solutions with the recovered coordinates, before imposing primitivity.

**Proof.** Write

$$
vBU-u=eGV,\qquad uBV+v=fGU.
$$

The unique rational solution is

$$
Au=fBU^2-eV,\qquad Av=eBV^2+fU.                            \tag{2}
$$

Since $B^2UV\equiv-1\bmod A$, multiplication of the first
numerator by $B^2U$ tests the first congruence of (1).
If the first numerator vanishes modulo $A$, so does the second,
by multiplying the first by $-BV$. This proves the integrality test.

The remaining conditions are $BV\mid vGU-u$ and $BU\mid uGV+v$.
They hold modulo $V$ and $U$ respectively since $C\mid G-B$.
Modulo $B$ they are equivalent because $G^2UV\equiv-1$.
From (2) the first requires $f G U^2+eV\equiv0\bmod B$.
Multiply by $U$ and use $AG\equiv1$, $C\equiv-A^2\bmod B$
to get the second congruence of (1). These steps are reversible
also with a modulus of one. At each prime of $N$ the tests
equate one coordinate to a unit times the other. Thus primitivity
makes both units, in particular nonzero.

### A4.85 Exact structure and a height bound when the quotient is one

**Plain statement:** For a pair with the same target, suppose $B>1$
and $G=B^2C+1$. Then
$B=C+1$, exactly two assignments have the given target, and
$N^2<H^5$ at every representative. For $C>1$, put
$s=(1+\sqrt{4C+1})/2$. The stronger inequality

$$
H\ge BC+Bs+s-1                                           \tag{3}
$$

holds, with equality possible only for consecutive $U,V$.

**Proof idea:** The loss product and the agreement product must
be consecutive. In a triple the extreme loss would be smaller
than the present loss yet its gain ratio would have to be larger
than its square. For the height, a single test suffices unless the
common products are consecutive and its quotient is one. In that
case the second congruence of (1) fixes the other coefficient
modulo the loss.

**Lean:** Uncompiled drafts.

- [`Brocard.Draft.UnitHeight.Pair.quotient_one_isolated`](../lean/drafts/UnitHeightQuotientOne.lean) — Incompatibility with the inequalities for an extreme pair in a triple.
- [`Brocard.Draft.UnitHeight.Pair.quotient_one_height`](../lean/drafts/UnitHeightQuotientOne.lean) — The stronger integer bound BC+BU+V after orienting U>V and taking f positive, given the loss congruence.

**Proof.** The pair conditions give $C\mid B-1$ and $B\mid C+1$,
so $B=C+1$. Conversely these values of $B,G$ always satisfy the
pair conditions. Suppose there were a third assignment. Denote the
extreme gain, loss and agreement by $G',B',C'$. By
[A4.9, A4.10 and A4.18](A-assignment-lists.md), $B'>1$,
$G'<(B')^3$ and $C'>B'$ (see also the
[adjacent inequalities](../docs/research/2026-12-11-structure.md)).
But $G'/B'\ge G/B$, so

$$
(B')^3<(B')^2 C'=N/(G'/B')\le B^2 C<B^3 .
$$

It follows that $G'/B'<(B')^2\le(B-1)^2<G/B$, impossible.

If $C=1$ then $(G,B)=(5,2)$, $N=10$ and the minimum height
is three by [A4.82](A-boundary-pairs.md). Now let $C>1$.
Arrange $U>V$ by complementation and put $g=U-V\ge1$.
In (2) we have $A=1$. Since $BV>1$ and $v$ is a unit, $f\ne0$.
Negate the coordinates if necessary to make $f>0$. Then

$$
(BV+1)H\ge fGU,\qquad
 GU-(BV+1)(BC+BU+V)=B^2C(g-1)-B(V^2+C+U)+g .
$$

For $g\ge2$ the difference is positive since $V^2+C+U\le3C$
and $B\ge4$. For $g=1$ and $f\ge2$ the extra $GU$ more than
covers the negative term since $B\ge3$, $U\ge2$. Also
$2s\le U+V+1$, giving $BU+V\ge Bs+s-1$.

For $g=f=1$ we have $U^2=B+V$, $U^3\equiv-1\bmod B$.
Thus $e\equiv-1\bmod B$ by (1). If $e\le-1$ then
$u=BU^2-eV\ge BU^2+V=BC+BU+V$. Otherwise $e\ge B-1$,
so $v\ge B(B-1)V^2+U$. For $V\ge2$,
$(B-1)V^2=UV^3>U^2$, which suffices.
For $V=1$ we have $B=3$, $U=2$. The value $e=2$ gives
$(u,v)=(10,8)$, and $e\ge5$ gives $v\ge17>13$.
This proves (3). As $s>1$, we have $H>B^2$, while
$N=B(B-1)(B^2(B-1)+1)<B^5$. Hence $N^2<H^5$.

### A4.86 Attainment and the lower limit on any universal exponent

**Plain statement:** For every integer $k\ge1$ with $k\not\equiv2\bmod5$,
take $V=k$, $U=k+1$, $C=UV$, $B=C+1$, $G=B^2 C+1$ and $N=BGC$.
There exists a target with exactly two assignments and
$H_N(t)=BU^2+V$, even upon refining the nonempty products into full
prime powers. Along this family $N/H_N(t)^{5/2}\to1$, so no
uniform bound $N\ll H^\alpha$ with $\alpha<5/2$ is possible for
two assignments of minimum height at least two.

**Proof idea:** Use the coefficients minus one and one. A common
prime divisor of the coordinates would have to be five. Excluding
one residue class gives primitivity, and the sharp bound (3) then
proves minimality. The leading terms give the limit.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.UnitHeight.Pair.two_assignment_example`](../lean/drafts/UnitHeightTwoExamples.lean) — Primitivity, height and all four divisibilities. The limiting exponent follows separately in the written argument.

**Proof.** The four factors are pairwise coprime. Use those greater
than one as blocks, omitting $V=1$ for $k=1$. At that endpoint
$N=114$, $(u,v)=(13,-1)$ and the two $b$'s are $6$ and $38$.
By (1)–(2) the choice $e=-1$, $f=1$ gives

$$
u=BU^2+V,\qquad v=U-BV^2 .
$$

Indeed $U^3\equiv-1\bmod B$, and the modulus $A$ is one.
The coordinates are odd, $u>|v|$ and

$$
u-v=C(2B+1),\qquad u+v=(2k+1)(B+1).
$$

Since $C$ is coprime to $2k+1$ and $\gcd(C,B+1)\mid2$,
any common prime must divide $2B+1$. It is prime to $B+1$,
so it divides $2k+1$. Now $2(2B+1)=(2k+1)^2+5$ would force
the prime to be five and $k\equiv2\bmod5$, excluded.
Conversely in the excluded class both coordinates are divisible
by five and $5\mid G$, so cancelling them is not justified by
these congruences. By A4.85 the target has exactly two assignments
and (3) is attained since $s=U$. Finally $H_N(t)\sim k^4$ and
$N\sim k^{10}$. For example $k=3$ gives the two values of $b$
equal to $52$ and $8116$ at $211/(-113)$ modulo $316524$.
