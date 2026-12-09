L105 | pp 1-18 of 18 | done

# Pseudopowers and primality proving

## Results

[p. 3] Theorem 1.1. If N < M2,x is a positive integer, neither prime nor a perfect power, some prime q <= x satisfies
(1.2) (q|N) !≡ q^((N-1)/2) (mod N).
Thus N is not an Euler probable prime for that base.

[p. 4] Corollary 1.2. If N < M2,x is a positive integer, neither prime nor a prime power, N fails to be a strong probable prime for some prime q <= x.

[p. 5] Theorem 2.4. If N < M3,x^(2/3) is a positive integer, neither prime nor a prime power, there is a prime q <= x for which N fails the Eisenstein probable-prime test, for some q in S3,x.

[p. 12] Theorem 4.7. A strong r-probable prime w.r.t. q is an Euler r-probable prime w.r.t. q.

[p. 14] Theorem 5.4. For odd prime r, if N < Mr,x^(2/r) and N is neither prime nor a perfect power, N fails to be an Euler r-probable prime w.r.t. Sr,x.

[p. 15] Proposition 5.5. When (N,qr)=1 the cyclotomic condition (3.1) is equivalent to each of the two conditions in the smaller ring stated below, using T and J and exponents (N-s)/r or (N*-s)/r. Equation (5.2) is a practical consequence.

[p. 17] Conjecture. Under the same heuristic estimates (6.4), (6.5) for pseudosquares and pseudo r-th powers, Mr,qn^(2/r) > Lpn for sufficiently large n only for r=3.

## Notation

[p. 1] N odd positive integer throughout; (a,b) gcd; (a|N) Jacobi symbol (Legendre when N prime); exact divisibility r^s || M. P,Q prime divisors of N; B lower bound for prime factors; x cutoff for test primes.

[p. 4] ν_r(M) valuation at r (paper says “largest power of r that divides M”, but uses ν_r as the exponent). Sr,x = {prime q <= x : q ≡ 1 (mod r)}; in particular S2,x contains odd primes. Mr,x is a pseudopower (Definitions 2.1, 2.2, 2.5, 5.1 and §1).

[p. 6] q,r primes with r | q-1 in §§3–5; χ=χ_q fixed character modulo q of order r. ζ_d=e^(2πi/d); ζ=ζ_r. χ_0 principal character. τ Gauss sum, j Jacobi sum, T(χ)=τ(χ)^r. bar(z) denotes complex conjugation. In §2 (a/b)_3 is the cubic power residue symbol in Z[ζ_3]; π_q prime over q.

[p. 8] K=Q(ζ_r), G=Gal(K/Q), σ_a(ζ_r)=ζ_r^a for (a,r)=1. Group ring Z[G]; exponent action x^γ, for γ=sum_(σ in G) a(σ)σ, means prod_(σ in G) σ(x)^a(σ). When applied to Gauss sums the action fixes ζ_q. The paper's Remark (unnumbered): mod N means mod NR in the appropriate ring R; α_1≡α_2 (mod NR) iff α_1-α_2=Nγ for some γ in R. (3.1)–(3.3) use Z[ζ_r,ζ_q]; §4 uses Z[ζ_r].

[p. 9] f least positive integer with N^f≡1 (mod r); f | r-1, g=(r-1)/f; s=ν_r(N^f-1), t_N=(N^f-1)/r^s (§4). ω(χ) as in Definition 4.2. e_m(i)=(m^(r-1)-1)/r^i when integral; a_M=(M^(r-1)-1)/r^ν_r(M^(r-1)-1). In Proposition 5.5 s instead denotes a residue representative of N modulo r.

[p. 16] p_n nth prime, q_n nth prime ≡1 (mod r) (r=3 for (6.1)); Lpn=M2,p_n; π(x) number of primes <=x; log natural.

## Proofs

### [p. 1] §1. Introduction

Euler base b probable prime (for (b,N)=1):
(1.1) b^((N-1)/2) ≡ (b|N) (mod N).

Rabin's W(b): (1) b^(N-1) !≡ 1 (mod N), or (2) 1 < (b^m-1,N) < N for some integer m=(N-1)/2^k.
- Prime N cannot satisfy W(b) for 1<=b<=N-1; for composite N, S={1<=b<=N-1 : W(b)}, |S| >= (3/4)(N-1) <= [13,14].
- [p. 2] Not W(b) iff strong base b probable prime <= Selfridge [17].
- Strong base b probable prime: 2^s || N-1 and either a^t≡1 (mod N), t=(N-1)/2^s, or a^(t*2^k)≡-1 (mod N) for some 0<=k<s. [note: the printed definition uses a rather than b.]
- Random-base probability of a composite passing is stated as <1/4.

