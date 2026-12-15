# Independently certified early plateaus in two Pell class-number families

This continues [A6.37–39](A-pell-order-witnesses.md). The results below are
unconditional sufficient conditions. They do not use abc, GRH, a regulator, or a
precomputed fundamental Pell unit. A class number in a hypothesis is certified
by enumeration of reduced primitive forms; it is not reconstructed from the
coefficient being tested.

The subsequent [mirror-field expansion](A-pell-structural-plateaus.md)
and [exact-valuation and multiprime expansion](A-pell-multiprime-plateaus.md)
add A6.45–56. They preserve the results below, resolve the earlier inconclusive
outcomes at `n=11,15` with exact valuation obstructions, and provide further
independent sufficient families. See the
[expanded handoff](../docs/research/A6-plateau-expansion-handoff.md).

The useful families are recognized from the squarefree kernel of a factorial,
one congruence, and one equality of independently calculated class numbers:

| Family | Conditions on the index and its squarefree kernel | Forced first plateau | Exclusion order |
| --- | --- | --- | --- |
| Dyadic | $n\ge12$, $D\equiv3\pmod8$, $h^+(16D)=h^+(4D)$ | $b_2=2$ | $2^{u-1}$ |
| Ramified triadic | $n\ge15$, $D\equiv3\pmod9$, $h^+(36D)=h^+(4D)$ | $b_3=1$ | $3^v$ |

Here $n!=Ds^2$, $D>1$ is squarefree, $u=v_2(s)$, and $v=v_3(s)$.
Every member of either family is excluded. No assertion is made that either
family contains infinitely many factorial indices, or that its class-number
equality follows from the congruence alone. This is a sufficient-condition
result with certified examples, not a classification of factorial kernels.

## The orders, conductors, and the finite meaning of “early enough”

Let $K_D=\mathbb Q(\sqrt D)$, with fundamental discriminant $\Delta_D$, and set

$$
f_0=\begin{cases}2&D\equiv1\pmod4,\cr1&D\equiv2,3\pmod4.\end{cases}
\qquad
\mathcal O_0=\mathbb Z[\sqrt D]
            =\mathbb Z+f_0\mathcal O_{K_D},\qquad
\delta=4D=f_0^2\Delta_D.
$$

The $p$-tower consists of

$$
\mathcal O_{p,j}=\mathbb Z[p^j\sqrt D]
 =\mathbb Z+f_0p^j\mathcal O_{K_D},\qquad
H_{p,j}=h^+(4Dp^{2j}),\qquad j\ge0.
$$

Thus $p^j$ is the conductor multiplier relative to $\mathcal O_0$;
the conductor in the maximal order is **$f_0p^j$**. In particular, when
$D\equiv1\pmod4$, the tower starts at conductor two, not at the maximal order.

For reference only, write the fundamental positive norm-one unit of
$\mathcal O_0$ as $\varepsilon=x+y\sqrt D$. It is a theoretical variable in the
proof, not an input to the certification procedure. For $p=2,3$, let $r_p$ be
its first scalar rank modulo $p$ and let $b_p$ be the valuation of the
$\sqrt D$ coefficient in $\varepsilon^{r_p}$. A6.38–39 give, for $w\ge1$,

$$
t_{p^w}=r_pp^{(w-b_p) _ +},\qquad
\frac{H_{p,1}}{H_{p,0}}=\frac{p-\chi_{4D}(p)}{r_p},\qquad
\frac{H_{p,j+1}}{H_{p,j}}=
\begin{cases}p&1\le j<b_p,\cr1&j\ge b_p.\end{cases}
$$

The first plateau in this statement is sought at **$j\ge1$**. An equality
$H_{p,0}=H_{p,1}$ determines $r_p$; by itself it does not determine $b_p$.

Set $c=\lceil\sqrt{D+1}\rceil$, and let $T_j$ denote the Chebyshev polynomials,
with $T_0(c)=1$, $T_1(c)=c$, and
$T_{j+2}(c)=2cT_{j+1}(c)-T_j(c)$. The exact finite cap is

$$
B(n,D)=\max\lbrace j\ge0:T_j(c)^2\le n!+1\rbrace.
$$

This is the quantity called $K$ in A6.37; a different letter here avoids
confusion with the quadratic field. A hypothetical square $n!+1=m^2$ has a
Pell exponent $1\le k\le B(n,D)$, while the exact joint requirement is

$$
L=\operatorname{lcm}(t_{2^u},t_{3^v})\mid k.
$$

