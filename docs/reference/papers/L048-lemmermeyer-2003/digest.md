L048 | pp 1-18 of 18 | done

# Higher Descent on Pell Conics. I. From Legendre to Selmer

## Results

[p. 1] §1. Explicit units.

- (U.a) Richaud-Degert type: d = b^2 + m, b | 4m. α = b + sqrt(d), Nα = -m; α is a unit if m ∈ {±1, ±4}; if not, α^2/m is a unit. [note: the assertion that α itself is a unit for m = ±4 conflicts with Nα = -m.]
- (U.b) Brahmagupta: a^2 - nb^2 = k gives x = 2ab/k, y = (a^2 + nb^2)/k satisfying x^2 - ny^2 = 1. Integral for k = ±1, ±2; for k = ±4 an integral solution can be constructed; x,y necessarily integral if k divides the squarefree integer n. [note: x and y appear interchanged in the printed identity.] [omitted: construction for k = ±4, not supplied in source, p. 1]
- Malebranche's claim: Ax^2 + 1 = y^2 easily solved if A = b^2 + m, m | 2b [1]. Euler: x^2 - dy^2 = 1 explicitly solvable for d = b^2c^2 ± 2b or b^2c^2 ± b [2].
- [p. 2] Richaud-Degert fields Q(sqrt(d)): d = a^2 ± r, r | 2a. For d = m^2+1 the continued fraction of sqrt(d) has period 1. Examples (overline = periodic part):
  - d = k^2+k: sqrt(d) = [k, overline(2,2k)].
  - d = k^2+2k: sqrt(d) = [k, overline(1,2k)].
  - d = a^2k^2+a: sqrt(d) = [ak, overline(2k,2ak)].
  - d = a^2k^2+2a: sqrt(d) = [ak, overline(k,2ak)].
  Euler [2] gives expansions for d = n^2+1, n^2+2, n^2+n, 9n^2+3. Perron [3]: polynomial f(x) with explicit continued fraction of sqrt(f(x)), examples of period <= 6. Bernstein [4]: units with arbitrarily long continued-fraction periods.
- Nathanson [5]: X^2 - DY^2 = 1 with D = x^2+d has nontrivial solutions X,Y ∈ Z[x] iff d = ±1, ±2.

[p. 2] §2. Legendre.

[p. 3] Proposition 2.1. Let p be prime.
1. p ≡ 1 (mod 4) => X^2 - pY^2 = -1 has integral solutions.
2. p ≡ 3 (mod 8) => X^2 - pY^2 = -2 has integral solutions.
3. p ≡ 7 (mod 8) => X^2 - pY^2 = +2 has integral solutions.

[p. 3] If A = MN with M,N odd primes ≡ 3 (mod 4), Mx^2 - Ny^2 = ±1 is solvable; Legendre uses solvability with right-hand side 1 to prove (p|q) = -(q|p) for primes ≡ 3 (mod 4). If M,N ≡ 1 (mod 4), none of x^2 - MNy^2 = -1, Mx^2 - Ny^2 = ±1 can be excluded. Legendre [6]: every nonsquare A admits a factorization A = MN for which Mx^2 - Ny^2 = ±1 or ±2 is solvable with an appropriate sign. His two arguments for uniqueness are inconclusive (see Theorem 3.3).

[p. 4] Proposition 2.2. Solvability of X^2 - AY^2 = 1 implies solvability of one of Mr^2 - Ns^2 = 1 or Mr^2 - Ns^2 = 2, where MN = A.

[p. 4] Proposition 2.3. Let p denote a prime.
1. p ≡ 3 (mod 8) => pr^2 - 2s^2 = 1 has integral solutions.
2. p ≡ 5 (mod 8) => 2pr^2 - s^2 = 1 has integral solutions.
3. p ≡ 7 (mod 8) => 2r^2 - ps^2 = 1 has integral solutions.
If p ≡ 1 (mod 8), any of the three may be solvable.

