L013 | pp 1-39 of 39 | done

# On polynomial-factorial diophantine equations

## Results

[p. 1] 1. Introduction.

(1.1) x^2 - 1 = n!
(1.2) x(x+1) = n!
(1.3) P(x) = n!

For (1.1) the known solutions are x = 5, 11, 71 with n = 4, 5, 7 respectively; conjectured exhaustive. [EO]: x^k - 1 = n! has no solutions for k > 1 except possibly k = 2, 4; for k = 4 finitely many, and [PolS] excludes all. Weak Szpiro conjecture implies finiteness of (1.1) [O].

[p. 2] [BereO]: for integer P of degree >= 2 the set of n solving (1.3) has density 0. ABC implies finiteness [Luca]; Borel-Cantelli heuristic also suggests finiteness, not implied by the density result.

(1.4) P(x) = H_n.
(1.5.a) H_n = n!
(1.5.b) H_n = [1,2,...,n].
(1.5.c) H_n = p_1*p_2*...*p_n.
(1.5.d) H_n = multinom(an;n,n,...,n) = (an)!/(n!)^a, fixed integer a >= 2.

First three are divisor sequences. The fourth is not: each fixed positive integer divides most terms, but each prime p > a is coprime to infinitely many terms. For (1.5.c), x^k +/- y^k = H_n has no solutions for k >= 2, n >= 3 [Lucas2, Lucas3]. For x(x+1)=H_n, [NPP] conjecture only x=1,2,5,14,714 for n=1,2,3,4,7.

[p. 3] 2. Linear polynomials.

Prime k-Tuple Conjecture [HaL]. If integers a_1,...,a_k omit at least one residue class modulo every prime p, then infinitely many positive integers n make every n+a_i prime. The conjecture means the assertion for all k simultaneously.

Theorem 2.1. Let r != 0 and s be integers.
- a) rx+s=n! has finitely many solutions unless r|s, when every sufficiently large n gives a solution.
- b) rx+s=[1,...,n] has finitely many solutions unless r|s, when every sufficiently large n gives a solution.
- c) For rx+s=p_1*...*p_n, put d=(r,s), r=dr', s=ds'.

[p. 4] c) continued:
  - 1. Necessary for infinitely many solutions: i. d square-free; ii. every prime divisor of r' divides d.
  - 2. If c)1.i–ii hold, among the φ(r') possible choices of s' modulo r' at least (1+sqrt(4φ(r')-3))/2 give infinitely many solutions. For r'=1,2,3,4,6 the conditions also suffice for every s'.
  - 3. Under the prime k-tuple conjecture, c)1.i–ii suffice for infinitely many solutions.
- d) For rx+s=multinom(an;n,...,n):
  - 1. If r|s, density 1 of n give solutions; otherwise density 0.
  - 2. F={p in P : ν_p(r)>ν_p(s)}. If F contains two primes <= a, finitely many solutions.

Prime-Composite (k,l)-Tuple Conjecture. Let a_1,...,a_k satisfy the prime k-tuple hypothesis; let b_1,...,b_l be any integers with a_i != b_j for all i,j. Infinitely many positive n have all n+a_i prime and all n+b_j composite. Universal in k,l.

Conjecture 2.1. For any positive M,e and integers m_1,...,m_e coprime to M, infinitely many n satisfy

(2.1) p_(n+i) ≡ m_i (mod M), i=1,...,e.

Proposition 2.1. Prime k-tuple conjecture => prime-composite (k,l)-tuple conjecture.
Proposition 2.2. Prime-composite (k,l)-tuple conjecture => Conjecture 2.1.
Theorem 2.2. Under Conjecture 2.1, Theorem 2.1c)1.i–ii suffice for rx+s=p_1*...*p_n to have infinitely many solutions.

[p. 5] Conjecture 2.2. For nonzero integers r,s,a with a>=2 consider

(2.2) rx+s = multinom(an;n,...,n).

With F as in Theorem 2.1d)2:
1. sum_(p in F) (1-log_p ceil(p/a)) > 1 => finitely many solutions of (2.2).
2. sum_(p in F) (1-log_p ceil(p/a)) < 1 => infinitely many solutions of (2.2).

Example 2.1. The equality case

(2.3) sum_(p in F) (1-log_p ceil(p/a)) = 1

does not decide finiteness: 2x+1=binom(2n,n) has no solutions, but 4x+2=binom(2n,n) has a solution for n=2^m for every m. Both satisfy (2.3).

Lucas [Lucas1]: n=sum_(i=1..k) n_i p^i, m=sum_(i=1..k) m_i p^i, 0<=n_i,m_i<p. Then p|binom(n,m) unless m_i<=n_i for every i, in which case

(2.4) binom(n,m) ≡ prod_(i=1..k) binom(n_i,m_i) (mod p).

[note: index starts at 1 in the printed expansions and product.]

[p. 6] Conjecture 2.3. Let b_1,...,b_g>=2 be pairwise relatively prime integers, C>=0 arbitrary constant.
1. sum_(j=1..g) (1-log_(b_j) d_(b_j,C)(n)) <= 1 for every sufficiently large integer n.
2. Suppose B_j subset {0,...,b_j-1}, 1<=j<=g. If