“Early enough” means that a certified upper bound on one or both plateau
depths makes a certified divisor of $L$ exceed this finite cap. It is enough
to establish either

$$
t_{2^u}>B(n,D)
\quad\text{or}\quad
t_{3^v}>B(n,D).
$$

Here $t_1=1$. The rank formula for $t_{p^w}$ applies when $w\ge1$.
For example $4!=6\cdot2^2$ gives $v=0$ and $t_{3^v}=1$, as required by
the solution with Pell exponent $k=1$.

No asymptotic $O(\log n)$ estimate is substituted for this inequality in the
worked exclusions below. All data needed for $D,s,u,v,c,B$ are obtained from
integer factorial arithmetic and the recurrence for $T_j$.

### A6.41 Theorem: the dyadic family (derived)

**Plain statement:** If $n\ge12$, $D\equiv3\pmod8$, and
$h^+(16D)=h^+(4D)$, then $n!+1$ is not a square.

**Proof idea:** The initial equality forces rank two. The norm equation
modulo eight forces depth two, whose finite order exceeds the Chebyshev cap.

**Proof of the plateau.** Since $2\mid4D$, the character at two is zero.
The initial class-number ratio is $2/r_2$. Equality therefore forces
$r_2=2$, so $y$ is odd. The norm equation and the congruence on $D$ imply

$$
x^2=1+Dy^2\equiv4\pmod8.
$$

Consequently $v_2(x)=1$, and the coefficient in the square of the unit is
$2xy$, of valuation exactly two. Thus $b_2=2$ and

$$
H_{2,0}=H_{2,1},\qquad H_{2,2}=2H_{2,1},\qquad
H_{2,j}=H_{2,2}\quad(j\ge2).
$$

The equality at levels zero and one is followed by growth. The first plateau
to which A6.39 applies is $H_{2,2}=H_{2,3}$, not the initial equality.
For $u\ge2$ the exact order is

$$
t_{2^u}=2\cdot2^{u-2}=2^{u-1}.
$$

The elementary inequalities established below give
$2^{u-1}>n>B(n,D)$ for every $n\ge12$, which contradicts the required
divisibility $t_{2^u}\mid k$. This proves the statement. $\square$

In this family $D\equiv3\pmod4$, so $f_0=1$, and the relevant absolute
conductors are $1,2,4,8$. A norm-minus-one unit is impossible modulo four.

### A6.42 Theorem: the ramified triadic family (derived)

**Plain statement:** If $n\ge15$, $D\equiv3\pmod9$, and
$h^+(36D)=h^+(4D)$, then $n!+1$ is not a square.

**Proof idea:** The initial equality forces rank three. The first ramified
cubic coefficient has exactly one factor of three because `D/3=1 mod 3`,
giving an order that exceeds the finite cap.

**Proof of the plateau.** The prime three is ramified in $K_D$, because
$D$ is squarefree and $3\mid D$. Thus $\chi_{4D}(3)=0$, and the initial
class-number ratio is $3/r_3$. Equality forces $r_3=3$, hence $3\nmid y$.
The coefficient in the cube is

$$
y_3=(4x^2-1)y=(3+4Dy^2)y
    =3y\left(1+4(D/3)y^2\right).
$$

Here $D/3\equiv1\pmod3$ and $y^2\equiv1\pmod3$, so the parenthesized
factor is two modulo three. Therefore **$b_3=1$ exactly**, including the
ramified local calculation, and

$$
H_{3,0}=H_{3,1}=H_{3,2}=H_{3,3}=\cdots.
$$

For $v\ge1$ the exact local order is

$$
t_{3^v}=3\cdot3^{v-1}=3^v.
$$

The elementary inequalities below give $3^v>n>B(n,D)$ for every $n\ge15$.
This contradicts $t_{3^v}\mid k$ and proves the statement. $\square$

In this family the absolute conductors are $f_0,3f_0,9f_0,\ldots$.
A norm-minus-one unit is impossible modulo three. In the plateau conclusion
$b_3=1$, the congruence $D\equiv3\pmod9$ cannot be weakened to $3\mid D$;
a factorial counterexample to that depth criterion is given below. It
refutes the weakened depth assertion, not the nonsquare theorem with its
stated hypotheses.

### A6.40 Elementary uniform comparison with the finite Pell cap (derived)

**Plain statement:** For `n>=4`, the cap is less than `n`; moreover
`2^(u-1)>n` for `n>=12` and `3^v>n` for `n>=15`.

