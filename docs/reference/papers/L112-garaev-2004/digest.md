L112 | pp 1-20 of 20 | done

# Character Sums and Congruences with n!

## Results
[p. 2] Throughout, p is an odd prime. The conjecture [7, F11] is that about p/e classes mod p are missed by n!, i.e. about (1-1/e)p distinct values occur. This implies every class is a product of at most two factorials; unconditionally three suffice by (1)-(2). For every ε>0 and sufficiently large p, some n=O(p^(1/2+ε)) has n! primitive mod p; every nonzero class is a product of 7 factorials with max n_i << p^(11/12+ε), or of ℓ=floor(ε^(-1))+5 factorials with max n_i << p^(1/2+ε). Four factorials suffice for almost all classes at a smaller index bound; products of three factorials with max n_i=O(p^(5/6+ε)) are uniformly distributed (pp. 2-3; detailed estimates below).

[p. 4] Theorem 1. Let H,N be integers, 0 <= H < H+N < p. For any fixed integer d >= 0,
max_(deg f=d) max_(χ∈X*) |T(χ,f,H,N)| << N^(3/4) p^(1/8) (log p)^(1/4).

[p. 6] Corollary 2. Let J be an integer with p^(1/2) log p <= J <= (p-1)/2. Then
sum_(j=1..J) (-1)^j d_j << J^(3/4) p^(1/8) (log p)^(1/4).

[p. 7] Corollary 3. Let H,N be integers, 0 <= H < H+N < p. For any fixed ε>0,
Q(H,N) = N φ(p-1)/(p-1) + O(N^(3/4) p^(1/8+ε)).

[p. 7] Theorem 4. Let H,N be integers, 0 <= H < H+N < p. For any fixed integer d >= 0,
max_(deg f=d) sum_(χ∈X) |T(χ,f,H,N)|^2 << p N^(3/2).

[p. 8] Theorem 5. Let H,N be integers, 0 <= H < H+N < p. For any fixed integer ℓ >= 1,
sum_(a=0..p-1) |S(a,H,N)|^2 << p N^(3/2).
[note: ℓ does not occur in the bound.]

[p. 9] Theorem 6. Let H,N be integers, 0 <= H < H+N < p. For any fixed integer ℓ >= 1,
I_ℓ(H,N) << N^(2ℓ-1+2^(-ℓ)).

[p. 11] Theorem 7. Let H,N be integers, 0 <= H < H+N < p. For any fixed integers ℓ >= r >= 1,
I_ℓ(H,N) = N^(2ℓ)/(p-1) + O(N^(3ℓ/2+r/2-1+2^(-r)) p^((ℓ-r)/4) (log p)^((ℓ-r)/2)).

[p. 11] Theorem 8. Let H,N be integers, 0 <= H < H+N < p. For any fixed integers ℓ >= 2r >= 1,
max_(a∈F_p*) |F_ℓ(a,H,N)-N^ℓ/(p-1)| << N^(3ℓ/4+r/2-1+2^(-r)) p^((ℓ-2r)/8) (log p)^((ℓ-2r)/4).

[p. 12] Theorem 9. Let H,N be integers, 0 <= H < H+N < p. For any fixed integers ℓ >= r >= 1,
V_ℓ(H,N) = p + O(N^(-ℓ/2+r/2-1+2^(-r)) p^((ℓ-r+8)/4) (log p)^((ℓ-r)/2)).

[p. 13] Theorem 10. Let H,N be integers, 0 <= H < H+N < p. For any fixed integers ℓ >= 2r >= 1,
max_(1<=a<=p-1) |D_ℓ(a,H,N)| << N^(-ℓ/4+r/2-1+2^(-r)) p^((ℓ-2r+4)/8) (log p)^((ℓ-2r+4)/4).

[p. 15] Theorem 11. For any fixed integer ℓ >= 1 and any integer N with 1 <= N < p/ℓ,
max_(a∈F_p*) |G_ℓ(a,N)-binom(N-1,ℓ-1)/(p-1)| << N^(3ℓ/4) p^((ℓ+6)/8) (log p)^((ℓ-2)/4).
[note: the p exponent is printed with +6; see the proof and asymptotic example on pp. 15-16.]

