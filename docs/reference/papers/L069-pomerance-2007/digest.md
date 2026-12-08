L069 | pp 1-16 of 16 | done

# On pseudosquares and pseudopowers

## Results

[p. 2] An x-pseudosquare is a nonsquare positive integer n with n ≡ 1 (mod 8) and (n|p)=1 for every odd prime p<=x. N_x is the least x-pseudosquare. Under ERH, N_x>=exp(c*x^(1/2)) for some c>0 (Weinberger [19]). The Selfridge–Weinberger primality test for integers n<N_x uses Fermat-type congruences for prime bases p<=x; this lower bound gives a GRH-conditional polynomial-time deterministic primality test.

Among nonsquare integers coprime to M(x), the heuristic probability of these local conditions is 2^(-π(x)-1). Suggested conjecture [1]: N_x<=2^((1+o(1))*π(x)).

(1) N_x<=4^((1+o(1))*π(x)).

Schinzel [18] proves (1) under GRH, also for the least prime x-pseudosquare; Soundararajan's argument below proves (1) unconditionally for unrestricted x-pseudosquares. Schinzel also proves unconditionally by Burgess's bound [5], [11, Theorem 12.6]:

(2) N_x<=exp((1/4+o(1))*x).

[p. 3] Theorem 1. For any interval (A,A+N] contained in (0,inf), uniformly over N>=exp(3x/loglog x), as x->inf,

#(S_x ∩ (A,A+N])=(1+o(1))*(N/M(x))*#(S_x ∩ (0,M(x)]).

(3) #(S_x ∩ (0,M(x)])=(1+o(1))*M(x)/(2^(π(x)+1)*e^γ*log x), x->inf.

[p. 4] For fixed integer g with |g|>=2, an x-pseudopower to base g is an integer n>0 not a power of g over the integers but a power of g modulo every prime p<=x. q_g(x) is the least such integer. Conjecture [2]: for each fixed g there is a number a_g such that for x>=2,

(4) q_g(x)<=exp(a_g*x/log x).

For any g, q_g(x)<=2M(x)+1 [12], hence q_g(x)<=exp((1+o(1))*x). [12], using [9] and [3,4], proves q_g(x)<=exp(0.88715x) for all sufficiently large x and all integers g with 2<=|g|<=x; its method gives q_g(x)<=exp((1/2+o(1))*x) for fixed g under GRH.

Theorem 2. Assume the GRH. Then for each fixed integer g with |g|>=2 there is a number a_g such that for x>=3,

q_g(x)<=exp(a_g*x*loglog x/log x).

[p. 5] Theorem 3. Assume the GRH. Let g be a fixed integer with |g|>1. There is a positive number b_g such that for any interval (A,A+N] contained in (0,inf), uniformly over N>=exp(b_g*x/loglog x), as x->inf,

#(P_x ∩ (A,A+N])=(1+o(1))*(N/M(x))*#(P_x ∩ (0,M(x)]).

The explicit asymptotic for the latter count is (22). The earlier unconditional equidistribution result [12] applies for N>=exp(0.88715x), or under GRH for N>=exp((0.5+ε)*x) with arbitrary ε>0.

Schinzel [16,17]: q_g(x)->inf as x->inf. [2] under GRH: there is c_g>0 such that q_g(x)>=exp(c_g*sqrt(x)*(loglog x)^3/(log x)^2).

## Notation

[p. 2–5] M(x)=prod_(p<=x) p; π(x) counts primes <=x; (n|p) Legendre symbol (extended to Jacobi for composite odd denominators below); S_x set of x-pseudosquares; P_x set of x-pseudopowers to base g; N_x,q_g(x) as above. GRH: RH for Dedekind zeta functions of algebraic number fields; it subsumes ERH: RH for rational Dirichlet L-functions. Weinberger's lower bound only requires ERH. U=O(V) and U<<V both mean |U|<=c*V for some c>0; subscript g indicates dependence on g. γ Euler's constant; φ Euler's totient; τ(q) number of positive divisors of q.

