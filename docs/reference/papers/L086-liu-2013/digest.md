L086 | pp 1-32 of 110 | partial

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

## Notation

[p. 11] §1.3. N positive integers; Z[X] integer-coefficient polynomials; (a_1,...,a_n) gcd; (a|n) Jacobi symbol; binom(a,b) binomial coefficient; O,o big/little O; B Mertens constant; □ arbitrary square; f(x) ≪ g(x) asymptotic upper bound; floor(x), {x}, ceil(x) integer part, fractional part, ceiling; sf(A) square-free part of A.

[p. 12] ν_p(n) exact exponent of p in n; p^a || b exact divisibility; α_p(n)=α_p=sum_(j>=1) floor(n/p^j), exponent of p in n!; π(n) prime-counting function (sum_(p<=x) 1 in the source); π(n;a,b) counts p<=n with p≡a (mod b); p_(a,b) smallest prime congruent to a modulo b; n(q) least positive quadratic nonresidue of q; χ Dirichlet character; φ(n)=n prod_(p|n)(1-1/p); μ(n) Möbius function; R(n)=prod_(p|n) p; rad(f) polynomial of minimum degree, deg(rad(f)) number of distinct roots of f; ψ(x)=sum_(p^α<=x) log p=sum_(m<=x) Λ(m); L(s,χ)=sum_(n=1..inf) χ(n)/n^s; q(a,b,c)=log c/log R(abc).
T(n,a,b)=prod_(q≡b mod a) q^α_q(n). [note: the accompanying description says q≡a mod b, reversing a,b.]
(1.a) sum_(p<=x) 1/p=loglog x+B+O(1/log x) (Mertens formula).
[p. 13] Λ(n)=log p if n=p^k for prime p and integer k>=1, 0 otherwise.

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

## Computations

[p. 18] Table 2.1: odd primes p<=100, n(p) and p^(1/(2 sqrt(e)))(log p)^2, computed values as printed. Rows are (p,n(p),bound); no method, code or timings supplied.

(3,2,1.7), (5,2,4.2), (7,3,6.8), (11,2,12.), (13,2,14.), (17,3,19.), (19,2,21.), (23,5,25.), (29,2,31.), (31,3,33.), (37,2,39.), (41,3,43.), (43,2,44.), (47,5,48.), (53,2,53.), (59,2,57.), (61,2,59.), (67,2,63.), (71,7,66.), (73,5,68.), (79,3,72.), (83,2,75.), (89,3,79.), (97,5,84.). [note: the p=3 row has n(p)>the stated upper bound.]

[p. 18–19] CRT example: x≡2 (mod 3), x≡3 (mod 5), x≡2 (mod 7); least positive solution 23, lcm=3*5*7=105; numbers 23+105n between 1000 and 1500 reported as 1073, 1283, 1493. [note: the source lists these three as the numbers in the range, without further conditions.]

[p. 21] Table 2.2: first 32 square-free A as listed; least odd prime p with (A|p)=-1 and bounds (4A)^0.45, (4A)^5.5. Rows (A,p,small bound,large bound) transcribed as printed, including apparent numerical inconsistencies; no method or timings stated.

(2,3,2.54912,92681.9), (3,5,3.05937,861979.), (5,3,3.85002,1.43108*10^7), (6,7,4.17922,3.90087*10^7), (7,5,3.85002,9.10687*10^7), (10,7,5.25929,6.47634*10^8), (11,3,5.48976,1.09393*10^9), (13,5,5.91836,2.74169*10^9), (14,3,6.11906,4.1213*10^9), (15,13,6.31202,6.02326*10^9), (17,3,6.67773,1.19894*10^10), (19,7,7.02047,2.21042*10^10), (21,11,5.48976,3.83298*10^10), (22,5,4.79924,4.95056*10^10), (23,3,7.65076,6.32169*10^10), (26,3,8.08472,1.24075*10^11), (29,3,8.49129,2.26214*10^11), (30,11,8.62247,2.72582*10^11), (31,7,8.75064,3.26452*10^11), (33,5,9.00033,4.60423*10^11), (34,7,9.12205,5.4258*10^11), (35,3,9.24182,6.36362*10^11), (37,5,9.47584,8.63852*10^11), (38,5,9.59024,1.00032*10^12), (39,11,9.703,1.15395*10^12), (41,7,9.92384,1.51929*10^12), (42,5,10.032,1.73461*10^12), (43,5,10.1388,1.97427*10^12), (46,11,10.4512,2.86087*10^12), (47,5,10.5529,3.22009*10^12), (51,11,10.948,5.04622*10^12), (53,5,11.1391,6.23515*10^12).
Several listed p exceed (4A)^0.45; the exceptions qualification in Lemma 2.4 is significant.

## Remarks

[p. 10] Author regards Proposition 2.1's smaller sufficient bound and the explicit bound in Lemma 2.3 as improvements.
[p. 17] The author says it is difficult to see how to improve Proposition 2.1.
[p. 19] Author believes Lemma 2.3 is new.
[p. 21] Improvement to exponent 0.45 has finite exceptions, impairing its usefulness.
[p. 24] Erdős and Obláth's stronger result is stated as no integer solutions; Theorem 3.1 establishes only finiteness.
[p. 32] Explicit C_i in the proof of Theorem 3.1 could in principle be calculated, but the author did not complete that task. The next section (§3.4, overview starts on this page) considers n!=x^2-y^2, asserting no solutions for n=1,2,3 in its intended nonzero-square setting, and other equations. Its substantive proofs begin on p. 33; continuation starts there.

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