(2.5) sum_(j=1..g) (1-log_(b_j) #(B_j)) < 1,

then infinitely many positive integers n have, for each j, at most C occurrences of digits outside B_j in base b_j (and arbitrarily many occurrences of digits in B_j).

Example 2.2. For g=2, log_(b_1)#(B_1)+log_(b_2)#(B_2)>1 predicts infinitely many positive n using only digits in B_1 and B_2 in their respective bases. [EGRS] proves this for B_1={0,...,c_1}, B_2={0,...,c_2}, c_1/(b_1-1)+c_2/(b_2-1)>=1. Conjecture 2.3.2 would give c_1=floor(sqrt(b_1)), c_2=floor(sqrt(b_2)), whereas [EGRS] gives c_1=ceil((b_1-1)/2), c_2=ceil((b_2-1)/2).

Proposition 2.3. Conjecture 2.3.1 implies Conjecture 2.2.1.
Proposition 2.4.
1. For every odd prime p and positive integer l, p^l*x+s=binom(2n,n) has infinitely many solutions for every s.

[p. 7] 2. For l>=2, 0<=s<=2^l-1, equation 2^l*x+s=binom(2n,n) has infinitely many solutions for s=0 and exactly one of s=2,6,10,...,2^l-2; no solutions for s odd except n=0. For any s=4,8,12,...,2^l-4 one can effectively decide finiteness and in either case effectively characterize the solutions.

Example 2.3. Generalizing Proposition 2.4.1 to multinomials with p>a fails: 5x+s=multinom(3n;n,n,n) has solutions only for s ≡ 0,1 (mod 5); 7x+s=multinom(3n;n,n,n) only for s ≡ 0,+/-1 (mod 7). Uses (2.4) and multinom(3n;n,n,n)=binom(3n,n)*binom(2n,n).

Proposition 2.5. [EGRS] For distinct odd primes p,q, pqx+s=binom(2n,n) has infinitely many solutions for at least one s coprime to pq.

[p. 8] 3. Introductory ideas – no solutions modulo some integer.

(3.1) P(x) ≡ 0 (mod m).

Infinitely many solutions of (1.4) for (1.5.a)–(1.5.b) require (3.1) solvable for every positive integer m, equivalently every prime power p^k, equivalently a root in Z_p for every p. For (1.5.c) require solvability for all square-free m, equivalently all primes.

Example 3.1.
(3.2) x^2-2 ≡ 0 (mod m).

No root modulo 4 => finitely many solutions of x^2-2=H_n for (1.5.a)–(1.5.b); no root modulo 3 => same for (1.5.c). Similarly X^2-3, X^2-5, X^2-6, not X^2-1 or X^2-4. For (1.5.d), Theorem 4.1 gives finiteness instead.

Theorem 3.1. If P in Z[X] is irreducible over Q and deg P>=2, then P(x)=H_n has finitely many solutions for each of (1.5.a)–(1.5.c).

For reducible P the same local tests apply. If all irreducible factors are linear or quadratic the decision about roots modulo all integers is easy; if splitting field K/Q is abelian, roots modulo primes are specified by congruence conditions [Wy]. For nonabelian K/Q, [BereB] gives an algorithm to test roots modulo every prime; more general decidability [A, FrS].

[p. 9] Example 3.2.
(3.3) (x^2-r)(x^2-s)(x^2-rs) ≡ 0 (mod m),

r,s any integers, always solvable for prime m: if neither r nor s is a quadratic residue, rs is.

Example 3.3. (x^2-2)(x^2-7)(x^2-14)=n! and = [1,2,...,n] have finitely many solutions: (3.3) has no root modulo 8, though solvable for all prime powers p^k, p!=2. For r=13,s=17, (3.3) has a root modulo every integer [BoS, p.3].

4. Overloaded factors.

Example 4.1.
(4.1) x(x^2+1)=n!.

For a large solution x roughly (n!)^(1/3), x^2+1 roughly (n!)^(2/3); only primes p ≡ 1 (mod 4) or p=2 can divide x^2+1, roughly half the primes. Finiteness is obtained by Theorem 4.1.

[p. 10] Theorem 4.1. In P(x)=H_n for any (1.5.a)–(1.5.d), let Q in Z[X] be any factor of P, irreducible or not. S(Q)={p in P : Q(x) ≡ 0 (mod p) has a solution}. If d(S(Q)) < deg Q/deg P, then (1.4) has finitely many solutions.

Proposition 4.1. For any of (1.5.a)–(1.5.d), T subset P naturally regular, ψ_1(H_n,T)=H_n^(d(T)+o(1)).

[p. 11] Proposition 4.2. For any of (1.5.a)–(1.5.c), T subset P arbitrary,

H_n^(d_*(T)+o(1)) <= ψ_1(H_n,T) <= H_n^(d^*(T)+o(1)).

Fails for (1.5.d): rapidly increasing (n_k), S=union_(k>=1)(P intersect (n_k,2n_k]); d^*(S)=1/2, but ψ_1(binom(2n_k,n_k),S)=binom(2n_k,n_k)^(1/(2 log 2)+o(1)) by the argument of Proposition 7.8, larger than exponent 1/2+o(1).

Example 4.2. For x(x^2+1)(x^2+2)=H_n (any of four sequences), Q containing X has S(Q)=P; Q=X^2+1 has S(Q)={2} union {p ≡ 1 (mod 4)} and Q=X^2+2 has {2} union {p ≡ 1,3 (mod 8)}. Both densities 1/2 > 2/5. For Q=(X^2+1)(X^2+2), S(Q)={2} union {p ≡ 1,3,5 (mod 8)}, d=3/4 < 4/5, so finiteness (Theorem 4.1).

Example 4.3.
(4.3) P(x)=H_n,

where Φ_r divides P. Except finitely many primes, S(Φ_r) consists of p ≡ 1 (mod r) [Wa, p.13], hence d=1/φ(r) and deg P<φ(r)^2 gives finiteness.

(4.4) x^r-1=H_n.

r<φ(r)^2 unless r=1,2,4,6; for r=6 take Q=X^4+X^2+1 with d(S(Q))=1/2; Φ_6=X^2-X+1 alone does not suffice. Theorem 4.1 fails for r=4,2.

Example 4.4.
(4.5) x(x^3-2)=H_n.

d(S(X^3-2))=2/3 [CaF,p.354] < 3/4 => finite solutions for all four sequences.

[p. 12] Gauss's characterization as printed: S(X^3-2)={p in P : p ≡ -1 (mod 3)} union {p in P : p ≡ 1 (mod 3), p=a^2+27b^2}. [note: no exceptional prime 3 is included in the printed expression.]

Example 4.5.
(4.6) R(x)(x^5-x-1)=H_n.

Galois group of splitting field of X^5-X-1 over Q is S_5 [Wy], d(S(X^5-X-1))=19/30. If R linear or quadratic, finite by Theorem 4.1. For cubic R, 19/30>5/8=deg(X^5-X-1)/deg(R*(X^5-X-1)); test fails.

Example 4.6.
(4.7) P(x)=Q(x)R(x)=H_n,

Q irreducible with splitting field Galois group S_q, q=deg Q. S(Q) corresponds to permutations with a 1-cycle [Wy]; d(S(Q))=1-1/2!+1/3!-...+(-1)^(q-1)/q!. For large q, d(S(Q))~1-1/e, so deg Q>(1-1/e+ε)deg P implies finiteness for large q.

5. Multiple factors.

Theorem 5.1. Let P(x)=P_0*P_1(x)^e_1*...*P_u(x)^e_u be its decomposition into an integer P_0 and primitive irreducible polynomials. If e_i>=2 for every 1<=i<=k, then P(x)=H_n has finitely many solutions for each (1.5.a)–(1.5.d). [note: source uses k although factors indexed through u.]

[p. 13] Theorem 5.2. Let P as in Theorem 5.1.
- a) If (1/deg P)*sum_(i:r|e_i) e_i deg P_i > λ_r for some r>=2, then P(x)=n! has finitely many solutions.
- b) If e_i>=2 for some 1<=i<=u, then P(x)=[1,2,...,n] has finitely many solutions.
- c) If e_i>=2 for some 1<=i<=u, then P(x)=p_1*...*p_n has finitely many solutions.
- d) If (1/deg P)*sum_(i:r|e_i) e_i deg P_i > (r/log a)*sum_(k=1..floor((a-1)/r)) kθ_(a,kr) for some r>=2, then P(x)=multinom(an;n,...,n) has finitely many solutions; in particular if e_i>=a for some 1<=i<=u.

Example 5.1.
(5.1) x^2(x+1)=n!.

Expected part from even ν_p(n!) is (n!)^(1/2), but x^2 requires about (n!)^(2/3). Finiteness is not obtained by Theorem 5.2a. For x^r(x+1)=n!, degree fraction r/(r+1) increases with r, λ_r decreases, 4/5>λ_4=0.7648 [p.14; note: λ_4=0.7642 in definition on p.13]. Thus finiteness for r>=4; for r=3, 3/4<0.7907=λ_3; theorem insufficient for r=2,3.

[p. 14] Proposition 5.1. Let A subset N, 0<α<1, β=β(α)=(1-α)/(2-α)=1-1/(2-α)<1/2. For 0<=β_1<β,

(n!)^((β-β_1)γ_*(α)δ_*(A)+o(1)) <= ψ(n!,A,(n^(1-β),n^(1-β_1)]) <= (n!)^((β-β_1)γ^*(α)δ^*(A)+o(1)).

[p. 15] PNT: γ_*(1)=γ^*(1)=1.
(5.2) γ^*(α)<=2/α, 0<α<=1 [Mon,(4.11)].

Lemma 5.1. γ^*(α) non-increasing, γ_*(α) non-decreasing with α.

PNT error estimates π(x)=li x+O(x exp(-c(log x)^(3/5)(loglog x)^(-1/5))) [Mi, So1, So2]; π(x)-li x=Ω_+/-(sqrt(x) logloglog x/log x) [I,p.307]. Even sharpest PNT would require x^(1/2+o(1)) interval to ensure a prime. Hoheisel [Ho] gives a prime in (x,x+x^(1-1/33000+ε)] for x>x_0(ε); [BakHP] (x,x+x^0.525); under RH p_(n+1)-p_n=O(sqrt(p_n)log p_n) [I,p.299]. Cramér conjecture implies prime in (x,x+(1+ε)log^2 x] for large x. These existence results do not suffice; need counts.

(5.3) π(x+x^(7/12))-π(x)~x^(7/12)/log x [He3].
(5.4) 0.99*x^(11/20+ε)/log x < π(x+x^(11/20+ε))-π(x) < 1.01*x^(11/20+ε)/log x [LoY].
[p. 16]
(5.5) 0.969*x^(6/11+ε)/log x < π(x+x^(6/11+ε))-π(x) < 1.031*x^(6/11+ε)/log x [LoY], ε>0 and sufficiently large x for (5.4)–(5.5).
(5.6) (0.4-ε)*x^0.54/log x < π(x+x^0.54)-π(x) [BakH].
(5.7) 0.09*x^0.525/log x < π(x+x^0.525)-π(x) [BakHP].
Equivalently, respectively,
(5.8) γ_*(7/12)=γ^*(7/12)=1.
(5.9) γ_*(11/20+ε)>=0.99, γ^*(11/20+ε)<=1.01.
(5.10) γ_*(6/11+ε)>=0.969, γ^*(6/11+ε)<=1.031.
(5.11) γ_*(0.54)>=0.4.
(5.12) γ_*(0.525)>=0.09.

Lemma 5.2. For any a>=2:
1. θ_(a,k)=(1/a)*sum_(ξ in R_a)(ξ^(k+1)-ξ^k)log(1-ξ^(-1)) for 1<=k<a, R_a all a-th roots of unity; take 0 log 0=0.
2. kθ_(a,k)>(k+1)θ_(a,k+1), 1<=k<a.
3. sum_(k=1..a-1) kθ_(a,k)=log a.

[p. 17] Proposition 5.2. For any a>=2:
1. ψ_2(multinom(an;n,...,n),k)=multinom(an;n,...,n)^(kθ_(a,k)/log a+o(1)), k=1,...,a-1.
2. ψ_2(multinom(an;n,...,n),{a,a+1,...})=multinom(an;n,...,n)^o(1).

Theorem 5.1 gives finite solutions of x^2(x+1)^3=n!, not Theorem 5.2.

Theorem 5.3. Let P as in Theorem 5.1.
- a) If for some r_1,...,r_s in N, (1/deg P)*sum_(i:r_1|e_i or ... or r_s|e_i) e_i deg P_i > η_(h(r_1,...,r_s)), then P(x)=n! has finitely many solutions.
- d) If for some r_1,...,r_s in N, (1/deg P)*sum_(i:r_1|e_i or ... or r_s|e_i) e_i deg P_i > (1/log a)*sum_(l<a:r_1|l or ... or r_s|l) lθ_(a,l), then P(x)=multinom(an;n,...,n) has finitely many solutions.

