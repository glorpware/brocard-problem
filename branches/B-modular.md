# B — Modular methods

To exclude n it is enough to find a modulus q for which n! + 1 is not a square modulo q.

[All-power local solubility, interval counterexamples and singular lifts
(B1.2, B3.16–B3.20)](B-local-power-audit.md) extend the tests below and record
their limits.

## B1 Fixed moduli

### B1.1 A fixed modulus stops excluding

Plain statement: for a modulus M > 0 and every n ≥ M, n! + 1 ≡ 1 (mod M).

Proof idea: M is one of the factors of n!, so M divides n!, and adding 1 leaves
remainder 1, which is a square.

Lean: `Brocard.eventual_local_square`.

## B2–B4 Moving primes

Berndt and Galway (2000, p. 41) used primes above their entire search range
to exclude indices. Helou–Haddad (2008) is a lead on quadratic reciprocity for
infinite families. [Berndt–Galway](https://doi.org/10.1023/A:1009873805276)

### B3 Wilson reduction at a prime above the index

Plain statement: For $p=n+k$ prime and $k\ge1$, put $t=(k-1)!$. The residue
$n!+1$ is a square modulo $p$ exactly when $t(t+(-1)^k)$ is a square modulo
$p$. Both tests accept the residue zero.

Proof idea: The last $k-1$ factors of $(p-1)!$ are congruent to
$-1,-2,\ldots,-(k-1)$ in reverse order. Wilson's theorem gives
$n!t\equiv(-1)^k\pmod p$. Since $p\nmid t$, multiplying by $t^2$
preserves and reflects being a square, and $t^2(n!+1)\equiv t(t+(-1)^k)$.
For $k=2,3$ the reduced residue is 2. For $k=4,5,6$ the square classes
are represented by 42, 138 and 30, respectively, with $p=11$ exceptional
at $k=6$ because the removed square factor is divisible by 11.

Lean: `Brocard.wilson_offset_square_iff` proves the equivalence for every prime
$p=n+j+1$ with $j=k-1$. The same file proves the signed product identity
`Brocard.wilson_tail_mul`. [Lean proof](../lean/Brocard/Modular/WilsonOffset.lean)

### B3.1 Q05 (conjecture)

The research question is to specify a growth bound $H(n)$ such that every sufficiently
large **nonsolution** has a witness prime $n<p\le n+H(n)$. A bound with this premise
controls the cost of certifying an index already known to be a nonsolution. It does
not show that every index is a nonsolution. A classification by this route needs a
witness theorem applying to every $n\ge8$, or another argument covering its exceptions.
The universal choice $H(n)=n$ fails already at $n=12,15,23$, even if arbitrary powers
of all primes through $2n$ are allowed; see
[B3.16–B3.19](B-local-power-audit.md). These finite counterexamples do not refute an
eventual statement with a separately specified threshold.

## B5 Character matrices

For each odd prime pᵢ ≤ n, the Legendre symbol modulo pᵢ gives a linear equation over
F₂ (the field with two elements) in the unknowns yᵢ of A4.2; the prime 2 gives up to
two more through the characters modulo 4 and 8.

### B5.1 R01: a trivial kernel excludes n (heuristic, not refereed)

Derivation: let λᵢ(q) ∈ F₂ be 0 if q is a square mod pᵢ and 1 if not,
Sᵢ = Σ_{j≠i} e_j λᵢ(p_j) y_j, Tᵢ = Σ_{j≠i} e_j λᵢ(p_j) and cᵢ = λᵢ(−1). If yᵢ = 0 then
b ≡ 1 (mod pᵢ), so Sᵢ = 0. If yᵢ = 1 then a ≡ −1, so Tᵢ − Sᵢ = cᵢ. Both are
Sᵢ + (Tᵢ + cᵢ)·yᵢ = 0, giving M_n·y = 0. If only y = 0 solves it, then b = 1 and
a = n!/4, impossible for n ≥ 4. So n! + 1 is not a square. The condition is necessary,
not sufficient.

### B5.2 Row linearization identity

Plain statement: if x = 0 and s = 0, or x = 1 and t − s = c, then s = (t − c)·x, in any
commutative ring.

Proof idea: check the two cases. This is only the algebra of one row; the construction
of the matrix from Legendre symbols is not formalized.

Lean: `Brocard.binary_character_linearization`.

### B5.3 Certificate for n = 8

Plain statement: over F₂, the equations y₇ = 0, y₂ + y₅ = 0, y₂ + y₃ + y₅ = 0 and y₅ = 0
force y₂ = y₃ = y₅ = y₇ = 0.

Proof idea: y₅ = 0 and y₇ = 0 are given; the second equation then gives y₂ = 0 and the
third y₃ = 0. That these are the rows of M_8 is not formalized.

Lean: `Brocard.n8_matrix_trivial`.

### B5.4 Experiment up to n = 500 (heuristic: one method)

`scripts/modular/character_sieve.py`, results in
`../results/2026-12-06-character-sieve/`. Full rank at n = 8, 9, 13 and 27 only. The
kernel was small enough (dimension ≤ 12) to enumerate for 363 values; there only n = 4,
5, 7 have a solution. At n = 500 the kernel dimension is 17 out of 95 unknowns. The
matrix is not a faster search than computing a square root; its interest is structural.

### B5.5 Link with Rédei matrices (speculation)

M_n resembles the Rédei matrices used for class groups of quadratic fields
(Stevenhagen 1995, not read here). The earlier suggestion concerned the full matrix. [B5.12–18](B-order-ranks.md) now give an exact correspondence for projected rows, an order in each of two fields and a sufficient test that covers an upper square.

## B3 Moving primes, continued

### B3.2 Arbitrarily long windows in which every modulus sees the square one

Plain statement: For any width $H$ and lower bound $T$, there exists $n\ge T$ such that
every modulus $n+j$, $1\le j\le H$, is composite and divides $n!$. The same integer
$1$ is a square root of $n!+1$ modulo every one of these moduli.

Proof idea: Put $W=(H+1)!$, $t=T+H+8$ and $n=tW+1$. For each $j$, write
$W=(j+1)b$. Then $n+j=(j+1)(tb+1)$ has two factors greater than one.
We have $n\ge8$ and $j\le n$, so B3.5 gives $n+j\mid n!$. Taking the remainder
of $n!+1$ gives the remainder of $1$. B3.6 counts how often this happens at
indices that are genuine nonsolutions.

Lean: `Brocard.composite_offset_window`.
[Lean proof](../lean/Brocard/Modular/CompositeOffsetWindow.lean)

<a id="b33"></a>

### B3.3 The least sufficient prime window through 100000 (computed)

For every natural $0\le n\le100000$ except $4,5,7$, some prime $q$ with
$n<q\le n+215$ makes $n!+1$ a quadratic nonresidue. The width 215 is necessary.
At $n=99888$ the first such prime is $100103$, where the residue is 5713.
All earlier candidate primes give squares. This is the unique maximum of $q-n$
in the range.

| Maximum permitted $q-n$ | Indices excluded among $4\le n\le100000$ |
| ---: | ---: |
| 4 | 14,135 |
| 16 | 54,929 |
| 64 | 96,856 |
| 128 | 99,911 |
| 215 | 99,994 |
| 256 | 99,994 |

The two searches compare the **first** witness for each index, including zero
as the marker for an empty window. The first search lists primes by the sieve
of Eratosthenes. For $k=q-n$, Wilson's theorem gives
$n!(k-1)!\equiv(-1)^k\pmod q$. Multiplication by the nonzero square
$((k-1)!)^2$ converts $n!+1$ into $t(t+(-1)^k)$ modulo $q$, where $t=(k-1)!$.
Euler's criterion tests this residue. The second search tests primality by trial
division, computes the factorial forward from integer block products, and uses
quadratic reciprocity to compute the Jacobi symbol. For prime moduli it equals
the Legendre symbol. Zero residues count as squares. Both methods give 99,998
witnesses on $0\le n\le100000$. Direct evaluation gives $2,2,3,7$ for
$n!+1$ at $n=0,1,2,3$.

Run `python scripts/modular/bounded_witnesses.py --through 100000 --window 256`.
The SHA-256 of the ASCII data rows is
`c004674d925ea2b9d7b9894ff1a5e6bee8179264b7305e9a149bf0e74fa9f072`.
P4 has a separate kernel proof of the resulting solution classification.
[Reproduction script](../scripts/modular/bounded_witnesses.py)

<a id="b34-the-first-offset-heuristic"></a>

### B3.4 The first offset

**Plain statement:** If $q=n+1$ is prime and $n!+1$ is a square, then
$q^2\mid(q-1)!+1$. Thus $q$ must be a Wilson prime.

**Proof idea:** Wilson's theorem gives the first factor of $q$. A prime
dividing a square divides its root, giving the second factor. The
conclusion permits higher powers as well.

**Lean:** [`Brocard.PrimeJets.wilson_necessity`](../lean/Brocard/Modular/WilsonNecessity.lean)

### B3.5 Composite moduli below twice the factorial index

Plain statement: If $n\ge8$ and $m$ is a composite integer with $2\le m\le2n$,
then $m\mid n!$.

Proof idea: Write $m=ab$ with $2\le a\le b$. Both factors are at most $n$.
If $a<b$, the factors occur at separate places in $n!$. If $a=b$, then
$2a\le2\sqrt{2n}\le n$ for $n\ge8$. The two separate factors $a$ and $2a$
supply $a^2$. In either case $n!+1$ has the same residue as $1$ modulo $m$.

Lean: `Brocard.composite_dvd_factorial`.
[Lean proof](../lean/Brocard/Modular/CompositeDividesFactorial.lean)

<a id="b36"></a>

### B3.6 Most nonsolutions pass every modular test of sublogarithmic width (derived)

Plain statement: Take integers $X\ge8$, $1\le H\le X$. Let $A(X,H)$ count
the integers $X\le n<2X$ for which $n!+1$ is a nonsquare and yet
$n!+1\equiv1\pmod m$ for **every** positive $m\le n+H$. With $\pi(x)$ the
number of primes at most $x$,

$$
A(X,H)\ \ge\ X-H\bigl(\pi(2X+H)-\pi(X)\bigr)-C X^{33/34},
$$

where $C$ is independent of $X,H$. Consequently $A(X,H)/X\to1$ whenever
$H=o(\log X)$. If $H=\lfloor c\log X\rfloor$ for a fixed $0<c<1$, then
$\liminf_{X\to\infty} A(X,H)/X\ge1-c$.

Proof idea: Every positive $m\le n$ divides $n!$. If $(n,n+H]$ contains no
prime, every integer in it is composite and at most $2n$. By B3.5, these
integers also divide $n!$. Thus the integer 1 works as a square root
simultaneously for every modulus through $n+H$. Conversely, a prime $q$
in that interval does not divide $n!$, so the residue of $n!+1$ differs
from 1 modulo $q$. It can still be a square with a different root.

Each prime $X<q\le2X+H$ occurs in the window of at most $H$ starts, since
$q-H\le n<q$. Subtracting this upper bound leaves at least
$X-H(\pi(2X+H)-\pi(X))$ starts for which every residue is 1 modulo the
respective modulus. Bui, Pratt and Zaharescu bound the number of actual
solutions in $[X,2X)$ by $C X^{33/34}$ (Theorem 1.1, $P(x)=x^2-1$, $s=1$).
Removing them proves the inequality. For $H=o(X)$ the prime number theorem
gives $\pi(2X+H)-\pi(X)\sim X/\log X$, yielding both density statements.
They concern exclusion by modular square tests. The counting argument passed
independent AI review. [Bui–Pratt–Zaharescu, Theorem 1.1](https://doi.org/10.1016/j.aim.2023.109021) · [NIST DLMF, Eq. 27.2.3](https://dlmf.nist.gov/27.2.E3)

<a id="b37"></a>

### B3.7 First nonsolution missed by prime offsets through 256 (computed)

Every $0\le n\le462914$ outside $\lbrace4,5,7\rbrace$ has a prime quadratic-nonresidue
witness in $(n,n+256]$. At **462915** the first prime witness is $463181$,
an offset of **266**. Thus this is the first nonsolution missed by width 256.
Its factorial plus one is a nonsquare because
$462915!+1\equiv17390\pmod{463181}$ is a quadratic nonresidue.

The two methods of B3.3 independently computed the first prime witness in a
width-320 window for each of the 462,916 indices $0$ through $462915$.
Their full tables agree. Only $4,5,7$ have no witness. Exactly 462,912 indices
have a witness within 256, and 462,913 within 320. The later witness proves
the exceptional index is a nonsolution. B3.8 gives its individual certificate.

Run `python scripts/modular/bounded_witnesses.py --through 462915 --window 320`.
The SHA-256 of the ASCII data rows is
`5985c32ba2b61b952f897da27851c4fb6205568039c7bfd4a50f2764103d5531`.
[Reproduction script](../scripts/modular/bounded_witnesses.py)

### B3.8 Every modulus through offset 265 accepts the nonsolution at 462915

Plain statement: For $n=462915$, $n!+1$ is a nonsquare in the integers.
For every positive modulus $m\le n+265$ there exists a square congruent to
$n!+1$ modulo $m$. At $m=n+266=463181$ the residue is 17390, a quadratic
nonresidue. This identifies the least obstructing modulus for this index.

Proof idea: All $m\le n$ divide $n!$, and B3.5 handles the composite $m$
between $n$ and $n+265$. The remaining ten primes have the following square
roots. The kernel checks that every other modulus in the window either has
a proper divisor or passes its square certificate.

| Prime $p$ | $p-n$ | $(n!+1)\bmod p$ | A square root modulo $p$ |
| ---: | ---: | ---: | ---: |
| 462937 | 22 | 438286 | 112007 |
| 462947 | 32 | 75359 | 214208 |
| 462953 | 38 | 200708 | 96302 |
| 462983 | 68 | 331058 | 95072 |
| 463003 | 88 | 434332 | 3398 |
| 463031 | 116 | 316705 | 198142 |
| 463033 | 118 | 461560 | 151293 |
| 463093 | 178 | 347611 | 75244 |
| 463103 | 188 | 356812 | 161791 |
| 463157 | 242 | 111251 | 96354 |

B3 reduces each modular factorial to a complementary product of at most 265
factors. At the prime $463181$, the residue $17390$ is nonzero and fails Euler's
criterion. Each modular witness in the table can be checked without forming
$462915!$.

Lean: `Brocard.window_counterexample_462915` proves nonsquareness over the
naturals and supplies a square for every positive modulus through $463180$.
The companion declaration `Brocard.first_outside_window_462915` proves
primality of 463181, the residue 17390, and its nonsquareness in the residue
field. The claim that this is the first index missed by width 256 uses the
two-method scan in B3.7. [Lean proof](../lean/Brocard/Modular/WindowCounterexample.lean)


## B5 Character matrices, continued

### B5.6 Character rows from the two local conditions

Plain statement: take any character χ into an abelian group and a split of the other
blocks. If the local block lies in the lower factor the upper product is 1, and if it
lies in the upper factor the remaining product is −1. Both cases are one linear equation
in the choice made at the local block.

Proof idea: apply χ to each product, which turns it into a weighted sum of the values of
χ on the primes; then check the two cases.

Lean: `Brocard.Characters.assignment_row` (with `weighted_product`). It takes the two
local product identities as hypotheses; their derivation from b = a + 1 is not here.

### B5.7–B5.10 The upper square class (heuristic)

- B5.7 (unreviewed): write b = d·v² with d squarefree. The even-exponent coordinates can be eliminated
  from the quadratic matrix, so it directly constrains d, and d = 1 exactly when the Pell
  index is even (A6.16).
- B5.8 (unreviewed): when D ≡ 3 (mod 4) and 4 | n!/4, a nontrivial d gives an element of 4-rank in the
  class group of Q(√−D) (Stevenhagen's criterion, not read here). So 4-rank zero forces
  even index.
- B5.9 (one method): the projected kernel is zero for every 475 ≤ n ≤ 4000. Combined with
  B5.7 a solution there would have even index. Dimension 1 occurs at 22 smaller n, last
  at 474.
- B5.10 (unreviewed): rows from primes not dividing 2D can never settle all classes: they leave at
  least (2 log 2 − 1 + o(1))·π(n) dimensions. A witness search must first use the primes
  dividing 2D.

## B6 Higher-order characters

### B6.1 False survivors on a positive density (heuristic: source not read)

Fix an even H and impose all characters of order dividing H. Using Sobolewski's
distribution theorem for one prime, explicit wrong splits pass for a set of n of lower
density at least 1/(2H). All of them have b < a, so adding the size condition b > a
removes them.

### B6.2 Order dividing 60 (heuristic: one method)

For 4 ≤ n ≤ 350 only the three true solutions pass (orders 2, 6, 12 leave 609071, 301 and
39 wrong or true splits). At n = 787 the wrong split b = 2^780 passes all of them.

### B6.3 Conditional density one (heuristic)

A November 2026 preprint on several primes at once would make such false survivors occur
for almost all n. Its authors report no independent referee.

## B5, continued

### B5.11 The class-group quotient (heuristic: source not read)

Let C be the class group of Q(√−D) and S_n the subgroup generated by the odd split primes
up to n. For the reviewed odd-row formulation and its exact hypotheses see [B5.15](B-order-ranks.md). The possible square classes of b number at most |C/(2C + C[2] + S_n)|. Through
n = 100, among 22 indices meeting the hypotheses only n = 58 keeps a nontrivial class; at
n = 61 the 4-rank is 2 and the primes 5 and 13 still remove everything.

## B7 Primes near 2n

### B7.1 Half-factorial identity

Plain statement: for a prime p = 2h + 1, (−1)^h·(h!)² ≡ −1 (mod p).

Proof idea: in Wilson's theorem pair each j ≤ h with p − j ≡ −j.

Lean: `Brocard.HalfWilson.signed_half_factorial`.

### B7.2 Two families of nonsolutions

Plain statement: n! + 1 is not a square if 2n + 3 is a prime ≡ 7 (mod 12), or if n > 0
and 2n + 5 is a prime ≡ 5 (mod 12).

Proof idea: reflection expresses n! modulo the prime through h!, whose square is known by
B7.1; in both cases n! + 1 is then a nonsquare residue.

Lean: `Brocard.HalfWilson.shifted_prime_excludes`.

### B7.3 A test that never excludes

Plain statement: for a prime p = 2h + 1 ≡ 1 (mod 4), (h + 3)! + 1 is a square modulo
every power of p.

Proof idea: modulo p it equals ((5 + 3·h!)/4)², with a nonzero root (including p = 17);
Hensel lifting carries a nonzero root to every power.

Lean: `Brocard.HalfWilson.third_right_all_prime_powers`.

### B7.4 Two further square classes

Plain statement: with i² = −1, if 4F = 3i then 8(F + 1) = (3 + i)², and if 15G = −8i then
15(G + 1) = (4 − i)².

Proof idea: expand both sides.

Lean: `Brocard.HalfWilson.reflected_square_classes`.

### B7.5 Shifts with a square norm

Plain statement: ((2s − 1)!!)² + 4^s is a square exactly when s = 2 or s = 3, where
(2s − 1)!! is the product of the odd numbers up to 2s − 1.

Proof idea: check small s; for s ≥ 5 the number lies strictly between two consecutive
squares.

Lean: `Brocard.HalfWilson.square_norm_shifts`.

### B7.6–B7.8

- B7.6 (heuristic, scripts removed 2026-12-07): four reflection rules give 18,033
  certificates at 17,488 indices 4 ≤ n ≤ 100000, re-checked by computing each n! mod p
  directly. These indices were already covered by B3.3; the point is the explicit rules.
- B7.7 (heuristic): the four families together have (2 + o(1))·X/log X indices up to X.
- B7.8 (heuristic): for any other fixed shift, both candidate values are nonsquares for a
  set of primes of density 1/8 (Chebotarev, degree-eight field); growing windows give
  more than any multiple of X/log X certificates. This does not improve counting bounds.

## B8 Second Legendre matrix, for the doubled case

Here a·b = n!/4, b = a + 1, b = t², and c is the squarefree part of t.

### B8.1 Row condition for the square root

Plain statement: at a prime p ≡ 1 (mod 4), if t = c·r² and t² ≡ 1 (mod p), then the
Legendre symbol (c/p) is 1.

Proof idea: t is 1 or −1 modulo p, both squares when p ≡ 1 (mod 4).

Lean: `Brocard.Descent.root_class_row` (with `square_of_square_one`).

### B8.2 Exponents of a block of t

Plain statement: for coprime a and t, a prime of t has exponent in a·t² twice its exponent
in t; and if a + 1 = t², a prime p with odd exponent in a·t² gives t² ≡ 1 (mod p).

Proof idea: an odd exponent cannot come from t², so the prime divides a.

Lean: `Brocard.Descent.odd_row_mod` (with `upper_block_valuation`, `upper_block_mod_four`).

### B8.3 The matrix row

Plain statement: if a + 1 = t², t = c·r², and the prime p ≡ 1 (mod 4) has odd exponent in
a·t², then (c/p) = 1.

Proof idea: combine B8.1 and B8.2.

Lean: `Brocard.Descent.consecutive_root_character`.

### B8.4–B8.7

- B8.4 (heuristic): rows are primes p ≡ 1 (mod 4) with odd exponent, columns primes with
  exponent 2 mod 4. Full column rank makes b a fourth power, which is too small a mass
  for large n; so a large doubled solution needs a nonzero kernel.
- B8.5 (conjecture): the blocks in the kernel support weigh
  eventually at most c·log(n!/4) with c < 1/4. This would exclude the doubled case
  beyond some point.
- B8.6 (heuristic): there are asymptotically more rows, (log 2/2)·π(n), than columns,
  (π/8 − log 2/4)·π(n) ≈ 0.219·π(n). That says nothing about independence.
- B8.7 (heuristic: mostly one method): full column rank for 666 ≤ n ≤ 10000; the last
  nonzero kernels are at 664 and 665.

## B8, continued

### B8.8 Sign at a prime 3 mod 4

Plain statement: for a prime p ≡ 3 (mod 4), if t = c·r² and t² ≡ 1 (mod p), then t ≡ (c/p).

Proof idea: the Legendre symbol of t is that of c and distinguishes 1 from −1.

Lean: `Brocard.PrimeMatrix.endpoint_sign`.

### B8.9 Fourth-power rows

Plain statement: let p divide t, t = k·c·r² and k²·U = t²(t² − 1) with k ≠ 0. Then −U ≡ c²r⁴ (mod p). If
also p ≡ 1 (mod 4) and p does not divide r, (−U)^((p−1)/4) is the Legendre symbol (c/p).

Proof idea: cancel the power of p, then apply Euler's criterion.

Lean: `Brocard.PrimeMatrix.quartic_diagonal`.

### B8.10 Terminal primes

Plain statement: a prime with 2p ≤ n < 3p and n < p² has exponent 2 in n!.

Proof idea: Legendre's formula has one term, equal to 2.

Lean: `Brocard.PrimeMatrix.terminal_exponent`.

### B8.11 Rank from a second moment

Plain statement: suppose the k-element subsets of Q have at most 2^R signatures, each
subset x has W(signature of x, x) equal to the binomial coefficient C(P, j), and for each
signature y the sum of W(y, x)² over all subsets x is at most B. Then C(|Q|, k)·C(P, j)² ≤
2^R·B. That R is the binary rank of the symbol matrix and that W obeys these bounds are
assumptions.

Proof idea: count subsets per signature class.

Lean: `Brocard.PrimeMatrix.subset_rank_bound`. The large-sieve
bound is a hypothesis.

### B8.12–B8.15

- B8.12 (heuristic): rows from primes that may divide t give full column rank at 9,992 of
  9,997 indices up to 10000; with orientation and size tests only n = 7, t = 6 survives.
- B8.13 (heuristic: source not read): by Heath-Brown's large sieve the terminal submatrix
  has rank at least of order n^(1/2 − η)·log n.
- B8.14 (heuristic: one full implementation here, 334 rows re-checked): the terminal
  matrix has full column rank for 577 ≤ n ≤ 16000 and at 20000, 50000, 100000, 200000.
- B8.15 (heuristic): under GRH distinct kernel words are far apart. This says nothing
  about the distance to the all-ones word, which is what the doubled case needs (G8).

### B8.16 Weighted omission certificates (heuristic; written proof, no independent review)

Plain statement: put N = n!/4 for n ≥ 4, e_p = v_p(N), Q = {q : e_q ≡ 2 mod 4},
P = {p : e_p odd, p ≡ 1 mod 4}, D = ∏_{e_p ≡ 0 mod 4} p^{e_p} (over primes dividing N),
E = D ∏_{q∈Q} w_q, and w_q = q^{e_q}. Let H have entry 1 for (q/p) = −1
and 0 otherwise, over F₂. For any collection of pairwise disjoint nonempty odd-cardinality
supports S_i of vectors in the row space of H, let L = ∏_i min_{q∈S_i} w_q
(empty product 1). If E² ≤ NL², no doubled solution b = t², a = b−1, ab = N exists.

Proof idea: every omitted block reduces the maximum possible value of b; an odd parity
check requires at least one omission, and disjoint checks let us multiply the minima.

Proof. Suppose b = t² with b−1 coprime to b and (b−1)b = N. Each prime block p^{e_p}
goes wholly to one factor. Only even e_p can go to b, so b divides E. Write t = c r² with
c squarefree. For q∈Q, q divides c exactly when its block goes to b; all other primes
have even exponent in t (or do not divide t). This includes q=2 if eligible: use v₂(N),
not v₂(n!). For p∈P, B8.3 implies (c/p)=1. Consequently the indicator x of blocks
of Q in b satisfies Hx=0. Its complement z=1+x over F₂ satisfies Hz=H1.

For every row-space vector h, h·z = h·1. If its support S has odd size, then the
intersection of S with the omitted coordinates O={q∈Q:z_q=1} has odd size, hence
is nonempty. For pairwise disjoint S_i, choose one omitted q_i from each S_i;
these are distinct. Thus R=∏_{q∈O} w_q ≥ L. Since bR divides E, bL ≤ E.
But N=b²−b < b² for positive b. Therefore NL² < b²L² ≤ E², contradicting
the hypothesized certificate. All comparisons are of positive integers, so equality
E²=NL² also excludes. Empty P or Q and empty families require no special convention
beyond empty products; no claim that rank or nullity alone determines L.

An equivalent exact optimization is to minimize ∏_{q:z_q=1} w_q subject to
Hz=H1, or to maximize D∏_{q:x_q=1}w_q subject to Hx=0. This is weighted
syndrome decoding with log w_q as costs; the standard syndrome formulation
is background, not a theorem about factorials. See
https://mention-ice.github.io/communication-theory/lecture-2.html
(Lecture 2, syndrome decoding). The arithmetic reduction above is self-contained.
Greedy packing of odd rows and odd reduced rows is a certified lower bound, not
in general the minimum of the syndrome problem. Overlapping supports cannot simply
be multiplied: one omitted coordinate might hit both. For instance rows supported
on {1,2,3} and {1,4,5} allow z supported on {1}, regardless of the two minima.
Even-cardinality rows do not force an omission (e.g. H=[1 1], x=(1,1)).
This explicitly avoids the obstruction G8. The e_p ≡ 0 mod 4 blocks in D
must remain available; their omission is not required by H. In particular a
bound on unweighted distance between kernel words is not a bound on this coset.

Concrete example: n=26 has P={17}, Q={3,5,11,13}, with respective block weights
59049,15625,121,169. The row support is {3,5,11}; its odd size gives L=121.
Here floor(E²/N)=3, so even this one check excludes a doubled solution, although
the kernel has dimension three. n=7, t=6 is not excluded: both eligible blocks
are selected and their row has even size.

Obstruction and next step. To prove an eventual exclusion it would suffice to find
disjoint odd row-space supports with 2 log L ≥ 2 log E − log N eventually, or any
stronger valid weighted syndrome lower bound. No uniform estimate of that strength
is proved here. Consider row combinations optimized for their smallest block weight,
or certify the absence of a representation of H1 by columns whose block weights
fit the remaining budget. Do not infer this from rank or GRH minimum distance.
No novelty or unrestricted exclusion is claimed.

### B8.17 Integer budget contradiction (formalized)

Plain statement: for natural numbers N,E,b,L with b,L positive, N+b=b²,
bL≤E and E²≤NL² are inconsistent.

Proof idea: square bL≤E and use N<b², L²>0; then NL²<b²L²≤E²≤NL².

Lean: `Brocard.PrimeMatrix.weighted_budget_exclusion` in
`lean/Brocard/Modular/WeightedBudget.lean`. The Lean statement starts from the size inequalities. The parity checks and their packing are supplied by B8.16.
The pinned Lean 4.24.0 project compiled; its generated axiom audit reports `propext`, `Quot.sound`.

### B8.18 Finite weighted-filter comparison (computed)

Range: every integer 4 ≤ n ≤ 2000 inclusive. Command (Python 3.13.5):
`python scripts/modular/weighted_kernel.py --through 2000`.

Method A: Legendre valuations and trial primes; Jacobi reciprocity; binary row
elimination; greedy disjoint odd-support packing using original and reduced rows.
Method B: independently factor each successive integer to accumulate exponents of
n!, use Euler's criterion, reduce columns while tracking zero relations, and enumerate
their full span to maximize the product of selected blocks. Both verify the
factorization of N. The maximum nullity on the capacity-passing indices is 3.
No floating point or unenumerated kernel was used; the script raises on nullity >20.

Results (local execution 2026-12-07): out of 1997 indices, even-block capacity E²>N
leaves 849. The capacity-plus-rank-only filter (exclude when rank is full and D²≤N)
leaves 64. The disjoint-check certificate leaves 41; exact kernel-product maximization
leaves the identical 41:
6, 7, 10, 11, 20, 25, 30, 31, 46, 47, 48, 49, 50, 54, 78, 79, 80, 81, 86, 87, 96, 130, 131, 142, 172, 178, 179, 180, 181, 232, 233, 242, 246, 247, 250, 251, 278, 279, 295, 535, 664.
The 23 additional exclusions versus the rank-only criterion are
26, 60, 63, 64, 112, 113, 114, 115, 116, 194, 198, 199, 202, 203, 240, 241, 248, 252, 285, 336, 337, 415, 665.
Both methods are implemented in the same reproducible script but construct
valuations, symbols and bounds differently. Agreement is only claimed on this
finite range; this compares necessary filters, not actual solutions. In particular
the other tests in B8.12 are not being replaced or independently reproduced.
The output records all differences, so larger ranges need not exhibit equality.
No external dataset or independent hostile review was available. No Lean build
or full repository project check was run in the connector-only checkout.

### B8.19 Residual cofactor CRT (heuristic; written proof, no independent review)

Plain statement: retain N, e_p, Q, P and H of B8.16. Let D_0 be the primes dividing N
whose exponent is 0 mod 4 (D_0 is a set, not the block product D of B8.16).
For each kernel support S ⊆ Q set

- c = ∏_{q∈S} q, U = ∏_{q∈S} q^(e_q/2), V = ∏_{p∈D_0} p^(e_p/2);
- B(S) = {p : p ≡ 3 mod 4 and (e_p odd or p∈Q outside S)};
- F = ∏_{p∈B(S)} p^e_p.

Every doubled solution with squarefree part c has t = U k, where k is a
positive unitary divisor of V, meaning k | V and gcd(k,V/k)=1. Furthermore
(Uk)^4 > N and k ≡ r mod F, where r is the unique residue 0 ≤ r < F
specified by k ≡ (c/p) U⁻¹ mod p^e_p for p∈B(S). If F ≥ V there is at most
one positive candidate k: r if r>0, otherwise F. If that representative exceeds V,
is not a unitary divisor, or has (Uk)^4≤N, the entire kernel support is impossible.

Proof idea: use the sign at each forced lower-factor prime 3 mod 4, lift to the full
prime-power block, and remove the already known factor U before combining congruences.

Proof. In a doubled solution b=t², a=b−1, ab=N. Coprimality puts each prime block
wholly in a or b. If the exponent is odd, it cannot be in b. For q∈Q, the prime
divides c exactly when its block is in b. This includes q=2 with e_2=v_2(n!)-2.
The remaining blocks of t come from D_0 and have even exponents in t; consequently
t=Uk for a unitary divisor k of V, and t has squarefree part c. By B8.3 its
support S lies in ker H. Every p∈B(S) has its whole block in a=t²−1, so p^e_p
divides (t−1)(t+1). For odd p, at most one of t−1,t+1 is divisible by p
(their difference is 2), hence that endpoint is divisible by the entire p^e_p.
By B8.8, t≡(c/p) mod p. Since p is odd, the two signs are distinct modulo p;
therefore t≡(c/p) mod p^e_p. Such p does not divide U, c, or V. Invert U and
apply the Chinese remainder theorem to these pairwise coprime prime powers.
The modulus F is their product and gcd(F,UV)=1. Finally N=t⁴−t²<t⁴.
The interval 1≤k≤V has length V−1, so when F≥V it has at most one representative
of a residue class. The correct representative is positive: for r=0 take F,
not 0. For an empty B(S), F=1 and r=0; the condition is then vacuous.

If F<V, the exact residual filter need not enumerate all integers congruent to r.
Split D_0 into two disjoint halves and enumerate products of the half-blocks
p^(e_p/2), retaining the largest product for every residue modulo F in each
half. Every such product is coprime to F. For a left residue a, the only compatible
right residue is r a⁻¹ mod F (for F=1 use the sole residue 0). Since the only
size constraint is a lower bound k≥floor((N/U⁴)^(1/4))+1, keeping the maximum
product per residue cannot lose a witness: the two halves can be chosen independently
and the maximum product for the compatible pair dominates every other product.
This tests exactly the stated necessary condition, not the equation itself. It is
meet-in-the-middle with at most O(2^(|D_0|/2)) residue entries (ignoring integer bit
complexity); finite code caps both enumerations explicitly.

Boundary checks: F=1, V=1, S empty, p=2, omitted even-exponent Q blocks, and equality
F=V are covered. An initially attempted direct progression enumeration hit its
cap at n=78 (2,211,036 representatives); the residue-product algorithm avoids that
problem. In local tests it also agreed with exhaustive subset products on 1,000
seeded small artificial modular instances, including modulus 1. This was an
ad hoc check, not a second claimed dataset.

Obstruction/next step: the uniform sufficient condition
F_0(n)=∏_{p≡3 mod 4, e_p odd} p^e_p ≥ V is independent of the kernel support.
If one could establish log F_0=(1/4+o(1))log N and log V=(1/8+o(1))log N,
then uniqueness per support would follow eventually. The first estimate needs
joint exponent/class distribution; A7.5 alone does not give it. Sander 1992
(L26), Theorem 3, is a lead for fractional-part distribution over primes;
the original theorem and its adaptation to a fixed prime progression were not
verified in this session. Even uniqueness would not prove nonexistence of the
representative, nor solve B8.5. Prove a suitable joint distribution theorem or
seek a contradiction for the unique unitary divisor; no asymptotic result is claimed.

### B8.20 Uniqueness of a positive residue (formalized)

Plain statement: if 0<k,l≤V≤F and k≡l mod F, then k=l.

Proof idea: subtract 1, obtaining two congruent integers in [0,F). Their residues
are the integers themselves, hence equal.

Lean: `Brocard.PrimeMatrix.unique_positive_residue` in
`lean/Brocard/Modular/UniquePositiveResidue.lean`. The Lean statement takes the congruence as a hypothesis. B8.19 supplies it from the prime blocks.
The pinned Lean 4.24.0 project compiled; its generated axiom audit reports `propext`, `Quot.sound`.

### B8.21 Finite residual CRT comparison (computed)

Range: every integer 4 ≤ n ≤ 4000 inclusive; Python 3.13.5.
Command: `python scripts/modular/residual_crt.py --through 4000`.
Method A: sieve and Legendre valuations, Jacobi reciprocity, row kernel enumeration,
constructive CRT, uniqueness when F≥V, and exact residue-product meet-in-the-middle
otherwise. Method B: factor successive integers by trial division, Euler criterion,
column-kernel enumeration, then enumerate all D_0 block assignments and test
the signed congruences modulo each p^e_p directly. Each method verifies the
factorization of N. The implementations compare three predicates at every index
and stop on disagreement or an enumeration cap. No floating point and no exact
quartic equation or square-root-of-N solution test.

Local runs on 2026-12-07:
- Through 2000: even capacity 849, exact weighted kernel budget 41, CRT 2.
  All 41 kernel-budget indices reproduce B8.18's exact list.
- Through 4000: even capacity 1672 of 3997 indices, exact kernel budget the same
  41 indices (last 664), CRT survivors exactly 6 and 7. Both methods agree at
  every index. Across the range 62 kernel words satisfy the budget, of which
  39 have F≥V (at most one residual cofactor each, not necessarily a witness).

Neither the finite predicate nor its agreement is a claim of a general exclusion.
B8.12 already reported an orientation filter leaving n=7 using other local tests;
the new contribution is a reproducible residual CRT predicate, with two methods
and an explicit uniqueness condition. A full checkout/project check and an
independent hostile-referee review were not available.

### B8.22 The two-adic upper-block check and n=6

Plain statement: in a doubled solution with t even, write e=v_2(N).
Then e=2v_2(t) is even and positive; N/2^e ≡ 2^e−1 mod 8.
If t is odd, e≥3. Applying the check to the two B8.21 survivors leaves n=7,
where t=6. The larger search that supplies these two indices is a separate
finite computation. The unrestricted conjecture remains open.

Proof idea: cancel the full 2-power from t², and use that every odd square is
1 mod 8. For t odd, t²−1 is divisible by 8.

Proof. If t=2^s u with s≥1 and u odd, t²−1 is odd. Hence e=2s and
N/2^e=u²(2^e u²−1)≡2^e−1 mod 8. If t is odd then t²≡1 mod 8, giving e≥3.
In particular the required odd unit is 3 mod 8 for e=2, and 7 mod 8 for e≥4.
At n=6, N=180=2²·3²·5, e=2. Odd t is impossible; even t requires N/4≡3
mod 8, but 45≡5. At n=7, N=1260=6²(6²−1), so t=6 gives m=71.
The script stops at the two CRT survivors. The written proof has had no
independent review.

**Lean:** [`Brocard.Upper.upper_dyadic_check`](../lean/Brocard/Modular/UpperDyadicCheck.lean) The test is checked on the supplied pair from B8.21. Its search remains a separate computation.

### B8.23 Joint fixed-modulus valuation mass (derived)

Plain statement: fix positive integers h,d, a residue r mod h, a reduced residue s
mod d (gcd(s,d)=1), and 0≤a<b≤1. For N=n!/4, e_p=v_p(N), L=log N, the
asymptotic, as n→∞ through all integers, is

    Σ_{n^a<p≤n^b, p≡s mod d, e_p≡r mod h} e_p log p
      = ((b−a)/(h φ(d)) + o(1)) L.

Only fixed h,d,a,b are asserted; no uniformity for growing moduli, rates or
effective cutoff. For d=1 this is the fixed-modulus portion of A7.5. The proof
below adds the prime residue class. A separate AI reviewer passed the fixed-parameter argument on 2026-12-08.
The analytic argument has no Lean formalization or external specialist review. The statement of L26, Theorem 3, does not directly give this
joint distribution. Ma’s preprint L27, Theorem 1.1, covers the case d=1. Its full text was
read during this review. The following proof treats the prime progression directly.

Proof idea: show cancellation of reciprocal-power phases over primes on a fixed
power band, including a fixed additive linear twist to select a prime progression.
Fourier equidistribution of the fractional parts of n/(h p^j) then determines
the valuation residue. Partial summation converts to logarithmic mass.

**Analytic inputs actually read.** Heath-Brown, *A New k-th Derivative Estimate for
Exponential Sums via Vinogradov's Mean Value*, arXiv:1601.04493v3, Theorem 1
(p. 3), and classical comparison (1) (p. 1), https://arxiv.org/pdf/1601.04493.
Sander L26, pp. 8–14, specifically Lemma 7, Lemma 8 and Theorems 2–3,
https://d-nb.info/1211032906/34. The proof of the required twisted estimate is
given below via the Vaughan decomposition, rather than assuming Sander states
it. Also use the fixed-modulus prime number theorem in arithmetic progressions
(Kedlaya, *Notes on analytic number theory*, §5.4, Theorem 5.10,
https://kskedlaya.org/ant/chapter-5.html), and ordinary partial summation,
Weyl's criterion on a finite-dimensional torus, and Legendre's formula.

**Reduction of weights.** First use v_p(n!) instead of e_p. For every p≤n,
the difference between v_p(n!) and n/p in absolute value is bounded by
1+n/(p(p−1)), by the geometric series for the higher powers. Thus the sum over
all p≤n of the absolute errors weighted by log p is O(n): the prime number
theorem gives Σ log p=O(n) and Σ_p log p/(p(p−1)) converges. This controls the
weight replacement on *any* subset. Changing the valuation at p=2 by −2 can
change its residue class, but its entire weight is O(n), so that does not
affect the asymptotic. Stirling gives L~n log n.

**A fixed power band away from breakpoints.** First take
1/(J+1)<a<b<1/J for a fixed integer J≥1. Then
v_p(n!)=Σ_{i=1}^J floor(n/p^i) throughout the band. Fix an integer vector
(k_1,...,k_J)≠0 and let j be its first nonzero index. Write e(x)=exp(2π i x)
and consider the phase

    f(y)=(n/h) Σ_{i=1}^J k_i y^(−i) + θ y,

where θ is a fixed real number (later ℓ/d). We claim uniformly for
n^a≤X≤Y≤min(2X,n^b),

    Σ_{X<p≤Y} (log p) e(f(p)) = O(X n^(−σ))                 (1)

for some σ>0 depending on the fixed band, h and frequency vector.
Set T=n/X^j. Since j≤J, T≥n^δ with δ=1−bj>0, and T≤n.
The linear term is deliberately retained; its derivatives of order at
least two vanish.

**Derivative corollary.** For a length scale M with n^(a/4)≤M≤C n and
a subinterval of [M,2M], suppose a real smooth g has
|g^(k)| comparable to R M^(−k) with fixed comparison constants,
n^η≪R≪n, where η>0 is fixed. Take a fixed integer k≥3 sufficiently
large that ka/4>2. Heath-Brown's Theorem 1, applied on the translated
subinterval (or to −g if the derivative is negative), gives a sum bounded by

    O(M^(1+ε) [(R M^(−k))^(1/(k(k−1)))
      + M^(−1/(k(k−1))) + R^(−2/(k²(k−1)))]).

Indeed all three expanded terms have nonnegative powers of the interval
length, so in the estimate the length may be replaced by O(M); the last
term then simplifies as displayed. Intervals with at most one integer
are trivial. The derivative sign is constant by the lower bound.
Each bracketed term has a power saving in n; take the fixed ε>0
sufficiently small to absorb M^ε. Hence the sum is O(M n^(−σ_1)),
uniformly also for subintervals, for some σ_1>0. Constants may depend on
a,η,k and the comparison constants. No use is made of a derivative
estimate uniform in k growing with n.

**Vaughan decomposition for (1).** We give the truncated identity to avoid
a boundary assumption on Sander's Lemma 7. Let u=v=floor(X^(1/3)),
μ_1=μ restricted to integers ≤u, μ_2=μ−μ_1, Λ_1=Λ restricted to
integers ≤v, Λ_2=Λ−Λ_1. Here * is Dirichlet convolution, 1 the constant
arithmetic function, and log the arithmetic function log m. From
Λ=μ*log, log=1*Λ and μ*1=the convolution identity, obtain

    Λ=μ_1*log + Λ_1 − μ_1*1*Λ_1 + μ_2*1*Λ_2.

Sum this identity with weight e(f(m)) on X<m≤Y. Λ_1 contributes zero
for large X.

- Type I: the first convolution has outer divisor t≤u; the third can
  be grouped by t≤uv with coefficient of absolute value at most
  Σ_{d|t}Λ(d)=log t. In either case the inner variable z is in a
  subinterval of (X/t,2X/t], with M=X/t≥X^(1/3)≥n^(a/4)
  for large n. For g(z)=f(tz), its k-th derivative is comparable in
  absolute value to T M^(−k): the first nonzero reciprocal-power term
  dominates, each later term being smaller by O(X^(−1)) since all
  frequencies and k are fixed. The twist has no k-th derivative.
  Use the derivative corollary uniformly on inner subintervals, and
  partial summation to remove log z in the first convolution. Summing
  the resulting O((X/t) n^(−σ_1)) bounds with their logarithmic factors
  gives O(X n^(−σ_2)) after absorbing powers of log n.
- Type II: write the last convolution as a sum over m>u, l>v,
  X<ml≤Y with coefficients A_m=Σ_{d|m,d>u}μ(d) and Λ(l).
  (For m≤u this coefficient is zero.) Divide m into dyadic subintervals
  at scale M; l is then at scale W=X/M, up to fixed factors. Both scales
  are at least a constant times X^(1/3), since m>u and l>v, and hence
  both are ≥n^(a/4) for large n. Cauchy–Schwarz in m separates the
  factor Σ|A_m|²≪M(log X)^3. For this bound, |A_m|≤τ(m);
  expanding τ(m)² and counting multiples of lcm(d,e) gives
  O(M Σ_{d,e≤2M} gcd(d,e)/(de))=O(M(log X)^3), using d=ga,e=gb
  with g=gcd(d,e) and the harmonic sum bound.

  In the other factor expand the square over l_1,l_2; their common
  allowed m range is an interval. There are O(W² n^(−δ/2)+W) pairs
  with |l_1−l_2|<W n^(−δ/2), including the diagonal; bound their
  m sum by O(M). For the other pairs put
  g(z)=f(z l_1)−f(z l_2). By the mean value theorem,
  |l_1^(−i)−l_2^(−i)| is comparable to |l_1−l_2| W^(−i−1),
  uniformly for each fixed i. The leading nonzero term j therefore
  dominates its k-th derivative, with size comparable to
  R M^(−k), R=T |l_1−l_2|/W. Higher terms are smaller by O(X^(−1));
  the linear twist again disappears after differentiation.
  We have n^(δ/2)≪R≪n. The derivative corollary supplies an
  O(M n^(−σ_3)) bound on every such inner interval. Since
  |Λ(l)|≤log Y, the expanded square is at most
  O(M W² (log n)² [n^(−δ/2)+W^(−1)+n^(−σ_3)]).
  Taking the square root with the first Cauchy–Schwarz factor gives
  O(X n^(−σ_4)) per dyadic interval; absorb their O(log n) number.

These estimates give a power saving for the von Mangoldt sum. Prime
powers of exponent ≥2 contribute O(sqrt(X)(log X)²), which is absorbable
since X≥n^a. This proves (1) for the stated fixed band. In particular
one does not infer a progression restriction merely from an unrestricted
prime exponential sum; it is the invariance of the higher derivatives
under the linear twist that supplies it here.

**Joint distribution and weighted summation.** Use the exact finite
Fourier identity 1_{p≡s mod d}=d⁻¹ Σ_{ℓ=0}^{d−1} e(ℓ(p−s)/d).
By (1) and partial summation on each dyadic subinterval, the sum of
(log p)/p times e((n/h)Σ k_i/p^i) on the progression in the band
is O(n^(−σ) log n) for each fixed nonzero vector (reduce σ if needed).
The zero frequency sum, divided by log n, tends to (b−a)/φ(d), by
the fixed-progression prime number theorem and partial summation.
Hence the finite positive measures on the J-torus assigning mass
(log p)/(p log n) to the vector ({n/(hp)},...,{n/(hp^J)})
over primes in that band and progression converge weakly to
(b−a)/φ(d) times Haar measure: first check trigonometric polynomials
by the frequency estimates, then continuous functions by uniform
approximation. Boxes, and finite unions of boxes, follow by continuous
upper and lower approximations since their boundaries have Haar
measure zero. This argument requires only fixed frequencies, not
uniform cancellation over a growing Fourier truncation.

For any real x, floor(x) mod h = floor(h {x/h}). The event that
Σ_i floor(h y_i)≡r mod h is a union of half-open grid boxes of
side 1/h; exactly h^(J−1) of the h^J boxes satisfy it. Its Haar
measure is 1/h, even when some vectors happen to land on grid
boundaries (the approximations bound their total mass by a quantity
tending to zero). This proves the claimed weighted limit in the
fixed band, after multiplication by n log n and the O(n) replacement
of weights above. The case h=1 is immediate from the zero frequency.

For a general 0≤a<b≤1, remove an initial power interval [0,ε]
and arbitrarily short neighborhoods of the finitely many breakpoints
1/j above ε, including 1 if necessary, with total removed power-length
at most a constant times ε. The remaining finitely many closed power
intervals lie strictly inside single J-bands. Their proved limits
sum. By the prime number theorem and the same weight replacement,
the total weight of the removed intervals (even without restricting
residue classes or valuations), divided by L, has limsup O(ε).
Let ε→0 *after* taking the limit in n. This establishes the
asymptotic for the entire fixed band, including a=0 and b=1.
No constants from increasingly many bands are asserted to be uniform.

Checks/limitations: the Type II near-diagonal pairs are counted separately
because their derivative amplitude can be too small; the Vaughan
cutoffs leave both inner scales large; additive twists affect neither
high derivative; p=2 is discarded only at O(n) mass cost. The proof
does not apply with a moving progression modulus, a moving band
shrinking to a point, or growing Fourier dimension.

The separate AI review checked the short-interval derivative bound, the truncated
convolution identity, the near-diagonal pair count, the discontinuity set and the
order of the two limits. It also checked the progression by a second route.
Impose ml≡s mod d before Cauchy–Schwarz. Every contributing factor is a unit
modulo d. In Type I the inner variable lies in one progression. In Type II a
pair contributes only if l₁≡l₂ mod d, and its inner variable m then lies in one
progression. On writing m=c+du, the kth derivative gains d^k and the length
scale becomes M/d. The derivative hypothesis keeps the same form, and
M/d≫n^(a/4) for large n because M≫n^(a/3) and d is fixed. The near-diagonal
count can only decrease. The zero frequency still uses the progression PNT.
No new dependence on a growing modulus follows.

### B8.24 Asymptotic dominance of the signed modulus (derived)

Plain statement: define F0 and V as in B8.19 (all forced lower primes
3 mod 4 with odd e, and the half-block product for e≡0 mod 4, respectively).
B8.23 gives

    log F0 = (1/4+o(1)) L,     log V = (1/8+o(1)) L,
    log(F0/V) = (1/8+o(1)) L.

Thus F0>V and even F0²>V³ for all sufficiently large n by B8.23. Moreover, for any fixed power
band (n^a,n^b] with b−a>1/2, its restricted product of forced
odd-exponent primes 3 mod 4 alone exceeds V eventually. For example
the forced primes ≤n^(1/2+η) suffice for any fixed 0<η≤1/2.
This is uniform in the kernel support S, with the same threshold
for all supports at each n (not uniform in η).

Proof idea: apply the fixed-class mass formula with (h,d)=(2,4),
r=1,s=3 for F0, and (h,d)=(4,1),r=0 for twice log V. On a
restricted band the first fraction is (b−a)/4. Subtract the
limits; strict positivity of the resulting constant gives the
dominance. B8.19 then reconstructs at most one positive cofactor
for a fixed support, even with this restricted modulus.

This is a non-effective eventual uniqueness result, not a proof of
nonexistence, not a bound on the number of kernel supports, and not
an unconditional resolution of B8.5. No finite cutoff follows from
the proof as written. The only possible cofactor must still be a
unitary divisor and satisfy the other local and size conditions.
In particular, the CRT signs depend on S, so distinct supports
cannot be identified merely by the fact that their modulus is
the same. A separate AI review checked both exponents and the strict width threshold.

### B8.25 Fixed-band near-saturation of the kernel support (derived)

Plain statement: along any hypothetical sequence of doubled solutions with
n→∞, the omitted even-exponent blocks have total logarithmic weight o(L).
In every fixed band (n^a,n^b] and fixed reduced progression s mod d, the
selected Q blocks (e_p≡2 mod 4) carry
((b−a)/(4 φ(d))+o(1)) L. In particular, for every fixed ε>0,
every sufficiently large doubled solution needs a kernel support of
cardinality at least n^(1−ε).

Proof idea: by B8.23 with h=2,d=1, log E=(1/2+o(1))L.
For a true doubled solution t≥2, log(t²)=L/2+o(1) from
N=t⁴−t². Coprimality gives t²|E, and the log of E/t² is exactly
the weight of omitted even blocks. It is o(L), nonnegative.
All omitted Q blocks in any subfamily contribute at most this
same deficit (the principle of A8.4). Apply B8.23 with h=4,r=2
to the chosen band and progression and subtract the omitted mass.
For 0<ε<1 choose 1−ε<a<b<1. The selected mass in this band
(d=1) is a positive constant times n log n, whereas one block
has weight at most n log n/(p−1)≤2 n^(1−a) log n.
Thus the number of selected primes is ≫n^a≥n^(1−ε) eventually.
For ε≥1 the result follows from any smaller positive ε.

This rules out kernel supports that omit a positive fraction of
logarithmic mass, or have cardinality O(n^γ) for fixed γ<1, as
candidates for sufficiently large solutions. It does NOT prove that
a positive fraction of the terminal primes (n/3,n/2] must be selected:
the entire terminal band has weight O(n)=o(L), which the deficit
could absorb. Nor does an arbitrary lower bound on kernel rank imply
an upper bound on the largest support. B8.5 remains open.
A separate AI review checked the mass deficit and the per-block bound.
The assertion concerns supports arising from solutions.

### B8.26 Finite logarithmic margin (formalized)

Plain statement: for positive real F,V and N>1, if
log F ≥ log N/4−log N/64 and log V ≤ log N/8+log N/64,
then V<F and V³<F².

Proof idea: log N>0; the stated inequalities give
log F−log V≥6 log N/64 and 2log F−3log V≥3 log N/64.
Strict monotonicity of log on positive reals gives both conclusions.

Lean: `Brocard.PrimeMatrix.signed_modulus_margin` in
`lean/Brocard/Modular/SignedModulusMargin.lean`. The Lean statement takes the two log bounds as hypotheses. B8.23 supplies the analytic estimates from which such bounds follow.
The pinned Lean 4.24.0 project compiled; its generated axiom audit reports `propext`, `Classical.choice`, `Quot.sound`.

### B8.27 Exact modulus dominance comparison through n=10000 (computed)

Range: every integer 4≤n≤10000 inclusive, Python 3.13.5.
Command: `python scripts/modular/modulus_dominance.py --through 10000`.
Method A: sieve primes, then independently rebuild F0 and V from
Legendre valuations at every index. Method B: begin at N=4!/4=6,
factor each successive integer by trial division and update the
integer products by dividing out old blocks and multiplying new blocks.
The two methods agree on the full pair (F0,V), not just the comparison,
at every index. All comparisons use exact integers, including F0² vs V³.

Executed local result:
- F0<V at 261 of 9997 indices, last at n=9817.
- F0=V only at n=6.
- F0²<V³ at 1651 indices, last at n=9984.
- The finite tails 9818..10000 and 9985..10000 meet F0≥V and F0²≥V³
  respectively. These endpoints are not bounds beyond the tested range.

In particular the asymptotic argument is not an excuse to assume
dominance from a small numerical cutoff: F0<V still occurs near
the upper end of the scan. The stronger finite comparison is only
a diagnostic for the margin in B8.24/B8.26. This scan does not
test the quartic equation, establish a new solution bound, or
independently verify the analytic proof.

### B8.28 Recovering the omitted cofactor from small primes (derived)

Plain statement: let N=n!/4 for n≥4. Partition its full prime-power blocks
by the parity of e_p=v_p(N). Write E=W² for the product of the even-exponent
blocks and A for the product of the odd-exponent blocks. Thus N=AE and
gcd(A,W)=1. In a doubled solution N=t²(t²−1), the omitted cofactor z=W/t
is a positive unitary divisor of W. For any G|A, G≥1, such that

    E < A G² + G,

the least nonnegative residue E mod G equals z². Consequently that residue
determines the only possible z and t for this index, before choosing any
kernel support. For every sufficiently large n, the criterion holds with a
proper divisor G of A formed from primes up to a cutoff y=n^{o(1)}.
The product G itself can be chosen with log G=o(log N).

Proof idea: each block in t² uses an entire even-exponent block of N.
The unselected blocks form z². Substitution gives the exact identity

    t² = A z² + 1,             E = A z⁴ + z².

Indeed t² and t²−1 are coprime, so t is a unitary divisor of W, and so is
z. Dividing AE=t²(t²−1) by t² gives the first identity. Multiplying it by
z² gives the second. Put r=z². The function x↦A x²+x is strictly increasing
on the nonnegative integers. Under the displayed cutoff r<G, and reducing
E=A r²+r modulo G recovers r. In particular, write R=E mod G and let H be the largest nonnegative integer with A H⁴<E.
A solution requires R to be a positive square z² with z≤H, z|W and
gcd(z,W/z)=1. If H=0, capacity alone excludes the index. The full equality
E=A R²+R would decide the original equation; the residue tests below use
only the stated necessary conditions. Strictness matters in the integer
reconstruction lemma: at E=A G²+G the putative r=G has residue zero.

For the cutoff, order the primes in A by size. Let G(y) be the product of
their full blocks for p≤y and take the least integer y≥1 such that
E<A G(y)²+G(y), whenever it exists. Write L=log N. B8.23 with d=1 and
h=2 gives log E=(1/2+o(1))L and log A=(1/2+o(1))L. For each fixed
0<ε≤1 it also gives log G(n^ε)=(ε/2+o(1))L. Thus A G(n^ε)²>E
eventually, for all n, irrespective of the existence of a solution. The
least cutoff exists and y≤n^ε eventually for each fixed ε. This proves
log y/log n→0. If a last prime p was needed, the preceding product G₋
failed the cutoff, hence G₋≤√(E/A). By Legendre’s formula
e_p log p≤n log(p)/(p−1)≤n log 2. It follows that

    G(y) ≤ 2^n max(1, √(E/A)),          log G(y) = o(L).

Since log A∼L/2, this is a proper divisor eventually. The threshold may
depend on ε. No explicit rate, fixed list of primes, or eventual one-block
criterion follows. The full product E still uses the factorization of N.

**Single prime-power test.** For any full odd-exponent block q=p^e in A
define m=q for odd p or e≤2, and m=q/2 for p=2, e≥3. Then
z≡W or −W mod m. Indeed q divides W²−z² by the identity above, and
p divides neither z nor W. For odd p, only one of W−z,W+z can be
divisible by p. For p=2 the factors are even and one of them is 2
modulo 4, so the other is divisible by 2^(e−1) when e≥3. The cases
e=1,2 follow directly for odd W and z. If H≥1 and m≥2H, the only
possible z is the smaller of W mod m and (−W) mod m. At m=2H the two
representatives coincide if they are at the midpoint. Reject a representative
outside [1,H] or one that fails unitary divisibility. This refinement can
work even when the single block is too small to recover z² directly.

The factor of two in the modulus is necessary. In the integer example t=49,
t²−1=2⁵·3·5², so A=96, W=245 and z=5. Modulo 32 the two residues ±245
are 21 and 11. Folding them modulo 16 recovers 5. This example tests the
block argument independently of whether N is a factorial divided by four.

At n=11, W=360 and A=77. Taking G=77 gives R=9. The only possible
z is 3, which fails since gcd(3,120)=3. At n=7 the proper divisor
G=5 of A=35 gives R=1 and t=6, as required. At n=6, W=6 and A=5,
the same residue 1 passes even though t=6 gives t²(t²−1)=1260
whereas N=180. Thus passing the unitary divisor test can leave a false
candidate. The proof supplies a way to compute a candidate from a proper
subset of the odd blocks. It gives no eventual rejection and leaves B8.5 open.

### B8.29 Integer quotient and remainder for the omitted cofactor (formalized)

Plain statement: take nonnegative integers E,O,D,b,r with b>0, E=br,
EO+b=b², D|O and E<OD²+D. Then E=Or²+r, the remainder on dividing E by
D is r, and the quotient is (O/D)r². In B8.28, b=t², O=A and r=z².

Proof idea: cancel b from b(rO+1)=b². Substitute into E=br and compare
with OD²+D to get r<D. Euclidean division gives both conclusions.

Lean: `Brocard.PrimeMatrix.omitted_cofactor_div_mod` in
`lean/Brocard/Modular/OmittedCofactor.lean`. The declaration takes the
integer factorization as a hypothesis. It compiled with pinned Lean 4.24.0
and `autoImplicit=false`. Importing the compiled module in a fresh process
and running `#print axioms` reported only `propext`. The complete pinned project build and generated axiom
audit also passed. The block factorization
argument, the prime cutoff and the analytic mass estimates are outside this
formal statement.

### B8.30 Finite comparison of omitted-cofactor filters (computed)

For every integer 4≤n≤10000, form N=AW². Exactly 4,135 of the 9,997
indices satisfy W²>A, the necessary capacity test H≥1. The following
counts all use those same 4,135 indices. An uncovered index passes on
to further tests; it is neither a rejection nor a reconstructed candidate.

| Modulus choice | Covered | Covered using a proper divisor of A | Rejected among covered | Candidates among covered | Uncovered |
| --- | ---: | ---: | ---: | ---: | ---: |
| Largest odd-exponent block G, requiring AG²≥E | 2,369 | 2,368 | 2,367 | 2 | 1,766 |
| Largest effective single modulus m, requiring m≥2H | 3,229 | 3,228 | 3,227 | 2 | 906 |
| Shortest ascending-prime prefix G with E<AG²+G | 4,129 | 4,125 | 4,127 | 2 | 6 |

For the second row, “proper” refers to the original prime-power block.
Each row reconstructs z=1 at n=6 and n=7. The prefix leaves six further
indices uncovered, namely 10, 48, 49, 54, 78 and 79. Of the 4,127
prefix rejections, 4,126 remainders are nonsquares and one, at n=11, gives
a square whose root fails unitary divisibility. The largest cutoff prime
used is 2,939, and the longest qualifying prefix has 227 blocks. These are
finite observations. At n=18 the single block 125 illustrates the folded
test: H=11 and the folded residue is 49, outside the allowed range. The
square-residue test on that block has insufficient modulus.

For comparison with B8.21, stopping at 4,000 gives 1,672 capacity passes.
The three choices cover 946, 1,297 and 1,666 respectively. The same six
indices are uncovered by the prefix, and the same two candidates remain.

Reproduce with Python 3.14.6 from the repository root:

    uv run python scripts/modular/omitted_cofactor.py --through 10000 --brute-through 128

One method rebuilds block products by Legendre's formula and tests direct
remainders. The other factors the successive factorial multipliers by trial
division, maintains complete prime blocks, and checks the factorization
against the running factorial. It enumerates the prime-power roots for the
two single-block filters. For the prefix it determines the cutoff from the
largest integer u satisfying Au²+u≤E and independently reconstructs the
residue by the Chinese remainder theorem. Each index has matching
coverage, rejection or candidate, and matching z when present. Through
128 all covered and capacity-rejected cases also agree with exhaustive
unitary-divisor enumeration. The three filters use no kernel enumeration
and do not test the exact equation.

The remaining obstruction is an estimate on these actual remainders:
one needs to show that their positive square roots, when present, fail
unitary divisibility or another necessary condition for all sufficiently
large n. Equidistribution of valuation mass controls the available modulus
but gives no such estimate for E mod G.

### B8.31 One modulus excludes the seven remaining nonsolutions (formalized)

Plain statement: for n in {6,10,48,49,54,78,79}, no integer square equals
n!+1. This resolves the six uncovered indices in B8.30 and its false
candidate n=6.

Proof idea: reduce modulo the prime 457. The table gives the remainder
of n!+1. Each remainder raised to the power 228 is 456 modulo 457.
Euler's criterion therefore excludes a square in every row.

| n | 6 | 10 | 48 | 49 | 54 | 78 | 79 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| (n!+1) mod 457 | 264 | 221 | 250 | 320 | 210 | 132 | 296 |

The table was also checked by enumerating all squared residues modulo
457 and by rebuilding each n! modulo 457 from the complementary product
(n+1)⋯456 using Wilson's theorem.

Lean: `Brocard.PrimeMatrix.omitted_cofactor_exceptions` in
`lean/Brocard/Modular/OmittedCofactorExceptions.lean` concerns exactly
the seven indices displayed. The pinned project build and audit passed. Its
reported axioms are `propext`, `Quot.sound`.

**Finite consequence.** If N=t²(t²−1) then n!+1=(2t²−1)². B8.28 and
the two-method B8.30 scan reduce 4≤n≤10000 to the eight indices
6, 7, 10, 48, 49, 54, 78, 79. The table excludes seven. At n=7,
N=1260=6²(6²−1), giving m=71. The finite-range conclusion combines
the computed scan, the reconstruction proof and the modular check. B8.12
already reported the same doubled-case survivor using an orientation filter.
B8.5 and the unrestricted Brocard–Ramanujan conjecture remain open.

The fixed-width asymptotic, logarithmic-width GRH estimate and individual GRH certificate are recorded in [B3.9–B3.11](B-witness-scales.md).

[Quadratic Jacobi probes and simultaneous gaps](B-quadratic-probes.md)
