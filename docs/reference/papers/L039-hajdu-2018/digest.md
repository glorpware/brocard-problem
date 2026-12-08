L039 | pp 1-25 of 25 | done

# On asymptotic density properties of the sequence (n!)_(n=0)^inf

## Results

[p. 1] For n > 1, n! != x^2 for nonnegative integers n,x (Bertrand's postulate). The following problems generalize the question of simultaneous even prime valuations of n! [10].

[p. 2] Problem 1. Let p_1,...,p_t be distinct primes, m_1,...,m_t integers > 1, r_1,...,r_t given integers. Set
A = A(p_1,...,p_t; m_1,...,m_t; r_1,...,r_t) = {n : ν_(p_i)(n!) ≡ r_i (mod m_i), i=1,...,t}.
For every choice of parameters, is A nonempty (or infinite)? Does A have a density? Is A relatively dense (consecutive gaps bounded by an absolute constant c)?
- Density 1/(m_1 ... m_t) for p_i not dividing m_i (all i) <= [18]; without this restriction <= [2].
- Relative density: first t primes, common modulus m_i and all r_i=0 <= [1]; m_i=2, all r_i in {0,1} <= [6]. [7] proved in the latter setting either A empty or A infinite and relatively dense. [20] proved for m_i=2, t=1 density 1/2, t=2 infinitude.

[p. 3] Problem 2. Let integers m>1 and r with gcd(m,r)=1 and M=prod_(p|m) p. Set B=B(m;r)={n : (n!)^(M) ≡ r (mod m)}. For every choice of m,r, is B nonempty (or infinite)? Does B have a density? Is B relatively dense?

Problem 3. Let p_1,...,p_t be distinct primes, m_i,r_i integers with m_i>=2 (i=1,...,t), m>1 and r integers, gcd(m,r)=1, M=prod_(p|m) p. Set
C=C(p_1,...,p_t; m_1,...,m_t; r_1,...,r_t; m; r)={n : ν_(p_i)(n!) ≡ r_i (mod m_i) (i=1,...,t) and (n!)^(M) ≡ r (mod m)}.
For every choice of parameters, is C nonempty (or infinite)? Does C have a density? Is C relatively dense?
Conjecture (unnumbered): all questions in Problems 1–3 have affirmative answers; densities of B,C are respectively 1/φ(m), 1/(m_1 ... m_t φ(m)), i.e. the conditions defining A and B are independent.

[p. 4] n! = x^2+y^2 has no nonnegative integer solutions for n>6; 6! = 720 = 12^2+24^2 <= [11], existence for n>=7 of a prime p=4k+3 between n/2 and n [4,9]. By Lagrange, n! = x^2+y^2+z^2+w^2 solvable for all n in nonnegative integers.
(1) n! = x^2+y^2+z^2 (n,x,y,z nonnegative integers).
- Gauss: a integer is not a sum of three squares iff it equals 2^(2a)(8b+7), a,b nonnegative integers.
- Obstruction to (1): Problem 3 with t=1,p_1=2,r_1=0,m=8,r=7 [note: m_1=2 implicit in paper]. Density of n satisfying (1) is 7/8; number up to N is (7/8)N+O(N^(2/3)) <= [8].
- Among positive integers (not factorials), density with even valuation at 2 is 2/3, density with odd part 7 mod 8 is 1/4; density not representable by three squares is 1/6 [16]. See [22] for Schnirelmann density.

[p. 5] For fixed prime p and positive integers a,b, the paper solves the density and relative density questions of Problem 3 when t=1,p_1=p,m_1=p^a,m=p^b. All pairs (α,β) in I are admissible (notation below).

Theorem 2.1. For all (α,β) in I, H^(α,β) has density 1/((p-1)p^(a+b-1)).

Theorem 2.2. For all (α,β) in I, H^(α,β) is relatively dense. If H_1^(α,β)<H_2^(α,β)<... are its elements, then for all i>=1,
H_(i+1)^(α,β)-H_i^(α,β) <= 2p^(max(a,b)+b(p-1)p^(a+2b-2)-b+1).

[p. 6] Corollary 2.1. For any α in I_1 and β in I_2, {n : ν_p(n!) ≡ α (mod p^a)} and {n : (n!)^(p) ≡ β (mod p^b)} are relatively dense with densities 1/p^a and 1/((p-1)p^(b-1)), respectively. [note: the following sentence in the paper says the first density is 1/p^α by [2], inconsistent with the corollary.]

Theorem 2.3. Let p=2,a=1,b=3 and (α,β) in I. For all x>0,
|H^(α,β) ∩ [0,x)| = (1/8)x+O(x^(1/2) log^2 x).
Improves O(x^(2/3)) in [8], which considered only (α,β)=(0,7); hence improves the error term for (1) to O(N^(1/2) log^2 N).

Theorem 2.4. Let p=2,a=1,b=3 and (α,β) in I. H^(α,β) is relatively dense; if H_1^(α,β)<H_2^(α,β)<H_3^(α,β)<... are its elements, then H_(i+1)^(α,β)-H_i^(α,β)<=42 for all i>=1. The bound 42 is sharp for all (α,β) in I.

Remark 1. For p=2,a=1,b<=3, Corollary 2.1 also follows from Theorems 2.3 and 2.4.

## Notation

[p. 2] ν_q(k): exponent of prime q in positive integer k. [p. 3] k^(M)=k/prod_(p|M) p^ν_p(k), the M-free part; φ Euler's totient. [p. 5] p prime, a,b positive integers, fixed henceforth; I_1={0,1,...,p^a-1}; I_2={i : 1<=i<=p^b, p not dividing i}; I=I_1 × I_2; |I|=(p-1)p^(a+b-1). Arbitrary integers α and β (p not dividing β) denote their representatives in I_1 and I_2 modulo p^a and p^b respectively. H^(α,β)={n : ν_p(n!) ≡ α (mod p^a), (n!)^(p) ≡ β (mod p^b)}. Conventions ν_p(0)=0, 0^(p)=1, 0!=1. In congruences, quotients by units denote modular inverses. [p. 11] For (α,β) in I and x>y>=0, H^(α,β)(y,x)=H^(α,β) ∩ [y,x), h^(α,β)(y,x)=|H^(α,β)(y,x)|/(x-y); for y=0 abbreviate H^(α,β)(x), h^(α,β)(x). [note: pp. 12–16 use h as a count, not the normalized density defined on pp. 11 and 18; retained below.]

## Proofs

### Corollary 2.1 and Remark 1
[p. 6]
- Marginal sets are unions of |I_2| or |I_1| classes H^(α,β), respectively <= definitions.
- Densities add and a union containing a relatively dense set is relatively dense <= Theorems 2.1, 2.2.
- For p=2,a=1,b<=3, collect the classes modulo 8 projecting to β mod 2^b <= Theorems 2.3, 2.4.

### Lemma 3.1.
[p. 6] Let a be a positive integer. For any positive integers t,k with 0<=t<p and k>=a,
(3.1.a) ν_p((tp^k+i)!) ≡ ν_p(i!)+t/(1-p) (mod p^a) (0<=i<p^k), with 0!=1.
[note: t is called positive but range includes 0.]
- ν_p((tp^k+i)!)=ν_p((tp^k)! prod_(j=1..i)(tp^k+j)) ≡ ν_p((tp^k)!)+ν_p(i!) (mod p^a) <= 0<j<p^k.
- ν_p((tp^k)!)=t(1+p+...+p^(k-1))=t(p^k-1)/(p-1) <= Legendre formula, 0<=t<p.
- (3.1.a) <= k>=a.

### Lemma 3.2.
[p. 7] Let b>=1, and b>=3 if p=2. For any k>=b-1 and any positive integer t,
((tp^k)!)^(p) ≡ ((t2^(b-1))!)^(2) (mod 2^b) if p=2; ≡ (-1)^(t(k-b+1)) ((tp^(b-1))!)^(p) (mod p^b) otherwise; equivalently
(3.2.a) ((tp^k)!)^(p) ≡ (-1)^(t(k-b+1)p) ((tp^(b-1))!)^(p) (mod p^b) for all p>=2.
- Base k=b-1: identity.
- ((tp^(k+1))!)^(p)=((tp^k)!)^(p) prod_(1<=i<=tp^(k+1), p not dividing i) i <= strip p from each multiple of p.
- By induction it suffices to show:
(2) prod_(1<=i<=tp^(k+1), p not dividing i) i ≡ 1 (mod 2^b) if p=2; ≡ (-1)^t (mod p^b) otherwise.
[p. 8]
- Product on LHS ≡ (prod_(1<=i<=p^(k+1), p not dividing i) i)^t (mod p^(k+1)) <= t complete residue blocks.
- k+1>=b>=3 for p=2; k+1>=b>=1 otherwise. Paper: u^2 ≡ 1 (mod p^b) iff u ≡ ±1,2^k±1 (mod 2^(k+1)) for p=2, u ≡ ±1 (mod p^(k+1)) otherwise. [note: left modulus p^b is inconsistent with the right modulus p^(k+1) for k+1>b.]
- prod_(1<=i<=p^(k+1), p not dividing i) i ≡ 1 (mod 2^(k+1)) if p=2; ≡ -1 (mod p^(k+1)) otherwise <= pair inverse elements and multiply self-inverse ones.
- (2) <= k+1>=b; induction proves lemma.

### Lemma 3.3.
[p. 8] Let b>=1,k>=b-1; if p=2,b=2 assume k>=b. For every t>=1 with p not dividing t, there exist uniquely determined γ_t(j) in I_2 (1<=j<=p^(b-1)) such that for all i,j with (j-1)p^(k-b+1)<=i<jp^(k-b+1), 1<=j<=p^(b-1),
(3.3.a) ((tp^k+i)!)^(p) ≡ γ_t(j)(i!)^(p) (mod p^b).
i) If p=2, γ_t(j) (j=1,...,2^(b-1)) form a permutation of I_2 for any odd t.
ii) If p>=3, γ_(p-1)(p^(b-1))=-1, and γ_t(j) (1<=t<=p-1, 1<=j<=p^(b-1)) generate the multiplicative group Z*_(p^b) of invertible elements of Z_(p^b) (equality to -1 means its residue representative).
- p=2,b=1 trivial; p=2,b=2 by easy induction (γ_1(1)=3, γ_1(2)=1). [note: the induction for b=2 is asserted, not detailed.] Hence if p=2 assume b>=3.
- s^(p) ≡ (s-tp^k)^(p) (mod p^b) for tp^k<=s<(t+1)p^k and ν_p(s)<=k-b <= divide by p^ν_p(s).
- Define δ_t(j)=(tp^k+(j-1)p^(k-b+1))^(p)/((j-1)p^(k-b+1))^(p), 1<=j<=p^(b-1), with 0^(p)=1.
[p. 9]
- δ_t(0)=(-1)^(t(k-b+1)p)((tp^(b-1))!)^(p)t^(-1) ≡ ((tp^k-1)!)^(p) ≡ ((tp^k)!)^(p)t^(-1) (mod p^b) <= Lemma 3.2.
(3) ((tp^k+i)!)^(p) ≡ (i!)^(p)δ_t(0) prod_(ℓ=1..j) δ_t(ℓ) (mod p^b), (j-1)p^(k-b+1)<=i<jp^(k-b+1), 1<=j<=p^(b-1).
- (3) <= only multiples of p^(k-b+1) change the unit ratio.
(4) γ_t(j) ≡ δ_t(0) prod_(ℓ=1..j) δ_t(ℓ) (mod p^b), 1<=j<=p^(b-1).
- (4) and invertibility give (3.3.a), uniqueness.
- Case p=2: distinctness of γ_t(j) equivalent to prod_(ℓ=ℓ_1..ℓ_2) δ_t(ℓ) != 1 (mod 2^b) for 1<ℓ_1<=ℓ_2<=2^(b-1) <= (4).
- Let u_(j-1) ≡ (((j-1)^(2))^(-1)) (mod 2^b) for j>1. Then δ_t(j) ≡ 1+t2^(b-1-ν_2(j-1))u_(j-1) (mod 2^b); δ_t(j) not congruent to 1, so assume ℓ_1<ℓ_2.
- Suppose prod_(ℓ=ℓ_1..ℓ_2) (1+t2^(b-1-ν_2(ℓ-1))u_(ℓ-1)) ≡ 1 (mod 2^b) for 1<ℓ_1<ℓ_2<=2^(b-1).
- Split product into factors with 2|(ℓ-1) and 2 not dividing (ℓ-1); latter product ≡1 (mod 2^(b-1)).
- With ℓ'-1=(ℓ-1)/2 in former product:
prod_(ℓ'=ceil((ℓ_1+1)/2)..floor((ℓ_2+1)/2)) (1+t2^(b-2-ν_2(ℓ'-1))u_(ℓ'-1)) ≡ 1 (mod 2^(b-1)).
[p. 10]
- ν_2(ℓ-1)=ν_2((ℓ-1)/2)+1, ((ℓ-1)/2)^(2)=(ℓ-1)^(2), hence u_(ℓ'-1)≡u_(ℓ-1) (mod 2^b), also inverse mod 2^(b-1).
- 1<ceil((ℓ_1+1)/2)<=floor((ℓ_2+1)/2)<=2^(b-2) <= ℓ_1<ℓ_2 and original bounds.
- Contradiction by induction on b; partial products prod_(ℓ=1..j) δ_t(ℓ) pairwise distinct mod 2^b => i).
- Case p>=3: (-1)^(k-b+1)((p^(b-1))!)^(p)γ_(p-1)(p^(b-1)) ≡ ((p^k)!)^(p)γ_(p-1)(p^(b-1)) ≡ ((p^(k+1))!)^(p) ≡ (-1)^(k-b+2)((p^(b-1))!)^(p) (mod p^b) <= Lemma 3.2, (3), (4) (last index in block).
- γ_(p-1)(p^(b-1)) ≡ -1 (mod p^b).
- Let G subgroup of Z*_(p^b) generated by ±δ_t(0)δ_t(1), 1<=t<=p-1. Enough to find generator in G <= γ_(p-1)(p^(b-1))=-1 and γ_t(1)=δ_t(0)δ_t(1).
- δ_t(1)≡t (mod p^b) => ±δ_t(0)δ_t(1)≡±((tp^(b-1))!)^(p) (mod p^b).
- b=1: t! in G for t=1,...,p-1 => all units from ratios, G=Z*_p.
- b>=2: generator mod p^2 is generator mod p^b. By Lemma 3.2, ((tp^(b-1))!)^(p) ≡ ±((tp)!)^(p) (mod p^2), so suffice b=2.
- ((tp)!)^(p)/(((t-1)p)!)^(p)=t prod_(i=1..p-1)((t-1)p+i) in G for t=1,...,p-1.
- If g_1,g_2 generators mod p, g_1≡g_2 (mod p) but not mod p^2, then one generates mod p^2 <= primitive root lifting.
[p. 11]
- Choose generator g mod p, 1<g<p. Wilson: -g prod_(i=1..p-1)((g-1)p+i) ≡ (p-g) prod_(i=1..p-1)((p-g-1)p+i) ≡ g (mod p).
- If these two products with prefactors were congruent mod p^2, expansion would give -g(g-1) sum_(j=1..p-1) ((p-1)!/j) ≡ (p-1)!+g(g+1) sum_(j=1..p-1) ((p-1)!/j) (mod p).
- Impossible <= sum_(j=1..p-1) 1/j ≡ sum_(j=1..p-1) j ≡ p(p-1)/2 ≡ 0 (mod p).
- One of the two elements -g prod_(i=1..p-1)((g-1)p+i), (p-g) prod_(i=1..p-1)((p-g-1)p+i) of G generates mod p^2 => ii).