**Proof idea:** Bertrand's theorem bounds the factorial squarefree kernel
from below, and elementary valuation growth proves the explicit thresholds.

These bounds are deliberately coarse; their role is to prove that every
member of the displayed sufficient-condition families is excluded.

**Cap lemma.** For $n\ge4$, $B(n,D)<n$.

Bertrand's theorem (see Mathlib's
[`Nat.exists_prime_lt_and_le_two_mul`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/NumberTheory/Bertrand.html))
applied at $\lfloor n/2\rfloor$ gives a prime $q$ with $n/2<q\le n$. Its factorial
valuation is one, so $q\mid D$ and $D>n/2$. For
$\alpha=c+\sqrt{c^2-1}$, the definition of $c$ gives

$$
\alpha\ge\sqrt{D+1}+\sqrt D>\sqrt{2n}.
$$

The identity $T_n(c)=(\alpha^n+\alpha^{-n})/2$ now implies

$$
T_n(c)^2>\frac{(2n)^n}{4}
 =2^{n-2}n^n\ge4n^n>n!+1.
$$

The recurrence is strictly increasing at $c\ge2$, so the stated cap follows.

**Dyadic comparison.** For $12\le n\le15$, $u=5$, so $2^{u-1}=16>n$.
Four consecutive integers contribute at least three factors of two; hence
$u(n+4)\ge u(n)+1$. If $2^{u(n)-1}>n$, then
$2^{u(n+4)-1}\ge2\cdot2^{u(n)-1}>2n\ge n+4$.
Induction from the four initial cases proves $2^{u-1}>n$ for every $n\ge12$.

**Triadic comparison.** For $15\le n\le17$, $v=3$, so $3^v=27>n$.
For $n\ge18$, put $q=\lfloor n/6\rfloor\ge3$. Legendre's formula gives
$v\ge\lfloor\lfloor n/3\rfloor/2\rfloor=q$. The inequality
$3^q>6q+5$ holds at $q=3$ and is preserved on increasing $q$ by one.
Since $n\le6q+5$, it follows that $3^v>n$.

These are finite inequalities with explicit thresholds, not eventual
estimates with unevaluated constants.

## A6.43 Certified factorial examples (computed)

The class-number computations use reduced primitive forms, with separate
enumeration and orbit-counting implementations. They do not calculate a
fundamental unit, a regulator, or a Pell coefficient as an input.

| $n$ | $D$ | $s$ | $f_0$ | Independent initial class numbers | Forced order | $B(n,D)$ |
| ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 13 | 3003 | 1440 | 1 | $h^+(4D)=h^+(16D)=16$ | $t_{2^5}=16$ | 2 |
| 21 | 969969 | 7257600 | 2 | $h^+(4D)=h^+(36D)=64$ | $t_{3^4}=81$ | 3 |
| 22 | 176358 | 79833600 | 1 | $h^+(4D)=h^+(36D)=64$ | $t_{3^4}=81$ | 3 |
| 29 | 1292646 | 2615348736000 | 1 | $h^+(4D)=h^+(36D)=32$ | $t_{3^6}=729$ | 4 |

Each displayed order is a divisor of the exact joint order $L$. Thus the
actual finite contradictions are respectively $16>2$, $81>3$, $81>3$, and
$729>4$. Nothing about the uncomputed other tower is needed for these
exclusions.

For an explicit audit of the cap, the recurrence gives:

| $n$ | $c$ | $T_{B}(c)$ | $T_{B+1}(c)$ |
| ---: | ---: | ---: | ---: |
| 13 | 55 | 6049 | 665335 |
| 21 | 985 | 3822683545 | 7530684643201 |
| 22 | 420 | 296350740 | 248934268801 |
| 29 | 1137 | 13370003156737 | 30403381298909937 |

In every row the certificate verifies the integer inequalities
$T_B(c)^2\le n!+1<T_{B+1}(c)^2$. In the first row the independently
counted tower at levels $0,1,2,3$ is $(16,16,32,32)$, confirming the
predicted first plateau at level two. At $n=21$ the maximal-order
conductors in the initial comparison are **two and six**.

## A6.44 Two false plateau criteria, and the ramified counterexample (refuted criterion)

The statement “the first equality, including level zero, is the depth” is
false. The dyadic factorial example $n=13$ already has

$$
H_{2,0}=H_{2,1}=16,\qquad H_{2,2}=H_{2,3}=32,
$$

so equality at zero is followed by growth. A6.39 explicitly begins its
plateau search at level one.

