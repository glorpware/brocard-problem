# A — Arithmetic reformulations

The integration build verified the scalar Pell lemmas A6.29, A6.33 and A6.36.
Their analytic inputs retain their individual evidence records. Build-availability
notes in the dated branch histories describe those earlier runs.

Notation: a solution has n! + 1 = m². For n ≥ 4 write a = (m − 1)/2 and b = a + 1, so
a·b = n!/4. For an integer x, a **prime-power block** is the full power pᵉ of a prime p
dividing x.

## A1 Consecutive coprime factors

### A1.1 Equivalence with two consecutive factors

Plain statement: for n ≥ 2, n! + 1 = m² holds exactly when n! = 4a(a + 1) and m = 2a + 1
for some natural number a. The two factors a and a + 1 have no common prime.

Proof idea: n! is even for n ≥ 2, so m² is odd and m = 2a + 1. Expanding gives
m² = 4a(a + 1) + 1, so n! = 4a(a + 1). The converse is the same identity read backwards.
Consecutive integers are always coprime.

Lean: `Brocard.solution_iff_consecutive` (with `solution_odd`, `consecutive_coprime`).

## A2–A3 Unitary divisors and prime-power partitions

Because a and a + 1 are coprime, a is a **unitary divisor** of n!/4 (it shares no prime
with the cofactor), and solving the equation means splitting the prime-power blocks of
n!/4 into two products that differ by 1. Example: 7!/4 = 2²·3²·5·7 = 35 · 36.

### A3.1 Each prime-power block goes to one side

Plain statement: if a and b are coprime and a prime power pᵉ divides a·b, then pᵉ
divides a or pᵉ divides b.

Proof idea: p can divide at most one of a and b. If it divides a, then pᵉ is coprime to
b, so pᵉ divides a. Otherwise pᵉ is coprime to a, so pᵉ divides b.

Lean: `Brocard.prime_power_partition`.

### A3.2 Logarithmic partition model (heuristic)

log(b/a) = Σ ±eₚ log p over primes p ≤ n, where eₚ is the exponent of p in n!/4 and the
sign says which side the block is on. A solution needs this signed sum to be about
2/√(n!), while there are only 2^π(n) sign choices (π(n) = number of primes up to n).
This suggests solutions are rare. It is not a proof: arithmetic coincidences are not
ruled out.

### A3.3 Dąbrowski's stronger-looking problem (conjecture)

m² − 1 = p₁^α₁ ⋯ p_r^α_r with every αᵢ > 0, pᵢ the i-th prime, is conjectured to have
exactly 28 solutions. It keeps "all small primes occur" and drops the exact factorial
exponents. Source not read here (L07).

## A4 Chinese remainder lift

### A4.1 The full-modulus congruence forces adjacency

Plain statement: for integers a ≥ 1 and b ≥ 2, if a·b divides b − a − 1 then b = a + 1.

Proof idea: the number b − a − 1 lies strictly between −ab and ab. The only multiple of
ab in that open interval is 0.

Lean: `Brocard.full_modulus_exact`.

### A4.2 R02: an exact mixed-modulus system (heuristic, not refereed)

Let yᵢ = 1 if block i of N = n!/4 lies in b, else 0. For an odd block pᵢ^eᵢ take a
generator g of the units modulo it and discrete logarithms L_ij = log_g(p_j). The
congruence b − a − 1 ≡ 0 modulo that block becomes
Σ_{j≠i} e_j L_ij y_j ≡ (Σ_{j≠i} e_j L_ij − log_g(−1))·yᵢ modulo φ(pᵢ^eᵢ)
(the block at 2 uses the two cyclic parts of its unit group). All rows together give
N | b − a − 1, and A4.1 then gives b = a + 1 once y ≠ 0. The difficulty moves into
solving linear congruences with different moduli in 0/1 unknowns. Not implemented.

### A5 The squarefree kernel of n!

**Plain statement:** Every \(n!\) has a unique expression \(D_n Y_n^2\)
with \(D_n\) squarefree and \(Y_n\) a positive integer.

**Proof idea:** Extract prime squares until no more divide. Modulo two,
the exponent of each prime recovers its exponent in \(D_n\), hence
\(D_n\) is the product of the primes of odd valuation. Positive square
roots give uniqueness of \(Y_n\).

**Lean:** [`Brocard.Kernel.factorial_kernel`](../lean/Brocard/Arithmetic/FactorialKernel.lean)

### A5.1 Size of the squarefree kernel

**Plain statement:** For every nonnegative integer \(n\),
\[
  |\log D_n - n\log 2| \le 16(\log 2)\sqrt n.
\]

**Proof idea:** At \(n>0\), set \(a=\lfloor\sqrt n\rfloor\),
\(b=\lfloor\sqrt a\rfloor\), \(k=\lfloor n/2\rfloor\), and \(M=\binom nk\).
Then \(n!=Mr(k!)^2\), where \(r=1\) for even \(n\) and \(r=k+1\) for
odd \(n\). Thus \(D_n\) is the squarefree part of \(Mr\).

For \(p\le b\), the full block \(p^{v_p(M)}\) is at most \(n\) by the
binomial carry bound. Their product is at most \(n^b\le2^{4a}\), since
\(n<(b+1)^4\) and \(b+1\le 2^b\). For \(b<p\le a\), we have \(p^4>n\)
and the product of these blocks is at most \((\prod_{p\le a}p)^4\le2^{8a}\)
by the elementary primorial bound. Every prime of \(M\) above \(a\)
occurs just once. Each divides \(rD_n\) even if it also divides \(r\).
Consequently
\[
   2^n\le(n+1)M\le(n+1)2^{12a}rD_n,\qquad D_n\le Mr\le 2^n n.
\]
Use \(n+1\le2^{2a}\) and take logarithms. The case \(n=0\) is immediate.
This proof is independent of the historical reference L20, whose
attribution remains unverified here.

**Lean:** [`Brocard.Kernel.factorial_kernel_asymptotic`](../lean/Brocard/Arithmetic/KernelSize.lean)

### A5.2 Recurrence and repeated kernels

The [kernel recurrence](../lean/Brocard/Arithmetic/FactorialKernel.lean) gives \(D_{n+1}=\operatorname{sf}(D_n(n+1))\). The following classification still needs the consecutive-product theorem in Lean. If D_n = D_m with
  m > n, then (n+1)(n+2)⋯m is a square; Erdős–Selfridge (1975, Theorem 1, now read
  for the reviewed A11.5 proof) says a
  product of two or more consecutive integers is never a power, so m = n+1 is a square.
  The second sentence is the same statement as A11.5 (`derived`), where it is proved.

## A6 Pell equation reduction

The equation x² − D·y² = 1 is a **Pell equation**; its positive solutions are the powers
of the **fundamental solution** (x₁, y₁), the smallest one with y₁ > 0.

### A6.1 A solution gives a Pell solution

Plain statement: if n! + 1 = m² and n! = D·y², then (m, y) satisfies m² − D·y² = 1.

Proof idea: substitute D·y² for n! in m² = n! + 1.

Lean: `Brocard.exists_pell_solution`, which returns an element of Mathlib's
`Pell.Solution₁ D`.

So a solution needs (m, Y_n) = (x₁, y₁)^k for some index k ≥ 1; in particular x₁ ≤ √(n!+1)
and y₁ divides Y_n. For the known solutions k = 1, 1, 2 (n = 4, 5, 7).

<a id="a62-logarithmic-bound-on-the-index-heuristic-not-refereed"></a>

### A6.2 Logarithmic bound on the index

**Plain statement:** When \(n\ge1024\) and a positive Pell unit raised
to the \(k\)-th power has second coordinate \(Y_n\) at \(D_n\),
\[
  k \le \frac{\log n-1}{\log 2}+\frac{128\log n}{\sqrt n}.
\]
The error tends to zero uniformly over all such units.

**Proof idea:** For a positive unit \((x,y)\) we have \(x^2\ge D_n\).
By A6.7, \(Y_n\ge x^{k-1}\) for \(k\ge1\), so \(D_n^k\le n!\).
Bound \(\log D_n\) with A5.1 and telescope
\(\log(n!)\le n(\log n-1)+\log n+1\). Since \(16\sqrt n\le n/2\),
first deduce \(k\log 2\le3\log n\). Substitute this in the error
term \(16k\log 2\sqrt n\) to obtain the displayed bound.
The case \(k=1\) remains possible.

**Lean:** [`Brocard.Kernel.pell_index_bound`](../lean/Brocard/Arithmetic/PellIndexBound.lean)

<a id="a63-r05-higher-indices-give-chebyshev-equations-heuristic"></a>

### A6.3 R05 higher indices give Chebyshev equations

**Plain statement:** If d ≥ 2 divides k and t is the x-coordinate of the (k/d)-th Pell solution, then
m = T_d(t) and n! = (t² − 1)·U_{d−1}(t)², where T and U are the Chebyshev polynomials.
For even k, taking d = 2 gives n! = 4t²(t² − 1). Every prime in (n/2, n] must divide t² − 1.

**Proof idea:** The multiplication formulas in the quadratic ring give
the two Chebyshev recurrences, starting with the identity unit and the
intermediate solution. Compare the Pell equations before and after taking
the power. Any prime dividing the factorial just once must divide the
unsquared factor. Whether the
general theorems of Berend and Harmse (L13) apply to these polynomials is unchecked.

**Lean:** [`Brocard.chebyshev_factorial`](../lean/Brocard/Arithmetic/ChebyshevCoordinates.lean)

### A6.4 Q01 (conjecture)

For all sufficiently large n, x₁(D_n) > √(n! + 1). It would imply that there are only
finitely many solutions. It is stronger than needed and may be false (see G5).

### A6.5 Experiment up to n = 1000 (computed)

`scripts/arithmetic/pell_fundamental.py`, results in
`../results/2026-12-06-pell-fundamental/`. Of the 997 values 4 ≤ n ≤ 1000: 977 have a
fundamental solution above the bound, 6 have y₁ not dividing Y_n, 11 have no power with
y = Y_n, and 3 are the known solutions. From n = 29 on, size alone excludes every n.
A second scan with a different stopping test is under "A6.5, continued" below.

## More factorial facts

### A3.4 A prime in the upper half occurs once

Plain statement: a prime p with n/2 < p ≤ n divides n! exactly once.

Proof idea: p is itself one of the factors of n!. The next multiple, 2p, is larger than
n, and p² is too.

Lean: `Brocard.factorial_valuation_one_upper_half`.

### A5.3 Even-exponent blocks carry half the mass (heuristic: source not read)

Let E(n) be the product of the full prime powers pᵉ in n! with e even. Then
log E(n) = (1/2 + o(1))·log n!. The argument splits primes into ranges where Legendre's
formula has a fixed number J of terms and uses Sander's theorem (1992, Theorem 3) on the
joint distribution of the fractional parts of (n/2)/pʲ.

### A5.4 Squarefree parts of the factors (heuristic)

sf(x) is the product of the primes with odd exponent in x. For all large solutions,
sf(a) > n^δ and sf(b) is 1 or > n^δ for an unspecified δ > 0. Otherwise a quadratic
field of small discriminant would have no inert prime in (n/2, n], against the
effective Chebotarev theorem of Thorner and Zaman (2019).

## The Pell index

Notation: a solution is the k-th power of the fundamental solution (t, y₁); k is its
**index**. U_{k−1}(t) is the Chebyshev polynomial with y_k = y₁·U_{k−1}(t).

### A6.6 A shared prime divides the index

Plain statement: let u = t + √(t² − 1). If p divides t² − 1 and also the y-coordinate of
u^k, then p divides k.

Proof idea: modulo p the number under the root vanishes, so the y-coordinate of u^k
reduces to k·t^(k−1). Since t² ≡ 1, t is invertible, hence p divides k.

Lean: `Brocard.shared_divisor_divides_index`.

### A6.7 Growth of Pell powers

Plain statement: for a Pell solution (x, y) with x > 0 and y > 0, the y-coordinate of
its (k+1)-th power is at least x^k.

Proof idea: induction on k, using y_{k+1} = x·y_k + y·x_k and positivity of both terms.

Lean: `Brocard.pell_y_growth`.

### A6.8 A doubled point has a square upper factor

Plain statement: the square of a Pell solution (x, y) has x-coordinate X with
X + 1 = 2x². So (X + 1)/2 is a square.

Proof idea: X = x² + D·y², and D·y² = x² − 1. The solution 7!+1 = 71² is the square of
(6, 1) for D = 35.

Lean: `Brocard.pell_double_upper` (with `seven_is_double`).

### A6.9 Quartic form of the doubled case

Plain statement: n! = 4t²(t² − 1) holds exactly when n! + 1 = (2t² − 1)².

Proof idea: expand the square.

Lean: `Brocard.quartic_iff`.

### A6.10 Last inequality of the index argument

Plain statement: if F ≥ 0, L < 3F and k·F ≤ L, then k ≤ 2.

Proof idea: k ≥ 3 would give k·F ≥ 3F > L. The hard part, L < 3F for large n, is not in
this lemma.

Lean: `Brocard.index_le_two`.

### A6.11 Quotient and remainder test

Plain statement: if E = r + r²·O with r < O, then E divided by O has remainder r and
quotient r².

Proof idea: Euclidean division, since 0 ≤ r < O.

Lean: `Brocard.residual_digits` (converse reconstruction: `residual_reconstruct`).

### A6.12 A negative Pell obstruction

Plain statement: if a prime p ≡ 3 (mod 4) divides D, then x² − D·y² = −1 has no integer
solution.

Proof idea: modulo p the equation reads x² ≡ −1, and −1 is not a square modulo such p.

Lean: `Brocard.negative_pell_of_prime_dvd`.

### A6.13 The companion quartic

Plain statement: assume every n ≥ 7 has a prime p ≡ 3 (mod 4) with n/2 < p ≤ n. Then
n! = 4t²(t² + 1) has no solution. Equivalently, the lower factor a of a solution is
never a square.

Proof idea: p divides n! once (A3.4), so it divides t² + 1 and not t, making −1 a square
modulo p, which is impossible. Values n < 7 are checked directly. The prime theorem
(Breusch 1932, not read here) is a hypothesis of the Lean statement.

Lean: `Brocard.factorial_plus_quartic_of_breusch`.

### A6.14 Large solutions have index 1 or 2 (heuristic, not refereed)

The main result of this part. Put A = t² − 1, so n! = A·U². Growth (A6.7) gives
A^k ≤ n!. Every prime with odd exponent in n! divides A, and by A6.6 its whole block
does unless it divides k. Primes in three ranges of exponents give
log A ≥ (69/200 + o(1))·log n!, more than one third, so k ≤ 2 (A6.10). It rests on
Sander's theorem, gives no numerical bound on n, and neither remaining case is excluded.
Ma's 2026 preprint states a stronger distribution result. A bound k ≤ 6 follows from
Berend–Harmse instead.

### A6.15, A6.17 and A6.18 Related deductions (heuristic)

- A6.15 (unreviewed): x² − D_n·y² = −1 is solvable only for n = 2 and 6.
- A6.17 (unreviewed): a second proof, via primes ≡ ±1 (mod ℓ), that no prime ℓ ≥ 5 divides k.
- A6.18 (unreviewed): the index bound also holds in the full ring of integers; if D ≡ 5 (mod 8) and
  the unit has half-integer coordinates, no large solution can come from that field.

### A6.16 Even index in the integer-coordinate Pell group

**Plain statement:** For $n\ge4$ write $n!=Ds^2$ with $D$ squarefree. Suppose
$m+s\sqrt D$ is the $k$-th power of the positive fundamental norm-one unit in
$\mathbb Z[\sqrt D]$. Then $k$ is even exactly when $(m+1)/2$ is a square.

**Proof idea:** A square of a norm-one unit of first coordinate $t$ has first
coordinate $2t^2-1$. Conversely, if $m+1=2t^2$ then $Ds^2=4t^2(t^2-1)$.
Because $D$ is squarefree, $2t$ divides $s$ by comparing valuations.
The positive unit $t+(s/(2t))\sqrt D$ has norm one and squares to the
original unit. Its exponent in the same Pell group gives half the original
index. This argument concerns the integer-coordinate order throughout.

**Lean:** [Brocard.Orders.even_pell_index](../lean/Brocard/Arithmetic/EvenPellIndex.lean)

### A6.19 Capacity test (heuristic: one method)

If the index is even then t divides a product built from the even-exponent blocks, giving
a bound T_n; the equation needs 4T_n²(T_n² − 1) ≥ n!. This fails for 11,715 of the
19,997 values 4 ≤ n ≤ 20000. It says nothing about the limit.

### A6.20 Doubled case up to n = 10000 (heuristic, scripts removed 2026-12-07)

n! = 4t²(t² − 1) only at n = 7 (t = 6) for 4 ≤ n ≤ 10000: checked by integer square
roots and, independently, by the prime witnesses of B3.3. The quotient-remainder test
A6.11 alone decides all but six values (10, 48, 49, 54, 78, 79).

### A6.21 Fixed-coefficient models (heuristic)

n!/4 = (cu²)(cu² + 1) has finitely many solutions for each fixed c, and
n!/4 = (cu²)(cu² − 1) for each fixed nonsquare c, by the missing-inert-prime argument.

### A6.5, continued (computed)

From n = 29 to 1000 the fundamental solution exceeds √(n! + 1): two scans with different
stopping tests agree (`pell_fundamental.py`, `pell_quotient.py`). The second also
reaches n = 5000 with the same outcome.

## A5, continued

### A5.5 Square classes forced by a prime that occurs once

Plain statement: let b = a + 1 and let the prime p divide the product ab exactly once.
If a = c·u², then −c is a square modulo p. If b = c·u², then c is a square modulo p.

Proof idea: if p divides c, then c is 0 modulo p and there is nothing to prove. Otherwise
p cannot divide c·u², or it would divide u and so divide the product twice. So p divides
the other factor, which turns b = a + 1 into an equation modulo p.

Lean: `Brocard.InertKernel.kernel_square_classes`.

### A5.7 Inert primes up to 16·10⁹ (heuristic, scripts removed 2026-12-07)

For 1001 ≤ n ≤ 16·10⁹ and every squarefree d other than 0 and 1 with |d| ≤ 600, some
prime p with n/2 < p ≤ n has Legendre symbol (d/p) = −1. The range is cut into 41
intervals, each covered by listed primes (407 rows). A generator and an independent
verifier agree.

### A5.6 Both squarefree parts exceed 600 (heuristic: source not read)

For a solution other than the three known ones, sf(a) > 600, and sf(b) is 1 or exceeds
600. Up to n = 1000 by P3, up to 16·10⁹ by A5.5 with A5.7, and beyond by the explicit
estimate of Bennett, Martin, O'Bryant and Rechnitzer for primes in progressions.

## A6, continued

### A6.22 Odd Pell powers share a square class

Plain statement: for solutions u, w of one Pell equation, (x(u) + 1)·(x(u·w²) + 1) is a
square, and the two x-coordinates have the same parity. Here x(·) is the first
coordinate.

Proof idea: both facts are polynomial identities that follow from the norm equations of u
and w. So all odd powers of the fundamental solution have x + 1 in the same square class;
when x₁ is odd, the squarefree parts of (x + 1)/2 agree.

Lean: `Brocard.Descent.trace_odd_power` (with `trace_odd_class`, `trace_odd_parity`).

## A7 The prime exponents of n!

### A7.1 Legendre's formula with a digit error

Plain statement: if n < p^J then (p − 1)·v ≤ n ≤ (p − 1)·(v + J), where v is the
exponent of p in n!.

Proof idea: (p − 1)·v equals n minus the sum of the base-p digits of n, and there are at
most J digits, each at most p − 1.

Lean: `Brocard.Distribution.factorial_digit_bracket`.

### A7.2 One exponent lives in a short interval

Plain statement: if the exponent of p in n! is r, then n < (r + 1)·p and (p − 1)·r ≤ n.

Proof idea: the exponent is at least the number of multiples of p up to n, and Legendre's
formula bounds it above by n/(p − 1).

Lean: `Brocard.Distribution.exact_valuation_interval`.

### A7.3 Large primes

Plain statement: if n < h·(p − 1) and the exponent of p in n! leaves remainder r on
division by h, then it is exactly r.

Proof idea: the exponent is below h, so it equals its own remainder.

Lean: `Brocard.Distribution.large_prime_residue`.

### A7.4 The quantifier step

Plain statement: suppose a property holds for all large n at each fixed modulus h, and
for all large n simultaneously at every h above some H. Then it holds for all large n
simultaneously at every h.

Proof idea: only finitely many moduli lie below H, and finitely many "for all large n"
statements combine.

Lean: `Brocard.Distribution.uniform_from_fixed_and_tail`. The two analytic inputs are
hypotheses.

### A7.5 Uniform distribution of exponent mass (heuristic: written argument, review pending)

Give each prime the weight v_p(n!)·log p. The share of log n! carried by primes in
(n^a, n^b] with v_p(n!) ≡ r (mod h) is (b − a)/h + o(1), uniformly in a, b, h, r. The
error is absolute, with no rate. The argument uses Sander's joint distribution theorem;
for moving h it puts X = n/h and traps the sum of {X/pⁱ} in a shrinking arc. A8.46 and A7.7 now supply the detailed fixed-modulus and uniform-tail derivations from the rechecked Sander theorem. The analytic assembly is still unreviewed.

### A7.6 The three heaviest exponents (heuristic)

Eventually the exponents carrying the most weight are v₂(n!), v₃(n!) and 1, with weights
about n·log 2, n·(log 3)/2 and n/2. So the error in A7.5 cannot be o(1/log n). The
ranking holds for 117 ≤ n ≤ 10000 (one method with sampled cross-checks).

## A8 Next to a solution

### A8.1 Three successive integers

Plain statement: a prime above 2 divides at most one of r, r + 1, r + 2, and for r > 0 its
exponent in r·(r + 1)²·(r + 2) is the sum of the three contributions.

Proof idea: two of the numbers differ by 1 or 2.

Lean: `Brocard.QuarticDepth.three_valuations` (with `at_most_one`).

### A8.2 Odd exponents go to an endpoint

Plain statement: let N = r·(r + 1)²·(r + 2). An odd prime with odd exponent in N does not
divide r + 1; one of r and r + 2 carries its whole power.

Proof idea: the middle factor contributes an even exponent, and by A8.1 only one factor
contributes.

Lean: `Brocard.QuarticDepth.odd_block_on_neighbor`.

### A8.3 Exponent 2 mod 4 in the middle

Plain statement: in the same product, if an odd prime divides r + 1 and has exponent
2 mod 4 in N, then its exponent in r + 1 is odd.

Proof idea: the exponent in N is twice the exponent in r + 1.

Lean: `Brocard.QuarticDepth.two_mod_four_middle`.

### A8.4 Near-saturation passes to subfamilies

Plain statement: let C and B be subfamilies of a finite family E with nonnegative
weights. The weight of B ∩ C is at least the weight of B minus the weight E has outside C.

Proof idea: B splits into the part inside C and a part inside E outside C.

Lean: `Brocard.QuarticDepth.band_mass_lower_bound`.

### A8.5 Neighbor exponents

Plain statement: in N = r·(r + 2), the whole power of an odd prime lies in whichever
factor the prime divides.

Proof idea: an odd prime cannot divide both.

Lean: `Brocard.QuarticDepth.brown_neighbor_valuation`.

### A8.6 A prime 5 mod 8 forbids square neighbors

Plain statement: if n! = r·(r + 2) and a prime p ≡ 5 (mod 8) satisfies n/2 < p ≤ n, then
neither r nor r + 2 is a square.

Proof idea: p divides the product once, so it does not divide the square factor. The
other factor then forces that square to be 2 or −2 modulo p, and both are nonsquares for
p ≡ 5 (mod 8).

Lean: `Brocard.QuarticDepth.factorial_neighbors_not_squares`.

### A8.7 Square neighbors, given the primes

Plain statement: assume every n > 1000 has a prime p ≡ 5 (mod 8) with n/2 < p ≤ n. Then
a solution has a square among m − 1 and m + 1 exactly when (n, m) = (4, 5).

Proof idea: use A8.6 above 1000 and the classification P3 below.

Lean: `Brocard.QuarticDepth.brown_square_neighbor_iff`.

### A8.8 Square neighbors, given two prime bounds

Plain statement: let θ(x) be the sum of log p over primes p ≤ x with p ≡ 5 (mod 8). Assume
|θ(y) − y/4| ≤ 2.072·√x for 1 ≤ y ≤ x ≤ 10¹⁰, and |θ(y) − y/4| ≤ 0.00456·x/4 for 1 ≤ y ≤ x
with x ≥ 10¹⁰ (forms derived from Ramaré and Rumely's bounds; the source has not been
read). Then the conclusion of A8.7 holds.

Proof idea: the bounds make θ(n) > θ(n/2) for n > 1200, so a prime lies in between; 613
covers 1000 < n ≤ 1200.

Lean: `Brocard.ThetaDepth.brown_square_neighbor_of_theta`.

### A8.9–A8.11 Perfect powers (heuristic: sources not read)

- A8.9 (unreviewed): with those published bounds, only (4, 5) has a square neighbor.
- A8.10 (unreviewed): for large solutions neither m − 1 nor m + 1 is a perfect power of any exponent,
  even one varying with n. Exponents dividing a prime's full exponent carry only about
  1/h of the mass (A7.5). No numerical cutoff for odd h.
- A8.11 (unreviewed): at a large doubled solution n! = 4t²(t² − 1), none of t − 1, t, t + 1 is a
  perfect power; each of t ± 1 carries a quarter of the mass in odd exponents. A model
  using only mass and size cannot push the support bound past √n.

### A8.12 Support bounds up to n = 2500 (heuristic, scripts removed 2026-12-07)

For each 4 ≤ n ≤ 2500, the first capacity test and the largest primes forced into the
endpoints and the middle; 1,066 values pass the capacity test, and only n = 7 solves the
quartic.

## A9 Square cofactors: n! = s²(x² − 1)

A precise generalization: s = 1 is the original equation.

### A9.1 Normalizing a shifted square

Plain statement: a² divides n! when 0 < 2a ≤ n. When a² divides F, F + a² is a square z²
exactly when z = a·x with F + a² = a²x².

Proof idea: a and 2a are two factors of n!. For the second, a² divides z², so a divides z.

Lean: `Brocard.Stability.normalize_shift` (with `small_shift_square_dvd`).

### A9.2 The tripled Pell point

Plain statement: the cube of a Pell solution has coordinates (4x³ − 3x, y·(4x² − 1)), and
gcd(A, 4A + 3) = gcd(A, 3).

Proof idea: expand with the norm equation; reduce 4A + 3 modulo A.

Lean: `Brocard.Stability.triple_coordinates` (with `triple_gcd`).

### A9.3 A prime block survives the cofactor

Plain statement: if F = A·(s·u)² and p has the same exponent in u as in k, then the full
power of p in F divides A·(s·k)².

Proof idea: compare exponents term by term. The equality for u is assumed; in the Pell
setting it is expected from Sanna's theorem on Lucas sequences for primes p ≥ 5 that
divide A (not read here).

Lean: `Brocard.Stability.block_dvd` (with `valuation_split`).

### A9.4 High index needs a large cofactor

Plain statement: with L = log n!, B = log s and V = log A, if at least L/2 − e is
bounded by V + 2B and 3V ≤ L − 2B, then B ≥ L/8 − 3e/4.

Proof idea: linear inequalities.

Lean: `Brocard.Stability.triple_cofactor_threshold` (general index: `cofactor_budget`).

### A9.5 Eliminating the cofactor

Plain statement: s²A^k ≤ F, O ≤ A·(s·k)² and D ≤ A give O·D^(k−1) ≤ F·k².

Proof idea: multiply the second bound by A^(k−1) and use the first.

Lean: `Brocard.Stability.eliminate_cofactor`.

### A9.6 All cofactors at n = 10

Plain statement: 10! = s²(x² − 1) with s ≥ 1 and x ≥ 2 holds exactly for
(s, x) = (15, 127) and (240, 8).

Proof idea: s is at most about 1100; the kernel checks a square-root certificate for
each s.

Lean: `Brocard.Stability.normalized_ten`.

### A9.7 Index bounds for any square cofactor

- A9.7 (heuristic: sources not read): for large n, s ≤ (n!)^(1/8 − η) forces index ≤ 2,
  and every cofactor solution has index ≤ (1/(2 log 2) + o(1))·log n. Prime 3 must be
  left out: at t = 4, k = 3 the local formula fails.

### A9.8 Reproduced cofactor enumeration through 35