[p. 6–8] Sbar_x={positive n: n≡1 (mod 8), (n|p)=1 for every odd prime p<=x}=S_x union actual squares coprime to M(x); M_2(x)=M(x)/2. μ Möbius function; (a,b)=gcd(a,b). For f|M_2(x), f>1, R_f defined in (9); r_f=(1-f^2)/8; I_(d,f) integer interval as below.

[p. 10–12] p_g(x) least positive integer not a power of g yet a power of g modulo every prime p<=x with p not dividing g. For p not dividing g, l_g(p)=multiplicative order of g mod p, i_g(p)=(p-1)/l_g(p)=index of subgroup <g> of (Z/pZ)*. M_g(x)=prod_(p<=x,p not dividing g) p; I_g(x)=prod_(p|M_g(x)) i_g(p). χ_p a character mod p of order i_g(p); Λ von Mangoldt function; ψ summatory von Mangoldt function. rad(n) (nonzero n) largest squarefree divisor, product of distinct prime factors; ω(n) number of distinct prime factors. Pbar_x consists of positive x-pseudopowers base g and true powers of g.

## Proofs

### (1): unconditional pigeonhole argument (Section 1.1).
[p. 3]
- X=2^π(x)*x. Number of primes ℓ in (x,X] is (1+o(1))*X/log X=(1+o(1))*2^π(x)*log x/log 2 <= prime number theorem. [note: both factors 1+o(1) lack closing parentheses in the printed display.]
- For largest prime p<=x, vectors ((ℓ|3),(ℓ|5),...,(ℓ|p)) have at most 2^(π(x)-1) possibilities <= ℓ>x.
- For large x, five distinct primes ℓ_1,...,ℓ_5 share a vector <= pigeonhole principle; two, say ℓ_1,ℓ_2, have ℓ_1≡ℓ_2 (mod 8).
- ℓ_1*ℓ_2 is an x-pseudosquare <= product of distinct primes is nonsquare, equal Legendre signs and equal odd residue mod 8.
- N_x<=ℓ_1*ℓ_2<=X^2 => (1).
- Paper notes primality of the ℓ's is unnecessary, only coprimality to M(x). [note: for arbitrary coprime integers the product must still be nonsquare; the stated prime construction ensures this.]
- Argument communicated by Soundararajan; pigeonhole principle as in [7, Lemma 10.1]. (2) is cited from [18]; proof not reproduced.

### Theorem 1.
[p. 6]
- Let x be large. Assume N<=M(x)^2; for N large compared with M(x) the theorem is routine, as stated by the authors.
- For positive integer n with (8n+1,M_2(x))=1:

(5) prod_(p|M_2(x)) (1+(8n+1|p)) = 2^(π(x)-1) if 8n+1 in Sbar_x, and 0 otherwise.

- For A,N positive define
(5.a) S_(A,N)=sum_(A<8n+1<=A+N, (8n+1,M_2(x))=1) prod_(p|M_2(x)) (1+(8n+1|p)).

(6) S_(A,N)=2^(π(x)-1)*#(Sbar_x ∩ (A,A+N]) <= (5).

- Expand and interchange sums:

(7) S_(A,N)=sum_(A<8n+1<=A+N,(8n+1,M_2(x))=1) sum_(f|M_2(x)) (8n+1|f)
=sum_(f|M_2(x)) sum_(A<8n+1<=A+N,(8n+1,M_2(x))=1) (8n+1|f).

- Principal contribution f=1:

(8) sum_(A<8n+1<=A+N,(8n+1,M_2(x))=1) 1 ~ N/(4e^γ*log x)

uniformly for A,N with N>=exp(x^(1/2)) <= fundamental lemma of sieve [8, Theorem 2.5].

[p. 7]
- For fixed f|M_2(x), f>1, use Möbius inversion for the corresponding contribution in (7):

