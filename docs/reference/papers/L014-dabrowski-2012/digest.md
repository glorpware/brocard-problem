L014 | pp 1-18 of 18 | done

# Variations on the Brocard–Ramanujan equation

## Results
[p. 4] Theorem 2.3. There exist homogeneous D_i in Z[a,b,c], i=0,1,2,3,4, such that for integers a,b,c with all D_i(a,b,c)!=0 there are infinitely many non-equivalent integer pairs (A,B) with square-free gcd(A,B) and Ba+A, Bb+A, Bc+A, A all squares.

[p. 7] Theorem 2.8. There exist homogeneous E_i in Z[a,b,c,d], i=0,1,2,3,4, such that for integers a,b,c,d with all E_i(a,b,c,d)!=0 there are infinitely many non-equivalent integer pairs (A,B) with square-free gcd(A,B) and Ba+A, Bb+A, Bc+A, Bd+A all squares.

[p. 8] Theorem 2.11. For pairwise different integers a,b,c, if (a+b-2c)(2a-b-c)(a-2b+c)!=0 and (a-b)(a-c)(b-c) is not an integer cube, infinitely many pairs of nonzero integers A,B have cube-free gcd(A,B) and Ba+A=p^3, Bb+A=q^3, Bc+A=r^3 for p,q,r in Q.

[p. 10] Theorem 3.2. Given w in N+, if f is not identically a square, infinitely many integers B give at least two integer solutions to y^2=BU_n+w^2.

[p. 12] Theorem 3.6. For fixed positive integers t,B, infinitely many A give at least three positive integer solutions x,y to y^2=B*t^x*x!+A.

Theorem 3.8. For all but finitely many n in N_(>=2), infinitely many integer pairs A,B (depending on n) with square-free gcd(A,B) make B(n-1)!+A, Bn!+A, B(n+1)!+A, A all squares.

[p. 13] Theorem 3.9. For all but finitely many n in N_(>=2), infinitely many integer pairs A,B (depending on n) with square-free gcd(A,B) make B(n-1)!+A, Bn!+A, B(n+1)!+A, B(n+2)!+A all squares.

Theorem 3.10. Infinitely many A in N+ give at least three positive integer solutions x,y to y^2=(x!)^2+A.

[p. 14] Theorem 3.13. Infinitely many integer pairs A,B with square-free gcd(A,B) give at least four positive integer solutions to y^2=B(x!)^k+A. [note: k not quantified in the printed statement; the introduction says for any given k in N+.]

Theorem 3.14. Given n, if f(n)(1-f(n))(1-f(n+1))(1-f(n)f(n+1)) is not an integer cube, infinitely many integer pairs A,B with cube-free gcd(A,B) give at least three integer solutions to y^3=BU_x+A.

[p. 15] Theorem 3.19. Fix positive integers A,B. If ABC is true, y^k=B(x!)^m+A has only finitely many solutions in positive integers x,y,m,k>=2.

## Notation
[p. 2] f:N+ -> N+ increasing; U_n=f(1)...f(n).
[p. 3] N+ positive integers; N_(>=k) positive integers >=k; square-value symbol in source written here as "square"; x!^k means (x!)^k; p_i the i-th prime.
[p. 4] A(u,v), B(u,v) from Lemma 2.1; Disc_u, Res_u discriminant and resultant in u. E elliptic curve in short Weierstrass form; O identity; E(Q)_tors rational torsion subgroup.
[p. 6] Non-equivalence of pairs: no simultaneous scaling by a rational square (or cube in Theorem 2.11), see conditions (square), (square square).
[p. 8] s_i elementary symmetric polynomial of degree i in a,b,c,d.
[p. 14] r(n)=prod_(p|n) p, radical of nonzero integer n.

## Proofs

### 1. Introduction
[p. 1] Brocard–Ramanujan equation n!+1=y^2: expected positive integer solutions (y,n)=(5,4),(11,5),(71,7); [3] found no others for n<10^9; [19] weak ABC => finitely many.
[p. 2] [9, Conjecture 1]: exactly 28 solutions of y^2-1=p_1^α_1 ... p_k^α_k in positive integers y,α_1,...,α_k, implying a conjectural solution of the classical equation. [7]: fixed nonzero integer A, n!+A=y^2 finite unconditionally for nonsquare A, and under weak ABC for square A. [3] searched n!+B^2=y^2 for 2<=B<=50, n<=10^5, finding zero or one in each case; [23] found 27 B with at least two solutions, and infinitely many A with at least three positive integer solutions of n!+A=y^2 (question in [22], implicit in [15]). [13] treats P(y)=n! for integer polynomials deg P>=2; [1] treats P(y)=H_n for highly divisible sequences, e.g. n! and p_1...p_n.
(1) y^2=BU_n+A, U_n=f(1)f(2)...f(n).
[p. 3] Introduction states infinitude of nontrivial integer solutions of y_1^2-x_1!^2=y_2^2-x_2!^2=y_2^2-x_2!^2, meaning y_i!=x_i! for i=1,2,3. [note: second equality repeats the middle term in print; see (5).]

