# U1 — Reflected prime divisors of factorial successors

**Closeout:** [U1–U3 synthesis and verification record](../docs/research/U-closeout.md). Further development: [U2](U-central-polynomial-states.md) and [U3](U-correlated-prime-witnesses.md).

Let $F_n=n!+1$. Instead of splitting the primes **in** $n!$, fix a prime
$p>n$ and examine $n$ together with $k=p-1-n$. At odd indices, $p$ divides
one successor exactly when it divides the other. Does $p^2$ divide both?
The answer separates into two tests: a harmonic sum and a product of odd
integers determined by the distance from the midpoint. This retains the
first digit after a zero residue, information the ordinary character loses.

**Principal results.** U1.17 rules out simultaneous double divisibility
for every prime at gaps through 52 between odd reflected indices.
U1.18 excludes simultaneous squares in explicit prime classes even
without assuming a prime divisor. U1.11 gives the underlying paired criterion.
U1.12 limits how closely two equal factorial and harmonic residues can occur.
U1.13 treats the midpoint where the two indices coincide. U1.6 bounds the
number of indices for which deeper tests can help. None uses abc or any
announced conjecture. No result guarantees a rejecting prime for every
sufficiently large $n$.

[Proofs of transport and window bounds](../docs/research/U-wilson-tails.md) ·
[Central product](../docs/research/U-central-reflection.md) ·
[Joint spacing](../docs/research/U-resonant-spacing.md) ·
[Midpoint](../docs/research/U-midpoint.md) ·
[Computations and commands](../docs/research/U-prime-power-jets.md) ·
[Overlap and sources](../docs/research/U-prime-literature-audit.md)