(9) R_f=sum_(d|M_2(x)/f) μ(d)*sum_(A<8n+1<=A+N,d|8n+1) (8n+1|f).

(10) |R_f|<=3*2^(π(x)-2)*sqrt(f)*log f<2^π(x)*sqrt(f)*log f <= Pólya–Vinogradov [11, Theorem 12.5].

- Case f<=N^(r*2^r/(r*2^(r-1)+1)), where r will be chosen below:

(11) |R_f|<=2^π(x)*N^(1-2/(r*2^r+2))*log(N^2)<=2^((1+o(1))*π(x))*N^(1-2/(r*2^r+2)) <= (10), N<=M(x)^2.

- Remaining case:

(12) f>N^(r*2^r/(r*2^(r-1)+1)).

- r_f=(1-f^2)/8 is integral and 8r_f≡1 (mod f) <= f odd.
- Substitute 8n+1=dk, k≡d (mod 8), then k=8l+d, then m=l+dr_f:

(12.a) R_f=sum_(d|M_2(x)/f) μ(d)*(d|f)*sum_(A<dk<=A+N,k≡d (mod 8)) (k|f)
=sum_(d|M_2(x)/f) μ(d)*(8d|f)*sum_(A<d(8l+d)<=A+N) (l+dr_f|f)
=sum_(d|M_2(x)/f) μ(d)*(8d|f)*sum_(m in I_(d,f)) (m|f).

- I_(d,f)=[B_(d,f)+1,B_(d,f)+N_(d,f)], N_(d,f)=N/(8d)+O(1).

[p. 8]

(13) |R_f|<=sum_(d|M_2(x)/f) |sum_(m in I_(d,f)) (m|f)| <= (12.a).

- Case 8d>N^0.1: inner sum <= N_(d,f)=O(N^0.9) in absolute value, trivially.

(14) sum_(d|M_2(x)/f,8d>N^0.1) |sum_(m in I_(d,f)) (m|f)| << 2^π(x)*N^0.9.

- Case 8d<=N^0.1: conductor f squarefree; choose r largest integer with r*2^r+2<=log x/loglog x. To apply Lemma 4 require (N/(8d))^r>=f^3 and x<=(N/(8d))^(1/9).

(15) r=(1/log 2+o(1))*loglog x and N>=exp(3x/loglog x).

(16) (N/(8d))^r>=N^(0.9r)>=exp(2.7rx/loglog x)>=M(x)^3>=f^3.

(17) (N/(8d))^(1/9)>=N^0.1>=exp(0.3x/loglog x)>=x.

- (16),(17) hold for all large x <= (15), 8d<=N^0.1 and prime number theorem.

(18) sum_(d|M_2(x)/f,8d<=N^0.1) |sum_(m in I_(d,f)) (m|f)| <= 4*2^(π(x)-1)*N*2^((π(x)-1)*r/2^r)*f^(-1/(r*2^r)) <= Lemma 4.

[p. 9]
- For f satisfying (12), (14),(18) give |R_f|<=2^((1+o(1))*π(x))*N^0.9+2^((1+o(1))*π(x))*N*f^(-1/(r*2^r))<=2^((1+o(1))*π(x))*N^(1-2/(r*2^r+2)).
- Same bound for all f>1 dividing M_2(x) <= (11) and preceding case.
- Sum over f>1: sum_(f|M_2(x),f>1) |R_f|<=4^((1+o(1))*π(x))*N^(1-2/(r*2^r+2))=N^(1-2/(r*2^r+2))*exp((log 4+o(1))*x/log x).
- N^(2/(r*2^r+2))>=N^(2loglog x/log x)>=exp(6x/log x) <= choice of r and lower bound on N.
- 6>log 4 => nonprincipal contribution is o(main term (8)).
- S_(A,N)=(1+o(1))*N/(4e^γ*log x) <= (7),(8).
- #(Sbar_x ∩ (A,A+N])=(1+o(1))*N/(2^(π(x)+1)*e^γ*log x) <= (6).
- Number of squares in (A,A+N] at most N^(1/2), as stated; negligible relative to main term for the allowed N.
- #(S_x ∩ (A,A+N])=(1+o(1))*N/(2^(π(x)+1)*e^γ*log x).
- Take A=0,N=M(x) => (3), hence Theorem 1.

