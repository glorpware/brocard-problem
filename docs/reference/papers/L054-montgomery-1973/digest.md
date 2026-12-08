L054 | pp 1-16 of 16 | done

# The large sieve

## Results

[p. 1] Let N>0 and M be integers, a_n arbitrary complex numbers, and
(1.1) S(x)=sum_(n=M+1..M+N) a_n e(nx), e(x)=exp(2πix).
Let x_1,...,x_R be real and distinct mod 1. The basic large sieve inequality is
(1.2) sum_(r=1..R) |S(x_r)|^2 <= Δ(N,δ) sum_(n=M+1..M+N) |a_n|^2,
(1.3) δ=min_(r!=s) ||x_r-x_s||.
Here ||x|| is distance to nearest integer. Δ(N,δ)>=N (take all a_n=1, x_1=1). Also int_0^1 sum_(r=1..R)|S(x_r+x)|^2 dx=R sum_(n=M+1..M+N)|a_n|^2; equally spaced x_r give δ=1/R and Δ(N,δ)>=δ^(-1).

Theorem 1. Let S(x),δ be as in (1.1),(1.3), respectively. Then
(1.4) sum_(r=1..R)|S(x_r)|^2 <= (N+δ^(-1)) sum_(n=M+1..M+N)|a_n|^2.
Moreover, if
(1.5) δ_r=min_(s!=r)||x_r-x_s||
for all r, then
[p. 2]
(1.6) sum_(r=1..R)(N+(3/2)δ_r^(-1))^(-1)|S(x_r)|^2 <= sum_(n=M+1..M+N)|a_n|^2.
Previous permissible Δ: πN+δ^(-1) [6], 2 max(N,δ^(-1)) [2,17], N+2δ^(-1) [1]. Examples with Δ=N+δ^(-1)-1 [3] show (1.4) nearly sharp. The weighted estimate (1.6) is useful for irregularly spaced Farey fractions.

Corollary 1. Let 𝒩 be a set of Z integers in [M+1,M+N]. For each prime p let ω(p) be the number of residue classes mod p containing no element of 𝒩. Then
(1.7) Z <= L^(-1),
where
(1.8) L=sum_(q<=z)(N+(3/2)qz)^(-1) μ(q)^2 prod_(p|q) (ω(p)/(p-ω(p))),
and z is any positive real number. [note: for empty 𝒩, p-ω(p)=0; the displayed formula is directly meaningful for nonempty 𝒩.] Improves [19, Cor. 4.3] by using (3/2)qz instead of cz^2.

Let π(x,k,l) count primes p<=x with p≡l (mod k). Earlier bounds from Selberg's method [11] and the large sieve [2]:
(1.9) π(M+N,k,l)-π(M,k,l) <= (2N/(φ(k)log(N/k)))(1+O(loglog(N/k)/log(N/k))) for k<=N/3.
[13,26] replace loglog(N/k) by 1, as stated earlier by Selberg [24,25]. [1] obtains π(M+N)-π(M)<=2N/(log N-3).

[p. 3] Theorem 2. Let x,y be positive reals, and k,l relatively prime positive integers. Then
(1.10) π(x+y,k,l)-π(x,k,l) < 2y/(φ(k)log(y/k))
provided only y>k. Moreover there is a constant c such that if y>ck,
(1.11) π(x+y,k,l)-π(x,k,l) < 2y/(φ(k)(5/6+log(y/k))).
In particular, for M>0,N>1,
(1.12) π(M+N)-π(M) <= 2N/log N.

Corollary 2. If M>0 and N>1 are integers, then
(1.13) π(M+N)-π(M) <= 2π(N).