[p. 18] Proposition 5.3. η_h upper bounds (each endpoint inclusive):
- 0<=h<=81/446: 0.5+0.5099h+(h/2)log((1-h)/h).
- 81/446<=h<=9/49: 0.3891+0.3678h+h log((1-h)/h).
- 9/49<=h<=1911/7811: 0.5016+0.5012h+(h/2)log((1-h)/h).
- 1911/7811<=h<=2457/9757: 0.3396+0.5997h+h log((1-h)/h).
- 2457/9757<=h<=21/80: 0.5079+0.4758h+(h/2)log((1-h)/h).
- 21/80<=h<=1/2: 0.6859+0.3143h.
- 1/2<=h<=1: 0.6861+0.3139h.
In particular, η_(1/r)<=λ_r.

(5.13) γ_*(α)=γ^*(α)=1, 1/2<α<=1 (would follow from RH).
(5.14) γ_*(α)=γ^*(α)=1, 0<α<=1.

Conjecture 5.1. If A subset N is a union of finitely many arithmetic progressions and 0<=β_1<β<=1, then ψ(n!,A,(n^(1-β),n^(1-β_1)])=(n!)^((β-β_1)δ(A)+o(1)).

Theorem 5.4. For P(x)=n!, P as in Theorem 5.1, there are finitely many solutions if (1/deg P)*sum_(i:r|e_i) e_i deg P_i exceeds the following bound for some r>=2:
i) Under (5.13), 2/3+1/(3r) for r=2,3; 1/2+(2-log 3)/(2r)+log(r-1)/(2r) for r>=4.
[p. 19] ii) Under (5.14), 1/2+1/(2r).
iii) Under Conjecture 5.1, 1/r.

6. Multiple overloaded factors.

Example 6.1.
(6.1) Q(x)(x^2+1)^2=n!,

Q in Z[X] coprime over Q to X^2+1. Except finitely many shared primes, (x^2+1)^2 requires even valuations of primes p ≡ 1 (mod 4); expected share (n!)^(1/4) => expect finiteness if deg Q<12.

Lemma 6.1. For S subset P, γ^*(S,α) is non-increasing and γ_*(S,α) non-decreasing with α.

Proposition 6.1. In setup of Proposition 5.1, for S subset P,

(n!)^((β-β_1)γ_*(S,α)δ_*(A)+o(1)) <= ψ(n!,A,S intersect (n^(1-β),n^(1-β_1)]) <= (n!)^((β-β_1)γ^*(S,α)δ^*(A)+o(1)).

[p. 20] Proposition 6.2. For S naturally regular set of primes, a>=2, k in {1,...,a-1},

ψ(multinom(an;n,...,n),k,S)=multinom(an;n,...,n)^(k d(S) θ_(a,k)/log a+o(1)).

Theorem 6.1. Let P=P_0*P_1^e_1*...*P_u^e_u decompose into integer and primitive irreducible polynomials.
- a) A=r_1 N union ... union r_s N, r_1,...,r_s in N; B subset {i:1<=i<=u, e_i in A}; S=union_(i in B) S(P_i). If (1/deg P)*sum_(i in B) e_i deg P_i > η_(S,δ(A)), then P(x)=n! has finitely many solutions.
- d) Choose B subset {1,...,u}. If (1/deg P)*sum_(i in B) e_i deg P_i > (1/log a)*sum_(k=1..a-1) d(union_(i in B:e_i|k) S(P_i))*kθ_(a,k), then P(x)=multinom(an;n,...,n) has finitely many solutions.

Example 6.2.
(6.2) Q(x)x^6(x^2+1)^4=multinom(7n;n,...,n),

Q coprime over Q to X and X^2+1. Theorem 5.2 for r=2,4,6 gives finiteness if respectively:
- 14/(deg Q+14) > (2θ_(7,2)+4θ_(7,4)+6θ_(7,6))/log 7 ≈ 0.4473;
- 8/(deg Q+14) > 4θ_(7,4)/log 7 ≈ 0.1376;
- 6/(deg Q+14) > 6θ_(7,6)/log 7 ≈ 0.1159.
[p. 21] Thus deg Q<=17, <=44, <=37 respectively. Theorem 6.1 with B corresponding to (X^2+1)^4: 8/(deg Q+14)>2θ_(7,4)/log 7 ≈0.0688 => finite if deg Q<=102.

7. Auxiliary results.

Lemma 7.1. For every n in N, p in P:
- a) ν_p(n!)=sum_(k=1..inf) floor(n/p^k)=sum_(k=1..floor(log_p n)) floor(n/p^k).
- b) ν_p([1,...,n])=floor(log_p n).
- c) ν_p(p_1*...*p_n)=1 if p<=p_n; 0 if p>p_n.
- d) ν_p(multinom(an;n,...,n))=sum_(k=1..inf)(floor(an/p^k)-a floor(n/p^k))=sum_(k=1..inf)(a{n/p^k}-{an/p^k}).

Lemma 7.2. For n in N, p in P, ν_p(n!)<=n/(p-1); for n in N, prod_(p<=n) p^(n/(p-1)-ν_p(n!))=(n!)^o(1).

[p. 22] Lemma 7.3. Let µ_1,µ_2 be non-negative Borel measures on (1,inf) with µ_1((1,t])<=µ_2((1,t]) for every t. Then for any non-negative decreasing function f on (1,inf), int_(1,inf) f dµ_1<=int_(1,inf) f dµ_2.

Proposition 7.1. Let S subset P. For 0<=β_1<β<=1,

(n!)^(d_*(S)(β-β_1)+o(1)) <= ψ_1(n!,(n^(1-β),n^(1-β_1)] intersect S) <= (n!)^(d^*(S)(β-β_1)+o(1)).

In particular (n!)^(d_*(S)+o(1))<=ψ_1(n!,S)<=(n!)^(d^*(S)+o(1)).

[p. 23] Proposition 7.2. Let S subset P with d^*(S)=d. Then ψ_1(p_1*...*p_n,S)<=(p_1*...*p_n)^(d+o(1)).

Lemma 7.4.
1. ν_p([1,2,...,n])>=ν_p(p_1*...*p_(π(n))) for n in N, p in P.
2. [1,2,...,n]=(p_1*...*p_(π(n)))^(1+o(1)).

[p. 24] Proposition 7.3. Let S subset P with d^*(S)=d. Then ψ_1([1,2,...,n],S)<=[1,2,...,n]^(d+o(1)).

Lemma 7.5. Suppose S subset P and 0<α<1. Then

γ_*(S,α) <= liminf # (S intersect (x,x+t])/(t/log x) <= limsup # (S intersect (x,x+t])/(t/log x) <= γ^*(S,α),

where both limits are over (x,x^(-α)t)->(inf,inf), t<=x. In particular γ^*(S,α) non-increasing, γ_*(S,α) non-decreasing with α.

[p. 25] Proposition 7.4. η_h obeys precisely the seven piecewise upper bounds in Proposition 5.3 (including all their constants and ranges).

[p. 27] Lemma 7.6. Let (a_N),(b_N), N=1,...,inf, be sequences in N with a_N=o(b_N). Define F on power set of N times N by F(A,N)=sum_(a_N<j<=b_N:j in A) 1/j, A subset N, N in N. Then

δ_*(A)<=liminf_(N->inf) F(A,N)/F(N,N)<=limsup_(N->inf) F(A,N)/F(N,N)<=δ^*(A), A subset N.

[p. 28] Proposition 7.5. In setup of Proposition 5.1, for S subset P,

(n!)^((β-β_1)γ_*(S,α)δ_*(A)+o(1)) <= ψ(n!,A,S intersect (n^(1-β),n^(1-β_1)]) <= (n!)^((β-β_1)γ^*(S,α)δ^*(A)+o(1)).

[p. 29] Proposition 7.6. In setup of Proposition 5.1,

ψ(n!,A,(n^(1-β),n^(1-β_1)]) <= (n!)^((β-β_1)min{γ^*(α)δ^*(A),1-γ_*(α)(1-δ^*(A))}+o(1)).

Proposition 7.7. For A subset N, 0<=β_1<β<=1/2,

ψ(n!,A,(n^(1-β),n^(1-β_1)]) <= (n!)^(int_(β_1)^β min{γ^*((1-2β_2)/(1-β_2))δ^*(A),1-γ_*((1-2β_2)/(1-β_2))(1-δ^*(A))} dβ_2+o(1)).

Lemma 7.7. Suppose a,n in N, p in P.
1. If p>sqrt(an), then ν_p(multinom(an;n,...,n))=floor(an/p)-a floor(n/p) in {0,1,...,a-1}.
2. In any case floor(an/p)-a floor(n/p)<=ν_p(multinom(an;n,...,n))<=(a-1)log_p(an).

[p. 30] Lemma 7.8. prod_(p in P:ν_p(multinom(an;n,...,n))!=floor(an/p)-a floor(n/p)) p^ν_p(multinom(an;n,...,n))=exp(o(n)).

