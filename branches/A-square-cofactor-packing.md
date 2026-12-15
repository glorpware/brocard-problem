# Square-cofactor packing and the abc index bound

Research branch `research/A9-square-cofactor-packing`, started from
`0beec2ff74de5e0f64bf13c4c7ae82ad1dd7e87d` on 2026-12-09. The topic is the
number and structure of **all** positive representations

$$
n!=s^2(x^2-1),\qquad s\ge1,\quad x\ge2.
$$

This extends the original equation, which is the case $s=1$. The conditional
result below assumes the ordinary integer abc conjecture as defined by
`Brocard.AbcBound`. Its cutoff is uniform in $s,x$, but no numerical cutoff
or numerical abc constant is asserted. The unconditional counting result and
finite computations do not assume abc. No novelty claim is made.

## Definitions

Write $F=n!=D Y^2$, with $D$ squarefree and $Y>0$, and put
$R=\operatorname{rad}(n!)=\prod_{p\le n}p$. For $n\ge2$, a prime in
the upper half of the factorial has exponent one, so $D>1$. At $n=2,3$
one can use $p=2$; for larger $n$, Bertrand's postulate supplies the
prime. We use the fundamental **integer-coordinate, norm-one** Pell unit

$$
\alpha=x_1+y_1\sqrt D>1,\qquad
 \alpha^k=x_k+y_k\sqrt D\quad(k\ge1).
$$

The positive cofactor representations correspond to
$S(F)=\lbrace k\ge1:y_k\mid Y\rbrace$; write $M(n)=|S(n!)|$.
The condition is divisibility, not merely $y_k\le Y$.

The four registered Lean declarations for A9.13–A9.15 and A9.19 passed the
pinned project build and axiom audit.

### A9.13 Exact squarefree normalization

**Plain statement:** If $n!=D Y^2$, $D\ne0$ is squarefree,
$Y>0,s>0,x\ge2$, then

$$
n!=s^2(x^2-1)
 \quad\Longleftrightarrow\quad
 \exists y\in\mathbb Z_{>0}:
 x^2-Dy^2=1,\quad Y=sy.
$$

The displayed $x$ is the same integer on both sides. Equivalently, positive
Pell points with $y\mid Y$ give the cofactor $s=Y/y$.

**Proof idea:** From $s^2\mid DY^2$, prime valuations give
$2v_p(s)\le1+2v_p(Y)$, hence $v_p(s)\le v_p(Y)$.
Thus $s\mid Y$, and cancellation gives the Pell equation. The converse is
substitution. If $D=1$, the same equivalence holds, but there is no positive
Pell point with $x\ge2$.

**Lean:** `Brocard.Packing.factorial_cofactor_pell_iff` in
`Brocard/Arithmetic/SquareCofactorPell.lean`. The statement retains all
nonzero, squarefree and positivity hypotheses.

### A9.14 Divisors of an arbitrary Brown Pell index

**Plain statement:** Suppose the square part $Y$ is itself the Pell
coordinate $y_K$. Every cofactor representation is uniquely associated
with a positive divisor $j\mid K$, with

$$
x=x_j,\qquad Y=s y_j.
$$

Conversely each positive divisor supplies one representation. Therefore the
number of representations is $\tau(K)$. This applies at every Brown point
and places no restriction $K\in\lbrace1,2\rbrace$ on the original index.

**Proof idea:** Positive Pell points are unique positive powers of the
fundamental unit, and A9.9 gives $y_j\mid y_K\iff j\mid K$.
A9.13 supplies the normalization. Strict growth of $y_j$ gives uniqueness;
conversely $s=y_K/y_j$ is a positive integer. The divisor-count equality is
a written corollary of the classification, rather than a separately stated
Lean cardinality theorem.

**Lean:** `Brocard.Packing.factorial_cofactor_divisor_iff`, with
`pell_cofactor_divisor_iff`, in
`Brocard/Arithmetic/SquareCofactorDivisors.lean`. The main declaration gives
an equivalence with a unique positive divisor and exact coordinate equations.

**Limitation:** For a general square part, $S(F)$ need not consist of the
divisors of one index. With $D=2,Y=420$, its indices are $1,2,3$:
$y_1=2,y_2=12,y_3=70$, while $y_6=13860\nmid420$.

### A9.15 Exact structure under a cap of two