### 2. Construction of a class of polynomials
[p. 3] Lemma 2.1. For variables a,b,c there are A,B in Z[a,b,c] with Ba+A, Bb+A, Bc+A squares iff there exist u,v in Q(a,b,c) such that:
(2.a) A=(a-b)^2*u^4-4a(a-b)u^3*v+2(a(3a-b-c)-bc)u^2*v^2-4a(a-c)uv^3+(a-c)^2*v^4.
(2.b) B=4uv(u-v)((a-b)u-(a-c)v).
- Ba+A=p^2, Bb+A=q^2 for p,q in Q => A=(a*q^2-b*p^2)/(a-b), B=(p^2-q^2)/(a-b).
- Bc+A=r^2 for r in Q <=> (c-b)p^2+(a-c)q^2+(b-a)r^2=0.
- This is a genus-zero curve in P^2(Q) with [p:q:r]=[1:1:1]; project from this point:
(2.c) p=(b-a)u^2+(a-c)v^2; q=(a-b)u^2-2(a-b)uv+(a-c)v^2; r=(a-b)u^2-2(a-c)uv+(a-c)v^2.
- [p. 4] Substitute (2.c) into A,B => (2.a),(2.b); converse immediate.

Lemma 2.2. (1) A(u,v) has multiple roots in u iff abc(a-b)(b-c)(c-a)v=0. (2) B(u,v) has multiple roots in u iff (a-c)(b-c)v=0. (3) A(u,v),B(u,v) have a common root in u iff (a-b)(b-c)(c-a)=0.
- Homogeneity; nontrivial v!=0, take v=1.
- Magma [4] gives:
(2.d) Disc_u A=2^12*a^2*b^2*c^2*(a-b)^2*(b-c)^2*(c-a)^2*v^12.
(2.e) Disc_u B=2^8*(a-c)^2*(b-c)^2*v^10.
(2.f) Res_u(A,B)=2^8*(a-b)^2*(b-c)^4*(c-a)^4*v^16.
- Claims follow. [note: v=0 and degree-drop specializations are not treated separately.]

Theorem 2.3. See Results for exact statement.
- D_0(a,b,c)=abc(a-b)(b-c)(c-a)!=0 required.
- Lemma 2.1 plus U=u/v reduces to genus-one quartic:
(2.g) C: W^2=(a-b)^2*U^4-4a(a-b)U^3+2(3a^2-ab-ac-bc)U^2-4a(a-c)U+(a-c)^2.
- Rational point (0,a-c); standard transformation [18, p.72] gives:
(2.h) E: Y^2=X^3+pX+q,
p=-432(a^2*b^2-a^2*bc-ab^2*c+a^2*c^2-abc^2+b^2*c^2),
q=1728(ab+ac-2bc)(2ab-ac-bc)(ab-2ac+bc).
- [p. 5] Birational map φ:C -> E:
(2.i) X=((3a^2-ab-ac-bc)U^2-6a(a-c)U+3(a-c)^2+3(a-c)W)/U^2.
Y=(18/U)X+108(a-c)/U^3-a(a-b)U^3+a(3a-3c-W)U-2(a-c)(a-c+W).
[note: Y formula transcribed with the scope of the fraction as printed, without extra parentheses.]
- Rational P=(12(ab+ac+bc),216abc) corresponds to (0,c-a); rational points of order 2: T_1=(12(ab+ac-2bc),0), T_2=(12(ab-2ac+bc),0), T_3=(12(ac+bc-2ab),0).
- T_i=T_j for i!=j => D_0=0, excluded; hence nonsingular.
- Specialize a=1,b=2,c=5: P_(1,2,5)=(204,2160) on Y^2=X^3-21168X+494208; 4P=(1057/4,29233/8) => P_(1,2,5) infinite order by Nagell–Lutz => generic P infinite order.
- Mazur [17] plus full rational 2-torsion => E_(a,b,c)(Q)_tors is Z/2Z x Z/(2i)Z, i in {1,2,3,4}; possible exact orders of nonidentity P_(a,b,c): 2,3,4,6,8. For order 3 test 2P=-P; for even m, mP=O <=> (m/2)P=-(m/2)P. Source also states order m => 2mP=O.
- Computed exact-order conditions:
(2.j) order 2 <=> abc=0.
(2.k) order 3 <=> D_1=a^2-2ab+b^2-2ac-2bc+c^2=0.
(2.l) order 4 <=> D_2=(a-b-c)(a+b-c)(a-b+c)=0.
(2.m) order 6 <=> D_3=G_3(a,b,c)G_3(b,c,a)=0, where G_3(a,b,c)=3a^2-2ab-b^2-2ac+2bc-c^2.
(2.n) order 8 <=> D_4=G_4(a,b,c)G_4(b,c,a)G_4(c,a,b)=0, where G_4(a,b,c)=(a-b)^2(a^2+6ab+b^2)-4(a-b)^2(a+b)c+2(3a^2-2ab+3b^2)c^2-4(a+b)c^3+c^4.
[note: D_3 has only the two factors printed; no third cyclic factor has been supplied.]
- P_(a,b,c) infinite order iff D_t!=0 for t=0,...,4 (in the elliptic cases under consideration).
- [p. 6] φ^(-1)(iP_(a,b,c)), i=1,2,..., gives (u_i,v_i) and pairs (A_i,B_i) via (2.a),(2.b); y^2=B_i*x+A_i has rational points at x=0,a,b,c. S=set of pairs.
- Need infinite subset A of S with i!=j implying
(square) no T in Q with A_i=T^2*A_j and B_i=T^2*B_j.
- Source compares lines y_1=A_i*x+B_i and y_2=A_j*x+B_j, asserting same line => coefficients proportional by t, then t=T^2 from square values at x=0,a,b,c; isomorphism does not fix those arguments. [note: lines use A_i as slope, unlike y^2=B_i*x+A_i; proportional lines are also described as the same line.]
- For fixed i, system C_i: A(u,v)=A_i*T^2, B(u,v)=B_i*T^2 maps by (u,v,T)->(X,Y)=(u/v,T^2/v^4) to H_i: A_i*B_i*Y^2=A(X,1)B(X,1).
- A(X,1)B(X,1) degree 7 and square-free by Lemma 2.2 and D_0!=0 => H_i genus 3 => covering C_i genus >=3.
- For k_1,...,k_m with pairwise (square), union C_1(Q),...,C_m(Q) finite by Faltings [10]. Infinite-order P permits k_(m+1)>k_m outside these classes => inductively infinitely many non-equivalent pairs.
- [note: source calls C_i a curve without explicitly taking the scaling quotient; the proof does not spell out normalization to integer pairs with square-free gcd. The degree-7 argument presupposes A_i*B_i!=0.]