Proposition 7.8. For S naturally regular set of primes, a>=2, k in {1,...,a-1},

ψ(multinom(an;n,...,n),k,S)=multinom(an;n,...,n)^(k d(S) θ_(a,k)/log a+o(1)).

Lemma 7.9. For any a>=2:
1. θ_(a,k)=(1/a)*sum_(ξ in R_a)(ξ^(k+1)-ξ^k)log(1-ξ^(-1)) for 1<=k<a, R_a all a-th roots of unity; 0 log 0=0.
2. kθ_(a,k)>(k+1)θ_(a,k+1), 1<=k<a.

[p. 31] Lemma 7.10. sum_(k=1..a-1) kθ_(a,k)=log a, a>=2.

Proposition 7.9. Let S be a naturally regular set of primes. Then prod_(p in S) p^ν_p(multinom(an;n,...,n))=multinom(an;n,...,n)^(d(S)+o(1)).

Proposition 7.10. Take A subset N with δ^*(A)=δ_*(A) and S subset P. Then ψ(n!,A,S)<=(n!)^(η_(S,δ(A))+o(1)).

## Notation

[p. 2–3, 10, 13–14, 17, 19–20, 36–37] N positive integers, P all primes, p_1<p_2<... the primes, [1,...,n] lcm, (r,s) gcd, φ Euler totient, P(X) polynomial with indeterminate X, x integer variable; H_n one of (1.5.a)–(1.5.d); multinom(an;n,...,n) denotes the printed multinomial with a entries n. P=P_0*prod_(i=1..u) P_i^e_i, P_0 integer, P_i primitive distinct irreducibles. For integer m>0 and p prime, ν_p(m)=k-1 if p^(k-1)|m but p^k does not divide m. {x}=fractional part for x real, #(T)=cardinality for finite T, π(x,S)=#(S intersect [1,x]), π(x)=π(x,P). For bases b>=2 and nonnegative n,C, d_(b,C)(n) counts distinct digits occurring more than C times in base b expansion of n.

[p. 10] For T subset P,
D(T)=lim_(s->1+) log(prod_(p in T)(1-p^(-s))^(-1))/log ζ(s)=lim_(s->1+) (sum_(p in T)p^(-s))/log(1/(s-1)), if exists.
(4.2) d(T)=lim_(x->inf) π(x,T)/π(x).
By PNT denominator may be replaced by x/log x. Natural regularity means d exists, implies D=d [Go,Th.14-1-2]; converse false [Ser,p.76]. Chebotarev holds with natural density [N,Th.7.11,7.11*]. Define d_*(S),d^*(S) using liminf,limsup in (4.2); analogous subscript *, superscript * notation for lower and upper γ,δ below.
S(Q)={p in P: Q has root modulo p}.

[p. 13] (5.a) λ_r: 0.8431 (r=2), 0.7907 (r=3), 0.7642 (r=4), 0.7405 (r=5), 0.5+0.5099/r+log(r-1)/(2r) (r>=6).
(5.b) θ_(a,k)=sum_(j=0..inf) (1/(ja+k)-1/(ja+k+1)), a>=2, k>=1.

[p. 14] (5.c) ψ(N,A,T)=prod_(p in T intersect P:ν_p(N) in A) p^ν_p(N), N in N, A subset N, T any set.
(5.d) ψ_1(N,T)=ψ(N,N,T); ψ_2(N,A)=ψ(N,A,P). For A={k} write ψ(N,k,T), ψ_2(N,k).
(5.e) δ^*(A)=limsup_(N->inf) #(A intersect [1,N])/N, δ_*(A) via liminf; δ(A)=δ^*(A)=δ_*(A) when equal. Density of subset of N same.
(5.f) γ^*(α)=limsup_(x->inf) #(P intersect (x,x+x^α])/(x^α/log x), 0<α<=1; γ_*(α) via liminf.

[p. 17] (5.g) h(r_1,...,r_s)=δ(r_1 N union ... union r_s N), r_i in N.
h=sum_(1<=i<=s) 1/r_i - sum_(1<=i_1<i_2<=s) 1/[r_(i_1),r_(i_2)] + sum_(1<=i_1<i_2<i_3<=s) 1/[r_(i_1),r_(i_2),r_(i_3)] - ... + (-1)^(s-1)/[r_1,...,r_s].
(5.h) η_h=1/2+int_0^(1/2) min{hγ^*((1-2β)/(1-β)),1-(1-h)γ_*((1-2β)/(1-β))} dβ, 0<=h<=1.
For r_i>=2, h<1; η_h<1 for h<1; hence η_(h(r_1,...,r_s))<1.

[p. 19] (6.a) γ^*(S,α)=limsup_(x->inf) #(S intersect (x,x+x^α])/(x^α/log x), S subset P, 0<α<=1; γ_*(S,α) via liminf. γ^*(α)=γ^*(P,α), γ_*(α)=γ_*(P,α). γ_*(S,1)<=d_*(S)<=d^*(S)<=γ^*(S,1).

[p. 20] (6.b) α(β)=(1-2β)/(1-β) (inverse of β(α)).
(6.c) η_(S,h)=d^*(S)/2+int_0^(1/2) min{hγ^*(S,α(β)),d^*(S)-(1-h)γ_*(S,α(β)),1-(1-h)γ_*(α(β))-hγ_*(P minus S,α(β))} dβ, S subset P, 0<=h<=1.
η_h=η_(P,h).

## Proofs

[p. 7] Proposition 2.5.
- [EGRS] proves binom(2n,n) is coprime to pq infinitely often for distinct odd primes p,q (in particular 15); some unit residue s modulo pq recurs infinitely often by finiteness of the residue set.

[p. 8] Theorem 3.1.
- Some (in fact infinitely many) primes p have no root of P mod p <= irreducibility over Q and degree >=2, [J,pp.138–139].
- (1.5.a)–(1.5.c) divisible by each fixed prime eventually <= definitions.
- Thus only finitely many n yield solutions <= (3.1). (The same local argument extends to any P lacking the required roots.)

[p. 12] Theorem 5.1.
- For each sequence (1.5.a)–(1.5.d), eventually there exists p|H_n with p^2 not dividing H_n, and p may be chosen outside any given finite set F <= observation preceding theorem.
- Such p cannot occur in a product of powers of exponents >=2 outside the prime divisors of P_0 <= factorization. Finiteness. [note: the theorem's printed index k is not defined; this observation uses all factors.]

[p. 21] Lemma 7.1.
- Factorizations stated in Lemma 7.1 are trivial or well known; d) uses the factorial formula a) and floor(t)=t-{t}.

Lemma 7.2.
- ν_p(n!)=sum_(j>=1) floor(n/p^j)<=sum_(j>=1)n/p^j=n/(p-1) <= Lemma 7.1a.
- n/(p-1)-ν_p(n!)=sum_(j>=1)(n/p^j-floor(n/p^j)) <= sum_(j<=log_p n)1+sum_(j>log_p n)n/p^j <= log_p n+2.
[p. 22]
- For p<=n, p^(n/(p-1)-ν_p(n!))<=np^2<=n^3; product over p<=n <= n^(3π(n)).
- π(n)=o(n), n^n=(n!)^(1+o(1)) <= PNT, Stirling. Product >=1 and <=(n!)^o(1).

Lemma 7.3.
- int_(1,inf) f dµ_1=int_0^inf µ_1(f^(-1)((τ,inf)))dτ <= int_0^inf µ_2(f^(-1)((τ,inf)))dτ=int_(1,inf) f dµ_2 <= distribution functions and decreasing f.

Proposition 7.1.
- Only lower bound needed: complement S within interval and the intervals (n^0,n^(1-β)], (n^(1-β_1),n] give upper bound by multiplying their lower bounds and dividing n!.
- Assume d_*(S)>0, choose 0<ε<min{d_*(S),β-β_1}.
- For n>=N_0 and x>=n^(1-β+ε), π(x,S)>=(d_*(S)-ε)int_2^x dt/log t <= PNT and lower natural density.
- For n>=N_1, π(n^(1-β),S)<=n^(1-β)<=(n^(1-β+ε)-2)(d_*(S)-ε)/log(n^(1-β+ε))<=(d_*(S)-ε)int_2^(n^(1-β+ε)) dt/log t.
- For n>max{N_0,N_1,2}, µ_1(A)=(d_*(S)-ε)int_(A intersect (n^(1-β+ε),n^(1-β_1)]) dt/log t; µ_2(A)=#(A intersect S intersect (n^(1-β),n^(1-β_1)]).
[p. 23]
- µ_1((1,x])=0<=µ_2((1,x]) for x<=n^(1-β+ε); same inequality for x>=n^(1-β+ε) by the two bounds.
- log(prod_(p in S intersect (n^(1-β),n^(1-β_1)])p^(n/(p-1)))=int log(t^(n/(t-1))) dµ_2 >= int log(t^(n/(t-1))) dµ_1 <= Lemma 7.3, where >= is the asserted comparison.
- Integral on right equals (d_*(S)-ε)n int_(n^(1-β+ε))^(n^(1-β_1)) dt/(t-1)=(d_*(S)-ε)n log((n^(1-β_1)-1)/(n^(1-β+ε)-1)) >= (d_*(S)-ε)n log(n^(1-β_1)/n^(1-β+ε))=(d_*(S)-ε)n(β-β_1-ε)log n >= (d_*(S)-ε)(β-β_1-ε)log n!.
- Replacing n/(p-1) with ν_p(n!) costs o(log n!) <= Lemma 7.2; ε arbitrarily small. For d_*=0 the lower bound is trivial.