[p. 5] Proposition 2.4. (Special cases of Richaud's statements without proof [8]; his d need not be squarefree.)
1. If p,q are primes ≡ 5 (mod 8), X^2 - 2pY^2 = -1 and X^2 - 2pqY^2 = -1 are solvable in integers.
2. If p,q,r are primes ≡ 5 (mod 8) and (2p|q) = (2p|r) = -1, X^2 - 2pqrY^2 = -1 is solvable in integers.
3. If p ≡ 5 (mod 8), a,b ≡ 1 (mod 8) are primes and (2p|a) = (2p|b) = -1, X^2 - 2apY^2 = -1 and X^2 - 2abpY^2 = -1 are solvable in integers.
4. If p,q ≡ 5 (mod 8), a ≡ 1 (mod 8) are primes and (pq|a) = -1, X^2 - 2apqY^2 = -1 is solvable in integers.

[p. 5] Proposition 2.5. Let p_i be primes. [9]
1. If d = p_1 p_2 p_3 p_4, p_i ≡ 5 (mod 8), X^2 - p_1 p_2 p_3 Y^2 = -1 is solvable and (p_4|p_1) = (p_4|p_2) = (p_4|p_3) = 1, then X^2 - dY^2 = -1 is solvable. Generalizes to arbitrary numbers of primes.
2. If d = p_1 p_2 p_3 p_4, p_i ≡ 5 (mod 8), X^2 - p_1 p_2 p_3 Y^2 = -1 is solvable, (p_1|p_3) = (p_2|p_3) = -1 and (p_1|p_4) = (p_2|p_4) = (p_3|p_4) = -1, then X^2 - dY^2 = -1 is solvable. Generalizes to arbitrary numbers of primes.
3. If d = p_1 p_2 p_3 p_4, p_1 ≡ ... ≡ p_4 ≡ 5 (mod 8), then X^2 - dY^2 = -1 is solvable if (p_1 p_2|p_3) = (p_1 p_2|p_4) = (p_3 p_4|p_1) = (p_3 p_4|p_2).

[p. 5] Proposition 2.6. Let p_1,...,p_n be primes p_i ≡ 1 (mod 4), n >= 3 odd, d = p_1...p_n. If (p_i|p_j) = +1 for at most one pair (i,j), then X^2 - dY^2 = -1 has an integral solution. Tano [10]; n = 3 due to Dirichlet [7].

[p. 5] Proposition 2.7. Let p_1,...,p_n be primes p_i ≡ 1 (mod 4), n odd. If no triple i,j,k satisfies (p_i|p_j) = (p_j|p_k) = +1, then X^2 - dY^2 = -1 has an integral solution. Trotter [11], motivated by Pumplün [12]. Newman [13] assumes the stronger condition (p_i|p_j) = -1 for all i != j.

[p. 5] Dickson's group structure [14]: identify Mr^2 - Ns^2 = 1 and Mr^2 - Ns^2 = 2 with M Q^(×2) and 2M Q^(×2), respectively, in Q^×/Q^(×2); called the 2-Selmer group of the corresponding Pell equation [15]. Residue-symbol criteria above will be interpreted as Selmer-group computations for particular discriminants.

[p. 5] §3. Dirichlet.

[p. 6] Proposition 3.1. For primes p ≡ 9 (mod 16) with (2|p)_4 = -1, 2pr^2 - s^2 = 1 has an integral solution. [7]

[p. 6] Proposition 3.2. Let p ≡ q ≡ 1 (mod 4) be distinct primes.
1. (p|q) = -1 => s^2 - pqr^2 = -1 has an integral solution.
2. (p|q)_4 = (q|p)_4 = -1 => s^2 - pqr^2 = -1 has an integral solution. [7]

[p. 6] Theorem 3.3. Let A be a positive squarefree integer. Exactly one pair of positive integers (M,N) != (1,A) with MN = d has Mr^2 - Ns^2 = 1 or Mr^2 - Ns^2 = 2 solvable. [note: d occurs in the statement instead of A; the proof uses A. The nonsquare restriction is implicit in the Pell setup.] [7]

[p. 6-7] Ideal interpretation: if K = Q(sqrt(d)) has fundamental unit of norm +1, exactly one nontrivial relation in the usual class group among ambiguous ideals; trivial relation from the factorization of (sqrt(d)). This is a step in the ambiguous class number formula.

[p. 7] §4. Rédei, Reichardt, Scholz.

(4.a) C = Cl_2^+(k), e_2 = dim_(F_2)(C/C^2), e_4 = dim_(F_2)(C^2/C^4). For d = disc k, d = Δ_1 Δ_2 into discriminants is a splitting of the second kind (C_4-decomposition) if (Δ_1|p_2) = (Δ_1|p_2) = +1 for all primes p_i | Δ_i. [note: repeated symbol in the source; compare Lemma 5.1, which uses the symbol in the other direction as well.]

[p. 7] Proposition 4.1. The 4-rank e_4 equals the number of independent splittings of the second kind of d. [16]

[p. 7] Proposition 4.2. Let k^+ = Q(sqrt(m)) be a real quadratic number field, k^- = Q(sqrt(-m)). The 4-ranks r_4^+(k^+) of Cl^+(k^+) (strict) and r_4(k^-) of Cl(k^-) satisfy r_4^+(k^+) <= r_4(k^-) <= r_4^+(k^+) + 1. [17]

[p. 7] Bouvier [18]: the 4-ranks and 8-ranks of Q(sqrt(2),sqrt(m)) and Q(sqrt(2),sqrt(-m)) differ by at most 4.

[p. 7] Proposition 4.3. Let k be totally real with odd class number; let 2^m >= 4 be an integer such that k contains the maximal real subfield of the field of 2^m-th roots of unity; let d ∈ k^× be nonsquare. The 2^m-ranks r_m(K), r_m(K') of the strict class groups of K = k(sqrt(d)), K' = k(sqrt(-d)) satisfy r_m(K) - r_m(K') <= R^- - r, where R^- and r are the unit ranks of K^- and k, respectively. [19] [note: K^- is used for the unit-rank definition but the second field was denoted K'.]

[p. 7] Proposition 4.4. If Cl_2^+(k) is elementary abelian, Nε = -1. [16,20]

[p. 8] (4.b) For d = d_1...d_n, Rédei matrix R(d) = (a_ij), n by n, a_ij = (d_i|p_j) for i != j and a_ii = sum_(i!=j) a_ij. [note: the printed off-diagonal entries are written as ordinary residue symbols, with no explicit conversion to additive F_2 entries; the rank formula is for the Rédei matrix.] 
(4.c) e_4 = n-1-rank R(d).
Thus rank R(d) = n-1 <=> e_4 = 0 => Nε = -1.

[p. 8] (4.d) Product of splittings d = Δ_1 Δ_2 and d = Δ'_1 Δ'_2 is d = Δ''_1 Δ''_2 with Δ''_1 = Δ_1 Δ'_1/gcd(Δ_1,Δ'_1)^2. [21]

[p. 8] Proposition 4.5. The fundamental unit of the quadratic field K has negative norm iff its strict Hilbert class field is totally real.

[p. 8] Theorem 4.6. Let k be quadratic of discriminant d. There is a bijection between unramified cyclic C_4-extensions and C_4-factorizations of d. Here unramified means outside infinity. [16,22]

[p. 9] Proposition 4.7. Let k be real quadratic of discriminant d, d a sum of two squares, d = Δ_1 Δ_2 a C_4-factorization. Then cyclic quartic C_4-extensions K/k containing Q(sqrt(Δ_1),sqrt(Δ_2)) are real iff (Δ_1|Δ_2)_4 (Δ_2|Δ_1)_4 = +1. Moreover, if there exists an unramified cyclic octic extension L/k containing K, then (Δ_1|Δ_2)_4 = (Δ_2|Δ_1)_4. [22]

[p. 9] Theorem 4.8. Let k = Q(sqrt(d)) be real quadratic, d = disc k = Δ_1 Δ_2 a product of two positive prime discriminants. h(k), h^+(k), ε denote class number, strict class number and fundamental unit of O_k; ε_1, ε_2 are the fundamental units of k_1 = Q(sqrt(Δ_1)), k_2 = Q(sqrt(Δ_1)). [note: the source repeats Δ_1 in k_2; the symbols below use Δ_2 for the second prime discriminant.] [22]
1. (Δ_1|Δ_2) = -1 => h(k) = h^+(k) ≡ 2 (mod 4), Nε = -1.
2. (Δ_1|Δ_2) = +1 => (ε_1|Δ_2) = (ε_2|Δ_1) = (Δ_1|Δ_2)_4 (Δ_2|Δ_1)_4, and Theorem 4.6 gives a cyclic quartic subfield K of k^1 containing k_1 k_2:
   - i) (Δ_1|Δ_2)_4 = -(Δ_2|Δ_1)_4 => h^+(k) = 2h(k) ≡ 4 (mod 8), Nε = +1, K totally complex.
   - ii) (Δ_1|Δ_2)_4 = (Δ_2|Δ_1)_4 = -1 => h^+(k) = h(k) ≡ 4 (mod 8), Nε = -1, K totally real.
   - iii) (Δ_1|Δ_2)_4 = (Δ_2|Δ_1)_4 = +1 => h^+(k) ≡ 0 (mod 8), K totally real.