**Plain statement:** If every positive admissible index satisfies $k\le2$,
then the admissible set is exactly one of
$\varnothing,\lbrace1\rbrace,\lbrace1,2\rbrace$. In particular $\lbrace2\rbrace$ cannot occur.

**Proof idea:** Coordinates at a multiple index are divisible by the
coordinate at the original index. Thus $y_2\mid Y$ implies $y_1\mid Y$.
The cap leaves no other positive indices. When both representations occur,

$$
x_2=2x_1^2-1,\qquad s_1=2x_1s_2,
 \qquad s_1x_1=s_2x_2+s_2.
$$

The last identities follow from squaring the Pell unit. They do not assert
existence at any particular large index.

**Lean:** `Brocard.Packing.pell_cofactor_index_trichotomy` in
`Brocard/Arithmetic/SquareCofactorTrichotomy.lean`. The index cap is the
explicit hypothesis `hcap`; the declaration does not silently assume abc.

### A9.16 Ordinary abc gives at most two representations eventually

**Plain statement:** Assuming `Brocard.AbcBound`, there exists an integer
$N$ such that, for every $n\ge N$ and every positive representation
$n!=s^2(x^2-1)$, the integer-coordinate Pell index is at most two.
Consequently $M(n)\le2$ for every $n\ge N$.

More precisely, fix an abc constant $K_\varepsilon>0$ for a fixed
$\varepsilon>0$. Uniformly for all $n\ge2$ and all representations,

$$
x+1<2K_\varepsilon R^{1+\varepsilon},\qquad
 s>\frac{\sqrt{n!}}{2K_\varepsilon R^{1+\varepsilon}}. \tag{1}
$$

For every $\eta>0$, the second inequality implies, uniformly over the
representations and for sufficiently large $n$,
$s>(n!)^{1/2-\eta}$. In particular each fixed positive cofactor occurs at
only finitely many factorial indices under abc.

For the fixed choice $\varepsilon=1/100$, choose any positive integer
$B\ge K_{1/100}$. The **pointwise sufficient condition**

$$
\boxed{2^{100}D^{150}\ \ge\ B^{100}R^{101}} \tag{2}
$$

already excludes every index at least three at that particular $n$.
Ordinary abc supplies no numerical value of $B$.

**Proof idea:** The argument has three separate inputs.

1. **Normalize the abc triple.** If $x$ is even, use
   $(x-1,2,x+1)$. These are positive and pairwise coprime. Every prime in
   their product divides $n!$: the primes from $x^2-1$ do, and
   $2\mid n!$ because $n\ge2$. Their radical therefore divides $R$.
   If $x$ is odd, use
   $((x-1)/2,1,(x+1)/2)$; the same radical containment holds. These two
   cases give the first inequality in (1), with one constant independent of
   $n,s,x$. The second follows from
   $\sqrt{n!}=s\sqrt{x^2-1}<sx<s(x+1)$.

2. **Use Pell growth.** Since $y_1\ge1$ and
   $x_1>y_1\sqrt D$, one has $\alpha>2\sqrt D$. For $k\ge3$,

   $$x_k=\frac{\alpha^k+\alpha^{-k}}2> \frac{\alpha^3}2>4D^{3/2}. \tag{3}$$

   Taking positive hundredth roots in (2) gives
   $2D^{3/2}\ge BR^{101/100}$. Equations (1) and (3) contradict each
   other. Equality in (2) is covered because the other inequalities are
   strict. A9.19 checks the resulting integer-power contradiction.

3. **Show the condition eventually holds.** Only sixteen fixed prime bands
   are needed. For $n>1024$, every prime in
   $(n/(2j),n/(2j-1)]$, $1\le j\le16$, exceeds $\sqrt n$ and
   has odd factorial valuation $2j-1$. Hence

   $$\log D\ge\sum_{j=1}^{16} [\theta(n/(2j-1))-\theta(n/(2j))]=c n+o(n),$$

   where the prime number theorem is applied to sixteen fixed dilations and

   $$c=H_{32}-H_{16}=\frac{13981692518567}{20629078984800},\qquad \frac32c-\frac{101}{100} =\frac{18289200427}{2750543864640}>0. \tag{4}$$

   Also $\log R=\theta(n)=n+o(n)$. Thus
   $(3/2)\log D-(101/100)\log R\to+\infty$, eventually exceeding
   $\log B-\log2$, which is (2). This uses no error term from the older
   heuristic A5.1 and no uniform prime-number theorem for a growing number
   of bands. A9.13 and A9.15 now give the count.