### Theorem 2.
[p. 10]
- Fix integer g, |g|>=2; define p_g(x) as in Notation.

(19) q_g(x)<=g*p_g(x).

- Reason: g*p_g(x) is not an integer power of g, is a power modulo every prime p<=x with p not dividing g, and is 0 mod p (hence a power) for each prime p|g. [note: (19) is printed with g, not |g|; for negative g the displayed right side is negative, contrary to q_g(x)>0. Retained as printed.]
- I_g(x)<=exp(0.42x) for all sufficiently large x <= [12, Theorem 1]; improve under GRH via Lemma 5.

[p. 11]
- For each prime p not dividing g, choose χ_p mod p of order i_g(p).
- sum_(j=1..i_g(p)) χ_p^j(n) equals i_g(p) if n is a power of g mod p, and 0 otherwise <= character orthogonality.

(20) prod_(p|M_g(x)) sum_(j=1..i_g(p)) χ_p^j(n) = I_g(x) if n is a power of g mod every p|M_g(x), and 0 otherwise.

- S_g=sum_(n<p_g(x)) Λ(n)*prod_(p|M_g(x)) sum_(j=1..i_g(p)) χ_p^j(n)=I_g(x)*sum_(n<p_g(x), n a power of g) Λ(n) <= (20), definition of p_g(x).
- Last sum is 0 if g not prime or prime power, and always <=log p_g(x)<<x, as stated. [note: the prime/prime-power wording does not explicitly address negative bases.]

(21) S_g<<I_g(x)*x.

- Expand (20) into I_g(x) characters mod M_g(x). Principal character prod_p χ_p^(i_g(p)) contributes ψ(p_g(x))+O(x).
- Assume p_g(x)>=exp(π(x)); otherwise theorem follows immediately from (19), as stated.
- Principal contribution (1+o(1))*p_g(x) <= prime number theorem.

[p. 12]
- Each nonprincipal χ: sum_(n<p_g(x)) χ(n)*Λ(n)<<p_g(x)^(1/2)*((log M_g(x))^2+(log p_g(x))^2)<<p_g(x)^(1/2)*x^2 <= GRH.
- Nonprincipal total O(I_g(x)*p_g(x)^(1/2)*x^2).
- S_g=(1+o(1))*p_g(x)+O(I_g(x)*p_g(x)^(1/2)*x^2).
- p_g(x)<<I_g(x)^2*x^4 <= (21).
- Theorem 2 <= (19), Lemma 5.
- Alternative handling of primes p|g: instead of (19) multiply (20) by sum_(χ mod g) χ(n), equal to φ(g) if n≡1 (mod g) and 0 otherwise. 1 mod p is always a power of g mod p. Authors state this gives a prime x-pseudopower base g below exp(a_g*x*loglog x/log x). [omitted: detailed proof of prime variant, not supplied by authors, p. 12.]

### Theorem 3.
[p. 12] Authors outline only new elements relative to Theorem 1 and suppress details.
- n>0 belongs to Pbar_x iff both (i) n in <g> of (Z/pZ)* for p<=x, p not dividing g; (ii) n≡0 or 1 (mod p) for p<=x, p|g.
- For x>=|g|, by CRT and Mertens,

(22.a) #(Pbar_x ∩ (0,M(x)])=2^ω(g)*prod_(p|M_g(x)) l_g(p)=2^ω(g)*prod_(p|M_g(x)) ((p-1)/i_g(p))=2^ω(g)*φ(M_g(x))/I_g(x) ~ 2^ω(g)*M(x)/(e^γ*φ(rad(g))*I_g(x)*log x).