Proposition 7.2.
- ψ_1(p_1*...*p_n,S)=prod_(p in S:p<=p_n)p <= prod_(p in S:p<=p_n)p_n <= p_n^((d+o(1))n).
- For every ε>0, p_1*...*p_n >= (p_n^(1-ε))^(n-p_n^(1-ε))=p_n^((1-ε)(n-o(n))) (PNT).
- Let ε tend to 0; result.

Lemma 7.4.
- ν_p([1,...,n])>=ν_p(p_1*...*p_(π(n))) <= Lemma 7.1b,c, hence lcm>=primorial.
- [1,...,n]/(p_1*...*p_(π(n)))=prod_(p<=sqrt(n))p^(floor(log_p n)-1)<=prod_(p<=sqrt(n))n=n^π(sqrt(n))<=n^sqrt(n)=exp(o(n))=(p_1*...*p_(π(n)))^o(1).
- PNT improves n^sqrt(n) to exp(O(sqrt(n)))=O(1)^sqrt(n).

[p. 24] Proposition 7.3.
- ψ_1([1,...,n],S)=[1,...,n]/ψ_1([1,...,n],P minus S)
  <= (p_1*...*p_(π(n)))^(1+o(1))/ψ_1(p_1*...*p_(π(n)),P minus S) <= Lemma 7.4.
- RHS=(p_1*...*p_(π(n)))^o(1)*ψ_1(p_1*...*p_(π(n)),S) <= (p_1*...*p_(π(n)))^(d+o(1)) <= [1,...,n]^(d+o(1)) <= Proposition 7.2 and Lemma 7.4.

Lemma 7.5.
- Given ε>0 choose M>0 so x>=M implies γ_*(S,α)-ε <= #(S intersect (x,x+x^α])/(x^α/log x) <= γ^*(S,α)+ε.
- Take x>max{M,2^(1/ε)}, x^(-α)t>1/ε, t<=x. x_0=x, x_(k+1)=x_k+x_k^α; choose n with x_n<=x+t<x_(n+1).
- #(S intersect (x,x+t])<=sum_(k=0..n)#(S intersect (x_k,x_(k+1)]) <= (γ^*(S,α)+ε)sum_(k=0..n)(x_(k+1)-x_k)/log x_k <= (γ^*(S,α)+ε)(x_(n+1)-x_0)/log x <= (γ^*(S,α)+ε)((x+t)+(x+t)^α-x)/log x <= (γ^*(S,α)+ε)(1+2ε)t/log x.
[p. 25]
- If ε<min{γ_*(S,α),1/2}, #(S intersect (x,x+t])>=sum_(k=0..n-1)#(S intersect (x_k,x_(k+1)]) >= (γ_*(S,α)-ε)sum_(k=0..n-1)(x_(k+1)-x_k)/log x_k >= (γ_*(S,α)-ε)(x_n-x_0)/log(2x) >= (γ_*(S,α)-ε)((x+t)-(x+t)^α-x)/((1+ε)log x) >= (γ_*(S,α)-ε)(1-2ε)t/((1+ε)log x).
- Limits give desired inequalities; for 0<α<β<=1 choose t=x^β => γ_*(S,α)<=γ_*(S,β)<=γ^*(S,β)<=γ^*(S,α).

Proposition 7.4.
- Set f(β)=min{hγ^*((1-2β)/(1-β)),1-(1-h)γ_*((1-2β)/(1-β))}; increasing, hence Riemann integrable <= Lemma 7.5. η_h=1/2+int_0^(1/2) f(β)dβ.
- (5.8) gives
(7.1) f(β)=h for 0<=β<=5/17.
- (5.9) gives for 5/17<=β<9/29:
(7.2) f(β)<=1.01h if 0<=h<=1/2; <=0.01+0.99h if 1/2<=h<=1.
[p. 26]
- (5.10) gives for 9/29<=β<5/16:
(7.3) f(β)<=1.031h if 0<=h<=1/2; <=0.031+0.969h if 1/2<=h<=1.
- For 5/16<=β<23/73, use (5.2),(5.11):
(7.4) f(β)<=min{2h(1-β)/(1-2β),1-(1-h)*0.4}, equal to
  - 2h(1-β)/(1-2β) if 0<=h<=81/446;
  - 2h(1-β)/(1-2β) if 81/446<h<=9/49 and 5/16<=β<(3-8h)/(6-6h);
  - 0.6+0.4h if 81/446<h<=9/49 and (3-8h)/(6-6h)<=β<23/73;
  - 0.6+0.4h if 9/49<h.
- For 23/73<=β<19/59:
(7.5) f(β)<=min{2h(1-β)/(1-2β),1-(1-h)*0.09}, equal to
  - 2h(1-β)/(1-2β) if 0<=h<=1911/7811;
  - 2h(1-β)/(1-2β) if 1911/7811<h<=2457/9757 and 23/73<=β<=(91-191h)/(182-182h);
  - 0.91+0.09h if 1911/7811<h<=2457/9757 and (91-191h)/(182-182h)<β<=19/59;
  - 0.91+0.09h if 2457/9757<h.
- For 19/59<=β<=1/2:
(7.6) f(β)<=min{2h(1-β)/(1-2β),1}, equal to
  - 2h(1-β)/(1-2β) if 0<=h<=21/80 and 19/59<=β<=(1-2h)/(2-2h);
  - 1 if 0<=h<=21/80 and (1-2h)/(2-2h)<=β<=1/2;
  - 1 if 21/80<=h<=1.
[p. 27]
- Integrate (7.1)–(7.6). Exact upper bounds on η_h in each range:
  - 0<=h<=81/446: 1/2+7889807h/7888000-(h/2)log(8/3)+(h/2)log((1-h)/h).
  - 81/446<=h<=9/49: 142/365+927760711h/575824000-(h/2)log(2920/243)+h log((1-h)/h).
  - 9/49<=h<=1911/7811: 2929/5840+575068511h/575824000-(h/2)log(73/27)+(h/2)log((1-h)/h).
  - 1911/7811<=h<=2457/9757: 585049/1722800+56417848469h/33973616000-(h/2)log(430700/51597)+h log((1-h)/h).
  - 2457/9757<=h<=21/80: 34999/68912+33713699749h/33973616000-(h/2)log(59/21)+(h/2)log((1-h)/h).
  - 21/80<=h<=1/2: 47263/68912+10680739749h/33973616000.
  - 1/2<=h<=1: 23308441749/33973616000+10665174251h/33973616000.
- Bound coefficients by printed decimals (Proposition 7.4).

Lemma 7.6.
- Upper bound follows from lower bound for N minus A.
- Take 0<ε<δ_*(A), integer M>1/ε with #(A intersect [1,x])>=ε#(N intersect [1,x]) for x>=M; N large enough that Ma_N<b_N.
- For x>=Ma_N, #(A intersect (a_N,x])=#(A intersect [1,x])-#(A intersect [1,a_N])>=ε#(N intersect [1,x])-a_N>=(ε-1/M)#(N intersect [1,x])>(ε-1/M)#(N intersect (a_N,x]).
[p. 28]
- µ_1(X)=(ε-1/M)#(X intersect N intersect (a_N,b_N]); µ_2(X)=#(X intersect A intersect (a_N,b_N])+#(X intersect N intersect (a_N,Ma_N]).
- F(A,N)+log M >= (ε-1/M)F(N,N) <= Lemma 7.3 with f(t)=1/t.
- F(N,N)->inf since a_N=o(b_N) => liminf F(A,N)/F(N,N)>=(ε-1/M); M arbitrarily large, ε arbitrarily close to δ_*(A) unless zero (trivial).

