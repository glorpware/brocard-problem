# V5 · Can the square root be a character?

The connection is **precise**. For $n\ge4$ write $G=A_n$ for the even permutations. A virtual character is a difference of two complex representation traces. Its degree is its value at the identity. Write $\rho_G$ for the regular character, equal to $n!/2$ there and zero elsewhere. A solution means positive integers with $m^2=n!+1$. The numerical equation supplies local characters. The challenge is to control the trace on permutations whose order has several different prime divisors.

See the [full proofs and trace table](../docs/research/2026-12-11-alternating-graphs.md). The Lean theorems use Mathlib's finite dimensional complex representations. V5.1–2, V5.4 and V5.6–12 have corresponding Lean declarations. The graph action is the kernel of an equivariant incidence operator.

### V5 Character lifts on alternating groups

**Plain statement:** Ask whether the local traces forced by the factorial equation can be extended with small values at mixed orders. A uniform bound of one would exclude every further solution. The equation alone has not supplied that bound.

### V5.1 The three known roots as graph cycle spaces

**Plain statement:** For n ≥ 4, a virtual character χ of positive degree on the alternating group satisfies χ times its conjugate equal to one plus twice the regular character exactly at n = 4, 5, 7. At these indices honest representations of degrees 5, 11, 71 come from graphs.

**Proof idea:** Take two copies of the family of $r$-subsets, with $r=1,2,3$ respectively, joining disjoint subsets across the copies. The graph is connected, and an even permutation has cycle-space trace one plus the number of fixed edges minus the number of fixed vertices. Counting unions of permutation cycles gives absolute trace one off the identity. Conversely the degree must solve the numerical equation. At $n\ge9$ restriction to a small abelian subgroup forces some absolute trace to exceed one, as in V5.11. The two remaining small indices fail by direct squaring.

**Lean:** `Brocard.Alternating.alternating_square_classification`. The same file proves the exact pair characterization in `Brocard.Alternating.virtual_root_iff`.

### V5.2 The exact local extension criterion

**Plain statement:** A virtual character of degree m with sign εₚ on every nonidentity p-element exists exactly when m is congruent to εₚ modulo the full p-part of the group order for each prime p dividing that order. On the alternating group for n ≥ 4, in the range 1 < m < √(2n! + 1), existence for some signs is equivalent to n! + 1 = m².

**Proof idea:** Averaging on a Sylow subgroup gives the necessary congruences. Conversely the [construction by fixed-point counts](V-permutation-marks.md) gives a difference of two permutation characters. For the alternating group the allowed signs are equivalent to divisibility of $m^2-1$ by $n!$. The degree interval leaves exactly one possible positive multiple.

**Lean:** `Brocard.Alternating.alternating_local_extension`. The finite-group equivalence, the realization on Sylow subgroups for $m>1$ and the signed modular equivalence are `local_sign_lift_iff`, `honest_on_sylow` and `signed_lift_iff_modular_root` in the same namespace.

### V5.3 Exponential size of a mixed trace

**Plain statement:** At a sufficiently large solution, every lift in V5.2 has absolute trace at least $3^{n/6-o(n)}$ at some element of order $3q$ with $q$ an odd prime different from three.

**Proof idea:** A side opposite the power of three contains an odd prime $q$ of size $O(\sqrt n)$ by V5.7. On the other letters take as many disjoint triples as possible. The resulting abelian subgroup has two axes on which the traces are controlled. Its degree has incompatible signs on the two group orders. Orthogonality then forces the remaining traces to carry an exponentially large sum of squares. V5.12 makes the order and lower bound explicit.

### V5.4 Classification of global lifts for all modular roots

**Plain statement:** If n ≥ 9 and n! divides m² − 1, a virtual character of degree m on the alternating group with absolute trace one off the identity exists exactly when m has one common sign modulo (n!/2) divided by the product of the primes in (n − 3, n]. In that case a real-valued lift exists, and it can be taken to be a difference of permutation characters.

**Proof idea:** The order-12 and order $3p$ subgroups force a common sign on all primes through $n-3$. The omitted primes each use so many letters that a permutation involving one of them must be just that cycle. Every nontrivial cyclic subgroup therefore has a common sign. Apply V5.18 to obtain a difference of permutation characters with those traces.

**Lean:** `Brocard.Alternating.global_lift_classification`.

### V5.5 Exact first failure by support size

**Plain statement:** For the modular roots of V5.4, write $s=7$ if the signs at two and three differ. Otherwise let $s=q+3$ for the first prime $q$ of different sign, when it exists. If $s\le n-2$, traces of modulus one can be attained below $s$ moved letters, but the least maximum through $s$ is 5 in the first case, or $q+1$ for $q\equiv1$ modulo three and $q-1$ otherwise.

**Proof idea:** At first contact only one mixed cycle type involving opposite signs is possible. Its trace is rational by averaging over powers, and integral because it is an algebraic integer. Average over the two subgroups separately to obtain two congruences on this trace. The least absolute simultaneous residue gives the displayed lower bound. To attain it, correct the local interpolation by a multiple of the change in fixed point count under powering. Larger supports lie outside the objective, and continue to obey character constraints.

### V5.6 A small modulus with incompatible signs

**Plain statement:** If n ≥ 9 and n! + 1 = m², then either m is neither 1 nor −1 modulo 12, or there is a prime 5 ≤ p ≤ ⌈n/2⌉ for which m is neither 1 nor −1 modulo 3p. In particular p ≤ n − 3 whenever the second alternative holds.