[p. 16] Theorem 12. Let H,N be integers, 0 <= H < H+N < p. Then
max_(a∈F_p*) F(a,H,N) << N^(2/3).

[p. 17] Theorem 13. The following bound holds:
V_2(0,p-1) >= (5/8)p + O(p^(1/2) log^2 p).

## Notation
[p. 3] A << B means A=O(B); implied constants may occasionally, where obvious, depend on integer parameters ℓ,d and a small real ε>0, absolute otherwise. F_p represented by {0,...,p-1}, F_p* its multiplicative group. X all multiplicative characters of F_p*, χ_0 principal, X*=X minus {χ_0}; e(z)=exp(2πiz/p).
(2.a) sum_(χ∈X) χ(u) = 0 if u != 1 (mod p), p-1 if u ≡ 1 (mod p).
(2.b) sum_(a=0..p-1) e(au) = 0 if u != 0 (mod p), p if u ≡ 0 (mod p).
[p. 4] For χ∈X, f∈F_p[X], a∈F_p, T(χ,f,H,N)=sum_(n=H+1..H+N) χ(n!) e(f(n)); T(χ,H,N)=T(χ,0,H,N); S(a,H,N)=sum_(n=H+1..H+N) e(a n!).
[p. 5] Ψ_(k,m)(X)=prod_(i=1..k)(X+i) prod_(j=1..m)(X+j)^(-1). sum* excludes poles of the rational function. |z|^2=z conjugate(z); conjugate(χ)(a)=χ(a^(-1)) for a != 0 (mod p).
[p. 6] n_j = jth quadratic nonresidue mod p; n_0=0; d_j=n_j-n_(j-1), j=1,...,(p-1)/2.
[p. 7] Q(H,N) counts n=H+1,...,H+N with n! a primitive root mod p.
[p. 9] For integer ℓ>=1 and integers H,N with 0<=H<H+N<p, I_ℓ(H,N), J_ℓ(H,N) count solutions, respectively, of prod_(i=1..ℓ) n_i! ≡ prod_(i=ℓ+1..2ℓ) n_i! (mod p) and sum_(i=1..ℓ) n_i! ≡ sum_(i=ℓ+1..2ℓ) n_i! (mod p), all H+1<=n_i<=H+N.
[p. 11] F_ℓ(a,H,N) counts solutions to prod_(i=1..ℓ) n_i! ≡ a (mod p), H+1<=n_1,...,n_ℓ<=H+N, a∈F_p*.
[p. 12] V_ℓ(H,N)=#{a∈F_p*: F_ℓ(a,H,N)>0}=#{prod_(i=1..ℓ) n_i! mod p: H+1<=n_1,...,n_ℓ<=H+N}.
[p. 13] Discrepancy of M points (γ_j)_(j=1..M) in [0,1] is D=sup_I |A(I)/M-|I||, I=[α,β]⊆[0,1], |I|=β-α, A(I) number of points in I ([4,10]). For integer a with gcd(a,p)=1, D_ℓ(a,H,N) is discrepancy of fractional parts { (a/p) prod_(i=1..ℓ) n_i! }, H+1<=n_1,...,n_ℓ<=H+N.
[p. 14] G_ℓ(a,N) counts solutions to prod_(i=1..ℓ) n_i! ≡ a (mod p) in positive integers n_1,...,n_ℓ with sum_(i=1..ℓ) n_i=N (p. 15).
[p. 16] F(a,H,N)=F_1(a,H,N) counts n! ≡ a (mod p), H+1<=n<=H+N.