[p. 13]
- Expression exponentially large: l_g(p)>=2 whenever (g|p)=-1, giving #(Pbar_x ∩ (0,M(x)])>=2^((1/2+o(1))*π(x)), or use I_g(x)<=exp(0.42x) [12]. [note: the Legendre-symbol argument as printed does not handle square g; the second bound does not require that argument.]
- True powers of g in (0,M(x)] number O(x). Subtract them from (22.a):

(22) #(P_x ∩ (0,M(x)])=(1+o(1))*2^ω(g)*M(x)/(e^γ*φ(rad(g))*I_g(x)*log x), x->inf.

- Use GRH-conditional Lemma 5 plus unconditional Lemma 4 (unweighted sums, unlike weighted sums in Theorem 2). Define

(23) P_(A,N)=sum_(ab=rad(g)) sum_(A<n<=A+N,n≡0 (mod a),n≡1 (mod b)) prod_(p|M_g(x)) sum_(j=1..i_g(p)) χ_p^j(n).

- (23) counts Pbar_x ∩ (A,A+N] with weight I_g(x) <= local conditions and (20).
- Expand product. Principal character counts n in interval with n≡0 or 1 (mod p) for each p|g and (n,M_g(x))=1.
- Principal contribution (1+o(1))*(2^ω(g)/rad(g))*(φ(M_g(x))/M_g(x))*N=(1+o(1))*2^ω(g)*N/(e^γ*φ(rad(g))*log x); divide by I_g(x) for count's main term.
- Nonprincipal conductors f|M_g(x), f>1, i_g(p)>1 for each p|f. Primitive characters inducing them:

(23.a) X_f={prod_(p|f) χ_p^(j_p): 1<=j_p<=i_g(p)-1 for p|f}.

[p. 14]
- Nonprincipal contribution:

(23.b) P*_(A,N)=sum_(ab=rad(g)) sum_(f|M_g(x),f>1) sum_(χ in X_f) sum_(A<n<=A+N,n≡0 (mod a),n≡1 (mod b),(n,M_g(x)/f)=1) χ(n).

- X_f empty if i_g(p)=1 for some p|f. Inner sum equals

(23.c) sum_(d|M_g(x)/f) μ(d)*sum_(A<n<=A+N,n≡0 (mod ad),n≡1 (mod b)) χ(n).

- Estimate trivially for large d, via Pólya–Vinogradov for small f, and via Lemma 4 otherwise, as for Theorem 1.
- Now choose r largest integer with r*2^r+2<=log x/(loglog x)^2. Paper states (15) still holds and hence (16),(17) still hold for applying Lemma 4.
- Since each |X_f|<I_g(x),

|P*_(A,N)|<=4^((1+o(1))*π(x))*I_g(x)*N^(1-2/(r*2^r+2)).

- Therefore P_(A,N)=(1+o(1))*2^ω(g)*N/(e^γ*φ(rad(g))*log x)+O(I_g(x)*4^((1+o(1))*π(x))*N^(1-2/(r*2^r+2))).
- For N>=exp(b_g*x/loglog x),

N^(2/(r*2^r+2))>=N^(2*(loglog x)^2/log x)>exp(2b_g*x*loglog x/log x).

[note: the final strict > is printed even though the lower threshold on N is non-strict.]
- Use Lemma 5 and take b_g=c_g => Theorem 3, as stated.
- [omitted: detailed repetition of the character-sum estimates, the progression sieve estimate, and final passage from weighted Pbar_x count to P_x in an arbitrary interval; authors suppress details or conclude directly, pp. 12–14. The paper explicitly gives subtraction of O(x) true powers for the full period in (22).]

### Lemma 4.
[p. 5] Let χ be a primitive character to the squarefree modulus q>1. Suppose all prime factors of q are at most N^(1/9), and let r be an integer with N^r>=q^3. Then for any number A,

|sum_(A<n<=A+N) χ(n)|<=4N*τ(q)^(r/2^r)*q^(-1/(r*2^r)),