For the last assertion about $s$, use
$\log(n!)\sim n\log n$ and $\log R\sim n$ in (1).

**Verification scope:** This complete theorem is a reviewed written
derivation. A9.13–A9.15 check algebraic and index-structure components;
A9.19 checks the scalar margin and integer contradiction. The abc
normalization and PNT assembly are not an end-to-end Lean theorem. No
numerical cutoff, eventual absence of representations, or exact Brown
classification follows from this argument.

### A9.17 An unconditional LCM packing inequality

**Plain statement:** For the positive Pell sequence of a nonsquare $D>1$, define

$$
C_k=\prod_{d\mid k}y_d^{\mu(k/d)}.
$$

These are positive integers. For every finite nonempty divisor-closed set
$S\subset\mathbb Z_{>0}$,

$$
\operatorname{lcm} _ {k\in S}y_k=\prod_{k\in S}C_k. \tag{5}
$$

In particular, for $S=S(F)$ and $M=|S|\ge1$,

$$
\sum_{\substack{k\in S\cr k>1}}\varphi(k)
 \le\frac{\log(Y/y_1)+(M-1)/(4Dy_1^2)}{\log\alpha}. \tag{6}
$$

This is an unconditional finite inequality; it does not assume that
$Y$ itself is a Pell coordinate.

**Proof idea:** First, the Pell addition formula and
$\gcd(x_k,y_k)=1$ imply
$\gcd(y_{a+b},y_b)=\gcd(y_a,y_b)$. The Euclidean algorithm on the indices
gives the strong divisibility identity
$\gcd(y_a,y_b)=y_{\gcd(a,b)}$.

Fix a prime $p$. For each positive exponent $e\ge1$ occurring in some coordinate,
let $r_e$ be the least positive index for which $p^e\mid y_{r_e}$.
The gcd identity and minimality show
$p^e\mid y_k\iff r_e\mid k$. Also $r_e\mid r_{e+1}$ whenever both
are defined. Taking valuations and applying Möbius inversion gives

$$
v_p(C_k)=\operatorname{card}\lbrace e:r_e=k\rbrace\ge0.
$$

For a divisor-closed $S$, the exponents with $r_e\in S$ form an initial
segment, of length $\max_{k\in S}v_p(y_k)$. This proves (5) prime by
prime. It is a finite divisor-closed version of Nowicki's LCM
characterization, with the needed extension proved here.

For $k>1$, the Binet formula and $\sum_{d\mid k}\mu(k/d)=0$ give

$$
\log C_k=\varphi(k)\log\alpha+
     \sum_{d\mid k}\mu(k/d)\log(1-\alpha^{-2d}).
$$

If $q=\alpha^{-2}$, then
$-\log(1-q^d)\le q^d/(1-q)$. Summing over all $d\ge1$ bounds the
absolute error by

$$
\frac{q}{(1-q)^2}
 =\frac1{(\alpha-\alpha^{-1})^2}
 =\frac1{4Dy_1^2}\le\frac1{12}. \tag{7}
$$

The term $C_1=y_1$ is exceptional and must be kept separately.
Since $1\in S(F)$ whenever the set is nonempty, and the LCM divides
$Y$, summing the lower logarithmic bounds proves (6).

The independent growth inequality
$y_k\ge y_1\alpha^{k-1}$ gives
$\max S(F)\le1+\log(Y/y_1)/\log\alpha$. This controls the number of
error terms uniformly. Alternatively, because $\varphi(k)\ge1$, (6)
immediately implies

$$
\sum_{k\in S(F)}\varphi(k)
 \le1+\frac{\log(Y/y_1)}{\log\alpha-1/(4Dy_1^2)}.
$$

The denominator is positive. This last form has no unknown multiplicity on
its right-hand side.

## Unconditional asymptotic count: the completed A9.12 argument

First establish the needed factorial-kernel estimate independently. For a
fixed positive integer $J$, set

$$
T_J(n)=\sum_{j=1}^{J}
 [\theta(n/(2j-1))-\theta(n/(2j))].
$$

For $n>(2J+1)^2$, the primes in these bands have exact odd factorial
valuation. Every other odd-valuation prime is at most $n/(2J+1)$. Thus