Proposition 7.5 (restatement of Proposition 6.1).
- Choose β_1<β_2<β. ψ_1(n!,(n^(1-β),n^(1-β_2)])=(n!)^(β-β_2+o(1)) <= Proposition 7.1. Prove with β_2 instead of β then take limit β_2->β.
- For n^(1-β_2)<p<=n, ν_p(n!)=floor(n/p)<n^β_2 (p>sqrt(n)). For integer c>0, c<n^β_2, ν_p(n!)=c iff p in (n/(c+1),n/c] within that range.
- Interval length n/(c(c+1))=(c/(c+1))*(n^(1-α)/c^(2-α))*(n/c)^α >= (c/(c+1))^(1-α)*n^(1-α-(2-α)β_2)*(n/(c+1))^α = (c/(c+1))^(1-α)*n^((2-α)(β-β_2))*(n/(c+1))^α.
- Thus γ_*(S,α)+o(1) <= #(S intersect (n/(c+1),n/c]) / ((n/(c(c+1)))/log(n/(c+1))) <= γ^*(S,α)+o(1) <= Lemma 7.5. Errors uniform in admissible c (maximum E_n tends to zero).
- For p in (n/(c+1),n/c], log(n/(c+1))<log p<=log(n/c).
[p. 29]
- Log of ψ(n!,A,S intersect (n^(1-β_2),n^(1-β_1)]) >= log(prod_(n^β_1<c<floor(n^β_2)-1:c in A) prod_(n/(c+1)<p<=n/c:p in S)p^c)
  >= sum_(n^β_1<c<floor(n^β_2)-1:c in A) (γ_*(S,α)+o(1))*(n/(c(c+1)))/log(n/(c+1))*log(n/(c+1))*c
  = (γ_*(S,α)+o(1))*sum_(n^β_1<c<floor(n^β_2)-1:c in A) n/(c+1).
- Last expression >= (γ_*(S,α)+o(1))*(δ_*(A)+o(1))*sum_(c=floor(n^β_1)+1..floor(n^β_2)-2)n/(c+1) <= Lemma 7.6 as reason for inequality.
- Equals (γ_*(S,α)δ_*(A)+o(1))*n*(log(n^β_2)-log(n^β_1))=((β_2-β_1)γ_*(S,α)δ_*(A)+o(1))log(n!) <= harmonic sum, Stirling. Upper bound analogous.

Proposition 7.6.
- Proposition 7.5 with S=P gives direct upper bound γ^*(α)δ^*(A) times β-β_1 in exponent.
- Proposition 7.5 applied to N minus A gives a lower bound with γ_*(α)(1-δ^*(A)); subtract from total interval contribution β-β_1 (Proposition 7.1).
- Take min of the two upper bounds; lower bound follows by complement.

Proposition 7.7.
- α(β)=(1-2β)/(1-β), 0<β<1/2.
- Apply Proposition 7.6 on small subintervals of [β_1,β], using α at the endpoint in each interval; sum logs, take Riemann integral <= Lemma 7.5.
- At β=1/2 take limit using Proposition 7.1 to bound remaining interval.

Lemma 7.7.
[p. 30]
- For x>=0, floor(ax)-a floor(x) in {0,...,a-1}.
- For k>log_p(an), floor(an/p^k)-a floor(n/p^k)=0.
- Lemma 7.1d gives both parts; for p>sqrt(an) only first term can contribute.

Lemma 7.8.
- All p with ν_p different from floor(an/p)-a floor(n/p) satisfy p<=sqrt(an) <= Lemma 7.7.
- Product over p<=sqrt(an) of p^(a log_p(an))=prod_(p<=sqrt(an))(an)^a=(an)^(aπ(sqrt(an))) <= (an)^(a sqrt(an))=exp((log a+log n)a^(3/2)sqrt(n))=exp(o(n)).
- Hence product of exceptional prime powers is exp(o(n)); PNT could improve bound on π(sqrt(an)).

Proposition 7.8 (restates Proposition 6.2).
- Replace ν_p(multinom(an;n,...,n)) by floor(an/p)-a floor(n/p) <= Lemma 7.8 (cost exp(o(n))).
- This equals k iff j+k/a<=n/p<j+(k+1)/a for some j in N union {0}; equivalently p/n in I_j=(a/(ja+k+1),a/(ja+k)].
- log(prod_(p in S:p/n in I_j)p)=n*(a/(ja+k)-a/(ja+k+1))*d(S)+o(n) <= PNT and natural density.
- Tail for J in N: limsup_(n in N,n->inf) (1/n)*sum_(j=J+1..inf) log(prod_(p in S:p/n in I_j)p) <= limsup_(n->inf)(1/n)*sum_(p<=n/J)log p=limsup_(n->inf)(1/n)*(n/J+o(n))=1/J. Thus interchange n limit and j sum.
- Log of product of powers p^k is k*a*n*d(S)*θ_(a,k)+o(n); Stirling applied to (1.5.d) gives log multinom(an;n,...,n)=an log a+o(n).

Lemma 7.9.
[p. 31]
- 1. S_(a,k)(x)=sum_(j>=0)(x^(ja+k)/(ja+k)-x^(ja+k+1)/(ja+k+1)); θ_(a,k)=S_(a,k)(1).
- S'_(a,k)(x)=(x^k-x^(k-1))/(x^a-1) <= geometric series.
- Denominator product of distinct linear factors (source says "over p_1 p_2 ... p_n" [note: as printed]); partial fractions use ξ*lim_(x->ξ)(x^a-1)/(x-ξ)=a for ξ in R_a. Integrate to obtain formula.
- 2. kθ_(a,k)-(k+1)θ_(a,k+1)=int_0^1 k(x^k-x^(k-1))/(x^a-1) dx - int_0^1 (k+1)(x^(k+1)-x^k)/(x^a-1) dx
  = int_0^1 (kx^(k-1)-(k+1)x^k)/(1+x+...+x^(a-1)) dx
  = [(x^k-x^(k+1))/(1+x+...+x^(a-1))]_0^1 + int_0^1 (x^k-x^(k+1))*(1+2x+...+(a-1)x^(a-2))/(1+x+...+x^(a-1))^2 dx > 0 <= integration by parts.

Lemma 7.10.
- Change summation order in Lemma 7.9.1; sum_(ξ in R_a minus {1}) log(1-ξ^(-1))=log a. Gives claimed sum.

Proposition 7.9.
- Proposition 7.8 for all 1<=k<a and Lemma 7.10 (large valuations negligible by Lemma 7.7–7.8) give total exponent d(S).

Proposition 7.10.
- ψ(n!,A,S intersect [2,sqrt(n)])<=(n!)^(d^*(S)/2+o(1)) <= Proposition 7.1.
- For 0<=β_1<=β<1/2, ψ(n!,A,S intersect (n^(1-β),n^(1-β_1)])<=(n!)^((β-β_1)γ^*(S,α(β))δ(A)+o(1)) <= Proposition 7.5.
- By Proposition 7.1 and lower bound in Proposition 7.5 applied to the complement of A in S, same product <= (n!)^((β-β_1)*(d^*(S)-(1-δ(A))γ_*(S,α(β)))+o(1)).
[p. 32]
- By complement contributions in P and P minus S, same product <= (n!)^((β-β_1)*(1-(1-δ(A))γ_*(α(β))-δ(A)γ_*(P minus S,α(β)))+o(1)).
- Take minimum and integrate for p in (sqrt(n),n] as in Proposition 7.7; multiply bound for smaller primes to obtain η_(S,δ(A)).

8. Proofs.

Proposition 2.1.
- Induct on l; l=0 is prime k-tuple conjecture. For l>0 choose prime p not dividing any a_i-b_l, 1<=i<=k.
- Enlarge a_1,...,a_k to a_1,...,a_K with (1) residues mod p all except b_l; (2) a_i!=b_j for 1<=i<=K,1<=j<=l; (3) no complete residue system mod any prime.
- Feasible: K-k=p-1-k', k' number of distinct residues of original a_i mod p. Only finitely many primes need consideration in (3); choose new a_i congruent to a_1 modulo each of these other primes, with (1),(2) <= CRT.
- Induction hypothesis => infinitely many n with n+a_1,...,n+a_K prime, n+b_1,...,n+b_(l-1) composite.
- Choose n large with n+a_i>p, n+b_l>p. Then n+a_i not ≡0 mod p, hence n+b_l≡0 mod p <= condition (1). Thus n+b_l composite.

Proposition 2.2.
- For M,e,m_i as in Conjecture 2.1, append m_i's to list until all unit classes mod M occur (repetitions allowed).
- Let d_0,...,d_(s-1) be all distinct shifts mod M such that (m_i+d_j,M)=1 for all 1<=i<=e,0<=j<=s-1.
- If M=q_1^g_1*...*q_r^g_r, then d_j=j*q_1*...*q_r, 0<=j<=s-1, s=q_1^(g_1-1)*...*q_r^(g_r-1).
- CRT gives positive a_(ij) ≡ m_i+d_j mod M satisfying prime k-tuple hypothesis, ordered a_10<a_20<...<a_e0<a_11<...<a_e1<...<a_(e,s-1).
- Prime-composite (k,l)-tuple conjecture => infinitely many positive n for which all n+a_(ij) prime, every other integer between n+a_10 and n+a_(e,s-1) composite.
- For such n, some j gives n+a_1j,...,n+a_ej as consecutive primes satisfying (2.1) (n+d_j ≡0 mod M).

[p. 33] Theorem 2.2.
- Put M=r'; choose m_1,...,m_e whose partial products m_1,m_1*m_2,...,m_1*...*m_e run over all unit residues mod M.
- Infinitely many n with d|p_1*...*p_n and p_(n+j) ≡ m_j mod r' for j<=e <= Conjecture 2.1 and Theorem 2.1c)1.i–ii.
- Put t=(p_1*...*p_n)/d. It is a unit mod r'; some 1<=k<=e has s' ≡ t*p_(n+1)*...*p_(n+k) mod r'.
- Multiply by d to obtain rx+s=p_1*...*p_(n+k) for integer x.