Remark 2.4. Even if P_(a,b,c) is torsion, the conclusion of Theorem 2.3 can hold because E_(a,b,c) may have independent rational points. Example a=1,b=100,c=121: P order 3, E_(1,100,121) rank 1, (143452,-123200) generates its infinite part (possibly not simplest choice).

Remark 2.5. Simpler sufficient test for infinite order: 3P=(X_(3P),Y_(3P)) has coordinates in Q(a,b,c) but not Q[a,b,c], and
(2.o) X_(3P)=12(ab+ac+25bc)+16cH(a,b,c)/(a^2-2ab+b^2-2ac-2bc+c^2)^2.
(2) H=54b(b+c)a^3-18b(7b^2+2bc+7c^2-c^3)a^2+90b(b-c)^2(b+c)a-18b(b-c)^4.
[p. 7]
(3) 16cH(a,b,c) not ≡ 0 (mod (a^2-2ab+b^2-2ac-2bc+c^2)^2).
- (3) <=> X_(3P_(a,b,c)) not integral => infinite order by Nagell–Lutz. More restrictive than Theorem 2.3 but easier to check.
[note: the c^3 in H is printed inside the parentheses, so H is not homogeneous as written.]

Proposition 2.6. For a,b,c in N+, consider E_(a,b,c), P_(a,b,c) of Theorem 2.3; if (3) holds then P_(a,b,c) has infinite order.
- Remark 2.5.

Corollary 2.7. For variables a,b,c,
(2.p) F(x)=8(a-b-c)(a+b-c)(a-b+c)x+(a^2-2ab+b^2-2ac-2bc+c^2)^2
satisfies F(a),F(b),F(c) squares.
- 2P=(3(3a^2-2ab+3b^2-2ac-2bc+3c^2),-27(a-b-c)(a+b-c)(a-b+c)) in E.
- Use φ^(-1)(2P), (2.a),(2.b) => F.

Theorem 2.8. See Results for exact statement.
- Apply Theorem 2.3 to F(x)=Bx+A taking square values at 0,a,b,c. Source says infinitely many polynomials A,B in Z[a,b,c] with gcd(A,B)=1.
- Translate x->x-d, then (a,b,c)->(a-d,b-d,c-d): H(x)=B'*x+A', B'=B, A'=A-dB, takes squares at a,b,c,d.
- E' and Q on E' obtained from E,P by the same triple substitution.
(2.q) E_i(a,b,c,d)=D_i(a-d,b-d,c-d), i=0,...,4.
- [p. 8] Infinite order Q_(a,b,c,d) => repeat non-equivalence argument of Theorem 2.3; details left to reader.
[note: the coprime-polynomial claim in this proof differs from the square-free integer gcd statement of Theorem 2.3.]

Corollary 2.9. For integers a,b,c,d,
(2.r) G(x)=8(s_1^3-4s_2*s_1+8s_3)x+s_1^4-8s_2*s_1^2+16s_2^2-64s_4,
s_i standard i-th symmetric polynomial in a,b,c,d, gives G(a),G(b),G(c),G(d) squares.
- Same reasoning as Corollary 2.7.

Proposition 2.10. For pairwise different positive integers a,b,c,d, consider E'_(a,b,c,d) and Q_(a,b,c,d) of Theorem 2.8. If
(4) 16(c-d)H(a-d,b-d,c-d) not ≡ 0 (mod ((a-b)^2-2((a+b)c-(a+b+c)d)+c^2-3d^2)^2)
then Q_(a,b,c,d) has infinite order on E'_(a,b,c,d).
- Proposition 2.6 under translation (2.q).