where τ(q) is the number of positive divisors of q.
- Result [11, Corollary 12.14], dating back to Graham and Ringrose [6]; proof not reproduced in the paper.

### Lemma 5.
[p. 10] Assume the GRH. There is a number c_g such that for x>=3,

I_g(x)<=exp(c_g*x*loglog x/log x).

- GRH-conditional estimate [13, Theorem 23], following [10,15]: for 1<=y<=log x,

sum_(p|M_g(x),l_g(p)<=p/y) 1 <<_g π(x)/y+x*loglog x/(log x)^2.

- With y=log x, sum_(p|M_g(x),i_g(p)>=log x) 1<<_g x*loglog x/(log x)^2.

[p. 11]
- i_g(p)>=y => l_g(p)<=(p-1)/y<p/y.
- i_g(p)<=x for every prime p|M_g(x), p not dividing g.
- Split product at log x:
I_g(x)=prod_(p|M_g(x),i_g(p)<log x) i_g(p)*prod_(p|M_g(x),i_g(p)>=log x) i_g(p)
<=(log x)^π(x)*x^(O_g(x*loglog x/(log x)^2)).
- Lemma follows.

## Computations

[p. 4] No new numerical computations, tables, algorithmic runs, ranges or timings reported. [2] gives a heuristic for (4) and numerical evidence for g=2; no data reproduced here.

## Remarks

[p. 2–3] Conjectural upper bound for N_x and unconditional (1) as above; conditional (1) for prime pseudosquares. [7] also discusses equidistribution via Graham–Ringrose in a different context; authors say it is unclear whether Theorem 1 follows directly from [7].

[p. 4–5] Conjecture (4) remains the target for Theorem 2; it improves the earlier conditional exponential bound to exp(a_g*x*loglog x/log x). Theorem 3 improves the earlier equidistribution interval threshold from [12]; cited lower bounds above.

[p. 9] Authors state that more careful estimates allow the constant 3 in Theorem 1 to be replaced by any fixed number larger than log 8. [omitted: details of sharper constant, not supplied, p. 9.]

[p. 12] Alternative prime x-pseudopower version of Theorem 2 described above.

## Cites

[p. 15–16]
- [1] Bach & Huelsbergen 1993: suggested heuristic upper bound for N_x.
- [2] Bach, Lukes, Shallit & Williams 1996: definition and conjecture (4), heuristic/numerical evidence, GRH lower bound for q_g(x).
- [3] Baker & Harman 1996; [4] Baker & Harman 1998: averaged Brun–Titchmarsh results used in [12].
- [5] Burgess 1963: character-sum bound used for (2).
- [6] Graham & Ringrose 1990: character-sum estimate underlying Lemma 4.
- [7] Granville & Soundararajan 2003: Lemma 10.1 pigeonhole method, related equidistribution discussion.
- [8] Halberstam & Richert 1974: fundamental lemma of sieve, Theorem 2.5, for (8).
- [9] Heath-Brown & Konyagin 2000: exponential sum estimate used in [12].
- [10] Hooley 1967: ideas for multiplicative-order estimates used in [13].
- [11] Iwaniec & Kowalski 2004: Theorem 12.6 (Burgess), Theorem 12.5 (Pólya–Vinogradov), Corollary 12.14 (Lemma 4).
- [12] Konyagin, Pomerance & Shparlinski, to appear (as cited): elementary and improved q_g(x) bounds, equidistribution thresholds, Theorem 1 bound I_g(x)<=exp(0.42x).
- [13] Kurlberg & Pomerance 2005: GRH order estimate, Theorem 23, for Lemma 5.
- [15] Pappalardi 1996: ideas used in [13].
- [16] Schinzel 1960; [17] Schinzel 1970: q_g(x)->inf.
- [18] Schinzel 1997: (1),(2) and proof approach.
- [19] Williams 1978: Weinberger's lower bound, Selfridge–Weinberger primality test.