[p. 2] Theorem A. Every strong base b probable prime N is an Euler base b probable prime.
- Cited from [17]; no proof here.

F_x = least positive nonsquare integer with (q|F_x)=1 for every prime q<=x.

Theorem B. Suppose N is not a prime power (N!=p^a for prime p, a>=2) and every prime divisor exceeds B. If N/B<F_x, q^((N-1)/2)≡±1 (mod N) for every prime q<=x, and q'^((N-1)/2)≡-1 (mod N) for at least one prime q'<=x, then N is prime.
- Cited from [17]; no proof here.

[p. 3] Pseudosquare definition: M2,x least positive nonsquare M satisfying (1) M≡1 (mod 8), (2) M^((q-1)/2)≡1 (mod q) for all q in S2,x.
- Equivalently least positive nonsquare M with 1=(-1|M)=(2|M)=(q|M) for every odd prime q<=x <= supplementary laws give (1), quadratic reciprocity gives (2).

Theorem C. If (1) every prime divisor of N exceeds B, (2) N/B<M2,x for some x, (3) q^((N-1)/2)≡±1 (mod N) for every prime q<=x, (4) 2^((N-1)/2)≡-1 (mod N) when N≡5 (mod 8), and (5) q'^((N-1)/2)≡-1 (mod N) for a prime q'<=x when N≡1 (mod 8), then N is prime or a prime power.
- Cited from [10]; no proof here. Condition (5) uses the bound B in the 1 mod 8 case. See Remarks.

Theorem 1.1. If N<M2,x is positive, neither prime nor a perfect power, some prime q<=x satisfies (1.2) (q|N) !≡ q^((N-1)/2) (mod N).
- [p. 4] Assume all tests pass, 2^s || N-1.
- If s<=2, 2^s || P-1 for every prime P|N <= argument of [18, Theorem 16.2.6]. [omitted: argument only referred to, p. 4]
- If s>2, N nonsquare and N<M2,x imply some prime q<=x has (N|q)=-1; hence 2^s || P-1 <= same reasoning. [omitted: details only referred to, p. 4]
- Write N-1=2^s t_N, P-1=2^s t_P. For each q<=x, q^((N-1)/2)≡(q|N) (mod N), q^((P-1)/2)≡(q|P) (mod P) <= hypothesis and Euler criterion.
- (q|N)^t_P ≡ q^(2^(s-1)*t_N*t_P) ≡ (q|P)^t_N (mod P).
- (q|N)=(q|P) <= t_P≡t_N≡1 (mod 2), P>2.
- Two distinct primes P,Q|N satisfy (q|PQ)=1 for every q<=x <= N not prime or perfect power.
- Contradiction <= latter part of proof of [18, Theorem 16.2.6]. [omitted: final argument only referred to, p. 4]

Corollary 1.2. For positive N<M2,x, neither prime nor prime power, some prime q<=x fails the strong probable-prime test.
- Theorem 1.1 + Theorem A (contrapositive).

### [p. 4] §2. Pseudocubes

Definition 2.1. M3,x is the least positive M satisfying:
1. M is not an integer cube.
2. ν_3(M^2-1)>=2.
3. M^((q-1)/3)≡1 (mod q) for every prime q in S3,x.
4. (M,q)=1 if q !≡1 (mod 3) and q<=x.

[p. 5] Definition 2.2 (Alternative definition). M3,x is the least positive M satisfying:
1. M is not an integer cube.
2. ν_3(M^2-1)>=2.
3. 1=(ζ_3/M)_3=((1-ζ_3)/M)_3=(π_q/M)_3 for every odd prime q in S3,x; π_q prime of Z[ζ_3] over q and ζ_3 a cubic root of unity.
4. (M,q)=1 if q !≡1 (mod 3) and q<=x.
- Equivalence to Definition 2.1 <= supplementary laws [7, Ex. 19, p. 135]: for primary γ=-1+3m+3nζ_3 (one of ±γ primary), (ζ_3/γ)_3=ζ_3^(m+n), ((1-ζ_3)/γ)_3=ζ_3^(2n), and (-1/M3,x)_3=1.

Definition 2.3. N is Eisenstein probable prime w.r.t. prime base q iff
(2.1) (π_q/bar(π_q))^((N*-1)/3) ≡ (π_q/N)_3 (mod N),
where N*=N for N≡1 (mod 3), N*=-N for N≡-1 (mod 3).