[p. 9] Corollary 4.9. Let p = Δ_1 and q = Δ_2 ≡ 1 (mod 4) be positive prime discriminants, Δ_2 fixed. Then
- 4 | h^+(k) <=> (Δ_1|Δ_2) = 1 <=> p ∈ Spl(Ω_4^+(Δ_2)/Q).
- 4 | h(k) <=> (Δ_1|Δ_2)_4 = (Δ_2|Δ_1)_4 <=> p ∈ Spl(Ω_4(Δ_2)/Q).
- 8 | h^+(k) <=> (Δ_1|Δ_2)_4 = (Δ_2|Δ_1)_4 = 1 <=> p ∈ Spl(Ω_4^+(Δ_2)/Q).
[note: the third line repeats Ω_4^+; the source defines Ω_8^+ just below.]
(4.e) Governing fields:
- Ω_4^+(Δ_2) = Q(i,sqrt(Δ_2)).
- Ω_4(Δ_2) = Ω_4^+(sqrt(ε_2)) = Q(i,sqrt(Δ_2),sqrt(ε_2)). [note: argument Δ_2 omitted in the middle expression in source.]
- Ω_8^+(Δ_2) = Ω_4(Δ_2^(1/4)) = Q(i,Δ_2^(1/4),sqrt(ε_2)).
Existence of governing fields for 8 | h^+(k) implies infinitely many such fields, since sets of primes splitting in a normal extension have Dirichlet densities.