## Proofs
[p. 2] Introduction: unrestricted factorial products.
- 0 ≡ p! (mod p).
(1) b! (p-1-b)! ≡ (-1)^(b+1) (mod p), b∈{1,...,p-1} <= Wilson, [5, eq. (5)]; see also [2].
(2) a ≡ ((p-1)!)^(r_b) (b-1)! (p-1-b)! (mod p), for a∈{1,...,p-1}, b≡a^(-1) (mod p), r_b∈{0,1}, r_b≡b+1 (mod 2) <= (1).
- This gives neither restricted indices nor representation counts.
- Main tools: Weil character-sum bound [12,13,18] and Lagrange bound on the number of roots of a nonzero polynomial over a field.

[p. 4] Theorem 1.
- T(χ,f,H,N)=sum_(n=H+1..H+N) χ((n+k)!) e(f(n+k))+O(k) for every integer k>=0 <= shift interval.
(3) T(χ,f,H,N)=W/K+O(K) for any integer K>=0.
- W=sum_(k=0..K-1) sum_(n=H+1..H+N) χ((n+k)!) e(f(n+k))
  =sum_n sum_(k=1..K) χ(n! prod_(i=1..k)(n+i)) e(f(n+k))
  =sum_n χ(n!) sum_(k=0..K-1) χ(prod_(i=1..k)(n+i)) e(f(n+k)), where n ranges from H+1 to H+N. [note: K>=0 and the middle k=1..K range are as printed; division needs K>0 and the other two ranges are k=0..K-1.]
[p. 5]
- |W|^2 <= N sum_(n=H+1..H+N) |sum_(k=0..K-1) χ(prod_(i=1..k)(n+i)) e(f(n+k))|^2 <= Cauchy; the first RHS equals N sum_(k,m=0..K-1) sum*_(n=H+1..H+N) χ(Ψ_(k,m)(n)) e(f(n+k)-f(n+m)).
- For K<p and k!=m, Ψ_(k,m) has a simple root or pole, hence is not a power of another rational function mod p.
- O(K) diagonal pairs k=m: sum over n bounded trivially by N.
- O(K^2) off-diagonal pairs: for any a∈F_p, sum*_(n=0..p-1) χ(Ψ_(k,m)(n)) e(f(n+k)-f(n+m)+an)=O(K p^(1/2)) <= Weil, χ∈X* ([18, App. 5, Ex. 12]; [12, Ch. 6, Thm. 3]; [13, Thm. 5.41 and Ch. 5 comments]).
- sum*_(n=H+1..H+N) χ(Ψ_(k,m)(n)) e(f(n+k)-f(n+m))=O(K p^(1/2) log p) <= completion of incomplete sums [1].
- W^2 << N(KN+K^3 p^(1/2) log p) <= combine diagonal and off-diagonal. [note: source here writes W^2 rather than |W|^2.]
[p. 6]
- T(χ,f,H,N) << N K^(-1/2)+K^(1/2) N^(1/2) p^(1/4) (log p)^(1/2)+K <= (3).
- Choose K=floor(N^(1/2) p^(-1/4) (log p)^(-1/2)); desired bound. [note: this floor can be zero; no small-N case is stated.]
- For every ε>0 some δ>0 gives |T(χ,f,H,N)|<=N p^(-δ) if N>=p^(1/2+ε) and p sufficiently large.
- Among n!, n=H+1,...,H+N, the number of quadratic residues and the number of nonresidues each equal N/2+O(N^(3/4) p^(1/8) (log p)^(1/4)) <= Theorem 1 with quadratic character.
- Each sign change in (n!|p) corresponds to a quadratic nonresidue n; this yields a spacing result not apparently implied by [11].

[p. 6] Corollary 2.
- sum_(j=1..J) (-1)^(j-1) d_j = sum_(n=0..n_J-1) (n!|p) <= signs constant between nonresidues, initial sign +.
(4) max_(χ∈X*) max_(0<=h<=k<=p-1) |sum_(c=h+1..k) χ(c)| << p^(1/2) log p (Pólya–Vinogradov).
- n_J=2J+O(p^(1/2) log p)<<J <= (4), lower bound on J.
- Desired alternating spacing bound <= Theorem 1.
[p. 7]
- sum_(j=1..J) d_j=n_J=2J+O(p^(1/2) log p); hence for every J>=p^(1/2+ε) odd and even spacings d_1,...,d_J have approximately the same total length.