(2.s) Torsion of E:y^2=x^3+D, fixed integer D, cited [21,p.323]: D=1 => Z/6Z; D!=1 square in Z => {O,(0,sqrt(D)),(0,-sqrt(D))}; D=-432 => {O,(12,36),(12,-36)}; D!=1 cube in Z => {O,(-cuberoot(D),0)}; otherwise {O}. For E over Q(a,b,c) with a,b,c variables, source infers any rational P=(x,y) with xy!=0 has infinite order, so rank positive. [note: printed torsion list lacks normalization under sixth-power factors; the ensuing blanket inference is not qualified for constant D or twists of the exceptional cases.]

Theorem 2.11. See Results for exact statement.
- H(x)=Bx+A; H(a)=p^3, H(b)=q^3 => A=(a*q^3-b*p^3)/(a-b), B=(p^3-q^3)/(a-b).
- H(c)=r^3 <=> C:(c-b)U^3+(a-c)V^3+b-a=0, U=p/r,V=q/r.
- [p. 9] C genus 1 over Q(a,b,c), R=(1,1) as infinity => birational to
(2.t) E'':Y^2=X^3-432(a-b)^2(a-c)^2(b-c)^2.
- φ:E''->C:
(2.u) U=(72(a-b)(a-c)(b-c)^2-12(a-b)(a-c)X+X^2-2(2a-b-c)Y)/(72(a-b)^2(a-c)(b-c)-12(a-c)(b-c)X+X^2+2(a+b-2c)Y).
V=-(72(a-b)(a-c)^2(b-c)-12(a-b)(b-c)X-X^2-2(a-2b+c)Y)/(72(a-b)^2(a-c)(b-c)-12(a-c)(b-c)X+X^2+2(a+b-2c)Y).
- S=(4(a^2-ab+b^2-ac-bc+c^2),4(a+b-2c)(2a-b-c)(a-2b+c)) in E''; generic infinite order by (2.s).
- For fixed a,b,c, D=-432(a-b)^2(a-c)^2(b-c)^2 negative, not square or 1. Source says possible finite order of S does not divide 6; if D is a cube then necessarily (a+b-2c)(2a-b-c)(a-2b+c)=0, excluded. Remaining possibility D=-432T^6, T in Z, implies (a-b)(a-c)(b-c) cube, excluded.
[note: the statements concerning orders dividing 6 and D being a cube are as printed; torsion at order 2 or 3 is addressed in the subsequent exclusions.]
- Multiples of S_(a,b,c) yield pairs in S'; require infinite A' subset S' with i!=j implying
(square square) no T in Q with A_i=T^3*A_j and B_i=T^3*B_j.
- Source argues as in Theorem 2.3: C_i given by A(u,v)=A_i*T^3, B(u,v)=B_i*T^3 maps to H_i: A_i*B_i*Y^2=A(X,1)B(X,1) by (u,v,T)->(u/v,T^3/v^4). H_i genus 3; same Faltings argument => A' infinite.
[note: the proof reuses A(u,v),B(u,v), genus-three argument and fourth powers from the square case without constructing analogous binary forms for the cubic case. No extra proof or correction supplied.]

Corollary 2.12. For a,b,c in Z,
(2.v) W(x)=-9(a^2-ab+b^2-ac-bc+c^2)x+(a+b)^3+(c+a)^3-a^3-21abc+3b^2*c+3bc^2
has W(a),W(b),W(c) integer cubes.
- Similar reasoning to Corollary 2.7.

