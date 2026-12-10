# A6 structural plateau expansion: an imaginary mirror certificate

## Scope and evidence status

This note continues `branches/A-pell-class-number-plateaus.md` on
`research/a6-pell-class-number-plateaus`, based on main commit
`fbbc55d9492c906d889f8704c818c675826cd9e4`. Its principal result is an
unconditional sufficient condition for an early triadic plateau that is
certified in an **imaginary quadratic field**. It does not compute the real
fundamental unit, the real regulator, or a real class number reconstructed
from that regulator.

The condition permits more residue cases than the earlier ramified family: it
allows every squarefree `D` outside `D = 6 (mod 9)`, provided the ordinary
class number of the mirror field is prime to 3. It proves nonsquareness for
all members with `n >= 24`, with sharper thresholds in several residue
classes. The family is explicitly recognizable, but no infinitude or
density statement about its factorial indices is asserted.

The mathematical argument below is a written derivation from the cited
class-field-theoretic theorem and A6.37–40. The independent computation
packet supplies finite membership certificates. Claim registration and
hostile review are recorded in the accompanying expansion integration; this
file alone does not assert a successful Lean build or a `formalized` status.

## 1. Definitions and the finite obstruction

For `n >= 4`, write

\[
 n!=D s^2,\qquad D>1\text{ squarefree},\qquad
 v=v_3(s)=\left\lfloor\frac{v_3(n!)}2\right\rfloor.
\]

Let `F = Q(sqrt(D))`. Distinguish the following orders:

\[
 \mathcal O_0=\mathbf Z[\sqrt D],\qquad
 \mathcal O_{3,j}=\mathbf Z+3^j\mathcal O_0
                 =\mathbf Z[3^j\sqrt D].
\]

Their discriminants are `4D` and `4D 3^(2j)`. Relative to the maximal
order `O_F`, the conductor of `O_0` is

\[
 f_0=\begin{cases}2&D\equiv1\pmod4,\\1&D\equiv2,3\pmod4,
 \end{cases}
\]

and the conductor of `O_(3,j)` is `f_0 3^j`. Put

\[
 H_{3,j}=h^+(4D3^{2j}).
\]

Let `epsilon = x+y sqrt(D) > 1` generate the positive norm-one units of
`O_0`. With the scalar rank `r_3` and seed depth `b_3` of A6.38–39,

\[
 t_{3^w}=r_3\,3^{\max(w-b_3,0)}\quad(w\ge1).
\]

The first equality `H_(3,j+1)=H_(3,j)` with `j >= 1` occurs at `j=b_3`.
An equality between levels 0 and 1 is not this first positive-level
plateau: it identifies the scalar rank.

For a particular index, define `c=ceil(sqrt(D+1))`, `T_0=1`, `T_1=c`,
`T_(j+2)=2cT_(j+1)-T_j`, and

\[
 K=\max\{j:T_j(c)^2\le n!+1\}.
\]

A6.37 says that a Brown solution has a Pell exponent `1 <= k <= K`
divisible by the exact joint local order. Therefore **early enough** here
means that an independently certified lower bound `B_3` for `t_(3^v)`
satisfies the strict finite inequality

\[
                 B_3>K.                                      \tag{1}
\]

This single-prime inequality already contradicts the joint depth
requirement. Every exclusion reported at a particular index must retain
the actual integers `B_3` and `K`; equality is inconclusive.

## 2. External input: the imaginary mirror field

Define the negative squarefree radicand

\[
 q(D)=\begin{cases}-3D&3\nmid D,\\-D/3&3\mid D,
 \end{cases}
\]

and its fundamental discriminant

\[
 \Delta^*(D)=\begin{cases}q(D)&q(D)\equiv1\pmod4,\\4q(D)&\text{otherwise}.
 \end{cases}
\]

Thus `M=Q(sqrt(-3D))=Q(sqrt(q(D)))` is imaginary quadratic and
`h(Delta*)` is its ordinary maximal-order class number, with conductor 1.
There is no narrow/ordinary distinction for this imaginary field.