[p. 7] Corollary 3.
- Statement follows in the paper after Theorem 1; no separate proof supplied. The introduction states its consequence: for each ε>0 and p sufficiently large some n=O(p^(1/2+ε)) has n! primitive mod p.

[p. 7] Theorem 4.
- |T(χ,f,H,N)|^2 << K^(-2) N sum_(k,m=0..K-1) sum*_(n=H+1..H+N) χ(Ψ_(k,m)(n)) e(f(n+k)-f(n+m)) + K^2 <= (3), Hölder.
- sum_(χ∈X) |T(χ,f,H,N)|^2 << K^(-2) N sum_(k,m=0..K-1) sum*_(n=H+1..H+N) sum_(χ∈X) χ(Ψ_(k,m)(n)) + p K^2 <= (2.a), bounding phases.
[p. 8]
(5) Ψ_(k,m)(n) ≡ 1 (mod p).
- Inner character sum vanishes unless (5), then equals p-1. K diagonal pairs each have N possible solutions; each of O(K^2) other pairs has at most K solutions <= polynomial root bound.
- sum_(χ∈X) |T(χ,f,H,N)|^2 << K^(-2) N(K^3+KN)p+pK^2=(NK+N^2 K^(-1)+K^2)p.
- K=floor(N^(1/2)) gives result.

[p. 8] Theorem 5.
- sum_(a=0..p-1) |S(a,H,N)|^2 << K^(-2) N sum_(k,m=0..K-1) sum_(n=H+1..H+N) sum_(a=0..p-1) e(a n! Φ_(k,m)(n))+pK^2 <= shift/Cauchy as in Theorem 1.
- Φ_(k,m)(X)=prod_(i=1..k_ν)(X+i)-prod_(j=1..k_(ν+s))(X+j). [note: the indices k_ν,k_(ν+s) and ν,s are printed but not defined here; the outside sums use k,m.]
(6) n! Φ_(k,m)(n) ≡ 0 (mod p).
- Inner additive sum zero unless (6), then p <= (2.b).
- Φ_(k,m) nonconstant of degree O(K) unless k=m; n! != 0 (mod p) for 0<=H<n<=H+N<p.
- sum_(a=0..p-1) |S(a,H,N)|^2 << (NK+N^2 K^(-1)+K^2)p <= root bound as above.
- K=floor(N^(1/2)); last term never dominates.

[p. 9] Moments of products and sums.
(7) (1/(p-1)) sum_(χ∈X) |T(χ,f,H,N)|^(2ℓ) <= (1/(p-1)) sum_(χ∈X) |T(χ,H,N)|^(2ℓ)=I_ℓ(H,N).
(8) (1/p) sum_(a=0..p-1) |S(a,H,N)|^(2ℓ)=J_ℓ(H,N).
- (7)-(8) <= character orthogonality (2.a)-(2.b); expansion of moments with phases bounded by unweighted count.
- J_ℓ(H,N) << N^(2ℓ-1+1/(ℓ+1)) <= same arguments as Theorem 5 (no detailed derivation supplied).