[p. 10] Proposition 4.10. Let p ≡ 1 (mod 4), r ≡ 3 (mod 4) be primes and k = Q(sqrt(-rp)). Then 8 | h(k) <=> (-r|p)_4 = +1. [23]

[p. 10] Despujols [24]: Nε = (-1)^(t-r), t = number of ramified primes, r = number of ambiguous ideal classes containing an ambiguous ideal.

[p. 10] §5. Graphs of Quadratic Discriminants.

[p. 10-11] (5.a) For discriminant d of a real quadratic field with all prime discriminants d_i positive (equivalently d is a sum of two integral squares), d = d_1...d_n. Reciprocity gives (d_i|p_j) = (d_j|p_i) for all 1 <= i,j <= n. Graph γ(d): V = {d_1,...,d_n}, E = {(d_i,d_j): (d_i|p_j) = (d_j|p_i) = -1}.
(5.b) Factorization d = Δ_1 Δ_2 into discriminants corresponds to bipartition {A_1,A_2}, A_i = {d_j: d_j | Δ_i}, A_1 ∪ A_2 = V, A_1 ∩ A_2 = ∅; nontrivial iff both nonempty. γ(Δ_1,Δ_2) retains all vertices, deletes within-part edges: E_(1,2) = {(d_i,d_j) ∈ E: i ∈ V_1, j ∈ V_2}.

[p. 11] Lemma 5.1. d = Δ_1 Δ_2 is a C_4-decomposition iff γ(Δ_1,Δ_2) is Eulerian.

[p. 11] Eulerian Vertex Decomposition (EVD): {A_1,A_2} for which γ(Δ_1,Δ_2) is Eulerian.

[p. 11] Proposition 5.2. The number of EVDs of γ(d) is 2^(e_2), where e_2 is the 4-rank of the strict class group of k = Q(sqrt(d)). [note: e_2 is defined as 2-rank in §4; the paragraph before this proposition also says the number of C_4-decompositions equals the 4-rank e_2, rather than its power of 2.]

[p. 11] Rédei matrix is the adjacency matrix of a graph Γ(d); deleting edges internal to V_1,V_2 for V = V_1 ∪ V_2, V_1 ∩ V_2 = ∅, gives γ(V_1,V_2). γ(d) is odd if for every bipartition of V, some a_1 ∈ A_1 has an odd number of neighbors a_2 ∈ A_2, or vice versa. [note: for oddness the trivial bipartition must be excluded for the definition to match the examples.]
[omitted: graph removed in the source, p. 11]
Examples: γ(5*13*17) odd, γ(5*29*41) not odd; negative Pell solvable in first, not second.

[p. 11] Proposition 5.3. Let discriminant d of a quadratic number field be a sum of two squares. If γ(d) is odd, then Nε = -1.

[p. 11-12] Proposition 5.4. Let d be the discriminant of a quadratic number field. Then
h^+(d) ≡ sum_T prod_((d_i,d_j)∈T) (1 - (d_i|p_j)) ≡ 2^(n-1) κ_d (mod 2^n),
where T runs over all spanning trees of the complete graph on n vertices and κ_d is the number of spanning trees of γ(d). [12,25]
Consequently Cl_2^+ elementary abelian <=> γ(d) odd. [11,25]

[p. 12] (5.c) Directed graphs: d = p_1...p_n, p_i ≡ 3 (mod 4), vertices d_i = -p_i, adjacency matrix A = (a_ij) defined by
- (p_j|p_i) = (-1)^(a_ij) if i != j,
- (p_j|p_i) = (-1)^(n+1) (d/p_i|p_i) if i = j.
This is a tournament (each edge has a unique direction). [26] [note: the diagonal is written with the residue symbol on the left in the source, not a formula for a_ii.]

[p. 12] Proposition 5.5. If n even, r_4(d) = n-1-rank A and r_4(-d) = n-rank A or n-1-rank A.
If n odd, r_4(d) = n-1-rank A or n-2-rank A, and r_4(-d) = n-2-rank A.
Define c_i by (-1)^(c_i) = (2|p_i) and v = (c_1,...,c_n)^T. When the rank formula is ambiguous, the greater value is attained if v ∈ im(A-I). [26]