### Remark 2.
[p. 11] For any k>=max(a,b), (ν_p(i!), (i!)^(p))=(α,β) iff (ν_p((tp^k+i)!), ((tp^k+i)!)^(p))=(α+t/(1-p), γ_t(j)β), for 0<=t<=p-1, 1<=j<=p^(b-1), (j-1)p^(k-b+1)<=i<jp^(k-b+1) <= Lemmas 3.1, 3.3. Here equality denotes the pair of residue classes. [note: γ_0 not defined in Lemma 3.3; p. 19 explicitly takes γ_0(j)=1.]

### Theorem 2.3.
[p. 11] Proof starts with x=(2^k)! as printed [note: subsequent argument uses x=2^k]. h,H as in Notation.
[p. 12]
- v_k=(h^(0,1)(2^(k+1)),h^(0,3)(2^(k+1)),h^(0,5)(2^(k+1)),h^(0,7)(2^(k+1)),h^(1,1)(2^(k+1)),h^(1,3)(2^(k+1)),h^(1,5)(2^(k+1)),h^(1,7)(2^(k+1)))^T, k>=0.
- v_0=(2,0,0,0,0,0,0,0)^T; v_1=(2,0,0,0,1,1,0,0)^T; v_2=(2,1,1,0,1,2,0,1)^T; v_3=(2,2,2,2,1,5,1,1)^T <= Table 1 (Computations).
- [note: these are counts despite definition of h as normalized; all additive identities and recurrences on pp. 13–16 likewise use counts.]
[p. 13]
- For k>=4, h^(0,1)(2^(k+1))=h^(0,1)(2^k)+h^(0,1)(2^k,2^(k+1)).
- Cut (2^k,2^(k+1)) into four intervals at 2^k+2^(k-2), 2^k+2^(k-1), 2^k+2^(k-1)+2^(k-2).
- (γ_1(1),γ_1(2),γ_1(3),γ_1(4))=(3,7,5,1) <= Lemma 3.3 with p=2,b=3.
- h^(0,1)(2^(k+1))=h^(0,1)(2^k)+h^(1,3)(2^(k-2))+h^(1,7)(2^(k-2),2^(k-1))+h^(1,5)(2^(k-1),2^(k-1)+2^(k-2))+h^(1,1)(2^(k-1)+2^(k-2),2^k) <= Remark 2.
- h^(1,5)(2^(k-1),2^(k-1)+2^(k-2))=h^(0,7)(2^(k-3))+h^(0,3)(2^(k-3),2^(k-2)); h^(1,1)(2^(k-1),2^(k-1)+2^(k-2))=h^(0,3)(2^(k-3))+h^(0,7)(2^(k-3),2^(k-2)) <= Remark 2.
- Replace interval counts by differences of prefix counts and rearrange:
(2.3.a) h^(0,1)(2^(k+1))=h^(0,1)(2^k)+h^(1,1)(2^k)-h^(1,1)(2^(k-1))+h^(1,7)(2^(k-1))+h^(0,3)(2^(k-2))-h^(0,7)(2^(k-2))+h^(1,3)(2^(k-2))-h^(1,7)(2^(k-2))-2h^(0,3)(2^(k-3))+2h^(0,7)(2^(k-3)).
- Other coordinates similarly => recurrence:
(2.3.b) v_k=G_1 v_(k-1)+G_2 v_(k-2)+G_3 v_(k-3)+G_4 v_(k-4) (k>=4).
[p. 14] Matrices (rows separated by semicolons):
G_1=[1,0,0,0,1,0,0,0; 0,1,0,0,0,1,0,0; 0,0,1,0,0,0,1,0; 0,0,0,1,0,0,0,1; 1,0,0,0,1,0,0,0; 0,1,0,0,0,1,0,0; 0,0,1,0,0,0,1,0; 0,0,0,1,0,0,0,1].
G_2=[0,0,0,0,-1,0,0,1; 0,0,0,0,0,-1,1,0; 0,0,0,0,0,1,-1,0; 0,0,0,0,1,0,0,-1; -1,0,0,1,0,0,0,0; 0,-1,1,0,0,0,0,0; 0,1,-1,0,0,0,0,0; 1,0,0,-1,0,0,0,0].
G_3=[0,1,0,-1,0,1,0,-1; 1,0,-1,0,1,0,-1,0; 0,-1,0,1,0,-1,0,1; -1,0,1,0,-1,0,1,0; 0,1,0,-1,0,1,0,-1; 1,0,-1,0,1,0,-1,0; 0,-1,0,1,0,-1,0,1; -1,0,1,0,-1,0,1,0].
G_4=[0,-2,0,2,0,0,0,0; -2,0,2,0,0,0,0,0; 0,2,0,-2,0,0,0,0; 2,0,-2,0,0,0,0,0; 0,0,0,0,0,-2,0,2; 0,0,0,0,-2,0,2,0; 0,0,0,0,0,2,0,-2; 0,0,0,0,2,0,-2,0].
- [5]: vector recurrence gives coordinatewise recurrences with common generating polynomial g(x)=charpoly(G), G=[O,O,O,G_4; E,O,O,G_3; O,E,O,G_2; O,O,E,G_1], O=8×8 zero, E=8×8 identity.
(2.3.c) g(x)=x^11 (x-2)(x^2+2)(x^4-2x^2+4)(x^4-2x^3+2x^2-4x+4)(x^2-2x+2)^2 (x^2-2)^3.
[p. 15]
- By [12], each coordinate of v_k has form
(2.3.d) c_1 2^k+c_2(i sqrt(2))^k+c_3(-i sqrt(2))^k+sum_(i=0..3)c_(4+i) α_i^k+sum_(i=0..3)c_(8+i) β_i^k+(c_12 k+c_13)(1+i)^k+(c_14 k+c_15)(1-i)^k+(c_16 k^2+c_17 k+c_18)(sqrt(2))^k+(c_19 k^2+c_20 k+c_21)(-sqrt(2))^k,
c_1,...,c_21 complex, coordinate-dependent; α_1,...,α_4 and β_1,...,β_4 distinct roots of x^4-2x^2+4 and x^4-2x^3+2x^2-4x+4, respectively, all of absolute value sqrt(2).
- [note: sums indexed 0..3 but roots indexed 1..4; the factor x^11 in (2.3.c) can contribute initial transients, not addressed in printed (2.3.d).]
- Compute v_k for k=0,...,20 via (2.3.b); solve linear system for c_1,...,c_21 for each coordinate with Magma [3]; c_1=1/8 in all cases. [note: given v_k indexes counts up to 2^(k+1), this leading coefficient is inconsistent with the definition and total of its coordinates; no correction made.]
(5) h^(α,β)(2^k)=2^k/8+O(k^2(sqrt(2))^k) for every (α,β) in I.
- Theorem at x=2^k <= k=log_2(2^k), (sqrt(2))^k=(2^k)^(1/2).
- h^(α,β)(2^k,2^(k+1))=h^(α,β)(2^(k+1))-h^(α,β)(2^k).
(6) h^(α,β)(2^k,2^(k+1))=2^(k+1)/8-2^k/8+O((k+1)^2(sqrt(2))^(k+1))=2^k/8+O(k^2(sqrt(2))^k).
- For arbitrary positive integer N=sum_(i=1..j)2^f_i with f_1>...>f_j>=0, decompose h^(α,β)(N)=h^(α,β)(2^f_1)+h^(α,β)(2^f_1,2^f_1+2^f_2)+...+h^(α,β)(2^f_1+...+2^f_(j-1),2^f_1+...+2^f_j).
- Each later interval [2^f_1+...+2^f_ℓ,2^f_1+...+2^f_ℓ+2^f_(ℓ+1)) is of form [t2^f_ℓ,t2^f_ℓ+2^f_(ℓ+1)), t odd.
- h^(α,β)(t2^f_ℓ,t2^f_ℓ+2^f_(ℓ+1))=2^f_(ℓ+1)/8+O(f_(ℓ+1)^2(sqrt(2))^f_(ℓ+1)) <= Lemmas 3.1,3.3 and (5),(6). [note: Lemma 3.1 states t<p, while here t may be larger; small exponents also not discussed.]
[p. 16]
- h^(α,β)(N)=(2^f_1/8+...+2^f_j/8)+O(f_1^2(sqrt(2))^f_1)+...+O(f_j^2(sqrt(2))^f_j).
- h^(α,β)(N)=N/8+O(f_1^2((sqrt(2))^(f_1+1)-1)/(sqrt(2)-1))=N/8+O(f_1^2(sqrt(2))^f_1) <= geometric sum.
- h^(α,β)(N)=N/8+O(log^2 N·N^(1/2)) <= f_1<=log_2 N; theorem.