Theorem 2.4. Let N<M3,x^(2/3) be positive, neither prime nor prime power. There exists prime q<=x such that N fails to be an Eisenstein probable prime w.r.t. some prime q in S3,x.
- Prior result [3]; no proof here. Strong-Eisenstein variant and corollary avoid cubic power residue symbol computation.

Definition 2.5. For odd prime r, Mr,x is the least positive M satisfying:
1. M is not an integer r-th power.
2. ν_r(M^(r-1)-1)>=2.
3. M^((q-1)/r)≡1 (mod q) for all q in S3,x.
4. (M,q)=1 if q !≡1 (mod r) and q<=x.
[note: condition (3) prints S3,x, not Sr,x; compare Definition 5.1.]

### [p. 6] §3. Background

3.1. A Dirichlet character modulo integer q is a homomorphism (Z/qZ)* -> C*, extended multiplicatively by χ(x)=0 for (x,q)!=1 and lifted to Z. Characters form a group noncanonically isomorphic to (Z/qZ)*, identity χ_0(x)=1 for (x,q)=1 and 0 otherwise. Its order is least m>0 with χ(a)^m=1 for all a coprime to q.

Proposition 3.1. Let q be prime, χ!=χ_0 a character modulo q of order r, a in Z coprime to q.
1. χ(a) is an r-th root of unity.
2. χ(1)=1 and χ(-1)=(-1)^((q-1)/r).
3. χ(a^(-1))=χ(a)^(-1)=bar(χ(a)).
4. χ(a)=1 iff a^((q-1)/r)≡1 (mod q).
- Standard facts [7]; no proof here.

Definition 3.2. Let χ,χ_1,χ_2 be characters modulo q.
1. τ(χ)=sum_(x in (Z/qZ)*) χ(x)ζ_q^x, ζ_q=e^(2πi/q).
2. [p. 7] j(χ_1,χ_2)=sum_(x in (Z/qZ)*) χ_1(x)χ_2(1-x).
- τ(χ) in Z[ζ_r,ζ_q] for χ order r; j(χ_1,χ_2) in Z[ζ_r] if orders divide r.
- bar(χ(-1))=χ(-1); bar(τ(χ))=sum_x bar(χ(x))ζ_q^(-x)=sum_x bar(χ(-x))ζ_q^x=χ(-1)τ(bar(χ)).

Proposition 3.3. Let χ,χ_1,χ_2 be characters modulo prime q with χ!=χ_0 and χ_1χ_2!=χ_0.
1. τ(χ)τ(χ^(-1))=χ(-1)q, |τ(χ)|=sqrt(q).
2. j(χ_1,χ_2)=τ(χ_1)τ(χ_2)/τ(χ_1χ_2).
3. If χ_1,χ_2 both differ from χ_0, |j(χ_1,χ_2)|=sqrt(q).
- Standard facts; no proof here.

Proposition 3.4. For character χ of prime order r modulo q≡1 (mod r),
τ(χ)^r=qχ(-1)prod_(i=1..r-2) j(χ,χ^i), empty product 1 for r=2.
- [7, Proposition 8.3.3]; no proof here.

Definition 3.5. T(χ)=τ(χ)^r.

Corollary 3.6. T(χ) in Z[ζ_r].
- Proposition 3.4 and Jacobi sums in Z[ζ_r].

### [p. 8] §3.2. Cyclotomic probable primes

Group ring action and congruence convention: see Notation (Remark). Assume (N,rq)=1.

Proposition 3.8. For prime N,
(3.1) τ(χ)^N ≡ τ(χ^N)χ(N)^(-N) (mod N).
For any odd N satisfying (3.1), and arbitrary β in Z[G],
(3.2) τ(χ)^(β(N-σ_N)) ≡ χ(N)^(-βN) (mod N),
(3.3) τ(χ)^(N^(r-1)-1) ≡ χ(N) (mod N).
Here R=Z[ζ_r,ζ_q].
- [5, Propositions 9.1.7–9.1.8]; no proof here.

Definition 3.9. N is an r-th cyclotomic probable prime w.r.t. prime q≡1 (mod r) if (N,rq)=1 and (3.1) holds; w.r.t. a set S of such primes if it holds for every q in S.