[p. 12] Density problems: solvability of X^2 - ΔY^2 = -1 requires Δ to be a sum of two squares. D = set of quadratic discriminants not divisible by a prime ≡ 3 (mod 4); D(-1) = subset for which negative Pell is solvable. Rédei [27], also Cremona-Odoni [28]:
liminf_(x->inf) #{Δ ∈ D(-1): Δ <= x}/#{Δ ∈ D: Δ <= x} > α := prod_(j=1..inf) (1 - 2^(1-2j)) = 0.419422...
Stevenhagen [29] heuristically predicts density 1 - α = 0.580577... (not a theorem in this paper).

## Notation

[p. 1-6] Q, Z are rationals, integers; N is field norm when applied to a unit, otherwise a factor in A = MN. p_i are primes; X,Y and r,s denote equation variables, with p,q in (1) denoting minimal positive Pell solution coordinates (elsewhere prime labels). ε is a fundamental unit. α in §1 is an explicitly constructed element, in §4 a radicand, in the density discussion a constant. Overline in continued fractions indicates periodic part.

[p. 6-9] (a|p): quadratic residue symbol. (a|b)_4: rational biquadratic residue symbol, multiplicative in numerator and denominator [30]; for primes p ≡ 1 (mod 16), (p|8)_4 = +1, and for p ≡ 9 (mod 16), (p|8)_4 = -1. (ε_1|p_2) is quadratic residue character of ε_1 modulo a prime ideal of k_1 above p_2 if p_2 ≡ 1 (mod 4); for Δ_2 = 8, Δ_1 ≡ 1 (mod 8), define (ε_1|8) = (-1)^(T/4) for ε_1 = T+U sqrt(Δ_1). Q^(×2) denotes squares of nonzero rationals.
k,K: quadratic fields or extensions as specified; d = disc k in §4-5, d = d_1...d_n unique factorization into prime discriminants d_i (each a quadratic-field discriminant with just one ramified prime p_i). Cl, Cl^+ denote usual and strict class groups; Cl_2^+ strict 2-class group; h,h^+ corresponding orders; e_2,e_4 as in (4.a), with local e_2 notation in Proposition 5.2; r_4^+, r_4 strict and ordinary 4-ranks as specified, r_m in Proposition 4.3 is 2^m-rank. F_2 field of two elements. C_4 cyclic group of order 4; D_4 dihedral group (Gal(K/Q) in Theorem 4.6); k^1 Hilbert class field in the context of Theorem 4.8. Strict unramified = outside infinity; usual = everywhere. α >> 0 denotes totally positive. Spl(F/Q): primes splitting in F; Ω governing fields (4.e).

[p. 10-12] V vertex set, E ⊆ V × V edge set of an undirected graph. Degree of d_i: number of adjacent edges (d_i,d_j) ∈ V [note: source says V rather than E]. Eulerian = every vertex has even degree; source further states equivalence to a path traversing each edge exactly once [note: the latter characterization lacks a connectivity condition and a closed-path qualification]. Tree = connected graph with no cycles (closed paths with at least three vertices); spanning tree = tree subgraph containing every vertex. γ, Γ, EVD as in §5; κ_d counts spanning trees of γ(d). A is tournament adjacency matrix in (5.c), I identity, im denotes image; D, D(-1), α as above.

## Proofs

[p. 1-2] §1. Explicit units. The identities, integrality assertions, explicit continued fractions and cited results are stated in Results. No derivations of the families or polynomial classification are supplied in the source.

[p. 2-3] Proposition 2.1 (Legendre [6], p. 55).
- A prime; p,q smallest positive solution coordinates.
(1) p^2 - Aq^2 = 1.
- (p-1)(p+1) = Aq^2 => q = fgh with f ∈ {1,2}; either p+1 = fg^2 A, p-1 = fh^2 or p+1 = fg^2, p-1 = fh^2 A.
- ±2/f = x^2 - Ay^2 <= subtract the two identities.
- f = ±1 excluded mod 4; f = 2 contradicts minimality of p,q; hence f = -2 and -1 = x^2 - Ay^2. [note: the source first restricts f to {1,2} and later uses negative f; the mod 4 exclusion is in the negative-Pell prime case, whereas the next proposition also includes primes ≡ 3,7 (mod 8).]
- Remaining two congruence cases follow by similar arguments [omitted: details not supplied, p. 3].