We use Georges Gras, *On p-rationality of number fields. Applications –
PARI/GP programs*, Publications mathématiques de Besançon 2019/2,
29–51, DOI [10.5802/pmb.35](https://doi.org/10.5802/pmb.35),
[published PDF](https://numdam.org/item/10.5802/pmb.35.pdf).
Example 1.5 gives, for real quadratic `F`, the equivalence

\[
 F\text{ is 3-rational}\quad\Longleftrightarrow\quad
 D\not\equiv6\pmod9\ \text{ and }\ 3\nmid h(\Delta^*(D)).       \tag{2}
\]

The same paper's §5.1.3, printed page 42, supplies the normalized regulator
criterion. If `xi > 1` is a maximal-order fundamental unit, 3-rationality
implies that

\[
 \frac{\xi^q-1}{3}\text{ is a 3-adic unit},\quad
 q=\begin{cases}2&D\equiv1\pmod3,\\8&D\equiv2\pmod3,
 \end{cases}                                                 \tag{3}
\]

when 3 is unramified, and that

\[
                 \frac{\xi^2-1}{\sqrt D}
                 \text{ is a 3-adic unit}                    \tag{4}
\]

when `D = 3 (mod 9)`. The real quadratic specialization is unconditional.
The local roots of unity responsible for the exception `D = 6 (mod 9)`
are expressly part of Example 1.5; they cannot be omitted.

Equations (3) and (4) are used **as theoretical consequences of (2)**.
The certificate procedure evaluates neither expression. Its input is a
finite enumeration of positive definite forms of discriminant `Delta*`.
This distinction is essential: calculating the real regulator first and
then recovering its class number would merely repeat the original Pell
test.

### Literature and Mathlib check

The search was made before constructing the proof below. In addition to
Gras, the genus comparison in §7 uses Peter Stevenhagen, *Rédei
reciprocity, governing fields and negative Pell*, Math. Proc. Cambridge
Philos. Soc. 172 (2022), 627–654,
[DOI 10.1017/S0305004121000335](https://doi.org/10.1017/S0305004121000335),
Theorem 2.1.

Mathlib's documented
[`NumberField.ClassNumber`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/NumberTheory/NumberField/ClassNumber.html)
and
[`QuadraticField.Basic`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/NumberTheory/NumberField/QuadraticField/Basic.html)
provide general class-number and quadratic-order infrastructure. A
targeted search for the 3-rationality/mirror theorem did not locate a
ready-made formalization. Those online pages are unversioned search
evidence, not a verification of availability at the repository's pinned
Mathlib commit `f897ebcf72cd16f89ab4577d0c826cd14afaafc7` (`v4.24.0`).
The compiler and pinned build remain unavailable in this environment.

## 3. Passing from the maximal order to the integer Pell order

Let `eta=A+B sqrt(D)>1` generate the maximal-order positive norm-one
units. Its coordinates lie in `(1/2)Z`, which causes no denominator issue
at 3. There is an integer `e >= 1` such that

\[
                         \epsilon=\eta^e.
\]

If `D = 2 or 3 (mod 4)`, the orders coincide and `e=1`. For
`D = 1 (mod 4)`, reduction modulo 2 gives the remaining cases. A
maximal-order unit belongs to `Z+2O_F` precisely when its image modulo 2
is the scalar unit 1. If `D = 1 (mod 8)`, the residue algebra is
`F_2 x F_2`, whose unit group is trivial. If `D = 5 (mod 8)`, it is
`F_4`, whose unit group has order 3. This also applies to the positive
norm-one subgroup, so

\[
 e=1\quad(D\not\equiv5\pmod8),\qquad
 e\in\{1,3\}\quad(D\equiv5\pmod8).                          \tag{5}
\]

The factor 3 in (5) is a real obstruction to transferring a maximal-order
depth statement unchanged. Neither the finite certificate nor the
family definition needs to determine which of the two values occurs.

## 4. Local depth consequences without evaluating a unit

Assume the mirror condition on the right of (2).

### 4.1. The unramified case `3` does not divide `D`

Modulo 3, the norm-one group is of order 2 when 3 splits and of order 4
when it is inert. Quotienting by scalar signs shows that the maximal-order
scalar rank `r_bar` is 1 in the split case and belongs to `{1,2}` in the
inert case.

Write `eta^(r_bar)=a+b sqrt(D)`. Then `3|b` in `Z_(3)` and `a` is a unit
at 3. The relation between the full unit generator `xi` and `eta` is a
power of exponent 1 or 2. All residue-group exponents in this paragraph
are prime to 3. Consequently (3), together with the elementary fact
that raising a principal unit to an exponent prime to 3 preserves the
valuation of its difference from 1, gives

\[
                 v_{\mathfrak p}(\eta^{2r_{\rm bar}}-1)=1
                 \quad\text{for each }\mathfrak p\mid3.
\]

The norm-one identity

\[
 (a+b\sqrt D)^2-1=2b\sqrt D\,(a+b\sqrt D)
\]

then implies `v_3(b)=1`: all other factors on the right are local units.
This proves `b_bar=1` for the maximal-order seed.

If `e=1`, no change is needed. If `e=3`, the scalar rank is unchanged
because `r_bar` is prime to 3. The coefficient after cubing is

\[
 (4a^2-1)b=(3+4Db^2)b.
\]

Since `v_3(b)=1` and `3` does not divide `D`, the first factor has
valuation exactly 1. Hence

\[
 r_3=r_{\rm bar}\in\{1,2\},\qquad b_3=1+v_3(e).              \tag{6}
\]

In particular, the first positive-level plateau occurs by level 2, and
already at level 1 if `D` is not 5 modulo 8.

### 4.2. The ramified case `D = 3 (mod 9)`

A norm-minus-one maximal-order unit is impossible: reducing its norm
equation modulo 3 would give a square equal to `-1` in `F_3`. Thus `xi`
in (4) may be taken to be `eta`.

For `eta=A+B sqrt(D)`, identity (4) becomes

\[
             \frac{\eta^2-1}{\sqrt D}=2B\eta.
\]

It follows that `3` does not divide `B`. Also `A^2=1 (mod 3)`. The
maximal-order scalar rank is therefore 3, and the coefficient of
`sqrt(D)` in `eta^3` is

\[
 (4A^2-1)B
 =3B\left(1+4\frac D3 B^2\right).
\]

The expression in parentheses is 2 modulo 3, because `D/3=1 (mod 3)`
and `B^2=1 (mod 3)`. Its valuation is exactly zero. Thus the cubic seed
has valuation 1. Passing through (5) gives the complete alternatives

\[
 (r_3,b_3)=
 \begin{cases}(3,1)&e=1,\\(1,1)&e=3.
 \end{cases}                                                \tag{7}
\]

The positive-level tower always plateaus at level 1. Its initial ratio
is 1 when `e=1`, and 3 when `e=3`. This is why the statement “the first
plateau is at level 1” must not be conflated with `H_(3,0)=H_(3,1)`.

### 4.3. Exact information retained by the residue cases

| Condition | Allowed integer-order rank and depth | First positive-level plateau | Certified divisor of `t_(3^v)` |
|---|---|---:|---:|
| `D = 3 (mod 9)`, `D != 5 (mod 8)` | `r_3=3`, `b_3=1` | 1 | `3^v` |
| `D = 3 (mod 9)`, `D = 5 (mod 8)` | `(r_3,b_3)=(3,1)` or `(1,1)` | 1 | `3^max(v-1,0)` |
| `3` does not divide `D`, `D != 5 (mod 8)` | `r_3 in {1,2}`, `b_3=1` | 1 | `3^max(v-1,0)` |
| `3` does not divide `D`, `D = 5 (mod 8)` | `r_3 in {1,2}`, `b_3 in {1,2}` | at most 2 | `3^max(v-2,0)` |

In the split unramified case `D=1 (mod 3)`, the listed rank is always 1.
In the first row the formula includes `v=0`, when `t_1=1`. In every row
the final column is a divisor, not merely a numerical lower bound.

## 5. The sufficient condition for factorial indices

Define

\[
 \lambda(D)=
 \begin{cases}
 0&D\equiv3\pmod9,\ D\not\equiv5\pmod8,\\
 1&D\equiv3\pmod9,\ D\equiv5\pmod8,\\
 1&3\nmid D,\ D\not\equiv5\pmod8,\\
 2&3\nmid D,\ D\equiv5\pmod8.
 \end{cases}
\]

**Mirror plateau sufficient condition.** Suppose `n >= 4`,
`D != 6 (mod 9)`, and `3` does not divide `h(Delta*(D))`. Set

\[
                 B_3=3^{\max(v-\lambda(D),0)}.
\]

Then `B_3` divides the triadic scalar order. If `B_3>K`, then
`n!+1` is not a square.

**Proof.** Equations (2)–(7) and the A6.38 order formula prove the
divisibility assertion. The exact joint order is a multiple of the
triadic order. A6.37 therefore forces `B_3 | k` and `1 <= k <= K`
for any Brown solution. These inequalities are inconsistent when
`B_3>K`. This also excludes **Pell index one** whenever the sufficient
condition succeeds. It does not merely restrict higher powers of an
otherwise permissible fundamental unit. ∎

The condition is recognized from `n` by its factorial prime valuations,
then from the resulting `D` by two residue tests and one imaginary
maximal-order class number. Primitive reduced positive definite forms
have `1 <= a <= floor(sqrt(abs(Delta*)/3))`, so the class-number part
is a finite exact computation independent of real Pell infrastructure.

### 5.1. Family-wide thresholds

The following are unconditional statements about every member satisfying
the displayed mirror condition; they do not assume there are infinitely
many such factorial members.

| Family restriction in addition to the mirror condition | All members excluded once |
|---|---:|
| `D = 3 (mod 9)`, `D != 5 (mod 8)` | `n >= 15` |
| `D = 3 (mod 9)`, any allowed class modulo 8 | `n >= 18` |
| `3` does not divide `D`, `D != 5 (mod 8)` | `n >= 18` |
| Every `D != 6 (mod 9)` | `n >= 24` |

A6.40 already proves `K<n` and `3^v>n` for `n>=15`. For the new
thresholds, any six consecutive positive integers contain two multiples
of 3, so

\[
                         v(n+6)\ge v(n)+1.
\]

For `n=18,...,23`, all six values of `v(n)` are 4, and
`3^(v-1)=27>n`. For `n=24,...,29`, the values are
`5,5,5,6,6,6`, and `3^(v-2)` is respectively
`27,27,27,81,81,81`, each greater than `n`.
Advancing by six multiplies either lower bound by at least 3, whereas
`n+6<3n` for these indices. Induction proves the two inequalities for
all `n>=18` and `n>=24`, respectively. Combining with `K<n` proves
the table. At any enumerated index, the evidence still records the
stronger, concrete comparison (1).

## 6. Sharpness checks for the local hypotheses

These are field-level counterexamples to plausible simplifications.
They are not assertions that each displayed `D` occurs as a factorial
squarefree kernel.

### 6.1. Ignoring the conductor at 2 gives a false depth-one claim

For `D=5`, the mirror discriminant is `-15`. Its two primitive reduced
positive forms are `(1,1,4)` and `(2,1,2)`, so its class number is 2.
The maximal-order norm-one generator is `(3+sqrt(5))/2`, whereas the
integer-order generator is its cube, `9+4sqrt(5)`. Thus

\[
                 r_3=2,\qquad b_3=v_3(2\cdot9\cdot4)=2.
\]

Minimality in the integer order is checked by the absence of a square
among `5y^2+1` for `y=1,2,3`, and equality `5*4^2+1=9^2`.
Consequently, a 3-free mirror class number does not force `b_3=1` in
the integer Pell order. Here `D=5` really is the factorial kernel of
`6!=5*12^2`.

The ramified version has a different effect. For `D=21`, the mirror
discriminant is `-7`, of class number 1. The maximal-order norm-one
generator `(5+sqrt(21))/2` has cube `55+12sqrt(21)`, the integer-order
fundamental unit. The latter has `r_3=1`, `b_3=1`, rather than rank 3.
Thus the loss of one power in the second row of the table is also
necessary. Minimality follows by checking `21y^2+1` for `1<=y<12`;
the first square is `21*12^2+1=55^2`.

### 6.2. The exceptional ramified residue cannot be admitted

For `D=42=6 (mod 9)`, the mirror is `Q(sqrt(-14))`, with
discriminant `-56`. Its four reduced positive forms are

\[
               (1,0,14),\ (2,0,7),\ (3,2,5),\ (3,-2,5).
\]

Thus `h(-56)=4` is prime to 3. Nevertheless the integer fundamental
unit is `13+2sqrt(42)`: `42+1` is not a square, and
`42*2^2+1=13^2`. Its triadic scalar rank and seed are

\[
 r_3=3,\qquad
 b_3=v_3\bigl(2(4\cdot13^2-1)\bigr)=v_3(1350)=3.
\]

This contradicts even a proposed universal bound `b_3<=2` based solely
on a 3-free mirror class number. The corresponding tower has equal
levels 0 and 1, grows from level 1 to 2 and from 2 to 3, and first
plateaus at positive level 3, between levels 3 and 4. The example verifies the practical importance of the
local-root-of-unity exception in (2), beyond the earlier `D=231`
depth-two counterexample.

## 7. A failed genus-class simplification on factorial kernels

One might try to replace the first real class-number equality in the
dyadic theorem with the structural assertion that the **base narrow
class group has exponent 2**, equivalently that it has one class per
genus. This assertion is insufficient, even with `D=3 (mod 8)`.

The original independent A6 plateau certificate contains:

| `n` | Squarefree `D` | Distinct prime divisors of `4D` | `h^+(4D)` | `h^+(16D)` |
|---:|---|---:|---:|---:|
| 13 | `3003=3*7*11*13` | 5 | 16 | 16 |
| 18 | `12155=5*11*13*17` | 5 | 16 | 32 |

Both radicands are 3 modulo 8, so `4D` is the fundamental
discriminant. Genus theory gives 2-rank `5-1=4` for each narrow class
group (Stevenhagen, Theorem 2.1). Since its total order is 16, each
group is exactly `(Z/2Z)^4`. Nevertheless the first dyadic ratio is
1 in the first field and 2 in the second. In particular, genus-minimal
base class number and vanishing 4-rank do not establish the needed
initial plateau. The first conductor layer contains additional
information.

For the triadic tower, odd factors of 3 in a class number are likewise
invisible to its quotient by squares. This motivates the odd-primary
mirror condition rather than an attempted inference from the ordinary
genus count alone. The negative result above is a specific verified
counterexample; it is not a claim that every possible refinement using
genus or ideal classes must fail.

## 8. Independence, limitations, and further work

The class-number certificates count reduced positive definite forms in
an imaginary maximal order. They do not enumerate a real principal
cycle, estimate a real regulator, or use a Pell unit to reconstruct
class numbers. The proof explains why this independently computed
invariant constrains the real unit, through the classical mirror
theorem. The presence of units in that theoretical explanation does
not make the numerical certificate circular.

The result is a sufficient condition. When 3 divides the mirror class
number, it makes no assertion about the actual plateau; real unit
depths can still be small. When `D=6 (mod 9)`, the stated transfer
theorem does not apply, even if the mirror class number is prime to 3.
The original tower certificates and the dyadic obstruction remain
available for such indices.

No proof currently shows that this family captures all sufficiently
large factorial indices, or infinitely many of them. A factorization-only
criterion guaranteeing the required 3-free imaginary class group for a
substantial factorial family would be a further result. One should also
separate general distribution results for quadratic fields from the
highly dependent sequence of factorial squarefree kernels; no density
transfer is asserted here.

The complete arithmetic and class-field-theoretic bridge has not been
compiled in Lean. In particular, the external mirror theorem is a cited
mathematical input, not a newly introduced axiom masquerading as a
formalized repository claim. The finite computations and any bounded
algebraic proof files have the narrower evidence scope recorded by the
integration review.

## 9. Registered claims and plain-language translations

### A6.45 Published mirror and normalized-regulator input (published)

**Plain statement:** The two conditions in §2 characterize three-rationality
of the real quadratic maximal order. Three-rationality gives the primitive
local unit behavior in equations (3) and (4).

**Proof idea:** This is the cited input of Gras, Example 1.5 and §5.1.3.
It is a published theorem applied here, not a local computation of a regulator.

### A6.46 Integer-order mirror plateau transfer (derived)

**Plain statement:** Under the mirror condition, the integer Pell order has
the four rank/depth alternatives in §4.3. The first positive-level triadic
plateau occurs by level two, with the specified conductor-two qualification.

**Proof idea:** Reduction modulo two bounds the unit index by three. The
primitive maximal-order local unit then has depth one; the explicit cubing
calculation supplies precisely the changes in rank or depth in §§3–4.

### A6.47 Mirror factorial sufficient family (derived)

**Plain statement:** For every factorial kernel satisfying the mirror
condition, the divisor in §5 gives an exclusion when it exceeds the exact cap.
All such members with `n>=24` are excluded; the refined thresholds are 15 and
18. This reaches Pell index one without computing the fundamental unit.

**Proof idea:** The divisor from A6.46 must divide the Brown Pell exponent.
The strict finite comparison contradicts its height bound. Six initial cases
and six-step factorial valuation growth prove the uniform thresholds.

### A6.52 Expanded independent finite census (computed)

The [manifest](../docs/data/A6-plateau-expansion.json) and
[independent output](../docs/data/A6-plateau-expansion-verification.json)
cover 44 imaginary fields, 42 real orders, all 47 indices from four through
fifty, 18 odd-ramified cases and the three small controls. Complete-set
enumerations agree. Their exact scope and commands are in the
[computation note](../docs/research/A6-plateau-expansion-computation.md).

### A6.54 Unchanged conductor-two transfer (refuted)

Section 6.1 gives counterexamples `D=5` and `D=21`. An index-three passage
can change the seed depth or the scalar rank, so maximal-order conclusions
cannot simply be assigned to the integer Pell order.

### A6.55 Omitting the exceptional ramified residue (refuted)

Section 6.2 gives `D=42`, mirror class number four and integer-order depth
three. Thus a three-free mirror class number alone does not force depth at
most two.

### A6.56 Genus minimality forces the initial dyadic plateau (refuted)

Section 7 gives the factorial counterexample `n=18,D=12155`. Even an
elementary abelian base narrow class group of the minimum genus size does not
force an equality at the first conductor step.