There are exactly 16 triples with 4 ≤ n ≤ 35, the last
(27, 2668723200, 39101). Indices above 1 occur only at (7, 1, 71) and
(10, 15, 127), both of index 2. Status is restored to `computed`:
`scripts/arithmetic/square_cofactor_scan.py` agrees with direct enumeration
of every square divisor. The latter independent check extends through 50;
A9.18 records the larger two-algorithm scan and its complete stated range.
[Solution table, algorithms and evidence](A-square-cofactor-packing.md#a918-reproducible-finite-enumeration).
The former one-implementation assertion through 5000 is now reproduced
by both complete algorithms in A9.18.

## A8, continued: perfect powers

### A8.13 Power-residue test

Plain statement: let q ≥ 2 be odd, p > 2 a prime with n/2 < p ≤ n, p − 1 = q·d, and p not dividing c. If
2^d and c^d differ modulo p, then for a solution neither m − 1 nor m + 1 has the form c·u^q.

Proof idea: p occurs once in n!, so it cannot divide a factor containing a q-th power; the other
factor then forces c·u^q ≡ ±2, which raising to the power d contradicts.

Lean: `Brocard.OddPowers.brown_exclusion`.

### A8.14 Primes of cyclotomic values

Plain statement: if a prime p divides the k-th cyclotomic polynomial at an integer, then p divides k or
p ≡ 1 (mod k).

Proof idea: otherwise the integer has exact order k modulo p.

Lean: `Brocard.OddPowers.cyclotomic_prime_support`.

### A8.15 Surviving exponents

Plain statement: a nonzero h with no prime factors but 2 and 3, divisible by neither 8 nor 9, divides 12.

Proof idea: its powers of 2 and 3 are at most 4 and 3.

Lean: `Brocard.OddPowers.remaining_exponents`.

### A8.16 The mass inequality

Plain statement: there are no reals with n > 0, α ≥ 0, n(z − 1) ≤ L, αL − 2 ≤ V, V ≤ z +
nU, U ≤ βz + e and n(α + e) + z + 2 < n(α − β)z. The last inequality is the margin; the
others are the bounds relating a cyclotomic factor to the prime mass available to it.

Proof idea: chain the bounds and compare with the margin.

Lean: `Brocard.OddPowers.mass_contradiction`. The analytic
bounds themselves are hypotheses.

### A8.17–A8.19

- A8.17 (heuristic: sources not read): for every solution and u, h ≥ 2, (m − 1)/2 = u^h forces h = 3,
 
  and (m + 1)/2 = u^h forces h to be 2, 3, 4, 6 or 12. A cyclotomic factor of u^h ∓ 1
  needs more prime mass than primes ≡ 1 (mod k) supply; k = 8 is the equal case, settled
  by an explicit constant term. Only exponent 2 occurs in a known solution (36 = 6²).
- A8.18 (heuristic, scripts removed 2026-12-07): for n ≤ 2^256 and 141 pairs (q, c), the
  only case of m ± 1 = c·u^q is 71 + 1 = 9·2³. In particular neither neighbor is a cube in
  that range. A generator and an independent verifier agree.
- A8.19 (heuristic): under GRH the same holds for every n. The pair c = 2, q = 3 is not
  covered and stays open.

## A9, continued: other squares at the same n

### A9.9 Strong divisibility

Plain statement: for the fundamental Pell solution u, the y-coordinate of u^i divides that of u^j
exactly when i divides j.

Proof idea: the powers whose y-coordinate is divisible by a given number form a group, so it
contains the gcd of two indices; y grows strictly.

Lean: `Brocard.Packing.coordinate_dvd_iff`.

### A9.10 A second square must be the next one

Plain statement: write n! = DY² with D squarefree, and suppose (m, Y) is the first or
second power of the fundamental solution of x² − Dy² = 1. If also n! = s²(x² − 1) with s ≥
1 and x ≥ 2, then s = 1 or s·x = m + 1.

Proof idea: s corresponds to a power j of the fundamental solution with j dividing the index.

Lean: `Brocard.Packing.factorial_cofactor_classification`.

### A9.11 Number of representations at a Brown index (earlier route)

- A9.11 (unreviewed): representations n! = s²(x² − 1) at a Brown index correspond to the divisors of
  the Pell index, so by A6.14 there are one or two at large n (7! + 12² = 72²).

The exact arbitrary-index divisor classification is now A9.14. The older
unconditional eventual index restriction still has its original status;
A9.16 gives a separate reviewed result under ordinary abc for every
square-cofactor representation, not just at Brown indices.

### A9.12 Unconditional count of square-cofactor representations

**Plain statement:** Let M(n) count positive pairs (s,x) with x ≥ 2 and
n! = s²(x²−1). Unconditionally,

$$
\limsup_{n\to\infty}\frac{M(n)}{\sqrt{\log n}}
\le\sqrt{\frac{2\zeta(2)\zeta(3)}{\zeta(6)\log2}}
=2.3681287722\ldots.
$$

**Proof idea:** The admissible Pell indices form a finite divisor-closed
set. A9.17 bounds the sum of their totients by
(1/log 2 + o(1)) log n. The kernel estimate log D_n ~ n log 2 is proved
by a fixed-band PNT sandwich, independently of the old A5.1 error term.
Bateman's inverse-totient counting theorem then gives the displayed
limsup bound by sorting totients with multiplicities. The complete
argument passed independent hostile-referee review. The previous
finite bound through 5000 is kept separate from this asymptotic claim.
[Full proof and sources](A-square-cofactor-packing.md#unconditional-asymptotic-count-the-completed-a912-argument).

## A10 Squares near the root m

A lower square distance is s with m = w² + s; an upper one is c with w² = m + c.

**Continuation (10 December 2026).** [A10.51–59](A-signed-square-windows.md)
classify both signs locally under Dirichlet GRH. From n=8, test the primes
through n and just 39200 (both signs) or 288 (upper shifts). These are
the smallest fixed admissible supplements. Special shifts lift unconditionally.

**Arbitrary-depth continuation.** [A10.60–72](A-signed-shift-depth.md)
propose an exact local failure-depth calculus, local densities, a sharp asymptotic
special-shift radius, and a GRH-conditional quadratic window. The two finite
comparisons are computed. The written proofs await independent review. Lean
checks the algebraic norm bridge in A10.72.

**Class-field and mass continuation.** [A10.73–86](A-class-field-shift-obstructions.md) gives a written
unconditional positive linear classification via the ordinary ideal class group,
a signed infinite-place distinction, second-order Wilson frontiers, and forced
factorial-block capacities. Four two-method computations are recorded as
computed. The written proofs await independent review. Lean checks the norm
identities in A10.86.

[Final A10 handoff and verification inventory](../docs/research/A10-closeout.md).

### A10.1 Prime test for a shift

Plain statement: if n! + 1 = m², w² = m + c and p ≤ n is prime, then w² ≡ c − 1 or c + 1 (mod p). So if
neither is a square modulo p, m + c is not a square.

Proof idea: m ≡ ±1 modulo p because p divides n!.

Lean: `Brocard.RootShift.prime_excludes`.

### A10.2 Shifts u² ± 1 pass every smooth modulus

Plain statement: for an integer u ≥ 1, a shift c = u² ± 1 and n ≥ 12u, the congruence (w²
− c)² − 1 ≡ n! has a solution modulo every power of every prime p ≤ n.

Proof idea: u is a simple root of the polynomial, and its slope is small enough to divide into n!,
so the root lifts. Local tests with small primes can never exclude these shifts.

Lean: `Brocard.RootShift.factorial_simple_branch`.

### A10.3 No lower square within 1000

Plain statement: for n ≥ 383 and 2 ≤ s ≤ 1000, a solution m is never w² + s.

Proof idea: for each s a listed modulus up to 383 has no admissible w; the kernel checks the table.

Lean: `Brocard.RootShift.no_small_square_below`.

### A10.4 Norm certificate

Plain statement: if s² − 1 = N + x² with x coprime to N and one of the Jacobi symbols of −s ± 1 at N is
−1, then a solution with m = w² + s has n < N.

Proof idea: some prime of N has both shifted values nonsquare; by A10.1 it exceeds n.

Lean: `Brocard.RootShift.lower_gap_from_norm`.

### A10.5 Budget at a ramified prime

Plain statement: if p has an odd exponent in u and n! = (w² + u)·t with p not dividing t, then the
exponent of p in n! is at most its exponent in u.

Proof idea: w² has even exponent, so the sum's exponent cannot pass the odd one.

Lean: `Brocard.RootShift.ramified_valuation_budget`.

### A10.6 Second digit and Wilson quotient

Plain statement: if m = w² + p + 1 with p dividing w, then n! ≡ 2p (mod p²). For a prime p,
(p + k)!/p ≡ −k! (mod p).

Proof idea: expand m² − 1; apply Wilson's theorem to (p − 1)!.

Lean: `Brocard.RootShift.wilson_tail_quotient`.

### A10.7 m + 3 is no sixth power

Plain statement: for n ≥ 7, m + 3 is not a sixth power.

Proof idea: modulo 7 the two admissible residues are not cubes.

Lean: `Brocard.RootShift.shift_three_not_sixth`.

### A10.8 The companion p + 2

Plain statement: let n! + 1 = m² and m = w² + p + 1 with p + 2 ≤ n, and q a proper prime
divisor of p + 2 modulo which 2 is not a square. Then q has even exponent in p + 2.

Proof idea: an odd exponent would exceed the budget of A10.5.

Lean: `Brocard.RootShift.inert_neighbor_parity`.

### A10.9 Wilson bounds from both ends

Plain statement: let n! + 1 = m² and m = w² + p + 1 with p a prime dividing w, and write n = p + k and
j + k + 1 = p. Then k! ≡ −2 (mod p), p ≤ 2·j! + 1 and p ≤ k! + 2.

Proof idea: reflect Wilson's theorem; p divides a positive number in each case.

Lean: `Brocard.WilsonEdges.brown_edges`.

### A10.10 Spare factors of two

Plain statement: for n ≥ 32 and 0 < a ≤ n, 16·a divides n!.

Proof idea: split into small and large a and use factorial divisibility.

Lean: `Brocard.WilsonEdges.sixteen_mul_dvd`.

### A10.11 The odd part of s − 1

Plain statement: if n! + 1 = m², m = w² + s with s ≥ 2, and 2^(v₂(s−1)+4) and
2^(v₂(s+1)+4) both divide n!, then the odd part of s − 1 is 5 or 7 modulo 8.

Proof idea: m is ±1 to high 2-adic precision, so −s ± 1 behaves like a square there.

Lean: `Brocard.ElementaryGap.brown_lower_oddpart`.

### A10.12 A prime where −2 is not a square

Plain statement: if the odd part of l is 5 or 7 modulo 8, some prime p ≡ 5 or 7 (mod 8) divides l with
odd exponent.

Proof idea: multiply the Jacobi symbol of −2 over the prime factors.

Lean: `Brocard.RootShift.neg_two_legendre_witness`.

### A10.13 The exceptional prime is s − 1

Plain statement: if m = w² + l + 1 with l ≤ n and the odd part of l is 5 or 7 modulo 8, then l is a
prime above n/2, 5 or 7 modulo 8, dividing w.

Proof idea: the prime of A10.12 must exhaust its factorial budget (A10.5), forcing exponent 1.

Lean: `Brocard.RootShift.upper_prime_from_odd_part`.

### A10.14 A cubic range

Plain statement: with 64·l ≤ n³ in place of l ≤ n, some prime p ≡ 5 or 7 (mod 8) above n/2 divides l
exactly once.

Proof idea: exponent 3 or more would make l too large.

Lean: `Brocard.RootShift.large_prime_cubic`.

### A10.15 Shape of a close lower square

Plain statement: let n ≥ 32, n! + 1 = m² and m = w² + s with 2 ≤ s < n. Then s = p + 1 for a prime p
above n/2, p ≡ 5 or 7 (mod 8), with p | w, (n − p)! ≡ −2 (mod p), the bounds of A10.9,
and even exponents in p + 2 for primes where 2 is not a square.

Proof idea: combine A10.8–A10.13.

Lean: `Brocard.LowerGap.lower_square_window`.

### A10.16 Lower squares are far

Plain statement: for n ≥ 32, if n! + 1 = m² and m = w² + s with s ≥ 2, then 2s > n + 2.

Proof idea: below n the distance is p + 1 with p > n/2; at n or above the bound is automatic.

Lean: `Brocard.LowerGap.lower_square_linear`.

The [A10.40–A10.49 continuation](A-chebotarev-window.md) closes the full
window `2<=s<n` under the explicit Dirichlet GRH hypothesis B3.15. Its
all-offset estimate and second proof are in
[the research note](../docs/research/A10-grh-offset-bound.md). These
conditional deductions leave the unconditional A10.16 statement intact.

The [A10.87–A10.96 continuation](A-pollack-witnesses.md) records an
unconditional written eventual subquadratic signed-window classification via
Pollack's weighted character theorem; its numerical onset is not known.
It also excludes nonsquarefree exceptional companions by an elementary
norm argument and extends the finite witness evidence through p=10^8 and
|c|=10^7. The written deductions await an independent referee.

### A10.17–A10.22

- A10.17 (heuristic, scripts removed 2026-12-07): every lower distance 2 … 10⁸ is excluded
  by a prime at most 383, and every upper distance other than u² ± 1 by a prime at most
  379 (for n beyond those).
- A10.18 (heuristic): so a solution with n > 1000 has m − ⌊√m⌋² > max(10⁸, n/2 + 1). The
  distances 0 and 1 use published results (Pollack–Shapiro; Ramaré–Rumely).
- A10.19 (heuristic): a lower distance below n lies between (n + 3 + J)/2 and n + 1 − K,
  with J, K growing like log n / log log n.
- A10.20 (heuristic): for a solution beyond the three known ones none of m + 1 … m + 14 is
  a square; m + 2 is never one.
- A10.21 (heuristic): 981 pairs (n, p) with 1000 < n ≤ 20000 pass the Wilson condition and
  357 also the norm condition. These are candidates of a filter, not solutions.
- A10.22 (heuristic): for other shifts, |c| + 1 grows at least like n^(1/10) by Linnik's
  theorem; under the extended Riemann hypothesis log|c| grows like √n.

A10.23–A10.31 give the [complete exceptional-prime local criterion](A-exceptional-prime-lifting.md),
its finite residue images, singular obstruction depths and a two-method comparison
through n = 100000. The finite counts in A10.21 are reproduced there; its separate
density-zero assertion remains heuristic. Existing A10.1 tests already exclude every
candidate in the new comparison.

A10.32–A10.38 add the [complete companion test and moving norm arguments](A-exceptional-prime-coupling.md).
They force six specified expressions in the exceptional prime to be prime,
and prove n<2t+3 whenever a Brown root is w²+t²−1 with t≥2. The two-method
comparison leaves five necessary-filter pairs through n=100000, all still
excluded by A10.1. The Wilson pair (119191,115781), beyond that range, has least
A10.1 witness 149, so the bound 107 seen through n=100000 does not persist.
A10.23–A10.25, A10.31 and A10.32 are formalized (full Lean build and axiom audit
of 2026-12-09, standard axioms only). The broader classifications and norm
arguments are derived: refereed on 2026-12-09 by a fresh Claude agent (recorded
in the claims database). A10.39 (heuristic, awaits a referee) adds the even half
of the norm family: 4p−1 and 8p−9 would also have to be prime.

## A11 Factorials at n, 2n, 4n, …

### A11.1 Parities are binary digits

Plain statement: for a prime p with T < p², the parity of the exponent of p in ⌊T/2^i⌋! is
the i-th binary digit of ⌊T/p⌋.

Proof idea: that exponent is the quotient of T/2^i by p.

Lean: `Brocard.Dyadic.dyadic_digit`.

### A11.2 All 32 patterns

Plain statement: each of the 32 parity patterns of the exponent of p in 10000!, 20000!, …, 160000!
occurs for some prime p with 2500 < p ≤ 5000.

Proof idea: an explicit prime per pattern, checked with A11.1.

Lean: `Brocard.Dyadic.all_32_profiles`.

### A11.3–A11.5 and the joint-support continuation

- A11.3 now has a reviewed fixed-s proof: each profile carries a
  2^(-s)+o(1) share of complete prime-power block mass, with weight
  v_p(n!) log p and normalization log(n!). The
  [block-mass note](../docs/research/A11-block-mass.md) gives the exact XOR argument
  and a qualitative route from Sander's exponential-sum theorem.
- A11.4 now has a reviewed proof: the squarefree parts of n! and (2n)!
  share primes of total logarithm (3/2·log 2 − π/4)·n + o(n).
  The former growing-pattern clause is stated separately in A11.19, with
  its precise prime-interval input and threshold.
- A11.5 is now a reviewed consequence of Erdős–Selfridge's Theorem 1:
  two factorials a! < b!, for 2 <= a < b, have the same squarefree part
  exactly when b = a + 1 is a square. The source hypotheses and the
  valuation-parity proof are recorded in the
  [A11 continuation](A-dyadic-squarefree.md#a115-equality-of-factorial-squarefree-kernels).

The [A11 continuation](A-dyadic-squarefree.md) proves the fixed-dimensional
profile law, rational constant enclosures, a uniform relative law for growing
dimension, and the two-scale consequences. The [growing-profile note](../docs/research/A11-growing-profiles.md)
gives all-pattern realization without a delta loss and many lower-band prime
witnesses for every nonempty product of selected factorials. Written analytic
proofs, Lean arithmetic lemmas and finite computations have separate statuses.


## A8, continued: normalized cubic neighbors (research iteration 13)

This extension was written and implemented by ChatGPT (GPT-6.2). It addresses A8.17–A8.19
and K19. No novelty or priority claim is made.
A8.20 is the case q = 3 of A8.29–A8.30 (iteration 15), which are formalized; it has no
Lean corollary of its own yet.

### A8.20 Cube and forced linear-factor capacities (heuristic; proof not independently reviewed)

Plain statement: let n ≥ 4, N = n!/4, and e_p = v_p(N). Define

- C = product of p^(e_p) over primes p with 3 dividing e_p;
- D = product of p^(e_p) over primes p ≡ 2 (mod 3) with 3 not dividing e_p.

Empty products are 1, and only primes up to n need be considered. If N = x(x + ε), where
ε ∈ {−1, +1}, x = u³, and u is a positive integer with x + ε > 0, then

    N ≤ 2 C²,       D⁶ ≤ 128 N.

In particular, these are necessary conditions if either normalized Brown neighbor
(m−1)/2 or (m+1)/2 is a cube.

Proof idea: Since gcd(x, x + ε) = 1, each entire prime-power block goes to one side.
The blocks in x have exponent divisible by 3. Thus x divides C. Since x ≥ 1 and
x + ε ≤ 2x, N ≤ 2x² ≤ 2C².

For p appearing in D, p cannot divide x (its exponent in N is not divisible by 3);
hence p^e_p divides u³ + ε. Factor

    u³ + ε = (u + ε)(u² − εu + 1).

The map z ↦ z³ on the nonzero residues modulo p is a bijection for p ≡ 2 (mod 3),
including p = 2, because gcd(3, p−1) = 1. Therefore u ≡ −ε (mod p); the quadratic
factor is 3 modulo p, nonzero since p ≠ 3. The full block p^e_p divides u + ε.
Multiplying these coprime blocks gives D | u + ε and D ≤ u + 1 ≤ 2u. Since N ≥ 6
for n ≥ 4, x = 1 is impossible, so x ≥ 2 and x + ε ≥ x/2. Hence u⁶ = x² ≤ 2N
and D⁶ ≤ 64u⁶ ≤ 128N, as claimed.

The distinction between e_p = v_p(N) and v_p(n!) is essential at p = 2:
e_2 = v_2(n!) − 2. A prime with exponent divisible by 3 need not go to the
cube; a prime with exponent not divisible by 3 must go to the other factor.
The bound D does not include 3 (the quadratic factor can contain 3).
These are one-sided necessary conditions, not sufficient conditions for a solution.

Generalization: for an odd prime q, use C_q with q | e_p,
and D_q with q ∤ e_p and gcd(q,p−1)=1 and p ≠ q. The same proof, factoring
u^q + ε, gives N ≤ 2 C_q² and D_q^(2q) ≤ 2^(2q+1) N. The exclusion of p=q is
necessary because it can divide both factors. Iteration 15 proves this as
A8.29–A8.30 (formalized) and computes it as A8.36.

### A8.21 Cubic capacity scan through 10^6 (computed)

Let S = 64. For every prime p, define l_p = bit_length(p^S) − 1 and h_p = l_p + 1.
Then l_p ≤ S log₂ p < h_p, by exact integer comparisons, including p=2.
For an index n, put

    L = Σ e_p l_p,          H = Σ e_p h_p,
    U = Σ_{3|e_p} e_p h_p,  F = Σ_{p≡2 mod 3, 3∤e_p} e_p l_p.

These satisfy L ≤ S log₂ N ≤ H, S log₂ C ≤ U, F ≤ S log₂ D.
A8.20 implies that a cubic normalized neighbor requires BOTH

    2 U + S ≥ L,           6 F ≤ H + 7 S.

No floating-point logs, tolerances, or probabilistic assumptions enter the scan.
Strict rejection inequalities preserve equality cases.

**Method A:** scripts/arithmetic/cubic_capacity.py sieves smallest prime factors
and factors each successive n. It updates the four sums by exact changes in each
prime's exponent and its membership in C and D. The two powers of 2 are removed
at n=4. The residual indices are checked with exact isqrt(n!+1).

**Method B:** scripts/arithmetic/cubic_intervals.py uses an independent
Eratosthenes sieve, Legendre's formula, and bisection of closed intervals [a,b].
For each prime, its exponent is monotone. An upper bound for the cube contribution
is the largest multiple of 3 at most e_p(b), if it is at least e_p(a), else zero.
For D a lower bound is e_p(a) if p≡2 mod 3 and the entire exponent interval
avoids multiples of 3, else zero. Bounds for N use e_p(a), e_p(b).
For p>sqrt(b), the exponent equals floor(n/p); group primes into intervals on
which this quotient is constant and sum prime log weights via prefix sums.
For the forced contribution it suffices to keep primes for which both endpoint
quotients equal the same nonmultiple of 3. This is conservative, even when
multiple intermediate exponents are possible.

Reject a whole interval if either rejection inequality holds using the bounds;
otherwise bisect. At singleton intervals the bounds agree with the pointwise
method. For each residual index, independently enumerate all subset products
of the prime-power blocks with exponent divisible by 3. These are exactly the
cubic unitary divisors, by unique factorization. Test x(x±1)=N with integer
multiplication. No residual cubic divisor has an adjacent complement.

Reproduction from the repository root:

    python3 scripts/arithmetic/cubic_capacity.py --limit 1000000
    python3 scripts/arithmetic/cubic_intervals.py --limit 1000000

Observed outputs (Python 3.13.5, standard library only):

    cube 225
    linear 17
    both 9 [15, 26, 40, 41, 160, 282, 283, 346, 347]
    residual Brown indices []
    both 9 [15, 26, 40, 41, 160, 282, 283, 346, 347] intervals 8241
    residual cubic indices []

The scan includes all 999,997 indices from 4 through 1,000,000. Neither test is
sufficient alone. Independently checked: direct prime-power products for
4≤n≤500 (497 indices), 200 seeded random short intervals against each of their
singleton bounds, and agreement of the two scans through 5000.
The two full runs agree on the joint survivors and both residual searches are
empty. The summary is small enough to record here; no large dataset was generated.

The computed result is the finite integer check. The mathematical implication
that there is no normalized cubic neighbor in this range uses A8.20, the
case q = 3 of the formalized A8.29–A8.30 (A8.20 has no Lean corollary of its
own and no independent review). No global
cutoff follows, and this is not an extension of the published unrestricted
Brown-number search bound. In particular 4, 5 and 7 are not excluded as Brown
indices; none of their normalized neighbors is a cube.

**Literature/Mathlib leads (not used as evidence):** the existing A7.5 lead,
Ma Yicen's arXiv:2609.37460 abstract, was located; the paper and its constants
were not checked. Mathlib's online documentation
(https://leanprover-community.github.io/mathlib4_docs/Mathlib/Data/Nat/Choose/Factorization.html)
lists Nat.factorization_factorial (Legendre's theorem) and
Nat.sub_one_mul_factorization_factorial. The existing cyclotomic-support lemma
A8.14 is another possible formalization input. No external theorem beyond
elementary arithmetic and Legendre's formula is needed for these finite tests.

**Obstruction and next step:** the combined tests strongly reduce the exceptional
set numerically but their uniform effectiveness is unknown. To get an all-index
theorem, find an effective lower bound on D's mass or an effective upper bound on
C's mass that guarantees a violation of at least one inequality for every n past
an explicit cutoff. The joint dependence of the valuations is crucial. Stating
A8.20 as a Lean corollary (K71) and verifying the interval certificate
independently of Python would be useful before trying to extend the finite range.


## A8, continued: large odd prime exponents (research iteration 14)

Generated by ChatGPT GPT-6.2; no priority or novelty claim. The Lean proofs of this
iteration build in the pinned Lean 4.24.0 project as written (Claude removed lint
warnings in 6a9a7bf) and pass the axiom audit (2026-12-07), so A8.22–A8.25 and
A8.27 are formalized.

Let n≥4, N=n!/4 and e_p=v_p(N). A normalized Brown neighbor is u^q when
N=u^q*v, u≥2, v>0 and v=u^q+1 or v+1=u^q; q is an odd prime. The restriction
u≥2 loses no Brown solution for n≥4 because N≥6 and u=1 gives N≤2.
We write L=ceil(log₂ n) (or any nonnegative integer with n≤2^L).

### A8.22 Coprime-exponent roots modulo a composite modulus

Plain statement: for positive integers M,q with gcd(q,φ(M))=1, if a in Z/MZ
satisfies a^q=1 then a=1.

Proof idea: a is a unit with inverse a^(q−1). Its order divides both q and φ(M);
their gcd is 1. This is equivalent to injectivity of the power map on the unit group.

Lean: `Brocard.LargeExponent.pow_eq_one_of_totient_coprime`.
Uses pinned Mathlib's Nat.Coprime.pow_left_bijective and ZMod.card_units_eq_totient.

### A8.23 Forced linear prime-power blocks

Plain statement: let N=u^q*v with u≥2, v>0 consecutive to u^q and q an odd
prime, and let p be prime with q∤p and q∤(p−1). If q does not divide
e_p=v_p(N), then p^e_p divides u+1 in the orientation v=u^q+1 and divides
u−1 in the orientation v+1=u^q.

Proof idea: the consecutive factors u^q and v are coprime. A prime in u^q
has valuation divisible by q; therefore p cannot divide u and its full
block p^e_p divides v. Here e_p>0, since q divides zero. The totient of
p^e_p is p^(e_p−1)(p−1), coprime to q. In the plus orientation,
(−u)^q≡1 (mod p^e_p), and in the minus orientation, u^q≡1. Apply A8.22.
This handles p=2 as well, without a separate lifting-the-exponent argument.
In particular, the hypothesis holds for any prime p<q. For q=3 it holds
exactly for p≡2 mod 3, which supplies the block-level ingredient of A8.20.

Lean: `Brocard.LargeExponent.forced_linear_block`.

### A8.24 Binary size budget

Plain statement: in the normalized setting, for primes p<q, nonnegative
integers b,L with 2^b≤p and n≤2^L, either q divides e_p or

    2q b e_p ≤ n L + 2q.

Proof idea: if q∤e_p, A8.23 yields p^e_p≤u+1≤2u. Therefore
2^(b e_p)≤2u. The adjacency and v>0 imply u^q≤2v, so
u^(2q)≤2N≤n!≤n^n≤2^(nL). Raising the first inequality to 2q yields
2^(2q b e_p)≤2^(2q+nL), and powers of two are increasing.
No logarithmic approximation, floating point or unproved analytic
input enters this necessary condition. It excludes a pair (n,q)
if q∤e_p and 2q(b e_p−1)>nL. Taking b=floor(log₂ p) is convenient.

Lean: `Brocard.LargeExponent.large_exponent_budget`.

### A8.25 Large-exponent valuation dichotomy

Plain statement: suppose n≥24, n≤2^L, N=n!/4=u^q*v with u≥2,
v>0 consecutive to u^q, q odd prime and q>2L. Then

    q | e_2,   q | e_3,   q | e_5,
    e_2 = 2 e_3 = 4 e_5.

Proof idea: L≥5, hence 2,3,5<q. For p=2,3 take b=1 in A8.24,
and for p=5 take b=2. Legendre's lower bound v_p(n!)≥floor(n/p)
and e_2=v_2(n!)−2 show n+4≤4b e_p at each of these primes for n≥24
(use e_2≥floor(n/2)−2). If q∤e_p, the binary size budget implies
q(n+4)≤4q b e_p≤2nL+4q, hence q≤2L, contradiction.
Thus all three valuations are divisible by q.

For the equalities, let s_p(n) be the base-p digit sum. Legendre gives
e_2=n−s_2(n)−2, 2e_3=n−s_3(n), 4e_5=n−s_5(n).
Since n≤2^L, s_2(n)≤L+1 and s_3(n)≤2L (as n<3^L).
Also n<5^ceil(L/2), so s_5(n)≤4ceil(L/2)≤2L+2.
All digit sums are nonnegative. It follows that
n−e_2 lies in [2,L+3], n−2e_3 lies in [0,2L], and n−4e_5 lies in
[0,2L+2]. Because L≥5, the two differences e_2−2e_3 and e_2−4e_5
have absolute value at most 2L. Both are divisible by q>2L and so vanish.
This uses the digit bracket already in A7.1. The conclusion is necessary,
not sufficient; the coincidence can occur for actual factorial valuations.

Lean: `Brocard.LargeExponent.large_exponent_dichotomy`.
The statement explicitly includes the normalized equation and all hypotheses.

### A8.26 Large-exponent filter through 10^7 (computed)

For each n≥24 put L=(n−1).bit_length() (exact ceil(log₂ n)).
Method A recomputes Legendre valuations at 2,3,5, keeps e_2=2e_3=4e_5,
trial-factors e_5 and retains prime q>2L. Method B increments valuations
by factoring each index at 2,3,5, uses the gcd (without imposing the
equalities), and factors that gcd via an independent smallest-prime-factor
sieve. The complete lists agree, not just their lengths.

For each remaining pair apply A8.24 at p=7,11,13,17, with b=floor(log₂ p).
Method A computes each valuation by Legendre division. Method B counts
multiples of each p-power between consecutive candidate indices, with
no floating-point operations. Both filter counts agree and both final
sets are empty. The direct computation of the two scans was run under
Python 3.13.5; no added dependencies.

    python3 scripts/arithmetic/large_exponents.py --limit 1000000
    python3 scripts/arithmetic/large_exponents.py --limit 10000000

Observed counts:

| upper n | valuation-ratio indices | pairs (n,q) | distinct candidate n | after 7 | after 11 | after 13 | after 17 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1,000,000 | 13,201 | 15,100 | 12,580 | 765 | 8 | 1 | 0 |
| 10,000,000 | 79,662 | 101,335 | 78,127 | 3,789 | 39 | 3 | 0 |

The largest candidate q before the four additional filters was 249,721
at 10^6 and 2,498,521 at 10^7. The first pairs are (142,17), (143,17),
(154,37), (170,41), (178,43), (179,43). These are candidates, not Brown solutions.
No full factorials were constructed.

Thus the finite integer check, together with the formalized
implications A8.24–A8.25, excludes all normalized odd-prime-power
neighbors with q>2ceil(log₂ n) over 24≤n≤10^7. It does NOT exclude smaller
prime exponents, certify a global cutoff, or solve the unrestricted conjecture.
The computed status refers to the integer enumeration only.

### A8.27 Cubic capacity: size inequalities from divisibility

Plain statement: suppose N=u³v, u≥2, v>0 consecutive to u³, C>0,
u³|C and D|u+1 or D|u−1. Then N≤2C² and D⁶≤128N.

Proof idea: u³≤C, v≤2u³, u³≤2v and D≤u+1≤2u.
Thus N≤2(u³)²≤2C² and D⁶≤64u⁶≤128N.

Lean: `Brocard.LargeExponent.cubic_capacity_core`.
This is the numeric core of A8.20. A8.23 supplies its forced-block result.
This theorem has no bridge from the prime-power products C and D to its two
divisibility hypotheses; A8.28–A8.30 supply that bridge in general form, but
A8.20 has no Lean corollary of its own yet.

**Literature and scope.** Ma Yicen's research draft, arXiv:2609.37460,
Theorem 1.1, states a qualitative fixed-modulus weighted equidistribution
asymptotic (the statement and portions of its proof were retrieved; not
independently verified here). It does not give a checked effective cutoff,
nor is its fixed-parameter error a uniform estimate for growing q.
The present argument avoids that analytic input. Relevant pinned Mathlib
declarations were read from v4.24.0 source, including the group power map,
Euler totient, natural number factorization, factorial upper bound and
the Legendre digit bracket.

**Next direction.** Extend the large-exponent obstruction using
more small primes and digit-sum coincidences; then address the
remaining odd exponents q≤2L through capacity and local root constraints.
The important unresolved analytical step is uniform control as n grows,
not just a longer finite scan.


## A8, continued: cyclotomic capacity and a uniform exponent bound (iteration 15)

ChatGPT GPT-6.2 generated the mathematical derivations, programs and Lean proofs.
No priority or novelty claim is made. The eight Lean files build in the pinned
project after proof repairs by Claude in 6a9a7bf (statements unchanged) and pass
the axiom audit (2026-12-07), so A8.28–A8.35 are formalized.

Notation: n≥4, N=n!/4, e_p=v_p(N); N=u^q v with u≥2 and v>0 consecutive to u^q.
For odd prime q, define

    C_q = product over q | e_p of p^e_p,
    D_q = product over p ≠ q, q ∤ (p−1), q ∤ e_p of p^e_p,
    B_q = product over p=q or q | (p−1) of p^e_p.

Products only use positive prime valuations (zero exponents contribute 1).
Always subtract two from the 2-adic valuation of n!. The three capacities
are different constraints, not independent random events.

### A8.28 Masked prime-power block capacity

Plain statement: for any natural N and decidable predicate P, the product
of its selected prime-power blocks is nonzero and its factorization is
exactly the factorization of N filtered by P.

Proof idea: every member of the filtered support is prime. Mathlib's
Nat.prod_pow_factorization_eq_self reconstructs that filtered factorization.
Use Finsupp.filter and the usual positive prime-power products. This gives
the previously missing prime-product bridge of A8.20 in Lean.

Lean: `Brocard.OddCapacity.block_capacity_factorization`.

### A8.29 General power capacity

Plain statement: if N=u^q*v, u≥2, q>0, v>0 consecutive to u^q, then N≤2C_q².

Proof idea: coprime adjacent factors imply every block in u^q is an entire
block of N, and its exponent is divisible by q. Thus u^q divides C_q.
The adjacent factor is at most 2u^q, so N≤2u^(2q)≤2C_q².
This bound applies even before restricting q to be odd or prime.

Lean: `Brocard.OddCapacity.odd_power_capacity`.

### A8.30 General forced linear capacity

Plain statement: for odd prime q in the normalized setting,
D_q^(2q)≤2^(2q+1)N.

Proof idea: A8.23 forces each selected block to divide u+1 for v=u^q+1,
or u−1 for v=u^q−1. By prime-factorization comparison their product
divides the same linear factor, so D_q≤2u. Since v≥u^q/2,
u^(2q)≤2N. Combine. This includes the D part of A8.20 at q=3.
The Lean bridge uses A8.28 and the forced-block theorem A8.23.

Lean: `Brocard.OddCapacity.odd_linear_capacity`.

### A8.31 Cyclotomic capacity inequality

Plain statement: for odd prime q in the normalized setting,

    N^(q−1) ≤ 2^(3q−1) B_q^(2q).

Proof idea: put F=(u^q+1)/(u+1)=Φ_q(−u) in the plus orientation,
or F=(u^q−1)/(u−1)=Φ_q(u) in the minus orientation. These are positive
integers dividing v. By A8.14, every prime divisor p of F is either q
or congruent to 1 modulo q. Thus F divides B_q, even if some allowed
blocks are actually allocated to u^q or the linear factor; using the
whole capacity is a conservative upper bound.

For the plus orientation, (u+1)F=u^q+1≥u^q and u+1≤2u, so
u^(q−1)≤2F. In the minus orientation, (u−1)u^(q−1)≤u^q−1 because
u^(q−1)≥1, so u^(q−1)≤F. In both cases u^(q−1)≤2B_q.
Also N≤2u^(2q). Raise to q−1 and substitute the former bound.
The exponent of the constant is (q−1)+2q=3q−1. No p-adic bound at q
or analytic distribution theorem is needed.

Lean: `Brocard.OddCapacity.cyclotomic_capacity`.

### A8.32 Dyadic weighted-sum bound

Plain statement: for f(i) a nonnegative integer with (i+1)f(i)≤n for all i,
if m<2^k then sum over 0≤i<m of f(i)≤nk.

Proof idea: for each r=0,...,k−1 group the positive indices j=i+1 in
[2^r,2^(r+1)−1]. There are at most 2^r terms and f(j−1)≤n/2^r,
so each shell contributes at most n. The same proof gives
sum_{j=1}^m 1/j≤k, including m=0. The Lean proof uses induction on k.

Lean: `Brocard.OddCapacity.dyadic_sum_bound`.

### A8.33 Dyadic factorial lower bound

Plain statement: if 2^(t+3)≤n, then 2^(n(t+1)+3)≤n!.

Proof idea: set a=2^(t+3). At a=8, 8!≥2^11. Induct on t:
(2a)!≥a! a^a, and the proposed powers multiply to
2^(a(t+1)+3 + a(t+3))=2^((2a)(t+2)+3).
For n=a+j, n!≥a! a^j≥2^(a(t+1)+3+(t+3)j)≥2^(n(t+1)+3).
This is a coarse integer bound; it avoids Stirling errors entirely.

Lean: `Brocard.OddCapacity.factorial_dyadic_lower`.

### A8.34 Elementary upper bound for cyclotomic capacity

Plain statement: if n!=4N, q≤n is an odd prime, L≥4 and n≤2^L, then

    B_q^(2q) ≤ 2^(n L (L+1)).

Proof idea: Legendre gives (p−1)e_p≤n. Every prime p≡1 (mod q)
has p=2qj+1 for a positive integer j: p≠2 (q≥3), so p−1 even
and its quotient by odd q is even. For all j≥1 put
f(j−1)=2q e_(2qj+1), defining the valuation at composite indices to
be zero as in Nat.factorization. Then j f(j−1)≤n (Legendre when
2qj+1 is prime, trivial otherwise). Only j≤M=floor((n−1)/(2q))
can contribute. M<2^(L−2) since q≥3 and n≤2^L. A8.32 gives
sum f≤n(L−2). The possible additional prime q has
2q e_q≤3n because 2q≤3(q−1). Every prime in the capacity is ≤n≤2^L.
Raise each prime-power block to 2q, bound its base by 2^L, and
sum the exponents. The total exponent is at most
L(3n+n(L−2))=nL(L+1). The bound even overcounts composite candidates,
which have zero factorization. It is unconditional and does not use
Brun–Titchmarsh or primes in progressions.

Lean: `Brocard.OddCapacity.progression_capacity_upper`.

### A8.35 Uniform elementary bound on odd exponents

Plain statement: let n!=4N=u^q*v*4, u≥2, v>0 consecutive to u^q,
q an odd prime, L≥4 and 2^(L−1)≤n≤2^L. Then

    (q−1)(L−3) ≤ L(L+1)+2,
    and if L≥8 then q≤2L.

Dividing by L−3 gives q ≤ L+5+14/(L−3); the Lean theorem states only
the two displayed conclusions.

Proof idea: a prime p dividing u exists since u≥2. The block p^q
divides N and n!, so q≤v_p(n!)≤n/(p−1)≤n. With t=L−4,
A8.33 yields 2^(n(L−3)+3)≤n!=4N, hence
2^(n(L−3)+1)≤N. Apply A8.31 and A8.34:

    2^((n(L−3)+1)(q−1)) ≤ N^(q−1)
       ≤ 2^(3q−1) B_q^(2q)
       ≤ 2^(3q−1+nL(L+1)).

Comparing exponents and using q≤n gives
n(q−1)(L−3)≤nL(L+1)+2q≤n(L(L+1)+2).
Cancel positive n. Divide by positive L−3 and simplify. If L≥8,
(L−5)(L−3)≥15>14, giving the last conclusion. In particular with
L=ceil(log₂ n), this is a global necessary bound for every n>8,
and gives q≤2L for every n>128. It replaces the need for the finite
large-exponent scan A8.26 over those indices; the proof is formalized
and uses no prime statistics. For n≤128
the finite all-exponent scan below suffices. The unrestricted Brown
problem and the smaller odd exponents remain open beyond the checked
range. No conclusion is drawn here about pure powers of two.

Lean: `Brocard.OddCapacity.uniform_odd_exponent`.
The file states the exact integer inequality and its q≤2L corollary.

### A8.36 All odd-prime exponents screened through 10^6 (computed)

Use S=64, l_p=bit_length(p^S)−1 and h_p=l_p+1. As in A8.21, the
lower and upper log₂ N bounds are L0=Σ e_p l_p and H0=Σ e_p h_p.
For each odd prime q, use U_q=Σ_{q|e_p} e_p h_p, F_q=Σ over the
D mask of e_p l_p, and E_q=Σ over the B mask of e_p h_p.
A8.29–A8.31 imply the three conservative integer tests

    2 U_q + S ≥ L0,
    2q F_q ≤ H0 + (2q+1) S,
    2q(E_q+S) ≥ (q−1)(L0−S).

No artificial exponent cutoff is used. If C_q=1 then N≥6 makes
the first inequality impossible, so only odd prime divisors of
positive valuations e_p need be considered. Method A factors
each index with a smallest-prime-factor sieve. When an exponent
changes it updates exactly the odd prime divisors of its old and
new values. Only previously active or newly touched q need be
checked: log lower bound L0 increases and an untouched capacity
cannot turn from rejected to accepted. Start at n=4 with the exact
2-adic correction.

Method B independently sieves primes and largest odd prime factors.
For a fixed p, valuation e_p(n!) equals k+v_p(k!) on each plateau
kp≤n<(k+1)p. Emit start/end events for all odd prime factors of
each positive corrected exponent, then sort and sweep events by q.
Construct L0 independently by counting prime-power multiples and
prefix sums. Between events the capacity is constant, while L0
is nondecreasing. Binary search gives all indices satisfying the
first inequality in the plateau. Both methods agree on the entire
list of (n,q) pairs, not just totals.

For the remaining pairs, method A recomputes Legendre valuations
directly and tests D and B. Method B uses independent grouped
single-quotient intervals for p>sqrt(n) and prime prefix sums,
with separate residue-class sums. Both lists agree. For joint
survivors, exact isqrt(n!+1) and independent enumeration of
all q-th-power unitary divisors produce empty residual lists.

Reproduction from root (standard library only):

    python3 scripts/arithmetic/odd_capacity.py --limit 1000000

Observed output, Python 3.13.5 (full run of both methods, exit 0):

    range 4 1000000
    power capacity candidates 227 {3: 225, 5: 2}
    largest candidate index 882902
    noncubic candidates [(35, 5), (63, 5)]
    linear survivors 9
    cyclotomic survivors 225
    joint survivors 9 [(15, 3), (26, 3), (40, 3), (41, 3), (160, 3), (282, 3), (283, 3), (346, 3), (347, 3)]
    residual Brown and power hits ([], [])

Elapsed 28.07 s, peak RSS 1,497,752 KB in the execution container.
The two q=5 survivors fail each of the additional tests separately.
No q≥7 survives even the power capacity test. The complete result
is independent of the previous large-exponent dichotomy.
An additional direct trial-factorization reference for n=4..100
agreed on all power-capacity pairs. Exact integer checks of
A8.33/A8.34 (2^(n(L−3)+1)≤N and B_q^(2q)≤2^(nL(L+1))) passed
for every odd prime q≤n at n=9..300, 10,076 pairs. The finite
integer computation is recorded as computed; the implication
that there is no normalized odd-prime-power Brown neighbor in
the checked range depends on the arithmetic proofs A8.29–A8.31,
which are formalized.

**Literature search / next steps.** Public search located the abstract
of Schlage-Puchta, The exponents in the prime decomposition of factorials,
and Howe et al., Joint distribution of factorial units and valuations
in translated intervals (2026, AI-assisted preprint). Neither was used
as mathematical evidence; no result about fixed sets of primes is treated
as a uniform theorem over growing primes or q. The elementary proof
above instead uses the pinned Mathlib factorization, cyclotomic support,
factorial growth and finite-product declarations and has no external
analytic input. Next, improve the uniform q bound
using weighted dyadic shells or stronger prime-counting bounds, and
attack the remaining q≤2L (especially q=3) for all n. The computation
does not close the gap to an effective global cubic exclusion.


## A8, continued: explicit absolute odd-exponent exclusion (iteration 16)

ChatGPT GPT-6.2 generated the derivations, computations and Lean proofs.
This strengthens the evidence for the previously heuristic classification
A8.17; no priority or novelty claim is made. Read local AGENTS.md, A7/A8
digests, earlier capacity arguments, and relevant pinned Mathlib 4.24.0
declarations. The seven Lean files below build in the pinned project after
proof repairs by Claude in 6a9a7bf (statements unchanged) and pass the axiom
audit (2026-12-07), so A8.38–A8.44 are formalized. The written
derivation A8.45 is not independently refereed and remains heuristic. The published estimates
are unconditional (finite zero-verification in the source is not an
assumption of full GRH).

Notation: n≥4, N=n!/4, N=u^q v where u≥2, v>0 and v=u^q±1,
q an odd prime; e_p=v_p(N). B=B_q(n) is the A8.31 capacity over
p=q or p≡1 (mod q). In this section log means natural logarithm.
Write ℓ=log n and M=log B/n. We prove an explicit cutoff for q≥5
without using the previous logarithmic exponent bound A8.35.

### A8.37 Exact small-prime reciprocal sum certificates (computed)

Plain statement: for q=5,7,11,13, let A_q be the sum of log p/(p−1)
over primes p≤1024 satisfying p=q or p≡1 (mod q). Then A_q<9/5.

Method A: enumerate primes by Eratosthenes and bound log p by
(7/10) bit_length(p), since log 2<7/10 and p<2^bit_length(p).
Method B: enumerate the progression and primality by trial division;
for p=2^k r with 1≤r<2, write log p=k log 2+log r.
For z=(r−1)/(r+1), use
log((1+z)/(1−z))=2 sum_{j≥0} z^(2j+1)/(2j+1).
The first 12 terms bound it below; adding
2 z^25/(25(1−z²)) bounds it above. The same series at z=1/3
bounds log 2. All computations and decisions use fractions, not
floating point; displayed decimal values are only summaries.
Both prime lists and selected sets agree.

    python3 scripts/arithmetic/explicit_exponents.py

Observed output (Python 3.13.5, standard library only):

    q primes binary-upper series-upper (display only)
    5 42 1.769399997 1.541206096
    7 30 1.050569670 0.981547897
    11 19 0.758279675 0.676394983
    13 14 0.562015352 0.514818900
    minimum small-q margin 37/100
    minimum scaled large-q margin 6
    partial-summation identity checks 1692
    PASS

The script also certifies 2/3<log 2<7/10 and 19 log 2>13;
the rational numerical constants in the following estimates;
and the discrete partial-summation identity by exact comparison
on 1692 synthetic finite weighted sums. Those samples are tests,
not a proof of the identity or of an analytic number-theory result.

### A8.38 Lean rational small-prime certificate

Plain statement: for q in {5,7,11,13}, the exact rational sum over
the primes p≤1024 with p=q or p≡1 (mod q) of 7(floor(log₂ p)+1)/(10(p−1))
is less than 9/5.

Proof idea: finite prime enumeration and exact rational comparison
(the first method of A8.37). Nat.log 2 p + 1 is the binary length
of every positive p. The Lean proof rewrites Nat.log 2 into a structural
halving count and primality into trial division by the primes up to 31
(exact below 1024), then lets the kernel evaluate the rational sum with
`decide +kernel`. Unlike `native_decide`, this adds no axiom.

Lean: `Brocard.OddCapacity.low_prime_rational_certificate`.

### A8.39 Normalized factorial logarithmic lower bound

Plain statement: for n≥2 with n!=4N, log N≥n(log n−2).

Proof idea: summing log k over k=1,...,n is at least the integral
of log t from 1 to n, namely n log n−n+1. Subtract log 4<2
to get the claimed weaker bound. The Lean proof instead proves
log(n!)≥n(log n−1) by induction: the increment inequality is
n log((n+1)/n)≤1, which follows from log x≤x−1 for x>0.
Then subtract log 4≤2≤n.

Lean: `Brocard.OddCapacity.normalized_factorial_log_lower`.

### A8.40 Cyclotomic capacity logarithmic majorant

Plain statement: if n>0 and n!=4N, then
log B_q(n)/n ≤ sum_{p≤n, p=q or p≡1 mod q} log p/(p−1),
where the sum is over primes only.

Proof idea: Legendre gives e_p≤v_p(n!)≤n/(p−1) for each prime
p; the factorization support of N consists only of primes≤n.
Expand the logarithm of the selected prime-power product,
apply the bound termwise, and use nonnegativity to enlarge
the support to all allowed primes up to n.

Lean: `Brocard.OddCapacity.cyclotomic_log_mass`.

### A8.41 One weighted prefix step

Plain statement: let r>0, α,β≥0 and P≤αr+β√r. Then

    P/r − P/(r+1) ≤ α(log(r+1)−log r)
                      + 2β(1/√r−1/√(r+1)).

Proof idea: the left side is P/(r(r+1)), at most
α/(r+1)+β/(√r(r+1)). The logarithm difference is at least
1/(r+1) by log(r/(r+1))≤r/(r+1)−1.
For the square-root term, put s=√r and t=√(r+1).
Then (t−s)(t+s)=1 and 2t≥t+s, so
1/(s t²)≤2(t−s)/(s t)=2(1/s−1/t).
Combine with α,β≥0.

Lean: `Brocard.OddCapacity.weighted_prefix_step`.

### A8.42 Discrete weighted tail transfer

Plain statement: let w(i)≥0, m≥1 and α,β≥0.
Write P(j)=sum_{0≤i≤j} w(i), with P(j)≤αj+β√j for all j≥m.
Then for any integer n≥m,

    sum_{m<i≤n} w(i)/i ≤ α(1+log n−log m)+2β/√m.

Proof idea: exact partial summation gives

    sum_{m<i≤n} w(i)/i =
      P(n)/n − P(m)/m + sum_{k=m}^{n−1} P(k)/(k(k+1)).

This identity follows by telescoping or induction. Drop the
nonpositive term −P(m)/m. Apply A8.41 to each term, telescope,
and bound P(n)/n≤α+β/√n. The residual square-root term is
−β/√n≤0. This discrete proof avoids integration of step
functions. The Lean proof establishes the same result with n=m+k
using induction on k and the potential T(k)−P(m+k)/(m+k).

Consequently, if m>1, replacing 1/i by 1/(i−1) for i>m
costs at most the factor m/(m−1), since i/(i−1) decreases
for i>1. This last comparison and the application to concrete
progression weights are written, not yet wired into the Lean
main theorem.

Lean: `Brocard.OddCapacity.weighted_tail_bound`.

### A8.43 Explicit exponent exclusion margins

Plain statement: let q,n,ℓ,M be real, q≥5, n≥200, q≤n,
ℓ≥13, q≤13 or q≥17, and

    (q−1)(ℓ−2) ≤ (3q−1)/n + 2qM.

There is a contradiction if M≤13ℓ/50+16/25 when q≤13,
and (q−1)M≤2q+(41/10)(ℓ−3) when q≥17.

Proof idea: for the small range, divide the lower inequality
by 2q. Since (q−1)/(2q)≥2/5 and (3q−1)/(2qn)<3/(2n)≤1/100,
M≥(2/5)(ℓ−2)−1/100. Subtract the proposed upper bound.
The positive gap is 37/100+(7/50)(ℓ−13).

For the large range multiply the lower bound by (q−1)/(2q).
Since (q−1)^2/(2q)≥(q−2)/2 and
(q−1)(3q−1)/(2qn)≤3/2 (q≤n), we get

    (q−1)M ≥ (q−2)(ℓ−2)/2 − 3/2.

Subtract its upper bound. With a=q−17≥0 and b=ℓ−13≥0
the gap is exactly 6+7a/2+17b/5+ab/2>0.

Lean: `Brocard.OddCapacity.explicit_exponent_margin`.
The two mass upper bounds are explicit hypotheses.

### A8.44 Odd exponent 3 given explicit mass upper bounds

Plain statement: if n≥10^6, n!=4N, N=u^q v, u≥2,
v>0 consecutive to u^q, q an odd prime, and the two
mass upper bounds of A8.43 hold for M=log B_q(n)/n in their
respective ranges, then q=3.

Proof idea: a prime p divides u, hence p^q|n!, so q≤n by
Legendre's bound. Also log n≥19 log 2>13. By A8.31,
N^(q−1)≤2^(3q−1)B^(2q). Take logarithms, divide by n,
apply A8.39 and log 2<1 to get the lower inequality in A8.43.
An odd prime different from 3 is at least 5 and either at
most 13 or at least 17 (14,15,16 are composite). Apply A8.43.

Lean: `Brocard.OddCapacity.explicit_odd_prime_bound`.
This theorem is CONDITIONAL on the two analytic mass upper
bounds, not on GRH. A8.45 below supplies the written assembly
of those bounds from published results; that assembly and
the combination with the finite scan are not fully formalized.

### A8.45 Effective global exclusion of odd prime exponents at least five

Plain statement: for every n≥4, if n!+1=m² and either normalized
neighbor (m−1)/2 or (m+1)/2 is u^q, u≥2 and q an odd prime,
then q=3. Written proof, with an explicit finite computation;
not independently refereed or Lean-verified. This is the odd
prime part of the earlier proposed classification A8.17, not
a claim of a previously unknown theorem.

Published inputs, statements inspected in this run:

1. Ramaré and Rumely (1996), Primes in arithmetic progressions,
   Math. Comp. 65, 397–425, Theorems 1 and 2, p. 398 (PDF
   https://ramare-olivier.github.io/Maths/rumely.pdf).
   For q≤13, a coprime to q, x≥10^10, Theorem 1 gives
   |θ(x;q,a)−x/φ(q)|≤0.004560 x/φ(q); for 1≤x≤10^10,
   Theorem 2 gives |θ(x;q,a)−x/φ(q)|≤2.072√x.
   The original theorem page and rendered page image were read.
   We did not independently reproduce the source's calculations.
2. Montgomery–Vaughan's Brun–Titchmarsh inequality, as stated
   in J. Maynard (L153), On the Brun–Titchmarsh theorem, p. 2, as an
   unnumbered Proposition (arXiv:1201.1777 v2, read by Claude 2026-12-07;
   iteration 16 cited it as Theorem 1.1 of https://ora.ox.ac.uk/objects/uuid%3Af34a2af4-c36d-4f9b-bad7-016a7a989203/files/m22685a8edf2e5142a452f7a8fd0f6ea3):
   for positive coprime integers a,q and x>q,
   π(x;q,a)≤(2/(1−log q/log x))·x/(φ(q)log x),
   equivalently π(x;q,a)≤2x/(φ(q)log(x/q)).
   This is the classical unconditional bound, not Maynard's
   asymptotic improvement. L54 is the original Montgomery–
   Vaughan paper; its full proof was not retrieved in this run.

**Proof, small exponents q=5,7,11,13.** Let n≥10^6,
ℓ=log n≥13, and M=log B_q/n. Write
θ(x)=sum_{p≤x, p≡1 mod q} log p. Both RR regimes are dominated
for every x≥1 by

    θ(x) ≤ α_q x + β √x,
    α_q = 201/(200(q−1)), β = 259/125.

Here 1.005>1.004560; 259/125=2.072. Take m=1024, so
√m=32 and log m=10 log 2>20/3>6. The prefix weights for A8.42
are w(i)=log i on primes i≡1 mod q and zero otherwise
(including i=0,1). The q term is already in the low sum
A_q because q≤13<1024. By A8.40, A8.37 and A8.42,

    M ≤ A_q + [1024/1023] [
             α_q(1+ℓ−log 1024) + 2β/32 ].

All factors are nonnegative for n≥10^6. Use A_q<9/5,
α_q≤201/800, (1024/1023)(201/800)≤13/50,
(1024/1023)(2β/32)≤7/50, and
1+ℓ−log 1024≤ℓ−5. Thus

    M ≤ 9/5 + (13/50)(ℓ−5) + 7/50
      = 13ℓ/50 + 16/25.

These constants were checked as exact rationals in A8.37.
The first A8.43 contradiction applies for all n≥10^6,
not merely for sampled n. No extrapolation of a finite
prime-distribution computation is used beyond the published
range; the two RR theorems cover it.

**Proof, large exponents q≥17.** Let h=log q. The possible
exceptional prime q itself contributes at most h/(q−1) to
the A8.40 majorant. Every other selected prime is odd and
congruent to 1 modulo q, hence is 2qj+1 for integer j≥1.
For those ≤q² (or ≤n if n<q²), log p≤2h and p−1=2qj.
There are at most the indices j≤floor((q²−1)/(2q))<q.
Using H_k≤1+log k for k≥1 (empty sum is zero), this part
contributes at most (h/q)(1+h). Multiply the combined low
bound by q−1 to get at most h²+2h≤2q. For the last step,
log y≤y−1 implies log x≤x/2 for x>0 by applying it to x/2
and using log 2≤1; apply at x=q and x=√q to obtain
2 log q≤q and log q≤√q.

For n≥q², Brun–Titchmarsh and θ(x)≤π(x;q,1) log x give,
for every x≥q²,

    θ(x) ≤ 4x/(q−1)

because log(x/q)≥(log x)/2. Apply A8.42 with
m=q², α=4/(q−1), β=0, then use
1/(p−1)≤[q²/(q²−1)]/p for p>q². The contribution from
q²<p≤n, after multiplication by q−1, is at most

    [4q²/(q²−1)](1+ℓ−2h) ≤ (41/10)(ℓ−3),

since q≥17, 4q²/(q²−1)≤41/10, and h≥2 (q>16 and
log 2>2/3). If n<q² this part is empty, and the same
nonnegative upper bound is valid because ℓ≥13.
Hence in all cases

    (q−1)M ≤ 2q + (41/10)(ℓ−3).

This is exactly the second upper hypothesis of A8.43.
Together with A8.44, both regimes exclude every odd prime
q≥5 for n≥10^6. Note that neither an asymptotic q bound
nor an assumed uniform distribution of factorial valuations
was needed. In particular the proof covers q>√n as well.

**Finite range and conclusion.** Replayed both complete
A8.36 algorithms through n=10^6 from the local script whose
Git blob matches the remote version
288ef367ac175d4fc33e3c94cf2edb8418901272 (the blob before the
formatting-only lint fix of 2026-12-07, which gives the same output):

    python3 scripts/arithmetic/odd_capacity.py --limit 1000000

The replay returned 227 power candidates (225 cubic and
two quintic), with only the same nine cubic pairs surviving
both additional tests. Both exact residual searches were
empty. Exit 0, elapsed 23.63 s, peak RSS 1499372 KB.
This covers 4≤n<10^6 (with one index of overlap), so the
written argument excludes every q≥5 globally. It also
means that if a normalized neighbor is u^h with h≥2,
then every prime divisor of h belongs to {2,3}; if h is odd,
it must be a power of 3. This does not exclude cubes or
higher powers of 3, and says nothing new about pure powers
of two. The unrestricted Brown conjecture remains open.

**Review and Lean limitations.** Checked sign and boundary
cases in both summations: p=q counted once in the low part,
p=2 cannot be in p≡1 mod odd q, p=q² is not prime,
n=q² and n<q² have empty tails, n=10^6 is in both ranges,
and q=14,15,16 need no analytic treatment. The inequalities
are intentionally loose with positive margins. A8.38–A8.44
build in Lean and pass the axiom audit. The RR/BT theorems
are not in the Lean project, the final assembly of the two
prime-mass bounds from those inputs is not wired into Lean,
and A8.36 is not a Lean theorem, so A8.45 stays heuristic;
no independent hostile-referee review is recorded. Next formalize the
analytic transfers conditional on exact external theorem
statements, and focus on the normalized cubic case, where
the progression-density bound alone no longer contradicts
the required mass. The small-prime sum method here does
not resolve the valuation-modulo-3 distribution problem.

## A6, continued — Pell index restriction (2026-12-08)

This research branch starts from main (3ec8d33), independently of the A8 cubic
neighbor and B8 weighted-kernel branches. These are different equations: a
Pell triple has $n!=(t^2-1)(4t^2-1)^2$, not $n!/4=u^3(u^3\pm1)$.
Scores (mathematical leverage, feasibility, partial result, formalization;
judgment on a 1–5 scale, not probabilities): A6.14/A6.17 (5,5,5,3);
E1.9/E1.10 (3,4,4,3); A5.4 (4,3,4,2). A6 was chosen because it connects
the fundamental and doubled cases while avoiding duplication of the two
existing research branches.

The written arguments below have been checked by the author against their
inputs and boundary cases, but have not received a fresh-context independent
hostile-referee review. Keep them heuristic in the claim database until that
review. The finite computations are reproducible and use two methods. No
priority claim is made. The parent workspace rule files and pinned Lean
toolchain were unavailable in this session.

Write $F=n!$, $e_p=v_p(F)$, and for an integer $t\ge2$ write $A=t^2-1$,
$\alpha=t+\sqrt A$, $T_d=(\alpha^d+\alpha^{-d})/2$ and
$V_d=(\alpha^d-\alpha^{-d})/(\alpha-\alpha^{-1})$. Thus $V_d=U_{d-1}(t)$
in the notation of A6.3, and $V_0=0,V_1=1,V_{j+2}=2tV_{j+1}-V_j$.
The integer-coordinate norm-one Pell group is the one in A6, not the
maximal-order unit group. For every divisor $d$ of a solution's index $k$,
take $t$ to be the positive trace coordinate at index $k/d$. Then

$$F=T_d^2-1=A V_d^2=\frac{(\alpha^d-\alpha^{-d})^2}{4}\ge A^d.$$

The inequality follows from $V_d=\sum_{j=0}^{d-1}\alpha^{d-1-2j}
\ge \alpha^{d-1}$ and $\alpha>\sqrt A$. The reduction is also an immediate
consequence of the multiplication law and Mathlib's
Pell.IsFundamental.eq_pow_of_nonneg (documentation inspected, not built
here).

### A6.23 Exact odd-block loss for a Pell power

Plain statement: if $F=A V_k^2$ and $t\ge2$, then
$$O_5(n):=\prod_{\substack{p\ge5\\ e_p\ {\rm odd}}}p^{e_p}\mid A k^2.$$
In particular $O_5(n)^k\le k^{2k}F$.

Proof idea: for an odd factorial valuation the prime divides $A$. The
Lucas valuation at such a prime is exactly the valuation of the index,
except at the deliberately omitted primes 2 and 3.

Proof: the Lucas sequence $V_j$ has parameters $a=2t,b=-1$ in Sanna's
convention and discriminant $4A$. It is nondegenerate: its positive real
roots are $\alpha,\alpha^{-1}$ and their ratio is greater than 1.
For $p\ge5$ of odd valuation in $F=A V_k^2$, $p\mid A$, so Corollary 1.7
of Carlo Sanna, *The p-adic valuation of Lucas sequences*, Fibonacci
Quarterly 54 (2016), 118–124 (L46; statement read, including the rendered
second page), gives $v_p(V_k)=v_p(k)$. Hence $e_p=v_p(A)+2v_p(k)$.
The distinct prime-power blocks multiply to a divisor of $Ak^2$.
Use $A^k\le F$ for the inequality. The exclusion of 3 matters:
$t=4,k=3$ gives $A=15,V_3=63$, so $v_3(V_3)=2\ne v_3(3)$.
The written proof has had no independent review.

**Lean:** [`Brocard.Orders.block_loss`](../lean/Brocard/Arithmetic/OddBlockLoss.lean) The formal proof derives the local valuation of the multiplier directly for primes at least five.

### A6.24 Global restriction: the index divides six

Plain statement: if $n\ge4$ and $n!+1=m^2$, then its positive
integer-coordinate Pell index is one of $1,2,3,6$.
This is a written unconditional argument with a finite computed part
(A6.25); not independently reviewed or fully formalized. It strengthens
the large-index-only restriction in A6.17.

Proof idea: exclude a prime divisor $q\ge5$, a divisor 9, and a divisor 4
of the Pell index. For these three cases a large Lucas or trace factor
must be supported on two specified residue classes. In the case 4 its
prime exponents must also be even. Explicit prime estimates give the
contradiction for $n\ge1024$; the exact finite checks below cover smaller
$n$. None of these exclusions assumes abc or GRH.

**Algebraic support.** For $d=q$ an odd prime, $V_q$ is odd, by the
recurrence modulo 2. If an odd prime $p\mid V_q$ divides $A$, the
binomial expansion of $(t+\sqrt A)^q$ shows
$V_q\equiv qt^{q-1}\pmod p$, and $t^2\equiv1$, so $p=q$.
Otherwise take a root $z$ of $X^2-2tX+1$ in $\mathbb F_{p^2}$; the roots
are distinct and are $z,z^{-1}$. The formula for $V_q$ gives
$z^{2q}=1$, while $z^2\ne1$, hence $z^2$ has order $q$.
Frobenius permutes the two roots, so $z^p=z$ or $z^{-1}$. Consequently
$q\mid p-1$ or $q\mid p+1$. Thus if $q\ge5$, only $p=q$ or
$p\equiv\pm1\pmod q$ can divide $V_q$.

For $d=9$, let $Q=V_3(T_3)=4T_3^2-1=\alpha^6+1+\alpha^{-6}$.
Then $V_9=V_3 Q$ by the formulas above. The factor $Q$ is odd.
If $p\mid Q$ and $p\ne3$, first $p\nmid A$: otherwise $T_3\equiv\pm1$
and $Q\equiv3$. In the same finite field as above,
$Q=z^6+1+z^{-6}$. Multiplying by $z^6$ gives
$(z^6)^2+z^6+1=0$. Since $p\ne3$, $z^6\ne1$ and has order 3.
It follows that $z^2$ has order 9: $(z^2)^9=1$ but
$(z^2)^3\ne1$. Frobenius implies $p\equiv\pm1\pmod9$.
The exceptional prime 3 is included without claiming that it always
divides $Q$. Also $Q^2>\alpha^{12}>F^{2/3}$ when $d=9$.

For $d=4$, $V_4=4t(2t^2-1)$. Put $Q=T_2=2t^2-1$.
It is odd and coprime to both $t$ and $A$ (since $Q=2A+1$).
If $p\mid Q$, then $p$ is odd and $p\nmid A$. The finite-field
formula $2Q=z^2+z^{-2}$ gives $z^4=-1$ and order 8.
Thus $p\equiv\pm1\pmod8$, and $e_p=2v_p(Q)$ is even.
Since $Q>(\alpha^2)/2$, $Q^2>\alpha^4/4>\sqrt F/2$.

For a positive integer modulus $r$ and an exceptional prime $s$ (or
$s=0$ to include none), let $B_{r,s}(n)$ be the product of the full
factorial prime blocks $p^{e_p}$ for $p=s$ or $p\equiv\pm1\bmod r$.
For the quartic case let $B_8^{\rm even}$ include only even exponents in
the two residue classes. The necessary inequalities from the preceding
paragraphs are
$$
B_{q,q}^q\ge F^{q-1},\qquad B_{9,3}^3>F^2,\qquad
4(B_8^{\rm even})^2>F. \tag{1}
$$
In the odd-prime case, use $V_q^2\mid B_{q,q}$ and $F=AV_q^2\ge A^q$.
In particular $q\le n$: $V_q>1$ and each allowed prime is at least $q$
(the possible number $q-1$ is even and greater than 2).
Also 2 and 3 are excluded from $V_q$ for $q\ge5$, so their entire
blocks divide $A$. For $n\ge36$,
$$
e_2+e_3\ge \lfloor n/2\rfloor+\lfloor n/4\rfloor+\lfloor n/3\rfloor
\ge 13n/12-3\ge n .
$$
Thus $A\ge2^n$, and $A^q\le F\le n^n$ gives $q\le\log_2 n$.

**Published inputs.** Ramaré–Rumely, *Primes in arithmetic progressions*,
Math. Comp. 65 (1996), Theorems 1 and 2, p. 398 (L47),
https://ramare-olivier.github.io/Maths/rumely.pdf: for $r\le13$ and
reduced classes, for $x\ge10^{10}$ the absolute error of $\theta(x;r,a)$
from $x/\varphi(r)$ is at most $.004560\,x/\varphi(r)$; for
$1\le x\le10^{10}$ it is at most $2.072\sqrt x$.
Bennett–Martin–O'Bryant–Rechnitzer, *Explicit bounds for primes in
arithmetic progressions*, Illinois J. Math. 62 (2018), Cor. 1.7
(L50, pp. 433–434), https://personal.math.ubc.ca/~bennett/BeMaObRe-IJM-2018.pdf:
the error is less than $.024 x/\log x$ for $x\ge10^6$ and reduced
classes with modulus at most $10^5$.
Montgomery–Vaughan's Brun–Titchmarsh bound as stated in Maynard,
*On the Brun–Titchmarsh theorem*, arXiv:1201.1777v2, p. 2, unnumbered
Proposition (L153), https://arxiv.org/pdf/1201.1777:
$\pi(x;r,a)\le2x/(\varphi(r)\log(x/r))$ for $x>r$, with coprime
$a,r$. All these statements were opened and their relevant page
images inspected in this run, not proved here.

Put $\ell=\log n$, $M_{r,s}=\log B_{r,s}/n$. Legendre's formula gives
$e_p\le n/(p-1)$; hence $M_{r,s}\le\sum_{\rm allowed,\ p\le n}\log p/(p-1)$.
Also $\log F\ge n(\ell-1)$ by integrating $\log x$ from 1 to $n$.
For a prime subset with $\theta(x)\le ax+b\sqrt x$, partial summation,
dropping $-\theta(m)/m\le0$, gives
$$
\sum_{m<p\le n}\frac{\log p}{p}
\le a(1+\ell-\log m)+2b/\sqrt m. \tag{2}
$$
All logarithms in the analytic arguments are natural.

**Odd primes $5\le q\le13$ and divisor 9.** Take $m=1024$ and use the
two RR bounds to get $\theta_{\pm}(x)\le 2(201/200)x/\varphi(r)
+(518/125)\sqrt x$ for all $x\ge1$ ($r=q$ or 9), summing the two
reduced classes. The exceptional primes are below $m$ and counted
only in the finite prefix. The exact prefix sums
$S_{r,s}=\sum_{\rm allowed,\ p\le1024}\log p/(p-1)$ are bounded by
3 for $r=q=5,7,11,13$, and by $7/3$ for $(r,s)=(9,3)$ (A6.25).
For $p>m$, $1/(p-1)\le(1024/1023)/p$.
Using (2), $\log m>6$, and the rational inequalities of A6.25 gives
$$
M_{q,q}<.51\ell+.72,\qquad
M_{9,3}<7/3+.34(\ell-5)+.27 .
$$
For $\ell\ge6$ these are strictly less than $.8(\ell-1)$ and
$(2/3)(\ell-1)$ respectively: check at 6 and compare the slopes.
This contradicts (1). In particular $n\ge1024$ suffices.

**Odd primes $q\ge17$.** Set $h=\log q$. At a possible solution with
$n\ge1024$, the elementary bound above gives $\ell\ge q\log2>11$.
The low portion $p\le q^2$ (or $p\le n$ if $n<q^2$), other than $q$,
has $p=2qj\pm1$ with $1\le j\le q$. Since $\log p\le2h$ and
$p-1\ge2(q-1)j$, its scaled contribution after multiplication by
$q-1$ is at most $2h(1+h)$ by the harmonic sum bound; the exceptional
prime adds at most $h$. The total is $\le2h^2+3h\le4q$,
using $\log q\le\sqrt q$, $2\log q\le q$ (from $\log x\le x-1$).
For $x\ge q^2$, BT implies
$\theta_{\pm}(x)\le8x/(q-1)$. Use (2) with $m=q^2,b=0$,
multiply by $q^2/(q^2-1)$, and use $h>2$. The scaled tail is at most
$(41/5)(\ell-3)$, also if $n<q^2$ when the tail is empty.
Consequently
$$
(q-2)(\ell-1)
<\frac{(q-1)^2}{q}(\ell-1)
\le (q-1)M_{q,q}
\le 4q+(41/5)(\ell-3).
$$
The first and last expressions are in the opposite order for
$q\ge17,\ell\ge11$: subtract the last from the first to obtain
$82/5+6(q-17)+(34/5)(\ell-11)+(q-17)(\ell-11)>0$.
A6.29 verifies this scalar implication in Lean.

**Divisor 4: keep the even-valuation information.** For
$\theta(x)=\theta(x;8,1)+\theta(x;8,7)$ set $E(x)=\theta(x)-x/2$.
Let $m=1024$, $X=10^6$, $\beta=518/125$ and $c=48/1000$.
The published inputs give $|E(x)|\le\beta\sqrt x$ for $m\le x\le X$
and $|E(x)|\le cx/\log x$ for $x\ge X$.
The exact prefix bound $S_{8,0}<23/10<\frac12\log m-11/10$
is checked in A6.25 using $\log2>.69$.
Unlike (2), here keep the main-term endpoint cancellation:
$$
\sum_{m<p\le n,\ p\equiv\pm1(8)}\frac{\log p}{p}
=\frac12(\ell-\log m)+\frac{E(n)}n-\frac{E(m)}m
+\int_m^n E(x)\frac{dx}{x^2}.
$$
Replacing $1/p$ by $1/(p-1)$ costs at most
$2\sum_{j>m}\log j/j^2\le2(\log m+1)/m<1/50$, by monotonicity of
$\log x/x^2$ there. For $m\le n\le X$ the endpoint and integral error
is at most $3\beta/\sqrt m$ (the term $-\beta/\sqrt n$ may be dropped).
Thus $M_{8,0}<\ell/2-.69$. For $n\ge X$ the endpoint and integral
error is at most $3\beta/\sqrt m+c/\ell+c\log(\ell/\log X)$.
Since $\log X>13$, the resulting bound is
$$
M_{8,0}<\ell/2-.68+c\log(\ell/13). \tag{3}
$$
For $\ell\le20$ this is less than $\ell/2-.63$.

For $\ell\ge20$ choose $h=\lfloor\ell/4\rfloor$ (a new integer
parameter, not the $\log q$ above). Since $2h\le\ell/2$,
$\ell-\log(2h)\ge 3\ell/4\ge15>\log X$: use
$\log(\ell/2)\le\ell/4$ at and beyond $\ell=20$.
Also $n>(2h)^2$. Hence all endpoints of the first $2h-1$ valuation
bands are above $X$ and their primes above $\sqrt n$.
The odd bands $j=1,3,\dots,2h-1$ have exact valuation $j$.
Their contribution divided by $n$ to the log of the full split block
product is at least
$$
\frac12\sum_{j=1,3,\dots,2h-1}\frac1{j+1}
-\frac{2ch}{\ell-\log(2h)}
\ge \frac14 H_h-c\ge\frac14\log(\ell/4)-c .
$$
Here $H_h\ge\log(h+1)$ and $h+1>\ell/4$; for the error use the
weaker denominator $\ell/2$. This lower bound is greater than
$c\log(\ell/13)$, since $\ell/4>\ell/13>1$ and
$(1/4-c)\log(\ell/4)>c$ for $\ell\ge20$.
These blocks cannot occur in $B_8^{\rm even}$, so subtract them
from the actual full factorial block mass bounded in (3).
It follows for every $n\ge1024$ that
$$
\log B_8^{\rm even}<n(\ell/2-.63).
$$
But (1) requires $\log B_8^{\rm even}>\tfrac12\log F-\log2
\ge n(\ell/2-.5)-\log2$, a contradiction since $.13n>\log2$.
This argument avoids assuming any uniform equidistribution of
factorial valuations: the growing number of short, exact odd bands
offsets the integrated Chebyshev error.

**Finite coverage and scope.** A6.25 verifies that all necessary
conditions (1) fail for $4\le n\le1023$, for the relevant prime
degrees and $d=4,9$. No gap in the index ranges remains for these
divisors. Every integer not dividing 6 has a divisor 4, 9 or a prime
at least 5, so the global restriction follows by the divisor reduction.
This does not settle indices 3 and 6. The proof uses published inputs
as theorems, not as GRH assumptions. It does not assert a global
classification of maximal-order units; half-integer coordinates are
not covered. It also does not strengthen the published unrestricted
finite search for Brown numbers.

### A6.25 Rational prefix and finite degree certificates

Plain statement: the prefix estimates in A6.24 hold, and no
$(n,d)$ with $4\le n\le1023$, $d=4,9$ or prime $d\ge5$ within
the bounds of A6.24, passes (1).

Computed by two methods in scripts/arithmetic/pell_index_checks.py:
Eratosthenes and exact binary logarithm brackets vs trial primality
and rational log series for the prime-prefix sums; exact integer
prime-block capacities and direct factorial square roots followed
by monotone Chebyshev trace searches for the degree exclusions.
The binary method uses $\lfloor64\log_2 p\rfloor$ exactly as the
bit length of $p^{64}$ minus one. The second method uses the first
12 terms of $2\operatorname{atanh}(z)$ with a positive geometric
tail after range reduction to $[1,2)$. No floating-point number
decides a comparison. The scalar constants are also checked by
rational arithmetic. There are 4093 index-degree pairs; zero
capacity survivors and zero direct hits (the direct method checks
the square first and then the trace of each square hit).
Both methods were executed through the stated range.
At $n<36$ use $q\le n$; otherwise $q\le\lfloor\log_2 n\rfloor$.
The finite claim is computed, not a Lean theorem.

### A6.26 A stronger pointwise cubic obstruction

Plain statement: a solution with index divisible by 3 requires
$e_3\ge3$ and
$$16M(n)^3<F,\qquad
M(n)=2^{e_2}3^{r_3}\prod_{\substack{p\ge5\\e_p\ {\rm odd}}}p^{e_p},$$
where $r_3=1$ for odd $e_3\ge3$ and $r_3=e_3-2$ for even
$e_3\ge4$.

Proof idea: at $d=3$, $F=A(4A+3)^2$; the gcd of the two factors
before squaring divides 3. Treat the primes 2 and 3 exactly.

The polynomial $V_3=4A+3$ is odd, so $2^{e_2}\mid A$.
If $3\mid F$, then $t\not\equiv0\bmod3$, since otherwise both
$t^2-1$ and $4t^2-1$ are nonzero modulo 3. Thus $3\mid A,V_3$,
so $e_3\ge3$. When $e_3$ is even, $v_3(A)$ is positive and even,
hence at least 2; then $v_3(4A+3)=1$ and $v_3(A)=e_3-2$.
When $e_3$ is odd, $v_3(A)\ge1$ suffices. For $p\ge5$ with
odd $e_p$, $p\mid A$ and $p\nmid4A+3$, giving the full block.
Hence $M(n)\mid A$, and $F=A(4A+3)^2>16A^3\ge16M(n)^3$.

This criterion uses only integer valuations and inequalities.
It is distinct from the normalized cubic-neighbor capacity (A8.20).
The written proof has had no independent review.

**Lean:** [`Brocard.Orders.cubic_index`](../lean/Brocard/Arithmetic/CubicPellMass.lean) The formal proof retains the full 2-block and treats the parity of the valuation at three separately.

### A6.27 Cubic index exclusion through ten million

Plain statement: for $4\le n\le10^7$ the necessary condition of
A6.26 fails, so (given that lemma) no integer-coordinate Pell
index divisible by 3 occurs.

Computed with the standalone script above. One implementation
updates $e_p$ by factoring each successive index using smallest
prime factors. The other sieves primes and uses the independent
identity $e_p(n!)=j+v_p(j!)$ on each plateau $jp\le n<(j+1)p$,
accumulating the changes into an integer difference array.
For $w_p=\lfloor64\log_2p\rfloor$, both compute the conservative
lower margin
$$256+3\sum_p v_p(M)w_p-\sum_p e_p(w_p+1).$$
If the margin is nonnegative, $16M^3\ge F$, since the exact
upper log bound on $F$ uses $w_p+1$. If $e_3<3$, reject separately.
Both complete runs at 10,000,000 returned zero survivors, so
residual checks were empty. The pointwise and plateau commands
were executed separately on Python 3.13.5, with elapsed times
18.46 s and 23.92 s, peak RSS 238684 and 210804 KiB respectively.
The combined script was also run successfully at 1,000,000, where
the two survivor lists agreed and both were empty. Reproduce:

    python3 scripts/arithmetic/pell_index_checks.py --limit 10000000

This is a finite computed exclusion conditional on the written
mathematical implication, not a global proof or a Lean certificate.

### A6.28 Uniform asymptotic index bound using the exact loss

Plain statement: for all sufficiently large $n$, any Brown
solution has integer-coordinate Pell index at most 2.
This rederives A6.14 using the exact odd-block loss A6.23,
rather than discarding every prime dividing the index.
No numerical cutoff, no independent review or Lean declaration.

Proof idea: Sander's theorem gives the asymptotic half-mass of
odd valuations, and the loss $k^2$ is negligible uniformly in
the index.

Use J. W. Sander, *Prime power divisors of binomial coefficients*,
J. Reine Angew. Math. 430 (1992), 1–20, Theorem 3, p. 14 (L26,
https://d-nb.info/1211032906/34; theorem and definition of
$\Lambda$ on p. 2 read against page images).
For fixed $J$ and a closed power band
$1/(J+1)<a<b<1/J$, set $x=n/2$.
For $n^a\le P\le n^b$ the theorem applies for all large $n$,
since $P\le x^{1/J}$. Its error divided by $\pi(P)$ tends
uniformly to zero: the exponent saving
$\Lambda(P,x)=(\log P/\log x)^2$ is bounded below by a
positive constant, while the other term relative to $P$
is $P^{J/2+\epsilon}x^{-1/2}$ times a fixed power of
$\log x$; choose $\epsilon>0$ with $b(J/2+\epsilon)<1/2$.
The implied constants may depend on the fixed $J,\epsilon$.
Partition the torus into its $2^J$ half-boxes, using
inclusion-exclusion of the anchored boxes in Theorem 3.
The parity of $\lfloor n/p^j\rfloor$ equals the indicator of
$\{x/p^j\}\ge1/2$. The sum of those indicators is odd
on exactly half the boxes. For primes inside the chosen
band Legendre's formula has exactly $J$ terms, so the
counting function for the odd sum differs from
$\pi(P)/2$ by $o(P/\log P)$, uniformly on the band.
Outside the band the predicate here is the $J$-term sum,
not the full factorial valuation; taking differences
at the endpoints restricts to the band. Partial summation
with weight $\log p/p$ and the prime number theorem give
\[
\sum_{n^a<p\le n^b,\ e_p\ {\rm odd}}\frac{\log p}{p}
=\tfrac12(b-a)\log n+o(\log n).
\]
Replacing $e_p$ by $n/p$ costs at most
$O(n\sum_{p>n^a}\log p/p^2+\theta(n^b))=o(n\log n)$.
Hence the logarithmic factorial mass on this band is
$(\frac12(b-a)+o(1))\log F$. The even class has the
same limit. Take finitely many disjoint bands with
total length arbitrarily close to one (truncate the
bands $1/(J+1)<a<b<1/J$, trim endpoints). Their masses
give lower limits at least $1/2$ for each parity,
and the two total masses sum to $\log F$. Thus the
odd mass divided by $\log F$ tends to $1/2$; omitting
2 and 3 costs only $O(n)$ by Legendre's formula.

By A6.23, $\log A\ge\log O_5-2\log k$ and $A^k\le F$.
Since $A\ge3$, $k\le\log F/\log3$, so $\log k=o(\log F)$
uniformly. Therefore along any sequence of solutions
with $n\to\infty$,
$$\log A/\log F\ge 1/2-o(1).$$
In particular it exceeds $1/3$ eventually, contradicting
$k\ge3$. This proves the claimed eventual restriction
as a written argument and leaves a finite but ineffective
gap between A6.27 and the asymptotic theorem. The
original Brocard conjecture and the index 1 and 2 cases
remain open. The modern Ma preprint on weighted
equidistribution (arXiv:2609.37460, abstract inspected
but full text unavailable) was not used.

### A6.29 Scalar large-prime Pell capacity margin

Plain statement: if $q\ge17$, $\ell\ge11$ and a real $M$ satisfies
$(q-2)(\ell-1)\le(q-1)M\le4q+(41/5)(\ell-3)$, then False.

Proof idea: the lower expression minus the upper one is
$82/5+6(q-17)+(34/5)(\ell-11)+(q-17)(\ell-11)>0$.
This only formalizes a scalar step of A6.24, not the prime estimates
or their transfer to Pell units.

Lean: Brocard.PellIndex.large_prime_capacity_margin.
The merged project builds and the declaration passes the axiom audit.


## A6, continued — an explicit high-index tail and 100-million-index scan

Research continuation on research/A6-pell-index-restriction (2026-12-08).
No novelty claim. The other research branches, including A8 and B8,
are not merged. The self-check of A6.24 revisited its finite-field order
argument, the size of the degree-9 factor, the q bound and the
odd-valuation subtraction for the degree-4 case. Ramaré–Rumely p.398
and Bennett–Martin–O'Bryant–Rechnitzer p.434 were rechecked on rendered
pages. No specific invalid inference was identified, but this was not
an independent hostile-referee review, and A6.24 remains heuristic.
The parent workspace instructions and pinned Lean toolchain remain
unavailable in this environment. No full repository build, axiom audit,
independent review, or complete project checker is claimed.

The new analytic argument adapts the method of A8.50, A8.54 and A8.61
from the separate cubic-factor-capacity branch, using three bands and
different derivative orders. It does not import any unmerged theorem
from that branch: the complete estimates needed here are written out.
In this section use F=log(n!), t=log n; earlier A6 sections use F=n!.
All logarithms except explicit log₂ are natural.

### A6.30 Explicit lower bound for odd factorial valuation mass

Plain statement: for integer n with log n≥95000, let W be the sum
of e_p log p over the primes in the following three bands whose
factorial valuations e_p=v_p(n!) are odd. Then

    W ≥ n(γ log n−8),  γ=854393751/2560000000 > 1/3.

In particular the sum over all primes p≥5 of odd factorial valuation
has the same lower bound. This is a written derivation from explicit
prime and derivative estimates, not independently refereed and not
Lean-formalized.

Proof idea: a Fourier minorant of the odd-sum condition on the
fractional parts of n/(2p^j) is applied in three interior valuation
bands. The Vaughan decomposition uses the longer variable for
Cauchy–Schwarz in each Type II block. Averaging the derivative
bound over every nonzero separation avoids an extra close-pair loss.

**1. Band parameters.** Put s=1/625, ρ=s/2=1/1250, H=2^26.
For r=1,2,3 define I_r=(n^a,n^b], where the row specifies
(a,b), the derivative order d, and integers h,c for later constants:

    r   d      a          b          h  c
    1   3      1/2        621/625    4  6
    2   4      213/625    617/1250  12  7
    3   5      262/875    203/625   19  9

All intervals are disjoint, and 1/(r+1)≤a<b<1/r. The strict lower
endpoint when a=1/2 excludes p=√n, so e_p=Σ_{j=1}^r floor(n/p^j)
holds exactly in I_r. The total width is 2939/4375. With D=2^d,
each row satisfies

    1−rb ≥ (D/2)s,  a(1+d/2)−1 ≥ (D−2)s,
    a/D ≥ s,       a/4 ≥ s,      d+1+d/2 ≤ c.

The inequalities were checked by exact fractions in the accompanying
script. A uniform choice d=5 with a different choice of three bands gave
a weaker preliminary estimate; the varying orders are used here
instead. The parameters are conservative, not optimized.

**2. Derivative estimates.** Write e(x)=exp(2πix). Fix a nonzero
integer vector (u_1,...,u_r), |u_j|≤H, and let j0 be its first
nonzero coordinate. On a subinterval J of (P,2P]∩I_r, for
dyadic P, use

    f(x)=(n/2)Σ_j u_j x^(−j),
    T=n |u_j0| P^(−j0).

Including the leading frequency in T keeps the derivative ratio
independent of H. Nonempty blocks satisfy n^a/2≤P≤n^b, hence
T≥n^(1−rb) and T≤H n/P for P≥1.
Assume P≥4096 H, as verified below at the final threshold.

In a Type I sum put M=P/a0, where a0 is the positive integer
outer factor ≤√P, and g(x)=f(a0 x). Set R=T. In Type II use
dyadic scales M,L with P/4≤ML≤2P, choosing M to be the longer
scale (interchange the coefficients as needed). Then M≥√P/2,
L≥P^(1/4)/4 for U=V=floor(P^(1/4)). For a pair of distinct
integers l1,l2∈(L,2L], put Δ=|l1−l2|, R=TΔ/L, and
g(x)=f(x l1)−f(x l2). In either case M≥√P/2 and R≤Hn/P.

Use j0 in the leading term of the d-th derivative. The multiplier
v_j=j(j+1)...(j+d−1) is positive. For j>j0 in Type II,

    |l1^(−j)−l2^(−j)| / |l1^(−j0)−l2^(−j0)|
       ≤ (j/j0) L^(−(j−j0)).

This follows by comparing the positive integrands j x^(−j−1)
and j0 x^(−j0−1) on the interval between l1 and l2. For Type I
the analogous ratio of reciprocal powers is at most P^(−(j−j0)).
For the three rows, v_j/v_j0≤21 and j/j0≤3. Thus the sum of
higher derivative terms relative to the leading term is at most
42H/P in Type I and 126H/(ML)≤504H/P in Type II, since ML≥1.
Both bounds are <1/2. In row 1 there are no higher terms.

The leading derivative magnitude, divided by R M^(−d), lies
between v_j0/2^(j0+d+1) and v_j0/2 in Type I. In Type II use

    j0 Δ/(2L)^(j0+1) ≤ |l1^(−j0)−l2^(−j0)| ≤ j0 Δ/L^(j0+1)

and M<x≤2M. The leading bounds are
v_j0 j0 / 2^(3j0+d+2) and v_j0 j0 4^j0/2:
the extra factors use 1/2≤P/(ML)≤4. Retain half the leading
magnitude and allow a factor 3/2 above it if r≥2. In row 1
the factors are both 1, since there is just one term. The exact
coefficients checked in the script give, on the whole real
subinterval with the indicated product restrictions,

    λ=R M^(−d)/64 ≤ |g^(d)(x)| ≤ Λ=2^h R M^(−d).

They also give a constant sign. No cancellation at a pair with
Δ=1 is assumed away.

Use Juan Arias de Reyna (2024), *Explicit van der Corput's d-th
derivative estimate*, arXiv:2407.02094v1, Theorem 11,
equations (15)–(16), https://arxiv.org/html/2407.02094v1.
The theorem states the maximum of three terms, all coefficients
<11 by the introduction, for a real interval (X,X+Y] with
floor(Y)>d. For negative derivatives use the conjugate phase.
Multiplying by Y and dividing by M, and using Y≤M
(the remaining powers of Y are nonnegative, including
1−2d/D>0), the three bounds become

    11 (2^(h+6)/M)^(2/D),
    11 (2^(2h+6) R M^(−d))^(1/(D−2)),
    11 (64/R)^(2/D).

Since M≥2^(−3/2)n^(a/2), the first is at most a constant
times n^(−a/D). Also

    R M^(−d) ≤ 2^d H n P^(−1−d/2)
               ≤ 2^c H n^(1−a(1+d/2)).

For Type I the third is bounded by a constant times n^(−s).
For Type II it is bounded by the same constant times
n^(−s)(L/Δ)^(2/D). The rational coefficient checks compare
the respective coefficients with C0=2^12 by raising to
D/2, D−2 and D/2. The exact exponents are those of Step 1.
For floor(Y)≤d there are at most 7 integer points; then
7/M≤28 n^(−a/2) suffices. Thus every inner unweighted sum
over every subinterval has modulus at most

    C0 M n^(−s) B,
    B=1 (Type I), B=(L/Δ)^(2/D) (Type II).

The product constraints with J yield intersections of half-open
real intervals. The theorem applies on exactly those nonempty
intervals; no endpoints outside the product range are needed.

**3. Prime sum by Vaughan's identity.** The following finite
convolution identity holds for U,V≥1:

    Λ_vM = (Λ_vM)_{≤V} + μ_{≤U} * log
           − μ_{≤U} * 1 * (Λ_vM)_{≤V}
           + μ_{>U} * 1 * (Λ_vM)_{>V}.

Here Λ_vM denotes the von Mangoldt function (not the derivative
upper bound), μ Möbius, log the arithmetic function log j,
1 the constant function, and subscripts truncate the argument.
It follows from Λ_vM=μ*log and log=1*Λ_vM.
Take U=V=floor(P^(1/4)), sum over J, and note the first term
vanishes because P>V. In the next two terms combine short
outer factors into a0≤UV≤√P. The first log weight costs
at most 2log(2P) by partial summation; the coefficient
of a0 in the threefold convolution is at most
Σ_{b|a0}Λ_vM(b)=log a0. The outer harmonic sum is at most
2log(2P). With the Type I inner bound this costs
at most 6 C0 P(log(2P))² n^(−s) in total.

For Type II write the variables m>U, l>V, with coefficients
μ(m) and b_l=Σ_{b|l,b>V}Λ_vM(b)≤log l. Divide each variable
into dyadic intervals (M,2M], (L,2L]. In each block use
Cauchy–Schwarz in the longer variable M, interchanging
the roles and their coefficients if necessary. The product
of their sup norms remains at most log(2P).
There are at most 2M choices of the longer variable and
2L diagonal pairs of the shorter variable, each inner
sum bounded by 2M. For nonzero separations, 2/D≤1/4
and B≤(L/Δ)^(1/4); since there are at most two choices
of l2 at each Δ for each l1,

    Σ_{l1≠l2} B ≤ 4 L^(5/4) Σ_{1≤j≤L} j^(−1/4)
                 ≤ (16/3)L² < 6L².

Using the inner sum bound on each intersection of the two
product intervals, Cauchy's inequality gives for block sum S_b

    |S_b|² ≤ (ML log(2P))² (8/L + 12 C0 n^(−s)).

We have 8/L≤32·2^(1/4)n^(−a/4)≤40 n^(−s).
The square root of 40+12 C0 is <2^8. Since ML≤2P,
|S_b|≤2^9 P log(2P)n^(−ρ). There are at most
(4log(2P))² blocks, costing 2^13 P(log(2P))³ n^(−ρ).
To remove proper prime powers, count exponents j≥2 up to
log₂(2P) and integer bases up to sqrt(2P), each with
weight ≤log(2P). Their total weight is at most
4 sqrt(P)(log(2P))² ≤ 8P(log(2P))³ n^(−ρ).
The total of the constants 2^13+6C0+8 is <2^16.
Thus with K=2^16,

    |Σ_{p∈J} log p e(f(p))| ≤ K P(log(2P))³ n^(−ρ).

This holds for every subinterval J. Abel summation with 1/p
costs at most 2/P, and at most 4log(2n) dyadic blocks meet
one band. The final reciprocal-prime weighted phase bound is

    |Σ_{p∈I_r} (log p)/p e((n/2)Σ_j u_j p^(−j))|
      ≤ 8K (log(2n))^4 n^(−ρ).

**4. Minorant for parity.** Put δ=2^(−12).
For b=0,1 define a continuous periodic function g_b,
supported on the b-th half-circle [b/2,(b+1)/2].
It rises linearly from 0 to 1 over the first δ, is
1 in the middle, and descends to 0 over the last δ.
Its mean is 1/2−δ. Its variation is 2, and the total
variation of its piecewise-constant derivative is 4/δ.
Integration by parts gives for its Fourier coefficients
|a_m|≤1/|m| and |a_m|≤1/(δ m²) for m≠0, and |a_0|≤1.
The Fourier series converges absolutely and to g_b.
Truncation at |m|≤H costs at most

    ε=2/(δH)=1/8192

in uniform norm. The sum of coefficient moduli of each
truncation is ≤3+2log H<40 (log 2<7/10).

Sum the products of the g_{b_j} over all 2^(r−1) tuples
with odd sum of labels. The supports have disjoint interiors
and the functions vanish at boundaries, so this is a
minorant of the odd-parity indicator on the half-open
grid. Replace each factor by its Fourier truncation.
For r≤3 the product error is ≤3ε+3ε²+ε³≤4ε, so for
at most four products the total error is ≤16ε=1/512.
Subtract 1/512 from the real truncated polynomial to
get a pointwise minorant with constant coefficient c_r,
satisfying

    1/2 ≥ c_r = 2^(r−1)(1/2−δ)^r−1/512
               ≥ 1/2−3δ−1/512 =2037/4096.

The lower bound uses (1−2δ)^r≥1−2rδ.
The sum of moduli of its nonconstant coefficients is
≤4·40³<2^18. At the fractional parts {n/(2p^j)}
the b_j labels are precisely floor(n/p^j) mod 2:
floor(2{x}) is the remainder of floor(2x) modulo 2.
Consequently the minorant bounds the indicator that
e_p is odd in I_r, including exact fractional boundaries.

Using Step 3, the absolute oscillatory error per band
is bounded by

    2^37 (log(2n))^4 n^(−1/1250) < 1

for t=log n≥95000. To check the inequality, its log
is at most 37log2+4log(t+1)−t/1250. At t0=95000,
t0+1<2^17 and log2<7/10, so this is less than
(37+4·17)(7/10)−76=−2.5. The derivative
4/(t+1)−1/1250 is negative thereafter. Also
log P≥(262/875)t−log2>38≥log(4096H), so the
phase hypothesis of Step 2 holds on every block.

**5. Main term and factorial mass.** Use Ramaré–Rumely
(1996), Theorem 1, p.398, k=1, x0=10^10, ε=.000213
(the statement and page image reread in this session).
For x≥10^10 it gives |θ(x)−x|≤x/1000, and θ(x)≤2x.
Every band endpoint is greater than 10^10 at the
chosen cutoff. By integration by parts on (Y,Z],
retaining the main-term endpoint cancellation,

    Σ_{Y<p≤Z} log p/p
      ≥ (999/1000) log(Z/Y)−2/1000
      ≥ (999/1000) log(Z/Y)−1.

Combine the positive c_r bounds and the oscillatory error
<1 in each of the three bands. Each c_r≤1, so at most
two units of error per band suffice. The resulting sum
of log p/p over odd-valuation primes in the bands is
at least γ t−6 with

    γ=(2037/4096)(999/1000)(2939/4375)
      =854393751/2560000000.

Now Legendre gives e_p≥n/p−1. Subtract at most θ(n)≤2n
to replace n/p by e_p across the disjoint bands. This
proves W≥n(γt−8). All selected primes exceed 3.

**Evidence and scope.** The exact scalar checks in
scripts/arithmetic/pell_tail_checks.py pass with

    gamma 854393751/2560000000 margin 3181253/7680000000
    rational checks passed for log n >= 95000; n >= 2^140000 suffices

They check the displayed coefficients, power inequalities, Fourier
truncation, and final scalar margin, not the analytic assembly or the
published results themselves. The derivative theorem statement and
its constant bounds were read, not independently reproved. A fresh
hostile review of the derivative ratios, the Vaughan coefficients,
the pair summation and the Fourier minorant is still required.

### A6.31 Effective restriction to Pell indices 1 and 2

Plain statement: for integer n with log n≥95000, every positive
integer-coordinate Pell index k of a Brocard solution is at most 2.
In particular n≥2^140000 suffices. This is the effective version of
A6.28 as a written unconditional proof, conditional on correctness
of the analytic assembly A6.30. It does not require A6.24.

Proof idea: combine the odd-block divisibility formula with the
explicit odd-valuation mass, using a uniform bound on the possible
loss at primes dividing k.

In the notation of A6.23 take A=t_1²−1≥3, where t_1 is the
first coordinate of the fundamental positive integer Pell solution,
and let F=log(n!). We have A^k≤n!, and
O_5(n)|Ak² by A6.23 (Sanna Corollary 1.7, p.119, statement reread
in the author-uploaded full text). In particular
log A≥log O_5−2log k≥W−2log k. Since log3>1,
k≤F/log3≤nt, so log k≤log n+log(log n)≤2log n≤n
at these n. The scalar identities

    γ−1/3 =3181253/7680000000,
    (γ−1/3)·95000 >11

imply W≥n(t/3+3). Hence W−2log k≥F/3+n>F/3.
If k≥3, k log A≤F gives log A≤F/3, a contradiction.
For n≥2^140000, log n≥140000 log2>140000·69/100>95000:
the positive atanh series gives log2>2/3+2/81=56/81>69/100.
No upper bound on k beyond k≤F/log3 and no fixed-k
asymptotic have been used. This rules out the cubic Pell
factorization as a special case, but is not an all-n
classification. A6.24 plus A6.32 would leave only indices
1 and 2 through 10^8, with the implication depending on
the unreviewed written claims. The gap between the finite
and analytic intervals remains. No unrestricted Brocard
result or maximal-order statement follows.

### A6.32 Dual exact cubic Pell-index scan through 100 million

Plain statement: the necessary conditions e3≥3 and
16M(n)^3<n! of A6.26 have no surviving index in
4≤n≤100,000,000. Computed by two independent exact methods.
This extends A6.27 by a factor of ten. It does not scan
unrestricted Brown numbers or the normalized cubic-neighbor
equation of A8.

Use scripts/arithmetic/pell_cubic_scan.cpp. Both algorithms
evaluate the sufficient integer rejection margin

    256+3 Σ_p r_p w_p−Σ_p e_p(w_p+1),

where w_p=floor(log₂(p^64)), e_p=v_p(n!), and
r_p=v_p(M(n)) in A6.26. Set r_3=0 for e3<3 and reject
that case separately. With w_p≤64log₂ p<w_p+1,
a nonnegative margin gives 16M(n)^3≥n!, contradicting
A6.26; strict negative margins are retained as candidates.
No floating logarithms are used.

Method A sieves by Eratosthenes and uses the identity
e_p(n!)=j+v_p(j!) throughout jp≤n<(j+1)p, accumulating
the signed changes into one 64-bit difference array.
Its weights are determined by the leading bit of the
exact integer p^64.

Method B uses a separate 16-bit smallest-prime-factor sieve,
factors each n and updates the raw valuations and margin
incrementally. It derives the weights from a table:
cut[w] is the least integer p with p^64≥2^w, found
by bisection; upper_bound on this sorted table gives
the correct leading-bit weight including repeated thresholds.
The top weight is determined from the leading bit of
limit^64; powers are exact arbitrary-precision integers.
It implements the three r_p cases separately from A.
The two complete survivor vectors are compared, not just
their counts. Both methods have a hard cap 10^8.
Here e_p≤10^8, 3e_p≤3·10^8<2^31, the smallest composite
factor is ≤10000, w_p<1728, and
Σ_p e_p(w_p+1)≤65log₂(n!)<65·27·10^8.
As r_p≤e_p, the absolute sum of margin contributions
is bounded by four times this value. A difference entry
is bounded by twice that total (two consecutive indices).
All signed accumulated margins and difference entries
fit easily in 64 bits. The two large arrays are used
sequentially. Boost headers supply multiprecision arithmetic;
no third-party Python dependency was added.

Reproduction from the repository root:

    g++ -O3 -std=c++17 -Wall -Wextra -Wconversion -pedantic \
        scripts/arithmetic/pell_cubic_scan.cpp -o /tmp/pell_cubic_scan
    /tmp/pell_cubic_scan 100000000
    python3 scripts/arithmetic/pell_tail_checks.py --binary /tmp/pell_cubic_scan

Actual runs with g++ 14.2.0 and Python 3.13.5:

    plateau scan completed: 0 survivors
    pointwise scan agrees
    range 4 100000000
    survivors 0:
    497 direct exact-factorial cumulative checks passed

The first full run completed in 27.60 s, peak 794880 KiB,
exit 0; a GCC warning came from Boost's generic left shift
in the threshold generation. To avoid it the final source
generates 2^w by repeated multiplication by 2, not shifts.
The warning-free revised run printed the same complete
result and elapsed=29.58 s, maxRSS=795008 KiB; the outer
execution wrapper timed out after this output. The 497
small-range regressions were run successfully using this
final binary. In the third method, Python strips the exact
integer n! by trial division, compares cumulative candidate
lists for both C++ algorithms at every 4≤n≤500, and verifies
each nonnegative weighted margin against 16M^3≥n! exactly.
These small tests do not replace the two complete large scans.
There were no residual candidates requiring square-root or
trace tests. The numerical result depends on the necessary
condition of A6.26 for its mathematical interpretation.
No new independent proof review of A6.26 was performed.

### A6.33 Scalar inequality for the effective Pell-index tail

Plain statement: for real n>0, t≥95000, F≤nt,
W≥n((854393751/2560000000)t−8), and L≤n, one has
F/3 < W−2L.

Proof idea: since (γ−1/3)t≥11, multiply
t/3+3≤γt−8 by n>0 and use the two mass bounds.
Then W−2L≥F/3+n>F/3. Here L stands for log k in
A6.31; the bound on it and the prime mass estimates
are hypotheses, not established by this declaration.

Lean: `Brocard.PellIndex.effective_odd_mass_margin`. The proof uses rational linear
arithmetic followed by multiplication by a nonnegative real. The merged project
builds and the declaration passes the axiom audit.


## A6, continued — adaptive optimization of the explicit Pell-index boundary

Continuation, 2026-12-08. The objective was to reduce A6.31's boundary
log n >= 95000, not to extend the finite scan. The resulting candidate
is log n >= 7440, with no change to the finite range A6.32. The numerical
certificate is exact, but the analytic assembly has not received an
independent hostile-referee review. Neither the parent workspace rule
files nor the pinned Lean toolchain were available. No full repository
build, checker run or axiom audit is claimed. No novelty or optimality
claim is made. All logarithms below are natural unless indicated.

### A6.34 Adaptive explicit lower bound for odd-valuation mass

Plain statement: put t=log n and let W=sum e_p log p over primes p>=5
for which e_p=v_p(n!) is odd. For all t>=7440,

    W >= n(t/3 - 1).

This is a candidate written proof using published explicit estimates
and an exact rational numerical certificate, not a formalized theorem.

Proof idea: allow Fourier degree, derivative order, and the decision
to keep the final floor term exact to depend on small intervals in
logarithmic prime scale. In the Vaughan Type II sum keep the geometric
decay in the longer variable's scale. Count only the dyadic product
blocks meeting the hyperbolic strip. For the upper endpoint near n
on bounded ranges of t, replace the Fourier estimate by an exact
odd-quotient-band sum and an explicit PNT error. The final scalar
contradiction uses the full 2-block in the k=3 case.

**Published inputs.** Juan Arias de Reyna (2024), Explicit van der
Corput's d-th derivative estimate, arXiv:2407.02094v1,
https://arxiv.org/html/2407.02094v1: Lemma 1 (Kusmin-Landau), Lemma
10 (14) (second derivative), Theorem 11 (15)-(16), and (19) with
Table 1 (A_d<8, B_d<6, C_d<11). The theorem and the constants
were checked in the HTML text. For Vaaler's sawtooth approximation
use the statement in I. E. Shparlinski (2024), Rational numbers with
small denominators in short intervals, Archiv Math. 122, 629-637,
Lemma 3.1 and (3.1), https://doi.org/10.1007/s00013-024-01993-z.
The original Vaaler paper was not independently checked. Ramaré and
Rumely (1996), Theorem 1 p.398, k=1, x0=10^30, epsilon=10^(-6),
https://ramare-olivier.github.io/Maths/rumely.pdf, supplies a uniform
relative theta error. Fiori, Kadiri and Swidinsky (2023), Sharper
bounds for the error term in the prime number theorem, Research in
Number Theory 9, article 63, arXiv:2206.12557v2, Corollary 14 (28),
p.8 of https://arxiv.org/pdf/2206.12557 supplies the decreasing
theta error used for the upper endpoint. The latter two statements
were checked against rendered PDF page images. These are unconditional
published inputs; their proofs are not reproduced here.

**1. Cells and phase derivative coefficients.** For r=1,2,3,
partition (1/(r+1),1/r] into cells (a,b]=(i/g,(i+1)/g],
g divisible by 12. In (n^a,n^b], the exact Legendre valuation
has r terms, including the case a=1/(r+1) since the lower
endpoint is excluded. Treat either all r floor terms by Fourier
approximation (m=r), or, if r>=2, keep the last floor term
exact and approximate only m=r-1 terms. Choose H=2^h-1 as specified
in the numerical schedule below.

Fix a nonzero frequency vector u_1,...,u_m, |u_i|<=H, with j
its first nonzero coordinate. Put f(x)=(n/2) sum u_i x^(-i).
On a nonempty subinterval of the dyadic block (P,2P] inside the
cell, n^a/2<=P<=n^b. All P>=2^16 H. For Type I put M=P/a0
where a0<=sqrt P, g(x)=f(a0 x), T=n|u_j|P^(-j), R=T.
For Type II use dyadic scales M,L, choosing M>=L and interchanging
coefficient sequences if necessary. Since a pair in the product
block meets (P,2P], P/4<ML<2P, so ML is P/2 or P. Put
m0=sqrt(P/2). Then M>=m0>=n^(a/2)/2. With the cutoffs
U=V=floor(P^(1/4)), L>P^(1/4)/2, giving 1/L<3 n^(-a/4).
For distinct l1,l2 in (L,2L], put Delta=|l1-l2|,
R=T Delta/L and g(x)=f(x l1)-f(x l2). In either case
T>=n^(1-jb), R<=T<=H n P^(-j).

For d=1,...,7 let v_i=i(i+1)...(i+d-1). The leading
d-th derivative magnitude divided by R M^(-d) is in

    [v_j/2^(j+d+1), v_j/2]             (Type I),
    [v_j j/2^(j+d+2), v_j j/2]         (Type II).

For the second assertion use the mean-value formula for the
reciprocal difference: there is l* between l1,l2 with

    x^(-j)|l1^(-j)-l2^(-j)| = j Delta (x l*)^(-j)/l*.

Both products at l1,l2 are in (P,2P], hence so is x l*.
For higher terms use the ratio of the two reciprocal-power
integrands, now including x, to obtain relative magnitude
at most (H/P) sum_{i>j} v_i i/(v_j j). This also bounds
the Type I ratio. The script checks the finite coefficient sum
<=2^15, so the total higher derivative magnitude is at most
half the leading one. With retain=1/2 and expand=3/2 if j<m
(and both 1 if j=m), take

    lambda0=retain min(v_j/2^(j+d+1),v_j j/2^(j+d+2)),
    Lambda0=expand v_j j/2.

Then lambda0 R M^(-d) <= |g^(d)| <= Lambda0 R M^(-d)
with constant sign on the common product subinterval.

**2. Inner sums and scale dependence.** For d>=3, D=2^d,
multiply Theorem 11 by interval length Y<=M and divide by M.
The remaining powers of Y are nonnegative for d>=3. The
normalized bound is at most the sum of

    8 (Lambda0/lambda0)^(2/D) M^(-2/D),
    6 ((Lambda0^2/lambda0) R M^(-d))^(1/(D-2)),
    11 (lambda0 R)^(-2/D).

Since M>=m0 and P>=n^a/2,

    R M^(-d) <= 2^(j+d) H n^(1-a(j+d/2)) (M/m0)^(-d).

Thus the terms are bounded respectively by

    A n^(-s1) (M/m0)^(-2/D),
    B n^(-s2) (M/m0)^(-d/(D-2)),
    C n^(-s3) (L/Delta)^beta,

where s1=a/D, s2=(a(j+d/2)-1)/(D-2),
s3=(1-jb)2/D, beta=2/D. Omit the pair factor in Type I.
The integer constants are ceilings of the corresponding positive
roots: A>=8(2 Lambda0/lambda0)^(2/D),
B>=6(2^(j+d)H Lambda0^2/lambda0)^(1/(D-2)),
C>=11 lambda0^(-2/D). Here the factor 2 in A comes from
m0>=n^(a/2)/2. The A constant also covers intervals with
floor Y<=d: A>=2(d+2) covers the trivial integer-point
count via M>=n^(a/2)/2.

For d=2, Lemma 10 gives the B and C terms with D=4;
take A=2, s1=a/2 and decay (M/m0)^(-1) for the short
interval case Y<1. The Type I decay factor may simply be
discarded. For d=1 use only a pure leading phase (j=m).
Check v=a(j+1/2)-1>0 and
Lambda0 2^(j+1)H exp(-v T0)<=1/2. Then |g'|<=1/2
throughout for t>=T0, and g' is monotone, of constant sign.
Lemma 1 and conjugation when needed bound the normalized sum
by C/R with C=ceil(1/lambda0): the minimum derivative
magnitude is lambda0 R/M, so cot(pi lambda0 R/(2M))
<= M/(lambda0 R). Here s3=1-jb, with pair factor L/Delta.

**3. Weighted prime sum.** Apply the exact Vaughan identity
as in A6.30 with U=V=floor(P^(1/4)). The short von Mangoldt
term is empty. The two Type I terms have a0<=sqrt P.
Monotone partial summation using tails costs at most log(2P)
for the inner log weight; for the other coefficient use
sum_{b|a0} Lambda_vM(b)=log a0. The harmonic sum over a0
is <=1+(log P)/2<=log(2P), P>=2. Thus their combined
bound after division by P is 2 log(2P)^2 times the sum
of the Type I inner bounds divided by M.

For Type II the product of coefficient suprema is at most
log(2P), irrespective of interchanging the sequences.
Cauchy in the longer variable and expansion in the shorter
one costs 1/L for the diagonal in the squared bound after
division by (ML log(2P))^2. The shorter dyadic interval
contains L integers. For beta<1,

    sum_{l1!=l2}(L/Delta)^beta <= 2 L^2/(1-beta),

by integration of x^(-beta) from 0 to L. For beta=1
replace the coefficient by 2(1+log L). Each intersection
of two product intervals is again an interval and the
inner estimates apply. Take square roots termwise.
Since ML<=P, use this bound after division by P.

There are at most 2(log_2 P+1)<=3 log(2P) ordered dyadic
product blocks, because ML can take only two values.
For each longer scale M at most four blocks occur, so
for v>0,

    sum_blocks (M/m0)^(-v) <= 4/(1-2^(-v)) <= 4+6/v.

The last step uses log 2>2/3 and exp(x)>=1+x.
After the Cauchy square root this gives G1=4+6D for
d>=3 (16 for d=2) and G2=4+12(D-2)/d.
Use the smaller of these and the total block bound.
This improvement avoids summing the first two derivative
terms as if every block were at the shortest possible scale.

Removing proper prime powers costs at most
4 sqrt(P) log(2P)^2: count each exponent>=2 up to
log_2(2P), and at most sqrt(2P) bases per exponent.
After division by P it costs <=6 log(2P)^2 n^(-a/2).
Partial summation against 1/p, using the bound on every
initial subinterval of the selected dyadic piece, costs
exactly at most 1/P times the unweighted von Mangoldt
bound (the terminal term and integral weights sum to
at most the reciprocal of the left endpoint).

Let z=b t+1>=log(2P). For d>=2 the resulting bound for
the modulus of the prime sum with weights log(p)/p on
any dyadic piece is the sum of the following monomials:

    z min(G1,3z) ceil(sqrt A) exp(-s1 t/2)
    z min(G2,3z) ceil(sqrt B) exp(-s2 t/2)
    3 z^2 ceil(sqrt(2C/(1-beta))) exp(-s3 t/2)
    2 z^2 A exp(-s1 t)
    2 z^2 B exp(-s2 t)
    2 z^2 C exp(-s3 t).

For d=1 replace the six terms by

    3 z^2 sqrt(2C(1+z)) exp(-s3 t/2)
    2 z^2 C exp(-s3 t).

In either case add the diagonal term 6 z^2 exp(-a t/8)
using 3 sqrt(3)<6, and the proper-prime-power term
6 z^2 exp(-a t/2). These are the terms() of the script,
with the coefficient evaluated (and the square root
rounded up) at the left endpoint T0 of a t-interval.

The number of dyadic pieces in a cell is at most
2+1.5(b-a)t. If retaining the last floor exactly,
split additionally at jumps of floor(n/p^r); there are
at most n^(1-ra) additional pieces. Put eta=1-ra
in this case, and otherwise use no additional pieces.
Each coefficient at t>=T0 is bounded by the coefficient
at T0 times (t/T0)^3; even the harmonic pair loss in
d=1 has total growth at most power 5/2. Require
(s-eta)T0>=3 for every exponential saving s
(use eta=0 if all terms are approximated). Then
(t/T0)^3 exp(-(s-eta)(t-T0))<=1 by differentiation.
After division by t, the total cell error for one mode is
bounded by

    (1.5(b-a)+2/T0) sum c(T0) exp(-s T0)
    + (1/T0) sum c(T0) exp(-(s-eta)T0),

where the second line is included only for the exact last
term. Minimize over valid derivative orders 1..7 separately
for each leading nonzero coordinate j. This bound holds
uniformly for every t>=T0; no interpolation of sampled
factorial indices is used.

**4. Parity-specific Fourier minorant.** Let
psi(x)={x}-1/2, including at the integers.
Vaaler's approximation, in the form stated by Shparlinski
Lemma 3.1, supplies a real trigonometric polynomial psi_H
with zero constant coefficient, |hat psi_H(h)|<=1/(2 pi |h|)
for 0<|h|<=H, and

    |psi(x)-psi_H(x)| <= K_H(x)/(2(H+1)),

where K_H is the nonnegative Fejer kernel with coefficients
1-|h|/(H+1) for |h|<=H. Taking real parts if necessary
preserves the inequality. Define

    s(x)=(-1)^floor(2{x})=2(psi(x+1/2)-psi(x)),
    S(x)=2(psi_H(x+1/2)-psi_H(x)),
    E(x)=(K_H(x+1/2)+K_H(x))/(H+1).

Then |s-S|<=E, including at half-integer grid boundaries.
The E coefficients are nonnegative and supported on even
frequencies, E0=e0=2/(H+1), and their sum is 1:
E(0)=1 since H+1 is even and K_H(1/2)=0.
The S polynomial has only odd frequencies and mean zero.
Its coefficient norm is bounded by
(4/pi) sum_{1<=h<=H, h odd} 1/h
<= (4/3)(1+0.5 log H)
<= B_H=(4/3)(1+0.35 hbits), using pi>3 and log2<.7.

Use x_i=n/(2p^i). Its sign is precisely the parity sign
of floor(n/p^i). Write sigma=1 if all r terms are approximated,
or the exact sign of floor(n/p^r) if m=r-1. The polynomial

    Q=1-(sigma/2) prod S(x_i) -(1/2) prod(1+E(x_i))

is a minorant for the odd-valuation indicator: expand the
difference between the products of S and s using |s|=1
and |S-s|<=E. The absolute difference is at most
prod(1+E)-1. This argument also applies when sigma=-1.
On each piece where sigma is constant the mean is
c0=1-(1+e0)^m/2>0. The coefficient norm of all
nonconstant terms whose first nonzero coordinate is j is
bounded by

    (1+e0)^(j-1)(1-e0)2^(m-j)/2 + 1_{j=1} B_H^m/2.

Indeed the product of S has all frequencies nonzero,
and the product of 1+E has coefficient norm 2 in each
coordinate. This proves the coefficient() formula.

The prime theorem of Ramaré-Rumely with k=1 gives
|theta(x)-x|<=epsilon x, epsilon=10^(-6), for x>=10^30.
Every cell endpoint exceeds that threshold. Integration
by parts with endpoint cancellation gives

    sum_{n^a<p<=n^b} log(p)/p >= (1-epsilon)(b-a)t-2 epsilon.

The mean c0 is independent of sigma, so its contribution
sums without an additional endpoint penalty on exact pieces.
Subtract the sum of the coefficient-norm bounds multiplied
by the respective normalized mode errors of Step 3.
For each cell take the largest positive valid lower bound
over m and permitted H; discard cells with no positive bound.
Round each lower bound down to a multiple of 10^(-15).

**5. Direct upper endpoint on finite t-intervals.** The
bound of Fiori-Kadiri-Swidinsky, Corollary 14, implies for
u=log x in the stated large-x regime

    |theta(x)-x|/x <= 121.0961 (u/5.5666305)^(3/2)
                        exp(-2 sqrt(u/5.5666305))
                    <= 9.23 u^(3/2) exp(-.8476 sqrt u).

The rational comparisons are checked by squaring positive
constants; the function on the right decreases for u>=100
by its logarithmic derivative. For a finite interval
T0<=t<=T1, consider a grid endpoint a in [.98,1),
eta=1-a with eta T0>=6. Put h=floor(n^eta/2)>=50,
J=2h. For p>n/J>=n^a the factorial valuation is floor(n/p).
The exact contribution from the odd quotient bands
j=1,3,...,2h-1 is

    sum j(theta(n/j)-theta(n/(j+1)))
       >= n( (1/2) H_h - epsilon_a J ),

where H_h is the h-th harmonic number and epsilon_a
bounds the relative theta error for x>=n^a. Indeed the
main contribution for each odd j is n/(j+1), and the
two endpoint errors cost at most 2 epsilon_a n.
Convexity of eta t-.8476 sqrt(a t) gives

    epsilon_a J <= 9.23 T1^(3/2)
                 max_{t=T0,T1} exp(eta t-.8476 sqrt(a t)).

Use a downward rational rounding of the square roots
in the exponent, and an upward integer ceiling for sqrt(T1).
If the resulting exponent is not negative at both endpoints,
discard the option. The trapezoidal inequality for convex
1/x gives H_h>=log(h+1)+1/2-1/(2(h+1)).
Since h+1>n^eta/2, log 2<.7, h>=50,

    (1/2) H_h >= eta t/2 - .105.

Thus a direct lower bound divided by nt is
eta/2-(.105+error)/T0. Exclude all reciprocal cells
in r=1 with b>a, so the direct sum cannot overlap them.
There may be a gap between n^a and n/J; discarded primes
only weaken the bound. Optimize over these upper endpoint
choices including a=1 with zero direct contribution.
For an unbounded interval use only a=1.

**6. Exact covering and output.** In reciprocal cells use
e_p>=n/p-1. The loss is at most theta(n^bmax), where
bmax is the largest retained right endpoint, because cells
are disjoint. The script checks bmax<1 and
2 exp(-(1-bmax)T0)<=1/100; thus the loss divided by nt
is at most 1/(100 T0). All retained primes exceed 3.
The direct upper endpoint already uses exact valuations.

The certificate uses only integers and rational numbers.
In expneg(x) for rational x>=0, use an upper bound
l2=693148/10^6 for log 2, checked with the positive atanh
series at 1/3 and a geometric tail. For k=floor(x/l2),
if k>=140 use 2^(-140). Otherwise r=x-k l2>=0 and
exp(x)>=2^k sum_{i=0}^8 r^i/i!. Invert and round up
to multiples of 2^(-128). Integer ceiling roots are computed
by exact bisection. The lower bound for W/(nt) is compared
to 1/3-1/T1 on finite intervals, and 1/3 on the final
unbounded interval. These imply W>=n(t/3-1) throughout.
All endpoint and monotonicity checks are part of the proof
and program, not a finite sampling of n.

The following exact replay was performed with Python 3.13
using scripts/arithmetic/pell_adaptive_cutoff.py. For the
adaptive H choice, hbits ranges over 6,8,10,12,14,16;
otherwise the single value is fixed. The final column is
floor(10^9 times the positive rational margin over target).

| T0 | T1 | hbits | grid | upper endpoint | retained cells r=1,2,3 | margin |
| ---: | ---: | :--- | ---: | :--- | :--- | ---: |
| 7440 | 7450 | adaptive | 1200 | 397/400 | 591,200,2 | 4433 |
| 7450 | 7500 | adaptive | 1200 | 397/400 | 591,200,2 | 20790 |
| 7500 | 7750 | adaptive | 1200 | 397/400 | 591,200,3 | 115335 |
| 7750 | 8000 | adaptive | 1200 | 397/400 | 591,200,4 | 628420 |
| 8000 | 8250 | 12 | 2400 | 2383/2400 | 1183,400,5 | 28787 |
| 8250 | 8750 | 12 | 2400 | 2383/2400 | 1183,400,8 | 608395 |
| 8750 | 9250 | 11 | 2400 | 149/150 | 1184,400,15 | 1705826 |
| 9250 | infinity | 11 | 2400 | 1 | 1185,400,27 | 136217 |

The number of r=2 cells with the final term exact was 9 in
the first four intervals, 19 in the following three, and
20 in the tail. No r=1 or r=3 cell used that option.
All eight intervals passed; the run took 26.39 seconds.
Python bytecode compilation also succeeded. Reproduce:

    python3 scripts/arithmetic/pell_adaptive_cutoff.py

The adjacent trial

    python3 scripts/arithmetic/pell_adaptive_cutoff.py --trial 7435 7450 0 1200

gave a negative margin (floor(10^9 margin)=-6867).
This is a failure of this particular sufficient certificate,
not a counterexample to the desired mass inequality or a
lower bound on the best possible cutoff. Several coarser
parameter choices and uniform derivative orders were explored
before retaining the above schedule. No claim is made that
a different partition or sharper estimate cannot do better.

### A6.35 Improved effective Pell-index restriction

Plain statement: if log n>=7440, any Brown solution has
positive integer-coordinate Pell index k<=2. In particular
n>=2^10736 suffices. Written proof conditional on the correctness
of A6.34's analytic assembly, with no independent review.
This replaces the candidate boundary in A6.31.

Proof idea: use A6.34 in conjunction with the full 2-block
for k=3 and with A6.23 for k>=4. This permits a small deficit
from the critical mass fraction 1/3.

Put F=log(n!), t=log n, A=x_1^2-1>=3 for the fundamental
positive integer Pell solution. The integral upper bound
F<=n(t-1)+1+t and n=exp t>=t^2/2 give
F<=n(t-.99) for t>=7440. Legendre's binary digit identity
gives e_2>=n-t/log 2-1, hence
e_2 log 2>=.693n-t-1>=.69n.
For k=3 the identity n!=A(4A+3)^2 forces every full
odd-valuation block of p>=5 into A, since gcd(A,4A+3)
divides 3, and forces the entire 2-block into A since
4A+3 is odd. Thus log A>=W+.69n>=n(t/3-.31).
But F/3<=n(t/3-.33), contradicting A^3<=n!.

For every k>=4, use A6.23 (Sanna Corollary 1.7)
to get log A>=W-2log k. Since A^k<=n! and A>=3,
k<=F/log 3<=nt, hence log k<=2t and
2log k<=4t<n/100. This yields
log A>=n(t/3-1.01)>nt/4>=F/k, a contradiction.
The scalar comparisons at t>=7440 were checked rationally
by the same certificate. As 10736*.693>7440, the
integer-power boundary follows. This argument does not depend
on the unreviewed all-n restriction A6.24.

The new logarithmic boundary is 95000/7440 times smaller,
a reduction of about 92.17 percent. The cubic Pell-index
scan remains A6.32 through 10^8; no extension of that scan
is claimed. Even with the candidate analytic result the
finite gap 10^8<n<exp(7440) remains, and Pell indices
1 and 2 are not addressed. Independent review, a sharper
analytic method or new structural restrictions are still
needed. The original Brocard conjecture is not solved.

### A6.36 Scalar adaptive Pell-index margin

Plain statement: let n,t,F,W,A,L be reals with n>0,
t>=7440, F<=n(t-.99), W>=n(t/3-1), 2L<=n/100,
A>=0, and k a natural number with k*A<=F.
If k=3 implies W+.69n<=A and k>=4 implies W-2L<=A,
then k<=2. Here A represents log(x_1^2-1), not the
integer A used in A6.35. This is only the conditional
scalar step, not the proof of any analytic input.

Proof idea: if $k=3$, the lower bound on $A$ gives $3A\ge n(t-0.93)$,
which exceeds $F$. If $k\ge4$, then $A\ge n(t/3-1.01)>nt/4$ for
$t\ge7440$. Since $A\ge0$, this gives $kA\ge4A>F$. Both cases
contradict the assumed capacity $kA\le F$.

Lean: `Brocard.PellIndex.adaptive_pell_index_margin`. The proof uses linear arithmetic
and multiplication by positive reals. The merged project builds and the declaration
passes the axiom audit.


## A8, continued: cubic valuation capacity and fixed bands

Research branch: research/A8-cubic-factor-capacity. ChatGPT GPT-6.2, 2026-12-07.
No priority claim. Scope: normalized neighbors N=n!/4=u^q v, with u≥2 and
v=u^q±1>0. This does not address arbitrary Brown solutions. All new
mathematical claims are heuristic under the repository's evidence convention
until independently refereed or built. The workspace parent AGENTS.md and
rules/mathematics.md were not available via the repository connector. Local
Lean 4.24.0/Mathlib build and axiom audit were unavailable; the Lean source
below is draft. The existing project tooling's rendering algorithm was
reproduced and checked against the baseline before generating the index/imports.

### A8.46 Fixed-exponent finiteness from Sander's distribution theorem

Plain statement: for any fixed integer q≥3, there are only finitely many
n≥4 for which N=u^q v with u≥2 and v=u^q±1>0. The conclusion is qualitative;
no upper bound for the last possible n is extracted. This is a fixed-q
consequence of the proposed A7.5 mass law, not its stronger uniform-in-modulus
assertion. The following written derivation uses a published result whose
statement and notation were inspected, independently of the 2026 preprint.

**Published input:** J. W. Sander, Prime power divisors of binomial coefficients,
J. Reine Angew. Math. 430 (1992), 1–20, Theorem 3, p. 14, with p. 2 notation
(https://d-nb.info/1211032906/34). For integer J≥1, real x and
2≤P≤x^(1/J), the number of primes p≤P with all {x/p^j}<σ_j, j=1,…,J,
is (product σ_j)π(P) plus an error bounded, for fixed J and ε>0, by

    O((P^(1-c Λ(P,x)) + P^((J+2)/2+ε) x^(-1/2)) (log x)^(4J)),
    Λ(P,x)=(log P/log x)^2, c>0.

Theorem 2 (p. 13) and the notation page were also inspected. The full
published proof was not rechecked. Ma Yicen, arXiv:2609.37460, Theorem 1.1
and §§2–6, separately assert/propose the fixed-modulus weighted result and
polynomial capacity consequences; the text explicitly asks for specialist
review and supplies no numerical onset. We do not assume its proof.

**Proof idea:** fix h≥2, residue c0 and a closed power-coordinate band
1/(J+1)<a<b<1/J. Here v_p(n!)=sum_{j=1}^J floor(n/p^j).
Apply Sander at x=n/h. For all n^a≤P≤n^b the size hypothesis holds once
n is large enough, since b<1/J. The first error term divided by P
has power saving: Λ(P,x)≥a² for large n. For the second, divided by P,
choose ε>0 with b(J+2ε)<1; then
P^(J/2+ε)x^(-1/2)≤sqrt(h)n^((b(J+2ε)-1)/2).
The logarithmic factors are absorbed by decreasing a positive exponent.
Consequently the discrepancy is O(P^(1-δ)) uniformly over this range for
some fixed δ>0 depending on h,J,a,b. For a lower endpoint 0 in a box use
the identically empty counting function; upper endpoint 1 is allowed.

Partition the fractional-part torus into the h^J half-open boxes with
coordinate intervals [k/h,(k+1)/h). Inclusion-exclusion of Sander's anchored
boxes counts each exactly, with discrepancy O(P^(1-δ)).
The identity

    floor(n/p^j) mod h = floor(h {n/(h p^j)})

is exact, including boundary values. Exactly h^(J-1) of the h^J boxes
have coordinate labels summing to c0 modulo h, so their union has volume
1/h. The counting function for this union up to P is π(P)/h+O(P^(1-δ));
below n^a it is merely a box condition, not necessarily a valuation condition.
Subtracting the endpoint at n^a removes those primes. By partial summation
with weight log p/p, the discrepancy contributes O(n^(-aδ) log n)
(up to a constant depending on δ and the fixed band). The main term is
1/h times the prime Mertens sum, hence ((b-a)/h)log n+O(1).

Legendre's formula yields
v_p(n!)=n/p+O(1+n/(p(p-1))); over all p≤n the weighted replacement error
is O(n), using θ(n)=O(n) and convergence of sum log p/(p(p-1)).
Thus on the fixed band the valuation mass divided by log(n!) tends
to (b-a)/h. For any η>0, cover all but total width η of [0,1] by finitely
many such interior bands: first remove (0,ε), then small neighborhoods of
the finitely many 1/j above ε and the endpoint 1. The omitted valuation
mass is at most (η+o(1))log(n!), by the same replacement and Mertens estimate.
Take n→∞ at fixed cover, then η→0. This proves

    sum_{p≤n, v_p(n!)≡c0 (mod h)} v_p(n!) log p
      = (1/h+o(1))log(n!).

This argument does not give a rate uniform in h or moving endpoints.
For N=n!/4 only the p=2 valuation changes; its whole contribution is O(n).
So with h=q and c0=0, C_q from A8.29 satisfies log C_q=(1/q+o(1))log N.
Since N≤2 C_q², infinitely many solutions with fixed q would require
1≤2/q in the limit, impossible for q≥3. Equivalently, for cubic q=3,
log C_3/log N→1/3, below the required 1/2. This proves the claimed
qualitative finiteness if the written inference from Sander is accepted.
Together with A8.45 it would imply finitely many normalized odd-prime-power
neighbors, not finiteness of the original Brocard problem.

**Effective variant:** for q=3, four interior bands with endpoints (in
units of 1/200) (101,199), (67,99), (51,66), (41,49), respectively J=1,2,3,4,
have combined width 153/200. Nonzero residues mod 3 therefore carry
(51/100+o(1))log N on just these bands. A certified error smaller than
1/200 of log N would leave enough mass outside C_3 to contradict A8.29
for large n. Sander's constants are not numerical here. This avoids
the arbitrary-small-prime endpoint argument if a cutoff is sought.
A8.48 develops an alternative using only J≤2.

### A8.47 Two-band cubic exclusion margin

Plain statement: put F=log N and let W be the log of any positive divisor
of D_3 (A8.30). If F>112 log 2 and W≥17F/96, a normalized cubic neighbor
is impossible. More generally the scalar hypotheses F>112 log 2,
6W≤F+7 log 2 and 17F≤96W are inconsistent.

Proof idea: A8.30 gives D_3^6≤128N and hence 6W≤F+7 log 2. Multiply by
16, obtaining 96W≤16F+112 log 2; compare with 17F≤96W. This also gives
a purely integer formulation: if E|D_3 and E^96≥N^17 while N>2^112,
the same contradiction follows by raising A8.30 to power 16 and
cancelling N^16. No estimate for W is included in the Lean theorem.
For n≥64, N>2^112 follows just from the last 32 factors of 64!,
all >32. The constant 17/96 is strictly between 1/6 and 3/16.

Lean: `Brocard.OddCapacity.cubic_band_margin`. The full pinned build and axiom audit were completed during the A8.61 continuation.

### A8.48 Two-band inert-prime mass and a quantitative target

Plain statement: let I_2=(n^(11/32),n^(15/32)] and
I_1=(n^(17/32),n^(31/32)]. For n≥8 neither contains 2. For p in I_r
let e=floor(n/p)+...+floor(n/p^r)=v_p(N). Define E as the product of p^e
over both bands with p≡2 (mod 3), e not divisible by 3. Then E|D_3.
The proposed restricted mass law is

    log E = (3/16+o(1))log N,

so a uniform absolute mass error ≤F/96 gives the A8.47 threshold. The
band widths sum to 9/16, and (1/2)(2/3)(9/16)=3/16. One needs the
joint distribution with the prime residue class; multiplying two unrelated
marginal frequencies would not justify this number.

**Analytic proof attempt with an explicit saving exponent.** Adapt
Ma Yicen's draft Theorem 3.1 (arXiv:2609.37460, §§2–5) as follows.
The derivative inequality used is J. Arias de Reyna, arXiv:2407.02094,
Theorem in abstract: if d≥3, 0<λ≤g^(d)≤Λ on a length Y interval,
floor(Y)>d, then with K=2^d the normalized exponential sum is bounded by

    11 max((Λ/(λ Y))^(2/K),
           (Λ²/λ)^(1/(K-2)), (λ Y^d)^(-2/K)).

A negative derivative is handled by conjugation. This statement was read,
not its proof. We give details of the AP extension, rather than assuming
that the draft's theorem already covers progressions.

Fix r=1 or 2 and a nonzero fixed integer frequency vector t=(t_1,…,t_r).
For any interval J in a dyadic block (P,2P] intersected with I_r define
f(x)=(n/3)sum t_j/x^j. Use additive characters modulo 3 to select
p≡2: it suffices to bound the prime sums of
log p times e(f(p)+k p/3), k=0,1,2, where e(z)=exp(2πiz).
Let j0 be the first nonzero coordinate and T=nP^(-j0). By the fixed
band endpoints, P^(1/32)≪T≪P² (the constants may depend on the
frequency). The lower exponent follows from 1/(31/32)-1=1/31
in I_1 and 1/(15/32)-2=2/15 in I_2; the upper exponent follows
from 1/(11/32)-1=21/11<2, allowing for dyadic endpoint constants.

Apply Vaughan's identity with U=V=floor(P^(1/4)):
Λ=Λ_{≤V}+μ_{≤U}*log−μ_{≤U}*1*Λ_{≤V}+μ_{>U}*1*Λ_{>V},
with convolution and subscripts denoting argument restriction.
The first term vanishes for sufficiently large P. Type I inner
variables have scale M≫P^(1/2), coefficient at most log P in the
third term since sum_{d|a}Λ(d)=log a; the log inner weight of the
second term is removed by partial summation. Differentiating the
reciprocal phase after substituting the product of outer and inner
variables, its derivative of order d=12 has constant sign and
size comparable to T M^(-12). The linear additive twist disappears
under differentiation. For the leading j0 term the higher reciprocal
term, if present, is a relative O_t(P^(-1)) uniformly in the inner
variable, so this comparison holds beyond a frequency-dependent
constant.

On any subinterval of length Y≪M with scale A between ≫P^(1/64)
and ≪P², and derivative magnitude ≍A M^(-12), M≫P^(1/4),
multiply the derivative inequality by Y. Each term is bounded
by O(M) times, respectively, M^(-2/4096),
(A M^(-12))^(1/4094), A^(-2/4096); this uses the positive powers
of Y after multiplication. They are O(M P^(-1/131072)) since
M^(-12)≪P^(-3). Short subintervals floor(Y)≤12 have O(1) terms
and satisfy the same bound after increasing a constant. Thus Type I
is bounded by P^(1-1/131072) times powers of log P.

For Type II write a_m=μ(m) supported at m>U and
b_l=sum_{d|l,d>V}Λ(d)≤log l, l>V. In a dyadic block m≈M,l≈L,
ML≈P and both scales ≫P^(1/4). Use Cauchy–Schwarz in m,
then expand the square in l. The admissible m for each l-pair form
an interval (product restrictions intersect two intervals). For
l_1≠l_2, Δ=|l_1−l_2|, the reciprocal difference phase has derivative
of order 12 with magnitude ≍(T Δ/L) M^(-12). For r=2 and j0=1
the higher-term ratio is O_t(P^-1), even for Δ=1, by the mean
value theorem on l^(-j); for a single term there is no cancellation.
The additive linear difference k m(l_1−l_2)/3 again has zero
12th derivative. The diagonal and close pairs Δ≤LP^(-1/64)
are O(L²P^(-1/64)+L) in number and use the trivial O(M)
inner bound. Other pairs have A=TΔ/L≫P^(1/64), A≪P² and
are bounded by the subinterval derivative calculation. The square
is therefore ≪M²L²(log P)²(P^(-1/64)+L^(-1)+P^(-1/131072)).
Taking square roots and summing O(log²P) blocks absorbs all
logarithms with a fixed loss. Removing prime powers costs
O(P^(1/2)log²P). This proves, subject to independent review,
for every fixed t≠0 and k, uniformly over J,

    sum_{p in J} log p e(f(p)+k p/3) ≪_t P^(1-2^(-20)).

All constants are still implicit; this is not a numeric cutoff.

For t=0 use the prime number theorem in the fixed AP p≡2 mod 3.
By the exact fractional-part identity from A8.46, the selected
nonzero valuation residues are a union of 3-adic grid boxes of total
volume 2/3 in dimension r. This is a torus grid, not a statement
about p-adic numbers. Approximate the indicator above and below by
fixed trigonometric polynomials with integral error ε (continuous
majorants/minorants across a neighborhood of the box boundaries,
uniform trigonometric approximation, then shift by the uniform error).
For any fixed ε the nonconstant terms satisfy the AP prime-phase
estimate; partial summation with 1/p and summation over dyadic blocks
gives o(log n), since P≫n^(11/32). The constant terms give (2/3+O(ε))
times the AP Mertens sum on each band, (b-a)/2 log n+O(1) or o(log n).
Take n→∞ then ε→0. Replace n/p by e using the O(n) error from
A8.46 and divide by F=log N. The claimed 3/16 limit follows.
No prime-index/valuation independence assumption is used.

**Quantitative target and limits.** Fix the Fourier approximation error
once, for example small enough to spend ≤F/192 of the mass error.
Bound the finitely many frequency constants, the dyadic and AP Mertens
errors and the Legendre replacement explicitly, leaving another F/192.
This would imply A8.47 for all n beyond a computable threshold, but the
threshold may be extremely large because the phase exponent is tiny.
One must still bridge from the dual scan A8.36 (through 10^6) to that
threshold. The proof has not passed independent hostile review; in
particular, uniformity of the Type II constants and quantitative
Fourier approximation need checking.

**Integer diagnostic (one method; not a new computed claim).**
scripts/arithmetic/cubic_band_certificate.py computes band endpoints via
integer 32nd roots of n^a, uses Eratosthenes and exact valuations, and brackets
64 log₂ E by L,H with p^64 bit lengths. The upper bound U for
64 n log₂ n uses n times bit_length(n^64). Since N≤n^n, 6L>U+7·64
is sufficient for rejection. It is intentionally weaker than using log N.
Output from the local Python run:

    n          L           H           U           decision
    100        5398        5415        42600       inconclusive
    1000       122874      123227      638000      rejects
    10000      1466384     1469141     8510000     rejects
    100000     17568726    17594756    106400000   inconclusive
    1000000    224324505   224606833   1276000000  rejects
    10000000   2702835487  2705791197  14890000000 rejects

Reproduction: python3 scripts/arithmetic/cubic_band_certificate.py
100 1000 10000 100000 1000000 10000000 (one command).
Regression checks locally: exact products using independent trial-division
primality, exact p^32 comparisons and full Legendre sums on each
8≤n≤500 (493 indices) enclosed by L,H, and every diagnostic rejection
checked against E^6>128N. Also 297 root endpoint cases m^32−1,
m^32,m^32+1 for 1≤m≤99. These tests are not a dual-method exclusion
scan over a continuous range. The inconclusive n=100000 is a concrete
warning against extrapolating from samples. No claim has been promoted
to computed, derived or formalized in this session.

**Next steps:** referee A8.46 (the fixed-h result is independent of
the Ma preprint), then choose the four-band Sander or two-band AP route
to explicit constants. The present AP derivative order is selected for
simplicity, not optimality. Build and audit A8.47 with the pinned toolchain.

## A7 and A8, continued: uniform valuation tail, effective cubic bound, and unit filter

Research branch: research/A8-cubic-factor-capacity, continued session (ChatGPT
GPT-6.2, 2026-12-07). No priority or novelty claim. A7.5 previously sketched
the large-modulus argument; this session expands its quantifiers and estimates.
A8.50 supplies explicit constants for the A8.48 two-band method. The results
remain written, unreviewed derivations; their analytic parts are not proved in
Lean. The workspace parent AGENTS.md and rules/mathematics.md, Lean 4.24.0
and pinned Mathlib are unavailable in this environment. No full repository
build, axiom audit, or full tooling test suite was performed. Python 3.13.5
was available for the new standalone computations. The generated index and
Lean import/audit lists were regenerated by reproducing the repository renderer
and checking it against the previous commit. No main-branch change.

### A7.7 Uniform large-modulus valuation tail via a fixed torus grid

Plain statement: write F_n=log(n!), e_p=v_p(n!), and define the weighted
mass of a set of primes by sum e_p log p / F_n. For every ε>0 there
exist H and n0 such that for every n≥n0, integer h≥H and residue
0≤r<h, the mass of all p≤n with e_p≡r (mod h) is at most ε.
Together with the fixed-modulus argument of A8.46, this establishes the
written proof of the uniform A7.5 law, including variable band endpoints.

**Elementary estimates.** Legendre's formula gives

    n/p−1 ≤ e_p ≤ n/(p−1),
    |e_p−n/p| ≤ 1+n/(p(p−1)).

The weighted error of replacing e_p by n/p, over *any* subset of
p≤n, is O(n), since θ(n)=O(n) (Chebyshev) and
sum_{m≥2} log m/(m(m−1)) converges. Applied to the full factorization,
this and log(n!)=n log n+O(n) also prove the needed elementary Mertens
estimate sum_{p≤y} log p/p=log y+O(1) for real y≥1. Consequently a
multiplicative interval (Y,Z] with 1≤Y≤Z≤n has mass

    log(Z/Y)/log n + O(1/log n),

uniformly in the endpoints. The total weighted replacement error
is O(n), not O(n) per prime.

If e_p=s>0, A7.2 gives n/(s+1)<p≤n/s+1. Here s≤n−1, so the ratio of
the endpoints is at most 4: (1+1/s)(1+s/n)≤4. The mass of a single
positive valuation s is O(1/log n), uniformly in s. Valuation zero
does not occur for p≤n. Endpoints p>X+1 below will use this fact.

**Sander input.** Rechecked the rendered original p. 2 (definition of
Λ) and p. 14 (Theorem 3), L26, https://d-nb.info/1211032906/34.
For fixed integer J≥1 and fixed interior band
1/(J+1)<a<b<1/J, Sander gives box discrepancy O(P^(1−δ)) for some
δ>0, uniformly for X^a≤P≤X^b as real X→∞, for the fractional-part
vector ({X/p},...,{X/p^J}). Indeed the first relative error is
P^(−c(log P/log X)^2)≤P^(−ca²), the second is
P^(J/2+η) X^(−1/2) with b(J+2η)<1, and log powers can be absorbed
by a smaller fixed saving. Inclusion-exclusion for a fixed box and
Abel summation show that the sum of log p/p for primes in
(Y,Z] within this band and in a specified box B equals

    vol(B) log(Z/Y) + O(1),

uniformly for X^a≤Y≤Z≤X^b. The discrepancy part is
O(Y^(−δ) log Y), and the main-term Mertens error is O(1).
For a fixed finite collection of boxes the constants are fixed.
No assertion about a shrinking box with an uncontrolled error is needed.

**Proof idea for large h.** Choose any 0<η<1/10. Cover all but total
length η of (0,1] in power coordinates by finitely many disjoint
interior bands as above (omit a neighborhood of 0, the finitely many
1/J in the remaining region, and 1). Let Jmax be the maximum J.
Set X=n/h. For p>X+1, e_p≤n/(p−1)<h, so a selected positive
valuation is exactly r, with O(1/log n) mass by the preceding estimate
(and no primes if r=0). The short strip X<p≤X+1 contributes at most
one prime of mass O(1/log n); this is uniform because e_p log p≤
n log p/(p−1)≤n.

For p in an interior X-band (X^a,X^b] with X≥2, put
z_j={X/p^j}. Legendre's formula gives

    e_p/h = sum_{j=1}^J X/p^j + E,
    −J/h ≤ E ≤ X/(p^J(p−1)) ≤ 2 X^(1−(J+1)a).

In the upper bound we used p≥2; the tail includes *all* terms after J,
not merely the first omitted floor. Thus e_p≡r mod h implies
that sum z_j modulo 1 lies within circular distance
J/h+2 X^(1−(J+1)a) of r/h. Choose H≥2Jmax/η and X0 sufficiently
large, depending only on the finite cover and η, so this radius is
at most η for every h≥H, X≥X0. Increase H if necessary to 1/H≤η.

Partition the torus into a *fixed* R^J grid of half-open cubes,
where R≥Jmax/η. A grid cell that meets the arc condition is
entirely contained in the inverse image of the arc of radius
η+J/R≤2η under sum modulo 1. This inverse image has volume 4η:
for fixed other coordinates, the first coordinate ranges over
an arc of length 4η. The union of such cells has volume ≤4η,
even at the wrap-around point 0, and all cells belong to a fixed
finite grid independent of h,n,r. Sum the preceding weighted
Sander estimate over the selected cells. The contribution of a band
to sum log p/p is at most 4η(b−a) log X+O_eta(1), uniformly in r/h
and X≥X0. Missing power bands have total weight at most
η log X+O_eta(1) by Mertens, including the near-zero band. For X<X0
the entire range p≤X+1 has only O_eta(1) reciprocal-log weight.
In all cases, adding the short strip, exact-valuation mass and
the global O(n) replacement error gives a total selected mass

    ≤ 5η log X / log n + O_eta(1/log n)    (X≥X0),
    = O_eta(1/log n)                     (X<X0).

Since log X≤log n in the first case, this is at most 5η+o(1)
uniformly in h≥H,r. Choosing η before H,n0 proves the tail. This
argument permits h>n and r>n; the exact-valuation case is then empty
or a single positive valuation, never a zero-valuation contribution.

For the finitely many h<H, use the fixed-h proof in A8.46 on an
interior cover in n-power coordinates. Its box discrepancy and Abel
estimate are uniform in the endpoints of every intersection with
(n^a,n^b], so summing the intersections and letting the omitted width
tend to zero proves the fixed-h law uniformly in a,b. The maximum over
finitely many moduli and residues still tends to zero. For h≥H, every
sub-band has mass bounded by the total above, while (b−a)/h≤1/H.
This proves A7.5:

    sup_{0≤a≤b≤1; h≥1; 0≤r<h}
      |sum_{n^a<p≤n^b,e_p≡r (h)} e_p log p / F_n − (b−a)/h| → 0.

The case h=1 is just the elementary interval estimate, and a=b is
empty. The law for n!/4, n≥4, follows with additional O(1/log n)
absolute error: changing the entire p=2 contribution costs O(n) and
changing the denominator costs log 4. This is an absolute error,
not relative in 1/h.

**Literature relation.** Berend–Harmse L13, Trans. AMS 358 (2006),
p.1754 definition of ψ, p.1758 Conjecture 5.1, p.1759 Theorem
5.4(iii), all rendered pages inspected. Their stated fixed finite
union-of-progressions asymptotic follows from the fixed-h part:
take the lcm of progression moduli, reduce the union to a union of
residue classes up to finitely many exceptional positive valuations
(each of O(n) log mass), and substitute a=1−β, b=1−β1. The density
is the fraction of selected residues. This identifies the precise
relation to their conditional multiplicity criterion. Ma Yicen's
2026 preprint L27 already asserts the fixed-h, fixed-band law (abstract
read again; full text not retrieved in this continuation). No priority
claim or independently checked resolution of that literature question
is made. The argument here is subject to independent review of the
Sander application, especially the parameter uniformity.

### A8.49 Eventual uniform exclusion of normalized powers above squares

Plain statement: there exists a single n0 such that, for every n≥n0,
every integer k≥3 and u≥2, N=n!/4 cannot equal u^k(u^k±1)>0.

Proof idea: for every k>0, A8.29 shows N≤2 C_k², with C_k the
product of the full prime blocks of N whose exponents are multiples of k.
By A7.5 as expanded in A7.7, uniformly in k≥3,

    log C_k / log N = 1/k+o(1) ≤ 1/3+o(1).

Take the absolute error smaller than 1/12 and n sufficiently large
that log N>6 log 2. Then log N≤log 2+2 log C_k≤log 2+(5/6)log N
is impossible. This is uniform in k, including moving composite k;
it does not require the prime-exponent restriction A8.45 or an
arithmetic-progression refinement of Sander. The same argument for
the unnormalized m±1=u^k uses gcd(m−1,m+1)=2: odd-prime blocks in
the power have exponents divisible by k, and p=2 costs O(n) mass.
This says nothing about k=2, for which the capacity margin vanishes,
or a general Brocard solution with neither neighbor a higher power.

### A8.50 Explicit two-band cubic exclusion cutoff

Plain statement: for n≥2^(2^30) and u≥2, N=n!/4 cannot be
u³(u³±1). The bound is intentionally loose, but numerical and
unconditional on unproved prime-distribution conjectures if the
following written assembly is correct. The analytic estimates have
not passed independent review and are not formalized. This does
not settle the cubic problem: the gap from 10^6 to this cutoff is vast.

Notation: the bands I_r, r=1,2, are those in A8.48, of total width 9/16.
Write F=log N, W=log E where E contains exactly the prime-power blocks
of N in I_1∪I_2 with p≡2 (mod 3) and exponent not divisible by 3.
We give explicit bounds sufficient to invoke A8.47, without assuming
the asymptotic AP equidistribution in A8.48.

**1. Exponential sums with numerical constants.** Use Arias de Reyna,
arXiv:2407.02094v1, Theorem 11, eqs. (15)–(16), and the introduction's
bound A_d,B_d,C_d<11; https://arxiv.org/html/2407.02094v1. The
statement was rechecked, not the entire proof. Write e(z)=exp(2πiz).
Fix H=2^24, a nonzero integer frequency vector (t_1,...,t_r) with
max |t_j|≤H, and k∈{0,1,2}. On a subinterval J of (P,2P] intersected
with I_r put

    f(x)=(n/3)sum_{j=1}^r t_j x^(−j) + kx/3,
    j0=min{j:t_j≠0}, T=nP^(−j0),
    d=12, D=4096, s=2^(−17), ρ=s/2=2^(−18).

Take dyadic P with J nonempty; n^a/2≤P≤n^b for the corresponding
band (a,b), so P^(1/32)≤T≤8P²: the lower exponent 1/b−j0 is at least
1/31 for r=1 and 2/15 for r=2, and n≤(2P)^3 since a>1/3.
Assume P≥256H (proved at the final cutoff below).

We first bound inner integer sums with variable x on an interval
of length Y≤M at scale [M,2M], M≥P^(1/4)/4. Suppose the phase
g is of one of the following forms:

- Type I: g(x)=f(ax), x∈[P/a,2P/a], M=P/a, A=T.
- Type II: g(x)=f(xl1)−f(xl2), l1,l2∈[L,2L], x∈[M,2M],
  P/4≤ML≤2P, Δ=|l1−l2|>L P^(−1/64), A=TΔ/L.

For these forms P^(1/64)≤A≤8P². The derivative of order 12 of
the linear twist is zero. Its magnitude for the reciprocal part
is bracketed by

    λ=2^(−24) A M^(−12),
    Λ=2^40 H A M^(−12),

and its sign is constant. To check explicitly, differentiating
x^(−j) introduces the factor (j)(j+1)...(j+11), between 1 and
13!<2^33. In Type I the leading term has magnitude
(n/3)|t_j0|(j0)...(j0+11)(ax)^(−j0)x^(−12).
If j0=1 and a second term occurs its magnitude relative to this
is at most 13H/(ax)≤13H/P. For Type II the difference of the
j-th reciprocal powers satisfies

    j Δ/(2L)^(j+1) ≤ |l1^(−j)−l2^(−j)| ≤ j Δ/L^(j+1).

The j=2 to j=1 ratio of differences is exactly 1/l1+1/l2,
so the derivative ratio is at most 26H/(ML)≤104H/P<1/2.
The leading derivative lower bound in Type II, after allowing
half for the other term and using ML≤2P, is at least
(1/6)2^(−12−3j0−1) A M^(−12)>λ. The analogous Type I
bound is larger. The upper bound follows from ML≥P/4,
j0≤2, j0 Δ/L, 13! and the factor 3/2 for the other term;
even the upper estimate 13!·16·2H A M^(−12) is below Λ.
These bounds hold on the entire real subinterval, not only
at integer points.

For floor Y>12, conjugate if needed to use the positive-derivative
hypothesis and apply the cited theorem, multiplied by Y. With
Y≤M, M≥P^(1/4)/4, A≤8P² and A≥P^(1/64), the three terms are at most

    11 (2^64 H)^(1/2048) M^(1−1/2048)
      ≤ 32 H² M P^(−1/8192),
    11 M (2^104 H² A M^(−12))^(1/4094)
      ≤ 32 H² M P^(−1/4094),
    11 (2^24/A)^(1/2048) M
      ≤ 32 H² M P^(−1/131072).

For the second, A M^(−12)≤2^27/P. For the third the exponent
1−24/4096 of Y after multiplication is positive. Each of the
coefficient estimates by 32 follows for H≥1 by the displayed
powers of 2 (e.g. 2^(131/4094)<2). For floor Y≤12 there are at
most 14 integer points, bounded by 56 M P^(−1/4).
In particular, with C0=2^12 H² every such inner unweighted sum
over every subinterval has modulus at most C0 M P^(−s).
Half-open or closed endpoints in discrete dyadic blocks can be
represented by an interval of the form (X,X+Y] with the same
integer points and length at most M (the dyadic scales in Type II
are integers; if an endpoint is included use the appropriate
integer predecessor within the scale or an arbitrarily small
left extension, absorbing endpoint terms in C0). More directly
one can take all dyadic intervals as (M,2M] throughout.

**2. Explicit Vaughan assembly.** Let U=V=floor(P^(1/4)),
both at least 2. For Dirichlet convolution use the exact identity

    Λ = Λ_{≤V}+ μ_{≤U}*log
          − μ_{≤U}*1*Λ_{≤V}+ μ_{>U}*1*Λ_{>V}.

Here log denotes the arithmetic function log j, μ is Möbius,
1 is the constant arithmetic function and subscripts truncate
the argument. It follows by Λ=μ*log and log=1*Λ, since
μ_{>U}*1=identity−μ_{≤U}*1. Sum against e(f(x)) over J.
The first term vanishes. For the next two terms combine
short outer factors into a≤UV≤P^(1/2), so M=P/a≥P^(1/2).
In the μ*log term, Abel summation using the inner bound costs
at most 2 log(2P); in the threefold convolution the coefficient
at a is bounded by sum_{b|a}Λ(b)=log a≤log(2P).
The harmonic sum over a is at most 1+log(UV)≤2 log(2P).
The two Type I contributions together are therefore at most
6 C0 P (log(2P))² P^(−s).

For Type II write the variables m>U, l>V, with coefficient
μ(m)b_l where b_l=sum_{d|l,d>V}Λ(d)≤log l. Partition each
into dyadic intervals (M,2M], (L,2L]. Nonempty blocks satisfy
P/4≤ML≤2P, M,L≥P^(1/4)/4. By Cauchy in m, then expansion
in l1,l2, each pair has an inner m interval (intersection of
the two product intervals and the m block). There are at most
2M values of m and 2L values of l. Diagonal/close ordered pairs
Δ≤LP^(−1/64) number at most 2L(2LP^(−1/64)+3) and their
inner sums have modulus ≤2M. All far pairs use Step 1, and
|b_l1 b_l2|≤(log(2P))². The block sum S consequently satisfies

    |S|² ≤ (ML)² (log(2P))²
             (16 P^(−1/64)+24/L+8C0 P^(−s))
          ≤ (112+8C0)(ML)² (log(2P))² P^(−s).

Indeed L≥P^(1/4)/4 and 1/64,1/4≥s. The square root is
≤16 C0 ML log(2P) P^(−ρ)≤32 C0 P log(2P) P^(−ρ).
There are at most (4 log(2P))² blocks, since log 2>1/2.
The total Type II bound is 512 C0 P (log(2P))³ P^(−ρ).
Removing prime powers p^j, j≥2, costs at most
4 P^(1/2)(log(2P))² (count each exponent j≤log_2(2P) and
each base ≤sqrt(2P)). Thus for any such J,

    |sum_{p in J} log p e(f(p))|
       ≤ K P (log(2P))³ P^(−ρ), K=2^16 C0=2^28 H².

The bound includes all partial subintervals; constants are the
same for k=0,1,2. Orthogonality of the three additive characters
selects p≡2 mod 3 at no extra cost (coefficients of modulus 1/3).
A further Abel summation with 1/p costs at most 2/P, and at most
4 log(2n) dyadic blocks meet either band. Using P≥n^(11/32)/2
and (11/32)ρ>2^(−20), we obtain for each r and each nonzero t

    |sum_{p in I_r, p≡2 (3)}
          (log p)/p e((n/3)sum_j t_j/p^j)|
       ≤ 16K (log(2n))^4 n^(−2^(−20)).

No prime-residue statistical independence is assumed.

**3. Explicit trigonometric minorant.** Let δ=2^(−10).
For k=0,1,2 define the continuous periodic function g_k that
vanishes outside the k-th third of the circle, ramps linearly
from 0 to 1 over the initial length δ, stays 1 until the final
length δ, and ramps down to 0 at the right endpoint.
It has mean 1/3−δ and total variation of its derivative 4/δ.
Integration by parts twice (the derivative is piecewise
constant; its jumps give the second distributional derivative)
gives Fourier coefficient bound |a_t|≤1/(δ t²) for t≠0.
All coefficients have modulus ≤1 by the integral bound.
The Fourier series converges absolutely to g_k (continuous
piecewise linear function). The truncation at |t|≤H differs
uniformly by at most ε=2/(δH)=2^(−13).

Let G_r be the sum of products of the g_{k_j} over the
3^r−3^(r−1) tuples of labels with sum nonzero mod 3.
The supports are disjoint except zero-valued boundaries, so
G_r is a minorant of the indicator of the desired half-open grid
cells. Replace each factor by its Fourier truncation to obtain
the real polynomial Q_r. For r≤2, each product differs from
the original by at most 3ε (expand one factor at a time,
|truncated g|≤1+ε). There are at most 6 tuples, so the
total uniform error is ≤18ε<1/256. Therefore Q_r−1/256 is a
minorant of the exact valuation indicator at fractional parts
({n/(3p)},...,{n/(3p^r)}), by the floor identity of A8.46
and the exact Legendre formula in these bands.
Its constant coefficient c_r is

    (3^r−3^(r−1))(1/3−δ)^r−1/256
      ≥ 2/3−4δ−1/256 = 2/3−1/128.

It is positive and at most 1. All other coefficients have
modulus ≤6 and there are at most (2H+1)^r≤9H² frequencies.
Step 2 thus bounds the total nonconstant contribution, in
absolute value for each band, by

    6·9H²·16K (log(2n))^4 n^(−2^(−20))
       ≤ 2^50 H^4 (log(2n))^4 n^(−2^(−20)).

For t=log n≥2^29 this is less than 1. Indeed H=2^24,
log 2<1 and log(2n)≤t+1, so its logarithm is bounded by
146+4 log(t+1)−t/2^20. At t0=2^29, log(t0+1)<30,
giving 146+120−512<0; the derivative
4/(t+1)−2^(−20)<0 for t≥t0. At this same t,
log P≥(11/32)t−log 2>32≥log(256H), as required in Step 1.

**4. Prime mass and scalar contradiction.** Ramaré–Rumely L47,
Math. Comp.65 (1996), Theorems 1 and 2, p.398, rendered page
rechecked. For k=3,a=2 their two regimes imply for real x≥1

    |θ(x;3,2)−x/2|≤(3/1000)x+3 sqrt(x).

Indeed for x≥10^10 the relative error in Theorem 1 is at
most 0.004560 times x/2; below that the absolute error in
Theorem 2 is 2.072 sqrt(x). Partial summation over (Y,Z],
1≤Y≤Z, bounds sum log p/p in this residue class below by

    (1/2−3/1000) log(Z/Y)−6/1000−12/sqrt(Y)
      ≥ (49/100) log(Z/Y)−20.

The endpoint difference costs at most 6/1000+6/sqrt(Y);
the integral of the square-root error costs at most 6/sqrt(Y).
Thus the minorant and the <1 error in Step 3 give, summed
over the two bands,

    sum_{selected p} log p/p
      ≥ γ log n−42,
    γ=(2/3−1/128)(49/100)(9/16)=37191/204800.

The constant terms are nonnegative, at least the displayed
lower bound and at most 1, so the two constant losses ≤40
are valid. Legendre gives e_p≥n/p−1. For n≥10^10,
θ(n)≤2n by the k=1 case of Ramaré–Rumely Theorem 1.
No p=2 adjustment occurs because the bands exclude 2.
Consequently

    W≥n(γ log n−44),   F≤n log n,
    γ−17/96=2773/614400>1/256.

For log n≥2^29 we have (γ−17/96)log n>44, hence
96 W≥17 F. Also F>112 log 2 for n≥64 (A8.47).
Since log 2>1/2, n≥2^(2^30) implies log n>2^29 and
n≥10^10. Apply A8.30 to E|D_3 to get 6W≤F+7log 2,
contradicting A8.47. This completes the written candidate
effective exclusion; it does not depend on the conjectured
fixed-band AP asymptotic or the large-modulus A7.7 argument.

**Checks and bottleneck.** scripts/arithmetic/explicit_cubic_constants.py
was executed and gives

    gamma 37191/204800 margin 2773/614400
    cutoff n >= 2^(2^30); rational margins pass

It tests scalar inequalities using fractions and integers, not the
Vaughan, derivative, Fourier or partial-summation reasoning. The
analytic proof relies on the cited theorem statements, not numerical
extrapolation. First independent review should check Step 1 interval
endpoints, derivative lower/upper constants and uniformity for Type
II pairs, Step 2 convolution and Cauchy bounds, Step 3 coefficients
and minorant at exact valuation boundaries, and all numeric transitions.
The cutoff is too large for brute force, so even if accepted it leaves
a major finite gap. Improving the derivative order, using tighter
frequency truncation and direct interval estimates may reduce the
cutoff, but doing so by many orders of magnitude is a distinct task.

### A8.51 Prime-free unit refinement of the cubic factor capacity

Plain statement: for N=u³v with u≥2, v=u³±1>0, if p is prime and
p|u then, writing e=v_p(N) and U=N/p^e, one has 3|e and U is
a cube modulo p³. In particular at p=3 it is a unit cube modulo 9
(±1), and at p≡1 mod 3 its residue modulo p has cube character 1.
The product C* of the full prime blocks of N with 3|e and these
necessary unit tests is a refinement of C_3, and N≤2(C*)².

Proof idea: if p|u, write u=p^j w, j≥1, p∤w. Coprimality of
u³ and v gives e=3j and U=w³ v. Since v≡±1 modulo p³,
U≡(±w)³ modulo p³. For p=3 reduce modulo 9 and enumerate
the unit cubes 1,8. For p≡1 mod 3, a nonzero cube z³ satisfies
(z³)^((p−1)/3)=1 modulo p by Fermat; conversely this test
characterizes the cube subgroup in the cyclic group of order p−1.
For p≡2 mod 3 (including 2) every nonzero residue modulo p
is a cube, so the filter does not reject on that condition.
All full blocks that belong to u³ pass the tests, hence u³|C*;
N≤2u^6≤2(C*)² by adjacency. This is necessary, not sufficient,
and no assertion of independence of the prime-unit tests is used.

**Lean:** [`Brocard.OddCapacity.refined_cubic_capacity`](../lean/Brocard/Arithmetic/CubicUnitCube.lean)
derives the prime-free identity from adjacency, checks the unit tests and proves
both $u^3\mid C^*\mid C_3$ and $N\le2(C^*)^2$. The unit test at three uses
an exhaustive kernel proof in $\mathbb Z/9\mathbb Z$. The digit algorithm below
is separate from this bound.

**Digit recursion:** for an odd prime p take modulus m=p except
m=9 when p=3. More generally m is a power of p. Define
B_m(r)=product of i≤r with p∤i reduced modulo m, and let
G_m=B_m(m−1). Removing p powers from n! gives the recurrence

    U_p(n!) ≡ G_m^floor(n/m) B_m(n mod m) U_p(floor(n/p)!)
        (mod m).

Separate the factors not divisible by p, which repeat every m,
from the factors divisible by p, whose p-free contributions are
those of 1,...,floor(n/p). The base case n=0 is 1. Multiply by
4^(-1) mod m for N=n!/4 when p is odd. At p=2 removal of the
entire 2-power already cancels the division by 4, so the
same unit is used, with e_2=v_2(n!)−2. This calculation does
not require a factorial of size n! in the digit method.
The implementation is a small-n diagnostic, not yet a fast
large-n unit-character sieve; constructing a table of length p
for each large prime is expensive.

### A8.52 Dual exact cubic-unit capacity diagnostic through 500

Both methods of scripts/arithmetic/cubic_units.py were run with
--limit 500 in Python 3.13.5. Method A uses an Eratosthenes sieve,
Legendre valuations, the modular digit recursion and a power
test for p≡1 mod 3, with the mod-9 check at 3. Method B uses
trial-division primality, exact factorial division by successive
prime powers, and explicitly enumerates all cube residues in
the appropriate modulus (including inert p). The old and refined
products and eligible prime lists were identical at each n.

    range 4 500
    original capacity survivors 45
    refined capacity survivors 4 [34, 40, 41, 347]
    additional rejections 41

Intersect the refined list with the nine joint survivors of
A8.21: [40,41,347]. Thus [15,26,160,282,283,346] are rejected
without subset enumeration. This is not a new exclusion range:
A8.21 already handled all these indices, and its residual
checks for the three surviving indices remain necessary.
The comparison quantifies the strengthening of the single
cube-capacity inequality only.

Local tests/test_cubic_units.py: 3 passed. The first independently
compares 26,056 prime valuations and prime-free units for
4≤n≤500, the second checks the full scan, the third tests both
orientations for 2≤u≤200 at every p|u, including p=3 and 2.
These are finite checks and do not establish A8.51 generally.
No distribution theorem about moving-prime factorial units
was used; the searched translated-interval unit-distribution
literature concerns fixed primes and varying n, not the
fixed-n, varying-prime distribution needed for a mass theorem.
That distinction is a blocker for turning this refinement into
an independent asymptotic exclusion.

### A8.53 Rational scalar margin for the explicit cubic cutoff

Plain statement: for real n≥0, t≥2^29, F≤nt and
W≥n((37191/204800)t−44), we have 17F≤96W.

Proof idea: 37191/204800−17/96=2773/614400>1/256 and
2^29/256>44. Multiply the resulting scalar inequality
(17/96)t≤(37191/204800)t−44 by n≥0. Chain with the two
hypotheses and multiply by 96. This separates the last
arithmetic step from all analytic estimates in A8.50.
A8.47 then excludes the cube given F>112 log 2 and its
capacity inequality.

Lean: `Brocard.OddCapacity.explicit_cubic_mass_margin` (built and audited).

## A8, continued: third derivatives and a 100-million-index exact scan

Research continuation on research/A8-cubic-factor-capacity (2026-12-08).
ChatGPT GPT-6.2. No novelty or priority claim. Local parent workspace
AGENTS.md and rules/mathematics.md, Lean 4.24.0 and pinned Mathlib remain
unavailable. The Lean file is draft, no full repository build or axiom
audit was performed. The existing renderer was reproduced and its output
matched against the parent commit before generating index/import/audit
files. The new computational programs were actually executed and the
committed source matches the tested source. Main is not changed.

### A8.54 Third-derivative explicit cubic exclusion cutoff

Plain statement: if n≥2^(2^18), N=n!/4 cannot be u³(u³±1) with
integer u≥2. The cutoff is still far beyond computational reach.
The original written candidate theorem received independent AI review in the
A8.61 continuation. The analytic argument has no Lean proof. Compared with A8.50, its exponent log₂ of the cutoff
is smaller by a factor of 4096. The improvement is obtained by reducing
the derivative order from twelve to three, not by extrapolating the
finite scans.

Proof idea: the shorter frequency range permits third derivatives. Applying Cauchy in the longer variable gives a power saving after the Type II sum.

**Self-audit of the previous method.** Rechecked the statement of
Arias de Reyna, arXiv:2407.02094v1, Theorem 11 (15)–(16), and its
constant bounds in the introduction, and the rendered p.398 of
Ramaré–Rumely L47, Theorems 1–2. The former inequality applies on real
subintervals (X,X+Y] with floor(Y)>d; it is a maximum of three terms
with constants <11. Conjugation handles negative derivatives. In
A8.50 the Type II coefficient bound, close pairs, endpoint
intersection, Fourier minorant, and absolute Chebyshev-error
transfers were reconsidered. No specific invalid inference was
identified in this self-check. This is not an independent hostile
referee report and changes no previous evidence status. The
alternative proof below has different band endpoints and derivative
bounds, but reuses the fully specified Fourier construction and
Vaughan decomposition in A8.50.

**1. Narrower bands and phase scales.** Set

    I_2=(n^(41/100),n^(49/100)],
    I_1=(n^(51/100),n^(96/100)].

The union has width 53/100 in log-n power coordinates. Exactly r
terms of Legendre's formula are nonzero for p in I_r. Let W be the
logarithmic mass of the prime blocks p^e in those bands with p≡2
mod 3 and 3∤e. The bands contain no 2 at the eventual cutoff,
so e=v_p(n!)=v_p(N). Write F=log N. A8.30 gives 6W≤F+7 log 2
for a cubic neighbor, as W is the log of a divisor of D_3.

Use the same H=2^24, frequencies max |t_j|≤H, and linear AP twist
k=0,1,2 as A8.50. For nonzero integer frequency vector let
j0=min{j:t_j≠0}, T=nP^(−j0), and on J=(P,2P]∩I_r or any
subinterval put

    f(x)=(n/3)sum_{j=1}^r t_j x^(−j) + kx/3,
    d=3, D=8, s=1/200, ρ=s/2=1/400.

For dyadic P with J nonempty, n^a/2≤P≤n^b for the corresponding
band (a,b). For P≥1,

    P^(1/25)≤T≤8P^(29/20).

Indeed 1/(96/100)−1≥1/25, 1/(49/100)−2≥1/25, and
1/(41/100)−1<29/20, 1/(41/100)<3. Assume P≥128H,
which will be verified at the cutoff. The Type I variables have
M=P/a0≥sqrt(P) with a0≤P^(1/2) (use a0 for the outer integer,
not the band endpoint a). For Type II, on nonempty dyadic product
blocks (M,2M]×(L,2L], P/4≤ML≤2P, choose M to be the larger scale
by interchanging the two variables and their coefficients if
needed. Then M≥sqrt(P)/2, while L≥P^(1/4)/4 for the Vaughan
cutoffs U=V=floor(P^(1/4)). The key point is that the Cauchy
variable can be chosen independently in each block. Interchanging
the roles preserves the product of the sup bounds on the two
coefficient sequences.

**2. Uniform third derivatives.** In Type I put g(x)=f(a0 x),
M=P/a0, A=T. In Type II for an ordered pair l1,l2 in (L,2L]
use g(x)=f(xl1)−f(xl2), Δ=|l1−l2|, and A=TΔ/L. Treat
Δ≤LP^(−1/50) as close; otherwise, in both types,

    P^(1/50)≤A≤8P^(29/20),    M≥sqrt(P)/2.

On the real subinterval contained in (M,2M], the magnitude of
g''' lies between

    λ=2^(−8) A M^(−3),  Λ=2^10 H A M^(−3),

with constant sign. Here are bounds including the cancellation
issue for the two-term phase. The derivative multiplier for j=1
is 6 and for j=2 is 24. If j0=1 and j=2 occurs, its ratio to the
leading derivative in Type I is at most 4H/(a0 x)≤4H/P.
In Type II, the ratio of reciprocal differences is exactly
(l1^(−2)−l2^(−2))/(l1^(−1)−l2^(−1))=1/l1+1/l2, so the ratio
of higher to leading derivative is at most 8H/(ML)≤32H/P≤1/4.
In either case retaining half the leading magnitude gives a
valid lower bound, and 3/2 times it gives an upper bound.

For Type II use the mean-value bounds
jΔ/(2L)^(j+1)≤|l1^(−j)−l2^(−j)|≤jΔ/L^(j+1).
For j0=1 the leading magnitude is at least
(1/32)(P/(ML)) A M^(−3), and for j0=2 it is at least
(1/16)(P/(ML))² A M^(−3). Using ML≤2P, either is at least
A M^(−3)/64; halving suffices for λ above. For the upper bound
the leading magnitude is at most
(j0²(j0+1)(j0+2)/3) H (P/(ML))^j0 A M^(−3)
≤256 H A M^(−3) since ML≥P/4. Multiplying by 3/2 is still
below Λ. In Type I the lower leading constant is at least 1/8
(using a0x≤2P and x≤2M); the upper leading constant is at most
8H (using a0x≥P and x≥M). The same λ,Λ cover this case.
The AP twist is linear, so its third derivative vanishes.

Apply Theorem 11 to g (or −g if the derivative is negative) on
a subinterval (X,X+Y] of (M,2M] when floor(Y)>3, and multiply
the bound by Y. The three terms, using Y≤M and the positive
powers of Y that remain, are bounded by

    11 (2^18 H)^(1/4) M^(3/4)
       ≤ 2^10 H M P^(−1/8),
    11 M (2^28 H² A M^(−3))^(1/6)
       ≤ 2^10 H M P^(−1/120),
    11 M (2^8/A)^(1/4)
       ≤ 44 M P^(−1/200).

The second bound uses A M^(−3)≤64 P^(−1/20), which follows
from the chosen upper exponent 29/20 and M≥sqrt(P)/2. The
constant comparisons follow by raising to the fourth and sixth
powers (H≥1). For floor(Y)≤3 the number of integer summands
is at most 5, bounded by 10 M P^(−1/2). Thus for every such
subinterval the integer sum is bounded by

    C0 M P^(−s),    C0=2^10 H.

All intervals can be taken half-open: after imposing J and the
product inequalities the inner interval is an intersection of
half-open intervals with (M,2M], so the derivative theorem's
real-interval hypotheses hold exactly. Empty intervals contribute
zero.

**3. Explicit prime sum.** Use the exact Vaughan identity from A8.50
with U=V=floor(P^(1/4)). In Type I, the truncated convolution
coefficient at a0 is bounded by log(2P) from
sum_{d|a0}Λ(d)=log a0; the other log weight is removed by
partial summation. The two Type I contributions together are
bounded by 6 C0 P (log(2P))² P^(−s) using the harmonic sum
and the subinterval estimate. The short Λ term vanishes
because P>V.

For Type II, the two coefficient sup bounds have product
≤log(2P), irrespective of swapping the variables: the original
coefficients are μ(m), of modulus ≤1, and
b_l=sum_{d|l,d>V}Λ(d)≤log l. Cauchy in the chosen longer
variable costs at most 2M times the square of its coefficient
sup norm. Expand the square of the shorter-variable sum; the
product of the remaining two coefficients is bounded by the
square of their sup norm, so the combined cost is still
(log(2P))². The m-domain for each pair is a half-open interval.

At most 2L(2LP^(−1/50)+3) pairs are close, including the
diagonal; use 2M for their inner sums. At most 4L² pairs
remain; use C0 M P^(−s). This gives for a block S

    |S|² ≤ (ML)² (log(2P))²
             (16 P^(−1/50)+24/L+8C0 P^(−s))
          ≤ (112+8C0)(ML)² (log(2P))² P^(−s).

The last step uses L≥P^(1/4)/4, 1/50≥s. Hence
|S|≤16 C0 ML log(2P) P^(−ρ)≤32 C0 P log(2P) P^(−ρ).
Summing at most (4 log(2P))² blocks costs at most
512 C0 P(log(2P))³ P^(−ρ). Removing prime powers costs
at most 4 P^(1/2)(log(2P))² by counting exponents and
possible bases. Combining the terms and using log(2P)>1,
one obtains, for every subinterval J,

    |sum_{p in J} log p e(f(p))|
       ≤ K P(log(2P))³ P^(−ρ), K=2^16 C0=2^26 H.

Character averaging over k selects p≡2 mod 3; no independence
assumption about the residue class and phase. Partial summation
with 1/p costs at most 2/P, and at most 4log(2n) dyadic blocks
meet a band. As P≥n^(41/100)/2 and (41/100)ρ=41/40000>1/1000,

    |sum_{p in I_r,p≡2 (3)} (log p)/p
          e((n/3)sum_j t_j/p^j)|
        ≤ 16K (log(2n))^4 n^(−1/1000).

This is the replacement for the weaker n^(−2^(−20)) bound
in A8.50. The saving comes from restricting the range of T and
using the longer variable for cancellation. Applying third
derivatives to the old, unrestricted Type II scales would
not give this bound.

**4. Minorant and explicit cutoff.** Retain exactly the Fourier
minorant of A8.50 Step 3 (ramp width δ=2^(−10), truncation
H=2^24, subtract 1/256). It applies to both new bands because
they still have exactly one or two Legendre terms. In dimension
r the constant coefficient lies between 2/3−1/128 and 1;
the nonconstant coefficients have modulus ≤6, at most 9H²
frequencies. At exact grid boundaries the piecewise-linear
ramp is zero, so the half-open fractional-part condition is
still bounded below. By Step 3 the total error per band is
at most

    6·9H²·16K (log(2n))^4 n^(−1/1000)
       ≤ 2^36 H³ (log(2n))^4 n^(−1/1000).

Set t=log n and t0=2^17. The logarithm of this bound is at most

    108 log 2 + 4 log(t+1) − t/1000.

At t=t0, use log 2<7/10 and log(t0+1)<12 to obtain
75.6+48−131.072<0. The latter log inequality follows from
t0+1<t0(1+1/1000) and log(1+x)≤x. The expression decreases
for t≥t0 because 4/(t+1)<1/1000. The elementary log-2 bounds
1/2<log 2<7/10 follow e.g. from the exponential series at
1/2 and 7/10. Thus each band error is <1. Also
log P≥(41/100)t−log 2>32≥log(128H) for t≥t0,
verifying the derivative hypothesis.

Ramaré–Rumely Theorems 1 and 2 give the same AP bound as
A8.50 Step 4, reread on the rendered p.398. In particular for
1≤Y≤Z,

    sum_{Y<p≤Z,p≡2 (3)} log p/p
      ≥ (49/100) log(Z/Y)−20.

For completeness the bounds on |θ(x;3,2)−x/2| are
(3/1000)x+3sqrt(x), since each published regime implies one
of the terms; the integration with weight 1/x incurs
the −20 uniform constant. The same θ(n)≤2n at n≥10^10
uses the k=1 case of Theorem 1. The selected prime sum
after applying the minorant in each band is therefore
≥γ t−42 with

    γ=(2/3−1/128)(49/100)(53/100)=657041/3840000.

Indeed both constant coefficients are ≤1, so the two
endpoint losses are at most 40, plus two oscillatory errors.
Using e_p≥n/p−1 and θ(n)≤2n, and F≤nt, yields

    W≥n(γ t−44), F≤nt.
    γ−1/6=17041/3840000>1/256.

At t≥2^17, (γ−1/6)t>45. Therefore W≥F/6+n
(the scalar statement A8.55). Since n≥2, this gives
6W≥F+6n>F+7log 2, contradicting A8.30. The assumed
n≥2^(2^18) ensures t>2^17, n≥10^10, and both bands
exclude 2. This completes the written argument.

**Scope of verification and limits.** The third_derivative_constants.py
script was run with exact fractions and integer power comparisons,
output:

    gamma 657041/3840000 margin 17041/3840000
    cutoff n >= 2^(2^18); rational margins pass

This checks arithmetic only, not the analytic assembly, the
referenced paper's proof, or the correspondence of the scalar
inequalities with the analytic estimates. The derivative bounds
were explicitly rederived for each orientation of the Type II
coefficients; an independent reviewer should focus on the
uniform phase bounds on real intervals, coefficient interchange,
normalizations and all constants. There is still a vast gap
between the verified finite range A8.56 and this candidate
cutoff. In particular neither the cubic classification nor the
general Brocard conjecture follows. A sharper cutoff needs a
better way to bridge this gap; merely increasing the exact scan
by a few powers of ten cannot plausibly reach this analytic bound.

### A8.55 Scalar margin for the third-derivative cubic cutoff

Plain statement: for real n≥0, t≥2^17, F≤nt, and
W≥n((657041/3840000)t−44), one has F+6n≤6W.

Proof idea: the coefficient exceeds 1/6 by more than 1/256;
therefore at t≥2^17 its product with t exceeds (1/6)t+45.
Subtract 44 and multiply by n≥0, using the two mass hypotheses.
This is the numerical core of A8.54 only.

Lean: `Brocard.OddCapacity.third_derivative_cubic_margin`. The pinned build and axiom check are recorded below.
The proof uses norm_num, linarith and multiplication by a
nonnegative real, followed by nlinarith. No analytic or
factorial hypotheses are established by this declaration.

### A8.56 Dual exact cubic capacity exclusion through 100 million

Plain statement: the two conservative integer log conditions of
A8.21 are jointly checked for every 4≤n≤100,000,000 (99,999,997
indices) with two independently implemented valuation algorithms.
They have the same nine joint candidates as A8.21; both exact
residual checks are empty. In particular, conditional only on
the previously Lean-checked inequalities A8.29 and A8.30, there
is no normalized cubic neighbor in this extended range.
This is a q=3 search, not an all-exponent or an unrestricted
Brocard search.

**Exact integer margins.** For each prime p let
w_p=floor(log₂(p^64)), obtained by six exact squarings followed
by bit position of the leading 1. For e=v_p(n!/4), define
contributions

    c_p(e)=2 1_{3|e} e(w_p+1)−e w_p,
    d_p(e)=e(w_p+1)−6 1_{p≡2(3),3∤e} e w_p.

The two conservative margins are c=64+sum c_p(e) and
d=448+sum d_p(e). They are the conditions of A8.21 since
w_p≤64 log₂ p<w_p+1. If either is strictly negative the cubic
neighbor is impossible; equality is retained. The e=0 term
vanishes; the p=2 exponent is reduced by 2 beginning at n=4.

**Independent methods.** scripts/arithmetic/cubic_plateaus.cpp
uses two distinct sieves and valuation updates, sharing only the
exact weight function and the mathematical inequalities.

A. Sieve primes by Eratosthenes. For each p, on the full plateau
kp≤n<(k+1)p its factorial valuation is k+v_p(k!), by Legendre.
Compute e directly from the quotient k, including the −2
adjustment for p=2, and add each signed change in c_p,d_p at
the beginning of its plateau (clipped to n≥4) into two 64-bit
difference arrays. Then one prefix sum scan gives every margin.
This method does not factor each n and does not rely on
the bisection bounds from A8.21.

B. Separate smallest-prime-factor sieve (16-bit entries store
only the smallest composite factor ≤10000, zero denotes primes).
Factor each successive index n and increment each affected raw
prime exponent, adjusting the two capacity margins by the
change in the masks. The normalization at n=4 is applied to
the new 2-adic exponent and to the old exponent only when
n>4. This is a C++ implementation of the original pointwise
method, with independent storage and arithmetic updates from A.

The program compares the full three survivor vectors (cube,
linear and joint), not only the counts. Its 10^8 hard input cap
keeps ordinary indices and exponents safe in 32-bit integers.
For this range, w_p<1728, and even the sum of absolute
weighted terms is bounded by a small constant times
65 log₂(n!)<65·27·10^8. More explicitly
sum e_p≤log₂(n!), so
sum e_p(w_p+1)≤65 log₂(n!), and sum |c_p| and
sum |d_p| are each ≤7 times this bound. A difference-array
entry is bounded in absolute value by the sum of these bounds
at two adjacent indices (or the initial n=4 contribution).
The pointwise intermediate at n is bounded by the corresponding
n and n−1 bounds as well. These numbers are below 3·10^12,
far below 2^63−1. This avoids overflow-based false exclusions.
Boost.Multiprecision supplies exact arbitrary-size integer
weights; there are no floating logarithms. A and B allocate
their large work arrays sequentially, not simultaneously.

Reproduction from the repository root (requires g++, C++17 and
Boost headers; no compiled binary is committed):

    g++ -std=c++17 -O3 -Wall -Wextra -Wconversion -pedantic \
        scripts/arithmetic/cubic_plateaus.cpp -o /tmp/cubic_plateaus
    /tmp/cubic_plateaus 100000000
    python3 scripts/arithmetic/cubic_plateau_checks.py /tmp/cubic_plateaus

Actual run with g++ Debian 14.2.0-19, Python 3.13.5:

    plateau scan completed
    pointwise scan agrees
    range 4 100000000
    cube 225 max 882902
    linear 17
    both 9: 15 26 40 41 160 282 283 346 347

    497 direct cumulative checks passed
    residual Brown indices []
    residual cubic indices []

The complete two-method C++ run took 21.80 seconds with peak
RSS 1,576,320 KiB on this session's container (not a general
performance guarantee). The 497 regression checks compare both
scans' cumulative counts and joint lists at every upper endpoint
from 4 to 500 against direct factorization of the exact integer
n!/4 via trial division and prime-power stripping, without
Legendre or either sieve. The exact residual script independently
tests isqrt(n!+1)²=n!+1 and enumerates all subset products of
prime-power blocks whose exponents are divisible by 3. Every
normalized cubic factor is one such unitary divisor; testing
c(c±1)=n!/4 checks both orientations. No residual candidate
satisfies either test.

A preliminary local Python SPF pointwise replay at limit 10^7
also returned the same counts, max, and joint list and no
Brown residual hits. A Python interval grouping replay at
that limit hit the tool timeout, so it is not counted as a
completed independent verification. The dual completed C++
methods above supply the recorded evidence. The 100-fold
extension over A8.21 requires no changes to the prior
mathematical inequalities. The unit test refinement A8.52
is separate: the 45 exact cube-product survivors there differ
from the 47 conservative weighted cube survivors here at
limit 500 because exact products avoid the outward rounding
of log weights. Both comparisons preserve necessary conditions.

**Next steps:** independent hostile review of A8.54; investigate
whether more direct weighted prime estimates (e.g. explicit
exponential sums tailored to reciprocal phases) can make a
meaningful difference to the gap. If further finite scanning
is useful, partition the index interval into blocks and store
only the difference arrays for each block, initializing its
prime exponents by Legendre at the left endpoint. This removes
the O(limit) memory bottleneck in the plateau method, though
a much larger prime sieve and a separately verified algorithm
would still be required. No claim has been made for that
unimplemented extension.

## A8 continuation on 2026-12-08

The following results concern the normalized cubic factor of a Brown solution.
Write N=n!/4 and f(t)=t⁶−t³. Both orientations correspond to f(t)=N
with a signed integer t of absolute value at least 2.

### A8.57 Complete modular test from the forced linear factor

Plain statement: for an integer N>0, let e_p=v_p(N). Let D be the product of p^e_p
over primes p≡2 (mod 3) with 3∤e_p. In a normalized cubic solution
choose t=u for N=u³(u³−1), and t=−u for N=u³(u³+1), where u≥2.
Write f(T)=T⁶−T³, so f(t)=N. Suppose D>1.

Then t belongs to a unique residue class r_k modulo D^k among classes
r≡1 (mod D) satisfying f(r)≡N (mod D^k), for every k≥1. In
particular, with least nonnegative residues,

    r_1=1,
    r_2=1+D (((N/D)·3⁻¹) mod D),
    r_(k+1)=r_k+D^k ((((N−f(r_k))/D^k)·3⁻¹) mod D).

Here 3⁻¹ is the inverse of 3 modulo D. If s_k=min(r_k,D^k−r_k),
a necessary size condition is 7 s_k^6≤8N.

Proof idea: A prime p in D cannot divide t, since then p∤t³−1
and e_p=3v_p(t). Thus p^e_p divides t³−1. Since 3 is coprime
to p−1, the only cube root of 1 modulo p is 1, including for p=2.
It follows that t²+t+1≡3 modulo p, so this quadratic factor is a
p-unit. Consequently p^e_p divides t−1, and taking the product
gives D|t−1.

Start with r_1=1. Fix a class r=r_k and put M=D^k. Its lifts
modulo MD have representatives r+Mj for 0≤j<D. Expanding the
polynomial gives

    f(r+Mj)≡f(r)+Mj(6r⁵−3r²)≡f(r)+3Mj (mod MD).

The terms of degree at least two in Mj vanish since D|M, and
r≡1 modulo D. Hence 3j≡(N−f(r))/M modulo D. As (3,D)=1,
this determines the displayed unique lift. All possible integer
representatives of r_k have absolute value at least s_k. For
t≥2 one has N=t⁶(1−1/t³)≥7t⁶/8. For t≤−2 one has N>t⁶.
Combining these inequalities proves the necessary size test.

**Finite converse.** For any N≥3 with D>1, choose any k with D^k>N.
Then a signed cubic solution with |t|≥2 exists if and only if
7s_k⁶≤8N. To prove sufficiency take an integer z congruent to r_k of
least absolute value s_k. One has 0≤f(z) for every integer z, and

    f(z)≤s_k⁶+s_k³≤8N/7+sqrt(8N/7)≤2N,

since 8N/7≤(6N/7)^2 for N≥2. As f(z)≡N modulo D^k and
|f(z)−N|≤N<D^k, equality f(z)=N follows. The values at z=0,1,−1
are 0,0,2, so N≥3 ensures |z|≥2. At smaller depths the one-sided
rejection remains valid. If D^k>2(8N/7)^(1/6) there is at most one
possible signed representative in the necessary size interval, which
can instead be tested directly in f.

**Availability for factorials.** In fact D>1 for every N=n!/4 with n≥4.
For n≥625 use the all-x bound for θ(x;3,2) derived from Ramaré–Rumely
in A8.50, Step 4. It yields

    θ(n;3,2)−θ(n/2;3,2)≥(491/2000)n−6 sqrt(n)>0.

Indeed the main-term difference is n/4, the linear errors sum
to 9n/2000, and the square-root errors total at most 6 sqrt(n).
The strict inequality follows from sqrt(n)≥25. Thus some p≡2
(mod 3) lies in (n/2,n], where v_p(N)=1. For 5≤n<625 the
intervals [p,2p−1] for p in 5,11,17,29,53,101,197,389 cover every
index except 10. At n=4 the 2-exponent of N is 1, and at n=10
the 5-exponent is 2. The criterion therefore applies at every
factorial index n≥4. For n≥22500 the same bound gives log D>n/5
since sqrt(n)≥150, and therefore D^ceil(5 log n)>n^n>N. This
bounds the number of lifting steps for a given large n. The integers
in those steps can be as large as the factorial itself, and the
argument gives no bound on the indices needing testing.

This is the elementary simple-root lifting argument for the single
forced class. A8.51 treats the different case of a prime dividing
the cube base. The estimate here depends on the actual residues of
N and gives no uniform lower bound on s_k as a function of n. D=1
provides no residue information. The factorial instance is N=n!/4.

### A8.58 Uniqueness of the signed cubic lift on the forced class

Plain statement: for integers D coprime to 3 and x,y≡1 mod D, f(x)≡f(y) mod Dᵏ if and only if x≡y mod Dᵏ, for every natural k. For integers t=1+Dh and N=f(t), one has
D³ ∣ 9(t−1)−3N+4N². When 3 is coprime to D>1 this determines t modulo D³
as 1+(3N−4N²)·9⁻¹. The first-order formula, for N=Dq and D nonzero,
is D ∣ q−3h. Neither polynomial identity requires primality of D.

Proof idea: factor f(x)−f(y)=(x−y)(x²+xy+y²)(x³+y³−1). The last two factors have product 3 mod D, hence coprime to D and Dᵏ. Cancellation gives the equivalence. For the next two congruences expand f(1+z)=3z+12z²+19z³+15z⁴+6z⁵+z⁶ and substitute z=Dh.
In 9z−3f(1+z)+4f(1+z)² the coefficients through degree two vanish.
Division of the first-order expansion by D gives the quotient formula.

Lean: `Brocard.OddCapacity.cubic_lift_unique`, with
`cubic_quadratic_lift`,
`cubic_linear_lift_remainder`, `cubic_linear_lift_quotient` and
`cubic_neighbor_discriminant` in the same module.

### A8.59 Modular certificates for the nine joint A8.56 survivors

The script scripts/arithmetic/cubic_linear_lift.py determines the first
k≤3 for which 7s_k^6>8N at each of the nine candidates from A8.56.
It checks every computed root by two procedures. The first constructs
D by Eratosthenes and Legendre, then uses the displayed recursion with
base D. The second trial-divides the exact integer N, enumerates every
base-p digit at each lifting step for each prime p dividing D, tests the
original polynomial modulo the next prime power and assembles the
unique roots by the Chinese remainder theorem. The two methods agree
on D, the complete canonical root and the modulus at each tested depth.
The size test uses exact integers. Bit lengths below abbreviate only
the presentation.

    n    first rejecting k   bits(D)   bits(s_k)
    15          3                  4           8
    26          2                 16          31
    40          2                 18          35
    41          2                 23          42
    160         2                103         202
    282         2                295         588
    283         2                295         589
    346         2                399         795
    347         2                407         813

For n=15, D=11. At depth two r_2=100 modulo 121, so s_2=21.
At depth three r_3=221 modulo 1331, so s_3=221 and
7·221⁶>8·(15!/4). On the other eight candidates depth two suffices.
The script also exhaustively enumerates the forced class at all of
324 small test settings, and checks the signed solution and size
bound through depth three in 72 negative and 71 positive synthetic
examples with D>1 and 2≤|t|≤100. For every 3≤N≤5000 with D>1,
the size criterion at the first k satisfying D^k>N was compared
against direct enumeration of both signed polynomial values.

Run: python3 scripts/arithmetic/cubic_linear_lift.py. This is an
alternative certificate for the existing nine candidates, and covers
no additional index beyond the A8.56 range. No assumptions on the
distribution of roots across n or p enter this computation.

### A8.60 Joint cubic obstructions at the Wilson offsets two and three

Plain statement: let p>3 be prime. Test the congruence 4t³(t³−1)≡n! (mod p)
separately at n=p−2 and n=p−3. The following are natural densities
among rational primes. The counts in the last column use 3<p≤1,000,000.

| Outcome modulo p | Natural density | Prime count |
| --- | ---: | ---: |
| Both indices excluded | 5/9 | 43,622 |
| Only p−2 excluded | 1/18 | 4,326 |
| Only p−3 excluded | 1/9 | 8,745 |
| Neither excluded | 5/18 | 21,803 |

At each offset a global normalized cubic neighbor gives a signed integer t
satisfying the congruence. Thus a failed test rules it out. As in I3.3 the
ordinary quadratic test has identical outcomes for the two offsets. The
cubic tests differ on a set of primes of density 1/6. The table counts
solubility in the residue field. A passing prime supplies no global solution.
The relevant factorial indices satisfy n≥4; dropping p=5 has no effect on the densities.

Proof idea: put x=t³. Wilson's theorem gives (p−2)!≡1 and (p−3)!≡−1/2.
The two quadratics in x have discriminants 2 and 1/2 after writing
(2x−1)²=1+n!. If 2 is a nonsquare, both fail. If 2 is a square and p≡2
(mod 3), the cube map is bijective, so both pass. These prime sets have
densities 1/2 and 1/4 by the quadratic and biquadratic splitting laws.

For the remaining primes use K=ℚ(s,ζ₃), s²=2, of degree four. For the
first offset the two roots in x are a=(1+s)/2 and b=(1−s)/2. For the
second they are a/s and −b/s. The classes of a,b are independent in
K×/K×³. Indeed 7 splits completely in K, and at primes over 7 where
s reduces to 3 and −3, the reductions of (a,b) are respectively
(2,−1) and (−1,2). Both are units at either prime. If aⁱbʲ were a
cube in K, its cube root would be a local unit and reduce to a cube.
As −1 is a cube and 2 is a noncube in 𝔽₇, the first reduction forces
3|i and the second 3|j.

Set L=K(∛a,∛b). Kummer theory now gives H=Gal(L/K)≅(ℤ/3ℤ)², acting
independently on the two radicals. Every automorphism of K over ℚ permutes
a,b, and K contains the cube roots of unity. Hence L/ℚ is Galois of
degree 36. For an unramified prime splitting in K, identify its two cubic
characters with exponents i,j modulo 3, using a common ζ₃. The first
offset passes iff i=0 or j=0. In additive cube classes [ab]=−4[s]=−[s],
since ab=−s⁻⁴. The character exponents of a/s and −b/s are therefore
j−i and i−j. The second offset passes iff i=j.

Among the nine elements of H the numbers in the four rows of the table
are 2,2,4,1. These subsets are stable under conjugation in Gal(L/ℚ):
the two characters can be interchanged or simultaneously inverted. Each
subset contributes its size divided by 36, by the natural-density
Chebotarev theorem. The nonsquare primes add 18/36 to the first row,
and the split-square primes with bijective cube map add 9/36 to the last.
Discarding the finitely many ramified primes leaves the densities unchanged.
The density is relative to primes p, not to all integer factorial indices.

For example, at p=7 the indices 5 and 4 both have n!+1 a square over the integers. The cubic congruence has roots t=3,5,6 modulo 7 for n=5 and none for n=4. At p=79 the opposite outcome occurs: only p−3 passes.

The script scripts/arithmetic/cubic_wilson_pair.py used independent
factorial residues and enumeration of every t modulo p for all 667 primes
3<p≤5000. For every one of the 78,496 primes in the table, two further methods agreed
on both outcomes. The first exponentiates in 𝔽ₚ[s]/(s²−2) and checks the
equal-character criterion at every completely split base prime. The second
tests whether gcd(Xᵖ−X, X⁶−X³−c/4) has positive degree, using c=1 or −1/2
from Wilson's theorem. It performs Euclidean division over 𝔽ₚ. To compute
the remainder of Xᵖ, reduce powers of Y=X³ using Y²=Y+c/4. The gcd method
uses neither of the character conditions. For the 667 primes below 5,000,
direct factorial enumeration agreed with both.

References for the field degree and the natural-density theorem are
Milne, *Fields and Galois Theory*, v5.10, Theorem 5.30, and Sutherland,
MIT 18.785 (2021), Lecture 28, pp. 6–8. The independence at 7 and
the four row counts are derived above.

### A8.61 Cubic tail bound by averaging third derivatives over separations

Plain statement: If log n ≥ 13500, neither N = u³(u³+1) nor
N = u³(u³−1) is possible for integers u ≥ 2, where N = n!/4.
In particular n ≥ 2^20000 suffices. All logarithms are natural.
The full argument is a written derivation reviewed by a separate AI mathematical reviewer. The Lean scalar lemma A8.62 checks the final real inequality.

Proof idea: select primes p ≡ 2 (mod 3) in the disjoint bands

    I₂ = (n^(17/40), n^(12/25)],    I₁ = (n^(1/2), n^(24/25)].

Legendre's formula has exactly two and one nonzero terms,
respectively. The strict lower endpoint of I₁ excludes p = √n.
The total logarithmic width is (103/200)t, where t = log n. Let
W be the sum of v_p(n!) log p over the primes in these bands
with p ≡ 2 (mod 3) and 3 ∤ v_p(n!). Write F = log N. All
primes in the bands exceed 2.

**Phase estimates.** Put H = 2^24 and e(z) = exp(2πiz). Fix a
nonzero integer vector (t₁,…,tᵣ) with |tⱼ| ≤ H in band Iᵣ.
For a subinterval J of a dyadic block (P,2P] ∩ Iᵣ, set

    f(x) = (n/3) Σⱼ tⱼ x^(−j) + kx/3,    k = 0,1,2.

Put j₀ = min{j : tⱼ ≠ 0} and T = nP^(−j₀). Every nonempty
block satisfies n^(17/40)/2 ≤ P ≤ n. The upper endpoint in I₁
gives T ≥ n^(1/25). In I₂, P ≤ n^(12/25) gives the same
bound even for j₀ = 2. Also P ≥ 128H since (17/40)t − log 2
exceeds 31 log 2 for t ≥ 13500.

Use the Type I and Type II intervals of A8.54. In Type I,
M = P/a ≥ √P, g(x) = f(ax) and A = T. In a Type II block,
choose the longer dyadic scale M. Then P/4 ≤ ML ≤ 2P,
M ≥ √P/2 and L ≥ P^(1/4)/4. For each ordered pair of distinct
integers l₁,l₂ in (L,2L], set Δ = |l₁−l₂|, A = TΔ/L
and g(x) = f(xl₁)−f(xl₂). In both types A ≤ T and therefore

    M ≥ 2^(−3/2) n^(17/80),
    A M^(−3) ≤ 8 n P^(−5/2) ≤ 2^6 n^(−1/16).

For each nonzero separation, including Δ = 1, the third
derivative has constant sign and satisfies

    2^(−8) A M^(−3) ≤ |g'''(x)| ≤ 2^10 H A M^(−3).

Here are the constants from A8.54. If j₀ = 1 and j = 2 occurs,
the derivative term ratio is at most 4H/P in Type I and
8H/(ML) ≤ 32H/P in Type II. The latter follows by factoring
l₁^(−2)−l₂^(−2). For the leading term use x ∈ (M,2M] and

    jΔ/(2L)^(j+1) ≤ |l₁^(−j)−l₂^(−j)| ≤ jΔ/L^(j+1).

The Type II lower leading coefficients before cancellation,
relative to A M^(−3), are at least (P/(ML))/32 for j₀ = 1
and (P/(ML))²/16 for j₀ = 2. Both are at least 1/64. The
upper leading coefficient is at most 256H since P/(ML) ≤ 4.
In Type I the corresponding lower and upper coefficients are
1/8 and 8H. Retaining half the leading term and allowing
twice it above proves the stated bounds. The linear twist
contributes zero to the third derivative.

Let B = 1 in Type I and B = (L/Δ)^(1/4) ≥ 1 in Type II.
Apply Arias de Reyna's Theorem 11 (15)–(16) to g or −g on
each real interval (X,X+Y] with floor(Y) > 3. After
multiplication by Y and division by M, the three terms are
bounded respectively by

    11 (2^18 H/M)^(1/4),
    11 (2^34 H²)^(1/6) n^(−1/96),
    44 n^(−1/100) B.

The powers of Y after multiplication are 3/4, 1 and 1/4, so
Y ≤ M suffices on all subintervals. The first term uses
M^(−1/4) ≤ 2^(3/8) n^(−17/320). With H = 2^24, each term
is at most C₀ n^(−1/100) B, where C₀ = 2^18. For floor(Y)
≤ 3 there are at most five integer points and 5/M obeys the
same bound. The block and product restrictions give the
half-open intervals used in A8.54.
[Arias de Reyna, Theorem 11](https://arxiv.org/html/2407.02094v1)

**Summing the separations.** Apply Cauchy's inequality to
the sum over m ∈ (M,2M] and expand in l ∈ (L,2L]. The
square of the product of coefficient bounds is at most
(log(2P))² in either orientation, as in A8.54. There are
at most 2L diagonal pairs, each with inner sum at most 2M
in modulus. For each l₁ there are at most two choices of
l₂ at a given positive integer separation h. Therefore

    Σ_{l₁ ≠ l₂} (L/|l₁−l₂|)^(1/4)
      ≤ 4 L^(5/4) Σ_{1 ≤ h ≤ L} h^(−1/4)
      ≤ (16/3)L² < 6L².

The sum over h is bounded by integrating x^(−1/4) from zero
to floor(L). Cauchy's factor 2M then gives the following
bound on a Type II block S.

    |S|² ≤ (ML log(2P))² (8/L + 12 C₀ n^(−1/100)).

We have 8/L ≤ 32·2^(1/4)n^(−17/160) ≤ 40 n^(−1/100).
Since sqrt(40+12C₀) < 2^11, each block has modulus at most
2^12 P log(2P) n^(−1/200). The at most (4 log(2P))² blocks
contribute at most 2^16 P (log(2P))³ n^(−1/200).

The truncated Vaughan identity and the Type I harmonic sums of
A8.50 bound both Type I terms together by
6 C₀ P (log(2P))² n^(−1/100). The short von Mangoldt term is
empty. Removing higher prime powers costs at most
4 sqrt(P) (log(2P))² ≤ 8 P (log(2P))³ n^(−1/200), since
P^(−1/2) ≤ sqrt(2) n^(−17/80). As 2^16+6C₀+8 < 2^21,
the sum over primes on every subinterval has modulus at most

    K P (log(2P))³ n^(−1/200),     K = 2^21.

Averaging the three linear twists selects p ≡ 2 (mod 3).
Partial summation against 1/p costs at most 2/P per block.
At most 4 log(2n) blocks meet a band and log(2P) ≤ log(2n).
The weighted, residue-restricted phase sum on one band has
modulus at most 8K (log(2n))^4 n^(−1/200).

**Fourier and progression errors.** Each one-dimensional ramp
of A8.50 has variation 2. Integration by parts thus bounds its
nonzero Fourier coefficients by |aₕ| ≤ 1/(π|h|) ≤ 1/|h|.
Since |a₀| ≤ 1, summing to H gives
Σ_{|h|≤H}|aₕ| ≤ 3+2 log H < 40. The minorant adds at most
six products of at most two ramp truncations, then subtracts
1/256 from the constant term. By the triangle inequality the
sum of the absolute values of the nonconstant coefficients is
at most 6·40² < 2^14. The constant coefficient remains between
2/3−1/128 and 1. The pointwise minorant of A8.50 applies,
including the vanishing of the ramps at grid boundaries. The
total oscillatory error in each band has modulus bounded by

    2^38 (log(2n))^4 n^(−1/200) < 1.

Indeed its logarithm is at most 38 log 2 + 4 log(t+1) − t/200.
At t₀ = 13500, use 13501 < 2^14 and log 2 < 7/10 to bound
the positive terms by 94(7/10) = 65.8 < 67.5. The expression
decreases for t ≥ t₀ since 4/(t+1) < 1/200.

Theorems 1–2 of Ramaré and Rumely give
|θ(x;3,2)−x/2| ≤ (3/1000)x + 3 sqrt(x) for x ≥ 1.
Partial summation on (Y,Z] as in A8.50 retains the estimate

    Σ_{Y<p≤Z, p≡2 (mod 3)} (log p)/p
        ≥ (497/1000) log(Z/Y) − 6/1000 − 12/sqrt(Y)
        ≥ (497/1000) log(Z/Y) − 1

when Y ≥ 256. Both lower band endpoints exceed 256. The same
paper gives θ(n) ≤ 2n for n ≥ 10^10.
[Ramaré and Rumely, Theorems 1–2, p. 398](https://ramare-olivier.github.io/Maths/rumely.pdf#page=2)

Adding the constant and nonconstant contributions, the sum of
(log p)/p over selected primes is at least γ t − 4, with

    γ = (2/3−1/128)(497/1000)(103/200) = 12951323/76800000.

From v_p(n!) ≥ n/p−1 and θ(n) ≤ 2n we get W ≥ n(γ t−6).
Also F ≤ nt. Since γ−1/6 = 50441/25600000 > 1/1024 and
t ≥ 13500, it follows that 6W ≥ F+6n. A8.30 would require
6W ≤ F+7 log 2, contrary to 6n > 7 log 2. Finally, from
log 2 = 2 ∫₀^(1/3) dx/(1−x²), integration of 1+x² gives
log 2 > 2/3+2/81 > 27/40. Thus n ≥ 2^20000 suffices.


### A8.62 Scalar margin for the averaged third-derivative bound

Plain statement: with γ=12951323/76800000, n≥0, t≥13500,
F≤nt and W≥n(γt−6), one has F+6n≤6W.

Proof idea: γ−1/6=50441/25600000>1/1024. Hence
t/6+1≤γt−6. Multiply by n and use the two hypotheses.

Lean: `Brocard.OddCapacity.narrow_band_cubic_margin`.
The theorem assumes both bounds on F and W. Establishing the
bounds for factorials requires the analytic argument in A8.61.

**Verification and remaining range.** A separate AI reviewer checked
A8.54 against the published derivative and prime-progression estimates,
including the Vaughan coefficients, Fourier minorant, and endpoint bounds.
Another checked the changed bands, summation over separations, Fourier
coefficient norm and numerical cutoff in A8.61 against the papers.
The checks used the published theorems as inputs. Neither analytic argument
has been formalized. A8.57 and A8.60 also received separate mathematical
review. The arithmetic programs and the branch test suite were rerun.
The full repository compiled with Lean 4.24.0 and the pinned dependencies.
The generated audit covered all 231 registered declarations. Each used only
the repository's permitted axioms (propext, Classical.choice and Quot.sound),
or a subset. A8.47, A8.53, A8.55, A8.58 and A8.62 have formalized statements.
A8.51 has a built modular lemma; its prime-factorization bridge remains
a written argument. All 67 Python tests passed, and the project checker
reported zero errors and zero warnings. The parent workspace rule files
were unavailable in this environment; the repository instructions and
the evidence rules in its own checking tools were available.

P2 records an external search for the unrestricted equation: Epstein and
Glickman report testing the first 10¹⁵ indices. A normalized cubic solution
gives (2t³−1)²=n!+1, and at n=4,5,7 the positive adjacent factors are
(2,3),(5,6),(35,36), none a cube. Accordingly the external search, if
accepted, excludes cubic solutions through its reported range. It was
not rerun here. The two independent in-repository valuation scans in
A8.56 cover indices through 10⁸. Even accepting the external computation
and A8.61 leaves the finite range above 10¹⁵ and below exp(13500) open.
The local density and the individual-index decision test do not cover
that range uniformly.

The three diagnostics run from the repository root with the standard
Python library.

    python scripts/arithmetic/cubic_linear_lift.py
    python scripts/arithmetic/cubic_wilson_pair.py
    python scripts/arithmetic/averaged_pair_constants.py

To reproduce the Lean checks with the repository's pinned dependencies,
run `lake build` and `lake env lean Audit.lean` in `lean/`.

[Local orders of Pell units and class-number towers](A-pell-order-witnesses.md)

### A12 Arithmetic derivations on adjacent factors

For N=n!/4=a(a+1), the Leibniz rule and D(a)=D(a+1) give D(N)=(2a+1)D(a). In prime coordinates this imposes one necessary congruence on the integer weights. [A12.1–13](A-prime-deformations.md) bound the required size of a nonzero common derivative, distinguish the two short kernels and extend the obstruction to higher orders. They leave the classification open. [Derivation, source and limitations](../docs/research/discussion-evidence-2026-12-10.md#leads-from-the-1231-literature-survey)

## A8.63–70: a family inside the cubic forced-residue gap

[Written proofs, exact certificates, and limits](A8-cubic-forced-residue-gap.md).
For `n=3q²`, `3∤q`, and `n+1` prime, the cubic adjacent-factor subclass is
excluded for both signs. For `n=3*4^h` with `h>=3` and `n+1` prime, the obstruction guarantees forced-size rejection by depth `2h+1`. Fifteen selected gap indices have exact
prime/residue certificates from two methods; the nine old survivors are
replayed independently. A fresh AI referee passed the written proofs. The modular core and its signed factorial corollary passed the integrated Lean build and axiom audit. No all-index or unrestricted Brocard conclusion.

## A8.71–77: deeper cubic gap investigation (2026-12-10)

[Proof candidates and exact evidence](A8-cubic-gap-deepening.md).
The written uniform depth bound is O(log n/log log n); the fixed Wilson
offset density is classified by an integer trace test. Dual exact searches
find no trace hits through offset 512 and exclude all 30,000 indices from
10^15+10001 through 10^15+40000 (cubic offsets at most 842; separate
ordinary square witnesses at most 929). Two independent referees checked the proof for log n ≥ 5500. The finite scalar checks are recorded in A8.77. No global exclusion is asserted.

## A8.78–86: integral Kummer rank, trace capacity and correlated Wilson offsets

[Continuation, proofs and exact evidence](A8-cubic-rank-and-trace.md). Integral factorial cubic equations have written exact obstruction densities 11/18, 2/9 and 0. The trace-equation scan through m=10^8 leaves 203 capacity survivors, all excluded by two residual methods along with m=1,2,3. At the 17 certified large primes, triple Wilson tests give 19 additional cubic-specific exclusions. For 13 of these, the written forced-residue decision bound is m+1. Conditional polynomial witness ceilings and growing-window density results assume Dedekind GRH. The written deductions passed independent review. A8.76 gives the reviewed cutoff of log n ≥ 5500.