A second tempting criterion is “if $3\mid D$ and
$h^+(36D)=h^+(4D)$, then $b_3=1$.” It is false even for factorial kernels:

$$
12!=231\cdot1440^2,\qquad
(H_{3,0},H_{3,1},H_{3,2},H_{3,3})=(8,8,24,24).
$$

Here $D=231\equiv6\pmod9$. The initial equality gives $r_3=3$, but the
first plateau after level one occurs at level two: $b_3=2$. In general,
when $D/3\equiv2\pmod3$ and $3\nmid y$, the factor
$1+4(D/3)y^2$ in $y_3$ is zero modulo three, so the cancellation cannot
be discarded. The known unit $76+5\sqrt{231}$ is consistent with this
calculation, but is not used to obtain the class numbers or to certify
this counterexample.

At this particular index, $v=2$ and the triadic order is only
$t_{3^2}=3=B(12,231)$; the triadic tower alone therefore gives **no strict
exclusion**. The joint test or the dyadic tower can still exclude the
index. This distinction prevents a correct qualitative observation about
early growth from being mistaken for a finite contradiction.

## Independence, Pell index one, and limitations

The certification path is

1. factor $n!$ by its known prime valuations to obtain $D$ and $s$;
2. verify one congruence on $D$;
3. independently enumerate narrow form classes for the two specified
   orders;
4. infer the first rank from the initial class-number ratio, and the
   precise depth from the small-modulus argument;
5. compare the resulting exact order with the integer cap.

The proof uses the existence of a fundamental positive unit, as does
A6.39. The algorithm does not first calculate it. In particular, it does
not insert a Pell regulator into the analytic class-number formula and
then read back the same local valuation. Exhaustive reduced-form
enumeration may still be expensive; independence is an evidential
property here, not a claim of superior asymptotic complexity.

**Pell index one is reached.** In the dyadic family the class ratio forces
$r_2=2$, and in the triadic family it forces $r_3=3$. Since $2\mid s$ and
$3\mid s$ in the stated index ranges, respectively, either condition
already makes $k=1$ impossible. The stronger finite inequalities exclude
every positive exponent permitted by the height cap. This route does not
leave the usual fundamental-unit case untreated.

What remains open is a structural theorem ensuring the required class-number
equalities for a larger, independently recognizable infinite set of factorial
indices, or a uniform sublinear bound on at least one of $b_2,b_3$.
The congruences alone do not ensure initial equality: for example, at
$n=14$ the kernel is $858\equiv3\pmod9$, but
$h^+(4D)=8$ and $h^+(36D)=24$; at $n=18$, the kernel is
$12155\equiv3\pmod8$, but $h^+(4D)=16$ and $h^+(16D)=32$.
Those nonmembers do not refute either theorem.

## Source and verification scope

The quadratic-order class-number formula is Proposition 2 of
Masanobu Kaneko, Hideyuki Sakata, and Maiko Takeuchi,
[On the parity of calibers of real quadratic orders](https://www2.math.kyushu-u.ac.jp/~mkaneko/papers/54calibar_parity.pdf).
Its Section 1 identifies reduced quadratic irrationals and class orbits;
Section 2 discusses continued-fraction periods. Proposition 2 is stated
for ordinary class numbers. In both families above norm-minus-one units
are impossible, so $h^+=2h$ in every order and the class-number ratios
are unchanged. A6.39 supplies the general narrow normalization.

The written proofs A6.40–42 passed an
[independent hostile AI review](../docs/research/A6-plateau-referee.md).
A6.43 records only the stated finite computations, and A6.44 records the
refuted depth criterion. The
[handoff and exact reproduction commands](../docs/research/A6-plateau-handoff.md)
record the evidence scope and environment limitations.

The pinned Lean toolchain verified the auxiliary congruence in A6.42.
When $a\equiv1\pmod3$ and $3\nmid y$, the cubic multiplier $3+12ay^2$
is six modulo nine. With $D=3a$, this is the factor $3+4Dy^2$.
The class-number and unit-group steps have written proofs.
[Auxiliary congruence](../lean/PellPlateauRamified.lean) ·
[Integration audit](../docs/research/evening-integration-2026-12-10.md)

The existing [DependencyArithmetic.lean](../lean/DependencyArithmetic.lean)
contains the final scalar implication that a divisor exceeding a positive
index's cap is impossible.

No theorem here asserts the Brocard conjecture or an extension of the known
numerical search range.
