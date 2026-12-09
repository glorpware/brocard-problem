L110 | pp 1-14 of 14 | done
# Pell's equation, II

## Results

[p. 1] **Lemma 2.1.** For every nonsquare positive integer d, infinitely many positive integer pairs (x,y) satisfy |x-y sqrt(d)| < 1/y.

[p. 2] **Theorem 2.3 (Lagrange).** For every positive integer d that is not a square, x^2-dy^2=1 has a nontrivial integral solution.

[p. 4] **Theorem 3.3.** Fix u=a+b sqrt(d), where a^2-db^2=1 and a,b are positive integers. For each n in Z-{0}, every integral solution of x^2-dy^2=n is (x'+y' sqrt(d))u^k, where x'^2-dy'^2=n, k in Z, and

(3.1) |x'| <= sqrt(|n|)(sqrt(u)+1/sqrt(u))/2 and |y'| <= sqrt(|n|)(sqrt(u)+1/sqrt(u))/(2 sqrt(d)).

If n>0, we can take |y'| <= sqrt(n)(sqrt(u)-1/sqrt(u))/(2 sqrt(d)) < sqrt(nu)/(2 sqrt(d)).

[p. 7] **Corollary 3.5.** For a generalized Pell equation x^2-dy^2=n with n!=0 there is a finite set of solutions such that every solution is a Pell multiple of one of these solutions.

[p. 10] **Theorem 5.1.** If positive integers x,y satisfy x^2-dy^2=n with |n| < sqrt(d), then x/y is a convergent to the continued fraction of sqrt(d).

[p. 11] **Corollary 5.2.** For each positive solution to x^2-dy^2=±1 there is a convergent p/q to sqrt(d) such that x=p and y=q.

[p. 12] **Theorem A.1.** For an integer m>=2 let d=m^2-2. The bounds on |x'| and |y'| in Theorem 3.3 for x^2-dy^2=2 are |x'|<=m and |y'|<=1, and the only positive integer solution within those bounds is (x',y')=(m,1).

[p. 13] **Theorem A.2.** For an integer m>=1 let d=4m^2+2. The bounds on |x'| and |y'| in Theorem 3.3 for x^2-dy^2=2m^2+1 are |x'|<=2m^2+1 and |y'|<=m, and (x,y)=(2m^2+1,m) is a solution.

## Notation

[p. 1] d is a positive nonsquare integer; Z+ is the set of positive integers. A solution means an integral solution; a nontrivial Pell solution differs from (±1,0).

[p. 4] n in Z-{0}; write a solution as either (x,y) or x+y sqrt(d) in Z[sqrt(d)]. A Pell multiple of a solution is the pair (ax+dby,ay+bx), or the product (a+b sqrt(d))(x+y sqrt(d)), with a^2-db^2=1. The relation is symmetric, since the inverse of a+b sqrt(d) is a-b sqrt(d). To test it, rationalize the ratio and check that its coefficients are integers satisfying Pell's equation. E.g. (1+sqrt(3))/(1-sqrt(3))=-2-sqrt(3), a Pell solution; (4+sqrt(3))/(4-sqrt(3))=(19+8 sqrt(3))/13, not integral.

[p. 4] For (x,y) in Z^2-{(0,0)}, L(x+y sqrt(d))=(log|x+y sqrt(d)|,log|x-y sqrt(d)|) in R^2. In Theorem 3.3 u=a+b sqrt(d) with a,b in Z+, a^2-db^2=1; x',y' are reduced solution coefficients.

## Proofs

### Lemma 2.1
[p. 1]
- For each integer m>=2 use the m+1 numbers below and the m half-open intervals [i/m,(i+1)/m), i=0,...,m-1, partitioning [0,1).
(2.1) 0,sqrt(d),2 sqrt(d),...,m sqrt(d).
- Two indices 0<=a<b<=m have fractional parts in a common interval <= pigeonhole principle.
(2.2) a sqrt(d)=A+ε, b sqrt(d)=B+δ, where A,B in Z and ε,δ in [i/m,(i+1)/m).
- |ε-δ|<1/m <= half-open interval; hence |(B-A)-(b-a)sqrt(d)|<1/m.
- Put x=B-A, y=b-a; 0<y<=m.
(2.3) |x-y sqrt(d)|<1/m<=1/y.
- x>y sqrt(d)-1>=sqrt(d)-1>0 <= (2.3).
[p. 2]
- Choose a positive integer m' with 1/m'<|x-y sqrt(d)|, possible since sqrt(d) is irrational; repeat the construction to get x',y' in Z+, y'<=m', |x'-y' sqrt(d)|<1/m'<=1/y'.
(2.4) |x'-y' sqrt(d)|<1/m'<|x-y sqrt(d)|.
- The pairs differ; iterate to obtain infinitely many distinct pairs.