**Proof idea:** Each side of the consecutive split must have a prime at most ⌈n/2⌉. Otherwise that side divides the middle binomial coefficient, and its upper bound contradicts factorial growth starting at nine. If the signs already match modulo 12, the other side supplies a prime distinct from two and three. This forces the second alternative.

**Lean:** `Brocard.Alternating.exists_mixed_order_obstruction`.

### V5.7 An explicit small prime opposite three

**Plain statement:** For n ≥ 396 and n! + 1 = m², some prime 5 ≤ p ≤ 4⌊√n⌋ divides the one of m − 1 and m + 1 that is not divisible by 3. More generally, for positive integers b and k with 11b² ≤ n ≤ bk, each of (m − 1)/2 and (m + 1)/2 has an odd prime divisor at most k.

**Proof idea:** Suppose the odd part of four times one side avoids all primes through k. It divides a multinomial coefficient for b groups of size at most k, bounded by bⁿ. Restoring the power of two still gives too small a product under the hypotheses, since exp(1) < 11/4. The integral block choice b = ⌊√(n/11)⌋ gives the displayed cutoff.

**Lean:** `Brocard.Alternating.exists_small_opposite_prime`.

### V5.8 An integral Parseval bound

**Plain statement:** For d integers with sum m, let r be the remainder of m modulo d. Then d times the sum of their squares minus m² is at least r(d − r). The integers may be negative, as happens for multiplicities of a virtual character.

**Proof idea:** Subtract the integer quotient of m by d from each entry. A product of two consecutive integers is always nonnegative. Sum this inequality over the shifted entries, expand the squares and use the remainder identity.

**Lean:** `Brocard.Alternating.residue_mul_complement_le`.

### V5.9 A strict gap in abelian character energy

**Plain statement:** If n ≥ 9 and n! + 1 = m², there is an order d equal to 12 or to 3p for a prime 5 ≤ p ≤ ⌈n/2⌉ such that every list of d integers of sum m has d times its sum of squares minus m² at least 2(d − 2), strictly above d − 1. This excludes the integral multiplicities needed for the abelian restriction in V5.1.

**Proof idea:** Take the order supplied by V5.6. The remainder is nonzero since three divides the order and does not divide m. Both endpoint residues fail, so the remainder lies from 2 through d − 2. Use V5.8 and minimize the quadratic on this interval.

**Lean:** `Brocard.Alternating.exists_parseval_gap`.

### V5.10 A mixed trace on an abelian product

**Plain statement:** A solution n! + 1 = m² with n ≥ 396 gives a prime 5 ≤ q ≤ 4⌊√n⌋. Set P = 3^⌊(n − q)/3⌋. On any product of finite abelian groups of orders P and q, consider a difference of two complex characters of degree difference m and absolute value one on both punctured axes. Some element with both coordinates nonzero has squared absolute trace at least P − 1/(P − 1).

**Proof idea:** In an abelian group the Fourier coefficients of virtual characters are integers, from multiplicities of equivariant maps. Orthogonality turns V5.8 into a lower bound for the sum of squared traces away from the identity. The prime from V5.7 gives opposite congruences, keeping the degree far from zero modulo the product order. Remove the axis contributions and average over the mixed elements.

**Lean:** `Brocard.Alternating.exists_large_mixed_trace`.

### V5.11 Excluding a globally bounded character on the alternating group

**Plain statement:** If n ≥ 9 and n! + 1 = m², every virtual character of degree m on the alternating group on n letters has absolute value greater than one at some nonidentity element. This rules out the global character identity in V5.1. It does not assert that a solution produces such an identity.

**Proof idea:** Construct disjoint even actions of a three-cycle with either the group consisting of the identity and the three double transpositions on four letters, or a prime cycle. Restrict both representations to the resulting abelian subgroup. The integral Fourier coefficients there obey V5.9. The sum of squared traces exceeds the number of nonidentity elements, forcing a value above one.

**Lean:** `Brocard.Alternating.exists_large_alternating_trace`.

### V5.12 A large trace of exact order three times a prime

**Plain statement:** A solution n! + 1 = m² with n ≥ 396 gives a prime 5 ≤ q ≤ 4⌊√n⌋. Set P = 3^⌊(n − q)/3⌋. Every virtual character of degree m on the alternating group on n letters with absolute value one at all elements of orders 3 and q has squared absolute value at least P − 1/(P − 1) at some element of order exactly 3q.

**Proof idea:** Choose q before the representations, using the small-prime estimate. Embed the product of commuting three-cycles and a disjoint q-cycle on the available letters. Restriction gives the hypotheses of V5.10 on the two axes. The mixed element supplied there has order exactly 3q by injectivity and coprimality.

**Lean:** `Brocard.Alternating.exists_large_trace_order_three_mul`.

### V5.13 Exact cycle traces and two nonsolution controls

**Plain statement:** Direct action on the cycle basis and fixed-set counts agree on all even permutations for $(n,r)=(4,1),(5,2),(6,2),(7,3),(8,3)$. The degrees are $5,11,61,71,449$. Only the three known solutions have absolute character one off the identity in this list.

**Proof idea:** A spanning tree yields a cycle vector for each remaining edge. Its coefficient on this edge after applying a permutation gives a diagonal entry of the action. Independently, assign each permutation cycle to one side, the other side or neither and count invariant subsets and edges. The controls have trace $-5$ on 40 elements at six letters and trace 17 on 210 elements at eight letters.

Run `.venv/bin/python -O -I scripts/models/disjoint_traces.py` from the repository root.
