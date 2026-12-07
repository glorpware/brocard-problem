# B — Modular methods

To exclude n it is enough to find a modulus q for which n! + 1 is not a square modulo q.

## B1 Fixed moduli

### B1.1 A fixed modulus stops excluding

Plain statement: for a modulus M > 0 and every n ≥ M, n! + 1 ≡ 1 (mod M).

Proof idea: M is one of the factors of n!, so M divides n!, and adding 1 leaves
remainder 1, which is a square.

Lean: `Brocard.eventual_local_square`.

## B2–B4 Moving primes

Primes just above n can still exclude n (Berndt–Galway 2000; Helou–Haddad 2008 use
quadratic reciprocity for infinite families). Neither source has been read here.

### B3 Wilson offset test (heuristic, not refereed)

For a prime q = n + k with k ≥ 1, Wilson's theorem gives n! ≡ (−1)^k/(k−1)! (mod q). So a
solution needs (k−1)!·((k−1)! + (−1)^k) to be a square or 0 modulo q. For k = 2 and 3
this is the condition "2 is a square mod q"; for k = 4, 5, 6 it involves 42, 138 and 30
(except q = 11 at k = 6). Example: if n + 2 is a prime ≡ 3 or 5 (mod 8), n! + 1 is not a
square.

### B3.1 Q05 (conjecture)

Every large non-solution n has a witness prime within a controlled distance. This is the
missing step that would turn the sieve into a proof.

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
(Stevenhagen 1995, not read here). No equivalence is established.

## B3 Moving primes, continued

### B3.2 No fixed window of nearby moduli suffices (heuristic)

For any H take n ≡ 1 modulo lcm(2, …, H+1). Then n + j is composite for 1 ≤ j ≤ H, and
composite numbers up to 2n divide n!, so each of them sees the square 1.

### B3.3 A prime witness within 256 (heuristic, scripts removed 2026-12-07)

Every n ≤ 100000 except 4, 5, 7 has a prime q with n < q ≤ n + 256 for which n! + 1 is
not a square modulo q. Found by a search for such primes, and every certificate was
re-checked by computing n! mod q a different way; both scripts were removed, so the claim
is heuristic until it is computed again. Windows of 4, 16, 64 and
128 exclude 14135, 54929, 96856 and 99911 values.

### B3.4 The first offset (heuristic)

If q = n + 1 is prime, n! + 1 ≡ 0 (mod q), so a solution needs q² | n! + 1: q must be a
Wilson prime for that exact power.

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
up to n. The possible square classes of b number at most |C/(2C + C[2] + S_n)|. Through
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

### B8.17 Integer budget contradiction (heuristic, Lean draft)

Plain statement: for natural numbers N,E,b,L with b,L positive, N+b=b²,
bL≤E and E²≤NL² are inconsistent.

Proof idea: square bL≤E and use N<b², L²>0; then NL²<b²L²≤E²≤NL².

Lean: `Brocard.PrimeMatrix.weighted_budget_exclusion`, draft in
`lean/Brocard/Modular/WeightedBudget.lean`. Only the arithmetic conclusion
is formalized in source; the parity-check and packing hypotheses are not Lean-checked.
Looked up Nat.mul_lt_mul_of_pos_right, Nat.pow_le_pow_left and Nat.mul_pow in
https://leanprover-community.github.io/mathlib4_docs/Init/Data/Nat/Basic.html
(current docs, not a pinned build). Neither Lean/Lake nor the parent workspace
rules are accessible in this session's local environment. The pinned build and
axiom audit were not run; retain heuristic/draft. No independent review.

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

### B8.20 Uniqueness of a positive residue (heuristic; Lean draft)

Plain statement: if 0<k,l≤V≤F and k≡l mod F, then k=l.

Proof idea: subtract 1, obtaining two congruent integers in [0,F). Their residues
are the integers themselves, hence equal.

Lean: `Brocard.PrimeMatrix.unique_positive_residue`, draft in
`lean/Brocard/Modular/UniquePositiveResidue.lean`. Looked up Nat.ModEq.sub and
Nat.modEq_and_modEq_iff_modEq_mul in the current Mathlib docs
(https://leanprover-community.github.io/mathlib4_docs/Mathlib/Data/Nat/ModEq.html).
The source only formalizes the uniqueness implication, not B8.19's arithmetic
construction. Neither the parent workspace rules nor the pinned Lean/Lake
installation is accessible in the local environment. Build and axiom audit not run;
keep heuristic/draft. No independent review.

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

### B8.22 The two-adic upper-block check and n=6 (heuristic)

Plain statement: in a doubled solution with t even, write e=v_2(N).
Then e=2v_2(t) is even and positive; N/2^e ≡ 2^e−1 mod 8.
If t is odd, e≥3. Applying the check to the two B8.21 survivors leaves n=7,
where t=6. This is a finite consequence of the computed filter and the written
necessary-condition proofs, not a Lean-checked theorem or a new search bound
for the unrestricted conjecture.

Proof idea: cancel the full 2-power from t², and use that every odd square is
1 mod 8. For t odd, t²−1 is divisible by 8.

Proof. If t=2^s u with s≥1 and u odd, t²−1 is odd. Hence e=2s and
N/2^e=u²(2^e u²−1)≡2^e−1 mod 8. If t is odd then t²≡1 mod 8, giving e≥3.
In particular the required odd unit is 3 mod 8 for e=2, and 7 mod 8 for e≥4.
At n=6, N=180=2²·3²·5, e=2. Odd t is impossible; even t requires N/4≡3
mod 8, but 45≡5. At n=7, N=1260=6²(6²−1), so t=6 gives m=71.
No independent review or Lean build for this deduction. The 2-adic test is
documented separately; the script stops at the two CRT survivors.