### Example 2.2
[p. 2]
- d=7, m=10. Fractional parts of k sqrt(7) to two decimals, k=0,...,10: 0,.64,.29,.93,.58,.22,.87,.52,.16,.81,.45.
- Pairs (a,b)=(2,5),(4,7),(6,9) occupy common intervals [i/10,(i+1)/10); b-a=3. For (2,5), 2 sqrt(7)=5.29..., 5 sqrt(7)=13.22...; |(2 sqrt(7)-5)-(5 sqrt(7)-13)|<1/10 => |8-3 sqrt(7)|<1/10<1/3. All three yield (x,y)=(8,3).
- |8-3 sqrt(7)|≈.0627>1/20; use m'=20. With k=0,14, 14 sqrt(7)=37.0405..., so |(0 sqrt(7)-0)-(14 sqrt(7)-37)|≈.04<1/20 => |37-14 sqrt(7)|<1/20<1/14, yielding (37,14).
- With k=2,19: 2 sqrt(7)=5.2915..., 19 sqrt(7)=50.2692...; |(2 sqrt(7)-5)-(19 sqrt(7)-50)|≈.02<1/20 => |45-17 sqrt(7)|<1/20<1/14, yielding (45,17). [note: the last displayed upper bound is 1/14 in the source although y'=17.]
- The same argument applies to irrational α in R: infinitely many integral pairs with y>0 satisfy |x-yα|<1/y; drop x>0 for α<0.

### Theorem 2.3
[p. 3]
- Infinitely many x,y in Z+ with |x-y sqrt(d)|<1/y <= Lemma 2.1.
- x=x-y sqrt(d)+y sqrt(d)<=|x-y sqrt(d)|+y sqrt(d)<1/y+y sqrt(d)<=1+y sqrt(d).
- |x^2-dy^2|=(x+y sqrt(d))|x-y sqrt(d)|<(1+2y sqrt(d))/y=1/y+2 sqrt(d)<=1+2 sqrt(d).
- Some integer M with |M|<1+2 sqrt(d) occurs infinitely often <= pigeonhole principle; M!=0 <= irrationality of sqrt(d).
(2.5) x^2-dy^2=M.
- Choose distinct positive solution pairs (x_1,y_1),(x_2,y_2) with x_1≡x_2 (mod |M|), y_1≡y_2 (mod |M|) <= finitely many residue pairs, pigeonhole principle.
- x_1=x_2+Mk, y_1=y_2+Mℓ, k,ℓ in Z; hence x_1±y_1 sqrt(d)=x_2±y_2 sqrt(d)+M(k±ℓ sqrt(d)).
- Factor M=(x_2+y_2 sqrt(d))(x_2-y_2 sqrt(d)).
(2.6) x_1+y_1 sqrt(d)=(x_2+y_2 sqrt(d))(1+(x_2-y_2 sqrt(d))(k+ℓ sqrt(d))).
(2.7) x_1-y_1 sqrt(d)=(x_2-y_2 sqrt(d))(1+(x_2+y_2 sqrt(d))(k-ℓ sqrt(d))).
- Write second factors as x±y sqrt(d) with x,y in Z; multiply (2.6),(2.7): M=M(x^2-dy^2), so x^2-dy^2=1.
- x!=0 since d>0. If y=0 then x=±1: x=1 forces identical pairs; x=-1 forces x_1=-x_2, contrary to positivity. Thus y!=0.
- Change signs as needed to obtain x,y in Z+.

### Remark 2.4
[p. 4] Equal norms x_1^2-dy_1^2=x_2^2-dy_2^2=M alone do not ensure that the ratio is an integral Pell solution: 5^2-2*3^2=3^2-2*1^2=7 but 5+3 sqrt(2)=(3+sqrt(2))(9/7+(4/7)sqrt(2)); (9/7,4/7) solves x^2-2y^2=1 nonintegrally.

### Example 3.1
[p. 4]
- If a^2-db^2=1 and x^2-dy^2=n, then x'+y' sqrt(d)=(a+b sqrt(d))(x+y sqrt(d)) has x'^2-dy'^2=n <= multiplicativity of the product with conjugate.
- (6,1) solves x^2-7y^2=29, (8,3) solves x^2-7y^2=1; (6+sqrt(7))(8+3 sqrt(7))=69+26 sqrt(7), so (69,26) also solves the first equation.

### Example 3.2
[p. 4] All integral solutions of x^2-6y^2=3 are x+y sqrt(6)=±(3+sqrt(6))(5+2 sqrt(6))^k, k in Z, where 5^2-6*2^2=1 (Example 4.1); thus all are Pell multiples of 3+sqrt(6).

### Theorem 3.3
[p. 4]
- Define L as above; its coordinates add under multiplication, so L(αβ)=L(α)+L(β) for nonzero α,β in Z[sqrt(d)]; L(α^k)=kL(α) for k in Z. [note: the source states this for k in Z even for nonunits, outside the stated domain of L for negative k.]
[p. 5]
- (a+b sqrt(d))(a-b sqrt(d))=a^2-db^2=±1; |a-b sqrt(d)|=1/u>0. L(u)=log(log u,log(1/u))=(log u,-log u)=(log u)(1,-1). [note: the source has an extra outer log in this display; u has norm 1 by the theorem hypothesis.]
- u>1 => log u>0; (1,1) and L(u) form a basis of R^2.
(3.2) L(x+y sqrt(d))=c_1(1,1)+c_2 L(u), c_1,c_2 in R.
- The coordinates equal (c_1+c_2 log u,c_1-c_2 log u). Their sum is log|(x+y sqrt(d))(x-y sqrt(d))|=log|n|, so c_1=(log|n|)/2.
(3.3) L(x+y sqrt(d))=((log|n|)/2)(1,1)+c_2 L(u).
- Choose k in Z minimizing |c_2-k|, set δ=c_2-k; |δ|<=1/2. Substitute c_2=k+δ and use kL(u)=L(u^k).
(3.4) L((x+y sqrt(d))u^(-k))=L(x+y sqrt(d))-kL(u)=((log|n|)/2)(1,1)+δL(u).
- Set x'+y' sqrt(d)=(x+y sqrt(d))u^(-k); integer coefficients <= u and u^(-1) integral. x+y sqrt(d)=(x'+y' sqrt(d))u^k, x'^2-dy'^2=n <= norm 1 of u.
(3.5) (log|x'+y' sqrt(d)|,log|x'-y' sqrt(d)|)=((log|n|)/2+δ log u,(log|n|)/2-δ log u).
[p. 6]
- One of ±δ is >=0 and the other <=0; respective coordinates in (3.5) <=(log|n|+log u)/2=log sqrt(|n|u) and <=(log|n|)/2=log sqrt(|n|). Hence one conjugate's absolute value <=sqrt(|n|u), the other <=sqrt(|n|).
(3.6) |x'|=|(x'+y' sqrt(d))+(x'-y' sqrt(d))|/2, |y'|=|(x'+y' sqrt(d))-(x'-y' sqrt(d))|/(2 sqrt(d)).
- Put s=max(|x'+y' sqrt(d)|,|x'-y' sqrt(d)|). Their product is |n|, so their values are s, |n|/s in some order; sqrt(|n|)<=s<=sqrt(|n|u).
- Triangle inequality in (3.6): |x'|<=(s+|n|/s)/2, |y'|<=(s+|n|/s)/(2 sqrt(d)).
- t+|n|/t increases for t>=sqrt(|n|) <= calculus; evaluate at t=sqrt(|n|u) to give s+|n|/s<=sqrt(|n|)(sqrt(u)+1/sqrt(u)), proving (3.1).
- For n>0 conjugates have the same sign, so (3.6) gives |y'|=|s-n/s|/(2 sqrt(d)). Since sqrt(n)<=s<=sqrt(nu), sqrt(n/u)<=n/s<=sqrt(n); both lie in [sqrt(n/u),sqrt(nu)].
- |y'|<= (sqrt(nu)-sqrt(n/u))/(2 sqrt(d))=sqrt(n)(sqrt(u)-1/sqrt(u))/(2 sqrt(d))<sqrt(nu)/(2 sqrt(d)).
- For n>0 the two positive-n bounds themselves satisfy x'^2-dy'^2=n for any positive u; they need not be integers (Examples 4.1, 4.4 and Appendix A give cases where they are).

### Remark 3.4
[p. 6] Earlier bounds [1, p. 244] are |x'|<=(|n|+u)/2 and |y'|<=(|n|+u)/(2 sqrt(d)); their derivation gives sharper |x'|<=sqrt(|n|u), |y'|<=sqrt(|n|u/d) by AM-GM. The bounds in (3.1) cut these by essentially a factor of 2. Yosei Lii also obtains a near-factor-2 improvement without calculus:
[p. 7]
- |x'+y' sqrt(d)|+|x'-y' sqrt(d)|<=sqrt(|n|u)+sqrt(|n|)=sqrt(|n|)(sqrt(u)+1) <= bounds before (3.6).
(3.7) |x'|=|(x'+y' sqrt(d))+(x'-y' sqrt(d))|/2<=(|x'+y' sqrt(d)|+|x'-y' sqrt(d)|)/2<=sqrt(|n|)(sqrt(u)+1)/2.
(3.8) |y'|=|(x'+y' sqrt(d))-(x'-y' sqrt(d))|/(2 sqrt(d))<=(|x'+y' sqrt(d)|+|x'-y' sqrt(d)|)/(2 sqrt(d))<=sqrt(|n|)(sqrt(u)+1)/(2 sqrt(d)).
- (3.7),(3.8) weaker than (3.1) since 0<1/sqrt(u)<1; practically negligible difference. Chebyshev [2, pp. 260,262] found the bounds in Theorem 3.3; [5, Theorem 4.5] generalizes the |y'| bound in (3.1).
- For n=1, (3.1) need not yield a solution other than (1,0); the theorem already requires a nontrivial Pell solution. More generally, if n is a perfect square, y'=0 is possible. If n is not a perfect square, y'!=0. In particular use n=-1 to test the negative Pell equation once a positive Pell solution is known.

### Corollary 3.5
[p. 7]
- Assume a solution exists.
- Proof 1: every solution is a Pell multiple of one with |x|<=sqrt(|n|)(sqrt(u)+1/sqrt(u))/2 and |y|<=sqrt(|n|)(sqrt(u)+1/sqrt(u))/(2 sqrt(d)) <= Theorem 3.3. Only finitely many choices.
- Proof 2: equal norms M with x_1≡x_2 (mod |M|), y_1≡y_2 (mod |M|) imply x_2+y_2 sqrt(d)=(x_1+y_1 sqrt(d))(x+y sqrt(d)) with x^2-dy^2=1 <= proof of Theorem 2.3 and symmetry. Set M=n; same residue pairs give Pell multiples. At most n^2 solutions up to Pell multiples, as there are n^2 residue pairs mod |n|.
- Proof 2 is ineffective (no bounded search region, cannot establish nonexistence); proof 1 is effective.

### Remark 3.6
[p. 7] For the negative Pell equation x^2-dy^2=-1 with squarefree d, an integral solution requires no prime factor of d congruent to 3 mod 4. Among squarefree d>0 with no such factor, the proportion for which it has an integral solution is 1-prod_(odd j>=1)(1-1/2^j) (≈58%) <= Koymans and Pagano [6].

### Example 4.1
[p. 8]
- x^2-6y^2=3; u=5+2 sqrt(6), (a,b)=(5,2). |y'|<=sqrt(3)(sqrt(u)-1/sqrt(u))/(2 sqrt(6))=1 <= Theorem 3.3.
- y' in {-1,0,1} => (x',y')=(±3,±1). The bound is optimal.
- All solutions: x+y sqrt(6)=(±3+sqrt(6))u^k or (±3-sqrt(6))u^k, k in Z.
- 3-sqrt(6)=(3+sqrt(6))u^(-1); -3+sqrt(6)=(-3-sqrt(6))u^(-1). Thus all without repetitions are ±(3+sqrt(6))(5+2 sqrt(6))^k.
- k=0,1,2 give 3+sqrt(6),27+11 sqrt(6),267+109 sqrt(6): first three positive pairs (3,1),(27,11),(267,109).

### Example 4.2
[p. 8]
- x^2-7y^2=57; u=8+3 sqrt(7), (a,b)=(8,3). |y'|<=sqrt(57)(sqrt(u)-1/sqrt(u))/(2 sqrt(7))≈5.33 <= Theorem 3.3.
- Reduced pairs (±8,±1),(±13,±4).
(4.1) x+y sqrt(7)=±(8±sqrt(7))u^k or ±(13±4 sqrt(7))u^k, k in Z.
- No repetitions: no distinct pair among 13±4 sqrt(7),8±sqrt(7) has ratio a power of u (indeed no ratio of form m+n sqrt(7), m,n in Z).
- 20+7 sqrt(7)=(13-4 sqrt(7))u.

### Example 4.3
[p. 8]
- x^2-19y^2=36; u=170+39 sqrt(19), (a,b)=(170,39) with least positive b. |y'|<=sqrt(36)(sqrt(u)-1/sqrt(u))/(2 sqrt(19))≈12.65.
- Reduced pairs (±6,0),(±44,±10); all solutions x+y sqrt(19)=±6u^k or ±(44±10 sqrt(19))u^k, k in Z.
- No repetitions since no pair among 6,-6,44+10 sqrt(19),44-10 sqrt(19) has ratio a power of u.
- (70,16) appears as 70+16 sqrt(7)=(44-10 sqrt(19))u. [note: the source prints sqrt(7) on the left in this equation for d=19.]

### Example 4.4
[p. 9]
- x^2-103y^2=2; u=227528+22419 sqrt(103), (a,b)=(227528,22419) with least positive b.
- |y'|<=sqrt(2)(sqrt(u)-1/sqrt(u))/(2 sqrt(103))=47; only nonnegative y' in range with x' integral is 47, with x'=±477. Bound is optimal.
- All solutions x+y sqrt(103)=±(477±47 sqrt(103))u^k, k in Z; 477-47 sqrt(103)=(477+47 sqrt(103))/u, so nonrepeating list is ±(477+47 sqrt(103))u^k.
- Footnote 2: if x^2-dy^2=±2, (x+y sqrt(d))/(x-y sqrt(d)) is a unit in Z[sqrt(d)].

### Example 4.5
[p. 9]
- x^2-37y^2=11; u=73+12 sqrt(37), (a,b)=(73,12). |y'|<=sqrt(11)(sqrt(u)-1/sqrt(u))/(2 sqrt(37))≈3.27.
- No y' in range yields integral x' => no integral solution.

### Example 4.6
[p. 9]
- x^2-194y^2=-1; u=195+14 sqrt(194), (a,b)=(195,14). n=-1<0; |y'|<=sqrt(1)(sqrt(u)+1)/(2 sqrt(194))≈0.71<1 (source attributes to (3.1); this is the looser (3.8) bound).
- y'=0 gives no integral x' for x'^2-194y'^2=-1. Source concludes x^2-34y^2=-1 has no integral solution. [note: source prints 34 in the conclusion, not 194 as in the example's hypothesis.]

### Example 4.7
[p. 9]
- x^2-733y^2=383; u=195307849+7213860 sqrt(733), least positive solution (a,b)=(195307849,7213860).
- sqrt(383)(sqrt(u)-1/sqrt(u))/(2 sqrt(733))≈7143.19. Search y'=0,...,7143; 733y'^2+383 is never a perfect square, so no integral solution.

### Example 4.8
[p. 10]
- x^2-37y^2=2 has no integral solution: mod 4 gives x^2-y^2≡2 (mod 4), impossible as squares mod 4 are 0,1.
- Congruences cannot always disprove integral solvability: x^2-37y^2=11 and x^2-194y^2=-1 have no integral solution (Examples 4.5,4.6), but rational solutions are respectively (9/2,1/2),(32/3,5/3) and (13/5,1/5),(5/13,1/13). These show both congruences are solvable for every modulus m>=2.
- Exercise: using Example 4.5, disprove integral solvability of x^2-37y^2=n for n=3,5,6,7,8,10. For n=5,6,8,10 one can alternatively disprove x^2-37y^2≡n (mod 4) or x^2≡n (mod 37); for n=3,7 (as for n=11) there are solutions mod every m>=2.

### Theorem 5.1
[p. 10]
- Continued-fraction criterion [9, p. 204]: for real α and integers x,y with y!=0, |x/y-α|<1/(2y^2) implies x/y=p/q for some convergent p/q to α. x=p, y=q only assured when gcd(x,y)=1 and y>0 (coprimality not assured unless n is squarefree).
- x,y>0, x^2-dy^2=n and |n|<sqrt(d):
  |x/y-sqrt(d)|=|n|/(y^2(x/y+sqrt(d)))<sqrt(d)/(y^2(x/y+sqrt(d)))=1/(y^2(x/(y sqrt(d))+1)).
- Case n>0: x^2>dy^2 => x>y sqrt(d), so x/(y sqrt(d))>1 and the bound is <1/(2y^2); criterion gives convergence.
- Case n<0: x<y sqrt(d); instead
  |y/x-1/sqrt(d)|=|n|/(sqrt(d)x(y sqrt(d)+x))=|n|/(dx^2(y/x+1/sqrt(d)))<1/(x^2(sqrt(d)y/x+1))<1/(2x^2), since sqrt(d)y/x>1.
- Thus y/x is a convergent to 1/sqrt(d). If sqrt(d)=[a_1,a_2,a_3,...], a_1>=1, then 1/sqrt(d)=[0,a_1,a_2,...]. Footnote 4: for a_1<0 the reciprocal rule is more complicated (linked note); not needed here.
[p. 11]
- The convergents of sqrt(d) are reciprocals of those of 1/sqrt(d) after its initial 0, so x/y is a convergent.

### Corollary 5.2
[p. 11]
- n=±1 => |n|<sqrt(d); apply Theorem 5.1.
- gcd(x,y)=1, y>0 => x=p,y=q for a convergent p/q.
- Lagrange proved periodicity of the continued fraction of sqrt(d) and located positive Pell solutions among its convergents.

### Example 5.3
[p. 11]
- sqrt(6)=[2, overline(2,4)]. Successive convergents and values of x^2-6y^2 appear in Computations. Every other convergent gives a solution of norm 1.
- The values x^2-dy^2 at the convergents to sqrt(d) are periodic; all distinct values occur before the last term of the second period. Together with Theorem 5.1 this determines which n with 0<|n|<sqrt(d) are solvable. [note: the source states this conclusion without discussing nonprimitive solutions of non-squarefree n, though Theorem 5.1 concerns ratios.]

### Example 5.4
[p. 11]
- sqrt(13)=[3, overline(1,1,1,1,6)]. Compute norms at convergents up to just before the second 6 (Computations).
- sqrt(13)≈3.6; only n with 0<|n|<sqrt(13) solvable in Z are ±1,±3 (±4 occur but |±4|>sqrt(13)).
- If |n|>sqrt(d), solvability of x^2-dy^2=n can be connected to solvability for some nonzero n' with |n'|<|n|. Iterate to reach |n|<sqrt(d), then use continued fractions. Reduction goes back to [8, pp. 422-426]; see [3, pp. 454-457], [9, pp. 210-213]. Examples follow.

### Example 5.5
[p. 11]
- x^2-6y^2=3; 3>sqrt(6). Mod 3, x^2≡0 => x≡0 (mod 3), write x=3z, z in Z.
- x^2-6y^2=3 <=> 9z^2-6y^2=3 <=> 3z^2-2y^2=1 <=> -2y^2+(3z^2-1)=0.
[p. 12]
- Discriminant in y: 0^2-4*(-2)*(3z^2-1)=4(6z^2-2) is square => 6z^2-2=t^2, t in Z; t^2-6z^2=-2 and t even.
- Conversely t^2-6z^2=-2 gives x=3z, y=±sqrt(4t^2)/(2*(-2))=±t/2 integral and solving x^2-6y^2=3.
- |−2|<sqrt(6), so for t,z in Z+, t/z is a convergent of sqrt(6) <= Theorem 5.1. Example 5.3: first three positive solutions (t,z)=(2,1),(22,9),(218,89), giving (x,y)=(3z,t/2)=(3,1),(27,11),(267,109).

### Example 5.6
[p. 12]
- x^2-37y^2=11; 11>sqrt(37). Mod 11, x^2≡37y^2≡(2y)^2 => x≡±2y (mod 11); write x=±2y+11z, z in Z.
- x^2-37y^2=11 <=> (±2y+11z)^2-37y^2=11 <=> -33y^2±44yz+(121z^2-11)=0 <=> -3y^2±4yz+(11z^2-1)=0.
- Discriminant (4z)^2-4*(-3)*(11z^2-1)=4(37z^2-3) square => 37z^2-3=t^2, t in Z, i.e. t^2-37z^2=-3.
- Conversely, if t^2-37z^2=-3 and integral y satisfies -3y^2±4yz+(11z^2-1)=0, then (±2y+11z,y) solves original equation.
- |−3|<sqrt(37) => for t,z in Z+, t/z is a convergent of sqrt(37)=[6,12,12,12,...]. Test p/q in first two periods: only norms p^2-37q^2=±1. Since -3 is not a value, t^2-37z^2=-3 has no integral solution and neither does x^2-37y^2=11 (cf. Example 4.5).
- Exercise: use this method to show x^2-37y^2=7 has no integral solution by relating it to t^2-37z^2=-4.

### Theorem A.1
[p. 12]
- In Examples 4.1 and 4.4 both positive-n bounds are attained at the first positive solution: u=5+2 sqrt(6), n=3 gives bounds (3,1); u=227528+22419 sqrt(103), n=2 gives (477,47).
- Third case: x^2-23y^2=2, least unit >1 in Z[sqrt(23)] is u=24+5 sqrt(23) of norm 1. Bounds sqrt(2)(sqrt(u)+1/sqrt(u))/2=5 and sqrt(2)(sqrt(u)-1/sqrt(u))/(2 sqrt(23))=1; only positive solution in range (5,1), instance m=5.
[p. 13]
- For m>=2, x^2-(m^2-2)y^2=2 has no integral solution for y=0 and has x=m when y=1 and x>0.
- The smallest positive solution of a^2-(m^2-2)b^2=1 is (m^2-1,m): if m=2, the fundamental unit of Z[sqrt(2)] is 1+sqrt(2), norm -1, with square 3+2 sqrt(2); for m>=3 the fundamental unit of Z[sqrt(m^2-2)] is m^2-1+m sqrt(m^2-2), norm 1. [note: the fundamental-unit facts are asserted in the source without proof.]
- Choose u=m^2-1+m sqrt(m^2-2).
- (m,1) solves original equation; y'>1 forces x'^2>=4(m^2-2)+2>m^2, so x'>m for x'>0. With y'=0 impossible, the stated bounds are optimal if their values are m,1.
- Required equalities: sqrt(2)(sqrt(u)+1/sqrt(u))/2=m, sqrt(2)(sqrt(u)-1/sqrt(u))/(2 sqrt(m^2-2))=1.
- As u>1, square both sides: (u+2+1/u)/2=m^2 and (u-2+1/u)/(2(m^2-2))=1.
- Both equivalent to u^2-2(m^2-1)u+1=0, true by quadratic formula.

### Theorem A.2
[p. 13]
- Direct substitution: (2m^2+1,m) solves x^2-(4m^2+2)y^2=2m^2+1. m=1 is Example 4.1.
- Put M=2m. For M>=1 the fundamental unit of Z[sqrt(M^2+2)] is M^2+1+M sqrt(M^2+2), norm 1; smallest positive solution of a^2-(M^2+2)b^2=1 is (M^2+1,M). [note: the fundamental-unit fact is asserted without proof; the stated range includes M=1.]
- Choose u=4m^2+1+2m sqrt(4m^2+2).
- Required bounds: sqrt(2m^2+1)(sqrt(u)+1/sqrt(u))/2=2m^2+1; sqrt(2m^2+1)(sqrt(u)-1/sqrt(u))/(2 sqrt(4m^2+2))=m.
- Since u>1, square both sides: u+2+1/u=4(2m^2+1), u-2+1/u=8m^2.
[p. 14]
- Both equivalent to u^2-(8m^2+2)u+1=0, true by quadratic formula.

## Computations

[p. 2] Example 2.2: fractional-part search for k=0,...,10 and 0,...,20, as detailed in its proof.

[p. 8] Examples 4.1-4.7: search nonnegative y' up to the integral part of the bound, test whether dy'^2+n is an integer square; restore signs and multiply by powers of u. No timings stated. The bound comparisons below are from p. 9; the first numeric column is the sharper positive-n bound of Theorem 3.3, the second is the looser (3.8) bound.

| Example | d | n | u | positive-n bound | (3.8) bound | reduced nonnegative pairs (x',y') |
|---|---:|---:|---|---:|---:|---|
| 4.1 | 6 | 3 | 5+2 sqrt(6) | 1 | 1.46 | (3,1) |
| 4.2 | 7 | 57 | 8+3 sqrt(7) | 5.33 | 7.12 | (8,1),(13,4) |
| 4.3 | 19 | 36 | 170+39 sqrt(19) | 12.65 | 13.37 | (6,0),(44,10) |
| 4.4 | 103 | 2 | 227528+22419 sqrt(103) | 47 | 47.06 | (477,47) |
| 4.5 | 37 | 11 | 73+12 sqrt(37) | 3.27 | 3.56 | none |
| 4.7 | 733 | 383 | 195307849+7213860 sqrt(733) | 7143.19 | 7143.55 | none |

[p. 9] Example 4.6: d=194,n=-1,u=195+14 sqrt(194); bound ≈0.71, check y'=0 only, no solutions. Example 4.7 explicitly uses a computer to test y'=0,...,7143. The site https://www.alpertron.com.ar/QUAD.HTM gives solutions as a recursive sequence (x_n,y_n) or reports nonexistence.

[p. 11] Example 5.3: sqrt(6) continued fraction; initial numerator entries 0,1 and denominator entries 1,0, followed by:

| partial quotient | x | y | x^2-6y^2 |
|---:|---:|---:|---:|
| 2 | 2 | 1 | -2 |
| 2 | 5 | 2 | 1 |
| 4 | 22 | 9 | -2 |
| 2 | 49 | 20 | 1 |
| 4 | 218 | 89 | -2 |
| 2 | 485 | 198 | 1 |
| 4 | 2158 | 881 | -2 |
| 2 | 4801 | 1960 | 1 |
| 4 | 21362 | 8721 | -2 |
| 2 | 47525 | 19402 | 1 |
| 4 | 211462 | 86329 | -2 |

[p. 11] Example 5.4: sqrt(13); initial numerator entries 0,1 and denominator entries 1,0. Through the entry before the second 6:

| partial quotient | x | y | x^2-13y^2 |
|---:|---:|---:|---:|
| 3 | 3 | 1 | -4 |
| 1 | 4 | 1 | 3 |
| 1 | 7 | 2 | -3 |
| 1 | 11 | 3 | 4 |
| 1 | 18 | 5 | -1 |
| 6 | 119 | 33 | 4 |
| 1 | 137 | 38 | -3 |
| 1 | 256 | 71 | 3 |
| 1 | 393 | 109 | -4 |
| 1 | 649 | 180 | 1 |

[p. 12] Example 5.6: test convergents of sqrt(37) in first two periods, only ±1 attained.

[p. 13] Theorem A.2: for 1<=m<=100, check for positive integer solutions of x^2-(4m^2+2)y^2=2m^2+1 with y<=m-1. None except m=11: (27,1); m=12: (51,2); m=70: (297,2),(1683,12). Method details and time not stated.

[p. 14] Attempt to extend Example 4.4: write 103=m^2+3 at m=10, (477,47)=(4m^2+7m+7,4m+7). Identity:
(A.a) (4m^2+7m+7)^2-(m^2+3)(4m+7)^2=8m^2-70m-98.
- n=8m^2-70m-98>0 if m>=10 (larger root of 8t^2-70t-98 is 9.97...).
- m=10: d=103,n=2, bounds (477,47) equal first positive solution.
- m=11: d=124,n=100, fundamental unit of Z[sqrt(124)] is 4620799+414960 sqrt(124), norm 1. Theorem 3.3 bounds (15200,1365); smaller positive solutions (134,12),(568,51); latter is (4m^2+7m+7,4m+7). Also (10,0).
- m=12: d=147,n=214, fundamental unit of Z[sqrt(147)]=Z[7 sqrt(3)] is 97+8 sqrt(147), norm 1. Bounds |x'|<=102.401..., |y'|<=8.359...; only positive pair in range (19,1); (667,55)=(4m^2+7m+7,4m+7) lies outside.
- This proposed family appears to fail to make the bounds optimal.

## Remarks

[p. 3] The proof of Lagrange's theorem here is nonconstructive, unlike the method of Section 5; the key is a bound independent of x,y, not the particular value 1+2 sqrt(d).

[p. 6-7] Chebyshev's bounds, the calculus-free near-equivalent bounds, ineffectiveness of the congruence-class proof of Corollary 3.5, and negative Pell density are recorded at Remarks 3.4, 3.6 and Corollary 3.5 above.

[p. 13] Theorem A.1 proves optimality of the positive-n bounds for infinitely many d. Theorem A.2 attains the bounds at a solution, not necessarily the smallest; the author asks for a proof that infinitely many m have no positive solution with y<=m-1.

[p. 14] Open question: is there an infinite family including x^2-103y^2=2 for which the bounds in Theorem 3.3 are infinitely often the first positive solution? The trial d=m^2+3, n=8m^2-70m-98 fails to give the desired pattern, as above.

## Cites

[p. 3] [7] Lagrange 1867, pp. 669-731: original continued-fraction proof of Pell solvability.

[p. 6-7] [1] Adams & Goldstein 1976, p. 244: earlier bounds for reduced solutions; their derivation gives sharper AM-GM bounds. [2] Chebyshev 1851, pp. 260,262: bounds of Theorem 3.3. [5] Flath 1989, Theorem 4.5: generalization of the y' bound. [6] Koymans & Pagano, arXiv:2201.13424 (2022): negative Pell density.

[p. 10] [4] Euler 1822, Art. 38: attribution of continued-fraction connection to Lagrange. [9] Shockley 1967, p. 204: argument for Theorem 5.1.

[p. 11] [8] Lagrange 1868, pp. 422-426: reducing generalized Pell equations to smaller absolute norm. [3] Chrystal 1889, pp. 454-457 and [9] Shockley 1967, pp. 210-213: later references for reduction.
