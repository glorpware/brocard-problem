# A10 — Which shifts pass every factorial-prime test?

Assume **Dirichlet GRH** ([B3.15](B-witness-scales.md)). For every $n\ge8$
and every integer $c$ with $2\le |c|<n$, the following equivalence holds:

$$
\boxed{
\begin{gathered}
\text{For each positive }M\text{ supported on primes }\le n,\\
\text{there exists }W\in\mathbb Z\text{ with } (W^2-c)^2\equiv n!+1\pmod M
\end{gathered}
\quad\Longleftrightarrow\quad
c=u^2-1\ \text{or}\ c=u^2+1\quad (u\in\mathbb Z_{\ge1}).
}
$$

The threshold **8 is sharp**. If only primes $M\le n$ are tested, the sharp
threshold is **73** for signed shifts and **61** for positive shifts alone.
At $n=72$ the shift $c=-41$ passes every prime test through 72 but fails modulo $9$.

The sign convention is $W^2=m+c$. Negative $c$ asks for a square below a
Brown root $m$; positive $c$ asks for one above. A single integer root
would work for every modulus. The converse is not claimed: the quantified
local roots may depend on the modulus. The equivalence identifies exactly
what these tests can and cannot rule out. Neither abc nor an explicit abc
constant is used.

A10.58 reduces the infinite family to the primes through $n$ and
**one extra modulus**: 39200 for signed shifts, 288 for positive shifts.
These are the smallest fixed choices with prime support valid from $n=8$.
[Optimal tests and proof](#a1058-optimal-fixed-tests-for-signed-and-positive-shifts)
· [Reproduction and scope](../docs/research/A10-verification.md)

## Definitions

Let $F_{n,c}(W)=(W^2-c)^2-(n!+1)$. Call a shift **special** if $c=u^2\pm1$
for some positive integer $u$. In the stated range this is equivalent to
one of $c-1,c+1$ being an integer square. Call an odd prime $q$ a
**witness** if neither $c-1$ nor $c+1$ is square modulo $q$, counting zero
as a square. If $q\le n$, then $F_{n,c}$ has a root modulo $q$ exactly
when at least one of those residues is a square: reduce $n!$ to zero
and use the two signs of a square root of 1. Modulo 2 there is always a
root when $n\ge2$.

### A10.51 Explicit abelian Chebotarev under Dirichlet GRH

**Plain statement:** Assume B3.15. Let $L/\mathbb Q$ be a nontrivial finite
abelian extension, let $D_L$ be its absolute discriminant, and put
$d_L=[L:\mathbb Q]$. For every $\sigma\in\operatorname{Gal}(L/\mathbb Q)$
there is an unramified rational prime $q$ with Frobenius $\sigma$ and

$$
q\le(4\log D_L+\tfrac52d_L+5)^2. \tag{51.1}
$$

**Proof idea:** This is the abelian specialization over $\mathbb Q$ of
Bach and Sorenson, *Explicit bounds for primes in residue classes*,
*Mathematics of Computation* **65** (1996), 1717–1735, Theorem 5.1,
p. 1729 (PDF page 13),
[DOI](https://doi.org/10.1090/S0025-5718-96-00763-6).
The published theorem permits general Galois extensions and states a
degree-one prime-ideal conclusion. Over $\mathbb Q$ this is a rational
prime. Its ERH input is specified in section 2, p. 1720: the required
nontrivial zero locations for $\zeta_L$ and $\zeta_{\mathbb Q}$.
For the abelian fields used here their zeta functions factor into Dirichlet
$L$-functions, so B3.15 suffices. No nonabelian Artin hypothesis is added.

The primary paper was read directly, including the rendered theorem page,
the zeta hypotheses and the conductor–discriminant formula (2.3). The
[author-uploaded published PDF](https://www.researchgate.net/profile/Jonathan-Sorenson-2/publication/220576951_Explicit_bounds_for_primes_in_residue_classes/links/55100ea70cf2ac2905afbceb/Explicit-bounds-for-primes-in-residue-classes.pdf)
and the existing [L040 digest](../docs/reference/papers/L040-bach-1996/digest.md)
give the source. We use the uniform constants $4,5/2,5$, not an asymptotic
$o(1)$ statement or an optimized table entry.

### A10.52 A signed prime bound independent of the factorial

**Plain statement:** Assume B3.15. Every nonspecial integer $c$ with
$|c|\ge2$ has an odd witness satisfying

$$
q<(32\log(|c|+1)+84)^2.
$$

Consequently if $n!+1=m^2$ and $W^2=m+c$ for such a shift, then
$\sqrt n<32\log(|c|+1)+84$. This includes both signs; the restriction on
positive shifts is essential.

**Proof idea:** Set $a=c-1$, $b=c+1$, $R=\operatorname{rad} _ {\rm odd}(ab)$,
and take

$$
K=\mathbb Q(\sqrt a,\sqrt b),\qquad L=K(\sqrt{2R}).
$$

Here $ab=c^2-1>0$. Both $a,b$ are nonsquares in $\mathbb Q$, because
an integer square in $\mathbb Q$ is an integer square in $\mathbb Z$.
Their product lies strictly between $(|c|-1)^2$ and $|c|^2$, so the
two squareclasses are independent. The automorphism of $K$ negating both
generators exists for either sign of $c$. For positive $c$ it is **not**
complex conjugation. Lift this automorphism to $L$ by surjectivity of
restriction. The degree of $L$ is 4 or 8.

The auxiliary quadratic field has discriminant $8R$. Thus every prime
dividing $2ab$ ramifies in $L$, even a divisor lost when removing a square
factor. This precaution matters: for $c=-62$, reducing $-63$ to $-7$
would turn a zero symbol at 3 into a negative one. The other radicand
$-61$ is also a nonsquare modulo 3, so using primitive characters alone
would incorrectly count 3 as a witness.

Let $h=[L:\mathbb Q]$. The conductor–discriminant formula in the source
of A10.51 expresses $D_L$ as the product of the absolute discriminants
of the $h-1$ quadratic subfields. Each odd prime $\ell\mid R$ occurs in
exactly $h/2$ factors: valuation parity at $\ell$ is a nonzero linear
functional on the squareclass span, since it is odd on $2R$. Odd
primes outside $R$ do not occur. Each quadratic discriminant contributes
at most three powers of 2. Consequently

$$
D_L\le 2^{3(h-1)} R^{h/2}\le 2^{21}R^4<2^{21}(|c|+1)^8.
$$

A10.51 gives an unramified prime $q$ in the prescribed class. It is
coprime to $2ab$, so the two negative characters are the symbols of the
**original** $a,b$. Using $\log 2<0.7$ we obtain

$$
\sqrt q\le4\log D_L+5h/2+5
 <32\log(|c|+1)+84\log 2+25<32\log(|c|+1)+84.
$$

Any integer root forces $q>n$ by the prime test. This proves the
assertion for both signs, with no restriction on $n$ in the bound.

### A10.53 A scalar cutoff for the degree-eight bound

**Plain statement:** For every real $x\ge262144=2^{18}$,

$$
(32\log x+84)^2<x. \tag{53.1}
$$

**Proof idea:** Let $y=\sqrt x\ge512$. Applying
$\log u\le u-1$ to $u=y/512$ yields

$$
32\log x+84\le y/8+20+576\log2<y/8+420<y,
$$

using $\log2<25/36$. The left side is positive, so squaring proves
(53.1).

**Lean:** `Brocard.Chebotarev.quadratic_gap_cutoff` in
[QuadraticGapCutoff.lean](../lean/Brocard/Arithmetic/QuadraticGapCutoff.lean).
This scalar statement is independent of GRH and of number fields. It passed
the pinned project build and axiom audit.

### A10.54 Two finite signed scans and eight prime-power corrections

**Plain statement:** In $2\le |c|\le262143$, 1,022 of the 524,284 shifts
are special. Each of the other 523,262 has an odd witness at most 263.
Exactly eight have least witness above $N(c)=\max(32,|c|+1)$, and each
of those fails modulo the prime power in the table below at every
$n\ge N(c)$. For $8\le n\le31$, every nonspecial shift in the window
fails at some prime power supported on primes at most $n$.

**Proof idea:** Two integer algorithms compare the complete signed lists.
The first tests the two possible integer squares by integer square root,
generates primes by trial division and applies Euler's criterion.
The second generates all special shifts from their square neighbours,
sieves primes and enumerates the permitted classes $W^2\pm1$ directly.
They agree on every shift, including the least witness when it exists.
Searching through 512 suffices because every nonspecial row is witnessed
by 263. The cap is checked by the output, not presumed from a density model.

| Shifts | Special | Witnessed | Largest least witness | Where attained |
| --- | ---: | ---: | ---: | ---: |
| $-262143\le c\le-2$ | 0 | 262142 | 199 | $-158253$ |
| $2\le c\le262143$ | 1022 | 261120 | 263 | $112412$ |

For each exceptional row below, $M$ divides $N(c)!$ and enumeration
of all $W\bmod M$ gives no solution of $(W^2-c)^2\equiv1\bmod M$.
Since $M\mid n!$ for every $n\ge N(c)$, this is a uniform obstruction.

| $c$ | $N(c)$ | Least prime witness | Failing $M$ |
| ---: | ---: | ---: | ---: |
| $-41$ | 42 | 73 | 9 |
| $-36$ | 37 | 61 | 16 |
| $-22$ | 32 | 43 | 49 |
| $-14$ | 32 | 37 | 9 |
| $-12$ | 32 | 41 | 16 |
| 27 | 32 | 41 | 32 |
| 34 | 35 | 47 | 9 |
| 36 | 37 | 61 | 16 |

For $8\le n\le31$ there are 840 signed pairs in the window; 158 are
special. Each of the other 682 has a failing prime power by direct
comparison with the **actual** $n!+1$. Here the modulus need not divide
$n!$. For example, $c=-6$ fails modulo 25 at $n=8,9$, even though
$25\nmid n!$ at these indices. Substituting 1 for $n!+1$ in every such
test would be incorrect.

Reproduce the finite evidence with Python's standard library:

~~~bash
python3 scripts/arithmetic/a10_signed_windows.py --output docs/data/A10-signed-windows.json
~~~

[Program](../scripts/arithmetic/a10_signed_windows.py) ·
[Certificate and extrema](../docs/data/A10-signed-windows.json) ·
[Separate residue-sieve review](../docs/reviews/A10-chebotarev-fresh-referee.md)

SHA-256 of the 524,284 sorted signed rows, including the special markers:
`f4639dfad93cfea82546a7ff4ecfe7f0bd6689e29bb595aa16d9fce7dae0e217`.
The signed computation is unconditional and does not establish the tail.

### A10.55 Special shifts lift throughout the window

**Plain statement:** Unconditionally, if $n\ge8$, $2\le |c|<n$ and
$c=u^2\pm1$ for a positive integer $u$, then $F_{n,c}$ has a root modulo
every positive integer supported on primes at most $n$.

**Proof idea:** We have $u^2\le n$. For each prime $q\le n$ we prove
$(4u)^2q\mid n!$ by exhibiting distinct factors in the factorial.

- For $u=1$, the entries $4,8$ give $32=16\cdot2$. Append the
  separate entry $q$ when $q$ is odd.
- For $u=3$, $n\ge9$. The entries $4,8,9$ give $288=144\cdot2$.
  Any odd prime $q$ is distinct from these three entries.
- For $u=2$ or $u\ge4$, we have $4u\le n$ by $n\ge8$ or $4u\le u^2$,
  respectively. The entries $2,2u,4u$ are distinct, and their product
  is $16u^2$. An odd $q$ is a separate entry. If $q=2$, one of 4
  and 6 is unused, supplying the extra factor of 2.

Now $(u^2-c)^2=1$. Apply the general lemma
[`Brocard.RootShift.simple_branch_lifts`](../lean/Brocard/Arithmetic/SimpleBranchLifts.lean)
from A10.2 with $F=n!$ and base $q$. It produces a root modulo $q^k$
for every $k$. Combine these roots by the Chinese remainder theorem
for the prime powers of each $M$; $M=1$ is automatic. The older wrapper
assuming $12u\le n$ would not alone cover this whole window. The
factorial budget proved here is the additional written step.

### A10.56 Sharp local classification for signed shifts

**Plain statement:** Assume B3.15. For every $n\ge8$ and integer $c$
with $2\le |c|<n$, the quartic $F_{n,c}$ has a root modulo every
positive integer supported on primes at most $n$ if and only if $c$ is
special. If one tests just the primes at most $n$, the same equivalence
holds for every $n\ge73$. Neither starting threshold can be lowered.

**Proof idea:** A10.55 gives sufficiency without GRH. For nonspecial $c$
and $n\ge262144$, the bound of A10.52, $|c|+1\le n$, and
A10.53 give

$$
q<(32\log(|c|+1)+84)^2\le(32\log n+84)^2<n.
$$

Thus a prime alone excludes the shift. For $32\le n<262144$, A10.54
gives a prime at most $N(c)\le n$ except at the eight displayed rows.
Those rows fail at a prime power, and for $n\ge73$ every one also has
a prime witness at most $n$. The direct check in A10.54 covers
$8\le n\le31$.

**Sharpness.** At $n=7$ the shift $c=3=2^2-1$ is special, but
$7!+1=5041\equiv17\bmod32$. The image of $(W^2-3)^2\bmod32$ is
$\lbrace1,4,9\rbrace$. This refutes the equivalence at 7 for the full family of
moduli. At $n=72$ the shift $c=-41$ is nonspecial, but its least prime
witness is 73. It passes all prime tests through 72, including 2, while
the modulus 9 excludes it. These are local statements; no Brown solution
at 72 is required.

**Positive shifts only.** A10.54 lists just three positive exceptions
at $N(c)$, with least witnesses 41, 47 and 61. Thus the prime threshold
for positive shifts is 61 by the same tail argument. It is sharp:
at $n=60,c=36$, every prime through 60 passes, but the quartic image
modulo 16 is $\lbrace0,9\rbrace$ and $60!+1\equiv1\pmod{16}$. The example
at $n=7$ above already uses a positive shift, so 8 is still sharp for
all supported moduli.

**Consequence for an integer solution.** Assuming B3.15, if $n\ge8$ and
$n!+1=m^2$, then any integer square $W^2$ with
$2\le|W^2-m|<n$ must lie **above** $m$ at a distance $u^2\pm1$.
Conversely a special shift passes the indicated local tests, which
does not imply the existence of an integer square at that distance.
No assertion is made about distances 0 or 1. This both extends the
lower-window argument and specifies the surviving upper shifts.

**What remains open.** A local strategy using only these moduli cannot
eliminate the special positive shifts: A10.55 constructs residues at all
of them. For the other shifts, removing the GRH hypothesis would require
uniform control of the least witness for a varying family of fields or
a different obstruction. The classification does not decide whether an
additional solution of Brocard's equation exists.

### A10.57 Finite comparison of the extra tests

**Plain statement:** For $8\le n\le72$ and $2\le|c|<n$, exactly 305
nonspecial pairs pass every prime test through $n$: 97 positive and
208 negative. Each fails at least one of $25,32,49$. On the positive
side alone, **each** of the three lists

$$
\lbrace9,32\rbrace,\qquad\lbrace25,32\rbrace,\qquad\lbrace9,16,25,49\rbrace
$$

excludes all 97. These are finite, unconditional facts.

**Proof idea:** Filter the entire triangle by the square-neighbour
condition and the prime tests. For each remaining pair, compare the
actual target $n!+1$ to the quartic values for every residue at each
extra modulus. Independently compute the permitted shifts by subtracting
the square roots of the target from the possible squares. Compare the
pairs and their outcomes, not just their counts. For example, the
factorial is not zero modulo 25 at $n=8$.

[Program](../scripts/arithmetic/a10_power_basis.py) ·
[Results](../docs/data/A10-power-basis.json) ·
[Independent check](../docs/reviews/A10-power-basis-review.md)

### A10.58 Optimal fixed tests for signed and positive shifts

**Plain statement:** Assume B3.15. Always test all primes through $n$.
For one **fixed** positive integer $M$ supported on primes at most 8,
also test the congruence modulo $M$. Say that $M$ suffices if, for every
$n\ge8$ in the chosen window, passing all these tests is equivalent to
being a special shift. Then

| Window | Exact condition on $M$ | Smallest $M$ |
| --- | --- | ---: |
| $2\le\lvert c\rvert<n$ | $39200\mid M$ | $39200=32\cdot25\cdot49$ |
| $2\le c<n$ | $288\mid M$ or $800\mid M$ or $176400\mid M$ | $288=32\cdot9$ |

The support restriction is exactly what makes a fixed $M$ admissible
even at $n=8$. Alternatively, add individual prime powers, testing each
when its prime is at most $n$. The minimum number is **three** for both
signs and **two** for positive shifts. All minimum lists are obtained
by independently raising the exponents of $\lbrace32,25,49\rbrace$ in the signed
case and of $\lbrace32,9\rbrace$ or $\lbrace32,25\rbrace$ in the positive case, including
the original lists. This cardinality assertion allows arbitrary prime
bases. The least possible largest extra power is 49 or 32, respectively.

**Proof idea:** By the Chinese remainder theorem, testing a fixed
modulus amounts to testing its maximal prime-power factors. A root
at a higher power reduces to one at every lower power. The sufficient
lists now follow from A10.57 up to 72, from A10.56 for larger $n$,
and from A10.55 for special shifts. Here $800=32\cdot25$ and
$176400=16\cdot9\cdot25\cdot49$. Only the unbounded prime argument uses
GRH. The lower bounds on the tests are unconditional.

**Why other prime powers cannot substitute.** Every control below
is nonspecial and passes all primes through its $n$. At an odd prime
$q\le n$, any nonzero square among $c-1,c+1$ gives a root $W$ with
$4W(W^2-c)$ invertible modulo $q$. It lifts to every power by correcting
one digit at a time. Thus only divisors of $(c-1)(c+1)$ need further
inspection at odd primes. At 2, $n!+1\equiv1\pmod{32}$ for $n\ge8$.
It has 2-adic roots $m\equiv\pm1\pmod8$: start at either sign of 1
modulo 32, and at step $k\ge5$ add $2^{k-1}$ if needed to correct
the next bit of the square. If $m+c\equiv1\pmod8$ the same argument
starting at $k=3$ makes $m+c$ a 2-adic square.

| $(n,c)$ | Only possible obstructing bases | Necessary power or role |
| --- | --- | --- |
| $(8,-7)$ | 2 | first fails at 32 |
| $(8,-6)$ | 5 | first fails at 25 |
| $(23,-22)$ | 7 | first fails at 49 |
| $(17,16)$ | 3, 5 | forces at least one of 9, 25 |
| $(28,27)$ | 2, 7, 13 | passes 16, fails 32 |
| $(8,7)$ | 2, 3 | passes 16 |
| $(10,9)$ | 2, 5 | passes 16 |
| $(13,12)$ | 2, 11, 13 | passes 8, fails 16 |

The lists are upper bounds on the possible bases. For the first three
rows, the odd divisors discarded by the simple-root test have the
following other branches: $-8$ modulo 3, $-5$ modulo 7, and $-23$
modulo 3 together with $-21$ modulo 23. Each is a nonzero square.
In the fourth row use $15\equiv7^2\pmod{17}$. For $c=-6,-22$ take
$m\equiv-1\pmod8$; for $c=16$ take $m\equiv1\pmod8$. This justifies
all exclusions of base 2. The indicated small powers are checked by
residue enumeration in the [independent review](../docs/reviews/A10-power-basis-review.md).

The first three rows force the signed list component by component.
For positives, $(17,16)$ and $(28,27)$ have disjoint possible bases,
so at least two powers are necessary. In a two-power list omitting 2,
$(8,7)$ and $(10,9)$ force 3 and 5, which cannot handle $(28,27)$.
Thus 2 is required, paired with 3 or 5 by $(17,16)$; then $(28,27)$
forces the 2-part to be at least 32. Also $(28,27)$ passes every prime
power below 32: it passes 16, and $7^2,13^2>32$. This proves the
maximum-size lower bound even for longer lists.

For a fixed $M$ in the positive case, if $32\mid M$, the control
$(17,16)$ forces $9\mid M$ or $25\mid M$. Otherwise $(8,7)$ and
$(10,9)$ force 9 and 25; $(28,27)$ forces 49 since 13 is unavailable.
Finally $(13,12)$ forces 16 since neither 11 nor 13 is available.
This proves the third alternative and exhausts the cases.

### A10.59 Divisibility for the lifting argument

**Plain statement:** If $n\ge8$, $u\ge1$, $u^2\le n$ and $q\le n$
is prime, then $(4u)^2q\mid n!$.

**Proof idea:** A10.55 gives a proof using distinct entries. The
[Lean proof](../lean/Brocard/Arithmetic/SignedShiftBudget.lean)
uses binomial coefficients instead. For $1\le u\le4$ check that
$(4u)^2\cdot6$ divides $\max(8,u^2)!$. For $u\ge5$ use $16\mid6!$,
$u\mid u!$ and repeated $a!b!\mid(a+b)!$ to obtain
$(4u)^2u!\mid(6+3u)!\mid n!$. The extra factor 6 or $u!$ contains
every prime divisor of $4u$; other $q$ divide $n!$ separately and
are coprime to $(4u)^2$.

**Lean:** The declaration
`Brocard.RootShift.signed_shift_budget` proves this divisibility
only. It passed the pinned project build and axiom audit. The earlier
[targeted audit](../docs/research/A10-verification.md) records its individual axioms.
