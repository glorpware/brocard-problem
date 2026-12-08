L141 | pp 1-30 of 121 | partial
# The abc of Number Theory

## Results

[p. 4] Taxi cab number: 1729 (historical example; no power-sum identity displayed).

[p. 19-20] **Serre's Modularity Conjecture** (joint work of Khare and Wintenberger, 2006). Let ρ: G_Q -> GL_2(F) be an absolutely irreducible, continuous, odd two-dimensional representation of G_Q over a finite field F = F_(ℓ^r) of characteristic ℓ. There is a normalized modular eigenform f = q + a_2*q^2 + a_3*q^3 + ... of level N = N(ϱ), weight k = k(ϱ) and some Nebentype character χ: Z/NZ -> F* such that for every prime p coprime to Nℓ,

(20.a) Trace(ρ(Frob_p)) = a_p, det(ρ(Frob_p)) = p^(k-1)*χ(p).

[p. 21-22] **Waring's Problem** (Balasubramanian, Deshouillers, Dress, 1986): every positive integer n is a sum of at most 19 fourth powers:

(21.a) n = x_1^4 + ... + x_19^4.

19 is optimal: 79 needs 19 terms.

[p. 23] **Lower bound for g(k)** (p. 28 attributes it to J. A. Euler). For every integer k >= 2,

(23.a) g(k) >= I_k = 2^k + q_k - 2, q_k = floor((3/2)^k).

[p. 24] Waring (1770): every positive integer is a cube or a sum of at most nine cubes, or a fourth power or a sum of at most nineteen fourth powers; analogous laws for each degree. Lagrange (1770) proved the Bachet-Fermat four-squares conjecture.

[p. 25] G(k) <= g(k) (k >= 2). Known: G(1) = 1, G(2) = 4, G(4) = 16.

[p. 26] **Lagrange:** g(2) = G(2) = 4.

[p. 27] Known values:
- g(2) = 4 (Lagrange, 1770).
- g(3) = 9 (Kempner, 1912).
- g(4) = 19 (Balasubramanian, Deshouillers, Dress, 1986).
- g(5) = 37 (Chen Jingrun, 1964).
- g(6) = 73 (Pillai, 1940).
- g(7) = 143 (Dickson, 1936).

[p. 28] **The Ideal Waring Theorem. Conjecture** (C. A. Bretschneider, 1853): g(k) = I(k) for every k >= 2. Known for 4 <= k <= 471600000.

[p. 29] **Mahler (1957):** g(k) = 2^k + q_k - 2 for all sufficiently large k. The proof uses ineffective results of Diophantine approximation.

[p. 30] **Waring's Problem and the abc Conjecture.** S. David: abc implies the ideal Waring theorem g(k) = 2^k + q_k - 2 for large k. S. Laishram: explicit abc implies the ideal Waring theorem for all k (k >= 2 in the preceding statement). The abc conjecture and its explicit form are not yet stated in this installment.

## Notation

[p. 20] G_Q: Galois group in Serre's statement; F = F_(ℓ^r): finite field of characteristic ℓ; ρ: representation; f: normalized modular eigenform with coefficients a_p; N, k, χ: level, weight, Nebentype; Frob_p: Frobenius at p. The slide uses both ρ and ϱ for the representation.

[p. 23, 25] For integer k >= 2:
- g(k): least positive integer s such that every positive integer N is expressible as a sum x_1^k + ... + x_s^k (at most s terms, as on pp. 21, 23).
- G(k): least positive integer s such that every sufficiently large positive integer N is expressible as a sum x_1^k + ... + x_s^k.
- q_k, r_k: quotient and remainder in 3^k = q_k*2^k + r_k, 0 < r_k < 2^k; q_k = floor((3/2)^k).
- I_k (I(k) on p. 28) = 2^k + q_k - 2; n_k = (q_k - 1)*2^k + (2^k - 1).

## Proofs

[p. 20] **Serre's Modularity Conjecture.** Statement only; no proof on the slides.

[p. 21-22] **g(4) = 19; optimality of 19.** Upper bound cited, proof not supplied. Lower bound:
- If n < 3^4 = 81, every nonzero x_i in n = x_1^4 + ... + x_g^4 is 1 or 2 (positive bases as on the slide).
- A minimal representation has at most 15 ones <= sixteen ones can be replaced by one 2^4.
- 81 = 5*2^4 + 1.
- The integer n < 81 needing the most terms is 4*2^4 + 15*1^4 = 4*16 + 15 = 79 <= use as many 2^4 as possible and the remainder in ones; 79 needs 4 + 15 = 19 terms.
- g(4) >= 19 <= the representation of 79; together with the cited upper bound, g(4) = 19.

[p. 23] **Lower bound for g(k).**
- 3^k = q_k*2^k + r_k, 0 < r_k < 2^k, q_k = floor((3/2)^k) <= Euclidean division.
- For n < 3^k only x_i in {1,2} are needed for nonzero summands in n = x_1^k + ... + x_g^k.
- Seek n < 3^k whose minimal representation has 2^k - 1 summands 1^k.
- The largest such n is n_k = (q_k - 1)*2^k + (2^k - 1) <= division by 2^k, since n_k = q_k*2^k - 1 < 3^k.
- Minimal number of terms is I_k = (q_k - 1) + (2^k - 1) = 2^k + q_k - 2 <= using the maximum number of 2^k terms and the remainder of ones.
- g(k) >= I_k for all k >= 2 <= the example n_k.

[p. 26] **g(2) = G(2) = 4.**
- g(2) <= 4 <= Lagrange: every positive n has n = x_1^2 + x_2^2 + x_3^2 + x_4^2.
- g(2) = G(2) >= 4 as written on the slide <= infinitely many positive integers are not sums of three squares (smallest: 7).
- Thus g(2) = G(2) = 4 <= G(2) <= g(2), upper and lower bounds.
The four-square proof and derivation of the three-square obstruction are not given.

[p. 27-30] **Other evaluations, ideal Waring theorem and implications of abc.** Statements only; no proofs supplied for the other evaluations, verification range, Mahler's theorem or the two conditional implications.

## Computations

[p. 25] Conjectured G(k) sequence, k = 1..20 (OEIS A079611):
1, 4, 4, 16, 6, 9, 8, 32, 13, 12, 12, 16, 14, 15, 16, 64, 18, 27, 20, 25.

[p. 27] g(k) sequence for k >= 1 (OEIS A002804), displayed prefix for k = 1..13:
1, 4, 9, 19, 37, 73, 143, 279, 548, 1079, 2132, 4223, 8384, ...

[p. 28] Verified range stated for ideal Waring: 4 <= k <= 471600000; no computation method, implementation or timing provided.

## Remarks

[p. 28-30] The ideal Waring formula for all k >= 2 is conjectural in the slides. Mahler's unconditional eventual equality is ineffective: the threshold beyond which g(k) <= 2^k + q_k - 2 is proved is unknown. Ordinary abc implies eventual equality; explicit abc would imply equality for all k.

[p. 26] Lower bounds for Waring's functions are easier than upper bounds.

## Cites

[p. 20-30] No numbered argument references in this part; result attributions are recorded above. The two sequence sources are unnumbered:
- [p. 25] OEIS A079611 (https://oeis.org/A079611): conjectured G(k) sequence.
- [p. 27] OEIS A002804 (https://oeis.org/A002804): g(k) sequence.
