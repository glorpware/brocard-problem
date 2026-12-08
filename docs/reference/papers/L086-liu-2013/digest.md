L086 | pp 1-110 of 110 | done

# Brocard's problem and variations

## Results

[p. 7] §1.2. Brocard's problem: finiteness of the integer solutions (n,x) of n!+1=x^2. The known positive solutions are 4!+1=5^2, 5!+1=11^2 and 7!+1=71^2.

[p. 13] §1.4. Preliminary results (quoted without proof).
- Lemma 1.1 (Linnik's theorem) [22][23]. If a+nb, n∈N, is an arithmetic progression with (a,b)=1, its least prime p satisfies p<b^L, L=5.5.
- Theorem 1.2 (Dirichlet's prime number theorem) [9]. If a,b>0 are integers, (a,b)=1, there are infinitely many primes p=a+nb, n∈N.
- Theorem 1.3 (Chinese remainder theorem) [18]. If m_1,...,m_n are pairwise coprime positive integers, for any residues r_1,...,r_n there is x with 0<=x<m_1*...*m_n and x ≡ r_i (mod m_i) for all 1<=i<=n.
- Theorem 1.4 (Brun–Titchmarsh theorem) [19]. For all b<x, π(x;a,b)=|{p<=x:p ≡ a (mod b)}|<=2x/(φ(b) log(x/b)).
- Theorem 1.5 (Abel's identity) [1]. For any arithmetical function a(n), A(x)=sum_(n<=x) a(n), A(x)=0 for x<1. If f has continuous derivative on [y,x], 0<y<x, then sum_(y<n<=x) a(n)f(n)=A(x)f(x)-A(y)f(y)-int_y^x A(t)f'(t) dt.

[p. 14] §1.4 continued.
- Lemma 1.6 [19]. For fixed b>0, sum_(p<=x,p≡a mod b) log p/p = log x/φ(b)+O_b(1), with O_b(1)=C*g(b), C constant, g(b) some function of b.
- Proposition 1.7. R(n) is multiplicative and R(n)R(m)=R(nm)R((n,m)); R(a)=prod_(p|a) p is the largest square-free divisor of a.
- Theorem 1.8 (Möbius inversion formula) [1]. For completely multiplicative α, G(x)=sum_(n<=x) α(n)F(x/n) iff F(x)=sum_(n<=x) μ(n)α(n)G(x/n).
- Theorem 1.9 (Partial summation) [27]. For arithmetic functions f(n),g(n), let F(x)=sum_(n<=x) f(n). For nonnegative integers a<b, sum_(n=a+1..b) f(n)g(n)=F(b)g(b)-F(a)g(a+1)-sum_(n=a+1..b-1) F(n)(g(n+1)-g(n)). In particular, if x>=2 and g(t) is continuously differentiable on [1,x], sum_(n<=x) f(n)g(n)=F(x)g(x)-int_1^x F(t)g'(t) dt.
- ABC Conjecture [28][25]. For every ε>0 there exists K_ε>0 depending only on ε such that for relatively prime nonzero integers a,b,c with a+b=c, max(|a|,|b|,|c|)<=K_ε R(abc)^(1+ε).

[p. 15] Szpiro's Conjecture [33][34]. There exists s>0 such that for relatively prime nonzero integers a,b,c with a+b=c, |abc|<=R(abc)^s.

[p. 16] §2.2. Proposition 2.1. For integers a,b, m=(a,b)=prod_(i=1..I) p_i^β_i a positive integer in prime factorization, n! = ax+by has a solution for all n>=max{p_i β_i:1<=i<=I}.

[p. 17] §2.3. Lemma 2.2 [35]. For all odd primes p, n(p)<p^(1/(2 sqrt(e)))(log p)^2, where n(p) is the least positive quadratic nonresidue of p; n(p)>1 and is prime.

[p. 19] Lemma 2.3. For N>1 natural and not a square, the least odd prime p with (N|p)=-1 is less than f(N):=(4N)^L.

[p. 21] Lemma 2.4 [32]. For square-free integer N, except for finitely many exceptions, there is an odd prime p<(4N)^0.45 with (N|p)=-1.

[p. 21] Definition. For A a positive integer, sf(A) is the product of primes dividing A to odd powers (1 if A=1). A=sf(A)*□.

[p. 22] Proposition 2.5. Let A∈N be nonsquare. The equation n!=x^2-A has at most finitely many solutions; every solution satisfies n<=(4*sf(A))^0.45, other than finitely many exceptions in which n<=(4*sf(A))^0.45. [note: both exponents are 0.45 in the source; Lemma 2.3 instead uses L=5.5.]

[p. 23] §3.1. Theorem 3.1 [13]. For fixed odd prime p>2 and coprime integers x,y with max{|x|,|y|}>1, n!=x^p+y^p has at most finitely many solutions.

[p. 24] §3.2. Theorem 3.2 [19]. For coprime positive integers a,b with b>1 and least prime p_(a,b) congruent to a modulo b,
sum_(p<=x,p≡a mod b) 1/p ≪ 1/p_(a,b)+O(loglog x/φ(b)),
uniformly for x>=3 and 1<=a<b.

[p. 26] Lemma 3.3. For odd prime p and coprime integers x,y with max{|x|,|y|}>1, if p|x-y then ν_p((x^n-y^n)/(x-y))=ν_p(n).

[p. 27] Lemma 3.4. Let p be any prime. If x,y are coprime integers and (x^p-y^p)/(x-y)=δm, where δ∈{1,p}, then for every prime q|m, q ≡ 1 (mod p). [note: the proof uses δ chosen so that p does not divide m; Lemma 3.3 was only stated for odd primes.]

[p. 32] §3.3. Corollary 3.5. For any positive odd m and coprime integers x,y with max{|x|,|y|}>1, n!=x^m+y^m has at most finitely many solutions. [note: m=1 is not excluded in the statement.]

[p. 32] Corollary 3.6. For positive integer m with an odd prime factor and coprime integers x,y with max{|x|,|y|}>1, n!=x^(2m)±y^(2m) has at most finitely many solutions.

[p. 33] §3.4.2 (unnumbered results). n!=x^2-y^2, |x|>|y|>0, has no solution for n=1,2,3 and has solutions for every n>=4. An even positive integer is a difference of two positive integer squares iff it is divisible by 4 and >=8. The source also claims this representation for all odd positive integers [note: 1 is excluded by the preceding argument with positive squares].

[p. 34] §3.4.3. Lemma 3.7 [17]. A number s is representable as the sum of three squares iff s != 4^e(8k+7) for any e>=0, k>=0.

[p. 35] Lemma 3.8. For n>=2, binom(3*2^(n+1),3*2^n) is 4 times an odd number.

[p. 36] Theorem 3.9. Infinitely many factorials cannot be expressed as a sum of three integer squares; in particular m! for m=3*2^n, n>=2.

[p. 38] §3.4.4. Lemma 3.10 [14]. A positive integer N is not representable as the sum of two squares iff its standard prime factorization includes a prime p≡3 (mod 4) with odd exponent.

[p. 38] Lemma 3.11 [24]. For n>=118, n<p<4n/3 contains a prime of each form 12m+1, 12m+5, 12m+7, 12m+11 (one in each of the φ(12)=4 reduced classes mod 12).

[p. 39] Theorem 3.12. The only factorials representable as sums of two integer squares are 1!=1^2+0^2, 2!=1^2+1^2 and 6!=12^2+24^2.

[p. 39] Corollary 3.13. n!-A^2=x^2 has exactly three solutions {x,A}. [note: signs and interchange of the squares are not specified; the subsection uses nonnegative squares.]

[p. 40] §3.5. Lemma 3.14. For R(a,m)=(1+a)(1+2a)...(1+(m-1)a), a>=1, ν_p(R(a,m))>=ν_p(m!) if p does not divide a, and ν_p(R(a,m))=0 if p|a.

[p. 46–47] §3.5.1. Lemma 3.15. Let T(n,a)=prod_(q≡1 mod a) q^α_q(n) and A_a=a prod_(p|a) p^(1/(p-1)), n,a positive integers >1. For q_0 the least prime of the form ak+1,
T(n,a)<=A_a^((n/(a-1))(log(n/q_0)+1)).
[note: statement does not restrict n>=q_0, whereas the proof uses the harmonic bound with x=n/q_0.]

[p. 48–49] §3.6.1 (unnumbered result). n!=x^8-y^8, (x,y)=1, has no solutions.

[p. 49–50] §3.6.2 (unnumbered result). n!=x^3-1, x>1, has no solutions.

[p. 52] §4.2. Theorem 4.1 (Mason) [37]. If polynomials a(x),b(x),c(x) have no common factors and a(x)+b(x)=c(x), max{deg(a),deg(b),deg(c)}<=deg(rad(abc))-1, where rad(f) is a polynomial of minimum degree with the same roots as f, so its degree is the number of distinct roots of f. [note: no nonconstant-polynomial hypothesis appears in the source.]

[p. 52] §4.3. Definition. R(n)=prod_(p|n)p, the largest square-free divisor (square-free core), R(1)=1.
Definition. q(a,b,c)=log(c)/log(R(abc)), the quality of (a,b,c). ABC Conjecture (quality formulation): for every ε>0, only finitely many triples of coprime positive integers a,b,c with a+b=c have q(a,b,c)>1+ε. Infinitely many such triples have q>1.

[p. 53] Theorem 4.2 (Asymptotic Fermat Theorem) [27]. There exists n_0∈N such that for every n>=n_0, x^n+y^n=z^n has no solutions with gcd(x,y,z)=1. [note: positive x,y,z implicit in proof.]
Theorem 4.3 [27]. ABC implies the Asymptotic Fermat Theorem.

[p. 54] Theorem 4.4 (Catalan Conjecture) [7]. The only natural-number solution of x^m-y^n=1, x,m,y,n>1, is x=3, a=2, y=2, b=3, i.e. 3^2-2^3=1. [note: a,b in the statement refer to exponents m,n.]
Theorem 4.5 [27]. ABC implies the Catalan equation has only finitely many solutions.

[p. 55] §4.4. Proposition 4.6 [29]. If Szpiro's conjecture holds, n!+1=m^2 has only finitely many solutions.

[p. 56] Proposition 4.7 [21]. For P(X)∈Z[X] of degree d>=2, assuming ABC, P(x)=n! has only finitely many solutions (x,n) (integer x,n, n>0 as stated immediately before the proposition).

[p. 62–63] §5.1. Erdős–Obláth [13] exclude n!=x^4-y^4 for sufficiently large n by a prime-distribution argument; Pollack–Shapiro [30] exclude every positive-integer solution of n!=x^4-1 (proved in §5.4).
[p. 65] Lemma 5.1. Define Q(x) by (5.3.2). For all x>=10^4, Q(x)/x<=4/π^2+0.0075=β.
[p. 67] Lemma 5.2. For any real x>=1, |sum_(n<=x) χ(n)/n-L1|<1/x.
[p. 68] Lemma 5.3. For all x>=10^4, L1 sum_(n<=x) χ(n)μ(n)/n>=1-β, β from (5.3.3).
[p. 70] Lemma 5.4. For all integers x>=10^4, (1/x)sum_(n<=x,(n,2)=1)|μ(n)|log(x/n)<=β+0.0075.
[p. 71] Lemma 5.5. M=sum_(n=1..inf) χ(n)log n/n converges and |M-sum_(n<=x) χ(n)log n/n|<log x/x for all real x>=e.
[p. 71] Lemma 5.6. For all integers x>=e*10^4, sum_(n<=x) Λ(n)χ(n)/n<=0.277.
[p. 73] Lemma 5.7. For all integers x>=e*10^4, 2 sum_(n<=x,n≡1 mod 4) Λ(n)/n<=sum_(n<=x) Λ(n)/n-0.41609.
[p. 74] Lemma 5.8. For all integers x>=e*10^4, 2 sum_(n<=x,n≡1 mod 4) Λ(n)/n<=(1/x)sum_(n<=x){x/n}Λ(n)+log(x!)/x-0.41609.
[p. 75] Lemma 5.9. If n!+1=x^4 and n>=e*10^4, (1/n)sum_(m<=n){n/m}Λ(m)>=0.854.
[p. 77–81] §5.4. n!=x^4-1 has no solutions in positive integers, by excluding n>=27182.8 analytically and n<=27182 computationally and by hand.
[p. 82] Lemma 5.10. If odd prime p divides x^4+1, p≡1 (mod 8).
[p. 82] Theorem 5.11. n!=x^8-1 has no solutions in positive integers (n,x).
[p. 83–84] Author concludes from the literature reviewed that n!+1=x^m has no solutions for m>=3, leaving m=2, with at least three solutions.

[p. 86] Example 6.1. P(x)=x^2-3: P(x)=n! has finitely many solutions, only (3,3) in the indicated positive-integer range.
[p. 87] Theorem 6.1 [2]. If P∈Z[X] irreducible over Q and deg P>=2, P(x)=n! has only finitely many solutions.
[p. 89] Example 6.2. n!=x(x^2+1) has finitely many solutions.
[p. 90] Theorem 6.2 [2]. Let Q∈Z[x] be any factor of P, S(Q)={p:Q(x)≡0 (mod p) has a solution} ⊆ P (set of primes). If d(S(Q))<deg Q/deg P, then P(x)=n! has only finitely many solutions.
[p. 93] §6.3.2 (unnumbered result). If P is divisible by Φ_m and deg P<φ(m)^2, P(x)=n! has finitely many solutions. For P=x^m-1 this gives finiteness if m<φ(m)^2; only m=1,2,4,6 fail that inequality, and m=6 follows by a different factor.

[p. 93–95] Example 6.3. n!=x(x+3) has no positive integer solutions for n<10^6 (Mathematica factorization check); conjecture: no solutions. Separate argument for n=19.
[p. 95–96] Example 6.4. Numerical exploration suggests n!=x(x+1)(x+2) has only the pairs (n,x)=(3,1),(4,2),(5,4),(6,8); not a general theorem.
[p. 96] Definition (digit sum). For integer n>=0, write n=sum_(k>=0)c_k p^k, 0<=c_k<p; δ_p(n)=sum_(k>=0)c_k.
[p. 99] Theorem 6.3. For any integer x>0 and each odd prime p, ν_p(x(x+1)(x+2))=c, c>0, iff at least one of (6.4.20), (6.4.21), (6.4.22) holds, with 0<=q<=p-2:
x≡p^c-2+p^c q (mod p^(c+1)), or x≡p^c-1+p^c q (mod p^(c+1)), or x≡p^c+p^c q (mod p^(c+1)).
[p. 100–105] §6.4.2. CRT-based method excludes solutions of (6.4.11) for n=10 and n=15 using the least positive x satisfying the selected valuation constraints. Author conjectures the same method suffices for every n>=7, but does not prove that assertion (acknowledged on p. 106).

## Notation

[p. 11] §1.3. N positive integers; Z[X] integer-coefficient polynomials; (a_1,...,a_n) gcd; (a|n) Jacobi symbol; binom(a,b) binomial coefficient; O,o big/little O; B Mertens constant; □ arbitrary square; f(x) ≪ g(x) asymptotic upper bound; floor(x), {x}, ceil(x) integer part, fractional part, ceiling; sf(A) square-free part of A.

[p. 12] ν_p(n) exact exponent of p in n; p^a || b exact divisibility; α_p(n)=α_p=sum_(j>=1) floor(n/p^j), exponent of p in n!; π(n) prime-counting function (sum_(p<=x) 1 in the source); π(n;a,b) counts p<=n with p≡a (mod b); p_(a,b) smallest prime congruent to a modulo b; n(q) least positive quadratic nonresidue of q; χ Dirichlet character; φ(n)=n prod_(p|n)(1-1/p); μ(n) Möbius function; R(n)=prod_(p|n) p; rad(f) polynomial of minimum degree, deg(rad(f)) number of distinct roots of f; ψ(x)=sum_(p^α<=x) log p=sum_(m<=x) Λ(m); L(s,χ)=sum_(n=1..inf) χ(n)/n^s; q(a,b,c)=log c/log R(abc).
T(n,a,b)=prod_(q≡b mod a) q^α_q(n). [note: the accompanying description says q≡a mod b, reversing a,b.]
(1.a) sum_(p<=x) 1/p=loglog x+B+O(1/log x) (Mertens formula).
[p. 13] Λ(n)=log p if n=p^k for prime p and integer k>=1, 0 otherwise.

[p. 39–46] R(a,m)=prod_(k=1..m-1)(1+ka), a>=1 (distinct from one-argument radical R(n)); v_r(m,p)=number of j specified in Lemma 3.14. P(m,a)=(prod_(p|a) p^floor((m-1)/(p-1)))*R(a,m)/m!, m positive. For (a,b)=1, 0<b<a, T(n,a,b)=prod_(q≡b mod a) q^α_q(n); T(n,a)=T(n,a,1). Ψ(x,a,b)=prod_(r>=1) prod_(q≡b mod a,q<=x^(1/r))q; Ψ(x,a)=Ψ(x,a,1). A_a=a prod_(p|a)p^(1/(p-1)); Q(m,a)=prod_(r>=1)prod_(q≡1 mod a,m^(1/r)<q<(ma+1)^(1/r))q. All q,p in these products prime; q_0 least prime ≡1 mod a.

[p. 52] R(n), q(a,b,c), rad(f) as previously defined; q is quality, not a prime in the abc discussion.

[p. 56–61] P(X)=a_0 X^d+a_1 X^(d-1)+...+a_d; c=d^d a_0^(d-1); y=a_0 dx; b_i=d^i a_0^(i-1)a_i; z=y+a_1; Q(X)=X^d+c_2 X^(d-2)+...+c_d. C_i (i=1,2,...) positive constants depending directly or indirectly only on coefficients a_i. Q_1=Q-X^d, j largest i with c_i!=0, Q_2=Q_1/X^(d-j), D=gcd(z^j,Q_2(z)).

[p. 63–64] §5.2. Dirichlet character χ:Z->C is completely multiplicative of fixed modulus k>1, χ(n)=0 when (n,k)!=1, |χ(n)|=1 otherwise, and χ(n+k)=χ(n). Dirichlet L(s,χ)=sum_(n>=1) χ(n)/n^s for Re(s)>1. In Chapter 5 use k=4 and real χ, with χ(n)=0 for even n, 1 for n≡1 mod 4, -1 for n≡3 mod 4.
(5.2.1) L1=sum_n χ(n)/n=π/4.
[p. 65] Q(x)=sum_(n<=x,(n,2)=1)|μ(n)|; β=4/π^2+0.0075; {z}=z-floor(z).
[p. 71] M=sum_(n>=1)χ(n)log n/n.
[p. 75] α_p=ν_p(n!); Λ(m) von Mangoldt function as above.
[p. 78] ψ(x)=sum_(p^α<=x)log p=sum_(m<=x)Λ(m).
[p. 90–91] P denotes either polynomial or set of primes in source notation; S(Q)={p:Q(x)≡0 (mod p) soluble}, π(x,A)=#primes<=x in A.
(6.3.1) d(A)=lim_(x->inf) π(x,A)/π(x) when limit exists.
ψ_1(N,M)=prod_(p∈M∩P) p^ν_p(N).
[p. 93] Φ_m is the mth cyclotomic polynomial, irreducible over Q with integer coefficients, divides x^m-1 but no x^k-1 for positive k<m; for prime m, Φ_m=1+x+x^2+...+x^(m-1)=sum_(i=0..m-1)x^i.

[p. 96–103] δ_p(n) digit sum to base p (Definition, p. 96); α_p(n)=ν_p(n!)=(n-δ_p(n))/(p-1), p^α_p(n) exact prime power dividing n!. In the second matrix of §6.4.2, P=x(x+1)(x+2), α_p(P)=ν_p(P).

## Proofs

[p. 13] Lemma 1.1, Theorems 1.2–1.5: quoted in §1.4, no proofs supplied.
[p. 14] Lemma 1.6, Proposition 1.7, Theorems 1.8–1.9, ABC Conjecture: stated without proofs in §1.4. The author refers to the derivation of Theorem 3.2 with f(t)=log t/t for Lemma 1.6 (p. 25).
[p. 15] Szpiro's Conjecture: stated, not proved.

[p. 16] §2.2. Proposition 2.1.
- m=(a,b)|n! necessary and sufficient for integer solutions to n!=ax+by; n>=m suffices, so infinitely many solutions.
- (2.1.a) α_(p_i)=sum_(j>=1) floor(n/p_i^j)=floor(n/p_i)+floor(n/p_i^2)+floor(n/p_i^3)+... <= Legendre formula (equality).
- For each i, p_i β_i<=n => β_i<=n/p_i => β_i<=floor(n/p_i)<=α_(p_i) <= integral β_i and (2.1.a).
- β_i<=α_(p_i), hence p_i^β_i<=p_i^α_(p_i), 1<=i<=l (the proof uses l for the final range).
- m=prod_(i=1..I) p_i^β_i | prod_(i=1..I) p_i^α_(p_i) | n! => integer solutions.

[p. 17] §2.3. Lemma 2.2: Vinogradov [35], cited without proof; the examples in Table 2.1 follow.

[p. 19] Lemma 2.3.
- N=ab^2 with a square-free; for odd p not dividing N, (N|p)=(a|p)(b|p)^2=(a|p); reduce to square-free N.
- N=2: p=3 gives (2|3)=(-1)^((3^2-1)/8)=-1; 3<f(2)=16^5.5. [note: f(2) printed as 16^5.5 although the definition gives (4*2)^L.]
- Odd N=p_1...p_l: impose x≡1 (mod p_i), 1<=i<=l-1, and x≡1 (mod 4). CRT gives 0<=x<4p_1...p_(l-1)<=4N<=(4N)^5.5.
- Source writes x≡1 (mod 4p_l p_2...p_(l-1)), (x,4p_1...p_(l-1))=(1,4p_1...p_(l-1))=1, and uses Linnik to obtain prime p with p≡x<(4N)^5.5. [note: the displayed modulus starts with p_l instead of p_1; modulus for the prime congruence is implicit.]
- (p_i|p)=(p|p_i)(-1)^((p_i-1)(p-1)/4)=(p|p_i)=(1|p_i)=1 for 1<=i<=l-1 <= quadratic reciprocity and p≡x≡1 (mod 4).
- Choose n(p_l)<p_l with (n(p_l)|p_l)=-1 <= Lemma 2.2 as invoked by the author.
- [p. 20] Add p≡n(p_l) (mod p_l) to p≡1 (mod p_i), 1<=i<=l-1, p≡1 (mod 4). Then (p_l|p)=(p|p_l)(-1)^((p_l-1)(p-1)/4)=(n(p_l)|p_l)=-1.
- (N|p)=prod_(i=1..l)(p_i|p)=1*(-1)=-1, least such prime p<f(N)=(4N)^L <= joint congruences, CRT and Linnik bound.
- Even N=2p_1...p_l, l>=1. Let I_1={i:p_i≡1 mod 4}, I_3={i:p_i≡3 mod 4}, I_1∪I_3={1,...,l}.
- Joint congruences x≡1 (mod p_i) for i∈I_1, x≡n(p_i) (mod p_i) for i∈I_3, x≡3 (mod 8). (The displayed congruences do not state the index sets, which are indicated by the products below.) Apply CRT.
- (N|p)=(2|p) prod_(i∈I_1)(p_i|p) prod_(i∈I_3)(p_i|p) = (-1)^((p^2-1)/8) prod_(i∈I_1)[(p|p_i)(-1)^((p-1)(p_i-1)/4)] prod_(i∈I_3)[(p|p_i)(-1)^((p-1)(p_i-1)/4)] <= quadratic reciprocity.
- Write p=3+8q_1, p_i=1+4q_2 for I_1, p_i=3+4q_3 for I_3, q_1,q_2,q_3∈N as printed. Thus (N|p)=(-1) prod_(i∈I_1)[(1|p_i)(-1)^((2+8q_1)(4q_2)/4)] prod_(i∈I_3)[(n(p_i)|p_i)(-1)^((2+8q_1)(2+4q_3)/4)].
- [p. 21] Exponents simplify to 2(1+4q_1)q_2 and (1+4q_1)(1+2q_3), respectively; (N|p)=(-1) prod_(i∈I_1)(1*1) prod_(i∈I_3)((-1)*(-1))=-1. [note: the even case ends here without separately writing the Linnik estimate; the modulus of its joint congruences is 8p_1...p_l=4N.]
- For improvement, Granville–Mollin–Williams [15], improved by Trevino [32]; finite exceptions in Lemma 2.4 matter (Table 2.2).

[p. 21] Lemma 2.4: quoted from [32] without proof.
[p. 21] Definition (sf(A)): no proof given.

[p. 22] Proposition 2.5.
- Choose prime p with (A|p)=-1 using Lemma 2.3; source says p<(4*sf(A))^0.45. [note: exponent 0.45 is associated with Lemma 2.4 and its finite exceptions; see repeated exponent in statement.]
- If n>=p then n!=x^2-A implies x^2≡A (mod p), impossible <= (A|p)=-1.
- Necessarily n<p<(4*sf(A))^0.45 in the proof as printed.

[p. 23] Theorem 3.1: statement here; proof in §3.3 below.

[p. 24] §3.2. Theorem 3.2.
- Assume b>=3; b<3 follows from Mertens formula (1.a), B≈0.26 [31].
- For 3<=x<=3b: sum_(p<=x,p≡a mod b) 1/p = 1/p_(a,b)+1/(a+b)+1/(a+2b) < 1/p_(a,b)+1/b+1/(2b) <= 1/p_(a,b)+3/(2φ(b)). [note: the first equality is printed even when some candidates are not counted primes.]
- The source writes the last bound as 1/p_(a,b)+C_1 loglog x/φ(b) ≪ 1/p_(a,b)+O(loglog x/φ(b)), C_1 constant, since φ(b)<=b and loglog 3>0.
- For x>3b set a_n=1 when n is prime >3b and n≡a (mod b), 0 otherwise.
- [p. 25] (3.2.a) A(x)=sum_(n<=x) a_n<=π(x;a,b)<=2x/(φ(b)log(x/b)) <= Theorem 1.4.
- f(t)=1/t. Sum_(p<=x,p≡a mod b) 1/p <= 1/p_(a,b)+sum_(b<p<=x,p≡a mod b)1/p < 1/p_(a,b)+1/b+1/(2b)+sum_(3b<n<=x)a_nf(n).
- Last expression = 1/p_(a,b)+3/(2b)+A(x)/x+int_(3b)^x A(t)/t^2 dt <= Theorem 1.5, A(3b)=0.
- <= 1/p_(a,b)+3/(2b)+2/(φ(b)log(x/b))+int_(3b)^x 2/(φ(b)t log(t/b)) dt <= (3.2.a).
- <= 1/p_(a,b)+(3/2+2/log(x/b))/φ(b)+(1/φ(b))*int_(3b)^x 2/(t log(t/b)) dt <= 1/p_(a,b)+(3/2+2/log 3)/φ(b)+(1/φ(b))*int_(3b)^x 2/(t log(t/b)) dt <= x>3b.
- = 1/p_(a,b)+C_2/φ(b)+(C_3/φ(b))*int_(3b)^x 1/(t log(t/b)) dt ≪ 1/p_(a,b)+O(1/φ(b))+O((1/φ(b))*int_(3b)^x 1/(t log(t/b)) dt), constants C_2,C_3.
- Substitute u=t/b, dt=b du: int_(3b)^x 1/(t log(t/b)) dt=int_3^(x/b) 1/(u log u) du=loglog(x/b)-log(log 3)<loglog(x/b)<loglog x.
- Hence ≪1/p_(a,b)+O(loglog x/φ(b)), both ranges.
- The author says repeating derivation with f(t)=log t/t gives Lemma 1.6. [note: no derivation of the asymptotic equality in Lemma 1.6 supplied here.]

[p. 26] Lemma 3.3.
- Suppose p>=3, p does not divide xy, p|x-y, x=y+kp^e, p does not divide k. (Coprimality excludes p|xy.)
- x^p=y^p+binom(p,1)y^(p-1)kp^e+binom(p,2)y^(p-2)k^2p^(2e)+...+k^p p^(pe) <= binomial expansion.
- For 1<=j<=p-1, p|binom(p,j), ν_p(binom(p,j))>=1 and ν_p(binom(p,j)y^(p-j)k^jp^(ej))>=1+ej. Last term has valuation pe.
- ν_p(x^p-y^p)=e+1; repeat, writing x^p=y^p+k_1p^(e+1), to obtain ν_p(x^(p^2)-y^(p^2))=e+2, and by induction ν_p(x^(p^r)-y^(p^r))=e+r.
- n=mp^r, p does not divide m. Let x_1=x^m, y_1=y^m.
- (x-y,(x^m-y^m)/(x-y))=(x-y,k_2(x-y)+my^(m-1))=(x-y,m)|m; p|x-y but p does not divide m => p does not divide (x^m-y^m)/(x-y).
- ν_p((x^m-y^m)/(x-y))=0; e=ν_p(x-y)=ν_p(x_1-y_1)=ν_p(x^m-y^m)>=1.
- ν_p(x_1^(p^r)-y_1^(p^r))=e+r <= induction above.
- [p. 27] ν_p((x^n-y^n)/(x-y))=ν_p((x_1^(p^r)-y_1^(p^r))/(x-y))=(e+r)-e=r=ν_p(n).

[p. 27] Lemma 3.4.
- Let h=(x^p-y^p)/(x-y). If p|x-y, x=y+kp^e, (p,k)=1; ν_p(h)=ν_p(p)=1 <= Lemma 3.3. Hence h=pm, p does not divide m.
- If p does not divide x-y, a=xy^(-1) not ≡1 (mod p). Suppose p|h, so p|x^p-y^p and a^p≡1 (mod p). Its multiplicative order e>1 divides prime p => e=p|p-1, impossible. Thus p does not divide h.
- (3.4.a) h=δm with p not dividing m, δ=1 iff p does not divide x-y, δ=p iff p|x-y.
- For prime q|m, if q|x-y then ν_q(h)=ν_q(p)=0 by Lemma 3.3 and (p,q)=1, contradicting ν_q(δm)>=1. So q does not divide x-y.
- [p. 28] q|x^p-y^p => (xy^(-1))^p≡1 (mod q), order e>1, hence e=p|q-1 => q≡1 (mod p). [note: the argument invokes Lemma 3.3 for q, which was stated only for odd primes.]

[p. 28] §3.3. Proof of Theorem 3.1.
- Assume |x|>|y|; n!>0 => x>0. For every prime q<=n, (x,q)=(y,q)=1 <= (x,y)=1 and n!=x^p+y^p. Hence x>=n+1 and x,y odd as stated.
- y>0: n^n>n!>x^p>=(n+1)^p.
- y<0: n^n>n!=x^p-|y|^p=(x-|y|)(x^(p-1)+x^(p-2)|y|+...+|y|^(p-1))>x^(p-1)>=(n+1)^(p-1).
- In both cases p<n. [note: the strict inequalities are printed for these two sign cases only.]
- (3.3.1) x^p+y^p=(x+y)((x^p+y^p)/(x+y)).
- (x^p+y^p)/(x+y)=δm, δ∈{1,p}, all prime q|m satisfy q≡1 (mod p) <= Lemma 3.4 with -y.
- y>0: m=(x^p+y^p)/(δ(x+y))>x^p/(δ(2x))>=x^p/(2xp)=x^(p-1)/(2p).
- y<0: m=(1/δ)*((x^p-|y|^p)/(x-|y|))=(1/δ)(x^(p-1)+x^(p-2)|y|+...+|y|^(p-1))>x^(p-1)/δ>=x^(p-1)/p>x^(p-1)/(2p).
- (3.3.2) m>x^(p-1)/(2p)=2x^(p-1)/(4p)=2(x^p)^((p-1)/p)/(4p)>(2x^p)^((p-1)/p)/(4p)>(n!)^((p-1)/p)/(4p) <= n!<2x^p.
- [p. 29] Let M be largest divisor of n! having only prime factors q≡1 (mod p). m|M => M>=m>(n!)^((p-1)/p)/(4p).
- (3.3.3) log M>((p-1)/p) log(n!)-log(4p)>((p-1)/p)n log(n/e)-log(4p) <= Stirling n!>(n/e)^n for all n>=1.
- Exponent of q in n!: floor(n/q)+floor(n/q^2)+...<n sum_(i>=1)1/q^i=n/(q-1).
- M<prod_(q<=n,q≡1 mod p) q^(n/(q-1)).
- (3.3.4) log M<n sum_(q<=n,q≡1 mod p) log q/(q-1).
- ((p-1)/p)log n-(p-1)/p-log(4p)/n<sum_(q<=n,q≡1 mod p) log q/(q-1) <= (3.3.3),(3.3.4).
- (3.3.5) ((p-1)/p)log n<=sum_(q<=n,q≡1 mod p) log q/(q-1)+O(1) <= p<n.
- Trivial bound: sum_(q<=n,q≡1 mod p) log q/(q-1) ≪ (log n/p)sum_(t<=n/p)1/t ≪ (log n)^2/p.
- (2/3)log n<=((p-1)/p)log n ≪ (log n)^2/p+O(1).
- [p. 30] 2/3<=C_1 log n/p+C_2/log n, C_1,C_2 constants. Choose n_0 so for n>=n_0, C_2/log n<=1/3; 1/3<=C_1 log n/p => p<=(3C_1)log n, p≪log n.
- Source invokes sum_(p<=x,p≡a mod b) log p/p ≪ A log x/φ(b). For p≪log n obtains sum_(q<=n,q≡1 mod p) log q/q ≪ log n/(2p) and sum_(q<=n,q≡1 mod p) 2 log q/q ≪ log n/p. [note: the needed uniformity as modulus grows is not established by fixed-b Lemma 1.6.]
- sum_(q<=n,q≡1 mod p) log q/(q-1)<=sum_(q<=n,q≡1 mod p) 2 log q/q ≪ log n/p.
- (2/3)log n<=((p-1)/p)log n ≪ log n/p+O(1) <= (3.3.5); divide by log n to get 2/3 ≪ 1/p+O(1)/log n.
- [p. 31] 2/3<=C_3/p+C_4/log n (constants); for n large enough C_4/log n<=1/3 => 1/3<=C_3/p => p<=3C_3, so bounded p.
- By Lemma 1.6, sum_(q<=n,q≡1 mod p) log q/q=log n/(p-1)+O_p(1).
- Source writes sum_(q<=n,q≡1 mod p) log q/(q-1)+C_5=sum_(q<=n,q≡1 mod p) log q/q=log n/(p-1)+C_6 f(p), constants C_5,C_6, some function f(p).
- Thus sum_(q<=n,q≡1 mod p) log q/(q-1)=log n/(p-1)-C_5+C_6 f(p)<=log n/(p-1)-C_5+C_6 max{f(2),f(3),...,f(B)}, where B∈P and p∈{2,3,...,B}.
- Hence sum_(q<=n,q≡1 mod p) log q/(q-1)=log n/(p-1)+O(1), p bounded.
- [p. 32] ((p-1)/p)log n<=log n/(p-1)+O(1) <= (3.3.5).
- (p-1)/p-1/(p-1)<=O(1)/log n=C_7/log n, C_7 constant.
- For p>=3, 1/6<=(p-1)/p-1/(p-1)=(p^2-3p+1)/(p(p-1))<=C_7/log n => n<=e^(6C_7).
- n^n>x^(p-1), n and p bounded => x bounded. Since |y|<x, only finitely many triples as asserted.

[p. 32] Corollaries 3.5 and 3.6: stated following Theorem 3.1; no separate proofs supplied. Note that the cases n!=x^(2^m)±y^(2^m), m>=1, including n!=x^2-1, are not covered.

[p. 33] §3.4.2. Difference of squares.
- Known 4!=5^2-1^1, 5!=11^2-1^2, 7!=71^2-1^2 as printed; author found representations for 6!,8!,9!,10! (not displayed).
- WLOG |x|>|y|>0. x^2+y^2>x^2-y^2>=(y+1)^2-y^2>=3>1! (take positive y).
- For 2!,3! even, x,y same parity => x^2+y^2>x^2-y^2>=(y+2)^2-y^2>=8>3!,2!.
- [p. 34] Even m=2n=x^2-y^2=(x+y)(x-y) => at least one factor even; same parity => both even, 4|m.
- Both x,y even: x=2x_1,y=2y_1 => m=2^2(x_1-y_1)(x_1+y_1), x_1+y_1>x_1-y_1>=1 => m>=8.
- Both odd: x=2x_1+1,y=2y_1+1, x_1>y_1>=0 => m=2^2(x_1-y_1)(x_1+y_1+1)>=8.
- If 4|n, n=4m=(m+1)^2-(m-1)^2, so any multiple of 4 greater than 8 has the desired representation (the statement includes 8). For n>=4, n!>=8 and 4|n!, so n!=x^2-y^2 has a solution. [note: last sentence of source states evenness rather than divisibility by 4, although the latter is required.]

[p. 34] §3.4.3. Lemma 3.7.
- (2m)^2≡0 (mod 4), (2m+1)^2≡1 (mod 8) => x^2≡0,1,4 (mod 8) => x^2+y^2+z^2 not ≡7 (mod 8).
- If x^2+y^2+z^2≡0 (mod 4), x,y,z all even; (x^2+y^2+z^2)/4=(x/2)^2+(y/2)^2+(z/2)^2. Iteration excludes every 4^e(8k+7).
- Converse quoted from [17], not proved here; the exclusion argument is from [10].

[p. 35] Lemma 3.8.
- Let m=3*2^n. ν_2(binom(2m,m))=ν_2((2m)!/(m!)^2)=ν_2((2m)!)-2ν_2(m!)=sum_(j>=1)(floor(2m/2^j)-2floor(m/2^j)).
- 0<=floor(2x)-2floor(x)<=1 and integral. Mathematica array of f(n,j)=floor(3*2^(n+1)/2^j)-2floor(3*2^n/2^j) for 1<=j<=10,2<=n<=10 suggests f=1 iff j=n+1 or n+2 (see Computations).
- [p. 36] For j<n+1, f(n,j)=2(3*2^n/2^j)-2(3*2^n/2^j)=0 [note: printed first term lacks the factor 2]; for j>n+2, f=0-0 since 2^(n+3)>3*2^(n+1)>3*2^n.
- Thus valuation=2 for n>=2, binom(3*2^(n+1),3*2^n)=4(2y+1), y integer. [note: the two remaining entries for general n are asserted from the array.]

[p. 36] Theorem 3.9.
- Part 1: a_n=3*2^n. ν_2(a_2!)=ν_2(12!)=ν_2(479001600)=ν_2(2^10*3^5*5^2*7*11)=10.
- binom(a_(n+1),a_n)=4(2x+1), x integer <= Lemma 3.8; a_(n+1)!=(a_n!)^2*4(2x+1). Hence ν_2(a_n!) even for n>=2 by induction, m!=4^e o with o odd.
- [p. 37] Part 2: fix n>=2, s_1=(3*2^n+1,...,3*2^n+3*2^n). Remove powers of 2 from each term and sort: claim s_2=(1,3,5,7,...,3*2^(n+1)-1), the first 3*2^n odds.
- For any odd 2x+1 in [1,3*2^(n+1)-1], 0<=x<=3*2^n-1, take least a>=0 with 3*2^n<2^a(2x-1); set j=2^a(2x+1)-3*2^n. Then 3*2^n+j=2^a(2x+1) and j<=1 as printed. [note: 2x-1 rather than 2x+1 in the defining inequality, and j<=1 rather than j>=1, conflict with the subsequent argument.]
- Need j<=3*2^n: otherwise 2^a(2x+1)>3*2^(n+1). If a=0, 3*2^(n+1)-1>=2x+1>3*2^(n+1), contradiction. If a>=1, 2^(a-1)(2x+1)>3*2^n contradicts least a as intended. Thus s_2 is as claimed.
- Group s_2 as s_3=((1,3,5,7),(8+1,8+3,8+5,8+7),...,(8x+1,8x+3,8x+5,8x+7)), with x:=1+3*2^(n-2) in the source. Product ≡1 (mod 8) <= each group has residues 1,3,5,7. [note: printed endpoint x inconsistent with length of s_2.]
- Part 3: base n=2, m!=12!=2^10*3^5*5^2*7*11≡7 (mod 8) as printed.
- [p. 38] (3*2^3)!=(3*2^2)!*((3*2^2+1)...(3*2^2+3*2^2))≡(3*2^2)!*1≡7 (mod 8) <= part 2. Induction gives (3*2^n)!≡(3*2^2)!*1≡7 (mod 8), so m! not sum of three squares. [note: these congruences must refer to odd parts, not factorials themselves, which are divisible by 8; source omits odd-part notation.]
- Conversely infinite representable factorials: m=2^n, ν_2((2^n)!)=2^n-1 odd for n>=1, so Lemma 3.7 permits representation. Example 4!=2^3*3=24=4^2+2^2+2^2.

[p. 38] §3.4.4. Lemmas 3.10, 3.11: cited, no proofs supplied.

[p. 39] Theorem 3.12.
- Exhaustive search to N=159 gives 1!,2!,6! only.
- For N>=160, let n=3N/4. Since n>=120>118, Lemma 3.11 gives prime p=12m+7 with 3N/4<p<N. Hence N/2<p<N, ν_p(N!)=1, p≡3 (mod 4).
- No representation for N>=160 <= Lemma 3.10. Together with search, result.

[p. 39] Corollary 3.13: follows from Theorem 3.12 as stated, no separate proof.

[p. 40] §3.5. Lemma 3.14.
- If p|a, no factor 1+ka divisible by p (statement's second case).
- For p not dividing a, let v_r(m,p)=|{j:1<=j<=m-1, ∃x∈{0,1,...,a-1}, p^r x=1+ja}|. Source identifies this with the count of factors divisible by p^r. [note: restricting x<a can exclude quotients of later factors; this definition is used as printed.]
- [p. 41] Let j_1 least j satisfying p^r x_1=1+aj_1, j_1<=m-1. From 1<=x_1<a obtain j_1<p^r.
- If j_1<=(m-1) mod p^r, then p^r x=1+ja,p^r y=1+ia,i>j => p^r(y-x)=a(i-j) => i≡j mod p^r, since (p,a)=1. Count v_r=floor((m-1)/p^r)+1>=floor(m/p^r).
- If m-1<m<p^r, the two floors are 0 and v_r=1>floor(m/p^r) in this case.
- If m=p^r α, α positive integer, v_r=floor((m-1)/p^r)+1=floor(m/p^r)=m/p^r=α.
- floor((m-1)/p^r)!=floor(m/p^r) iff m=p^r α. If j_1>(m-1) mod p^r in that case, (m-1) mod p^r≡p^r α-1-p^r floor((m-1)/p^r)>=1, hence j_1>=p^r(α-floor((m-1)/p^r))>p^r, contradiction. [note: last strict > is printed, although the expression equals p^r.]
- Thus in case j_1>(m-1) mod p^r, v_r=floor((m-1)/p^r)=floor(m/p^r); in all cases v_r>=floor(m/p^r).
- [p. 42] ν_p(R(a,m))=sum_(r=1..inf)v_r(m,p)>=sum_(r=1..inf)floor(m/p^r)=ν_p(m!).

[p. 42] §3.5.1. Derivation of Lemma 3.15 (following [13], P from [6]).
(3.5.1) α_q(n)=floor(n/q)+floor(n/q^2)+floor(n/q^3)+... (Legendre).
- T(n,a,b)=prod_(q≡b mod a)q^α_q(n)=prod_(q≡b mod a)prod_(r>=1)q^floor(n/q^r).
- log T=sum_(q≡b mod a)sum_(r>=1)floor(n/q^r)log q=sum_(q≡b mod a)sum_(r>=1)sum_(1<=s<=n/q^r)log q=sum_(s>=1)sum_(r>=1)sum_(q≡b mod a,q<=(n/s)^(1/r))log q.
- Define Ψ(x,a,b)=prod_(r>=1)prod_(q≡b mod a,q<=x^(1/r))q.
[p. 43]
(3.5.2) T(n,a,b)=prod_(s>=1)Ψ(n/s,a,b)=Ψ(n,a,b)Ψ(n/2,a,b)Ψ(n/3,a,b)...
- Take b=1, abbreviate T(n,a), Ψ(x,a). For m positive, P(m,a)=(prod_(p|a)p^floor((m-1)/(p-1)))*((a+1)(2a+1)...((m-1)a+1)/m!).
- (ka+1)/(k+1)<=a, 1<=k<=m-1.
(3.5.3) P(m,a)<=(prod_(p|a)p^((m-1)/(p-1)))*a^(m-1)=A_a^(m-1).
(3.5.4) A_a=a prod_(p|a)p^(1/(p-1)).
- Claim P integer. For q not dividing a, ν_q(R(a,m))>=sum_(r>=1)floor(m/q^r)=α_q(m) <= Lemma 3.14. For q|a, (q-1)α_q(m)<(q-1)(m/q+m/q^2+m/q^3+...)=m.
- [p. 44] Integrality gives (q-1)α_q(m)<=m-1 => α_q(m)<=(m-1)/(q-1) => α_q(m)<=floor((m-1)/(q-1)). Thus P integer.
- Consider primes q≡1 mod a in intervals (m,ma+1), (sqrt(m),sqrt(ma+1)), (m^(1/3),(ma+1)^(1/3)),... . No such q in intersection of two intervals: otherwise m^(1/r)<q<(ma+1)^(1/(r+1)), so q=q^(r+1)/q^r<(ma+1)/m<=a+1, contradict q>=a+1.
- If m^(1/s)<q<(ma+1)^(1/s), then m<q^s<ma+1, q^s≡1 mod a. If x satisfies q^s x≡1 mod a, it must be 1 (within residue range as intended); v_s(m,q)=1. floor(m/q^s)=0. Thus ν_q(R(a,m))>α_q(m)=ν_q(m!), P divisible by q.
- Q(m,a)=prod_(r>=1)prod_(q≡1 mod a,m^(1/r)<q<(ma+1)^(1/r))q divides P (no overlap for eligible primes).
- [p. 45] Q(m,a)<=A_a^(m-1) <= (3.5.3). Put m_i=ceil(m/a^i) for i=1,...,s, m_s=1 when a^(s-1)<m<=a^s, m_0=m.
(3.5.5) prod_(r>=1)prod_(q≡1 mod a,q<(ma+1)^(1/r))q <= Q(m,a)Q(m_1,a)...Q(m_s,a)<=A_a^(m+m_1+...+m_s-s-1).
- First inequality uses am_(r+1)+1>=a(m/a^(r+1))+1=m/a^r+1>m_r, 0<=r<=s-1.
- q<(ma+1)^(1/r) iff q^r<ma+1 iff q^r<=ma iff q<=(ma)^(1/r).
- m+m_1+...+m_s<=m+(m+a-1)/a+(m+a^2-1)/a^2+...+(m+a^s-1)/a^s=(m-1)(1+1/a+...+1/a^s)+s+1<(m-1)a/(a-1)+s+1.
- [p. 46] Hence Ψ(am,a)<=A_a^(m+m_1+...+m_s-s-1)<A_a^((a/(a-1))(m-1)). For x>0 choose m with a(m-1)<x<=am.
(3.5.6) Ψ(x,a)<=A_a^(x/(a-1)).
- A_4=4*2=8.
(3.5.7) Ψ(x,4)=prod_(r>=1)prod_(q≡1 mod 4,q<=x^(1/r))q<=8^(x/3)=2^x.
- Let q_0 least prime ≡1 mod a. Ψ(x,a)=1 for x<q_0. Thus T(n,a)=prod_(s<=n/q_0) Ψ(n/s,a)<=A_a^((n/(a-1))*sum_(s<=n/q_0)1/s) <= (3.5.2),(3.5.6).
- sum_(1<=s<=x)1/s<=log x+1 as printed for all x (source does not restrict x>=1).
(3.5.8) T(n,a)<=A_a^((n/(a-1))(log(n/q_0)+1)).
- Lemma 3.15 states this estimate (ends p. 47).

[p. 47] §3.6. Applications.
- a=2p, p odd prime: A_(2p)=2p*2*p^(1/(p-1))=4p^(p/(p-1)); q_0>=2p+1>=7.
(3.6.1) T(n,2p)<=(4p^(p/(p-1)))^((n/(2p-1))(log n-log 7+1)).
- a=8: A_8=8*2=16; q_0=17.
(3.6.2) T(n,8)<=16^((n/7)(log n-log 17+1)).

[p. 48] §3.6.1.
(3.6.3) n!=x^8-y^8, (x,y)=1.
- B_1=x^4-y^4, B_2=x^4+y^4, B_1<B_2.
(3.6.4) n!=B_1 B_2<B_2^2.
- Odd prime p|B_2 => x^4≡-y^4 (mod p) => u^4≡-1 (mod p) soluble => p≡1 mod 8.
(3.6.5) B_2<=2T(n,8).
- Factor 2: if x even,y odd, B_2 odd, 2 does not divide B_2; if both odd, B_2=4z+2, 2^1||B_2. (Coprimality excludes both even.)
- n!<4*16^((2n/7)(log n-log 17+1)) <= (3.6.2),(3.6.4),(3.6.5).
- (3.6.a) 2(n/e)^n<n! because 2n^n/n!=n^(n-1)/(n-1)!+n^n/n!<e^n.
- 2(n/e)^n<n!<4*16^((2n/7)(log n-log 17+1)) => (n/e)^n<2*16^((2n/7)(log n-log 17+1)).
- [p. 49] Take logs: n log n-n<log 2+(8/7)n log 2*(log n-log 17+1).
- Numerically 0.208 n log n+0.451 n<0.694, impossible for all n>2 as printed. n=1 no solution. Concludes no coprime difference of eighth powers is factorial. [note: n=2 not separately checked in text; the displayed numerical inequality also excludes it.]

[p. 49] §3.6.2.
(3.6.6) n!=x^3-1, x>1.
- B_1=x-1, B_2=x^2+x+1.
(3.6.7) B_1^2<=B_2.
(3.6.8) B_2<=3T(n,6).
- For p|B_2, p|x^3-1; Fermat's little theorem gives p≡1 mod 3 (exception p=3 handled separately). B_2 odd as x odd, so p≡1 mod 6.
- gcd(x-1,x^2+x+1)=gcd(x-1,3) ∈{1,3}. If 1 then 3 does not divide either factor; if 3 then 3|x-1 and 3||B_2. Gives (3.6.8).
[p. 50]
(3.6.9) (n!)^2=B_1^2 B_2^2<=B_2^3<=3^3*(4*3^(3/2))^((3/5)n(log n-log 7+1)) <= (3.6.1),(3.6.7),(3.6.8).
- Apply (3.6.a), take logs.
(3.6.10) (2n/3)(log n-1)<log 3-(log 4)/3+(1/5)(log 4+(3/2)log 3)n(log n-log 7+1).
- (3.6.10) false for all n>=12; check n<12 (details not supplied), no solutions. Hence no solutions to (3.6.6).

[p. 52] §4.2. Theorem 4.1 quoted from [37], no proof supplied.

[p. 52–53] §4.3. Definitions of radical and quality, ABC quality formulation: stated without proof. Typical triples have c<R(abc), q<1; q>1 special, with high powers of small primes. ABC predicts finitely many q>1.01, q>1.001, q>1.0001 (Table 4.1 examples).

[p. 53] Theorems 4.2 and 4.3 (conditional proof).
- Relatively prime x,y,z, x<z,y<z: R(x^n y^n z^n)=R(xyz)<=xyz<=z as printed. [note: final z is missing exponent 3, as the next bound uses.]
- ε=1 in ABC: z^n=max(x^n,y^n,z^n)<=K_1 R(x^n y^n z^n)^2<=K_1 z^6.
- n log z<=log K_1+6 log z.
- [p. 54] n<=6+(log K_1)/log z<=6+(log K_1)/log 3. Set n_0=7+(log K_1)/log 3; for n>n_0 no solutions. [note: n_0 need not be integral as written; statement uses n>=n_0.]

[p. 54] Theorem 4.4. Quoted from [7]; proved by Mihailescu in April 2002 [26]. Source also cites known special cases: x^2-y^n=1 only x=n=3,y=2; x^m-y^2=1 has no solutions, so need only focus on m,n>3 as printed.

[p. 54] Theorem 4.5.
- Let (x,y,m,n) solution with m,n>=3, (x,y)=1 since common prime would divide 1. Take ε=1/4, K=K_(1/4) in ABC: max(|a|,|b|,|c|)<=K R(abc)^(5/4).
- y^n<x^m<=K R(1*x^m*y^n)^(5/4)=K R(xy)^(5/4)<=K(xy)^(5/4).
- m log x<=log K+(5/4)(log x+log y); n log y<log K+(5/4)(log x+log y).
- [p. 55] Add: m log x+n log y<=2 log K+(5/2)(log x+log y) => (m-5/2)log x+(n-5/2)log y<2 log K.
- x,y>=2 => (m-5/2)log 2+(n-5/2)log 2<(m-5/2)log x+(n-5/2)log y<2 log K => m+n<(2 log K)/log 2+5. Thus finitely many exponents.
- For fixed m,n Catalan equation has finitely many x,y (known result invoked without proof); finite quadruples. The preceding known square cases handle exponents 2.

[p. 55] §4.4. Proposition 4.6 (conditional on Szpiro).
- n=1 no solution; else n! even => m odd. m=2k+1 => n!=4k(k+1), n>=4 since k>=1.
- a=1,b=k,c=k+1, coprime. Source writes n^n e^(-n)<=n!/4=k(k+1) [note: the factorial lower bound with divisor 4 fails for n=4 and some other small n].
- [p. 56] Szpiro: n^n e^(-n)<=(R(k(k+1)))^s=(R(n!/4))^s=(prod_(p<=n)p)^s<=4^(ns). Hence n<=4^s e, upper bound.

[p. 56] Proposition 4.7 (conditional on ABC, Luca [21]).
(4.4.1) P(x)=n!, n>0, P∈Z[X], deg P=d>=2.
(4.4.2) P(X)=a_0 X^d+a_1 X^(d-1)+...+a_d, a_i∈Z.
(4.4.3) a_0 x^d+a_1 x^(d-1)+...+a_d=n!.
- Set c=d^d a_0^(d-1), y=a_0 dx, b_i=d^i a_0^(i-1)a_i (1<=i<=d); multiply (4.4.3) by c.
[p. 57]
(4.4.4) y^d+b_1 y^(d-1)+...+b_d=cn!.
- Substitute z=y+a_1 to remove term of degree d-1.
(4.4.5) z^d+c_2 z^(d-2)+...+c_d=cn!.
(4.4.6) Q(X)=X^d+c_2 X^(d-2)+...+c_d, Q∈Z[X], c_i integers depending on a_i.
(4.4.7) |z|^d/2<|Q(z)|<2|z|^d for |z| sufficiently large.
- Proof of (4.4.7): Q(z)=z^d+O(z^(d-2)), so some M>0 gives |z^d|-M|z^(d-2)|<=|z^d+O(z^(d-2))|<=|z^d|+M|z^(d-2)|. Source writes |z|^d(1-M/|z|^2)<=Q(z)<=|z|^d(1+M/|z|^2) [note: Q(z) should have absolute value here].
(4.4.8) |z|^d/2<|cn!|<2|z|^d <= (4.4.5),(4.4.7).
- |z|^d/(2n!)<|c|<2|z|^d/n!.
- [p. 58] log(|z|^d)-log(n!)-log 2<log|c|<log(|z|^d)-log(n!)+log 2 => log(|c|/2)<log(|z|^d)-log(n!)<log(2|c|).
(4.4.9) |d log|z|-log(n!)|<C_1 for |z|>C_2, solutions (z,n).
- C_i positive depending only on coefficients a_i. Increase C_2 enough to ensure n>c by (4.4.8): n<=c would bound |z|. [note: the proof uses c rather than |c| in this and later thresholds.]
(4.4.10) Q(X)=X^d+Q_1(X), Q_1∈Z[X].
- Case Q_1=0:
(4.4.11) z^d=cn!.
- If n>2c, prime p∈(n/2,n) has p>c and exponent 1 in cn!, impossible for d>=2. Thus n<=2c, finite solutions. [note: existence of a prime in the interval is implicit; excluding prime divisors of negative c requires a bound on |c|.]
- [p. 59] Case Q_1!=0: let 2<=j<=d greatest index with c_j!=0; divide (4.4.5) by z^(d-j).
(4.4.12) z^j+c_2 z^(j-2)+...+c_j=cn!/z^(d-j).
(4.4.13) Q_2(X)=Q_1(X)/X^(d-j)=c_2 X^(j-2)+...+c_j, Q_2∈Z[X].
(4.4.14) z^j+Q_2(z)=cn!/z^(d-j).
- |c_2 z^(j-2)|-M|z^(j-3)|<|Q_2(z)|<=|c_2 z^(j-2)|+M|z^(j-3)|.
(4.4.15) 0<|Q_2(z)|<C_3 |z|^(j-2) for |z|>C_4>=C_2; can take C_3=|c_2|+1. [note: strict lower estimate in preceding line not necessarily valid when Q_2 has smaller degree; (4.4.15) is asserted.]
- D=gcd(z^j,Q_2(z)). Source claims D divides z and therefore divides c_j from (4.4.13). [note: D|z does not follow from D|z^j; this asserted divisibility is not used as a bound in (4.4.18)–(4.4.22).]
(4.4.16) z^j/D+Q_2(z)/D=cn!/(z^(d-j)D).
- Let A=z^j/D, B=Q_2(z)/D, C=cn!/(z^(d-j)D). ABC applied to the coprime triple gives max(|A|,|B|,|C|)<C_5 R(z^j Q_2(z) cn!/(D^3 z^(d-j)))^(1+ε), C_5 depends only on ε.
(4.4.17) |z|^j/D<C_5 R(z^j Q_2(z) cn!/(D^3 z^(d-j)))^(1+ε).
[p. 60]
(4.4.18) R(z^j/D)<=R(z^j)<=|z|.
(4.4.19) R(Q_2(z)/D)<=|Q_2(z)|/D<C_3 |z|^(j-2)/D.
(4.4.20) R(cn!/(D z^(d-j)))<=R(cn!)=R(n!)=prod_(p<=n)p<4^n for n>c (last bound attributed to π(n)≈n/log n).
(4.4.21) R(z^j Q_2(z) cn!/(D^3 z^(d-j)))<=R(z^j/D)R(Q_2(z)/D)R(cn!/(D z^(d-j)))<C_3 |z|^(j-1)4^n/D.
- (4.4.17),(4.4.21) give |z|^j/D<C_6 (|z|^(j-1)4^n/D)^(1+ε), C_6=C_5 C_3^(1+ε).
- |z|^j<C_6 (|z|^(j-1)4^n)^(1+ε)/D^ε<=C_6 |z|^((j-1)(1+ε)) 4^(n(1+ε)).
(4.4.22) |z|^(1+ε-εj)<C_6 4^(n(1+ε)).
- Take ε=1/(2d)<=1/(2j). Then 0<ε<=1/(2j)<=1/2; -1/2<=-εj<0 since ε>0,j>=1 => |z|^(1/2)<|z|^(1+ε-εj)<C_6 4^(n(1+ε)).
[p. 61]
(4.4.23) log|z|<C_7 n+C_8, C_7=2(1+ε)log 4, C_8=2 log C_6.
(4.4.24) d log|z|<C_9 n+C_10, C_9=d C_7, C_10=d C_8.
- log(n!)<C_1+d log|z|<C_9 n+C_11, C_11=C_1+C_10 <= (4.4.9),(4.4.24).
- Stirling n log n-n<log(n!) gives n log n-n<C_9 n+C_11 => n<C_12, |z|<C_13. Hence n,z bounded, only finitely many integer (x,n) solving (4.4.1).

[p. 62] §5.1. Fourth-power difference argument (outline of [13]).
(5.1.1) n!=x^4-y^4.
- n!=(x^2+y^2)(x^2-y^2); B_2=x^2+y^2<=2T(n,4,1), B_1=x^2-y^2>=2^(α_2(n)-1)T(n,4,3), as stated.
- B_1<B_2 => 2^α_2(n) T(n,4,3)<4T(n,4,1).
[p. 63]
(5.1.2) n log 2-log(8n)<n sum_(q^r<=n)χ(q^r)log q/q^r + sum_(q≡3 mod 4,q^r<=n)log q.
- [omitted: intermediate derivation of (5.1.2), p. 63; source itself says "after some more work" without supplying it.]
- First sum negative for sufficiently large n as asserted, second sum approximately n/2 => contradiction for large n, since log 2>1/2.
(5.1.3) n!=x^4-1.
- Special case of (5.1.1); finiteness but no explicit bound from [13], so use [30].
(5.1.4) sum_(q^r<=n) χ(q^r)log q/q^r=-(log 3/3-log 5/5)-(log 7/7-log 9/9)-...<0, illustration in source. [note: log 9 should correspond to log 3 in prime-power weight; the grouping and strict negativity for arbitrary n are not established by this display. Later (5.3.18) proves a positive upper bound, not negativity.]

[p. 64] §5.2. Evaluation of L1, (5.2.1).
- π/4=arctan(1)=int_0^1 dx/(1+x^2)=int_0^1 (sum_(k=0..n)(-1)^k x^(2k)+(-1)^(n+1)x^(2n+2)/(1+x^2)) dx.
- =sum_(k=0..n)(-1)^k/(2k+1)+(-1)^(n+1)int_0^1 x^(2n+2)/(1+x^2) dx.
- 0<int_0^1 x^(2n+2)/(1+x^2) dx<int_0^1 x^(2n+2) dx=1/(2n+3)->0, n->inf. Hence sum_(k>=0)(-1)^k/(2k+1)=π/4.

[p. 65] §5.3.1. Goal:
(5.3.1) L1 sum_(n<=x) χ(n)μ(n)/n>=C for sufficiently large x.

Lemma 5.1.
(5.3.2) Q(x):=sum_(n<=x,(n,2)=1)|μ(n)|.
(5.3.3) Q(x)/x<=4/π^2+0.0075=β, x>=10^4.
- |μ(n)|=sum_(d^2|n)μ(d); sum over odd n gives Q(x)=sum_(d<=sqrt(x),(d,2)=1) μ(d)(floor(x/d^2)-floor(x/(2d^2))).
- |{z}-{z/2}|<=1/2.
- [p. 66] Q(x)=(x/2)sum_(d<=sqrt(x),d odd) μ(d)/d^2 - sum_(d<=sqrt(x),d odd) μ(d)({x/d^2}-{x/(2d^2)}).
(5.3.4) Q(x)<=(x/2)sum_(d<=sqrt(x),d odd) μ(d)/d^2+Q(sqrt(x))/2. [note: intermediate line uses sum μ(d) rather than sum |μ(d)| in bounding the error; final Q(sqrt(x)) is the intended bound.]
- Let S=sum_(d>=1,d odd) μ(d)/d^2. Subtract even terms from sum_(d>=1) μ(d)/d^2=1/ζ(2)=6/π^2; μ(2d)=-μ(d) for odd d, μ(2d)=0 for even d. Thus S=6/π^2+S/4=8/π^2.
(5.3.5) sum_(d<=sqrt(x),d odd) μ(d)/d^2=8/π^2-sum_(d>sqrt(x),d odd) μ(d)/d^2.
[p. 67]
(5.3.6) |sum_(d>sqrt(x),d odd) μ(d)/d^2|<=2 int_(sqrt(x))^inf Q(u)/u^3 du <= Theorem 1.5 (Abel identity), as stated.
(5.3.7) Q(x)/x<=4/π^2+int_(sqrt(x))^inf Q(u)/u^3 du+Q(sqrt(x))/(2x) <= (5.3.4)–(5.3.6).
- Use Q(u)<=u/2 for u>=4, as stated.
(5.3.8) Q(x)/x<=4/π^2+3/(4sqrt(x)).
- For x>=10^4, 3/(4sqrt(x))<=0.0075 => (5.3.3). [note: Q(u)<=u/2 for all real u>=4 is not true, e.g. u=7; the source does not prove this estimate. Lemma 5.4 also invokes (5.3.8) for small d.]

[p. 67–68] Lemma 5.2.
(5.3.9) |sum_(n<=x)χ(n)/n-L1|<1/x, x>=1.
- Tail equals |π/4-sum_(n<=floor(x))χ(n)/n|=|π/4-1+1/3-...±χ(floor(x))/floor(x)|<=1/(floor(x)+1)<1/x <= alternating series test.
- Therefore (5.3.9).

[p. 68] Lemma 5.3.
(5.3.10) L1 sum_(n<=x)χ(n)μ(n)/n>=1-β, x>=10^4.
- Define α(n)=χ(n)/n (completely multiplicative), G(x)=sum_(n<=x)χ(n)/n, F(x)=1 (source calls it identity function).
(5.3.11) F(x)=sum_(n<=x)μ(n)α(n)G(x/n)=sum_(n<=x)(χ(n)μ(n)/n)sum_(m<=x/n)χ(m)/m=1 <= Theorem 1.8.
- [p. 69] (5.3.9) bounds G(x/n)-L1 in absolute value by n/x, giving sum_(n<=x)(χ(n)μ(n)/n)G(x/n)<=L1 sum_(n<=x)χ(n)μ(n)/n+(1/x)sum_(n<=x,(n,2)=1)|μ(n)|=L1 sum_(n<=x)χ(n)μ(n)/n+Q(x)/x<=L1 sum_(n<=x)χ(n)μ(n)/n+β <= (5.3.3). [note: the source's intermediate signed-error terms omit absolute values.]
(5.3.12) 1-β<=L1 sum_(n<=x)χ(n)μ(n)/n <= (5.3.11).

[p. 70] §5.3.2. Lemma 5.4.
(5.3.13) (1/x)sum_(n<=x,n odd)|μ(n)|log(x/n)<=β+0.0075, integer x>=10^4.
- f(n)=|μ(n)| for odd n, sum_(n<=x,n odd) f(n)=Q(x); g(n)=log n.
(5.3.14) Q(x)log(1+1/x)+sum_(n<=x,n odd)|μ(n)|log(x/n)=sum_(d=1..x)Q(d)log(1+1/d) <= Theorem 1.9 for positive integer x (equality).
- log(1+t)<=t for 0<t<=1 => sum_(d=1..x) Q(d)log(1+1/d)<=sum_(d=1..x)Q(d)/d.
(5.3.15) sum_(n<=x,n odd)|μ(n)|log(x/n)=sum_(d=1..x-1)Q(d)log(1+1/d)<sum_(d=1..x)Q(d)log(1+1/d)<=sum_(d=1..x)Q(d)/d.
- [p. 71] For x>=10^4, sum_(d=1..x)Q(d)/d<=sum_(d=1..x)(4/π^2+3/(4sqrt(d)))<=4x/π^2+(3/2)sqrt(x)<=x(β+0.0075) <= (5.3.8), sum_(d<=x)d^(-1/2)<=2sqrt(x). Hence (5.3.13); source refers to (5.2.11).

[p. 71] Lemma 5.5.
(5.3.16) M=sum_(n=1..inf)χ(n)log n/n.
(5.3.17) |M-sum_(n<=x)χ(n)log n/n|<log x/x, real x>=e.
- log n/n>=0, ->0 and decreasing for n>=e. Nonzero χ-terms alternate. By Leibniz test, remainder <log(floor(x)+1)/(floor(x)+1)<log x/x. Hence convergence and (5.3.17).

[p. 71] Lemma 5.6.
(5.3.18) sum_(n<=x)Λ(n)χ(n)/n<=0.277, integer x>=e*10^4.
- Λ(n)=sum_(d|n)μ(d)log(n/d).
[p. 72]
(5.3.19) sum_(n<=x)Λ(n)χ(n)/n=sum_(d<=x)(μ(d)χ(d)/d)sum_(m<=x/d)χ(m)log m/m.
- For z<=e, sum_(m<=z)χ(m)log m/m=0, so only d<=x/e contribute. (5.3.17) gives inner sum <M+log(x/d)/(x/d).
(5.3.20) sum_(n<=x)Λ(n)χ(n)/n<M sum_(d<=x/e) μ(d)χ(d)/d+(1/x)sum_(d<=x/e,(d,2)=1)|μ(d)|log(x/d). [note: use absolute-value error from (5.3.17) to justify sign-changing coefficients; source intermediate line only uses upper bound.]
- Apply (5.3.10) at x/e>=10^4 to first sum with M<0, and (5.3.13) at x to bound nonnegative second sum.
(5.3.21) sum_(n<=x)Λ(n)χ(n)/n<=(M/L1)(1-β)+β+0.0075.
- Source says M<0 follows from (5.1.4); independent numerical estimate below is for M itself.
- 3.1415924<=π<=3.1415928.
(5.3.22) 0.7853981<=L1<=0.7853982.
(5.3.23) M<-0.192 (conservative including rounding errors, [30]).
- [p. 73] 0.40528470<=4/π^2<=0.40528476 => 0.41278470<=β<=0.41278476, 1-β>=0.58721524.
(5.3.24) sum_(n<=x)Λ(n)χ(n)/n<=(M/L1)(1-β)+β+0.0075<=0.277.

[p. 73] Lemma 5.7.
(5.3.25) 2 sum_(n<=x,n≡1 mod 4)Λ(n)/n<=sum_(n<=x)Λ(n)/n-0.41609, integer x>=e*10^4.
- 2 sum_(n<=x,n≡1 mod 4)Λ(n)/n=sum_(n<=x,(n,2)=1)Λ(n)/n+sum_(n<=x)χ(n)Λ(n)/n.
- First term=sum_(n<=x)Λ(n)/n-(1/2+1/2^2+...+1/2^α)log 2=sum_(n<=x)Λ(n)/n-log 2+log 2/2^α, where 2^α<=x (α largest such exponent implicit).
- [p. 74] For x>=e*10^4, log 2/2^α<=0.000052. Apply (5.3.18): 2 sum_(n<=x,n≡1 mod 4)Λ(n)/n<=sum_(n<=x)Λ(n)/n-log 2+0.000052+0.277<=sum_(n<=x)Λ(n)/n-0.41609.

[p. 74] Lemma 5.8.
(5.3.26) 2 sum_(n<=x,n≡1 mod 4)Λ(n)/n<=(1/x)sum_(n<=x){x/n}Λ(n)+log(x!)/x-0.41609, integer x>=e*10^4.
(5.3.27) log(x!)=sum_(n<=x)Λ(n)floor(x/n), positive integer x.
- Replace floor(x/n)=x/n-{x/n}: log(x!)=x sum_(n<=x)Λ(n)/n-sum_(n<=x){x/n}Λ(n).
(5.3.28) sum_(n<=x)Λ(n)/n=log(x!)/x+(1/x)sum_(n<=x){x/n}Λ(n).
- Substitute in (5.3.25) => (5.3.26) (source misreferences (5.2.25), (5.2.24)).

[p. 75] §5.3.3. Lemma 5.9.
(5.3.29) (1/n)sum_(m<=n){n/m}Λ(m)>=0.854 if n!+1=x^4, n>=e*10^4.
(5.3.30) n!=prod_(p<=n)p^α_p=(x^2-1)(x^2+1).
(5.3.31) x^2-1>=2^(α_2-1)prod_(p<=n,p≡-1 mod 4)p^α_p.
(5.3.32) x^2+1<=2 prod_(p<=n,p≡1 mod 4)p^α_p.
- x odd for n>1, 2||x^2+1; odd prime factors of x^2+1 are 1 mod 4. Since x^2-1<=x^2+1, 2^(α_2-1)prod_(p<=n,p≡-1 mod 4)p^α_p<=2 prod_(p<=n,p≡1 mod 4)p^α_p.
(5.3.33) (α_2-1)log 2+sum_(p<=n,p≡-1 mod 4)α_p log p<=log 2+sum_(p<=n,p≡1 mod 4)α_p log p.
- Add sum_(p<=n,p≡1 mod 4)α_p log p and log 2; use (5.3.30).
[p. 76]
(5.3.34) log n!<=log 4+2 sum_(p<=n,p≡1 mod 4)α_p log p.
- α_p=sum_(p^ν<=n)floor(n/p^ν)<=n sum_(p^ν<=n)1/p^ν => log n!<=log 4+2n sum_(p<=n,p≡1 mod 4)sum_(p^ν<=n)log p/p^ν.
(5.3.35) log(n!)/n<=log 4/n+2(sum_(m<=n,m≡1 mod 4)Λ(m)/m-sum_(p≡-1 mod 4,p^(2ν)<=n)log p/p^(2ν)), since m≡1 mod 4 includes even powers of primes ≡-1 mod 4.
- For n>=e*10^4, 2 sum_(p≡-1 mod 4,p^(2ν)<=n) log p/p^(2ν)>=2 sum_(p<=59,p≡-1 mod 4)log p/(p^2-1)-2 sum_(p<=59,p≡-1 mod 4,p^(2ν)>n)log p/p^(2ν).
- [p. 77] Tail sum <= sum_(p<=59,p≡-1 mod 4,p^(2ν)>e*10^4)log p/p^(2ν); source writes <= sum_(p<=59,p≡-1 mod 4,p^(2ν)>e*10^4)log p/(e*10^4), then <sum_(p<=59,p≡-1 mod 4)log p/(e*10^4)<e^(-1)10^(-4)sum_(p<=59,p≡-1 mod 4)(1+1/(p^2-1))log p=e^(-1)10^(-4)sum_(p<=59,p≡-1 mod 4)(p^2/(p^2-1))log p<=0.00107. [note: intermediate tail estimates as printed omit the geometric-series justification; final expression includes the geometric factor.]
- 2 sum_(p<=59,p≡-1 mod 4)log p/(p^2-1)>=0.44088.
(5.3.36) 2 sum_(p≡-1 mod 4,p^(2ν)<=n)log p/p^(2ν)>=2 sum_(p<=59,p≡-1 mod 4)log p/(p^2-1)-sum_(p<=59,p≡-1 mod 4,p^(2ν)>n)log p/p^(2ν)>=0.438. [note: second sum in this display loses factor 2 present on p. 76; the numerical bound 0.438 is weaker than 0.44088-2*0.00107.]
- (5.3.35),(5.3.36),(5.3.26) yield log(n!)/n<=log 4/n+(1/n)sum_(m<=n){n/m}Λ(m)+log(n!)/n-0.41609-0.438 <= (1/n)sum_(m<=n){n/m}Λ(m)+log(n!)/n-0.41609-0.438+0.00006.
- Thus (1/n)sum_(m<=n){n/m}Λ(m)>=0.854.

[p. 77–78] §5.4.1. No solutions of (5.1.3) for n>=27182.8. Derive contradiction to Lemma 5.9.
- Fix r>=1 and n∈N.
(5.4.1) n/(1+1/r)<m<n/(1+1/(r+1)).
- Then 1+1/(r+1)<n/m<1+1/r.
(5.4.2) {n/m}<=1/r.
- Apply Chebyshev function ψ(x)=sum_(p^α<=x)log p=sum_(m<=x)Λ(m).
(5.4.3) sum_(m<=n){n/m}Λ(m)<=sum_(r>=1)(1/r)(ψ(((r+1)/(r+2))*n)-ψ((r/(r+1))*n))+ψ(n/2).
- RHS=1*(ψ(2n/3)-ψ(n/2))+(1/2)*(ψ(3n/4)-ψ(2n/3))+(1/3)*(ψ(4n/5)-ψ(3n/4))+...+ψ(n/2)=sum_(r>=1)ψ(((r+1)/(r+2))*n)/(r(r+1)).
(5.4.4) sum_(m<=n){n/m}Λ(m)<=sum_(r>=1)ψ(((r+1)/(r+2))*n)/(r(r+1)).
(5.4.5) ψ(x)<=Ax for all x>=x_0, assumed.
- [p. 79] (r+1)/(r+2)>=2/3, hence for 2n/3>=x_0, sum_(r>=1)ψ(((r+1)/(r+2))*n)/(r(r+1))<=An sum_(r>=1)1/(r(r+2))=(An/2)sum_(r>=1)(1/r-1/(r+2))=(An/2)(1+1/2).
(5.4.6) sum_(m<=n){n/m}Λ(m)<=3An/4.
- Lemma 5.9: 0.854n<=sum_(m<=n){n/m}Λ(m)<=3An/4, n>=max{e*10^4,3x_0/2}.
(5.4.7) 1.1386<=A.
- Prime number theorem implies some x_0 with A<1.1386. Explicit estimate [20], x>=1:
(5.4.8) ψ(x)<=(6/5)ax+(3 log x+5)(log x+1), a<=0.9213.
- ψ(x)<=1.1056x+(3 log x+5)(log x+1)=[1.1056+(3 log x+5)(log x+1)/x]x.
- [p. 80] For x>= (2/3)e*10^4, bracket <1.1386. Set x_0=(2/3)e*10^4. Then for n>=e*10^4=27182.8 (rounded), A<1.1386 contradicts (5.4.7). No solution in range.

[p. 80] §5.4.2. No solutions of (5.1.3) for n<27182.8.
(5.4.9) log(n!)/(2n)<=log 2/n+sum_(p<=n,p≡1 mod 4)(α_p/n)log p<=log 2/n+sum_(p<=n,p≡1 mod 4)log p/(p-1) <= (5.3.34), α_p/n<=(1/p+1/p^2+...)=1/(p-1).
[p. 81] Stirling [36]:
(5.4.10) log(n!)/n>(1+1/(2n))log(n+1)-1+((1/2)log(2π)-1)/n.
(5.4.11) (1/2)(1+1/(2n))log(n+1)-0.5-0.734/n<log(n!)/(2n)<=sum_(p<=n,p≡1 mod 4)log p/(p-1).
- Source writes (((1/2)log(2π)-1)/(2n))-log 2/n=-0.734/n (rounded). [note: (5.4.11) has subtracted log 2/n from lower bound but omits it from middle term; intended middle term is log(n!)/(2n)-log 2/n.]
- For n>=18, (1/4)log(n+1)>=0.734.
(5.4.12) (1/2)log(n+1)-0.5<sum_(p<=n,p≡1 mod 4)log p/(p-1), n>=18, necessary for solution as stated.
- Mathematica verifies left > right for 18<=n<=27182; n<=17 checked by hand. No positive solutions for any n.

[p. 82] §5.5. n!=x^8-1 covers n!=x^(2^m)-1 for m>=3 since x^(2^m)-1=(x^(2^(m-3)))^8-1.

Lemma 5.10.
(5.5.1) x^4≡-1 (mod p) if odd p|x^4+1.
- (x^2)^2≡-1 (mod p) => (-1|p)=1 => p≡1 mod 4. Thus p≡1 or 5 mod 8.
- Suppose p≡5 mod 8, p=5+8q. p does not divide x => x^(p-1)=x^(4+8q)≡1 mod p => (x^4)^(1+2y)≡1 mod p (source switches q to y).
- By (5.5.1), -1=(-1)^(1+2y)≡1 mod p => p|2, p=2, contradiction. Hence p≡1 mod 8.

[p. 82–83] Theorem 5.11.
- Assume n>1 => x odd; x^8-1=(x^2-1)(x^2+1)(x^4+1). For odd p|x^2+1 or x^4+1, (-1|p)=(-1)^((p-1)/2)=1, iff p≡1 mod 4. Thus more than x^6 worth of prime powers belong to primes ≡1 mod 4 (heuristic motivating argument).
- n!=x^8-1=(x^4-1)(x^4+1)=:B_1 B_2<B_2^2.
- Odd p|B_2 => p≡1 mod 8; x odd => 2|x^4+1.
- Source invokes Lemma 3.15 in form T(n,a)=prod_(s<=n/q_0) Ψ(n/s,a)<=A^((n/(a-1))sum_(s<=n/q_0)1/s)<=A^((n/(a-1))log(n/q_0)). [note: A=A_a, and final harmonic bound is missing +1 relative to (3.5.8).]
- B_2<=2T(n,8). Stirling gives 2(n/e)^n<n! for n>=1.
- a=8, q_0=17: 2n^n e^(-n)<n!<B_2^2<4T(n,8)^2<=4*16^((2n/7)(log n-log 17)).
- Thus n log n-n<=log 2+n(log n-log 17) as written. Hence n<2. [note: replacing (2/7)log 16 by 1 in the log inequality needs the sign of log n-log 17 and a justified bound; the earlier §3.6 uses a different, +1-inclusive estimate. The present proof does not explicitly check n=1.]
- Author claims no positive-integer solutions for all m>=3 in n!+1=x^m (restated from literature); m=2 remains.

[p. 85] §6.1.
(6.1.1) P(x)=n!.
- Chapter 4 ABC-conditional result covers integer polynomial P of degree>=2; Chapter 6 gives unconditional finiteness for specific classes using [2].

[p. 86] §6.2. Congruence obstruction.
(6.2.1) P(x)≡0 (mod m).
- Infinitely many solutions of P(x)=n! imply unbounded n (for nonconstant P) => (6.2.1) soluble for every positive m, equivalently every prime power m=p^k by CRT. If some m has no root, then no solutions for n>=m; finitely many solutions.
- Example 6.1: x^2-3=n!; n>=5 => 5|n!, but x^2≡3 mod 5 impossible. For n<5 only (3,3) as stated.
- For positive square-free A and odd prime p, (A|p)=(p|A) if A≡1 mod 4. [p. 87] (A|p)=(p|A) if A≡3 mod 4,p≡1 mod 4; (A|p)=-(p|A) if A≡3 mod 4,p≡3 mod 4.
- Example A=13: (13|p)=(p|13), =1 for p≡1,3,4,9,10,12 mod 13; (13|5)=-1. No solution for n>=5, check n<5 gives none. See Table 6.1.

[p. 87] Theorem 6.1. Quoted from [2], no general proof supplied in thesis. [omitted: full proof of Theorem 6.1, p. 87; not present in the source.]
- Method also applies to some reducible P. (x^2-5)(x^2-6)(x^2-30)=n! finitely many solutions since no root mod 8=2^3, although soluble mod 2 (numerical check).
- [p. 88] General P=(x^2-r)(x^2-s)(x^2-rs), each factor irreducible. For any prime p at least one of r,s,rs quadratic residue (source wording; if p divides one, zero is a root).
(6.2.2) (x^2-r)(x^2-s)(x^2-rs)≡0 (mod p) soluble for every prime p.
- Need check prime powers; linear factors from reducible quadratics excluded because they always give a root as stated.
- [p. 89] r=2,s=7: (x^2-2)(x^2-7)(x^2-14)≡0 mod m soluble for prime powers except some powers of 2; hence finite factorial solutions. Source loosely says "any integer ... only except for p=2".
- r=13,s=17: (x^2-13)(x^2-17)(x^2-221)≡0 mod m soluble for every positive integer m as asserted. This alone does not imply infinitely many factorial solutions: need check divisors of polynomial value also divide n! for candidates x satisfying all congruences m<=n.

[p. 89–90] §6.3.1. Example 6.2: n!=x(x^2+1).
- For large n, x approximately (n!)^(1/3), x^2+1 approximately (n!)^(2/3). x^2+1≡0 mod p soluble iff p≡1 mod 4 or p=2, by quadratic reciprocity.
- Thus x^2+1 draws from roughly half the primes, but has size ~(n!)^(2/3); contradiction for sufficiently large n, heuristic explained rigorously by Theorem 6.2.

[p. 90] Theorem 6.2 (Berend–Harmse [2]).
- Q any factor of P, S(Q)={p:Q(x)≡0 mod p soluble}. Assume d(S(Q))<deg Q/deg P; d defined at (6.3.1).
- If Q=P: d(S(P))<1 => some prime p has no root of P mod p. If p<n, P(x)=n! impossible, hence n<=p; finitely many solutions.
- [p. 91] Otherwise take Q!=P, |x|->inf.
(6.3.2) |Q(x)|~|P(x)|^(deg Q/deg P).
(6.3.3) |Q(x)|-|P(x)|^(deg Q/deg P)=o(|P(x)|^(deg Q/deg P)).
[note: for arbitrary nonmonic P,Q, (6.3.2) requires a leading-coefficient factor in general; source writes equivalence with constant 1.]
(6.3.4) ψ_1(N,M):=prod_(p∈M∩P)p^ν_p(N), N∈N, M set of natural numbers.
- For N=n!, M=S(Q), ψ_1(n!,S(Q))=prod_(p∈S(Q))p^ν_p(n!).
(6.3.5) Q(x)|ψ_1(n!,S(Q)) when P(x)=n!.
(6.3.6) ψ_1(n!,S(Q))=(n!)^(d(S(Q))+o(1)) <= Proposition 4.1 [2] (cited, proof not supplied).
(6.3.7) Q(x)<=(n!)^(d(S(Q))+o(1)) <= (6.3.5),(6.3.6).
- Substitute (6.3.2): (1+o(1))|P(x)|^(deg Q/deg P)<=(n!)^(d(S(Q))+o(1)).
- [p. 92] Assuming a solution P(x)=n!, (1/2)(n!)^(deg Q/deg P)<=(1+o(1))(n!)^(deg Q/deg P)<=(n!)^(d(S(Q))+o(1)) for sufficiently large n.
- Let α=deg Q/deg P, d(S(Q))+o(1)<β<α. For n>=some n_0, (1/2)(n!)^α<=(n!)^β => (n!)^(α-β)<=2 => n!<=2^(1/(α-β))=C. Thus n<=C_1, finite solutions.
- Example:
(6.3.8) x(x^2+1)(x^2+2)=n!.
- Factors containing x give S(Q)=P; choose Q=x^2+1: S={2}∪{p≡1 mod 4}; Q=x^2+2: S={2}∪{p≡1,3 mod 8}. Each d=1/2>2/5=deg Q/deg P, theorem does not apply.
- Q=(x^2+1)(x^2+2) => S(Q)={2}∪{p≡1,3,5 mod 8}, d=3/4<4/5=deg Q/deg P. Hence finite solutions to (6.3.8).

[p. 93] §6.3.2. Cyclotomic factor.
- Φ_m irreducible divisor of x^m-1, not divisor of x^k-1 for positive k<m, deg Φ_m=φ(m); prime m gives sum_(i=0..m-1)x^i [39].
- Source asserts prime divisors of Φ_m are p≡1 mod m [note: primes dividing m can be exceptions, without changing density]. d(S(Φ_m))=1/φ(m). Thus 1/φ(m)<φ(m)/deg P iff deg P<φ(m)^2 => finitely many solutions of (6.1.1) <= Theorem 6.2.
- P=x^m-1 gives m<φ(m)^2, failing only m=1,2,4,6 as asserted (proof of this classification not supplied).
- m=6: Φ_6=x^2-x+1, d(S(Φ_6))=1/φ(6)=1/2, degree test with Φ_6 fails. Choose factor x^4+x^2+1, d(S)=1/2<4/6, giving finite solutions of x^6-1=n!.
- m=1: x-1=n! always soluble; m=2,4: equations m^2-1=n!, m^4-1=n! as printed (variable should be x) discussed earlier.
- Page ends at opening of §6.4.1, Example 6.3:
(6.4.1) n!=x(x+3).
Continuation of this example is on p. 94 (below).

[p. 94] §6.4.1. Example 6.3 (continued from (6.4.1), p. 93).
- n<10^6: attempt to factor x^2+3x-n! in Mathematica; all irreducible as reported (see Computations). Conjecture no solutions for any positive n.
(6.4.2) 19!=2^16*3^8*5^3*7^2*11*13*17*19.
- Case 1: x positive even. x=2^16 y, y positive odd <= x+3 odd and (6.4.2).
(6.4.3) 19!=2^16 y(2^16 y+3).
(6.4.4) 3^8*5^3*7^2*11*13*17*19=y(2^16 y+3) <= divide (6.4.3) by 2^16.
- 3|x, so y=3^7 z, z positive odd (as asserted).
(6.4.5) 5^3*7^2*11*13*17*19=z(2^16*3^6 z+1) <= substitute y and divide by 3^8.
(6.4.6) 44,028,905≡z (mod 2^16*3^6) <= (6.4.5) modulo 2^16*3^6.
- 2^16*3^6 z^2<5^3*7^2*11*13*17*19 <= (6.4.5).
(6.4.7) z<sqrt((5^3*7^2*11*13*17*19)/(2^16*3^6))<=2.43343.
[p. 95]
(6.4.8) 0<z=2^16*3^6 q+44,028,905<=2.43343 <= (6.4.6),(6.4.7).
- No integer q when z=1 or 2, contradiction.
- Case 2: x positive even; consider
(6.4.9) 19!=x(x-3).
- Set x=2^16 y,y=3^7 z, y,z positive odd, 3 does not divide z; divide as in case 1 by 2^16*3^8.
(6.4.10) 5^3*7^2*11*13*17*19=(2^16*3^6 z-1)z.
- (5^3*7^2*11*13*17*19)/(2^16*3^6)<z^2<(5^3*7^2*11*13*17*19)/(2^15*3^6) => 2.43343<z<3.44139 as printed.
- Only candidate z=3, but smallest prime factor of z must be >=5 <= (6.4.2), y=3^7 z, z odd. Contradiction.
- For (6.4.1), negative even x reduces to case 2; negative odd x to case 1, as stated. Author concludes all cases at n=19. [note: positive odd x is not explicitly treated in the text, but the paired factors differ by 3, so the positive-even case for x(x-3) addresses the other parity when the larger factor is even.]

[p. 95–96] §6.4.2. Example 6.4.
(6.4.11) n!=x(x+1)(x+2).
- Conjecture from numerical exploration: only (n,x)=(3,1),(4,2),(5,4),(6,8).
- Case 1: x=2^α, α any integer.
(6.4.12) n!=2^α(2^α+1)(2^α+2)=2^(α+1)(2^α+1)(2^(α-1)+1).
- Factorial Divisible by Prime Power Theorem: p^α_p(n)|n!, p^(α_p(n)+1) does not divide n!; α_p(n)=(n-δ_p(n))/(p-1)<=n-1 for any prime p.
- Definition: n>=0 integer, n=sum_(k>=0)c_k p^k, 0<=c_k<p => δ_p(n)=sum_(k>=0)c_k.
- 2^(α+1)=2^α_2(n)<=2^(n-1)<2^n; 2^α+1<2^(α+1)<2^n; 2^(α-1)+1<2^n.
- n!<2^(3n) <= (6.4.12). Stirling => (n/e)^n<2^(3n).
- [p. 97] n log n-n<3n log 2 => n<22.
- Source reports no such solution for 4<=n<=21, checked by hand. [note: contradicts the displayed solutions (4,2),(5,4),(6,8); also 2^(α+1)=2^α_2(n) needs care for α=1, when 2^(α-1)+1=2.]
- Case 2: x=p_1 p_2...p_l square-free. n!=p_1...p_l(p_1...p_l+1)(p_1...p_l+2).
- p_l<=n as assumed in ordering of primes.
(6.4.13) x=p_1...p_l<=n^l<=n^(2n/log n).
(6.4.14) x=n^((n/3)(1+o(1))).
- n^(n(1+o(1)))~n!=(x+1)(x+2)(x+3)~x^3 for sufficiently large x, as printed. [note: consecutive factors are shifted by 1 from (6.4.11).]
- For sufficiently large n, n^((n/3)(1/2))<=n^((n/3)(1+o(1)))<=n^(2n/log n) <= (6.4.13),(6.4.14).
- n/6<=2n/log n => n<=162755. Author proposes numerical search to this upper bound, believes the unspecified asymptotic thresholds can be made explicit so that this covers all possibilities. [note: no explicit thresholds or full search supplied; the bound is only derived in the sufficiently-large-n regime.]
- Case 3: x=p^α, p odd prime, α any integer.
(6.4.15) n!=p^α(p^α+1)(p^α+2).
[p. 98]
(6.4.16) n!=2^β_1 p_2^β_2...p_i^β_i...p_l^1...p_m^1.
- p^α and p^α+2 odd, p^α+1 even; β_1=α_2(n).
(6.4.17) 2^β_1 | p^α+1.
- 2^β_1>p_i^β_i=p^α, as β_i<β_1 for some i, using the prime-power decomposition property cited in [12].
(6.4.18) 2^β_1>=p_i^β_i+1=p^α+1.
- 2^β_1=p^α+1 <= (6.4.17),(6.4.18).
(6.4.19) n!=p^α(p^α+1)(p^α+2)<=2^β_1*2^β_1*(2*2^β_1)=2^(3β_1+1).
- β_1=α_2(n)=(n-δ_2(n))/(2-1)<=n-1; Stirling gives (n/e)^n<2^(3(n-1)+1) => n<=20.
- Only four pairs of solutions when n<=20, as reported above.

[p. 99] Theorem 6.3.
(6.4.20) x≡p^c-2+p^c q (mod p^(c+1)), 0<=q<=p-2.
(6.4.21) x≡p^c-1+p^c q (mod p^(c+1)), 0<=q<=p-2.
(6.4.22) x≡p^c+p^c q (mod p^(c+1)), 0<=q<=p-2.
- Odd prime p can divide at most one of x,x+1,x+2. If ν_p(x(x+1)(x+2))=c>0 and p|x, then p^c||x, so x=p^c r, p does not divide r. Write r=αp+β, 0<=α,1<=β<p.
- x=p^c r=p^c(αp+β)≡p^c β (mod p^(c+1)). Set β=1+q => (6.4.22), 0<=q<=p-2.
- If p^c|x+1, same argument shifted by 1 gives (6.4.21); if p^c|x+2, gives (6.4.20).
- [p. 100] Conversely, (6.4.22) => x=p^(c+1)γ+p^c+p^c q=p^c(pγ+1+q). Since 0<=q<=p-2, source writes 1<=q+1<p-1. Thus p does not divide pγ+1+q and the exact power is c. [note: upper inequality should permit equality q+1=p-1. The source gives the reverse direction explicitly only for (6.4.22); other two congruences use the same shift.]

[p. 100] §6.4.2. Application of Theorem 6.3, method illustrated for (6.4.11) when n>=7.
- Suppose a solution exists; source writes α_p(n)=ν_p(x(x+1)(x+2))=ν_p((x+3)!)-ν_p(x!).
(6.4.23) (n-δ_p(n))/(p-1)=sum_(j>=1)(floor((x+3)/p^j)-floor(x/p^j)).
- [note: (6.4.23) as printed uses (x+1)(x+2)(x+3), not x(x+1)(x+2). The later Mathematica matrix uses m+1 as x, so its exponents do correspond to x(x+1)(x+2).]
- Compute valuation tables of each side in Mathematica 8.0 (see Computations).
[p. 101] Example n=10. α_3(10)=4,α_5(10)=2,α_7(10)=1. Necessary:
(6.4.24) ν_3(x(x+1)(x+2))=4.
(6.4.25) ν_5(x(x+1)(x+2))=2.
(6.4.26) ν_7(x(x+1)(x+2))=1.
[p. 102] By Theorem 6.3:
(6.4.27) x≡79,80,81,160,161,162 (mod 3^5=243).
(6.4.28) x≡23,24,25,48,49,50,73,74,75,98,99,100 (mod 5^3=125).
(6.4.29) x≡5,6,7,12,13,14,19,20,21,26,27,28,33,34,35,40,41,42 (mod 7^2=49).
- CRT gives 6*12*18 possibilities for x (residue classes); Mathematica finds smallest positive x=2023. Source misreferences (6.3.27)–(6.3.29).
- [p. 103] 10!<2023*2024*2025, so no solution for n=10. Source adds that 2023 divisible by 11 and 13 from the matrix and neither prime divides 10!. [note: the x=2023 row instead has α_11(P)=1,α_13(P)=0,α_17(P)=2; the assertion concerning x and 13 is inconsistent with the displayed matrix.]
- For n>10, at least four prime factors of n! considered, more congruences and possibilities for x; conjectural inference that n!<x(x+1)(x+2) will always hold for smallest feasible positive x. Author illustrates with n=15.
[p. 104] From first matrix:
(6.4.30) α_3(15)=6.
(6.4.31) α_5(15)=3.
(6.4.32) α_7(15)=2.
(6.4.33) α_11(15)=1.
(6.4.34) α_13(15)=1.
- Necessary for a solution:
(6.4.35) ν_3(x(x+1)(x+2))=6.
(6.4.36) ν_5(x(x+1)(x+2))=3.
(6.4.37) ν_7(x(x+1)(x+2))=2.
(6.4.38) ν_11(x(x+1)(x+2))=1.
(6.4.39) ν_13(x(x+1)(x+2))=1.
- (6.4.20)–(6.4.22) give the following joint congruences (each line an alternative residue set):
(6.4.a) x≡727,728,729,1456,1457,1458 (mod 3^7=2187).
(6.4.b) x≡123,124,125,248,249,250,373,374,375,498,499,500 (mod 5^4=625).
(6.4.c) x≡47,48,49,96,97,98,145,146,147,194,195,196,243,244,245,292,293,294 (mod 7^3=343).
(6.4.d) x≡9,10,11,20,21,22,31,32,33,42,43,44,53,54,55,64,65,66,75,76,77,86,87,88,97,98,99,108,109,110 (mod 11^2=121).
(6.4.e) x≡11,12,13,24,25,26,37,38,39,50,51,52,63,64,65,76,77,78,89,90,91,102,103,104,115,116,117,128,129,130,141,142,143,154,155,156 (mod 13^2=169).
- [p. 105] Numerically, smallest positive x=1184623. 15!<1184623*1184624*1184625, excluding n=15. Author says this supports the conjecture, not a proof for all n.

[p. 105–107] §6.5. Conclusion. No additional numbered statements or proofs. The author explicitly acknowledges no complete proof of (6.4.11) for n>6; no solution of original Brocard problem. See Remarks and Computations.

## Computations

[p. 18] Table 2.1: odd primes p<=100, n(p) and p^(1/(2 sqrt(e)))(log p)^2, computed values as printed. Rows are (p,n(p),bound); no method, code or timings supplied.

(3,2,1.7), (5,2,4.2), (7,3,6.8), (11,2,12.), (13,2,14.), (17,3,19.), (19,2,21.), (23,5,25.), (29,2,31.), (31,3,33.), (37,2,39.), (41,3,43.), (43,2,44.), (47,5,48.), (53,2,53.), (59,2,57.), (61,2,59.), (67,2,63.), (71,7,66.), (73,5,68.), (79,3,72.), (83,2,75.), (89,3,79.), (97,5,84.). [note: the p=3 row has n(p)>the stated upper bound.]

[p. 18–19] CRT example: x≡2 (mod 3), x≡3 (mod 5), x≡2 (mod 7); least positive solution 23, lcm=3*5*7=105; numbers 23+105n between 1000 and 1500 reported as 1073, 1283, 1493. [note: the source lists these three as the numbers in the range, without further conditions.]

[p. 21] Table 2.2: first 32 square-free A as listed; least odd prime p with (A|p)=-1 and bounds (4A)^0.45, (4A)^5.5. Rows (A,p,small bound,large bound) transcribed as printed, including apparent numerical inconsistencies; no method or timings stated.

(2,3,2.54912,92681.9), (3,5,3.05937,861979.), (5,3,3.85002,1.43108*10^7), (6,7,4.17922,3.90087*10^7), (7,5,3.85002,9.10687*10^7), (10,7,5.25929,6.47634*10^8), (11,3,5.48976,1.09393*10^9), (13,5,5.91836,2.74169*10^9), (14,3,6.11906,4.1213*10^9), (15,13,6.31202,6.02326*10^9), (17,3,6.67773,1.19894*10^10), (19,7,7.02047,2.21042*10^10), (21,11,5.48976,3.83298*10^10), (22,5,4.79924,4.95056*10^10), (23,3,7.65076,6.32169*10^10), (26,3,8.08472,1.24075*10^11), (29,3,8.49129,2.26214*10^11), (30,11,8.62247,2.72582*10^11), (31,7,8.75064,3.26452*10^11), (33,5,9.00033,4.60423*10^11), (34,7,9.12205,5.4258*10^11), (35,3,9.24182,6.36362*10^11), (37,5,9.47584,8.63852*10^11), (38,5,9.59024,1.00032*10^12), (39,11,9.703,1.15395*10^12), (41,7,9.92384,1.51929*10^12), (42,5,10.032,1.73461*10^12), (43,5,10.1388,1.97427*10^12), (46,11,10.4512,2.86087*10^12), (47,5,10.5529,3.22009*10^12), (51,11,10.948,5.04622*10^12), (53,5,11.1391,6.23515*10^12).
Several listed p exceed (4A)^0.45; the exceptions qualification in Lemma 2.4 is significant.

[p. 34–35] Computer check n<=400 for n!=4^e(8k+7); no code/timing supplied. S={10,12,24,25,48,49,54,60,78,91,96,97,107,114,120,121,142,151,167,170,172,180,192,193,212,222,226,238,240,241,246,252,270,279,301,307,309,318,327,333,344,345,357,360,361,367,375,379,384,385}. Example 10!=2^8*3^4*5^2*7=4^4*3^4*5^2*7=4^4(8k+7), k=253. [note: k=253 as printed does not match 3^4*5^2*7.] Observation n∈S and 8|n implies n+1∈S; subsequence 12,24,48,96,192,... .

[p. 35–36] Mathematica: f(n,j)=floor(3*2^(n+1)/2^j)-2floor(3*2^n/2^j) for rows j=1..10, columns n=2..10. Matrix rows (zero/one strings):
000000000; 000000000; 100000000; 110000000; 011000000; 001100000; 000110000; 000011000; 000001100; 000000110. No code/timing. Used in Lemma 3.8.

[p. 39] Exhaustive search to N=159, only representable factorials as sum of two squares 1!,2!,6!; no code/timing or search procedure supplied.

[p. 40] Lemma 3.14 example with m=40.
40!=2^38*3^18*5^9*7^5*11^3*13^3*17^2*19^2*23*29*31*37.
R(2,40)=3^18*5^10*7^7*11^4*13^3*17^2*19^2*23^2*29*31*37*41*43*47*53*59*61*71*67*71*73*79.
[note: 71 is printed twice, and 2^38 is printed for 40!; source claims all primes >37 have exponent 1 in R(2,40).] For 13,17,19,29,31,37 valuations equal; other prime factors of R(2,40) have strictly greater valuation than 40!, except 2|a.
R(5,40)=2^39*3^19*7^7*11^5*13^3*17^2*19^2*23^2*29*31^2*37*41*43*47*53*61*71*73*83*101*131*131*151*181*191. [note: 131 printed twice.] ν_p(R(5,40))>=ν_p(40!) except p=5 as stated.

[p. 49–50] Numeric checks: for eighth-power equation n=1 checked (no details); for cubic equation n<12 checked, no solutions (no procedure/timing stated).

[p. 53] Table 4.1, ten good abc examples from [38], rows (a,b,c,q) as printed:
1. (2,3^10*109,23^5,1.62991)
2. (11^2,3^2*5^6*7^3,2^21*23,1.62599)
3. (19*1307,7*29^2*31^8,2^8*3^22*5^4,1.62349)
4. (283,5^11*13^2,2^8*3^8*17^3,1.58076)
5. (1,2*3^7,5^4*7,1.56789)
6. (7^3,3^10,2^11*29,1.54708)
7. (7^2*41^2*311^3,11^16*13^2*79,2*3^3*5^23*953,1.54443)
8. (5^3,2^9*3^17*13^2,11^5*17*31^3*137,1.53671)
9. (13*19^6,2^30*5,3^13*112*31,1.52700) [note: 112 appears without superscript in source.]
10. (3^18*23*2269,17^3*29*31^8,2^10*5^2*7^15,1.52216)
External data, not a computation by the author; no method/timing supplied.

[p. 72–73] [30] supplies conservative numerical estimate M<-0.192 allowing for rounding error, used with 3.1415924<=π<=3.1415928, 0.7853981<=L1<=0.7853982, 0.40528470<=4/π^2<=0.40528476, 0.41278470<=β<=0.41278476. No evaluation method, number of terms or runtime given here.
[p. 77] Numerical prime sums for p<=59,p≡-1 mod 4: e^(-1)10^(-4)sum p^2 log p/(p^2-1)<=0.00107; 2 sum log p/(p^2-1)>=0.44088. No code/timings supplied.
[p. 80–81] (5.4.12) tested in Mathematica for all integers 18<=n<=27182; left-hand side > right-hand side throughout, excluding solutions; n<=17 checked by hand, same result. No code, explicit list or runtime supplied.
[p. 86–87] A=3 and 13, n<5 checked directly; sole positive solution for A=3 reported (3,3), none for A=13.
[p. 88] Table 6.1: A<=50 selected for which x^2-A=n! has no solutions; pairs (A,m) with m the least integer such that x^2-A≡0 mod m has no solution, column labeled min{m:(A|m)=-1} as printed:
(5,3),(6,4),(11,3),(13,5),(17,3),(18,4),(20,3),(21,8),(22,4),(26,3),(27,4),(28,5),(29,3),(31,4),(32,3),(33,5),(37,5),(38,3),(39,4),(41,3),(42,4),(44,3),(45,7),(46,4),(50,3).
[note: even and composite moduli in the table are congruence obstructions, not ordinary Legendre/Jacobi nonresidue symbols; A not always square-free.] No code/timing supplied.
[p. 87] (x^2-5)(x^2-6)(x^2-30) has no roots mod 8 (explicit numerical calculation, details not displayed).

[p. 94] Mathematica factorization of x^2+3x-n! for n<10^6: all irreducible, no positive integer solutions of (6.4.1) reported. No code/timing supplied.
[p. 96–98] Four pairs (3,1),(4,2),(5,4),(6,8) reported for (6.4.11) when n<=20. Case 1 hand check for 4<=n<=21 claimed to find no solution, inconsistent with listed pairs; square-free bound 162755 proposed for later computation, not an actual exhaustive search reported here.
[p. 100–101] Mathematica 8.0 valuation matrix of n! for n=1..20, p∈{3,5,7,11,13,17,19}. Code uses MatrixForm[Table[{n,(n-Total[IntegerDigits[n,3]])/2,...,(n-Total[IntegerDigits[n,19]])/18},{n,1,20}],TableHeadings->...]; same formula (n-Total[IntegerDigits[n,p]])/(p-1) for each column. Rows in order n=1..20, columns α_3,α_5,α_7,α_11,α_13,α_17,α_19; each seven-digit string denotes seven consecutive integer entries:
```
0000000
0000000
1000000
1000000
1100000
2100000
2110000
2110000
4110000
4210000
4211000
5211000
5211100
5221100
6321100
6321100
6321110
8321110
8321111
8421111
```
[p. 102–103] Mathematica matrix of α_p(P), P=x(x+1)(x+2). Code constructs MatrixForm[Table[{m+1,Sum[IntegerPart[(m+3)/3^j]-IntegerPart[m/3^j],{j,1,Log[m+3.]/Log[3.]}],...},{m,2016,2060}],TableHeadings->...]; same sum for p=5,7,11,13,17,19. Actual displayed matrix has x=2017..2034, columns α_3,α_5,α_7,α_11,α_13,α_17,α_19. Rows in order:
```
1000000
1100000
1100000
1100000
1010020
1011020
4211020
4201000
4200000
1000200
1000200
1110200
1110000
1110000
1000001
2000001
2101001
2101000
```
The code's m range extends to 2060 (x=2061) but those extra rows are not printed.
[p. 102–103] Mathematica CRT search for n=10 using (6.4.27)–(6.4.29), 6*12*18 combinations; least positive x=2023. Result rules out n=10 by comparison with 10!.
[p. 104–105] CRT search for n=15 with the five moduli and residues displayed in (6.4.a)–(6.4.e): least positive x=1184623 reported; rules out n=15 by comparison with 15!. Neither CRT search gives detailed implementation or runtime.
[p. 107] Author checked n!+1 for 8<=n<=130,000: found no perfect square, indeed no powerful value, as reported; method/code/runtime for that claim not provided. Other references may have searched further (author's qualification).

## Remarks

[p. 10] Author regards Proposition 2.1's smaller sufficient bound and the explicit bound in Lemma 2.3 as improvements.
[p. 17] The author says it is difficult to see how to improve Proposition 2.1.
[p. 19] Author believes Lemma 2.3 is new.
[p. 21] Improvement to exponent 0.45 has finite exceptions, impairing its usefulness.
[p. 24] Erdős and Obláth's stronger result is stated as no integer solutions; Theorem 3.1 establishes only finiteness.
[p. 32] Explicit C_i in the proof of Theorem 3.1 could in principle be calculated, but the author did not complete that task. The next section (§3.4, overview starts on this page) considers n!=x^2-y^2, asserting no solutions for n=1,2,3 in its intended nonzero-square setting, and other equations. Its substantive proofs begin on p. 33 (below).

[p. 33] Author considers Theorem 3.9 new and the odd-part permutation technique promising for other applications.
[p. 38] Potential further nonrepresentable subsequence 60,120,240,480,...; characterization of every n in the list remains open in the thesis.
[p. 39] Lemma 3.14 is the author's elaboration for clarity, used for P(m,a) and estimates of T(n,a,b).
[p. 46] Author anticipates other uses of the bound (3.5.8).
[p. 49] B_1^2<=B_2 in cubic case differs from [13], giving a lower bound for B_1^2 in author's terminology.
[p. 51] Chapter 4 results conditional on ABC; thesis discusses a proposed proof but does not check it. Luca's generalization applies to degree >=2 (the overview omits that qualification).
[p. 61] End of Chapter 4. Chapter 5 starts on PDF p. 62 (below).

[p. 63] [13] gives asymptotic exclusion without explicit n bound. [30] quantifies the second-order imbalance in primes of classes 1 and 3 mod 4; each class asymptotically π(x)/2.
[p. 81] A shorter or easier proof of no solutions to n!=x^4-1 might exist.
[p. 83–84] Author compares excluding m>=3 in n!+1=x^m to Fermat–Wiles–Taylor theorem: x^m+y^m!=z^m for positive integers and m>=3; exponent 2 admits infinitely many primitive Fermat triples. [note: this is analogy, not a proof of the factorial statement.]
[p. 86–89] Local solubility for every prime power is necessary, not sufficient, for infinitely many solutions; the author proposes further checking that all divisors of the polynomial value divide n!.
[p. 90–92] Prime-density method depends on finding a sufficiently high-degree factor whose possible prime divisors have small enough density. A product of factors can pass the criterion even when each individually fails.
[p. 93] End of §6.3.2, with opening equation of §6.4.1 recorded. PDF p. 94 continues the two examples and conclusion (below).

[p. 94–105] Example 6.3 conjecture that x(x+3)=n! has no positive integer solutions; Example 6.4 conjecture that x(x+1)(x+2)=n! has exactly the four positive pairs stated. The author proposes deriving explicit ranges for the square-free case and extending the CRT least-solution comparisons beyond n=10 and 15.
[p. 105] §6.5. Author identifies the new or elaborated results: Chapter 2 bounds improving [8]; Lemmas 3.3–3.4 fill unstated steps in [19]; §3.4 three-square factorial obstruction, no characterization of all n and in particular of subsequence 60,120,240,480,...; Lemma 3.14 on prime exponents of R(a,m) versus m!, clarifies [13]; explicit no-solution examples for n!=x^p-y^p and a different proof for p=3,y=1.
[p. 106] Chapter 5 expands the proof steps of [30]. Chapter 6 develops [2]: alternative local obstructions for n!=x^2-A with A square-free, proof of Theorem 6.2 (not supplied in the original article according to author). Conclusion mentions n!=x(x+2) [note: §6.4.1 studied x(x+3)] and n!=x(x+1)(x+2). The latter's valuation pattern is established in Theorem 6.3; its proposed use to exclude all n>6 is not strong enough for a complete proof. Mathematica matrices used for Lemma 3.8 and Theorem 6.3.
[p. 106–107] Original conjecture remains unresolved: only known positive pairs in n!+1=x^2 are 4!+1=5^2,5!+1=11^2,7!+1=71^2. The author's computations reach 130,000 (see Computations). Other methods solve related problems only; ABC-based proof implies finite but unknown number of solutions (possibly large).
[p. 107] Author considers the sieve idea of §3.4.3 and CRT idea of §6.4 most promising; no further development in the thesis. Related problem n!=x(x+1)(x+2) has form a!b!=c!, compared with original Brocard problem a!b!=4c!, as printed.
[p. 108–110] References only, no further mathematical exposition; full bibliography excluded by protocol. All PDF pages covered.

## Cites

[p. 13–32] Reference numbers retained from the thesis.
- [1] Apostol 1976: Abel identity and Möbius inversion.
- [8] Dabrowski 1996: finiteness for nonsquare shifts of factorials.
- [9] Dirichlet 1837: infinitude of primes in reduced arithmetic progressions.
- [13] Erdős and Obláth 1937: factorial equations involving sums/differences of powers; source of Theorem 3.1.
- [15] Granville, Mollin and Williams 2000: least inert prime estimate.
- [18] Rosen 2011: Chinese remainder theorem.
- [19] De Koninck and Luca 2012: Brun–Titchmarsh, prime-sum estimates, proof framework for Theorem 3.1.
- [22], [23] Linnik 1944: least prime in an arithmetic progression.
- [25] Masser 1985 and [28] Oesterlé 1988: abc conjecture.
- [27] Nathanson 2000: partial summation.
- [31] Rosser and Schoenfeld 1962: Mertens formula.
- [32] Trevino 2011: least odd prime nonresidue bound with exceptions.
- [33] Szpiro 1981 and [34] Szpiro 1987: Szpiro's conjecture.
- [35] Vinogradov 1918: bound for least positive quadratic nonresidue.

[p. 34–61] Additional argument sources used in this installment.
- [6] Breusch 1932; Erdős 1935: expression P(m,a) and prime estimates.
- [7] Catalan 1844: consecutive perfect powers.
- [10] Dudley 2009: three-square obstruction proof.
- [14] Gioia 2001: two-square criterion.
- [17] Hardy and Wright 1979: three-square characterization.
- [21] Luca 2002: polynomial-factorial finiteness assuming ABC.
- [24] Molsen 1941: primes in each reduced residue class modulo 12 in (n,4n/3) for n>=118.
- [26] Mihailescu 2004: proof of Catalan's conjecture.
- [29] Overholt 1993 (year as given in thesis): Szpiro-conditional finiteness of Brocard's equation.
- [37] Stothers 1981: polynomial abc (Mason's theorem).
- [38] Nitaj abc website (no year given): Table 4.1.
- [13] Erdős and Obláth 1937: estimates of T(n,a,b), applications to factorials as differences of powers.
- [27] Nathanson 2000: asymptotic Fermat theorem and ABC-conditional Catalan finiteness.

[p. 62–93] Additional argument sources.
- [2] Berend and Harmse 2005 (as dated in thesis): Theorems 6.1, 6.2, Proposition 4.1 (factorial part supported on a prime set), congruence and density methods for polynomial-factorial equations.
- [13] Erdős and Obláth 1937: fourth-power difference, asymptotic exclusion.
- [20] Landau 1909: explicit Chebyshev function estimate (5.4.8).
- [30] Pollack and Shapiro 1973: proof excluding fourth powers, analytic estimates and numerical estimate M.
- [36] Whittaker and Watson 1944: Stirling bound (5.4.10).
- [39] Wikipedia, Cyclotomic polynomial (no year given): definition and properties of cyclotomic polynomials.

[p. 98] - [12] Erdős 1946, solution by Harrington 1948: prime-power decomposition property for n! used in (6.4.18).
[p. 105–107] The conclusion refers back to [2], [8], [13], [19], [30] as recorded above; no additional argument sources.