Proposition 3.10. Suppose N is a cyclotomic probable prime w.r.t. q. If r=2 it is an Euler probable prime w.r.t. q; if r=3 it is an Eisenstein probable prime w.r.t. q.
- r=2: χ(x)=(x|q), qtilde=(-1)^((q-1)/2)q, T(χ)=qtilde <= Proposition 3.4.
- qtilde^((N-1)/2)≡(N|q) (mod N) <= (3.1); Euler condition <= quadratic reciprocity.
- r=3: cubic character χ on Z[ζ_3], π prime above q; T(χ)=qπ.
- [p. 9] N≡1 (mod 3): τ(χ)^(N-1)≡χ(N)^(-N) (mod N) <= (3.1).
- χ(N)^(-N)≡(N/π)_3^(-1)≡(π/N)_3^2 (mod N) <= cubic reciprocity.
- T(χ)^((N-1)/3)≡(π/N)_3^(-1) (mod N) <= Definition 3.5.
- (T(χ)/bar(T(χ)))^((N-1)/3)=(π/bar(π))^((N-1)/3)≡(π/N)_3 (mod N) <= apply β=1-σ_(-1); gives (2.1).
- N≡-1 (mod 3): τ(χ)^N≡bar(τ(χ))(π/N)_3 (mod N) <= (3.1), τ(χ^(-1))=bar(τ(χ)).
- τ(χ)^(N+1)=T(χ)^((N+1)/3)≡q(π/N)_3 (mod N) <= Proposition 3.3.
- (π/bar(π))^((N+1)/3)≡(π/N)_3^(-1) (mod N) <= raise to β; invert to obtain (2.1).

### [p. 9] §4. r-probable primes

For prime N, since r | N^(r-1)-1, (3.3) implies
(4.1) T(χ)^((N^(r-1)-1)/r) ≡ χ(N) (mod N).

Definition 4.1. N is an Euler r-probable prime w.r.t. prime q≡1 (mod r) if (N,qr)=1 and (4.1) holds.
- Euler 2-probable prime w.r.t. q is an Euler probable prime w.r.t. q <= the r=2 calculation in Proposition 3.10.
- For f=ord_r(N), f|r-1, (3.1) implies for prime N
(4.2) T(χ)^((N^f-1)/r) ≡ χ(N)^(-f) (mod N).
[p. 10] With g=(r-1)/f:
(4.3) (N^(r-1)-1)/r = ((N^f-1)/r)(N^((g-1)*f)+N^((g-2)*f)+...+1) ≡ g*(N^f-1)/r (mod r).
- (4.2) implies (4.1) for any N <= geometric sum has residue g, χ(N)^(-fg)=χ(N) since fg=r-1. Thus use smaller exponent (N^f-1)/r.
- If RHS of (4.2)=1 and r^2 | N^f-1, T(χ)^((N^f-1)/r^2) need not have same value modulo all ideals over N. Method of [8] avoids this.
- For rational prime N, s=ν_r(N^f-1), t_N=(N^f-1)/r^s; ω(χ) least i in {0,...,s-1} with T(χ)^(r^i*t_N)≡ζ^j (mod N) for some j in {0,...,r-1}.
- If ω>=1 and T(χ)^(r^ω*t_N)≡1 (mod N), then for every l in {0,...,r-1}, T(χ)^(r^(ω-1)*t_N)-ζ^l has a coefficient in basis {1,ζ,...,ζ^(r-2)} not divisible by N (thus coprime for prime N) <= minimality of ω.

Definition 4.2. With s,t_N as above, N is a strong r-probable prime w.r.t. q if:
1. There exists ω=ω(χ), least i in {0,1,...,s-1} for which T(χ)^(r^i*t_N)≡ζ^j (mod N) for some j in {0,1,...,r-1}, ζ=ζ_r.
2. If ω(χ)>=1 and T(χ)^(r^ω(χ)*t_N)≡1 (mod N), then for each l in {0,1,...,s-1}, T(χ)^(r^(ω(χ)-1)*t_N)-ζ^l in Z[ζ] has a coefficient coprime with N in the basis {1,ζ,...,ζ^(r-2)} over Z.
[note: (2) prints l<=s-1, whereas preceding observation uses l<=r-1.]
- If ω>=1, each difference has a nonzero coefficient modulo N; gcd checks (2) or finds a nontrivial divisor. Only the residue T(χ)^(r^(ω-1)*t_N) is needed. Strong 2-probable prime is a strong probable prime by the r=2 calculation in Proposition 3.10.

[p. 11] Remark (unnumbered). For r=3, strong cubic pseudoprime definition [3] uses λ=T(χ)/bar(T(χ))=T(χ)^(1-σ_(-1)); using λ instead of T gives ω(χ)=0 for prime N.
- N prime either stays prime in Z[ζ_3] (ω=0) or factors as ν*bar(ν).
- Define i analogously for λ; set N*=±N with 3|N*-1, s=ν_3(N*-1), t_N*=(N*-1)/3^s.
- If λ^(3^i*t_N*)≡1 (mod N), i>=1, then λ^(3^(i-1)*t_N*)≡ζ_3^k (mod ν) for some k in {0,1,2}.
- bar(λ)^(3^(i-1)*t_N*)≡ζ_3^(2k) (mod bar(ν)) <= conjugation.
- λ^(3^(i-1)*t_N*)≡ζ_3^k (mod bar(ν)) <= bar(λ)=1/λ.
- Same congruence mod N <= both factors, contradicting minimality of i. Thus ω=0.
- For r>3 no analogous ρ in Z[G] for T(χ)^ρ is apparent.