[p. 9] Theorem 6.
- Induct on ℓ. For ℓ=1, I_1(H,N)<<N^(3/2) <= Theorem 4, f(X)=0, (7).
[p. 10]
- Let ℓ>=2 and I_(ℓ-1)(H,N)<<N^(2ℓ-3+2^(-ℓ+1)). Fix K<N; partition into K intervals H+(k-1)N/K<m<=H+kN/K.
- |sum_(n=H+1..H+N) χ(n!)|^2 = |sum_(k=1..K) sum_(H+(k-1)N/K<m<=H+kN/K) χ(n!)|^2 <= K sum_(k=1..K) |sum_(H+(k-1)N/K<m<=H+kN/K) χ(n!)|^2 <= Cauchy. [note: inner index is m, summand χ(n!) as printed.]
- I_ℓ(H,N) = K/(p-1) sum_(k=1..K) sum_(χ∈X) |sum_(H+(k-1)N/K<m<=H+kN/K) χ(n!)|^2 |sum_(n=H+1..H+N) χ(n!)|^(2ℓ-2) = K Ĩ_ℓ(K,H,N). [note: first equality is printed, but Cauchy gives an inequality; same index mismatch.]
- Ĩ_ℓ(K,H,N) counts m_1! prod_(i=1..ℓ-1) n_i! ≡ m_2! prod_(i=ℓ..2ℓ-2) n_i! (mod p), H+1<=n_1,...,n_(2ℓ-2)<=H+N, H+(k-1)N/K<m_1,m_2<=H+kN/K for some k=1,...,K.
- Each of N diagonal pairs m_1=m_2 has exactly I_(ℓ-1)(H,N) completions.
- Fix n_1,...,n_(2ℓ-2); for each nonzero r=m_1-m_2 at most |r| pairs (m_1,m_2) <= at least one of m_1,m_2 satisfies a nontrivial polynomial congruence of degree |r|. Certainly r=O(N/H). [note: printed N/H, but the interval length used next is N/K.]
- Ĩ_ℓ(K,H,N)<<N I_(ℓ-1)(H,N)+(N/K)^2 N^(2ℓ-2)=N^(2ℓ-2+2^(-ℓ+1))+N^(2ℓ) K^(-2) <= induction and preceding counts.
- I_ℓ(H,N)<<K N^(2ℓ-2+2^(-ℓ+1))+N^(2ℓ) K^(-1). Choose K=ceil(N^(1-2^(-ℓ))) to finish. [note: ceiling can reach N, despite K<N stated above.]

[p. 11] Theorem 7.
- I_ℓ(H,N)=(1/(p-1)) sum_(χ∈X) |T(χ,H,N)|^(2ℓ)=N^(2ℓ)/(p-1)+(1/(p-1)) sum_(χ∈X*) |T(χ,H,N)|^(2ℓ) <= (7), separate χ_0; method similar to [8].
- I_ℓ(H,N)=N^(2ℓ)/(p-1)+O((1/(p-1)) max_(χ∈X*) |T(χ,H,N)|^(2ℓ-2r) sum_(χ∈X) |T(χ,H,N)|^(2r)); reinsert χ_0 in last sum.
- Result <= (7), Theorems 1 and 6.
- For N>=p^(1/2+ε) this supplies an asymptotic formula (with suitable ℓ); H=0,N=p-1 nontrivial for ℓ>=4 (p. 10).
- r=1: I_4(0,p-1)=p^7(1+O(p^(-1/4)(log p)^(3/2))).

[p. 11] Theorem 8.
- Same arguments as Theorem 7 (character orthogonality for F_ℓ, separate χ_0, bound ℓ-2r factors by Theorem 1 and use moment (7), Theorem 6 for remaining 2r); no separate displayed proof.
[p. 12]
- r=1: F_7(a,0,p-1)=p^6(1+O(p^(-1/8)(log p)^(5/4))).
- r=2: for every ε>0 and N>=p^(11/12+ε), F_7(a,H,N)=(N^7/p)(1+o(1)); both hold for all a∈F_p*.