$$
T_J(n)\le\log D_n\le T_J(n)+\theta(n/(2J+1)). \tag{8}
$$

Apply the PNT with $J$ fixed and then let $J\to\infty$. The lower
limit is the alternating harmonic series $\log2$, and the difference
between upper and lower limits is at most $1/(2J+1)$. Hence

$$
\log D_n\sim n\log2. \tag{9}
$$

No quantitative error of order $\sqrt n$, or any other unproved error
estimate, is used. Since
$\log Y=(\log(n!)-\log D_n)/2$ and
$\log\alpha>\log2+\tfrac12\log D_n$, (6) gives

$$
\sum_{k\in S(n!)}\varphi(k)
 \le\left(\frac1{\log2}+o(1)\right)\log n. \tag{10}
$$

Let $A=\zeta(2)\zeta(3)/\zeta(6)$. Bateman's equation (1.1) states
$\operatorname{card}\lbrace k\ge1:\varphi(k)\le t\rbrace\sim At$. Sorting all totient values,
with repetitions, therefore shows that any set of $M$ distinct indices
has totient sum at least $(1/(2A)-o(1))M^2$. Explicitly, for each
$\delta>0$, all but finitely many sorted values are at least
$i/(A+\delta)$; summing and letting $\delta$ decrease proves the
claim. If $M$ stays bounded, the required conclusion is immediate.

Combining with (10) proves the unconditional statement

$$
\boxed{\limsup_{n\to\infty}\frac{M(n)}{\sqrt{\log n}}
 \le\sqrt{\frac{2\zeta(2)\zeta(3)}{\zeta(6)\log2}}
 =2.3681287722\ldots.} \tag{11}
$$

This is a quantitative completion of A9.12's previous heuristic order of
growth. It is independent of the abc-dependent eventual bound of two, and
of the finite computation below. In particular an asymptotic bound alone
cannot justify an asserted finite bound through 5000.

### A9.18 Reproducible finite enumeration

**Plain statement:** Two exact algorithms agree at every index
$4\le n\le5000$. There are 16 representations on 14 indices; the
maximum multiplicity is two, at $n=7,10$, and the last representation
occurs at $n=27$. There are no representations for $28\le n\le5000$. This also restores the previously unreproducible A9.8
enumeration through 35. A third method agrees through 50.

| $n$ | $s$ | $x$ |
| ---: | ---: | ---: |
| 4 | 1 | 5 |
| 5 | 1 | 11 |
| 6 | 3 | 9 |
| 7 | 1 | 71 |
| 7 | 12 | 6 |
| 10 | 15 | 127 |
| 10 | 240 | 8 |
| 11 | 18 | 351 |
| 12 | 288 | 76 |
| 13 | 288 | 274 |
| 14 | 420 | 703 |
| 17 | 10080 | 1871 |
| 18 | 181440 | 441 |
| 22 | 3991680 | 8399 |
| 26 | 31135104000 | 645 |
| 27 | 2668723200 | 39101 |

**Proof idea / completeness of the algorithms:**

- Method A updates the squarefree decomposition by trial factoring each
  successive index. It computes the continued fraction of $\sqrt D$,
  finds the fundamental Pell point if its denominator is at most $Y$,
  and generates every positive unit power up to that bound. It tests
  $y_k\mid Y$ at each point. Once the convergent denominator exceeds
  $Y$, no later point can contribute.
- Method B independently uses Legendre's factorial-valuation formula. Put
  $Q=8Y^2$ and $r=\lfloor\sqrt{D Q^2}\rfloor/Q$. It computes the
  finite rational continued fraction of $r$ by the Euclidean algorithm
  and checks norms directly. Every positive Pell point with $y\le Y$
  obeys

  $$|x/y-r|<\frac{1/(2\sqrt2)+1/8}{y^2}<\frac1{2y^2}.$$

  Also $\gcd(x,y)=1$, so Legendre's convergent criterion guarantees
  that $x/y$ occurs among those rational convergents. This method neither
  searches for a fundamental unit nor generates unit powers.
- The third method enumerates all square divisors $s^2\mid n!$ and
  tests $n!/s^2+1$ with an integer square root. It does not use Pell
  theory, but becomes expensive and is used only through 50.

