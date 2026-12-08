L019 | pp 1-10 of 10 | done

# Brocard-Ramanujan problem for polynomials over finite fields

## Results
[p. 2] Theorem (Theorem A.2). If F_q has odd characteristic, there are only finitely many solutions (X,n) to X^2-1=Π_C(n).

[p. 3] Theorem (Proposition 2.3, Corollary 3.8, Theorem 3.9). Assume F_q has characteristic p and q=p^ℓ.
1. If p ≡ 1,7 (mod 8) or ℓ is even, the solutions to X^2-1=Π_C(qn) are (X,n)=(sqrt(2),0), where sqrt(2) denotes the square roots of 2 in F_q.
2. If p ≡ 3,5 (mod 8) and ℓ is odd, X^2-1=Π_C(qn) has no solution.
3. If p=2 and ℓ=1, the solutions to X^2-1=Π_C(2n) are (X,n)=(0,0).
4. If p=2 and ℓ>=2, the solutions to X^2-1=Π_C(qn) are
(1.a) (X,n)=(prod_(i=0..m) D_(i+1)^(n_i)+1, 2*sum_(i=0..m) n_i*q^i)
for all nonnegative integers 0<=n_i<2^(ℓ-1) and m. In particular there are infinitely many solutions to X^2-1=Π_C(qn).

The paper concludes that there are infinitely many solutions iff F_q is an extension of F_4.
[note: case 1 as printed does not exclude p=2 with even ℓ, so it overlaps case 4. Theorem 3.9 explicitly restricts case 1 to odd characteristic. The extension-of-F_4 conclusion also conflicts with case 4 for odd ℓ>=3, since F_(2^ℓ) contains F_4 iff 2 divides ℓ. Retain the printed statements.]

[p. 6] Theorem 3.4. Let q=p^ℓ, p>2. For fixed a in F_q^×, assume (X,n) solves X^2-a=Π_C(qn). Then every digit of n in base q is a multiple of p.

[p. 8] Theorem 3.9. Assume F_q has odd characteristic and q=p^ℓ. Solutions to X^2-1=Π_C(qn) exist iff p ≡ 1,7 (mod 8) or ℓ is even. In particular the solutions are (X,n)=(sqrt(2),0), where sqrt(2) denotes the square roots of 2 in F_q.

[p. 9] Theorem A.1 ([8,10]). Let f(T),g(T),h(T) be relatively prime polynomials in F_q[T] with f(T)+g(T)=h(T); rad(p) is the product of the distinct irreducible factors of the polynomial p(T). Then max{deg(f),deg(g),deg(h)}<=deg(rad(fgh))-1.
[note: the positive-characteristic Mason-Stothers theorem requires a nonvanishing-derivative hypothesis; it is absent from the printed statement. See the note at Theorem A.2.]