### Theorem 2.4.
[p. 16]
- Magma [3] check 0<=n<127: each of [0,32),[32,64),[64,96),[96,127) contains >=2 members of each H^(α,β); internal gaps <42.
- Magma check each of [0,14],[21,31],[32,48],[47,63],[64,78],[85,95],[96,122],[100,127] contains >=1 member of each H^(α,β).
- All consecutive-element gaps below 27 in all classes <=42 <= checks. [note: 27 printed, inconsistent with stated range; 127 is included in last closed interval although check stated n<127.]
- (127-100)+(14-0)+1, (31-21)+(48-32)+1, (63-47)+(78-64)+1, (95-85)+(122-96)+1 are all <=42 => can merge four intervals; induction using Lemmas 3.1,3.3 gives relative density and bound.
- Sharpness: first pairs of consecutive elements at distance 42 for classes (0,1),(0,3),(0,5),(0,7),(1,1),(1,3),(1,5),(1,7), respectively: (4836,4878),(39652,39694),(2788,2830),(23268,23310),(6884,6926),(740,782),(13028,13070),(19172,19214) <= computation.

### Lemma 3.4.
[p. 17] Let p be prime, u positive integer, a_1,...,a_(p^u) real. For t=1,...,u-1 put a_i^(t)=(1/p)sum_(j=1..p) a_((i-1)p+j)^(t-1) (i=1,...,p^(u-t)), with a_i^(0)=a_i (i=1,...,p^u). Suppose
(7) max_(1<=i<=p^u)|a_i|>C_1
and
(8) |a_(ℓp+j_1)^(t)-a_(ℓp+j_2)^(t)|<=C_2
for any 0<=t<=u-1, 0<=ℓ<=p^(u-t)-1 and 1<=j_1<j_2<=p, with real C_1,C_2 satisfying C_1>(u+1)(p-1)C_2/p>0.
Then a_1,...,a_(p^u) have the same sign, and min_(1<=i<=p^u)|a_i|>C_1-(u+1)(p-1)C_2/p.
[note: upper bound on ℓ in (8) as printed can index beyond the defined sequence a^(t).]
- Induction u=1: max(|a_1|,...,|a_p|)>C_1, |a_(j_1)-a_(j_2)|<=C_2 (1<=j_1<j_2<=p) => min(|a_1|,...,|a_p|)>C_1-C_2>=C_1-2(p-1)C_2/p>0, same sign.
- Assume lemma for u>=1; take a_1,...,a_(p^(u+1)) satisfying (7),(8) with u+1, in particular C_1>(u+2)(p-1)C_2/p>0.
- Put b_i=(1/p)sum_(j=1..p)a_((i-1)p+j), i=1,...,p^u.
- |b_(ℓp+j_1)-b_(ℓp+j_2)|<=C_2 for 0<=ℓ<=p^(u-1)-1, 1<=j_1<j_2<=p <= (7),(8).
- max_(1<=i<=p^u)|b_i|>(C_1+(p-1)(C_1-C_2))/p=C_1-(p-1)C_2/p <= block containing maximal |a_i|.
- Apply induction with C_1 replaced by C_1-(p-1)C_2/p => min_(1<=i<=p^u)|b_i|>C_1-(u+1)(p-1)C_2/p, all b_i same sign.
[p. 18]
- WLOG |a_1| minimal. C_1-(u+1)(p-1)C_2/p<|b_1|=(a_1+...+a_p)/p. [note: modulus omitted from RHS in paper; sign reversal would allow positive case.]
- min_(1<=i<=p^(u+1))|a_i|=|a_1|>=C_1-(u+2)(p-1)C_2/p <= (8). All a_i same sign. [note: final printed inequality is >= whereas statement is strict >.]