Theorem 2.1.
- a),b) eventual divisibility by r gives r|s necessary and sufficient for all sufficiently large n. c)1: d divides square-free primorial, and if p|r' but p does not divide d, then p divides RHS for large n but not s' in divided equation.
- c)3 <= Propositions 2.1–2.2 and Theorem 2.2.
- c)2 For sufficiently large n (all prime divisors of d <=p_n), write r'x+s'=t*p_(j+1)*...*p_n [t,j as in source: fixed initial product after division by d]. RHS and s' coprime to r'. φ(r')=1 => all large n work, so assume φ(r')>1.
- Let s'_n be least nonnegative residue of t*p_(j+1)*...*p_n mod r', l=#values v taken infinitely often; L=#pairs (v,w), v!=w, with s'_n=v,s'_(n+1)=w infinitely often. l(l-1)>=L.
- Every unit class u (2<=u<r', (u,r')=1) has infinitely many primes (Dirichlet), so some 1<=v,w<=r' have w≡uv (mod r') and occur as such transitions infinitely often. L>=φ(r')-1 => l(l-1)>=φ(r')-1.
- Solve: l>=(1+sqrt(4φ(r')-3))/2 or l<=(1-sqrt(4φ(r')-3))/2. Latter <0, impossible. For r'=1,2,3,4,6, φ=1 or 2 and bound >φ(r')-1; all residues occur infinitely often.
- d)1 Assume 0<=s<=r-1. For s>0 choose p with ν_p(s)<ν_p(r); l=ν_p(s)+1. Every solution has p^l not dividing multinom(an;n,...,n), hence p^l not dividing binom(2n,n) because latter divides former.
- #(1<=n<=N:p^l does not divide binom(2n,n))=O(N^(1-log 2/log p+1/(p log p))*(log N)^(l-1)) <= [San].
- Thus density 0 for s>0. Every n solves exactly one residue equation 0<=s<=r-1; density 1 for s=0.
- d)2 Choose p,q in F not exceeding a, u=ν_p(s), v=ν_q(s). Any solution n has at most u nonzero base-p digits and at most v nonzero base-q digits <= Lemma 7.1d. Finitely many such n <= [SenS].

Heuristic justification of Conjecture 2.3 (not a proof).
- For coprime b_j, expect statistical independence of digits in different bases. With up to l digits in base b, probability all digits in B subset {0,...,b-1} is (#(B)/b)^l, approximately (#(B)/b)^log_b n for most n.
[p. 34]
- Joint probability about prod_(j=1..g)(#(B_j)/b_j)^log_(b_j)n=n^(sum_(j=1..g)log_(b_j)#(B_j)-g).
- Sum over n diverges if (2.5) holds; Borel-Cantelli heuristic suggests infinitely many qualifying n. First part of conjecture similarly motivated, no proof given.

Proposition 2.3.
- Assume Conjecture 2.2.1 hypothesis. For n solving (2.2) and every p in F, p^(ν_p(s)+1) does not divide multinom(an;n,...,n).
- Lemma 7.1d => at most ν_p(s) occurrences of digits >=p/a in base p expansion of n.
- C=max_{p in F} ν_p(s), so d_(p,C)(n)<=ceil(p/a), p in F.
- sum_(p in F) log_p d_(p,C)(n)<=sum_(p in F) log_p ceil(p/a)<#(F)-1 <= Conjecture 2.2.1 hypothesis.
- Conjecture 2.3.1 permits only finitely many such n, giving Conjecture 2.2.1.

Proposition 2.4.
- Part 1 is [BereH,Th.1.1].
- Part 2: ν_2(binom(2n,n)) equals number of ones in binary expansion of n <= Kummer [K].
- i) At least l ones => solution s=0. ii) binom(2n,n) even for n>0 => no odd s (apart from n=0 in statement).
- iii) If 2|s, 4 does not divide s, only n powers of 2 are candidates. Sequence (binom(2^(k+1),2^k))_(k=1..inf) converges in Z_2 [BereH,Prop.2.1], hence exactly one of s=2,6,10,...,2^l-2 is taken infinitely often mod 2^l.
- Remaining case l>ν_2(s)>=2; t=ν_2(s). Candidates n=2^(e_1)+...+2^(e_t) with e_1>...>e_t>=0; D(n)=(e_1-e_2,...,e_t-e_(t+1)), e_(t+1)=0.
- D(n)=(d_1,...,d_t), D(n')=(d'_1,...,d'_t) define equivalence iff for every i, d_i=d'_i or both >=l-3. Equivalent n,n' give binom(2n,n)≡binom(2n',n') mod 2^l <= [DaviW,Th.2]. This corresponds to inserting a zero into a block of at least l-3 zeros or deleting from a block of at least l-2 zeros.
- Infinitely many solutions require one with a component of D(n)>=l-3; test all n with exactly t ones and maximal D(n) component exactly l-3.
[p. 35]
- If any test succeeds, infinitely many solutions by varying a long block; otherwise finitely many. Equivalence classes characterize all solutions.

Proposition 4.2.
- Upper bound <= Propositions 7.1,7.2,7.3; lower bound via complement.

Proposition 4.1.
- For (1.5.a)–(1.5.c) use Proposition 4.2; for (1.5.d) Proposition 7.9.

Theorem 4.1.
- |Q(x)|~|P(x)|^(deg Q/deg P) as |x|->inf [note: printed ~, which need not have leading constant 1 for arbitrary leading coefficients].
- For solution P(x)=H_n, Q(x)|prod_(p in S(Q))p^ν_p(H_n)=ψ_1(H_n,S(Q)).
- Proposition 4.1 bounds the RHS by H_n^(d(S(Q))+o(1)), incompatible for large n with d(S(Q))<deg Q/deg P.

Lemma 5.1.
- Lemma 7.5 with S=P.

Lemma 5.2.
- Lemmas 7.9 and 7.10.

Proposition 5.1.
- Proposition 7.5 with S=P.

Proposition 5.2.
- Part 1 <= Proposition 7.8 with S=P.
- Part 2 <= part 1 and Lemma 5.2.3: product over k=1,...,a-1 has exponent 1+o(1), so remaining prime powers contribute o(1).

Proposition 5.3.
- Proposition 7.4 gives piecewise bound (η_(1/r)<=λ_r by substitution).

Theorem 5.2.
- a) For A=rN, ψ_2(n!,rN)<=(n!)^(η_(1/r)+o(1)) <= Propositions 7.1,7.7 and definition of η.
- Proposition 5.3 gives
(8.1) ψ_2(n!,rN)<=(n!)^(λ_r+o(1)).
- Products prod_(i:r|e_i) P_i^e_i and prod_(i:r does not divide e_i) P_i^e_i are coprime polynomials; only finitely many primes can divide both evaluated at any x.
- Thus finite set F exists such that P(x)=n! implies |prod_(i:r|e_i)P_i(x)^e_i| divides ψ_2(n!,rN)*ψ_1(n!,F). (Include any fixed exceptional primes from P_0.)
- |prod_(i:r|e_i)P_i(x)^e_i|~|P(x)|^((1/deg P)*sum_(i:r|e_i)e_i deg P_i) as |x|->inf, with ~ as printed. ψ_1(n!,F)=(n!)^o(1) <= Proposition 7.1.
- Therefore
(8.2) ψ_2(n!,rN)>=(n!)^((1/deg P)*sum_(i:r|e_i)e_i deg P_i+o(1)).
- (8.1),(8.2) contradictory for sufficiently large n by strict degree inequality.
- b) Immediate from Lemma 7.4: contribution beyond square-free part is negligible, so a multiple factor cannot account for positive degree fraction (outside finite shared primes).
- c) Trivial: primorial square-free.
- d) Neglect finite prime set <= Proposition 7.8. By Proposition 5.2 the part of H_n from valuations divisible by r has exponent (r/log a)*sum_(k=1..floor((a-1)/r)) kθ_(a,kr)+o(1); combine with degree lower bound as in a).

Theorem 5.3.
- As in proof of Theorem 5.2, replace rN by union of r_j N; a) directly use η_(h(r_1,...,r_s)) from Propositions 7.1,7.7, no need for Proposition 5.3; d) sum over l<a divisible by at least one r_j.

[p. 36] Theorem 5.4.
- (5.13) or (5.14) improve Proposition 5.3 via integral for η_(1/r); i),ii) then follow from Theorem 5.3 with s=1.
- Conjecture 5.1 gives corresponding bound with exponent δ(rN)=1/r for all primes; use Theorem 5.3 proof for iii).

Lemma 6.1.
- Lemma 7.5.

Proposition 6.1.
- Proposition 7.5.

Proposition 6.2.
- Proposition 7.8.