[p. 3-4] Proposition 2.2 (Dirichlet's exposition [7], §1).
- A positive squarefree; p,q smallest values satisfying (1) other than (1,0).
(1) p^2 - Aq^2 = 1.
- (p+1)(p-1) = Aq^2, gcd(p+1,p-1) = 1 if p even, 2 if odd.
- p even => p+1 = Mr^2, p-1 = Ns^2, A = MN, q = rs; M = gcd(A,p+1), N = gcd(A,p-1).
- p odd => p+1 = 2Mr^2, p-1 = 2Ns^2, A = MN, q = 2rs; M = gcd(A,(p+1)/2), N = gcd(A,(p-1)/2).
(2) Mr^2 - Ns^2 = 2, Mr^2 - Ns^2 = 1 (respectively, by subtraction).
- Without knowing p, enumerate every factor M of A including 1,A, N = A/M. At least one auxiliary equation is soluble; excluding all but one gives integral solvability of the remaining equation (Legendre's method).

[p. 4] Proposition 2.3.
- Dirichlet applies the preceding exclusion method to prove Proposition 2.1 and this result [7]. No case-by-case proof reproduced.

[p. 5] Proposition 2.4. Stated without proof by Richaud [8]; no proof supplied.

[p. 5] Proposition 2.5. Results attributed to [9]; no proofs supplied.

[p. 5] Proposition 2.6. Attributed to Tano [10], n = 3 to Dirichlet [7]; no proof supplied.

[p. 5] Proposition 2.7. Generalization by Trotter [11] motivated by [12]; no proof supplied. The paper observes that these criteria admit the Selmer interpretation above.

[p. 6] Proposition 3.1.
- Consider 2r^2 - ps^2 = 1: s odd, (2|s) = +1 => s ≡ ±1 (mod 8) => s^2 ≡ 1 (mod 16).
- 2r^2 ≡ 2 (mod 16) and p ≡ 9 (mod 16) contradict that equation.
- Consider pr^2 - 2s^2 = 1: 1 = (2|p)_4 (s|p), (s|p) = (p|s) = 1 (quadratic reciprocity).
- Hence (2|p)_4 = 1, contradicting the hypothesis.
- Remaining equation 2pr^2 - s^2 = 1 soluble <= Proposition 2.3 and Legendre's exclusion method.

[p. 6] Proposition 3.2. Dirichlet treats d with two or three prime factors [7]; no proof of either case supplied.

[p. 6] Theorem 3.3 (Dirichlet).
- (3.3.a) All solutions P^2 - AQ^2 = 1: P+Q sqrt(A) = ±(p+q sqrt(A))^m, m ∈ Z, p+q sqrt(A) fundamental solution.
- Up to sign P = ((p+q sqrt(A))^m + (p-q sqrt(A))^m)/2 => P ≡ p^m (mod A).
- m odd => P ≡ p (mod 2).
- p even: p ≡ -1 (mod M), p ≡ 1 (mod N) => P ≡ -1 (mod M), P ≡ 1 (mod N) => same auxiliary equation Mr^2 - Ns^2 = 2 as fundamental solution.
- p odd: p ≡ -1 (mod 2M), p ≡ 1 (mod 2N) => same auxiliary equation Mr^2 - Ns^2 = 1.
- m even => r^2 - As^2 = 1.
- Hence exactly two equations have integral solutions, exactly one nontrivial as stated.
- [p. 6-7] Ideal interpretation as in Results; equivalent results also follow by continued fractions [31], or from Gauss's result via Pall [32]. [note: proof's congruences are kept as printed; step for even m is asserted without details.]

[p. 7] Proposition 4.1. Rédei [16]; no proof supplied.

[p. 7] Proposition 4.2. Damey-Payan [17]; no proof supplied.

[p. 7] Proposition 4.3. Special case of Oriat [19]; no proof supplied.

[p. 7-8] Proposition 4.4.
- Rédei-Reichardt and Iyanaga [16,20]; no proof of the implication supplied.
- e_4 = 0 <=> rank R(d) = n-1 <= (4.c); hence maximal rank implies Nε = -1.
- Product (4.d) well defined <= Δ_1 Δ'_1/gcd(Δ_1,Δ'_1)^2 = Δ_2 Δ'_2/gcd(Δ_2,Δ'_2)^2 and Δ_1 Δ'_2/gcd(Δ_1,Δ'_2)^2 = Δ_2 Δ'_1/gcd(Δ_2,Δ'_1)^2 [21]. These relations allow exchanging the two factors in either splitting.

[p. 8] Proposition 4.5.
- Nε = -1 <=> Cl(K) ≃ Cl^+(K).
- Cl(K) ≃ Cl^+(K) <=> strict and usual Hilbert class fields coincide.
- Thus Nε = -1 <=> strict Hilbert class field totally real.