For a character χ set
(1.14) ψ(N,χ)=sum_(n<=N) Λ(n)χ(n).
Theorem 3. If ψ(N,χ) is given by (1.14) and W=(1/200)N^(1/2), then for every sufficiently large N,
(1.15) sum_(q<=W) (log(N^(1/2)/q)) sum_χ^* |ψ(N,χ)|^2 < N^2 log N.
Here sum_χ^* runs over all primitive characters modulo q.
- q=1 (principal character) contributes (1/2)N^2 log N+o(N^2).
- If L(s,χ_1) has a "Siegel zero", with χ_1 primitive modulo q and q_1=N^δ, the paper states |ψ(N,χ_1)|>(1-δ)N, so χ_1 contributes at least (1/2-2δ)N^2 log N. Consequently
(1.16) sum_(N^δ<q<=W) sum_χ^* |ψ(N,χ)|^2 << δ N^2 log N.
[note: conductor is denoted q then q_1; "Siegel zero" here is not quantified more precisely. This is the authors' conditional discussion, not an unconditional bound.]

## Notation

[p. 1–3] S,e,N,M,R,a_n,x_r,δ,δ_r,Δ,𝒩,Z,ω,L,z,π(x,k,l),ψ,W as above. π(x)=# primes <=x; μ Möbius function; φ Euler totient; Λ von Mangoldt function; χ_0 principal character. p prime; unrestricted q,n,r are positive integers unless specified. (a,b) gcd; csc x=1/sin x; overline(v) complex conjugate; i imaginary unit. sum_a' restricts a to (a,q)=1 (p. 5); sum_χ^* primitive characters mod q. [x]=floor(x), {x}=x-[x], γ Euler constant (pp. 6–7). θ,θ_1 are bounded error variables. The spacing parameter δ of (1.3) and exponent δ of the Siegel-zero discussion are separate uses.

[p. 6] For x,y,k,l of Theorem 2 define M,N in (3.1),(3.2); J=sum_(q<=z)(1+q/z)^(-1) μ(q)^2/φ(q) when z is as in (3.5).
[p. 7–9] A(z,k) is (4.2); s(n)=prod_(p|n)p largest squarefree divisor of n; D(u) is (4.4); B(Q)=sum_(q<=Q)μ(q)^2/φ(q)-log(Q+1).
[p. 11–12] P(z,k)=prod_(p<=z,p not dividing k)p, v=y/k, E=π(x+y,k,l)-π(x,k,l), F=2y/(φ(k)log(y/k)); f(v;α,β)=(log v)(α+β/v).
[p. 13–14] P=prod_(p<=z)p in proof of Theorem 3; τ(χ) Gauss sum; q^* conductor of χ, χ^* its inducing primitive character.

## Proofs

### Lemma 1.
[p. 4] Suppose [c_rn] is an arbitrary R×N matrix and A satisfies
(2.a) sum_(n=1..N)|sum_(r=1..R)c_rn v_r|^2 <= A sum_(r=1..R)|v_r|^2
for all complex v_r. Then
(2.b) sum_(r=1..R)|sum_(n=1..N)c_rn w_n|^2 <= A sum_(n=1..N)|w_n|^2
for all complex w_n.
- Standard duality [9], Hardy–Littlewood–Pólya, Theorem 288 (cited as [8] in text; [7] in bibliography). The two inequalities are equivalent by self-duality; no proof reproduced.

### Lemma 2.
[p. 4] Suppose the premises of Theorem 1 hold and the u_r are arbitrary. Then
(2.1) |sum_(r=1..R) sum_(s=1..R,s!=r) u_r overline(u_s) csc(π(x_r-x_s))| <= δ^(-1) sum_(r=1..R)|u_r|^2,
(2.2) |sum_(r=1..R) sum_(s=1..R,s!=r) u_r overline(u_s) csc(π(x_r-x_s))| <= (3/2) sum_(r=1..R)|u_r|^2 δ_r^(-1).
Here csc x=(sin x)^(-1).
- Theorem 1 of [20]; proof not reproduced.

### Theorem 1.
[p. 4]
- (1.4) follows by Lemma 1 with c_rn=e((M+n)x_r) if
(2.3) sum_(n=M+1..M+N)|sum_(r=1..R)v_r e(nx_r)|^2 <= (N+δ^(-1)) sum_(r=1..R)|v_r|^2.
- For (1.6) take c_rn=(N+(3/2)δ_r^(-1))^(-1/2)e((M+n)x_r) in Lemma 1; sufficient:
[p. 5]
(2.4) sum_(n=M+1..M+N)|sum_(r=1..R)v_r e(nx_r)|^2 <= sum_(r=1..R)|v_r|^2(N+(3/2)δ_r^(-1)).
- Expand LHS (2.3): diagonal N sum_r |v_r|^2; off-diagonal
(2.5) sum_(r=1..R)sum_(s=1..R,s!=r) v_r overline(v_s) sum_(n=M+1..M+N)e(n(x_r-x_s)).
- Inner sum = (i/2)(e((M+1/2)(x_r-x_s))-e((M+N+1/2)(x_r-x_s))) csc(π(x_r-x_s)) <= finite geometric sum identity (equality).
- Use (2.1) twice, with u_r=v_r e((M+1/2)x_r) and u_r=v_r e((M+N+1/2)x_r). Off-diagonal absolute value <=δ^(-1)sum_r|v_r|^2 => (2.3).
- Same with (2.2) in place of (2.1) => (2.4); Lemma 1 gives theorem.

### Corollary 1.
[p. 5]
- Choose x_r=a/q, 1<=a<=q, (a,q)=1, q<=z. For distinct a/q,a'/q', ||a/q-a'/q'||>=1/(qq')>=1/(qz) => δ_r^(-1)<=qz.
(2.6) sum_(q<=z)(N+(3/2)qz)^(-1) sum_(a=1..q)'|S(a/q)|^2 <= sum_(n=M+1..M+N)|a_n|^2.
- (2.6) <= (1.6) and spacing bound.
- Take a_n=1 if n in 𝒩, else 0. Under hypotheses of Corollary 1, [18] gives
(2.7) Z^2 μ(q)^2 prod_(p|q) (ω(p)/(p-ω(p))) <= sum_(a=1..q)'|S(a/q)|^2.
- Z^2 L<=Z <= combine (2.6),(2.7); RHS (2.6) equals Z. Thus (1.7).

### Lemma 3.
[p. 6] Let u,v be any positive reals. Then
(3.a) sum_(q<=u,(q,k)=1)(1+vq)^(-1) μ(q)^2/φ(q) >= (φ(k)/k) sum_(q<=u)(1+vq)^(-1) μ(q)^2/φ(q).
- Multiply LHS by sum_(r|k) μ(r)^2/φ(r)=k/φ(k).
- Resulting sum includes/dominates all terms of unrestricted RHS after splitting squarefree q into coprime-to-k part and part dividing k (weight (1+vq)^(-1) decreases with q) => lemma.

### Theorem 2: proof of (1.11).
[p. 6]
(3.1) M=[(x-l)/k].
(3.2) N=[(x+y-l)/k]-M.
- Let 𝒩 be integers M<n<=M+N with kn+l prime and kn+l>z. Then ω(p)>=1 for p<=z,p not dividing k.
(3.3) π(x+y,k,l)-π(x,k,l) <= L^(-1)+π(z)
where
(3.4) L=sum_(q<=z,(q,k)=1)(N+(3/2)qz)^(-1) μ(q)^2/φ(q).
- (3.3),(3.4) <= Corollary 1 and ω(p)/(p-ω(p))>=1/(p-1) for p not dividing k.
(3.5) z=((2/3)N)^(1/2).
(3.6) π(x+y,k,l)-π(x,k,l) < kN/(φ(k)J)+N^(1/2),
J=sum_(q<=z)(1+q/z)^(-1) μ(q)^2/φ(q).
- (3.6) <= Lemma 3, (3.3)–(3.5), π(z)<=z<N^(1/2).
- Ward [27, (2.2) with u=1]: sum_(q<=v)μ(q)^2/φ(q)=log v+γ+sum_p (log p)/(p(p-1))+o(1) as v->inf.
- J=log z+γ+sum_p (log p)/(p(p-1))-log 2+o(1) as z->inf <= partial summation.
- J=(1/2)log N+γ+sum_p (log p)/(p(p-1))-(1/2)log(3/2)-log 2+o(1) as N->inf <= (3.5).
[p. 7]
- γ>0.577, sum_p(log p)/(p(p-1))>0.737 [21], log 2<0.694, (1/2)log(3/2)<0.203 => J>(1/2)log N+0.417 for N greater than an effectively computable constant.
- (1.11) <= (3.6), last bound (the constant 2×0.417=0.834 exceeds 5/6; N differs from y/k by at most 1, and N^(1/2) is negligible compared with N/(log N)^2 as N->inf). Paper leaves this final comparison implicit.
- Selberg (unpublished) obtained (1.11) with 5/6 replaced by 4/5.

### Lemma 4.
[p. 7] For every positive real x,
(4.a) sum_(r<=x,(r,6)=1) 1/r = (1/3)log x+(1/3)γ+(1/3)log 2+(1/6)log 3-sum_(t|6)(μ(t)/x){x/t}+(3/2)θ x^(-2),
where θ=θ(x), |θ|<=1, {y}=y-[y].
(4.1) sum_(r<=x,(r,6)=1)1/r=sum_(t|6)(μ(t)/t)sum_(n<=x/t)1/n.
- (4.1) <= Möbius inversion.
- Euler–Maclaurin [8, Thm. 421]:
(4.b) sum_(n<=y)1/n=log y+γ-({y}-1/2)y^(-1)+(1/8)θ_1 y^(-2).
- Insert y=x/t into (4.1) => (4.a) by summing t|6. Error bounded by (1/8)sum_(t|6)t x^(-2)=(3/2)x^(-2).

### Lemma 5.
[p. 7] If z is real and positive, then
(4.c) sum_(q<=z) μ(q)^2/φ(q) >= log z+γ+(1/2)log 2+(1/6)log 3-A(z,6)z^(-1)-(165/4)z^(-2),
where
(4.2) A(z,k)=sum_(m|k)(m/φ(m)) sum_(t|k) μ(t){z/(mt)}.
[p. 8]
- sum_(q<=z) μ(q)^2/φ(q)=sum_(m|6)sum_(q<=z,(q,6)=m)μ(q)^2/φ(q)=sum_(m|6)(1/φ(m))sum_(r<=z/m,(r,6)=1)μ(r)^2/φ(r).
- With s(n)=prod_(p|n)p, sum_(r<=y,(r,6)=1)μ(r)^2/φ(r)=sum_(r<=y,(r,6)=1)μ(r)^2 r^(-1)prod_(p|n)(sum_(h=0..inf)p^(-h))=sum_(s(r)<=y,(r,6)=1)1/r>=sum_(r<=y,(r,6)=1)1/r. [note: product index p|n as printed, though the outside summation variable is r.]
- sum_(q<=z) μ(q)^2/φ(q)>=sum_(m|6)(1/φ(m))sum_(r<=z/m,(r,6)=1)1/r.
- (4.c) <= apply Lemma 4 with x=z/m to inner sum and collect terms.

### Lemma 6.
[p. 8] Let A(z,k) be given by (4.2). Then A(z,6)<=3.
- A(z,k) periodic in z with period k^2; A(z,k)=A([z],k)+{z} for squarefree k; A(-z,k)=-A(z,k) when k>1 and z not integer <= (4.2).
- If p not dividing l, A(z,pl)=A(z,l)+(1/(p-1))A(z/p,l)-(p/(p-1))A(z/p^2,l) <= (4.2), equality.
- sup_z|A(z,pl)|<=(2p/(p-1))sup_z|A(z,l)| <= triangle inequality.
- sup_z|A(z,2)|=1 by direct inspection, so sup_z|A(z,6)|<=3.
- In fact sup_z A(z,6)=5/2 by direct calculation.

### Lemma 7.
[p. 8] Suppose z>=6. Then
(4.3) sum_(q<=z) μ(q)^2/φ(q) >= log z+1.07.
- z>=100: A(z,6)/z<=0.03 <= Lemma 6. γ>0.577, (1/2)log 2>0.346, (1/6)log 3>0.183, (165/4)z^(-2)<=0.005 => (4.3) by Lemma 5.
- 6<=z<100: RHS increasing on Q<=z<Q+1, Q integer, LHS constant.
[p. 9]
- B(Q)=sum_(q<=Q)μ(q)^2/φ(q)-log(Q+1). Suffices B(Q)>1.07 for 6<=Q<100.
- Authors independently computed B(Q) for 6<=Q<=100; Weinberger corroborated via IBM 3600/67 (as printed). Displayed lower approximations lie between B(Q)-10^(-4) and B(Q) (table in Computations).
- B(Q)>B(Q-1)-Q^(-1) <= definition, log(1+1/Q)<1/Q. This and table imply B(Q)>1.07 for 6<=Q<100 => (4.3).

### Lemma 8.
[p. 9] Suppose z>=100. Then
(4.d) sum_(q<=z)(1+q/z)^(-1) μ(q)^2/φ(q)>log z+0.361.
(4.4) D(u)=sum_(q<=u)μ(q)^2/φ(q).
- Integration by parts:
(4.e) sum_(6<=q<=z)(1+q/z)^(-1) μ(q)^2/φ(q)=z int_(6-)^z (z+u)^(-1) dD(u)=(1/2)D(z)-zD(5)/(z+6)+z int_6^z D(u)(z+u)^(-2) du.
[p. 10]
- (4.e) > (1/2)(log z+1.07)-zD(5)/(z+6)+z int_6^z(log u+1.07)(z+u)^(-2) du <= Lemma 7 (strictness as printed).
- Integrating by parts again and including q<=5 terms, the lower bound for full sum in (4.d) is
(4.f) sum_(q<=5)(μ(q)^2/φ(q))(z/(z+q)-z/(z+6))+z/(z+6)(log 6+1.07)+int_6^z (z/(z+u)) du/u.
- 1<=q<=5,z>=100 => z/(z+q)-z/(z+6)=(z/(z+q))((6-q)/(z+6))>0.9(6-q)/(z+6).
- sum_(q<=5)(μ(q)^2/φ(q))(z/(z+q)-z/(z+6))>9.67/(z+6).
- int_6^z (z/(z+u)) du/u=log z+log(1+6/z)-log 12>log z+6/(z+6)-log 12.
- Combining gives, as printed, sum_(q<=z)(1+q/z)^(-1) μ(q)^2/φ(q)>log z+1.07-log 2+(15.67-6(log 6-1.07))/(z+6)>log z+0.361 for z>=100.
- [note: the numerator in the printed last bound has log 6-1.07, whereas (4.f) contains log 6+1.07; retained without correction. The paper's preceding prose says "above" in moving from the q>=6 sum to (4.f), although the latter includes q<=5 terms.]

### Lemma 9.
[p. 10] If N>=15000 and z=((2/3)N)^(1/2), then
(4.5) π(z)+N(sum_(q<=z)(1+q/z)^(-1) μ(q)^2/φ(q))^(-1)<(2N-2)/log N.
- z>=100 => by Lemma 8 the sum in (4.5)>(1/2)log N-(1/2)log(3/2)+0.361>(1/2)log N+0.15.
- π(z)<z/3<N^(1/2)/3 for z>=100.
- LHS (4.5)<(1/3)N^(1/2)+2N/(log N+3/10)=(1/3)N^(1/2)+(2N/log N)(1-3/(3+10log N)).
- log N>9.6 => 3/(3+10log N)>1/(4log N).
[p. 11]
- Suffices (1/3)N^(1/2)<N/(2(log N)^2)-2/log N.
- 4log N<3N => enough that (log N)^2<N^(1/2).
- For u>=10, log u<u/4; take N=u^4 => (log N)^2<N^(1/2) for N>=10^4 => (4.5).

### Theorem 2: proof of (1.10) when y>16000k.
[p. 11]
(5.1) π(x+y,k,l)-π(x,k,l)<(k/φ(k)){π(z)+N(sum_(q<=z)(1+3qz/(2N))^(-1) μ(q)^2/φ(q))^(-1)}.
- (5.1) <= (3.3),(3.4), Lemma 3.
(5.2) N=[(x+y-l)/k]-[(x-l)/k].
- N>15000 <= y>16000k and (5.2). Take z=((2/3)N)^(1/2).
(5.3) π(x+y,k,l)-π(x,k,l)<2k(N-1)/(φ(k)log N).
- (5.3) <= (5.1), Lemma 9.
- N-1<=y/k<=N+1 <= (5.2).
- If y/k>=N, (N-1)/log N<N/log N<=(y/k)/log(y/k) (monotonicity).
- If N-1<=y/k<N, (N-1)/log N<=(y/k)/log(y/k).
- (1.10) <= (5.3) and both comparisons.

### Lemma 10.
[p. 11] On hypotheses of Theorem 2,
(6.a) π(x+y,k,l)-π(x,k,l) <= (y/k)prod_(p|P(z,k))(1-1/p)+2^π(z)+π(z),
where P(z,k)=product of primes neither exceeding z nor dividing k.
[p. 12]
- π(x+y,k,l)-π(x,k,l)<=sum_(x<nk+l<=x+y)sum_(r|(nk+l,P(z,k))) μ(r)+π(z) (count survivors plus primes<=z).
- This equals sum_(r|P(z,k)) μ(r)(y/(kr)+θ)+π(z), |θ|<=1 <= CRT since (r,k)=1.
- Expand product main term; error bounded by number of divisors of P(z,k)<=2^π(z) => (6.a).

### Theorem 2: proof of (1.10) when k<y<=20000k.
[p. 12]
- v=y/k, E=π(x+y,k,l)-π(x,k,l), F=2y/(φ(k)log(y/k)).
- Lemma 10 gives E<=(y/k)prod_(p|P(z,k))(1-1/p)+2^π(z)+π(z)
  <=(y/φ(k))prod_(p<=z)(1-1/p)+(y/k)(k/y)(2^π(z)+π(z))
  <=(y/φ(k))(prod_(p<=z)(1-1/p)+(1/v)(2^π(z)+π(z)))
  =(1/2)F(log v)(prod_(p<=z)(1-1/p)+(1/v)(2^π(z)+π(z))).
- Set z=2,3,5,13 respectively. E<F if at least one of:
(6.1) (log v)(1/4+3/(2v))<1.
(6.2) (log v)(1/6+3/v)<1.
(6.3) (log v)(2/15+11/(2v))<1.
(6.4) (log v)(96/1001+35/v)<1.
- To show coverage for 1<v<=20000, let f(v;α,β)=(log v)(α+β/v).
[p. 13]
- f'(v;1/4,3/2)>0 for all v>1 => 1<=v<=20: f(v;1/4,3/2)<=f(20;1/4,3/2)<1.
- f'(v;α,β)=β v^(-2)(αv/β+1-log v).
- αv/β+1=log v has at most two solutions; smaller one only local maximum. For parameters (1/6,3), (2/15,11/2), (96/1001,35) it lies in [e,12], [e,4], [e,3], respectively.
- 18<=v<=270: f(v;1/6,3)<=max(f(18;1/6,3),f(270;1/6,3))<1.
- 42<=v<=1000: f(v;2/15,11/2)<=max(f(42;2/15,11/2),f(1000;2/15,11/2))<1.
- 700<=y<=20000 as printed: f(v;96/1001,35)<=max(f(700;96/1001,35),f(20000;96/1001,35))<1. [note: y printed here instead of v; concluding interval uses v.]
- Thus (6.1) for 1<=v<=20, (6.2) for 18<=v<=270, (6.3) for 42<=v<=1000, (6.4) for 700<=v<=20000; no interior local maximum in latter three intervals. Cover 1<v<=20000 => E<F; together with §5, (1.10) for every y>k.

### Corollary 2.
[p. 13]
- N/log N<π(N) for N>=17 [21]. (1.13) follows for N>=17 <= (1.12).
- Remaining 1<N<=17: if M=1, π(M+N)-π(M)=π(N+1)<=2π(N).
- If M>=2, π(M+N)-π(M)<=(N+1)/2 since all primes in range odd; (N+1)/2<=2π(N) for 2<=N<=17.
- Alternative for 1<=N<=17: [22,23] show π(M+N)<=π(M)+π(N) if 1<min(M,N)<=146.

### Theorem 3.
[p. 13] Throughout N large. Let z=((2/3)N)^(1/2), P=prod_(p<=z)p. In (2.6) take M=0, a_n=Λ(n) for (n,P)=1, 0 otherwise.
[p. 14]
- sum_(1<=n<=N,(n,P)=1)Λ(n)^2=N log N-N+o(N)<N log N-N/2 for large N <= prime number theorem.
- [2]: for q<=z,
(8.a) sum_χ |τ(χ)|^2 |sum_(n=1..N)a_nχ(n)|^2=φ(q)sum_(a=1..q)'|S(a/q)|^2.
(8.1) sum_(q<=z)(1+q/z)^(-1)φ(q)^(-1)sum_χ|τ(χ)|^2|sum_(n=1..N)a_nχ(n)|^2 <= N^2 log N-(1/2)N^2.
- (8.1) <= (2.6), (8.a) and prime number theorem estimate.
- Group χ by inducing primitive χ^* mod q^*, with q=q^*r. sum a_nχ(n)=sum a_nχ^*(n) since (n,P)=1 on support. |τ(χ)|^2=q^* for r squarefree and (r,q^*)=1, otherwise 0 [4, p.148].
- LHS (8.1) =
(8.b) sum_(q^*<=z) (q^*/φ(q^*)) (sum_(r<=z/q^*,(r,q^*)=1) μ(r)^2 φ(r)^(-1)(1+rq^*/z)^(-1)) sum_χ^*|sum_(n=1..N)a_nχ(n)|^2.
- For q^*<=z/100, parenthesis in (8.b)>(φ(q^*)/q^*)(log(z/q^*)+0.361)>(φ(q^*)/q^*)log(N^(1/2)/q^*) <= Lemmas 3,8 and z=((2/3)N)^(1/2).
- W=(1/200)N^(1/2)<z/100 => restrict q^*<=W, obtaining
(8.2) sum_(q<=W) (log(N^(1/2)/q))sum_χ^*|sum_(n=1..N)a_nχ(n)|^2 < N^2 log N-(1/2)N^2.
- For remaining n with (n,P)>1 use Gallagher [6]:
(8.c) sum_χ^* |sum_(n=1..N)c_nχ(n)|^2 <= sum_(a=1..q)'|sum_(n=1..N)c_n e(an/q)|^2.
- By (2.6),(8.c),
sum_(q<=W)(log(N^(1/2)/q))sum_χ^*|sum_(1<=n<=N,(n,P)>1)Λ(n)χ(n)|^2 << N(log N)sum_(1<=n<=N,(n,P)>1)Λ(n)^2
<< N log N sum_(p<=N^(1/2))(log p)^2[log N/log p].
[p. 15]
(8.3) sum_(q<=W)log(N^(1/2)/q)sum_χ^*|sum_(1<=n<=N,(n,P)>1)Λ(n)χ(n)|^2 << N^(3/2)(log N)^2.
- (8.3) <= preceding estimate and sum_(p<=N^(1/2))log p=O(N^(1/2)).
- Combine (8.2),(8.3) by Minkowski:
sum_(q<=W)(log(N^(1/2)/q))sum_χ^*|ψ(N,χ)|^2 <= (N(log N-1/2)^(1/2)+O(N^(3/4)log N))^2.
- For large N, RHS<N^2 log N => (1.15).

## Computations

[p. 9] Lemma 7: B(Q)=sum_(q<=Q)μ(q)^2/φ(q)-log(Q+1). Authors computed independently for all integers 6<=Q<=100; Professor Weinberger independently corroborated using IBM 3600/67. No program, running time, or implementation detail given. Table entries between B(Q)-10^(-4) and B(Q), as printed:

| Q | B(Q) lower approximation | Q | B(Q) lower approximation |
|---:|---:|---:|---:|
| 5 | 0.9582 | 30 | 1.2985 |
| 6 | 1.3040 | 35 | 1.3365 |
| 7 | 1.3372 | 40 | 1.3314 |
| 8 | 1.2194 | 45 | 1.3485 |
| 9 | 1.1140 | 50 | 1.3125 |
| 10 | 1.2687 | 55 | 1.2945 |
| 12 | 1.2017 | 60 | 1.2897 |
| 14 | 1.3086 | 65 | 1.2817 |
| 16 | 1.3084 | 70 | 1.3383 |
| 18 | 1.2597 | 75 | 1.3262 |
| 20 | 1.2151 | 80 | 1.3336 |
| 22 | 1.3075 | 85 | 1.3265 |
| 24 | 1.2696 | 90 | 1.3230 |
| 26 | 1.2760 | 95 | 1.3357 |
| 28 | 1.2045 | 100 | 1.2954 |

The one-step lower bound B(Q)>B(Q-1)-1/Q extends the displayed approximations to intervening Q and certifies B(Q)>1.07 for 6<=Q<100.
[p. 8] Direct calculations of sup |A(z,2)|=1 and sup A(z,6)=5/2 noted in Lemma 6; details not given.
[p. 13] Endpoint evaluations of f(v;α,β) in proof of (6.1)–(6.4) and finite prime-count checks for 2<=N<=17 as in Proofs; no runtime given.

## Remarks

[p. 3–4] Longstanding conjecture π(M+N)<=π(M)+π(N) for M>1,N>1 is incompatible with the prime k-tuples conjecture [10]. Authors suggest (1.12) may be essentially best possible. [2] showed ψ(N,χ) for χ!=χ_0 not usually very large if there is a Siegel zero of L(s,χ_1), but its estimate was compatible with average size (N log q)^(1/2). Authors argue that (1.15) instead implies average o((N log q)^(1/2)) in the Siegel-zero situation, with (1.16) as discussed in Results; they consider (1.16) plausibly false for sufficiently small δ. [p. 7] Effectively computable threshold for (1.11) not evaluated. All remarks about the conjectures and prior results are as of this paper.

## Cites

[p. 15–16]
- [1] Bombieri 1971: earlier large-sieve constant, weighted sieve and π(M+N)-π(M)<=2N/(log N-3).
- [2] Bombieri & Davenport 1968: earlier constant, (1.9), Siegel-zero discussion and character identity (8.a).
- [3] Bombieri & Davenport 1969: sharpness examples Δ=N+δ^(-1)-1.
- [4] Davenport 1967: Gauss sums for induced characters, p.148.
- [6] Gallagher 1967: earlier large-sieve constant and primitive-character inequality (8.c).
- [7] Hardy, Littlewood & Pólya 1934: matrix duality, Thm. 288 (text miscites [8]).
- [8] Hardy & Wright 1964: Euler–Maclaurin formula, Thm. 421.
- [9] Hellinger & Toeplitz 1910: matrix duality.
- [10] Hensley & Richards 1973: incompatibility of prime-count subadditivity and prime k-tuples.
- [11] Klimov 1961: bound (1.9) by Selberg sieve.
- [13] van Lint & Richert 1965; [26] Uchiyama 1962: sharpen error in (1.9).
- [17] Ming-Chit Liu 1969: earlier large-sieve inequality.
- [18] Montgomery 1968: lower bound (2.7).
- [19] Montgomery 1971: Corollary 4.3 improved by Corollary 1.
- [20] Montgomery & Vaughan, to appear at publication: Hilbert's inequality, Lemma 2.
- [21] Rosser & Schoenfeld 1962: prime reciprocal-log sum estimate and π(N)>N/log N for N>=17.
- [22] Schinzel 1961; [23] Schinzel & Sierpiński 1958: prime-count subadditivity for 1<min(M,N)<=146.
- [24] Selberg 1949; [25] Selberg 1950: earlier statement of sharpened Brun–Titchmarsh bound.
- [27] Ward 1927: asymptotic for sum μ(q)^2/φ(q).