Theorem 6.1.
- Same degree comparison as Theorem 5.3. Finite shared-prime contribution negligible.
- a) Apply Proposition 7.10 to S and A of statement, giving η_(S,δ(A)).
- d) For each valuation k=1,...,a-1, only primes in union_(i in B:e_i|k) S(P_i) can contribute (apart from finitely many exceptions); use Proposition 6.2 and negligible large valuations (Proposition 5.2.2).

## Computations

[p. 36] Appendix A, Table 1: approximate θ_(a,k), 1<=k<a<=9. Rows indexed by a, columns by k=1,...,a-1:
- a=2: .6931
- a=3: .6046, .2470
- a=4: .5660, .2194, .1272
- a=5: .5455, .2042, .1151, .0776
- a=6: .5333, .1948, .1075, .0713, .0523
- a=7: .5255, .1885, .1024, .0669, .0485, .0376
- a=8: .5201, .1842, .0988, .0639, .0459, .0352, .0284
- a=9: .5163, .1810, .0961, .0615, .0438, .0334, .0267, .0221

No numerical method or runtime given for Table 1. Lemma 5.2.1 gives a closed form. The exact piecewise constants computed in proof of Proposition 7.4 (pp.25–27) were checked by Maple (p.3); no code or runtime given. No computational search for solutions performed in this paper.

## Remarks

[p. 4] Conjecture 2.1 could be strengthened to density 1/φ(M)^e of n satisfying (2.1).
[p. 5] Question. Can (2.3) hold with #(F)>=2? Analogous question for borderline equality in Conjecture 2.3; conjecturally negative, authors state available transcendence techniques insufficient.
[p. 6] Conjecture 2.3 is closely related to [FU,Conj.2']. Remark 2.1. Conjecture 2.3.1 might hold for merely pairwise multiplicatively independent b_j (log b_i/log b_j irrational for i!=j). Conjecture 2.3.2 cannot be extended directly: b_1=4,b_2=6,B_1={0,2},B_2={1,3,5} counterexample. A modified formulation may work; here interest restricted to prime b_j.
[p. 7] Example 2.3 suggests Proposition 2.4.1 might still extend for sufficiently large p (depending on a). Conjecture 2.2 seems harder for r divisible by >=3 primes. Graham's $1000 question: is (binom(2n,n),105)=1 for infinitely many positive n? Since log_3 2+log_5 3+log_7 4≈0.631+0.683+0.712=2.026>2, Conjecture 2.2 predicts yes, similarly for any product of three distinct odd primes.
[p. 8] Remark 3.1. Theorem 4.1 extends Theorem 3.1 to (1.5.d), hence for all four sequences (1.4) has finitely many solutions for "most" polynomials of degree >=2 (Remark 4.2).
[p. 9] Problem A. Does (x^2-2)(x^2-7)(x^2-14)=p_1*...*p_n have infinitely many solutions?
Problem B. Do (x^2-13)(x^2-17)(x^2-221)=n! and (x^2-13)(x^2-17)(x^2-221)=[1,2,...,n] have infinitely many solutions?
[p. 10] Remark 4.1. S(Q) naturally regular [Ser,p.76], hence d in Theorem 4.1 exists; no upper/lower distinction needed.
[p. 12] Problem C. Does x(x+1)(x+2)(x^5-x-1)=H_n have infinitely many solutions for H_n in (1.5.a)–(1.5.d)?
Remark 4.2. Example 4.6 implies finiteness for "most" P with a large irreducible factor; most degree-d polynomials over Q have Galois group S_d [vW]. Strengthens Remark 3.1.
[p. 14] Expected ψ_2(n!,rN) roughly (n!)^(1/r); difficulty at small p. Erdős–Graham [EG,p.77] ask if for every k some n makes ν_2(n!),ν_3(n!),...,ν_(p_k)(n!) even; answered affirmatively [Be]. Paper says contribution of big p (say p>n^c for some constant c) satisfying condition easy to estimate but only (n!)^o(1); focus on primes p>sqrt(n). [note: statement about p>n^c is as printed, without a range for c.]
[p. 15–16] Expect γ_*(α)=γ^*(α)=1 for all 0<α<=1; Maier [E3] disproves approximate log x primes in (x,x+log^2 x]. Erdős suggests (π(x+y)-π(x))/(y/log x)->1 when x->inf and y grows faster than every power of log x, implying (5.14).
[p. 17] Remark 5.1. For a=2 [Sár] proves a finer version of Proposition 5.2.2 for another purpose.
Remark 5.2. Theorem 5.3 needs no b),c) in view of Theorem 5.2.
[p. 18] Remark 5.3. Conjecture 5.1 may hold for any "reasonable" A, but one can construct a density-0 set A with ψ(n!,A,(1,sqrt(n)])=Ω((n!)^(1/2+o(1))).
[p. 19] No results then known about γ_*(S,α),γ^*(S,α) for general S. Expected for reasonable S: γ_*(S,α)=d(S)γ_*(α), γ^*(S,α)=d(S)γ^*(α); would strengthen applications of Theorem 6.1a beyond Theorem 5.3a.
[p. 20] Remark 6.1. No need for b),c) of Theorem 6.1 as for Theorem 5.3. Part d) is best possible with method; a) might be sharpened by splitting A into residue classes modulo [r_1,...,r_s] and letting S vary, but complicated bound could be worse because little is known about γ_*(S,α),γ^*(S,α).
[p. 36–37] Appendix B definitions included under Notation. Reference list (pp.37–39) omitted except references used by arguments below, as protocol requires.

## Cites

[p. 37–39] Source citation labels retained:
- [EO] Erdős–Obláth 1937: factorial equations x^k +/- y^k=n!, m! +/- n!=x^k; results for x^k-1, overload approach.
- [PolS] Pollack–Shapiro 1973: x^4-1=n! has no solutions.
- [O] Overholt 1993: weak Szpiro implies finiteness of Brocard equation.
- [BereO] Berend–Osgood 1992: density-0 set of n with P(x)=n!, deg P>=2.
- [Luca] Luca 2002: ABC implies finiteness.
- [Lucas2] Lucas 1878, [Lucas3] Lucas 1891: x^k +/- y^k=primorial obstruction.
- [NPP] Nelson–Penney–Pomerance 1974: conjectured solutions to x(x+1)=primorial.
- [HaL] Hardy–Littlewood 1923: prime k-tuple conjecture.
- [Lucas1] Lucas 1878: binomial residues (2.4).
- [FU] Furstenberg 1970: related Cantor-set conjecture.
- [EGRS] Erdős–Graham–Ruzsa–Straus 1975: digit restrictions in two bases; binomial coefficients coprime to pq, Proposition 2.5.
- [Gu1] Guy 1981, [Gr] Graham personal communication: question about binom(2n,n) coprime to 105.
- [J] Janusz 1973: irreducible degree>=2 polynomial lacks roots mod infinitely many primes.
- [Wy] Wyman 1979: reciprocity, Galois groups and prime-root density.
- [BereB] Berend–Bilu 1996: decision algorithm for polynomial roots modulo all primes.
- [A] Ax 1967, [FrS] Fried–Sacerdote 1976: broader decidability.
- [BoS] Borevich–Shafarevich 1966: polynomial with roots modulo every integer, r=13,s=17.
- [Go] Goldstein 1971, [Ser] Serre 1973, [N] Narkiewicz 1990: prime densities, natural regularity of S(Q), Chebotarev.
- [Wa] Washington 1982: cyclotomic prime divisors.
- [CaF] Cassels–Fröhlich 1990: density of prime divisors of X^3-2.
- [vW] van der Waerden 1933: prevalence of symmetric Galois group.
- [EG] Erdős–Graham 1980, [Be] Berend 1997: parity of valuations of factorials.
- [Mon] Montgomery 1971: bound (5.2).
- [Mi] Mitsui 1968, [So1] Sokolovskii 1967, [So2] Sokolovskii 1968: PNT error bound.
- [I] Ivić 1985: PNT error oscillation, RH gap bound.
- [Ho] Hoheisel 1930: prime existence in short intervals.
- [Cr] Cramér 1937: conjectural prime gaps.
- [He3] Heath-Brown 1988: (5.3),(5.8).
- [LoY] Lou–Yao 1992: (5.4),(5.5),(5.9),(5.10).
- [BakH] Baker–Harman 1996: (5.6),(5.11).
- [BakHP] Baker–Harman–Pintz 2001: (5.7),(5.12).
- [E3] Erdős 1985: Maier counterexample and interval conjecture; [E1] Erdős 1981 related question.
- [Sár] Sárközy 1985: refined binomial large-valuation estimate.
- [San] Sander 1991: count of n for which p^l does not divide central binomial coefficient.
- [SenS] Senge–Strauss 1973: finiteness of integers with bounded nonzero digit counts in two bases.
- [BereH] Berend–Harmse 1998: Theorem 1.1 (odd-prime-power residues), Proposition 2.1 (2-adic convergence).
- [K] Kummer 1852: number of ones in binary expansion equals ν_2(binom(2n,n)).
- [DaviW] Davis–Webb 1993: prime-power binomial congruence, Theorem 2.