Proposition 4.4. If P is any prime divisor of N and N is a strong r-probable prime w.r.t. q, then r^(ω(χ)+1) | P^(r-1)-1.
- In Definition 4.2 replace T(χ) by τ(χ)^r and ω by ω' as described in the paper. [8, Proposition 5.3] gives r^ω' | P^(r-1)-1.
- The paper says T(χ)=τ(χ)^r implies ω=ω'+1, hence the desired result. [note: the printed relation of ω and ω' does not yield the stated exponent ω+1; the cited argument is not reproduced.]

Lemma 4.5. For fixed i>=1 with r^i | m_1^(r-1)-1 and r^i | m_2^(r-1)-1, then r^i | (m_1*m_2)^(r-1)-1; writing e_m(i)=(m^(r-1)-1)/r^i,
e_(m_1*m_2)(i)≡e_(m_1)(i)+e_(m_2)(i) (mod r^i).
- m_j^(r-1)=e_(m_j)(i)*r^i+1, j=1,2.
- (m_1*m_2)^(r-1)≡(e_(m_1)(i)+e_(m_2)(i))*r^i+1 (mod r^(2i)) <= multiply.
- Divide by r^i after subtracting 1.
- e_m(i)≡0 (mod r) for any i>=1 implies ν_r(m^(r-1)-1)>=2.

Definition 4.6. For M>1, let s=ν_r(M^(r-1)-1), a_M=(M^(r-1)-1)/r^s. Then (r,a_M)=1 and a_M=e_M(s).

[p. 12] For N as in Proposition 4.4 and fixed ω=ω(χ):
- P^(r-1)-1=r^(ω+1)k_P for each prime P|N, k_P=e_P(ω+1) <= Proposition 4.4.
- N^(r-1)-1=r^(ω+1)k_N, k_N=e_N(ω+1)=r^(s-ω-1)a_N <= multiplicativity, Definition 4.6.
(4.4) sum_(P|N) k_P ≡ k_N (mod r) <= Lemma 4.5.
[note: sum/product over P|N in (4.4), (4.7) must count repeated prime factors for the stated multiplicativity reasoning.]

Theorem 4.7. If N is a strong r-probable prime w.r.t. q, it is an Euler r-probable prime w.r.t. q.
- Need T(χ)^(r^(s-1)*a_N)≡χ(N) (mod N).
(4.5) T(χ)^(r^ω*t_N)≡ζ^j (mod N) <= hypothesis, t_N=(N^f-1)/r^s.
(4.6) T(χ)^(r^ω*k_P)≡χ(P) (mod P) <= (4.1) for prime P|N.
- χ(P)^t_N≡ζ^(j*k_P) (mod P) <= (4.5) mod P raised to k_P and (4.6) raised to t_N.
- χ(P)^t_N=ζ^(j*k_P) <= roots of unity and (r,P)=1, [18, Lemma 17.2.3].
(4.7) χ(N)^t_N=ζ^(j*sum_(P|N) k_P)=ζ^(j*k_N) <= multiply over primes, (4.4).
- χ(N)^t_N≡T(χ)^(r^ω*k_N*t_N) (mod N) <= (4.5).
- χ(N)≡T(χ)^(r^ω*k_N)=T(χ)^(r^(s-1)*a_N) (mod N) <= paper invokes (t_N,r)=1.
[note: last cancellation is asserted without showing that T(χ)^(r^ω*k_N) has order dividing r modulo N; (4.5) only directly controls its t_N-th power.]

### [p. 12] §5. Pseudopowers and r-probable primes

5.1. Assume odd prime r; χ=χ_q fixed order-r character modulo q.

Definition 5.1. Mr,x w.r.t. Sr,x is least positive M satisfying:
1. M not an integer r-th power.
2. ν_r(M^(r-1)-1)>=2.
3. χ_q(M)=1 for every q in Sr,x.
4. [p. 13] (M,q)=1 if q !≡1 (mod r) and q<=x.
- Equivalence to computable definition intended via Proposition 3.1(4); see note to Definition 2.5.