The two full-range algorithms use distinct arithmetic and decomposition
procedures, while sharing the classical continued-fraction completeness
theorem. The separate square-divisor prefix checks that shared theory
against an independent enumeration. All arithmetic is integral; no
floating-point test decides a solution. The six scientific regression
tests include exhaustive nonsquare $D<90,Y<60$, the known representations,
endpoint cases, missing intermediate indices, and the nonprincipal set
$\lbrace1,2,3\rbrace$.

The script is `scripts/arithmetic/square_cofactor_scan.py`; committed JSON
and reproduction commands are in `docs/evidence/A9-square-cofactor/`.
The computation establishes only its stated finite range.

The completeness theorem is available directly in the pinned Mathlib
revision `f897ebcf72cd16f89ab4577d0c826cd14afaafc7`:
`Real.exists_rat_eq_convergent` in
`Mathlib/NumberTheory/DiophantineApproximation/Basic.lean` and
`Real.exists_convs_eq_rat` in
`Mathlib/NumberTheory/DiophantineApproximation/ContinuedFractions.lean`.
They allow any real input, including the rational bracket. The power
parametrization is `Pell.IsFundamental.eq_pow_of_nonneg`. These source
statements were inspected; the Python algorithms themselves are not
kernel-certified implementations of those theorems.

### A9.19 Exact scalar certificates for the conditional argument

**Plain statement:** The rational margin (4) is positive with exactly the
displayed value. For natural numbers $D,R,B,x$, the three inequalities

$$
16D^3<x^2,\qquad
 (x+1)^{100}<(2B)^{100}R^{101},\qquad
 B^{100}R^{101}\le2^{100}D^{150}
$$

cannot hold simultaneously.

**Proof idea:** Raise the first inequality to the fiftieth power to obtain
$2^{200}D^{150}<x^{100}$. The other two bound
$(x+1)^{100}\le2^{200}D^{150}$, contradicting monotonicity. The rational
band sum is evaluated exactly. The abc inequality and the derivation of
Pell growth remain explicit upstream inputs.

**Lean:** [`Brocard.Packing.square_cofactor_certificates`](../lean/Brocard/Arithmetic/SquareCofactorAbcCertificate.lean)
combines the exact sixteen-band computation with the integer contradiction. All
height and growth hypotheses remain explicit.

## Sources read and remaining questions

- Paul T. Bateman, *The distribution of values of the Euler function*,
  Acta Arithmetica 21 (1972), 329–345, §1, equation (1.1); (1.4) gives a
  stronger error term, not needed here.
  [Original article](https://matwbn.icm.edu.pl/ksiazki/aa/aa21/aa2115.pdf).
- Andrzej Nowicki, *Strong divisibility and lcm-sequences*,
  arXiv:1310.2416v1, Theorem 2.1, pp. 4–5; later American Mathematical
  Monthly 122 (2015), 958–966. The arbitrary finite divisor-closed variant
  used here is proved in A9.17.
  [Author's preprint](https://arxiv.org/pdf/1310.2416).
- Atle Selberg, *An Elementary Proof of the Prime-Number Theorem*,
  Annals of Mathematics 50 (1949), 305–313, equation (1.1), p. 305.
  [Original article scan](https://www.math.lsu.edu/~mahlburg/teaching/handouts/2014-7230/Selberg-ElemPNT1949.pdf).
- Mathlib's pinned Pell theory supplies existence and the fundamental-unit
  power parametrization; A9.9 supplies coordinate/index divisibility.
  [Pell API](https://leanprover-community.github.io/mathlib4_docs/Mathlib/NumberTheory/Pell).

Existence of any representation is already equivalent, unconditionally,
to $y_1(D_n)\mid Y_n$: a nonempty divisor-closed index set contains one,
and an admissible fundamental point supplies a representation. Thus the
remaining substantial problem is eventual nondivisibility of this
fundamental denominator. The doubled case cannot survive if the
fundamental index fails. The calculations here
give no uniform exclusion of index one, no effective abc constant, and no
bridge from the finite search to an unconditional tail. The failed
principal-divisor shortcut and the distinction between size and
divisibility are retained above to prevent their reuse.

The numerical boundary of the present comparison is transparent: the
upper abc height and lower Pell growth give
$k\le2/\log2+o(1)=2.88539\ldots+o(1)$. Integrality excludes every
$k\ge3$. At $k=2$ the lower exponential coefficient is only $\log2<1$,
so the same inequalities provide no contradiction. Further progress
requires additional arithmetic information about the fundamental point
or its divisibility, beyond these two size estimates.