[p. 8] Theorem 4.6.
- K/k unramified C_4 => K/Q normal, Gal(K/Q) ≃ D_4.
- Normal quartic subextension F/Q = Q(sqrt(Δ_1),sqrt(Δ_2)).
- gcd(Δ_1,Δ_2) = 1 and d = Δ_1 Δ_2 is C_4-factorization <= examination of decomposition and inertia groups of ramifying primes [omitted: examination not reproduced, p. 8].
- Conversely d = Δ_1 Δ_2 a C_4-factorization => X^2 - Δ_1Y^2 = Δ_2Z^2 has nontrivial solution (x,y,z).
- μ = x+y sqrt(Δ_1) => K = k(sqrt(Δ_1),sqrt(μ)) a C_4-extension unramified outside 2,infinity.
- Suitable choice of signs of x,y,z => unramified outside infinity [omitted: sign choice details not supplied, p. 8].

[p. 8-9] Proposition 4.7.
- Reality question for the extension just constructed (source refers to "Theorem 13.1.") interesting only if Δ_1,Δ_2 positive.
- If q | Δ_1, q prime ≡ 3 (mod 4), α = x+y sqrt(Δ_1) has positive norm => either α >> 0 or -qα >> 0.
- Either k(sqrt(α)) or k(sqrt(-qα)) then gives desired real cyclic quartic extension, as stated.
- Hence restrict to d not divisible by prime q ≡ 3 (mod 4), i.e. d sum of two squares. Scholz's two residue-symbol assertions follow as cited [22]; no proof reproduced. [note: the printed field expressions in the twisting step omit sqrt(Δ_1) used in Theorem 4.6.]

[p. 9] Theorem 4.8.
- Case (Δ_1|Δ_2) = +1: existence of cyclic quartic subfield K <= Theorem 4.6.
- Reality in i), ii), iii) <= Proposition 4.7.
- Unit residue identities, exact class-number congruences and norms of ε are attributed to Scholz [22]; their proofs are not supplied.

[p. 9] Corollary 4.9.
- Class-number divisibilities from Theorem 4.8; source gives the three splitting equivalences and field definitions without further proof. The first and third field labels are preserved as printed.
- Primes splitting in a normal extension have Dirichlet densities => existence of governing fields for 8 | h^+(k) implies infinitely many such fields.

[p. 10] Proposition 4.10. Stated as a typical governing-field result; proof not supplied.

[p. 10-11] Lemma 5.1.
- γ(Δ_1,Δ_2) Eulerian <=> for each d_i | Δ_1 an even number of d_j | Δ_2 have (d_j|p_i) = -1 (and the corresponding condition on the other part).
- This parity <=> (Δ_2|p_i) = +1 <= multiplicativity. Thus C_4-decomposition. [note: printed proof only spells out one part.]

[p. 11] Proposition 5.2.
- EVDs correspond to C_4-decompositions <= Lemma 5.1.
- Count from the number of independent decompositions (Proposition 4.1); source says the number of C_4-decompositions equals the 4-rank e_2 and concludes 2^(e_2). [note: preserve the inconsistent notation and count as in Results.]

[p. 11] Proposition 5.3.
- (x,y) solves X^2 - dY^2 = 1 with minimal y > 0.
- x odd => x+1 = 2fr^2, x+1 = 2gs^2, fg = d, 1 = fr^2 - gs^2. [note: both left sides are x+1 in source.]
- g = 1 => Nε = -1; f = 1 contradicts minimality of y.
- f,g > 1: d = p_1...p_n; A = {d_i: d_i | f}, B = {d_i: d_i | g}; A ∪ B = V = {d_1,...,d_n}, A ∩ B = ∅.
- Oddness of γ(d) => may assume d_i ∈ A adjacent to an odd number of d_j ∈ B.
- (g|p_i) = -1 => 1 = fr^2 - gs^2 cannot be solved in integers.
- Hence g = 1, Nε = -1. [note: proof switches from prime discriminants to primes when writing d = p_1...p_n.]

[p. 11-12] Proposition 5.4.
- Lagarias [25] interprets the congruence of Pumplün [12] as the spanning-tree congruence in Results; no derivation reproduced.
- Consequence stated: Cl_2^+ elementary abelian iff γ(d) odd, implicit in [11].

[p. 12] Proposition 5.5.
- Kingan [26] deduces the even and odd cases and the image condition from Rédei's results. No derivation reproduced.

## Computations

[p. 1-13] No computational experiment, search bounds, implementation or running time reported. Explicit families and continued fractions (pp. 1-2), rank criteria (pp. 7-12), the two discriminant examples (p. 11) and numerical values of the density constants (p. 12) are given in Results. [omitted: evaluations/individual Pell solutions for examples not supplied, p. 11]

## Remarks

[p. 1] Series aims at a theory of Pell conics parallel to elliptic curves: 2-descent, Selmer and Tate-Shafarevich groups, analogue of Birch–Swinnerton-Dyer conjecture. This article is historical preparation; second 2-descent in [33]; modern first 2-descent and Selmer/Tate-Shafarevich groups in [15].