### 3. Applications to Brocard–Ramanujan type Diophantine equations
[p. 10] Proposition 3.1. Given B in N+, k in N_(>=2):
(1) For each N in N+ there exists increasing f:N+->N+ such that y^k=BU_n+1 has exactly N positive integer solutions n,y.
(2) There exists increasing f:N+->N+ such that y^k=BU_n+1 has infinitely many integer solutions n,y.
- For each positive integer a, b=((aB+1)^k-1)/(aB)>a gives Bab+1=(aB+1)^k.
- For each integer c, d=2^k*B^(k-1)*c^(k-1)>c gives Bcd+1=(2Bc)^k+1, not a k-th power. [note: proof uses positive c; "each integer c" printed.]
- (1) f(1)=((B+1)^k-1)/B, and f(i)=((BU_(i-1)+1)^k-1)/(BU_(i-1)) for i=2,...,N.
- BU_i+1=(BU_(i-1)+1)^k. [note: source inserts intermediate BU_(i-1)f(i) without +1.]
- For i>N, f(i)=2^k*B^(k-1)*U_(i-1)^(k-1); not a k-th power for n>N, f increasing => exactly N.
- (2) Same f(1), same power-producing recurrence for every i>=2; BU_i+1=(BU_(i-1)+1)^k for each i>=1 (source's range).

Theorem 3.2. See Results for exact statement.
- A=(a*q^2-b*p^2)/(a-b), B=(p^2-q^2)/(a-b) => Ba+A=p^2, Bb+A=q^2.
- a=U_m,b=U_n, m<n, A=w^2 => U_n*q^2-U_m*p^2=(U_n-U_m)w^2.
[note: p,q appear interchanged in this displayed equation relative to Ba+A=p^2, Bb+A=q^2.]
- Pick n in N+ with f(n) nonsquare, m=n-1; cancel U_(n-1) => p^2-f(n)q^2=(1-f(n))w^2. Seed (p,q)=(w,w).
- Pell P^2-f(n)Q^2=1 has infinitely many integral solutions.
- [p. 11] For Q!=0, p'=pP+qQ*f(n), q'=pQ+qP gives a larger solution. Iterate.
[note: n=1 would give m=0, outside the stated positive-index notation; proof does not explicitly ensure integrality of B after the Pell step.]

Corollary 3.3. For n in N_(>=2), there is an integer pair A,B depending on n with BU_(n-1)+A, BU_n+A, BU_(n+1)+A, A all squares. In particular infinitely many integer pairs A,B with square-free gcd(A,B) give at least four integer solutions to y^2=BU_x+A.
- a=U_(n-1), b=f(n)U_(n-1), c=f(n)f(n+1)U_(n-1); Corollary 2.7.
- B=8(a-b-c)(a+b-c)(a-b+c)!=0 by increasing f.
- Source writes A=a^2-2ab+b^2-2ac-2bc+c^2=0 iff 4ab=(c-a-b)^2. If so,
(3.a) 4f(n)=(f(n)f(n+1)-f(n)-1)^2>(f(n+1)-2f(n)^2)^2>=4f(n)^2,
provided f(n)>=3, i.e. n>=3, contradiction.
[note: (2.p) has A equal to the square of this expression, whereas this proof writes A without the square. The inequality and n>=3 restriction are printed as above; n=2 and the infinitude after normalization are not separately justified. The fourth square is at argument 0 of F; U_x was defined for positive x.]

Corollary 3.4. For k in N+, infinitely many integer pairs A,B with A square and square-free gcd(A,B) give at least three integer solutions x,y to y^2=B(x!)^k+A.
- f(n)=n^k, U_n=(n!)^k in Corollary 3.3:
(3.b) B=8((n(n+1))^k+n^k-1)((n(n+1))^k-n^k+1)((n(n+1))^k-n^k-1)*U_(n-1)^3.
A=((n^k-1)^2+n^k(1+n)^k(-2-2n^k+n^k(1+n)^k))^2*U_(n-1)^4.
- gcd(A,B)=ab^2 with a square-free; A'=A/b^2, B'=B/b^2 => gcd(A',B') square-free; solutions x=n-1,n,n+1. [note: final proof line prints y^2=A'(x!)^k+B', swapping A',B'.]

Corollary 3.5. Given k in N+, infinitely many positive integers B make
(3.c) y_1^2-B(x_1!)^k=y_2^2-B(x_2!)^k=y_3^2-B(x_3!)^k=y_4^2
solvable in positive integers k,x_i (i=1,2,3),y_j (j=1,2,3,4).
- From Corollary 3.4; source recalls [23] for equal differences with k=1,B=1.

[p. 12] Theorem 3.6. See Results for exact statement.
- Choose positive integer a>=3, b=(B/4)t^(a-1)*a!-1, c=b+1;
(3.d) A=(B^2/16)(t^b*b!-t^a*a!)^2-(B/2)(t^b*b!+t^a*a!)+1.
- Following [23, Theorem 3.2]:
B*t^a*a!+A=((B/4)(t^b*b!-t^a*a!)-1)^2;
B*t^b*b!+A=((B/4)(t^b*b!-t^a*a!)+1)^2;
B*t^c*c!+A=((B/4)(t^b*b!-t^a*a!)+2tb+2t-1)^2.
[note: a>=3 alone does not ensure b integral or b>a; source does not give a separate large-a restriction.]

Corollary 3.7. For B in N+, infinitely many A give at least three positive integer solutions x,y to y^2=Bx!+A.
- t=1 in Theorem 3.6.

Theorem 3.8. See Results for exact statement.
- In (2.h) specialize a=(n-1)!,b=n!,c=(n+1)!:
(3.e) p=-432n^2(n^4+n^3-n^2-n+1)*((n-1)!)^4,
q=1728n^3(n^2-n-1)(n^2+2n-1)(2n^2+n-2)*((n-1)!)^6.
- Scale X=((n-1)!)^2*x,Y=((n-1)!)^3*y, E':y^2=x^3+p'x+q', p'=p/((n-1)!)^4,q'=q/((n-1)!)^6; transforms P to
(3.f) P'=(3(3-4n+2n^2+4n^3+3n^4),27(n^2-1)(n^2+1)(n^2+2n-1)).
[note: (3.f) is printed, but is not the direct scaling of the P stated in Theorem 2.3.]
- Weights a,b,c:1; X:2; Y:3 => apply Proposition 2.6 with a=1,b=n,c=n(n+1).
(3.g) 16n^3(1+n)(-108+233n+285n^2+123n^3-181n^4-90n^5+18n^7) not ≡ 0 (mod (1-4n-2n^2+n^4)^2) => infinite order.
- Polynomials pairwise coprime; common divisors of their values divide 2^20*28356337^2 => only finitely many exceptions. [note: source literally says "this congruence has only finitely many solutions" after a noncongruence, though its conclusion needs finitely many failures.]
- Theorem 2.3 gives the asserted infinite pairs.

[p. 13] Theorem 3.9. See Results for exact statement.
- Theorem 2.8 and Proposition 2.10 with reasoning as in Theorem 3.8. No further explicit calculation in paper.

Theorem 3.10. See Results for exact statement.
- Sufficient to find infinitely many integer solutions of
(5) y_1^2-(x_1!)^2=y_2^2-(x_2!)^2=y_3^2-(x_3!)^2.
- x_1=n-1,x_2=n,x_3=n+1; y_i=(n-1)!*Y_i for i=1,2,3 => Y_1^2-1=Y_2^2-n^2=Y_3^2-n^2(n+1)^2.
- n=2t^2,Y_1=2t^4-1 => Y_2=2t^4,Y_3^2=4t^6(5t^2+4); Y_3=2t^3*Z => Z^2=5t^2+4; t=1,Z=3.
- Pell W^2=5T^2+1: W_k+T_k*sqrt(5)=(9+4sqrt(5))^k, k=1,2,3,...; Z_k=2W_k,t_k=2T_k.
- Printed solutions for k>=1: x_1=n_k-1,x_2=n_k,x_3=n_k+1, y_1=(32T_k^4-1)*x_1!,y_2=32T_k^4*x_1!,y_3=2W_k*x_1!.
- Printed k=1 example (17,18,19,161*17!,162*17!,378*17!), A=3279231125423782651200798720000000.
[note: last parametrization drops the factor 2t_k^3 in y_3 relative to Y_3=2t^3 Z; n_k not separately defined, and k=1 example is inconsistent with t_k=2T_k and the displayed Pell power. Values preserved.]

Remark 3.11. Other proof of Theorem 3.10 likely; (5) has many solutions even with x_1<x_2<x_3<25, method yields only one in this range. Authors expect each B gives infinitely many A with >=3 integer solutions of y^2=B(x!)^2+A; sufficient to show infinitude for each B of
(6) Y_1^2-B=Y_2^2-Bn^2=Y_3^2-Bn^2(n+1)^2.
Small numerical search motivates next conjecture.
[p. 14] Conjecture 3.12. For each B, (6) has infinitely many integer solutions.

Theorem 3.13. See Results for exact statement.
- Corollary 2.9, no further details supplied.

Theorem 3.14. See Results for exact statement.
- Theorem 2.11 at a=U_(n-1),b=U_n,c=U_(n+1).
- (a+b-2c)(2a-b-c)(a-2b+c)!=0 by increasing f.
- (a-b)(a-c)(b-c)=f(n)(1-f(n))(1-f(n+1))(1-f(n)f(n+1))*U_(n-1)^3 not a cube by hypothesis.

Remark 3.15. f(x)=x gives infinitely many pairs A,B such that y^3=Bx!+A has >=3 integer solutions. Corollary 2.12 at a=(n-1)!,b=n!,c=(n+1)! gives
(3.h) B=-9(1-2n+n^3+n^4)*((n-1)!)^2,
A=(n+1)(1+5n-17n^2+10n^3+5n^4+n^5)*((n-1)!)^3,
with solutions x=n-1,n,n+1. At n=2, y^3=7x!-15 has solutions x=1,2,3. [note: example uses rescaled/sign-changed coefficients relative to (3.h), without explaining normalization.]

Remark 3.16. Referee asks if f in Z[x] can make f(x)(1-f(x))(1-f(x+1))(1-f(x)f(x+1)) the cube of a polynomial. Computations exclude deg f=3,6,9; deg f must be divisible by 3. General case unresolved.
Conjecture 3.17. No nonconstant f in C[x] makes f(x)(1-f(x))(1-f(x+1))(1-f(x)f(x+1)) the cube of a polynomial.

Remark 3.18. If k>=2,m>=1,A,B all fixed and y^k-A irreducible over Q, y^k=B(x!)^m+A has only finitely many solutions. Easy generalization of [7, Proposition 1] (k=2,m=1); no proof details given.

(3.i) ABC: for any ε>0 exists c(ε)>0 such that for positive integers A,B,C with A+B=C and gcd(A,B)=1, C<=c(ε)r(ABC)^(1+ε).

[p. 15] Theorem 3.19. See Results for exact statement.
- d=gcd(B(x!)^m,A,y^k); apply ABC to (B(x!)^m/d,A/d,y^k/d).
- prod_(p<=x) p<4^x (p prime) => y^(k-1-ε)<=c(ε,A,B)*4^((1+ε)x).
- (x!)^(m/k)<=y and (x/e)^x<x! (Stirling) =>
(3.j) (x/e)^(x*(m-m/k-ε*m/k))<=c_1(ε,A,B)*4^((1+ε)x).
- Take ε sufficiently small => x bounded; source concludes assertion. [note: proof explicitly bounds x only; finiteness of varying m,k,y for bounded x not separately established in print.]

Remark 3.20. For fixed k>=2,m>=3, y^k=B(x!)^m+A has finitely many solutions without ABC, by Siegel [21] for integral points on curves of genus >=1; curve Y^k=BX^m+A has positive genus under these k,m conditions.

### 4. Numerical observations, open questions and conjectures
[p. 15] Question 4.1. Is there a negative integer B such that y_1^2-Bx_1!=y_2^2-Bx_2!=y_3^2-Bx_3! has infinitely many integer solutions x_i,y_i?
- Equivalent to infinitely many A giving >=3 integer solutions of y^2+|B|x!=A; for each negative B and fixed A, only finitely many solutions.
- Authors expect infinitude of such A for each negative B. B=-1 searched for x<=28 (Table 1). Square A=a^2, positive B<=10^7,a<=100,x<=40 searched (Table 2).

Conjecture 4.2. If B in N+ and y^2=Bx!+1 has at least three integer solutions, B=1,7,8,40 or 840.

Remark 4.3. Positive integer pairs A,B with square-free gcd(A,B), A square, y^2=Bx!+A having >=4 positive integer solutions x,y:
[p. 16]
- y^2=21x!+1260^2, x=10,11,13,15;
- y^2=442x!+139^2, x=4,5,6,7;
- y^2=2431x!+441080640^2, x=17,18,19,21.
- Finiteness for square A follows only under ABC (as stated). Listed solutions only ones with x<=10^4. Authors say these are the only equations with B<=10^5, square A and at least two solutions with x<=20. [note: "two" is printed and conflicts with numerous entries of Table 2.]
- Search method in Computations. No examples with >=5 solutions found.

Question 4.4. Can more integer pairs A,B be found with A square, gcd(A,B) square-free and y^2=Bx!+A having >=4 positive integer solutions?
Question 4.5. Is there an integer pair A,B for which y^2=Bx!+A has >=5 positive integer solutions?

Remark 4.6. [9, Conjecture 1]: exactly 28 solutions of n^2-1=p_1^α_1...p_k^α_k in positive integers n,α_1,...,α_k (p_i i-th prime). Can conjecturally determine all solutions of y^2=Bx!+A for square A.
- For 21x!+1260^2, 21=3*7,1260=2^2*3^2*5*7: check x<=14; numeric search gives four solutions for x<=100; [9, Conjecture 1] conjecturally excludes Y^2-1=21*x!/1260^2 at x>=15.
- [p. 17] Hence expected only four positive solutions from Remark 4.3.
- For 442x!+139^2 check x<=278, then conjecture gives no x>7.
- For 2431x!+441080640^2, 2431=11*13*17,441080640=2^6*3^4*5*7*11*13*17: check x<=51, then conjecture. Computations Magma [4].

Remark 4.7. [9, §2.1] gives solution of y^2=2^α*3^β*5^γ*x!+1 in positive integers α,β,γ,y and x<=6. Conjecture 1 of [9] gives expected full set; anticipated extension to y^2=Bx!+A with fixed square A and only prime factors of B specified.
[omitted: the referenced solution set is not enumerated in this paper, p. 17.]

Remark 4.8. Lebesgue–Nagell x^2+C=y^n (x>=1,y>=1,n>=3), with only prime factors of positive integer C>1 specified, studied in [8] and cited works. Expected variant [9,2.3(i)] of Conjecture 1 for y^n-1 (fixed n>=3), with Lebesgue–Nagell results, would give expected solutions to q_1^β_1...q_k^β_k*x!+u^2=y^n in nonnegative integers β_1,...,β_k,x,y for fixed primes q_1,...,q_k and positive integers u,n>=3.

Question 4.9. For which k in N_(>=3) is P_k nonempty? infinite?
(4.a) P_k={A in Z excluding -1,0: y^k=x!+A has at least two integer solutions with x>=1}.
- A=-1 excluded since x=1,2 give solutions for every k.
- k=3: -127 in P_3, y^3=x!-127 has (x,y)=(2,-5),(7,17).
- k=4: -5864346864 in P_4, A not fourth power and not square mod 23; computation gives only (x,y)=(13,138),(14,534). [note: "only" as printed, listing positive y; negative y also possible for an even exponent.]

Problem 4.10. For increasing f:N+->N+, U_n=f(1)...f(n), describe f such that U_n+1=f(m)^2 has no positive integer solutions n,m. Same for BU_n+A=f(m)^2.

Remark 4.11. p_1...p_n+1=p_m^2 has no solution (p_i i-th prime); Marques [16] proves F_1...F_n+1=F_m^2 has no solution for Fibonacci F_i. For f(n)=a*g(n)+a-1, arbitrary sequence g(1),g(2),... of natural numbers, a in N_(>=2), U_n+1=f(m)^2 has no integer solutions.
- Reduce modulo a => (-1)^n+1 ≡ 1 (mod a), impossible.

Problem 4.12. Consider U_n=prod_(i=1..t) U_(a_i), n>a_1>=a_2>=...>=a_t>=2. Show under ABC only finitely many nontrivial solutions; f(n)=n treated by [14].
[p. 18] Problem 4.13. Use [2] method to show the set of positive n admitting y with y^2=BU_n+A has density zero.
[note: Problems 4.12 and 4.13 do not state additional restrictions on f; Proposition 3.1(2) permits all n to be solutions for specially chosen increasing f.]

## Computations
[p. 4] Lemma 2.2: Magma discriminants/resultant (2.d)-(2.f). [p. 5] Theorem 2.3: specialized P and multiples; torsion polynomials (2.j)-(2.n). [p. 6] Remark 2.4: rank-one example. [p. 12] Theorem 3.8: polynomial common divisor bound. [p. 13] Remark 3.11: small search for (5),(6), x_1<x_2<x_3<25 for (5); no method/count beyond this. [p. 14] Remark 3.16: degrees 3,6,9 excluded computationally; no algorithm details. No runtimes supplied.

[p. 15] Table 1: y^2+x!=A, at least three integer solutions with x<=28. Rows A : x values:
- 145 : 1,4,5
- 46249 : 4,7,8
- 63121 : 5,7,8
- 42916624 : 8,10,11
- 18700677890064 : 9,13,15
- 28112213204100 : 12,15,16
- 41654823930457982576640000 : 22,23,25
- 445860623276908458083942400 : 24,25,26
- 666474080134036599385635225600 : 23,25,27

[p. 16] Table 2: y^2=Bx!+a^2 with at least three solutions, B<=10^7,a<=100,x<=40. Rows (a,B) : x values:
- (1,1) : 4,5,7
- (1,7) : 4,5,6
- (1,8) : 1,3,5
- (1,40) : 2,4,7
- (1,840) : 1,2,3
- (4,2) : 4,5,8
- (4,154) : 2,5,11
- (5,10) : 5,6,8
- (5,56) : 1,3,4
- (11,2) : 4,5,7
- (11,30) : 4,5,7
- (11,84) : 2,3,5
- (13,280) : 2,3,4
- (13,1020) : 2,4,8
- (19,11) : 4,5,6
- (19,161) : 4,6,7
- (19,1320) : 1,3,4
- (26,4370) : 3,6,8
- (29,35) : 4,5,7
- (29,1008) : 1,3,5
- (37,312) : 1,5,8
- (38,4690) : 3,6,7
- (39,21) : 4,6,8
- (41,5852) : 4,5,7
- (44,100282) : 2,4,10
- (49,1320) : 1,2,5
- (53,1634) : 4,8,10
- (57,6) : 5,6,7
- (61,21) : 4,5,7
- (69,23052) : 4,7,9
- (71,408408) : 1,3,5
- (89,4760) : 3,5,9
- (89,4862) : 4,5,7
- (92,2730) : 2,4,8

Remark 4.3 search:
- Given B and x_1<x_2<=20, K=B(x_2!-x_1!), D={d in N+: d|K, d<K/2}.
- For each d in D, y_1=(K/d-d)/2,y_2=(K/d+d)/2,A=y_i^2-Bx_i!, i=1,2; these satisfy y_i^2=Bx_i!+A.
- Test A square, then seek additional solutions with x<=100. [note: printed divisor condition alone does not ensure positive integral y_i; no parity or sqrt(K) condition specified.]
- B<=10^5: three four-solution examples in Remark 4.3, solutions checked up to x<=10^4; same divisor method searched for >=5 solutions without success. No time given. Table 1 and Table 2 search algorithms not separately stated.
[p. 17] Remark 4.6: Magma [4], finite searches and conditional exclusions with cutoffs 14,100,278,51 as above. Question 4.9: examples and mod 23 test, no computation detail/time given.

## Remarks
[p. 6] Remark 2.4: torsion of designated P does not preclude positive rank; Remark 2.5: easier sufficient test (3).
[p. 13] Remark 3.11 and Conjecture 3.12: alternative proof for squared factorial, extend to each B via (6).
[p. 14] Remark 3.16 and Conjecture 3.17: exclude polynomial cubes of the four-factor expression over C.
[p. 15] Question 4.1: negative B; Conjecture 4.2: five possible B for three solutions with A=1.
[p. 16] Questions 4.4,4.5: more four-solution square-A examples, and any five-solution example; Remark 4.6: conjectural completeness using [9].
[p. 17] Remarks 4.7,4.8: specified prime support and Lebesgue–Nagell extensions; Question 4.9: nonemptiness/infinitude of P_k; Problem 4.10 and Remark 4.11: no-solution classes of f; Problem 4.12: ABC finiteness of products of U_n.
[p. 18] Problem 4.13: density-zero method. Exact statements and details retained in Proofs. Notes flag apparent inconsistencies of the source; no repairs or external verification of the mathematical claims.

## Cites
[p. 18]
- [1] Berend–Harmse 2005: highly divisible sequence equations P(y)=H_n.
- [2] Berend–Osgood 1992: density method proposed in Problem 4.13.
- [3] Berndt–Galway 2000: classical and square-shift factorial searches.
- [4] Bosma–Cannon–Playoust 1997: Magma computations.
- [7] Dąbrowski 1996: finiteness for n!+A=y^2; Proposition 1 generalized in Remark 3.18.
- [8] Dąbrowski 2011: specified prime support Lebesgue–Nagell.
- [9] Dąbrowski 2012: Conjecture 1 (28 smooth-support solutions), §2.1 and §2.3(i), conditional exclusions/extensions.
- [10] Faltings 1983: finiteness of rational points for genus >=2.
- [13] Luca 2002: polynomial-factorial equation.
- [14] Luca 2007: products of factorials, Problem 4.12.
- [15] Luca–Togbé 2007: implicit three-solution question.
- [16] Marques 2011: Fibonacci no-solution equation.
- [17] Mazur 1977: rational torsion classification.
- [18] Mordell 1969, p.72: quartic to Weierstrass transformation.
- [19] Overholt 1993: weak ABC finiteness for classical equation.
- [21] Silverman 1986, p.323: torsion for y^2=x^3+D; Siegel integral-point finiteness (Remark 3.20).
- [22] Togbé 2006: three-solution question for x!+A.
- [23] Ulas 2012: two/three-solution constructions; Theorem 3.2 used for Theorem 3.6.