## Notation
[p. 2] p rational prime, q=p^ℓ, F_q finite field of q elements, T indeterminate. n=n_0+n_1*q+...+n_m*q^m is its base-q expansion, with digits 0<=n_i<q (n_m!=0 when n>0 and m is the highest index). Carlitz factorial [3]:
(1.b) Π_C(n)=prod_(i=0..m) D_i^(n_i).
(1.c) D_0=1; for i>=1, D_i=prod_(j=0..i-1)(T^(q^i)-T^(q^j))=prod_(j=0..i-1)(T^(q^(i-j))-T)^(q^j).
Π_C(n) independent of residue of n mod q, since D_0=1.
(1.1) X^2-1=Π_C(qn), for monic X in F_q[T] and nonnegative integer n.
[note: monicity in the introduction conflicts with the later inclusion of X=0 and both constant square roots of 2. The statements below retain the paper's solution sets.]
[p. 5] d/dT formal derivative; deg polynomial degree.
[p. 6] a in F_q^× nonzero constant; Q(T) defined in (3.b).
[p. 9] rad(p) product of distinct irreducible factors of polynomial p(T).

## Proofs

### 1. Introduction
[p. 1] Classical problem x^2-1=n!: conjectured solutions (x,n)=(5,4),(11,5),(71,7), as stated in the paper.
[p. 2] Definitions (1.b),(1.c); reduction (1.1) uses independence from n mod q. The paper characterizes all solutions without Mason-Stothers, whose proposed finiteness argument is in Appendix A.
[p. 3] Introductory theorem: see Results for all four cases, including the printed iff claim.

### 2. Even characteristic case
[p. 3] Here q=2^ℓ.

Lemma 2.1 (cf. [6, Proposition 3.1.6]). The following properties hold for D_i:
(2.a) D_i=(T^(q^i)-T)*D_(i-1)^q for i>=1.
(2.b) D_i=prod_(g monic, deg g=i) g (product of all monic polynomials of degree i).
- Cited from [6]; no proof given.

[p. 4] Proposition 2.2. When q=2, the solution to X^2-1=Π_C(2n) is (X,n)=(0,0).
- In characteristic 2, (X-1)^2=Π_C(2n) => Π_C(2n) is a square.
- Every monic irreducible of degree i divides D_i exactly once <= (2.b).
- Binary digits n_i in {0,1}; if n_i=1 and n_j=0 for all j>i>=0, any monic irreducible of degree i+1 divides Π_C(2n) exactly once <= (1.b),(2.b), shifted digits.
- Square => n=0, Π_C(2n)=1 => X=0.

Proposition 2.3. When q=2^ℓ and ℓ>=2, the solutions to X^2-1=Π_C(qn) are
(2.c) (X,n)=(prod_(i=0..m) D_(i+1)^(n_i)+1, 2*sum_(i=0..m) n_i*q^i)
for all nonnegative integers 0<=n_i<2^(ℓ-1) and m. In particular infinitely many solutions to X^2-1=Π_C(qn) for ℓ>=2.
- As in Proposition 2.2, (X-1)^2=Π_C(qn); each monic irreducible of degree i divides D_i exactly once.
- Π_C(qn) square => all base-q digits of n even <= (2.b), comparison starting with irreducibles of highest degree.
- Conversely, for n=sum_(i=0..m) n_i*q^i with all n_i even:
(2.d) sqrt(Π_C(qn))=prod_(i=0..m) D_(i+1)^(n_i/2).
- X=sqrt(Π_C(qn))+1 belongs to F_q[T] and satisfies (1.1) <= (2.d), characteristic 2.
- Rewrite even digits as twice the digits in (2.c) => displayed parameterization, infinitely many for ℓ>=2.

The paper restates that Proposition 2.3 gives infinitely many solutions to X^2-1=Π_C(n) when p=2^ℓ and ℓ>=2, and says that the odd case has at most two solutions, so infinitude is equivalent to F_q being an extension of F_4. [note: p=2^ℓ here is printed instead of q=2^ℓ; the iff claim conflicts with Proposition 2.3 as noted above. The at-most-two count refers to the normalized equation (1.1), not the unrestricted n.]

### 3. Odd characteristic case
[p. 5] Here q=p^ℓ, p>2. Use formal derivatives.

Lemma 3.1. For n>=1,
(3.a) (d/dT)D_n=-D_n/(T^(q^n)-T).
- (d/dT)D_n=(d/dT)prod_(i=0..n-1)(T^(q^n)-T^(q^i)).
- Terms vanish except the derivative of the factor i=0, since q is a multiple of p.
- (d/dT)D_n=prod_(i=1..n-1)(T^(q^n)-T^(q^i))*(d/dT)(T^(q^n)-T)=-prod_(i=1..n-1)(T^(q^n)-T^(q^i))=-D_n/(T^(q^n)-T).

Lemma 3.2. For n=n_0+n_1*q+...+n_m*q^m with n_m!=0,
(d/dT)Π_C(qn)=-(sum_(i=0..m) n_i*prod_(j=0..m,j!=i)(T^(q^(j+1))-T))*Π_C(qn)/prod_(i=0..m)(T^(q^(i+1))-T).
In particular, the second factor is a polynomial.
- Differentiate (1.b) with shifted digits, using Lemma 3.1:
(d/dT)Π_C(qn)=-sum_(i=0..m) (n_i*D_(i+1)/(T^(q^(i+1))-T))*D_(i+1)^(n_i-1)*prod_(j=0..m,j!=i) D_(j+1)^(n_j)
=-(sum_(i=0..m) n_i/(T^(q^(i+1))-T))*Π_C(qn).
[p. 6]
(3.3) (d/dT)Π_C(qn)=-(sum_(i=0..m) n_i*prod_(j=0..m,j!=i)(T^(q^(j+1))-T))*Π_C(qn)/prod_(i=0..m)(T^(q^(i+1))-T).
- Second factor polynomial <= n_m!=0 and (1.c):
D_(m+1)/prod_(i=0..m)(T^(q^(i+1))-T)=prod_(i=1..m+1)(T^(q^i)-T)^(q^(m+1-i)-1) in F_q[T].

Theorem 3.4. Let q=p^ℓ, p>2. For fixed a in F_q^×, if (X,n) solves X^2-a=Π_C(qn), then all base-q digits of n are multiples of p.
- Let n=n_0+n_1*q+...+n_m*q^m with n_m!=0. Take degrees using (1.b),(1.c):
(3.5) deg(X)=(1/2)*sum_(i=0..m) n_i*(i+1)*q^(i+1).
- Differentiate X^2-1=Π_C(qn) as printed (the derivative is unchanged for the constant a); Lemma 3.2:
(3.6) 2X*(d/dT)X=-(sum_(i=0..m) n_i*prod_(j=0..m,j!=i)(T^(q^(j+1))-T))*Π_C(qn)/prod_(i=0..m)(T^(q^(i+1))-T).
- Define first factor:
(3.b) Q(T)=-(sum_(i=0..m) n_i*prod_(j=0..m,j!=i)(T^(q^(j+1))-T)).
(3.7) deg(Q)<=sum_(i=2..m+1) q^i=(q^(m+2)-q^2)/(q-1)<=(3/2)*(q^(m+1)-q).
[p. 7]
- Substitute Π_C(qn)=X^2-a into (3.6):
(3.c) 2X*(d/dT)X=Q(T)*(X^2-a)/prod_(i=0..m)(T^(q^(i+1))-T);
2*(d/dT)X=Q(T)*(X^2-a)/(X*prod_(i=0..m)(T^(q^(i+1))-T)).
- Assume Q(T)!=0 => (d/dT)X!=0; gcd(X^2-a,X)=1 since a!=0 => Q(T)/X in F_q[T].
- Case m>=2:
(3.d) deg(Q)<=(3/2)*(q^(m+1)-q)<n_m*(m+1)*q^(m+1)/2<=(1/2)*sum_(i=0..m) n_i*(i+1)*q^(i+1)=deg(X)
<= (3.5),(3.7), n_m!=0, all n_i>=0. Contradiction to Q(T)/X polynomial.
- Thus m<=1. Case n_1*n_0=0 and n_0+n_1>0:
(3.e) 2*(d/dT)X=n_0*(X^2-a)/(X*(T^q-T)) or 2*(d/dT)X=n_1*(X^2-a)/(X*(T^(q^2)-T)).
- n_i/X is not polynomial (nonzero coefficient under Q!=0); source concludes no solutions to X^2-1=Π_C(qn) in this case.
[note: (3.e) has positive signs in print, whereas (3.6) has a minus sign. The exclusion occurs under the assumption Q!=0, and the theorem concerns X^2-a, not only X^2-1.]
- Case n_1*n_0>0:
(3.f) deg(Q)=q^2<(2*n_2*q^2+n_1*q)/2=deg(X)
=> contradiction to Q(T)/X polynomial.
[note: n_2 and n_1 are printed in (3.f) although m<=1; the degree formula (3.5) uses n_1 and n_0 here. The equality deg(Q)=q^2 also need not hold when n_0 vanishes in F_q. Printed comparison retained.]
- All cases with Q!=0 contradicted => Q(T)=0.
- Compare coefficients of each degree in (3.b) => n_i=0 in F_q for every i => p divides each base-q digit n_i.
[note: n=0 is not included in the n_m!=0 setup; its digit condition is trivial.]

Corollary 3.8. Assume q=p, i.e. ℓ=1.
1. If p ≡ 3,5 (mod 8), no solution to X^2-1=Π_C(pn).
2. If p ≡ 1,2,7 (mod 8), the solutions to X^2-1=Π_C(pn) are (X,n)=(sqrt(2),0), where sqrt(2) denotes the square roots of 2 in F_p.
- p=2: Proposition 2.2.
- [p. 8] p>2: all base-p digits multiples of p by Theorem 3.4 => n=0.
- Π_C(0)=1 => X^2=2, solvable in F_p iff p ≡ 1,7 (mod 8) (quadratic residues).

Theorem 3.9. Assume F_q has odd characteristic and q=p^ℓ. Then X^2-1=Π_C(qn) has solutions iff p ≡ 1,7 (mod 8) or ℓ is even. In particular the solutions are (X,n)=(sqrt(2),0), where sqrt(2) denotes the square roots of 2 in F_q.
- Let (X,n) solve X^2-1=Π_C(pn) as printed. By Theorem 3.4 assume n=p*n_0+p*n_1*q+...+p*n_m*q^m, n_m!=0, n_i<q/p.
[note: the proof starts with Π_C(pn) rather than Π_C(qn) in the theorem; the subsequent equations use Π_C(qn).]
(3.10) X^2-1=prod_(i=0..m) D_(i+1)^(p*n_i).
- X^2=(1+prod_(i=0..m) D_(i+1)^(n_i))^p <= characteristic p.
- gcd(2,p)=1 and F_q[T] UFD => X is a p-th power of a polynomial (constant units also have p-th roots in F_q).
- Put X=Y^p; take p-th root:
(3.11) Y^2-1=prod_(i=0..m) D_(i+1)^(n_i).
- Theorem 3.4 => each n_i multiple of p. Same p-th root argument:
Z^2-1=prod_(i=0..m) D_(i+1)^(n_i/p).
- Iterate => all n_i divisible by arbitrarily high powers of p => n_i=0, n=0 (contradicts nonzero leading digit if n>0).
- Thus X^2=2. F_q^*=<g> cyclic of order q-1=p^ℓ-1, g a generator.
- p ≡ 1,7 (mod 8): same solution pairs as prime field case (Corollary 3.8).
- p ≡ 3,5 (mod 8): X^2-2 irreducible in F_p; F_(p^2)=F_p[X]/(X^2-2) contains a root.
- [p. 9] Extension degree => root in F_(p^ℓ) iff ℓ even. Hence all solutions over F_(p^ℓ) for ℓ>1.

Proposition 2.3, Corollary 3.8 and Theorem 3.9 characterize (1.1); independence of Π_C(n) from n mod q in §1 yields all solutions to X^2-1=Π_C(n) in F_q[T].

### Appendix A. Mason-Stothers theorem and finiteness of solutions
[p. 9] Theorem A.1 ([8,10]). Let f(T),g(T),h(T) be relatively prime polynomials in F_q[T] such that f(T)+g(T)=h(T). Define rad(p) as the product of the distinct irreducible factors of p(T). Then
(A.a) max{deg(f),deg(g),deg(h)}<=deg(rad(fgh))-1.
- Cited theorem; no proof given.
[note: as in Results, no nonvanishing-derivative hypothesis is stated, which is needed in positive characteristic.]

Theorem A.2. If F_q has odd characteristic, there exist only finitely many solutions (X,n) to X^2-1=Π_C(n).
- Let (X,n)=(f(T),n_0+n_1*q+...+n_m*q^m) be a solution. As in (3.5),
(A.3) deg(f)=(1/2)*sum_(i=0..m) n_i*i*q^i.
- (f(T)-1)+2=f(T)+1; the three polynomials f(T)-1,2,f(T)+1 relatively prime since odd characteristic.
- rad(2(f(T)-1)(f(T)+1))=rad((f(T)-1)(f(T)+1))=rad(Π_C(n)).
[p. 10]
(A.4) (1/2)*sum_(i=0..m) n_i*i*q^i=deg(f)<=deg(rad(Π_C(n)))-1.
<= Mason-Stothers (Theorem A.1) and (A.3).
- By (1.c), rad(Π_C(n)) divides prod_(i=1..m)(T^(q^i)-T).
- q>=3 =>
(A.5) deg(rad(Π_C(n)))-1<=sum_(i=1..m) q^i=q^m+(q^m-q)/(q-1)<=q^m+(1/2)*q^m=(3/2)*q^m.
- (A.4),(A.5) => (1/2)*sum_(i=0..m) n_i*i*q^i<=(3/2)*q^m => m<=3 => finitely many n and solutions.
[note: the application of Mason-Stothers in (A.4) does not establish its necessary positive-characteristic derivative hypothesis for f-1,2,f+1. In particular the constant solutions are not covered by (A.4). The appendix's argument is retained as printed; Theorem 3.9 already supplies the finiteness conclusion independently.]

## Computations
[p. 10] No computational searches, data or timings reported; the paper states that no data were used.

## Remarks
[p. 2] The complete classification is obtained without the Mason-Stothers theorem; Appendix A is an alternative finiteness argument as presented. No explicit open problems or suggested improvements are stated. The notes above identify apparent inconsistencies and missing hypotheses without changing the printed results.

## Cites
[p. 2] [3] Carlitz 1935: definition of Carlitz factorial for polynomial rings over finite fields.
[p. 3] [6] Goss 1996, Proposition 3.1.6: recursion and product characterization of D_i (Lemma 2.1).
[p. 9] [8] Mason 1984: polynomial abc inequality in Theorem A.1.
[10] Stothers 1981: polynomial abc inequality in Theorem A.1.