Lemma 5.2. If N is an Euler r-probable prime for every q in Sr,x and violates condition (2) or (3) of Definition 5.1, then ν_r(P^(r-1)-1)>=ν_r(N^(r-1)-1) for every prime P|N.
- Deduction available from [5, Corollary 9.1.15, Proposition 9.1.17].
- If (2) fails, ν_r(M^(r-1)-1)=1, so trivial <= Fermat. [note: proof prints M in place of N here.]
- Otherwise some q in Sr,x has T(χ_q)^((N^(r-1)-1)/r)≡χ_q(N)!=1 (mod P).
- Set s=ν_r(N^(r-1)-1), prime ideal 𝒫 of Z[ζ_r] above P. T(χ_q)^((N^(r-1)-1)/r^s) has order r^s in (Z[ζ_r]/𝒫)* <= preceding congruence and χ_q(N) of order r.
- r^s | P^(r-1)-1 <= residue-field multiplicative order.

### [p. 13] §5.2. The main theorem

Proposition 5.3. Let N<Mr,x be an Euler r-probable prime for every prime in Sr,x, not a perfect power; let P,Q be any prime divisors of N. With a_M from Definition 4.6:
1. ν_r(N^(r-1)-1)=ν_r(P^(r-1)-1).
2. χ_q(P)^a_N=χ_q(N)^a_P for every q in Sr,x.
3. χ_q(P)^a_Q=χ_q(Q)^a_P for every q in Sr,x.
- N<Mr,x implies failure of (2) or (3) of Definition 5.1 (as asserted in paper); ν_r(P^(r-1)-1)>=ν_r(N^(r-1)-1) <= Lemma 5.2.
- τ(χ_q)^(N^(r-1)-1)≡χ_q(N) (mod N), τ(χ_q)^(P^(r-1)-1)≡χ_q(P) (mod P) <= (4.1), N hypothesis and P prime. Both hold mod P.
- Let s=ν_r(N^(r-1)-1), b_P=(P^(r-1)-1)/r^s in Z <= Lemma 5.2; (N^(r-1)-1)/(P^(r-1)-1)=a_N/b_P.
(5.1) χ_q(N)^b_P=χ_q(P)^a_N <= raise congruences to b_P,a_N respectively and identify roots of unity.
- If ν_r(P^(r-1)-1)=1, then ν_r(N^(r-1)-1)=1 and b_P=a_P.
- Otherwise ν_r(P^(r-1)-1)>=2; P<Mr,x implies χ_q(P)!=1 for some q in Sr,x.
- [p. 14] χ_q(P)^a_N!=1 since r does not divide a_N, so χ_q(N)^b_P!=1 <= (5.1).
- r does not divide b_P, hence b_P=a_P; (1) holds and (2) follows from (5.1).
- χ_q(P)^a_N=χ_q(N)^a_P and χ_q(Q)^a_N=χ_q(N)^a_Q; raise to a_Q and a_P respectively, cancel a_N modulo r => (3).
[note: both applications of the minimum Mr,x in this proof need the coprimality condition (4) of Definition 5.1; the paper does not explicitly check it for N or P.]

Theorem 5.4. If N<Mr,x^(2/r) and N is not prime or a perfect power, then N fails to be an Euler r-probable prime w.r.t. Sr,x.
- Assume N passes every base; choose distinct primes P,Q|N, Q<sqrt(N) without loss of generality.
- For arbitrary q in Sr,x, χ_q(P)^a_Q=χ_q(Q)^a_P <= Proposition 5.3.
- Let t≡a_P*a_Q^(-1) (mod r), 1<=t<r. Then χ_q(P)=χ_q(Q^t). Put M=P*Q^(r-t).
- M=P*Q*Q^(r-t-1)<N*(sqrt(N))^(r-2)=N^(r/2)<(Mr,x^(2/r))^(r/2)=Mr,x. [note: first strict inequality is printed; equality in the bound may occur in special cases, while the final strict bound follows from hypothesis.]
- χ_q(M)=χ_q(P)χ_q(Q)^(r-t)=χ_q(Q)^tχ_q(Q)^(r-t)=χ_q(Q)^r=1 for every q in Sr,x.
- If ν_r(N^(r-1)-1)=i then ν_r(P^(r-1)-1)=i for every P|N <= Proposition 5.3.
- e_M(i)=e_(P*Q^(r-t))(i)≡e_P(i)+e_(Q^(r-t))(i)≡e_P(i)+(r-t)e_Q(i) (mod r) <= Lemma 4.5.
- e_M(i)≡e_P(i)-t*e_Q(i)≡0 (mod r) <= t≡a_P*a_Q^(-1)≡e_P(i)*e_Q(i)^(-1) (mod r).
- ν_r(M^(r-1)-1)>=2 <= i>=1.
- M<Mr,x and M not an r-th power, contradicting both previous properties <= Definition 5.1.
[note: the final invocation of Definition 5.1 also requires its condition (4); it is not established explicitly in the printed argument.]