### Theorem 2.1.
[p. 18]
- h,H as defined in Notation (now h normalized). Need lim_(x->inf) h^(α,β)(x)=1/((p-1)p^(a+b-1)) for all (α,β).
- First prove:
(9) lim_(k->inf) h^(α,β)((j-1)p^(k-b+1),jp^(k-b+1))=1/((p-1)p^(a+b-1)) for all (α,β) in I, 1<=j<=p^(b-1).
- In particular lim_(k->inf) h^(α,β)(p^k)=1/((p-1)p^(a+b-1)) <= (9).
- For k>=max(a,b), 1<=j<=p^(b-1) set A_j^(k)=[(j-1)p^(k-b+1),jp^(k-b+1)); B_(t,j)^(k)=[tp^k+(j-1)p^(k-b+1),tp^k+jp^(k-b+1)) for 1<=t<=p-1.
(2.1.a) A_j^(k+1)=union_(i=(j-1)p..(j-1)p+p) A_i^(k) (j=1,...,p^(b-2)).
[p. 19]
(2.1.b) A_(tp^(b-2)+j)^(k+1)=union_(i=(j-1)p..(j-1)p+p) B_(t,i)^(k) (t=1,...,p-1,j=1,...,p^(b-2)).
[note: both unions start at (j-1)p rather than (j-1)p+1, including undefined index 0; b=1 makes p^(b-2) nonintegral. No separate b=1 argument is given here.]
- Set x_j^(k)(α,β)=h^(α,β)((j-1)p^(k-b+1),jp^(k-b+1))-1/((p-1)p^(a+b-1)); D(k)=sum_((α,β) in I) sum_(j=1..p^(b-1)) (x_j^(k)(α,β))^2.
(2.1.c) D(k+1)=sum_(t=0..p-1) sum_((α,β) in I) sum_(j=0..p^(b-2)-1) ((1/p)sum_(i=1..p)x_(jp+i)^(k)(α_(jp+i)^(t),β_(jp+i)^(t)))^2.
- Here α_(jp+i)^(t)+t/(1-p)≡α (mod p^a), γ_t(j)β_(jp+i)^(t)≡β (mod p^b); γ_0(j)=1, γ_t from Lemma 3.3. [note: printed γ_t(j) index differs from jp+i and can be 0.]
- ℓ in A_j^(k) iff tp^k+ℓ in B_(t,j)^(k); membership in H^(α_(jp+i)^(t),β_(jp+i)^(t))((j-1)p^(k-b+1),jp^(k-b+1)) iff translated membership in H^(α,β)(tp^k+(j-1)p^(k-b+1),tp^k+jp^(k-b+1)) (j=1,...,p^(b-1)) <= Lemmas 3.1,3.3.
- Pairs (α_(jp+i)^(t),β_(jp+i)^(t)) yield permutations of I for all i,j,t. Paper deduces:
(10) D(k)-D(k+1)=sum_((α,β) in I) sum_(j=0..p^(b-2)-1) sum_(1<=i_1<i_2<=p) ((x_(jp+i_1)^(k)(α,β)-x_(jp+i_2)^(k)(α,β))/p)^2.
[note: (10) is printed as equality but RHS only includes same-class differences, not the t-dependent permutations appearing in (2.1.c); the equality as written is not justified by the preceding calculation.]
- D(k) nonincreasing, D(k)>=0 => limit σ>=0. If σ=0 then (9). Suppose σ>0.
- m_k=max_((α,β) in I,1<=j<=p^(b-1)) |x_j^(k)(α,β)|>sqrt(σ)/p^(a+b) (k>=max(a,b)) <= definition of D.
- Choose k>=max(a,b) with D(k)<σ+µ, µ very small relative to σ, to be fixed.
[p. 20]
- Fix j_0,(α_0,β_0) with m_k=|x_(j_0)^(k)(α_0,β_0)|; assume x_(j_0)^(k)(α_0,β_0)>0 (negative analogous).
- D(k+i)-D(k+i+1)<µ for all i>=0 <= (10), limit σ.
- For µ sufficiently small in terms of σ, repeated Lemma 3.4 yields x_j^(k)(α_0,β_0)>c_1(σ) for all 1<=j<=p^(b-1). Here and below c_ℓ(σ)>0 explicitly computable, depends only on σ and fixed a,b,p. [note: constants not evaluated; paper invokes Lemma 3.4 inductively without giving the full hierarchy of inequalities.]
- Case p=2: for some β' in I_2 and some j, 1<=j<=2^(b-1), x_j^(k+1)(α_0-1,β')>c_2(σ), then x_j^(k+1)(α_0-1,β')>c_3(σ) for all j <= Lemmas 3.1,3.3, recursive x relation, same small-µ argument.
- Repeat => for all α* in I_1 some β* in I_2 has x_j^(k+2^a)(α*,β*)>c_4(σ) for all 1<=j<=2^(b-1).
- Arbitrary (α_hat,β_hat) in I: choose β* with x_j^(k+2^a)(α_hat+1,β*)>c_4(σ) for all j. Choose j with γ_1(j)β*≡β_hat (mod 2^b) <= permutation in Lemma 3.3.
- x_j^(k+2^a+1)(α_hat,β_hat)>c_5(σ) for that j; then x_j^(k+2^a+1)(α_hat,β_hat)>c_6(σ) for all j <= same argument.
- Case p odd: from x_j^(k)(α_0,β_0)>c_1(σ) for all j, let β* in I_2 arbitrary. Choose ℓ depending only on p,b and γ_(t_1)(j_1),...,γ_(t_ℓ)(j_ℓ) in I_2 with γ_(t_1)(j_1)...γ_(t_ℓ)(j_ℓ)β_0≡β* (mod p^b) <= Lemma 3.3.
- Some α* in I_1 has x_j^(k+s)(α*,β*)>c_7(σ) for all j, some s>=0 depending only on p,b <= repeated switching and small-µ argument.
- t=p-1,j=p^b-1 gives x_j^(k+s+1)(α*-1,-β*)>c_8(σ) for all j <= Lemmas 3.1,3.3. [note: printed j=p^b-1 exceeds Lemma 3.3 range 1<=j<=p^(b-1) in general.]
- Repeat 2p^a times; p^a odd => x_j^(k+s+2p^a)(α,β*)>c_9(σ) for all α in I_1, all 1<=j<=p^(b-1).
- β* arbitrary => x_j^(k+s')(α_hat,β_hat)>c_10(σ) for all (α_hat,β_hat) in I and all j, some s' >=0 depending only on a,b,p.
[p. 21]
- In both cases x_j^(k+s')(α_hat,β_hat)>c_11(σ) for every (α_hat,β_hat) in I,1<=j<=p^(b-1), s' depending only on a,b,p.
- Contradiction with sum_((α,β) in I) x_j^(k)(α,β)=0 for all k>=max(a,b),1<=j<=p^(b-1) <= partition of integers by residue pair. Thus σ=0, m_k->0 and (9).
- Fix arbitrary ε>0; choose k_0>=max(a,b) such that:
(11) |h^(α,β)((j-1)p^(k-b+1),jp^(k-b+1))-1/|I||<ε
for k>=k_0, all (α,β) in I,1<=j<=p^(b-1) <= (9).
- (11) in fact valid for any j>=1 by induction using Lemmas 3.1,3.3: for k>=k_0, H^(α,β)(tp^k+(j-1)p^(k-b+1),tp^k+jp^(k-b+1))=H^(α',β')((j-1)p^(k-b+1),jp^(k-b+1)) for some (α',β') in I, 0<=t<=p-1,1<=j<=p^(b-1). [note: printed equality between sets in translated, disjoint intervals; membership corresponds by translation, not literal set equality.]
- N>N_0 with N_0 positive integer to be chosen. N=sum_(s=1..r)c_s p^f_s, integers f_1>...>f_s>=0, 0<c_1,...,c_s<p [note: last subscript s as printed instead of r].
(12) H^(α,β)(N)=sum_(ℓ=1..r) sum_(i=0..c_ℓ-1) H^(α,β)(sum_(g=1..ℓ-1)c_g p^f_g+ip^f_ℓ, sum_(g=1..ℓ-1)c_g p^f_g+(i+1)p^f_ℓ).
[note: H is defined as a set; the sum denotes the decomposition into disjoint intervals.]
- M largest multiple of p^(k_0-b+1) <=N, q=M/p^(k_0-b+1).
- 1/|I|-ε < H^(α,β)((j-1)p^(k-b+1),jp^(k-b+1))/p^(k-b+1) < 1/|I|+ε for 1<=j<=q,k>=k_0 <= (11). [note: H used in quotient instead of |H|.]
- Write N=sum_(s=1..r)c_s p^f_s=sum_(s=1..r')c_s p^f_s+T, T=N-M.
[p. 22]
- 0<=T<p^(k_0-b+1).
- |H^(α,β)(N)|<=sum_(s=1..r')c_s(p^f_s/|I|+εp^f_s)+T<=(N-T)/|I|+ε(N-T)+T <= (11).
- |H^(α,β)(N)|>=sum_(s=1..r')c_s(p^f_s/|I|-εp^f_s)>=(N-T)/|I|-ε(N-T) <= (11).
- Divide by N; h^(α,β)(N)=|H^(α,β)(N)|/N; choose N_0 sufficiently large => theorem.

### Theorem 2.2.
[p. 22]
- Relative density follows from proof of Theorem 2.1, especially (9); explicit bound via support sets.
- Extend A_j^(k)=[(j-1)p^(k-b+1),jp^(k-b+1)) to 1<=j<=p^b, k>=max(a,b). T_j^(k)={(α,β) in I : H^(α,β)∩A_j^(k) nonempty}.
- T_(tp^(b-1)+j)^(k) injective image of T_j^(k) for t=0,...,p-1,j=1,...,p^(b-1) <= Lemmas 3.1,3.3, Remark 2.
(2.2.a) T_j^(k+1)=union_(i=1..p) T_((j-1)p+i)^(k) (j=1,...,p^(b-1)).
- s(k)=|T_1^(k)|+...+|T_(p^(b-1))^(k)|, positive integer <=p^(b-1)|I|=(p-1)p^(a+2b-2).
- s(k+1)>=s(k), equality precisely when T_((j-1)p+i_1)^(k)=T_((j-1)p+i_2)^(k) for all j=1,...,p^(b-1),1<=i_1<i_2<=p <= injective maps and (2.2.a).
- If s(k)=s(k+1)=...=s(k+b), then:
[p. 23]
- T_(j_1)^(k)=T_(j_2)^(k) for 1<=j_1<j_2<=p^b <= inductive definition of T. Thus s(k+ℓ)=s(k) for all ℓ>=0.
- Since s(k) integer, bounded, and b consecutive equal transitions force stabilization, take
(2.2.b) K=max(a,b)+b(p-1)p^(a+2b-2).
Then s(K+ℓ)=s(K) for all ℓ>=0; all T_j^(K) equal for 1<=j<=p^b.
- Claim all T_j^(K)=I; suffice first p^(b-1) sets.
- Case p=2: let (α,β) in T_1^(K); choose j with γ_1(j)=1 (Lemma 3.3). (α-1,β) in T_1^(K) <= Lemma 3.1 and T_1=T_j. Thus (α*,β) in T_1^(K) for every α* in I_1.
- For arbitrary (α_hat,β_hat) in I, choose j with γ_1(j)β≡β_hat (mod 2^b); (α_hat+1,β) in T_1^(K) => (α_hat,β_hat) in T_1^(K) <= switching.
- Case p odd: let (α,β) in T_1^(K). γ_(p-1)(p^(b-1))≡-1 (mod p^b). Apply Lemmas 3.1,3.3 with t=p-1,j=p^b-1 to get (α-p^a-1,(-1)^(p^a+1)β) in T_1^(K), i.e. (α-1,β) in T_1^(K). [note: printed j=p^b-1 again inconsistent with Lemma 3.3; iteration of switching implicit.]
- Hence (α*,β) in T_1^(K) for all α* in I_1.
- For arbitrary (α_hat,β_hat) in I choose γ_(t_1)(j_1),...,γ_(t_ℓ)(j_ℓ) in I_2 with γ_(t_1)(j_1)...γ_(t_ℓ)(j_ℓ)β≡β_hat (mod p^b) <= Lemma 3.3.
- (α'',γ_(t_ℓ)(j_ℓ)β) in T_(j')^(K+s) for some s,j', hence in T_1^(K); repeat => (α',β_hat) in T_1^(K) for some α' in I_1.
- Vary α as above => (α_hat,β_hat) in T_1^(K).
- Every interval [(j-1)p^(K-b+1),jp^(K-b+1)) (j>=1) contains all elements of I <= Lemmas 3.1,3.3 and all T_j^(K)=I.
- Largest gap in H^(α,β) <=2p^(K-b+1) for all (α,β) in I <= consecutive full blocks. Insert (2.2.b) => theorem.

## Computations

[p. 12] Table 1, for 0<=n<=31. The factor columns are encoded by (ν_2(n), n^(2) mod 8, ν_2(n!), (n!)^(2) mod 8); (α,β)=(ν_2(n!) mod 2,(n!)^(2) mod 8). Printed factors are unit residues, not full odd parts. n=0 uses conventions. Rows in increasing n:
0–7: (0,1,0,1); (0,1,0,1); (1,1,1,1); (0,3,1,3); (2,1,3,3); (0,5,3,7); (1,3,4,5); (0,7,4,3).
8–15: (3,1,7,3); (0,1,7,3); (1,5,8,7); (0,3,8,5); (2,3,10,7); (0,5,10,3); (1,7,11,5); (0,7,11,3).
16–23: (4,1,15,3); (0,1,15,3); (1,1,16,3); (0,3,16,1); (2,5,18,5); (0,5,18,1); (1,3,19,3); (0,7,19,5).
24–31: (3,3,22,7); (0,1,22,7); (1,5,23,3); (0,3,23,1); (2,7,25,7); (0,5,25,3); (1,7,26,5); (0,7,26,3).
- Initial v_0,...,v_3 in proof of Theorem 2.3 from counts in Table 1.
- [p. 14] Compute characteristic polynomial of 32×32 block matrix G; factorization (2.3.c).
- [p. 15] Magma [3]: compute v_k k=0,...,20 via four-step recurrence; solve 21-coefficient system coordinatewise in (2.3.d); reported c_1=1/8 for all 8 coordinates.
- [p. 16] Magma [3]: check n! for 0<=n<127, interval occupancy tests and first gap-42 pairs as listed in proof of Theorem 2.4 (largest reported endpoint 39694; search range for first occurrences not specified).
- No program listings, Magma version, running times, hardware, or explicit solved coefficients beyond c_1 are supplied.

## Remarks

[p. 2–3] Problems 1–3 ask nonemptiness/infinitude, natural density, relative density for arbitrary allowed parameters. Problem 1 density known by [2]; relative density known for special cases listed above. Authors conjecture full affirmative answers, with B density 1/φ(m) and C density 1/(m_1...m_t φ(m)); general independent simultaneous conditions outside the single-prime power case remain conjectural in this paper. [p. 3] Related problem: distribution of 1!,2!,...,(p-1)! mod p. If 2!,...,(p-1)! all distinct mod p, missing residue is -((p-1)/2)! and p≡5 (mod 8); no such p for 5<p<=1000 [19]. Standard conjecture [14, F11]: approximately p/e residue classes not represented by n! as p->inf. [p. 6] Authors suggest methods of [8] could handle all 8 pairs in the case p=2,a=1,b=3, although [8] only treated (0,7). Remark 1 and Remark 2 retained with their statements/proofs above.

## Cites

[p. 24–25] Only references used above:
- [1] Berend 1997: infinitude and relative density for zero valuation residues and common moduli at the first t primes.
- [2] Berend & Kolesnik 2007: density 1/(m_1...m_t) in Problem 1 without restrictions on primes and moduli.
- [3] Bosma, Cannon & Playoust 1997: Magma computations.
- [4] Breusch 1932; [9] Erdős 1935: prime 4k+3 between n/2 and n for n>=7, two-square obstruction.
- [5] Cerucci & Vaccarino 1996: vector recurrence to coordinatewise characteristic polynomial. [note: spelled Cerrucci in proof.]
- [6] Chen 2003: relative density of all parity patterns.
- [7] Chen & Zhu 2000: empty or infinite/relatively dense for parity patterns.
- [8] Deshouillers & Luca 2010: density 7/8 and O(N^(2/3)) error for factorials represented by three squares.
- [10] Erdős & Graham 1980: original factorial parity problem.
- [11] Erdős & Obláth 1937: no two-square factorial beyond 6!.
- [12] Everest, van der Poorten, Shparlinski & Ward 2015: recurrence-sequence solution by characteristic roots.
- [14] Guy 2004: F11 conjecture on missing factorial residues modulo a prime.
- [16] Landau 1908: density 1/6 of positive integers not representable by three squares.
- [18] Luca & Stănică 2003: Conjecture 2 and density under p_i not dividing m_i. [note: p. 2 subsequently attributes Conjecture 2 to [17], which is a different 2003 paper, Products of factorials modulo p.]
- [19] Rokowska & Schinzel 1960: necessary conditions and finite check for distinct factorial residues.
- [20] Sander 2001: one-prime density 1/2 and two-prime infinitude for parity patterns.
- [22] Wagstaff 1975: Schnirelmann density of sums of three squares.

[p. 25] End of manuscript.