The concurrent [local-square audit](https://github.com/glorpware/brocard-problem/blob/490c4b92c9de39157f600f1062fa47203e4d7818/branches/B-local-power-audit.md)
also treats the general lifting criterion, primes up to $n$ and the examples
at 47 and 563. These are background here. [B3](B-modular.md#b3-wilson-reduction-at-a-prime-above-the-index)
already uses the complementary factorial modulo a prime; I3 studies
correlations of those characters. The unsigned Wilson–Fermat congruence
in U1.13 also has prior documentation. No literature priority is claimed.

## The paired test

<a id="u111-simultaneous-divisibility-at-two-reflected-indices-derived"></a>

### U1.11 Simultaneous divisibility at two reflected indices

**Plain statement:** Let $p$ be odd prime and $a<b$ be odd, $a+b=p-1$.
Suppose $p\mid F_a$. Set $r=(b-a)/2$, $L=(2r-1)!!$,
$C=L^2-(-1)^{(p+1)/2}4^r$, $W_p=((p-1)!+1)/p$ and
$H_a=\sum_{j=1}^a j^{-1}\bmod p$. Then

$$
 p^2\mid F_a,\ p^2\mid F_b
 \quad\Longleftrightarrow\quad
 H_a\equiv W_p\pmod p,\quad p^2\mid C .
$$

**Proof idea:** U1.4 gives $p\mid F_b$. Put $u=F_a/p$, $v=F_b/p$.
The Wilson tail gives the sum; the central product gives the difference:

$$
 u+v\equiv W_p-H_a,\qquad
 4^r(v-u)\equiv-(-1)^r C/p\pmod p.
$$

Both digits are determined because two is invertible. In particular,
a zero sum alone permits opposite digits. Without the initial divisibility
assumption the two tests do not supply it. For example, $7!+1=71^2$,
but $63!+1\equiv 2\cdot71\bmod71^2$.

The [signed version](../docs/research/U-central-reflection.md) includes even
indices, where the companion of a successor is a factorial **minus** one.
If both signed endpoints vanish modulo $p^j$, $j=1,2$, then $p^j\le L+2^r$
for $p\equiv3\bmod4$, and $p^j\le L^2+4^r$ for $p\equiv1\bmod4$.
This excludes every fixed positive radius at all sufficiently large primes.

**Lean:** [`Brocard.PrimeJets.reflected_two_digits`](../lean/Brocard/Modular/SignedReflection.lean) proves the double-divisibility criterion for odd endpoints. The module also proves signed transfer and both integer spacing bounds.

### U1.12 A gap obstruction for two equal residues (derived)

**Plain statement:** Suppose $0\le x<x+d<p$ with $p$ an odd prime and
$(x!,H_x)=((x+d)!,H_{x+d})$ in $\mathbb F_p^2$. Set
$f_d(X)=\prod_{j=1}^d(X+j)-1$ and $R_d=\operatorname{Res}(f_d,f'_d)$.
Then $p\mid R_d$ and $0<|R_d|\le d^d(d^d+1)^{d-1}$.
If $d$ is even and $2x+d+1\ne p$, then $p^2\mid R_d$.
Each fixed gap has a finite exceptional set of primes independent of $x$.

**Proof idea:** Equality of factorials makes $x$ a root of $f_d$;
equality of harmonic sums makes it a root of its derivative. For even $d$
reflection gives a second root unless the endpoints reflect to each other.
The corresponding independent evaluation maps force rank loss by two
in an integer determinant modulo $p$. Nonvanishing over the integers
needs a separate argument: between successive roots of $f_d+1$, the
critical point has absolute product greater than one for $d\ge5$; check
the four smaller degrees directly. For example $R_3=23$, $R_4=-448$.
The [proof](../docs/research/U-resonant-spacing.md) gives asymptotic
minimum gaps $(\sqrt{2s}-o(1))\sqrt{\log p/\log\log p}$ for the stated
cases $p^s\mid R_d$, $s=1,2$. This is a bound on **joint residues**,
not on the distance between arbitrary solutions of Brocard's equation.

### U1.13 The midpoint and the sign of the half factorial (derived)

**Plain statement:** If $p=2n+1\equiv3\bmod8$ is prime, $p\ge5$, a
square successor requires

$$
 n!\equiv-1\pmod p,\qquad W_p+2q_p(2)\equiv0\pmod p,\qquad
 q_p(2)=\frac{2^{p-1}-1}{p}.
$$

Together these conditions are equivalent to squarehood modulo $p^2$
in this class. At the negative sign for any $p\equiv3\bmod4$, $p\ge5$,
put $B=W_p+2q_p(2)+p q_p(2)^2$. If $p\mid B$ but $p^2\nmid B$, the
leading unit is $F_n/p^2\equiv(B/p)/2\bmod p$; a nonsquare unit rejects
at depth three.

**Proof idea:** B7.1 leaves two signs. For the positive sign $F_n\equiv2$,
a nonsquare when $p\equiv3\bmod8$. For the negative sign use
$P=(-1)^n\binom{p-1}{n}$ and $P(1-n!)F_n\equiv pB\bmod p^3$.
The coefficient is two modulo $p$. The [full proof](../docs/research/U-midpoint.md)
derives Morley's congruence and treats the other classes as well.
[Dobson](https://math.stackexchange.com/a/2359369) already records the
unsigned combined condition. The sign and unit determine its meaning here.

<a id="u117-a-bounded-gap-with-no-prime-cutoff-computed-certificate"></a>

### U1.17 A bounded gap with no prime cutoff

**Plain statement:** For every odd prime $p$ and distinct odd positive
$a<b$ with $a+b=p-1$ and $b-a\le52$, the two successors cannot both
be divisible by $p^2$. Consequently, if $p$ divides either successor,
at least one of them is **not** an integer square. The initial divisibility
condition is essential to this last conclusion.

**Proof idea:** Here $1\le r\le26$ and $(p+1)/2=a+r+1$ has the same
parity as $r$. By U1.11 it suffices to consider the prime squares
dividing the 26 nonzero constants
$C_r=((2r-1)!!)^2-(-4)^r$. The complete list is short:

| $r$ | $p$ | $a,b$ | $F_a,F_b\bmod p$ |
|---:|---:|---:|---:|
| 3 | 17 | 5, 11 | 2, 2 |
| 4 | 11 | 1, 9 | 2, 2 |

Neither supplies even an initial hit. The [certificate](../docs/data/u-reflected-radius.json)
contains the factor lists of $|C_r|$ in order, with multiplicity, and
309 recursive order certificates. For each proposed prime $q>2$ the
[verifier](../scripts/modular/reflected_radius.py) checks the complete
decomposition of $q-1$ into already proved primes and a witness $g$ with
$g^{q-1}=1\bmod q$ but $g^{(q-1)/l}\ne1\bmod q$ for each prime $l\mid q-1$.
Thus $g$ has order $q-1$ and all nonzero residues are units, proving
primality. The base case is two. The factors were found with SymPy;
verification needs only standard Python. The independent check rebuilds
$L$ by $(2r)!/(2^r r!)$, splits the even-radius difference of squares,
and uses GNU `factor` on each input.

```sh
python scripts/modular/reflected_radius.py --gnu
```

The finite input is the **radius**. The kernel checks the 309 witnesses by
[Lucas's criterion](../lean/Brocard/Modular/ReflectedRadius.lean), multiplies the certified
factors back to the 26 absolute constants and checks each possible repeated
factor. The final implications quantify over every prime.

**Lean:** [`Brocard.PrimeJets.reflected_radius`](../lean/Brocard/Modular/ReflectedRadius.lean) proves both the exclusion of two lifts and the consequence for simultaneous squares.

### U1.18 A test for simultaneous squares without assuming divisibility (derived)

**Plain statement:** Fix an odd $r\ge3$ and take primes $p>2r+1$,
$p\equiv1\bmod4$. For $a=(p-1)/2-r$, $b=(p-1)/2+r$,
simultaneous squares require

$$
 \left(\frac{(2r-1)!!}{p}\right)=1 .
$$

If this character is $-1$, exactly one successor is a nonresidue.
This happens for half the primes in the stated class in the limit.
For fixed even $r\ge2$ a separate sufficient test excludes a set of
relative density $1/4$ among primes $p\equiv3\bmod4$.

**Proof idea:** For odd $r$, write $x=a!$, $y=b!$ in the residue field.
Then $xy=1$ and $x^2=-(2^r/L)^2$. The two possible signs have the same
quadratic character, namely that of $L$. Use $1+x=x(1+y)$, checking
zero separately. A prime between $r$ and $2r$ occurs once in $L$.
Quadratic reciprocity and the prime number theorem in fixed progressions
give the density. For $r=3$, the rejecting classes are $13,29,37,41\bmod60$.
At $p=29$, the successor residues are 12 and 9. At $r=1$, $L=1$
and the test is silent. [Full proof and even radii](../docs/research/U-paired-characters.md)


## Quantitative limits on using more digits

<a id="u15-smallest-possible-complementary-tail-derived"></a>

### U1.5 Smallest possible complementary tail

**Plain statement:** For $n\ge4$, $p>n$ prime and $k=p-1-n\ge1$, a
rejection first appearing above depth one requires $k!\ge n+k$ for odd
$k$ and $k!\ge n+k+2$ for even $k$. The first $k\ge1$ satisfying the
weaker inequality is asymptotic to $\log n/\log\log n$.

**Proof idea:** Such a prime divides $|(-1)^k k!-1|$, a nonzero integer.
Compare it with $p=n+k+1$ and use Stirling's formula. This does not apply
to $k=0$. [Bounds and proof](../docs/research/U-wilson-tails.md)

**Lean:** [`Brocard.PrimeJets.minimum_new_tail`](../lean/Brocard/Modular/MinimumTail.lean) defines the least tail, proves both parity bounds and takes the limit of its ratio to $\log n/\log\log n$.

<a id="u16-dyadic-bound-for-singular-incidences-derived"></a>

### U1.6 Dyadic bound for singular incidences

**Plain statement:** For integers $X\ge4$, $H\ge1$, there are at most

$$
 \frac{H\log2+\tfrac12 H(H+1)\log H}{\log(X+1)}
$$

pairs $(n,k)$ with $X\le n\le 2X$, $1\le k\le H$,
$p=n+1+k$ prime and $p\mid F_n$. For $H=O(\log X)$ this is
$O(\log X\log\log X)$. Even counting $k=0$ separately, deeper precision
can change a decision at only $o(X)$ indices if $H=o(\sqrt X)$.

**Proof idea:** For each $k>0$, the product of all such distinct primes
divides $|(-1)^k k!-1|\le2H^k$. Take logs and sum. Each prime and $k$
fix one $n$. At $k=0$ add at most $\pi(2X+1)-\pi(X)$ indices.
[Full counting argument](../docs/research/U-wilson-tails.md#counting-indices-where-greater-depth-can-change-a-decision)

**Lean:** [`Brocard.PrimeJets.singular_incidence_bound`](../lean/Brocard/Modular/SingularIncidences.lean) counts ordered incidences first and bounds the union of improved indices, including the Wilson row. The proof uses the primorial estimate for that row.

### U1.7 Fixed windows and Wilson exceptions (derived)

**Plain statement:** Fix $H\ge1$ and allow $0\le k\le H$. For large $X$,
adding depth two improves the least rejecting prime for exactly
$P(X)-W(X)$ indices in $[X,2X]$, with absence counted as infinity.
Here $P(X)$ counts primes in $(X,2X+1]$ and $W(X)$ counts Wilson primes
there. The number of newly rejected indices for the **whole window** is
$P(X)-W(X)+o(X/\log X)$. For all depths replace $W(X)$ by the count
whose predecessor is locally square at that prime.

**Proof idea:** U1.5 eventually leaves only $p=n+1$. An existing later
witness changes the whole-window count. Prime pairs at bounded distance
have count $o(X/\log X)$ by sieving finitely many reduced residue classes,
using the prime number theorem in fixed progressions, then increasing the
sieve cutoff. The error is additive; no scarcity of Wilson primes is assumed.
[Quantifiers and proof](../docs/research/U-wilson-tails.md#the-exact-fixed-window-reduction)

## Three comparisons over finite prime ranges

Each computation uses two methods. The finite ranges refer to different
sets. [Algorithms, commands, certificates and limitations](../docs/research/U-prime-power-jets.md)

### U1.14 Every index below each odd prime through 100000 (computed)

The [full triangular scan](../docs/data/u-prime-reflections-100000.json)
covers 454,396,535 pairs $0\le n<p$ at odd primes $p\le100000$.
Of 21,533 singular rows, exactly seven satisfy $p^2\mid F_n$:

| $n$ | $p$ | Reflected $k$ | $F_k\bmod p^2$ |
|---:|---:|---:|---:|
| 4 | 5 | 0 | 2 |
| 5 | 11 | 5 | 0 |
| 7 | 71 | 63 | 142 |
| 12 | 13 | 0 | 2 |
| 23 | 47 | 23 | 0 |
| 229 | 613 | 383 | 155089 |
| 562 | 563 | 0 | 2 |

Among 7,186 odd singular rows, the only ones with $H_n=W_p\bmod p$
are $(n,p)=(5,11),(23,47)$, both at the midpoint. The table reports
successors at both indices, including even $n$ where the signed
reflection rule instead compares with $k!-1$.

### U1.15 Midpoint test through one million (computed)

For [all 39,320 primes](../docs/data/u-midpoint-1000000.json)
$11\le p\le10^6$, $p\equiv3\bmod4$, only $11,31,47$ pass the combined
quotient congruence. At 31 the sign is positive, and at 47 the leading
unit 19 is a nonsquare. Of the 19,652 primes in the class $3\bmod8$,
only 11, corresponding to $n=5$, passes the square test modulo $p^2$.
For $7\bmod8$, all 9,917 positive signs pass at every precision.

### U1.8 First witness bases through 100000 (computed)

For $4\le n\le100000$, $n<p\le n+256$, depth two improves the first
witness prime at 9,593 indices, 9,587 at $p=n+1$. Depth three adds only
$n=23,562$ and agrees with all depths throughout this window.
The largest required offset stays **215**, uniquely at **99888**.
This compares prime bases, not the sizes of the moduli.
[Data and hashes](../docs/data/u-prime-power-jets-100000.json)

## Definitions and proof-source scope

The entries identify the formal statements, including the integer carry
in the Wilson quotient and the local criterion at every depth.

### U1.1 Exact complementary tail

**Plain statement:** For $p=n+k+1$ prime put $T=(p-1)\cdots(p-k)$.
Then $p\nmid T$ and $TF_n=D:=T-1+pW_p$ exactly over the integers.

**Proof idea:** Use $n!T=(p-1)!$ and Wilson's theorem. None of the
factors in the tail is a multiple of $p$.

**Lean:** [complementary_factorial_defect](../lean/Brocard/Modular/ComplementaryFactorialDefect.lean).

### U1.2 Transport by a unit

**Plain statement:** In a commutative ring, if $D=FT$ with $T$ a unit,
$F$ is square exactly when $TD$ is square.

**Proof idea:** Multiply or divide a root by $T$. The factor $T$ alone
can change the square class, so a test on $D$ alone would be incorrect.

**Lean:** [unit_square_transport](../lean/Brocard/Modular/UnitSquareTransport.lean).

<a id="u13-the-transported-square-test-derived-shared-local-background"></a>

### U1.3 The transported square test

**Plain statement:** With $n\ge4$, $p>n$ prime, $v=v_p(D)$, the first
rejecting depth is $v+1$ if $v$ is odd or the leading unit $TD/p^v$ is
nonsquare modulo $p$, and infinity otherwise. Global squarehood is
equivalent to acceptance at every external prime at every depth.

**Proof idea:** $TD=T^2F_n$. Below or at $v$ the residue is zero. Above
$v$, remove the even valuation and lift a nonzero root, or reject.
Every nonsquare positive integer has a prime factor of odd multiplicity;
for $F_n$ it must exceed $n$. [Full local argument](../docs/research/U-wilson-tails.md)

**Lean:** [`Brocard.PrimeJets.transported_square_depth`](../lean/Brocard/Modular/ExternalSquareDepth.lean) also gives the single-depth test at every prime divisor for an arbitrary positive integer.

<a id="u14-the-first-digit-after-zero-derived"></a>

### U1.4 The first digit after zero

**Plain statement:** For $A=(-1)^k k!$ we have $p\mid F_n$ iff
$p\mid A-1$. In that case

$$
 F_n/p\equiv W_p+(A-1)/p-H_k\pmod p .
$$

**Proof idea:** Expand $T=A\prod_{j=1}^k(1-p/j)$ modulo $p^2$; retain
the integer carry before reducing. For odd $k$ the carry is $-F_k/p$.
[All higher terms](../docs/research/U-wilson-tails.md#4-all-order-tail-expansion)

**Lean:** [`Brocard.PrimeJets.wilson_digits_and_reflection`](../lean/Brocard/Modular/WilsonDigits.lean) includes the $7,63$ counterexample at $p=71$.

### U1.9 Singular first digit

**Plain statement:** If $p\mid F$ but $p^2\nmid F$ for prime $p$, a
natural number $F$ cannot be square.

**Proof idea:** A prime dividing a square divides the root.

**Lean:** [prime_square_singular_obstruction](../lean/Brocard/Modular/PrimeSquareSingularObstruction.lean).

### U1.10 Pairing the central factors

**Plain statement:** For $a,r\ge0$, $p=2(a+r)+1$, even without primality,

$$
 4^r\prod_{j=1}^{2r}(a+j)=\prod_{j=1}^r\bigl(p^2-(2j-1)^2\bigr).
$$

**Proof idea:** Peel off the two extreme factors and induct on $r$,
increasing the lower endpoint by one to keep the center fixed.

**Lean:** [reflected_factorial_product](../lean/Brocard/Modular/ReflectedFactorialProduct.lean).

### U1.16 Simultaneous vanishing

**Plain statement:** In a commutative ring where two is a unit,
$G-1=Q(F-1)$ implies $F=G=0$ iff $F+G=0$ and $Q=1$.

**Proof idea:** For $Q=1$ the two values are equal, so a zero sum
forces both to vanish. Conversely substitute zero. Apply this algebra
modulo $p^2$ with $F=F_a,G=F_b,Q=b!/a!$.

**Lean:** [reflected_double_lift](../lean/Brocard/Modular/ReflectedDoubleLift.lean).
[U1.11](#u111-simultaneous-divisibility-at-two-reflected-indices) also uses
the harmonic expansion and the reduction of the central product.

## Evidence and next question

[Theory and midpoint review](../docs/research/U-prime-referee.md) ·
[Reflection and spacing review](../docs/research/U-spacing-referee.md) ·
[Verification record](../docs/research/U-verification.md)

Beyond radius 26, the question is whether any **distinct** odd reflected pair
has both successors divisible by $p^2$. For each radius one can first
factor $L^2\pm4^r$, retain only prime-square divisors in the correct
class with $p\ge2r+1$, then check the initial factorial residue and the
harmonic sum. This reverses the order of the triangular search. A negative
answer would restrict simultaneous lifts; a single Brocard solution
requires no second solution at the reflected index.