### [p. 14] §5.3. A more practical version

Exponents (N^(r-1)-1)/r and (N^f-1)/r of Definitions 4.1, 4.2 can be large; (4.2) is feasible only for f=1 or 2, according to the paper. For larger f use Proposition 5.5 (variants in [1,6,5,4,11]). The source condition (3.1) requires the impractical ring Z[ζ_r,ζ_q].

[p. 15] Proposition 5.5. If (N,qr)=1, the following three statements are equivalent:
1. (3.1), namely τ(χ)^N≡τ(χ^N)χ(N)^(-N) (mod N).
2. Let s<r with N≡s (mod r); put J(s,χ)=τ(χ)^s/τ(χ^s). Then J(s,χ)T(χ)^((N-s)/r)≡χ(N)^(-s) (mod N). In particular J(s,χ)=prod_(i=1..s-1) j(χ,χ^i) in Z[ζ_r].
3. Let 1<=s<=r/2 such that N≡±s (mod r). If N≡s set N*=N, ε(N*)=0; if N≡-s set N*=-N, ε(N*)=1. With J as before,
q^ε(N*)*J(s,χ)*T(χ)^((N*-s)/r)≡χ(-1)χ(N*)^(-s) (mod N).
[note: (3) as printed has χ(-1) on the RHS also for N*=N; for odd r it equals 1.]
- J(s,χ)=τ(χ)^s/τ(χ^s)=prod_(i=1..s-1) j(χ,χ^i) in Z[ζ_r] <= induction using Proposition 3.3(2), [7, Proposition 8.3.3].
- (1)<=> (2) <= N≡s (mod r), Definition 3.5 and J.
- For (2)<=> (3), only N≡-s (mod r), N*=-N<0 needs consideration.
- τ(χ)^(-1)=χ(-1)τ(χ^(-1))/q <= Proposition 3.3; also holds for χ^s.
- Substitute into previous condition => (3).
- Ring for (1) is Z[ζ_r,ζ_q]; for (2) and (3), Z[ζ_r].
- Apply β=1-σ_(-1) to (3) and rearrange to obtain practical condition
(5.2) (T(χ)/bar(T(χ)))^((N*-s)/r) ≡ χ(N*)^(2s) * prod_(i=1..s-1) j(χ,χ^i)/bar(j(χ,χ^i)) (mod N).
[note: the printed Jacobi-sum quotient is j/bar(j); applying β to the displayed (3) and solving for T/bar(T) appears to require the reciprocal and opposite character exponent. The printed (5.2) is retained.]
- r=3 => s=1, empty product; paper states that (5.2) reduces immediately to Eisenstein condition (2.1).
- See Computations for cost and suggested improvement.

### [p. 16] §6. Growth-rate estimate

Relative efficiency criterion: pseudocube test is better than pseudosquare test only if
(6.1) M3,q_n^(2/3)>Lpn,
q_n nth prime ≡1 (mod 3); [3] predicts this for large n heuristically.
- Pseudosquare test uses all primes <=p, smallest p=p_n with N<Lpn.
- r-th cyclotomic test uses primes q≡1 (mod r) with q<=p, smallest p=q_n with N<Mr,q_n^(2/r) <= Theorem 5.4.
- Hence general necessary criterion for superiority:
(6.2) Mr,q_n^(2/r)>Lpn.
- [10] conjectures
(6.3) Lpn≈c_1*2^n*log(p_n)
from equidistribution of solutions of
(6.4) x≡1 (mod 8), (x|p_i)=1 (i=1,2,...,n)
in 0<x<8*p_2*p_3*...*p_n.
- Analogously, using Proposition 3.1(4) (printed as “Proposition 4”) and Definition 5.1, assume solutions of
(6.5) x^(r-1)≡1 (mod r^2), x^((q_i-1)/r)≡1 (mod q_i) (i=1,2,...,n)
equidistributed in 0<x<r*q_1*q_2*...*q_n.
- Mr,q_n≈r^2*prod_(i=1..n) q_i/S, where S number of solutions of (6.5) (division by S applies to whole product in the subsequent derivation).
- [p. 17] S=(r-1)*prod_(i=1..n) ((q_i-1)/r).
- Mr,q_n≈r^(n+1)*prod_(i=1..n) q_i/(q_i-1) (as printed).
- Mertens' theorem in arithmetic progressions: prod_(p_i<=q_n, p_i≡1 mod r)(1-1/p_i)≈c*(log q_n)^(-1/(r-1)), constant c depends only on r; c and error term explicit [19].
(6.6) Mr,q_n≈c_2*r^n*(log_n)^(r-1), c_2 depends only on r (printed).
- By (6.3),(6.6), Mr,q_n^(2/r)/Lpn≈(c_2^(2/r)*r^(2n/r)*(log q_n)^(2(r-1)/r))/(c_1*2^n*log p_n).
- Dominant term (r^(2/r)/2)^n; r^(2/r)<2 for every r>3, r^(2/r)>2 for r=3.
- Conjecture. Under same heuristic estimates (6.4),(6.5), Mr,q_n^(2/r)>Lpn for sufficiently large n only for r=3.
[note: (6.5) uses modulus r^2 but the printed region uses r; the displayed substitution for S drops a factor r/(r-1) (constant in n); (6.6) prints log with subscript n and exponent r-1 although the displayed Mertens estimate has reciprocal exponent. The ratio uses log q_n. No correction made. The estimate also does not explicitly account for condition (4) of Definition 5.1 or exclusion of true powers.]