[p. 6] Further proofs equivalent to Theorem 3.3 are cited (continued fractions [31], Nagell, Kaplan, Mitkin, Trotter for negative norm, Pall [32]); no proofs reproduced.

[p. 9-10] At the date of the paper governing fields for 8 | h(k) or 16 | h^+(k) are unknown and conjectured not to exist. Nevertheless primes Δ_1 = p with 8 | h(k) (or 16 | h(k), etc.) appear to have the Dirichlet density predicted by such fields. Governing fields introduced in [23]. For non-squarefree values the source points to Perott, Rédei, Jensen, Bülow; class-field-theoretic and binary-quadratic-form variants are cited, not developed.

[p. 12] The Rédei-Reichardt theory has function-field analogues over finite fields (Ji: decompositions of the second kind and Trotter's results). The density question (Nagell and Rédei): does the limit
(2) lim_(x->inf) #{Δ ∈ D(-1): Δ <= x}/#{Δ ∈ D: Δ <= x}
exist, and what is it? The paper records the lower bound and heuristic prediction in Results.

[p. 13] Analogous question for Legendre's other equations: density of d ≡ 1 (mod 8) with 2x^2 - dy^2 = 1 solvable, among d ≡ 1 (mod 8) whose prime factors are ≡ ±1 (mod 8). Graph methods also compute sizes of 2-Selmer groups of elliptic curves with a rational point of order 2, including Y^2 = X^3 - d^2 X [34].

[p. 13-18] Remaining pages are references (and author contact information), excluded by protocol.

## Cites

[p. 1-18] References used for statements, arguments or proposed extensions (not the full bibliography).
- [1] Henry 1879 (Mab1879), Dickson 1920, vol. II p. 353: Malebranche's explicit-family claim.
- [2] Euler 1765 p. 99, 1773: explicitly solvable Pell families and continued fractions.
- [3] Perron 1913: polynomial continued fractions, periods <= 6.
- [4] Bernstein 1976 I, II: arbitrarily long periods.
- [5] Nathanson 1976: polynomial Pell solvability classification.
- [6] Legendre 1830, §VII, p. 55: auxiliary equations, prime cases, existence and attempted uniqueness.
- [7] Dirichlet 1834, §1: exposition, exclusion, quadratic/quartic residue criteria, uniqueness proof.
- [8] Richaud 1864: Proposition 2.4.
- [9] Richaud 1865a, 1865b, 1866: Proposition 2.5.
- [10] Tano 1889: Proposition 2.6, generalizations of Dirichlet.
- [11] Trotter 1969: Proposition 2.7, special case of Theorem 3.3, graph criterion.
- [12] Pumplün 1968: congruence in Proposition 5.4, motivation of Trotter.
- [13] Newman 1977: weaker form of Proposition 2.6.
- [14] Dickson 1930, §25: group structure on Legendre equations.
- [15] Lemmermeyer 2003b: modern first 2-descent and associated groups.
- [16] Rédei 1932, 1935a, 1953; Rédei-Reichardt 1933: 4-rank, negative Pell criteria, C_4-extensions.
- [17] Damey-Payan 1970: reflection inequality, Proposition 4.2.
- [18] Bouvier 1971a,b: biquadratic 4- and 8-rank bounds.
- [19] Oriat 1976, 1977a,b: Proposition 4.3.
- [20] Iyanaga 1935: Proposition 4.4.
- [21] Rédei 1937: product of splittings.
- [22] Scholz 1934: unramified quartic extensions, reality and two-prime criteria.
- [23] Cohn-Lagarias 1981, 1983; Cohn 1985; Morton 1982a,b, 1983, 1990a,b; Stevenhagen 1988, 1989, 1993b: governing fields (the source gives no specific attribution for Proposition 4.10).
- [24] Despujols 1945: norm from ambiguous ideal classes.
- [25] Lagarias 1980b: graph formulation and spanning-tree congruence.
- [26] Kingan 1995: tournaments and 4-ranks; see also Sueyoshi 2001.
- [27] Rédei 1935b,c: negative Pell density lower bound; Nagell 1933: density question.
- [28] Cremona-Odoni 1989: graph and density results.
- [29] Stevenhagen 1993c: heuristic density.
- [30] Lemmermeyer 2000: quartic residue symbols.
- [31] Petr 1926, 1927; Halter-Koch 1987: continued-fraction proofs of uniqueness.
- [32] Pall 1969: uniqueness from Gauss's Disquisitiones.
- [33] Lemmermeyer 2003a: historical second 2-descent.
- [34] Heath-Brown 1993; Feng 1996; Li-Tian 2000; Zhao 1997, 2001: graph methods and elliptic-curve Selmer groups.