[p. 12] Theorem 9.
- Assume ℓ>=2; otherwise nothing to prove. E={h∈F_p: h not congruent to prod_(i=1..ℓ) n_i! mod p for any H+1<=n_i<=H+N}.
- (1/(p-1)) sum_(χ∈X) sum_(n_1,...,n_ℓ=H+1..H+N) sum_(h∈E) χ(n_1!...n_ℓ! h^(-1))=0 <= (2.a), definition of E. [note: E is printed as subset of F_p and contains 0, whose inverse in this formula is undefined.]
- (#E N^ℓ)/(p-1) <= (N^(3/4) p^(1/8) (log p)^(1/4))^(ℓ-r) (1/(p-1)) sum_(χ∈X*) |sum_(h∈E) χ(h)| |T(χ,H,N)|^r <= separate χ_0; Theorem 1 on ℓ-r factors.
- (sum_(χ∈X) |sum_(h∈E) χ(h)| |T(χ,H,N)|^r)^2 <= (sum_(χ∈X) |sum_(h∈E) χ(h^(-1))|^2)(sum_(χ∈X) |T(χ,H,N)|^(2r)) <= reinsert χ_0, Cauchy.
- Last product = (p-1) I_r(H,N) #E << (p-1)^2 N^(2r-1+2^(-r)) #E <= orthogonality, (7), Theorem 6. [note: printed equality omits a factor p-1 from (7).]
[p. 13]
- (N^ℓ #E)/(p-1) <= (N^(3/4) p^(1/8) (log p)^(1/4))^(ℓ-r) (#E N^(2r-1+2^(-r)))^(1/2) <= preceding estimates.
- Result <= rearrange.
- ℓ=4,r=2: for N>p^(6/7+ε), only o(p) classes mod p not representable as n_1!n_2!n_3!n_4! with H+1<=n_i<=H+N.

[p. 13] Discrepancy.
(9) D_ℓ(a,H,N)=max_(0<=h<=k<=p-1) |N^(-ℓ) sum_(c=h+1..k) F_ℓ(a^(-1)c,H,N)-(k-h)/p|+O(p^(-1)).
- Theorem 8 estimates (9), but (4) gives stronger bounds.

[p. 14] Theorem 10.
- sum_(c=h+1..k) F_ℓ(a^(-1)c,H,N)-(k-h)N^ℓ/p = (1/(p-1)) sum_(χ∈X*) sum_(c=h+1..k) sum_(n_1,...,n_ℓ=H+1..H+N) χ(a c^(-1) prod_(i=1..ℓ) n_i!)
  = (1/(p-1)) sum_(χ∈X*) χ(a) sum_(a=h+1..k) conjugate(χ)(c) T(χ,H,N)^ℓ <= orthogonality.
  [note: the first equality is printed with denominator p on the subtracted term, but χ_0 contributes with denominator p-1; the last sum index is a rather than c.]
- |sum_(c=h+1..k) F_ℓ(a^(-1)c,H,N)-(k-h)N^ℓ/p| << max_(χ∈X*) |T(χ,H,N)|^(ℓ-2r) sum_(χ∈X) |T(χ,H,N)|^(2r) p^(-1/2) log p <= (4).
- Result <= (9), (7), Theorems 1 and 6.
- r=1: max_(1<=a<=p-1) |D_3(a,0,p-1)|=O(p^(-1/8)(log p)^(5/4)).
- For every ε>0, max_(1<=a<=p-1) |D_3(0,p-1)|=o(1) for N>=p^(5/6+ε). [note: D_3(0,p-1) is printed without a and without variable N.]
- Also for ℓ>=2r>=1, max_(1<=a<=p-1) |sum_(n=H+1..H+N) e(a prod_(i=1..ℓ) n_i!)| << N^(-ℓ/4+r/2-1+2^(-r)) p^((ℓ-2r+4)/8) (log p)^((ℓ-2r+4)/4).
  [note: source prints only a sum over n, not n_1,...,n_ℓ, and no N^(-ℓ) normalization.]

[p. 15] Theorem 11.
- Earlier [16]: for any ε and sufficiently large p, G_ℓ(a,N)>0 provided ℓ>=p^ε and N-ℓ>p^(1/2+ε); [6] weakens the latter to N-ℓ>p^(1/4+ε). Here ℓ=O(1) when N>p^(1/2+ε).
- For a != 0 (mod p), G_ℓ(a,N)=(1/(p-1)) sum_(n_1,...,n_t>=1; n_1+...+n_ℓ=N) sum_(χ∈X) χ(a^(-1) prod_(i=1..ℓ) n_i!) <= (2.a). [note: n_t printed, t undefined.]
- |G_ℓ(a,N)-binom(N-1,ℓ-1)/(p-1)| <= R/(p-1) <= isolate χ_0.
- R=sum_(χ∈X*) χ(a^(-1)) sum_(n_1,...,n_ℓ>=1; n_1+...+n_ℓ=s) χ(prod_(i=1..ℓ) n_i!)
  =sum_(χ∈X*) χ(a^(-1)) sum_(n_1,...,n_ℓ=1..ℓ) χ(prod_(i=1..ℓ) n_i!) (1/p) sum_(c=0..p-1) e(c(n_1+...+n_ℓ-N)).
- If ℓN<p, congruence n_1+...+n_ℓ≡s (mod p) for 1<=n_i<=N equivalent to equation n_1+...+n_ℓ=s; thus R <= (1/p) sum_(c=0..p-1) sum_(χ∈X*) |sum_(n=1..ℓ) χ(n!) e(cn)|^ℓ <= (2.b).
  [note: source uses s and N interchangeably, s undefined, sums to ℓ despite describing upper limit N, and writes R rather than |R|.]
[p. 16]
- Result <= argument of Theorem 7, (7), Theorems 1 and 6.
- For fixed ε>0 and p/ℓ>N>=p^(1/2+ε), G_ℓ(a,N)=(1/(p-1)) binom(N-1,ℓ-1)(1+o(1)) for every fixed ℓ>ε^(-1)+4.
  [note: stated error with p^((ℓ+6)/8) does not by itself give this example at the stated threshold; no correction made.]
- The condition N<p/ℓ can easily be dropped (authors' remark; no proof supplied).

[p. 16] Theorem 12.
- Choose K>0 later; A={H+1<=n<=H+N: a≡n! (mod p)}=A_1∪A_2, A_1={n∈A: |n-m|>K for every m!=n, m∈A}, A_2=A minus A_1.
- #A_1<<N/K <= spacing.
- For each n∈A_2 there exists integer k!=0, |k|<=K, n!≡(n+k)! (mod p).
- For each k this is a polynomial congruence in n of degree |k|, at most |k|<=K roots; sum over |k|<=K gives #A_2<<K^2.
- F(a,H,N)=#A=#A_1+#A_2<<N/K+K^2; K=floor(N^(1/3)) gives result.

[p. 17] Theorem 13.
- V_2(0,p-1)>=(p-1)/2 <= Wilson (p. 16); by (2), a≡b^(-1) (mod p), 1<=b<=p-1 odd, is in V_2(0,p-1) [note: source uses membership in V_2 though it defined V_2 as a count].
- By (1), a≡c^(-1)(c+1)^(-1) (mod p) with c=2u even, 1<=c<=p-3, also in V_2(0,p-1).
- Every such c corresponding to an even b=2v in the first representation contributes a new element; at most two distinct c yield the same element.
- V_2(0,p-1)>=(p-1)/2+W/2, W number of solutions of 2u(2u+1)≡2v (mod p), 0<=u,v<=(p-3)/2. [note: the displayed W range includes u=0 or v=0, whereas the preceding argument uses nonzero even b,c.]
- W=p/4+O(p^(1/2) log^2 p) <= Weil [1].
- Desired lower bound; hence every integer a admits a≡n_1!n_2!+n_3!n_4! (mod p) with some positive integers n_1,n_2,n_3,n_4.

## Computations
[p. 18] No new numerical computations, algorithms, runtimes or tables reported. [17] verified that no prime p in [7,1000] has all 2!,3!,...,(p-1)! distinct mod p; method and timing not given here.

## Remarks
[p. 17] Extensions and open problems (§4).
- For any fixed integer m>=1, put T(m,χ,f,H,N)=sum_(n=H+1..H+N) χ(prod_(ν=1..m)(n+ν-1)!) e(f(n)); Theorem 1 holds with this in place of T(χ,f,H,N).
- Q(m,H,N) counts n=H+1,...,H+N such that n!,...,(n+m-1)! are all primitive roots mod p. Then Q(m,H,N)=N(φ(p-1)/(p-1))^m+O(N^(1-1/2) p^((ℓ+2)/(4ℓ(ℓ+1)))) for any fixed integer ℓ>=1 (p. 18). [note: N exponent 1-1/2 independent of ℓ is printed as such; no proof or additional endpoint restriction supplied.]
[p. 18]
- Q (script Q) is set of distinct prime divisors of p-1; for R⊆Q (script R), T(R,H,N) counts n=H+1,...,H+N such that for every q∈Q, n! is a qth power residue mod p iff q∈R. Then T(R,H,N)=N prod_(q∈R) ((q-1)/q) prod_(q∈Q minus R) (1/q)+O(N^(1-1/(2ℓ)) p^((ℓ+2)/(4ℓ(ℓ+1)))) for any fixed integer ℓ>=1. [note: factors (q-1)/q for qth power residues, 1/q for the complement, as printed; the two densities appear interchanged.]
- Methods also apply to binom(2n,n)=(2n)!/(n!)^2, (2n+1)!!=1·3·...·(2n+1) and combinations. For composite moduli minor adjustments give somewhat weaker bounds; replace Weil/Lagrange by analogues over residue rings ([3] character sums, [9] small polynomial-congruence solutions).
- Conjecture (unnumbered): Theorem 12's nontrivial bound on F(a,H,N) is far from sharp.
- No nontrivial individual upper bound for S(a,H,N) obtained.
- V_1(H,N)>=(N-1)^(1/2) <= n=n!/(n-1)!; no better lower bound obtained.
- [17], answering Erdős: if 2!,3!,...,(p-1)! residues all distinct, missing residue is -((p-1)/2)!, p≡5 (mod 8), and no such p in [7,1000]. Is it possible for infinitely many p? Equivalently, is V_1(0,p-1)=p-2 possible for only finitely many primes?
[p. 19]
- Generalize Theorem 13 with longer products c(c+1)...(c+m) to improve constant 5/8; need image sets of these polynomials and their overlaps.
[p. 3] Applications mentioned: [14] to n!+f(n) with f∈Z[X], [15] to n! plus a linearly recurrent sequence of integers; [14] improves a result of [5] using this paper's estimates.

## Cites
[p. 19-20] References used in arguments or mathematical context.
- [1] Chalk 1989: completion of incomplete sums; count W by Weil in Theorem 13.
- [2] Cobeli, Vâjâitu, Zaharescu 2000: factorial residue classes and Wilson identity context.
- [3] Cochrane, Zheng 2002: exponential sums modulo prime powers for composite-modulus extension.
- [4] Drmota, Tichy 1997: discrepancy.
- [5] Erdős, Stewart 1976: equation (5) for Wilson identity (1); result improved by [14].
- [6] Garaev, Luca 2003: positivity of G_ℓ under weaker N-ℓ threshold.
- [7] Guy 1994: F11 conjecture about factorial residues.
- [8] Karatsuba 1970: principal-character and moment method of Theorem 7.
- [9] Konyagin, Steger 1994: small solutions of polynomial congruences for composite-modulus extension.
- [10] Kuipers, Niederreiter 1974: discrepancy.
- [11] Kurlberg, Rudnick 1999: spacing-results comparison.
- [12] Li 1996: Ch. 6, Thm. 3, Weil bound.
- [13] Lidl, Niederreiter 1997: Thm. 5.41 and Ch. 5 comments, Weil bound.
- [14] Luca, Shparlinski 2003: prime divisors of shifted factorials, application and improvement of [5].
- [15] Luca, Shparlinski 2003: largest prime factor of n!+2^n-1, application.
- [16] Luca, Stănică 2003: earlier positivity result for G_ℓ.
- [17] Rokowska, Schinzel 1960: missing residue and p mod 8 condition, finite search [7,1000].
- [18] Weil 1974: App. 5, Ex. 12, mixed character-sum bound.
