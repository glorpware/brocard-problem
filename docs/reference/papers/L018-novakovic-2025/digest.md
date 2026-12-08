L018 | pp 1-15 of 15 | done

# A note on some polynomial-factorial diophantine equations

## Results

[p. 3] Conjecture (Weak form of Szpiro's-conjecture). There exists s > 0 such that for mutually prime integers A,B,C with A+B=C,

(2) |ABC| < N(ABC)^s.

[p. 4] Conjecture (ABC-conjecture). For every ε > 0 there exists K(ε), depending only on ε, such that for three coprime non-zero integers A,B,C with A+B=C,

(3) max{|A|,|B|,|C|} < K(ε) N(ABC)^(1+ε).

ABC implies the weak form of Szpiro's conjecture [14].

The equations under study are b n_1! ... n_r! A_1^(n_1) ... A_q^(n_q) = f(x) or f(x,y), where q <= r, r > 0 and f has rational coefficients. The proofs use q=r; the author states that all results also hold for q<r.

**Theorem 1.1.** Fix a non-zero integer b and positive integers A_1,...,A_r. If d>r, b n_1! A_1^(n_1)...n_r! A_r^(n_r)=x^d has only finitely many integer solutions. If d<=r, b n_1! A_1^(n_1)...n_r! A_r^(n_r)=x^d has infinitely many integer solutions, except when b<0 and d is even, when there are no solutions.

**Remark.** Theorem 1.1 remains true with x^d replaced by ax^d for fixed positive rational a.

**Theorem 1.2.** Let f(x) in Q[x] have degree d>=2, be non-monomial and have at least two distinct roots. Fix a non-zero integer b and positive integers A_1,...,A_r. ABC implies that b n_1! A_1^(n_1)...n_r! A_r^(n_r)=f(x) has only finitely many integer solutions with n_i>0.

**Theorem 1.3.** Let f(x) in Q[x] have degree d>=2, be non-monomial and have at least two distinct roots, and let F(n_1,...,n_r) satisfy N(F(n_1,...,n_r))=o(F(n_1,...,n_r)) as (n_1,...,n_r)->inf. ABC implies that P(x)=F(n_1,...,n_r) has finitely many integer solutions. [note: P is the symbol in the conclusion, f in the hypotheses; no separate definition of P is given.]

**Corollary 1.4.** Let f(x) in Q[x] have degree d>=2, be non-monomial and have at least two distinct roots. ABC implies that f(x)=n_1!_(S_1) ... n_r!_(S_r) has finitely many integer solutions.

[p. 5] **Theorem 1.5.** Let f(x,y)=a_d x^d+a_(d-1) x^(d-1)y+...+a_1 xy^(d-1)+a_0 y^d in Z[x,y] be irreducible homogeneous. Fix a non-zero integer b and positive integers A_1,...,A_r. If d>r, there are finitely many (n_1,...,n_r) such that b n_1! A_1^(n_1)...n_r! A_r^(n_r) is represented by f(x,y). If r>=2, b n_1! A_1^(n_1)...n_r! A_r^(n_r)=f(x,y) has finitely many integer solutions with n_i>0. [note: the second assertion is written under the preceding d>r hypothesis in the proof.]

**Corollary 1.6.** For any irreducible f(x) in Z[x] of degree d>r, f(x)=b n_1! A_1^(n_1)...n_r! A_r^(n_r) has only finitely many integer solutions.

**Theorem 1.7.** Let f(x,y) in Z[x,y] factor as f_1(x,y)^(e_1)...f_u(x,y)^(e_u), where f_i(x,y) are irreducible homogeneous polynomials of degree d_i. Fix a non-zero integer b and positive integers A_1,...,A_r. If d_i>=2 and d_1 e_1+...+d_u e_u>r, or if min{d_1 e_1,...,d_u e_u}>r, there are only finitely many (n_1,...,n_r) such that b n_1! A_1^(n_1)...n_r! A_r^(n_r) is represented by f(x,y). If r>=2, b n_1! A_1^(n_1)...n_r! A_r^(n_r)=f(x,y) has only finitely many integer solutions. [note: second assertion follows the preceding alternatives; proof concerns those alternatives.]

**Theorem 1.8.** Let P(x),Q(y) have rational coefficients, with at least one of the two having at least two distinct roots. Set f(x,y):=P(x)^2 Q(y)+Q(y)^2 P(x); fix a non-zero integer b and positive integers A_1,...,A_r. ABC implies that b n_1! A_1^(n_1)...n_r! A_r^(n_r)=f(x,y) has only finitely many positive integer solutions (n_1,...,n_r,x,y) with n_i>0.

[p. 6] **Corollary 1.9.** Let f(x,y)=a_d x^d+a_(d-1)x^(d-1)y+...+a_1 xy^(d-1)+a_0 y^d be homogeneous of degree d. Assume a_0+...+a_d>0 or a_0>0 or a_d>0. Furthermore let b>0 and d<=r. Then b n_1! A_1^(n_1)...n_r! A_r^(n_r)=f(x,y) has infinitely many integer solutions with n_i>0.

**Problem 1.10.** Let f(x,y) be homogeneous of degree d with rational coefficients. Fix a non-zero integer b and positive integers A_1,...,A_q; assume d>r. Let S_1,...,S_r be infinite subsets of Z. Does b n_1!_(S_1)...n_r!_(S_r) A_1^(m_1)...A_q^(m_q)=f(x,y) have only finitely many integer solutions (n_1,...,n_r,m_1,...,m_q,x,y)? Infinitely many if d<=r?

**Problem 1.11.** Let f(x,y) be homogeneous of degree d with rational coefficients, S_1,...,S_r infinite subsets of Z, b a fixed non-zero integer. Characterize when f(x,y)=b l_1!_(S_1)...l_r!_(S_r) has finitely or infinitely many integer solutions.

**Theorem 1.12.** Let f(x,y)=x^(2s)y^s ± y^(2s)x^s with s>0 a fixed positive integer and p_1<...<p_q primes. Fix a non-zero integer b and assume f has at least three pairwise non-proportional linear factors over C. The weak form of Szpiro's conjecture implies that

b p_1^(z_1)...p_q^(z_q) n_1! A_1^(n_1)...n_l! A_l^(n_l)=f(x,y)

has only finitely many integer solutions (z_1,...,z_q,n_1,...,n_l,x,y) with z_i>=0, n_j>0 and gcd(x,y)=1.

## Notation

[p. 3] N(a)=prod_(p|a) p, algebraic radical of a non-zero integer a.

(1) N(a)=prod_(p|a) p <= prod_(p<=a) p < 4^a (Finsler inequality; Chebyshev-type estimate). [note: printed bound with a, not |a|; for negative a the displayed bound is not valid.]

[p. 4] n!_S is Bhargava factorial; n!_Z=n!, n!_S=n!A^n for S={An+b | n in Z}, fixed positive integer A; definition referred to [1], [23]. n! | n!_S. n!! denotes double factorial.

[p. 9] C_1,C_2,... are computable positive constants depending on the coefficients a_i and possibly on ε in the ABC argument.

## Proofs

### Theorem 1.1 (Section 2)

[p. 7] d>r; proof given for r=1,2, arbitrary r>2 said to be analogous.
- r=1: b n! A^n=x^d. For n>2 max{A,|b|}, a prime p in (n/2,n) exceeds max{A,|b|} and occurs exactly once in b n! A^n. As d>1 the product is not a d-th power.
- r=2, d>2:
  (4) b n! A^n m! B^m=x^d.
- n>2 max{A,B,|b|}: choose p in (n/2,n) above max{A,B,|b|}.
  - n>m: p occurs at most twice and at least once; d!=2 (d>2), impossible.
  - n<m: m>2 max{A,B,|b|}; choose p in (m/2,m) above max{A,B,|b|}; same obstruction.
  - n=m:
    (5) b(n!)^2(AB)^n=x^d.
    p occurs twice; d!=2 (d>2), impossible.
- n<=2 max{A,B,|b|}: if m<n or m=n, finitely many (n,m,z) (respectively (n,n,z)) satisfy (4); if n<m, paper splits n<m<=2 max{A,B,b} and n<=2 max{A,B,b}<m. For n<m<=2 max{A,B,|b|}, finitely many solutions; for n<=2 max{A,B,|b|}<m, use p in (m/2,m) above max{A,B,|b|}, exponent at most two and d!=2, impossible.
- Hence (4) has finitely many solutions. [note: source alternates b and |b| in the split, and z and x for the power variable.]
- d<=r: d=1 yields x=b n_1! A_1^(n_1)...n_r! A_r^(n_r); b<0, d even gives no solutions by sign. Assume d>=2 and either b>0, or b<0 and d odd.

[p. 8]
- Factor x^d=b n_1! A_1^(n_1)...n_d! A_d^(n_d) (n_(d+1)! A_(d+1)^(n_(d+1))...n_r! A_r^(n_r)).
- Put n_(d+1)=...=n_r=1, n_1=...=n_(d-1)=m, n_d=m+1.
- x^d=(A_1...A_d)^m (m!)^d b A_d A_(d+1)...A_r (m+1)
  = (A_1...A_d)^(m-(d-1)) (m!)^d b (A_1...A_d)^(d-1) A_d A_(d+1)...A_r (m+1).
- Choose m-(d-1)=ds, equivalently m+1=d(s+1).
- b>0: set R:=b(A_1...A_d)^(d-1) A_d A_(d+1)...A_r.
- x^d=(A_1...A_d)^(m-(d-1)) (m!)^d Rd(s+1).
- Set s=(Rd)^(td-1)-1, t any positive integer; m-(d-1)=d((Rd)^(td-1)-1) is a multiple of d and s>=1 since d>=2.
- x^d=((A_1...A_d)^((Rd)^(td-1)-1))^d ((d(Rd)^(td-1)-1)!)^d ((Rd)^t)^d.
- Thus infinitely many (x,n_1,...,n_r) with n_i>0.
- b<0, d odd: R':=|b|(A_1...A_d)^(d-1) A_d A_(d+1)...A_r, R=(-1)R'.
- x^d=((A_1...A_d)^((Rd)^(td-1)-1))^d ((d(Rd)^(td-1)-1)!)^d ((Rd)^t)^d (-1)^(td).
- Choose t odd: td odd, td-1 even, (Rd)^(td-1)-1>0 since d>=2; infinitely many solutions. [note: the negative-b formula includes a factor (-1)^(td) in addition to the signed R; its sign disagrees with b<0 as written.]
- Construction uses only b,A_1,...,A_r,d. The accompanying unnumbered Remark (positive rational a) is asserted on p. 4 without a separate proof.

### Theorem 1.2 (Section 3)

[p. 8]
- Clear denominators of f; assume f(x)=a_0 x^d+a_1 x^(d-1)+...+a_d with a_i in Z.
- Multiply b n_1! A_1^(n_1)...n_r! A_r^(n_r)=f(x) by d^d a_0^(d-1). Put c=b d^d a_0^(d-1), y=a_0 dx, b_i=d^i a_i a_0^(i-1).
- y^d+b_1 y^(d-1)+...+b_d=c(n_1! A_1^(n_1)...n_r! A_r^(n_r)).
- z:=y+b_1/d removes the degree d-1 monomial; c_i integral and computable from a_i,d.
(6) z^d+c_2 d^(d-2)+...+c_d=c(n_1! A_1^(n_1)...n_r! A_r^(n_r)).
[note: the source writes d^(d-2) in (6), but uses z^(d-2) in Q and the subsequent argument.]

[p. 9]
- Q(X)=X^d+c_2 X^(d-2)+...+c_d. For |z| large:
(7) |z|^d/2 < |Q(z)| < 2|z|^d.
- From (6),(7), for |z|>C_2 (cf. [15], (10)):
(8) |d log|z| - log(n_1! A_1^(n_1)...n_r! A_r^(n_r))| < C_1.
- Write Q(X)=X^d+R(X); R!=0 (non-monomial f with at least two distinct roots); j<=d largest index with c_j!=0.
- z^j+c_2 z^(j-2)+...+c_j=(c n_1! A_1^(n_1)...n_r! A_r^(n_r))/z^(d-j) <= (6) rewritten.
- R_1(X):=R(X)/X^(d-j)=c_2 X^(j-2)+...+c_j.
- (8.a) 0<|R_1(z)|<C_3 |z|^(j-2) for |z|>C_4>=C_2 <= [15].
- z^j+R_1(z)=(c n_1! A_1^(n_1)...n_r! A_r^(n_r))/z^(d-j).
- D=gcd(z^j,R_1(z)); A=z^j/D, B=R_1(z)/D, C=(c n_1! A_1^(n_1)...n_r! A_r^(n_r))/(z^(d-j)D), A+B=C.
- Apply ABC, with C_5 depending only on ε:
(9) |z|^j/D < C_5 N((z^j R_1(z)c n_1! A_1^(n_1)...n_r! A_r^(n_r))/D^3)^(1+ε).
[note: (9) lacks z^(d-j) in the denominator of its radical despite the preceding definition of C.]
- By [15], p. 272:
(10) N(|z|^j/D) <= |z|.
(11) N(R_1(z)/D) < C_3 |z|^(j-2)/D.
- N((c n_1! A_1^(n_1)...n_r! A_r^(n_r))/(z^(d-j)D)) <= N(c)N(n_1! A_1^(n_1)...n_r! A_r^(n_r)) <= N(c)N(n_1!A_1^(n_1))...N(n_r!A_r^(n_r)) <= C_6 N(n_1!)...N(n_r!).

[p. 10]
- C_6=N(c)N(A_1)...N(A_r). From (1):
(12) N((c n_1! A_1^(n_1)...n_r! A_r^(n_r))/(z^(d-j)D)) < C_6 4^(n_1)...4^(n_r)=C_6 4^(n_1+...+n_r).
- Multiply (10),(11),(12):
(13) N(|z|^j/D)N(R_1(z)/D)N((c n_1! A_1^(n_1)...n_r! A_r^(n_r))/(z^(d-j)D)) < C_3 C_6 |z|^(j-1) 4^(n_1+...+n_r)/D.
- From (9),(13):
(14) |z|^j/D < C_7 (|z|^(j-1)4^(n_1+...+n_r)/D)^(1+ε).
- ε=1/(2d)<=1/(2j) => |z|^(1/2)<|z|^(1+ε-εj)<C_8 4^((n_1+...+n_r)(1+ε)).
- log|z|<C_9 n_1+...+C_9 n_r+C_10.
- d log|z|<C_11 n_1+...+C_11 n_r+C_12.
- By (8):
(15) log(n_1! A_1^(n_1)...n_r! A_r^(n_r)) < C_1+d log|z| < C_11 n_1+...+C_11 n_r+C_13.
- log(n_1!)+...+log(n_r!)<C_14 n_1+...+C_14 n_r+C_13.
- Show finiteness for r=2: log(n!)+log(m!)<A'n+B'm+C' for positive constant integers A',B',C'. Assume infinitely many (n,m) of natural numbers.
  - Infinitely many n, finitely many m: s=max m, t=min m. log(n!)+log(t!)<A'n+B's+C'; log(n!)<A'n+E', with E'=log(t!)+B's+C'. Stirling makes the latter possible for only finitely many n. [note: E' uses +log(t!) as printed, a weaker bound.]
  - Infinitely many m, finitely many n: reverse n,m.
  - Infinitely many n and infinitely many m: eventually log(n!)>A'n and log(m!)>B'm+C', contradiction.
- Finitely many (n_1,...,n_r) satisfy (15); from (8), |z|<C_15. [note: the treatment of the third case is compressed in the paper; it does not explicitly discuss pairs with one small index.]

### Theorem 1.3 (argument in Section 1)

[p. 4]
- Author states that N(b n_1! A_1^(n_1)...n_r! A_r^(n_r))=o(b n_1! A_1^(n_1)...n_r! A_r^(n_r)) as (n_1,...,n_r)->inf is what is used in Theorem 1.2.
- Claims the same proof with F satisfying N(F)=o(F) yields finiteness.
- [note: no separate proof. The actual bound (12) in Theorem 1.2 and ensuing growth comparison are stronger than the stated little-o property; no corresponding quantitative estimate or finite-fiber hypothesis on F is supplied here.]

### Corollary 1.4 (argument in Section 1)

[p. 4]
- n! | n!_S => for all primes p, the p-adic valuation in the definition of n!_S tends to inf as n->inf.
- N(n!_S)=o(n!_S) as l->inf (source's index l).
- N(n_1!_(S_1)...n_r!_(S_r))=o(n_1!_(S_1)...n_r!_(S_r)) as (n_1,...,n_r)->inf.
- Apply Theorem 1.3. [note: inherits the unproved generalization in 1.3.]

### Theorem 1.5 (Section 4)

[p. 11]
- Follow [23], Theorem 4.1. Let f(x,y)=a_d x^d+a_(d-1)x^(d-1)y+...+a_(d-1)xy^1+a_0 y^d be irreducible. [note: last mixed term as printed in proof differs from statement of 1.5.]
- K_F=splitting field of f(x,1), G_F=Gal(K_F/Q). Cycle type [h_1,...,h_s] of a cycle σ is the ascending ordered list of cycle lengths in its decomposition. C_F=set of conjugacy classes of G_F whose cycle type has every h_i>=2.
- d>r>=1 => C_F!=empty <= [23], Lemma 2.1.
- Fix C in C_F. Prime p corresponds to C if Frobenius (p,K_F/Q) is in C ([23], ch. 2).
- g=gcd(a_d,...,a_0), N=g p_1...p_u q_1^(l_1)...q_v^(l_v), where q_i correspond to a class in C_F with gcd(q,a Δ_mod)=1, a in {a_d,a_0}, and p_j are the other primes.
- Δ_mod=Δ_(f(x,1))/gcd(a_n,...,a_0)^(2n-2) (source uses n here).
- For d>=2, if f represents N and q|N for q corresponding to C with gcd(q,a Δ_mod)=1, then q^d|N at least <= [23], Lemma 3.1.
- WLOG n_r>=n_(r-1)>=...>=n_1, n_r>2 max{|b|,A_1,...,A_r}.
- If q<n_r<2q, then q<n_r<2q<2n_r, so n_r/2<q<n_r. Since d>r and q exceeds the fixed factors, q^d does not divide b n_1! A_1^(n_1)...n_r! A_r^(n_r); impossible to represent b n_1! A_1^(n_1)...n_r! A_r^(n_r) by f.
- Apply [23], Theorem 3.6 as in Theorem 4.1 there: find q' corresponding to C with q' in (q,2q) and gcd(q',a Δ_mod)=1.
- Again no solution if q'<n_r<2q'. Induct: whenever n_1>q, no solutions; hence finitely many (n_1,...,n_r) with b n_1! A_1^(n_1)...n_r! A_r^(n_r) represented by f. [note: the induction is stated with n_1 in the conclusion, despite the argument using n_r; endpoints and the bound on n_r are not explicitly settled in this text.]
- r>=2 => d>=3 (under d>r) => Thue's theorem gives finitely many integer (x,y) per represented value; hence finitely many solutions.

### Corollary 1.6

[p. 5] Stated after Theorem 1.5; no separate proof in paper. [note: the paper does not spell out the passage from homogeneous forms to f(x).]

### Theorem 1.7 (Section 4 continued)

[p. 11]
- Follow proofs of [23], Theorems 4.3 and 4.7.
- All d_i>=2: K_(F_j) splitting field of f_j(x,1), C_(F_j) conjugacy classes with every cycle size>=2. Choose prime q corresponding to C in intersection_(j=1..u) C_(F_j) and satisfying gcd(q,a Δ_mod)=1.
- If N is represented by f, consider q|f(x_0,y_0); some f_j(x,y)=a_(j,d_j)x^(d_j)+...+a_(j,0)y^(d_j) satisfies q|f_j(x_0,y_0).
- gcd(q,a Δ_mod)=1 with a in {a_d,a_0} => gcd(q,a(j) Δ_(j,mod))=1 with a(j) in {a_(j,d_j),a_(j,0)} and Δ_(j,mod) the modified discriminant of f_j(x,1).
- q^d | f(x,y) <= [23], Lemma 3.1, as stated.
- As in 1.5, order n_r>=...>=n_1, take n_r large; induct as there. Rest of proof same as 1.5.

[p. 12]
- min{d_1 e_1,...,d_u e_u}=d_(i_0)e_(i_0), d_(i_0)=1 and e_(i_0)>1: argue as in [23], Theorem 4.7, to conclude q divides f(x,y) at least e_(i_0)>1 times. Rest as in 1.5.
- [note: no justification is given here for existence of the simultaneous class in the intersection of classes of different Galois groups or the claimed full-degree q^d divisibility. The case where the minimum is attained by a nonlinear factor and some other factor is linear is not explicitly treated. Thue finiteness for reducible forms is not independently justified here.]

### Theorem 1.8 (Section 5)

[p. 12]
- For a solution (n_1,...,n_r,α,β), D:=D(α,β)=gcd(P(α),Q(β)); A=P(α)/D, B=Q(β)/D, C=(P(α)+Q(β))/D.
- By weak Szpiro:
  (15.a) |(b n_1! A_1^(n_1)...n_r! A_r^(n_r))/D^3|=|f(α,β)/D^3|<H N(n_1!...n_r!)^s<H (4^s)^(n_1)...(4^s)^(n_r),
  where H=N(A_1...A_r).
- By Stirling ([17]):
  (15.b) 4^r (n_1/e)^(n_1)...(n_r/e)^(n_r) <= n_1!...n_r!.
- n_1!...n_r! <= |b n_1! A_1^(n_1)...n_r! A_r^(n_r)|.
- Hence
  (15.c) (n_1/e)^(n_1)...(n_r/e)^(n_r)<D^3 H (4^(s n_1-1))...(4^(s n_r-1)).
- Author claims the argument of 1.2 bounds the tuples satisfying (15.c).
- ABC applied to A,B,C:
  (15.d) max{|P(α)/D|,|Q(β)/D|,|C/D|}<L(ε) N(n_1!...n_r!)^(1+ε)<L(ε)(4^(1+ε))^(n_1 s)...(4^(1+ε))^(n_r s),
  L(ε)=N(A_1...A_r) K(ε).
- Since supposedly finitely many (n_1,...,n_r) satisfy n_1! A_1^(n_1)...n_r! A_r^(n_r)=P(α)^2 Q(β)+Q(β)^2 P(α), cannot have infinitely many α,β with A,B,C constantly growing.
- Either finitely many α,β (done) or infinitely many with A,B,C not constantly growing. If only finitely many α and infinitely many β, then B must constantly grow (excluded); analogously for α. Thus assume infinitely many α and infinitely many β satisfying n_1! A_1^(n_1)...n_r! A_r^(n_r)=P(α)^2 Q(β)+Q(β)^2 P(α).
- By (15.d), constants s,r exist such that for infinitely many pairs α,β, sD=P(α), rD=Q(β); Q(β)=(r/s)P(α).
- n_1! A_1^(n_1)...n_r! A_r^(n_r)=(r/s+r^2/s^2)P(α)^3. Define P'(x):=(r/s+r^2/s^2)P(x)^3.
- P'(x)=n_1! A_1^(n_1)...n_r! A_r^(n_r) has only finitely many integer solutions <= Theorem 1.2.

[p. 13]
- Contradicts infinitely many α; reverse roles of α,β as necessary.
- [note: the proof writes gcd for rational polynomial values without clearing denominators; the fixed b disappears in the later equations and radical constants. D in (15.c) varies with α,β and is not bounded by the preceding estimates, so the claimed finiteness of factorial tuples does not follow as in 1.2. The factor 4^r in (15.b) is not valid for all n_i>0. In (15.d) the third term is C/D despite C already being divided by D. The proof uses growth of both polynomials even though the statement does not require both to be nonconstant.]

**Example** (p. 13). ABC implies finitely many (n,x,y) with coprime x,y for n! = x^2 y+y^2 x and n! = y^2 x-x^2 y. Not directly 1.8: take P(x)=x,Q(y)=y, D=1 by coprimality. Then
- max{|P(α)|,|Q(β)|,|C|}<L(ε)(4^(1+ε))^(n_1 s)...(4^(1+ε))^(n_r s).
- Finitely many coprime x,y as in preceding proof; same for n! = x^2 y-y^2 x and (2n)!=x^2 y+y^2 x.

### Corollary 1.9 (Section 6)

[p. 13]
- a_d+...+a_0>0: take x=y; b n_1! A_1^(n_1)...n_r! A_r^(n_r)=(a_d+...+a_0)x^d => infinitely many solutions <= 1.1 and its Remark.
- a_d>0: take x=sy for a sufficiently large positive integer s:
  b n_1! A_1^(n_1)...n_r! A_r^(n_r)=(a_d s^d+a_(d-1)s^(d-1)+...+a_0)y^d.
- Choose s such that a_d s^d+a_(d-1)s^(d-1)+...+a_0>0; apply 1.1.
- a_0>0: similarly take y=sx for sufficiently large positive s.

### Theorem 1.12 (Section 7)

[p. 13]
- f(x,y)=x^s y^s(x^s+y^s). For a solution (z_1,...,z_m,n_1,...,n_l,α,β) with gcd(α,β)=1, α^s, β^s, α^s+β^s are mutually coprime.
- Weak Szpiro and argument of 1.8 yield
  |b p_1^(z_1)...p_m^(z_m) n_1! A_1^(n_1)...n_l A_l^(n_l)!|=|f(α,β)|<C p_1...p_m (4^s)^(n_1)...(4^s)^(n_l),
  C=N(b A_1...A_l).
- 4^r (n_1/e)^(n_1)...(n_l/e)^(n_l)<=n_1!...n_l!.
- n_1!...n_l!<|b p_1^(z_1)...p_m^(z_m) n_1! A_1^(n_1)...n_l! A_l^(n_l)|.
- Thus (n_1/e)^(n_1)...(n_l/e)^(n_l)<C p_1...p_m (4^(s n_1-1))...(4^(s n_l-1)).
- Author leaves as exercise that only finitely many (n_1,...,n_l) satisfy this inequality.
- Apply Thue-Mahler ([21], Theorem 7.2), using at least three pairwise non-proportional linear factors, to
  b p_1^(z_1)...p_m^(z_m) n_1! A_1^(n_1)...n_l! A_l^(n_l)=f(x,y).
- Finitely many integer solutions (z_1,...,z_m,n_1,...,n_l,x,y) with gcd(x,y)=1 and z_i>=0.
- [note: the proof uses the plus sign only, m instead of q, r instead of l in the Stirling factor, and s for both the form exponent and the Szpiro exponent; the first inequality has a factorial on A_l^(n_l) rather than n_l as printed. The radical constant powers and the Stirling factor 4^r are not justified in the displayed inequalities; the strict lower bound can be equality.]

[p. 14] **Example.** x^2 y ± y^2 x=7^m n!. Since x^2 y ± y^2 x=xy(x±y) satisfies the hypotheses of Theorem 1.11 (as cited), weak Szpiro implies finitely many integer (m,n,x,y) with m,n>0 and gcd(x,y)=1. Another example x^4 y^2 ± y^4 x^2=3^m m!n!: x^4 y^2-y^4 x^2 satisfies the hypotheses of Theorem 1.11 (as cited). [note: these cross-references are to Theorem 1.11 in the text, but 1.11 is a problem and 1.12 is the relevant theorem.]

## Computations

[p. 2] No new numerical search or run time is reported. The author cites earlier Brocard searches: for x^2-1=n!, positive integer solution with greatest n in n<10^9 is n=7 [4]; range extended to n<10^12 [16], then n<10^15 [12]. Method/timing not described here. The three conjectured positive solutions are (x,n)=(5,4),(11,5),(71,7), p. 1. [note: the paper says integer solutions in the general formulation but lists positive x.]

## Remarks

[p. 2] Author believes density-zero arguments of [2] for n! = P(x), deg P>=2, extend to n_1! A^(n_1)...n_r! A_r^(n_r)=P(x). [note: density on tuples not defined here.] On p. 3 the author asks for geometric characterization of polynomials g,f (or g-f=0) with finitely many solutions, and mentions general type, Bombieri–Lang, Faltings and the modular approach as context; none is used in the proofs.

[p. 5] The motivating questions are whether f(x,y)=n!_S or f(x,y)=n!! have finitely many integer solutions for (homogeneous) f of degree at least 2. Theorem 1.7 covers (xy)^4(x-y)^3=n!m!, not xy(x±y)=3^n n!. Theorems 1.8 and 1.12 address cases outside 1.7.

[p. 6] Necessity of at least two distinct roots for 1.8 as illustrated: P(x)=x,Q(y)=y, P(x)^2Q(y)+Q(y)^2P(x)=2 n!m!l!. Choose x=y => 2x^3=2 n!m!l! has infinitely many solutions <= 1.1. More cases of Corollary 1.8 (source's label) have infinitely many solutions; author aims to show that d<=r usually yields infinitely many. By 1.1, equation of Corollary 1.8 has only finitely many integer solutions with x=y if d>r. Author does not know whether finitely many solutions with x!=y and gcd(x,y)!=1 if d>r. [note: Corollary 1.8 is not a label in this paper; Corollary 1.9 is the relevant corollary. Problem 1.9 is also cited in the lead-in to Theorem 1.12, apparently in place of Problem 1.10.]
- Problem 1.10 and Problem 1.11: exact questions in Results; no solutions given.
- Author notes on p. 3 that proofs may be simplified.

[p. 14-15] References and affiliations only after the final example; no additional mathematical arguments.

## Cites

[p. 2] [1] Bhargava 1997: p-orderings and definition of Bhargava factorial (also [23]).
[2] Berend and Osgood 1992: density-zero result that the author suggests generalizing.
[4] Berndt and Galeway 2000 (spelling in source): reported Brocard search n<10^9.
[12] Epstein and Glickman 2020: reported search n<10^15 (GitHub jhg023/brocard).
[16] Matson 2017: reported search n<10^12.
[p. 3] [14] Lang 1990: ABC and weak Szpiro inequalities.
[p. 9] [15] Luca 2002: equation (10) for (8), bound on R_1(z), p. 272 for (10),(11); proof pattern for polynomial-factorial equation.
[p. 11] [23] Takeda 2021: Bhargava factorial; chs. 2–4 (Frobenius and cycle types), Lemma 2.1 (nonempty C_F), Lemma 3.1 (modified discriminant and prime-power divisibility), Theorem 3.6 (prime in (q,2q) in prescribed class), Theorem 4.1 (proof of 1.5), Theorems 4.3,4.7 (reducible case of 1.7).
[p. 12] [17] Overholt 1993: Stirling bound as invoked in Section 5.
[p. 13] [21] Shorey and Tijdeman 1986: Theorem 7.2, Thue-Mahler finiteness for at least three non-proportional linear factors.