## Computations

[p. 3] Pseudosquares computed using congruences (1),(2) of their definition with numerical sieving device CASSIE ([20], implementing [2]); all x<367 computed as of the paper. Heuristic M2,x≈2^π(x) suggests O((log n)^3) primality test, supported by data then available [20]. [p. 1] Abstract reports heuristic supported for numbers up to 2^80 and gives deterministic time O((log N)^(3+o(1))) conditionally. [p. 2] Rabin strong probable-prime bound as above; paper mentions use of at least 50 random bases in cryptography at that time. No new pseudopower enumeration table, running times or experimental range beyond cited results are supplied.

[p. 9] T(χ) evaluation: [18, §11.1]. Euler r-probable-prime condition uses Z[ζ_r] rather than Z[ζ_r,ζ_q]. Strong variant uses exponent (N^f-1)/r rather than (N^(r-1)-1)/r and gcd of coefficients. [p. 14] For f>2 use §5.3. [p. 15] In (5.2) the left modular exponentiation dominates time; RHS computes s-1 distinct Jacobi sums and multiplies 2s of these; large q may make sum calculation costly. [p. 16] More efficient approaches in [4,5] need only one Jacobi sum for RHS. No measured times given.

## Remarks

[p. 3] In Theorem C, condition (5) is expected to hold but unproved for prime N<B*M2,x with B>1. B=1 yields Theorem 1.1. [p. 11] No analogous group-ring exponent ρ yielding ω=0 for r>3 is apparent. [pp. 16–17] Actual growth rates of pseudosquares, pseudocubes and general pseudopowers unknown; comparison is heuristic, not a proved advantage or disadvantage. The conjecture and discrepancies in the printed derivation are recorded in §6.

## Cites

[p. 1–17] Argument references (paper's numbering; p. 18 is bibliography/affiliations only):
- [1] Adleman, Pomerance, Rumely 1983: APR cyclotomy primality test and variants of §5.3.
- [2] Bernstein 1996: doubly focused enumeration underlying CASSIE.
- [3] Berrizbeitia, Müller, Williams 2004: pseudocubes, Theorem 2.4, strong cubic pseudoprime and comparison (6.1).
- [4] Bosma, van der Hulst 1990: cyclotomy test variants, one-Jacobi-sum implementation.
- [5] Cohen 1990: group ring, Propositions 9.1.7–8, Corollary 9.1.15, Proposition 9.1.17, faster cyclotomy conditions.
- [6] Cohen, Lenstra 1984: APR/Jacobi sums, §5.3 variants.
- [7] Ireland, Rosen 1990: cubic supplementary laws Ex. 19 p. 135, character/Gauss/Jacobi identities, Proposition 8.3.3.
- [8] Lenstra 1981: strong condition construction and Proposition 5.3.
- [10] Lukes, Patterson, Williams 1996: Theorem C; conjectural growth (6.3)–(6.4).
- [11] Mihailescu 1998: §5.3 variants.
- [12] Miller 1975: W(b) property.
- [13] Rabin 1976; [14] Rabin 1980: witness bound.
- [15] Robinson 1957: Euler criterion primality test.
- [16] Solovay, Strassen 1977: Euler probabilistic test.
- [17] Williams 1978: Selfridge characterization, Theorems A and B.
- [18] Williams 1998: Theorem 16.2.6 proof, §11.1 evaluation of T, Lemma 17.2.3 on roots of unity.
- [19] Williams 1974: Mertens in arithmetic progressions.
- [20] Wooding, Williams 2006: CASSIE pseudosquare computations, empirical growth.
