L016 | pp 1-26 of 26 | done

# Power savings for counting solutions to polynomial-factorial equations

## Results

[p. 1] Brocard–Ramanujan problem:
(1) n! + 1 = x^2.

(2) n! = P(x), P in Z[x], deg P >= 2.

[p. 2] **Theorem 1.1. (Power saving for number of solutions)** Let P in Z[x] have degree r >= 2, and let s in Z \ {0} be fixed. There exists a positive constant C=C(P,s), depending only on P and s, such that for all positive integers N,

#{N <= n < 2N : s*n! = P(x) for some x in Z} <= C N^(33/34).

In particular, (1) has << N^(33/34) solutions with n <= N.

**Remark 1.2.** In proving Theorem 1.1 assume N sufficiently large depending on P,s; bounded N follows by adjusting C.

**Remark 1.3.** In Theorem 1.1 we may suppose s,x and leading coefficient of P positive. Replace x by -x to take x nonnegative, adjusting C and possibly changing leading coefficient's sign (odd degree). Opposite signs of s and leading coefficient give at most finitely many solutions to sn!=P(x). For matching signs multiply through by -1 if necessary.

**Remark 1.4.** 33/34=0.97058... approximates the best exponent from the method, 12sqrt(2)-16+ε=0.97056... for any small fixed ε>0, N sufficiently large in terms of ε (Proposition 3.2).

[p. 2] Illustrative proof sketch: group solutions in triples; long gaps >M have an elementary count, short gaps yield simultaneous approximation
(3) |prod_(j=1..J_k)(1-j/n_i)^(-1/r)-p_k/x_i| << x_i^(-2+ε), k=1,2,
with 1<=J_1<J_2<=M, p_k in Z. Here ω_k(1/n_i) denotes product, x_i has size approximately (N!)^(1/r). Schmidt's subspace theorem [7, Ch. 7] gives finitely many denominators q with |ω_k(1/n_i)-r_k/q|<=q^(-3/2-ε), k=1,2 (ineffective).
[p. 3] Use effective Padé approximants instead: R(x)=P_0(x)+P_1(x)ω_1(x)+P_2(x)ω_2(x), deg P_i<=D, small height, vanishing order >=(3-ε_0)D for ε_0 in (0,1). Siegel's lemma trades height against vanishing order. Derivative families P_i^[k] and P_i^<k> have equivalent rank at α=1/n; control height using latter. Rank 3 for rows 0..K, columns 0..2 follows from independence of 1,ω_1,ω_2 over C(x) and their differential equations. K is controlled by multiplicity at α of determinant Δ; many solutions force low multiplicity for some solution, otherwise count already small. [note: (3) is illustrative, not the exact formulation in Lemma 3.3.]

## Notation

[p. 4] N sufficiently large throughout. f<<g, g>>f, f=O(g) mean |f|<=Cg for g nonnegative, C>0; subscripts indicate dependence. o(1)->0 as N->inf. N (blackboard bold) is positive integers, Z,Q,C usual rings/fields; R[x] polynomials, R(x) rational functions. For rational functions A,B and differentiable f:
- (A d/dx+B)^0 f=f(x); (A d/dx+B)^(j+1) f=A(x)(d/dx)((A d/dx+B)^j f)+B(x)((A d/dx+B)^j f).
- ord_(x=α) f is largest nonnegative integer n with finite limit f(x)(x-α)^(-n) as x->α, for f holomorphic and not identically zero near α.
- For p prime, a,b,r in Z, ab!=0, p∤ab, v_p(p^r a/b)=r.
- floor(y)=greatest integer <=y; 1_S=1 if S true, else 0; deg(P)=degree of nonzero polynomial P.
- ε_0 fixed in [1/100,99/100]; M denotes paper's calligraphic M, O its calligraphic O (not big-O), 𝒩 its calligraphic N (short-interval start). β_1,β_2 positive multiples of r. ω_i as (6), A_i as (12), T as (13); ω_i'=A_iω_i, TA_i in Z[x]. [note: section 2 refers to Lemma 3.2 for β_i, but numbered statement 3.2 is a proposition.]

## Proofs

### 3. Reduction to Proposition 3.4

[p. 5] **Proposition 3.1. (Power saving for depressed polynomials)** Let P in Z[x] have degree r>=2 and coefficient of x^(r-1) zero; let s in Z \ {0} be fixed. For large N,
#{N<=n<2N : s*n!=P(x) for some x in N} <<_(P,s) N^(33/34).

Proof of Theorem 1.1 from Proposition 3.1 ([4, Lemma 1]):
- P(x)=sum_(i=0..r)a_i x^i, a_i in Z, a_r!=0; reduce to positive x,s,a_r by Remarks 1.2–1.3.
- Q(x)=P(x-a_(r-1)/(ra_r)) in Q[x] has degree r and zero x^(r-1) coefficient; its coefficients b_i have denominators dividing (ra_r)^r, b_(r-1)=0 <= expansion.
- sn!=P(x)=Q(x+a_(r-1)/(ra_r))=sum_(i=0..r)b_i((ra_r x+a_(r-1))/(ra_r))^i.
- t=(ra_r)^(2r), R(y)=sum_(i=0..r)b_i(ra_r)^r(ra_r)^(r-i)y^i in Z[y]; stn!=tQ(x+a_(r-1)/(ra_r))=R(ra_r x+a_(r-1)).
- R depends only on P, coefficient of y^(r-1) zero. For large x, y=ra_r x+a_(r-1)>0; #{N<=n<2N: sn!=P(x), x in N} <= #{N<=n<2N: stn!=R(y), y in N} <= Proposition 3.1 for R,st.

(4) M:=floor(N^θ), 1/1000<=θ<=1/20.

[p. 6] **Proposition 3.2. (Few solutions with small difference)** Let P in Z[x] have degree r>=2 and coefficient of x^(r-1) zero; s in Z \ {0} fixed. Let ε>0 be sufficiently small, N sufficiently large in terms of P,s,ε, M as in (4), θ<=17-12sqrt(2)-ε. Let β_1,β_2 be positive integer multiples of r with r<=β_1<β_2<=M. Let 𝒩 in [N,2N) be an integer. Then

$$
\sum_{\substack{\mathcal N\le n<\mathcal N+\lfloor N/\log N\rfloor\cr N\le n<2N\cr sn!=P(x)\cr s(n-\beta_i)!=P(x_i),\ i=1,2}}1\ \le\ \frac{N}{M^3\log N}.
$$

(3.a) Denote the sum in Proposition 3.2 by S(𝒩,β_1,β_2); denote same sum over all N<=n<2N (without short-interval constraint) by S(β_1,β_2).

Proof of Proposition 3.1 from Proposition 3.2:
- List all solutions N<=n_1<...<n_R<2N. Assume R>10r (else trivial); remove <=2r to make R divisible by 2r+1 and split into disjoint (2r+1)-tuples (n_i,...,n_(i+2r)).
- Tuples with n_(i+2r)-n_i>M have <=N/M intervals and <=(2r+1)N/M solutions <= disjoint intervals within [N,2N).
- For span <=M, at least three members n''<n'<n in one class mod r <= pigeonhole. Set β_1=n-n', β_2=n-n'': 2<=r<=β_1<β_2<=M, r|β_i. <=M^2 choices.
- R<=2r+(2r+1)N/M+(2r+1)M^2 max_(r<=β_1<β_2<=M, r|β_i) S(β_1,β_2).
- Cover [N,2N) by <=log N+1 short intervals [𝒩,𝒩+floor(N/log N)).
(5) 𝒩!<=n!<=(𝒩!)^(1+o(1)) for n in [𝒩,𝒩+floor(N/log N)] <= Stirling.
[p. 7]
- R<<_P N/M+M^2(log N) max_(r<=β_1<β_2<=M,r|β_i) max_(N<=𝒩<2N) S(𝒩,β_1,β_2).
- S<=N/(M^3 log N) <= Proposition 3.2; R<<_P N/M. Take θ=17-12sqrt(2)-10^(-10), yielding Proposition 3.1.

[p. 7] **Lemma 3.3. (Solutions imply simultaneous rational approximation)** Let P in Z[x] have degree r>=2 and coefficient of x^(r-1) zero. Let M be as in (4); β_1,β_2 positive integer multiples of r with r<=β_1<β_2<=M. Assume sn!=P(x), s(n-β_1)!=P(x_1), s(n-β_2)!=P(x_2) with n in [N,2N) and positive integers x,x_1,x_2. Then for i=1,2 there exists p_i in Z with
|prod_(j=1..β_i-1)(1-j/n)^(-1/r)-p_i/x| <<_P 1/x^(2-o(1)).

Proof ([4, p. 191]):
- For i=1,2, |((n-β_i)!/n!)x^r-x_i^r|=|P(x_i)x^r-P(x)x_i^r|/P(x)<<_P x^(r-2) <= leading terms cancel and x^(r-1) coefficient zero.
- Set ζ=e^(2πi/r); this absolute value equals prod_(j=0..r-1)|ζ^j((n-β_i)!/n!)^(1/r)x-x_i|.
- Claim each factor with 1<=j<=r-1 is >x^(1-o_P(1)). For r odd, or r even and j!=r/2, |Im ζ^j|>>_r 1. For r even and j=r/2, ζ^j=-1; factor = ((n-β_i)!/n!)^(1/r)x+x_i > ((n-β_i)!/n!)^(1/r)x.
[p. 8]
- It suffices that n!/(n-β_i)!<x^(o_P(1)): x≍_(P,s)(n!)^(1/r)>>(N/e)^(N/r), whereas n!/(n-β_i)!=prod_(j=0..β_i-1)(n-j)<(2N)^M<=x^(o_P(1)) by (4).
- |((n-β_i)!/n!)^(1/r)x-x_i|<<_P 1/x^(1-o(1)), o(1) depending on P <= product bound and r-1 large factors.
- ((n-β_i)!/n!)^(1/r)=n^(-β_i/r) prod_(j=1..β_i-1)(1-j/n)^(-1/r); n^(β_i/r) integer and <=x^(o(1)).
- Multiply by n^(β_i/r), divide by x: |prod_(j=1..β_i-1)(1-j/n)^(-1/r)-n^(β_i/r)x_i/x|<<1/x^(2-o(1)). Take p_i=n^(β_i/r)x_i.

(6) ω_0(x):=1; ω_i(x):=prod_(j=1..β_i-1)(1-jx)^(-1/r), i=1,2, 2<=r<=β_1<β_2<=M, r|β_i.

[p. 8] **Proposition 3.4. (Existence of approximating rationals)** Let P in Z[x] have degree r>=2, coefficient of x^(r-1) zero, s in Z/{0} fixed. Let 1/100<=ε_0<=99/100 be constant; M as in (4), θ<=ε_0(1-ε_0)/((3-ε_0)(4-ε_0))-ε with ε>0 sufficiently small. N sufficiently large in terms of P,s,ε. Let ω_i and β_i as in (6), integer 𝒩 in [N,2N). Define
- c:=(2r𝒩)^(M^5), C:=2𝒩;
- u:=(4r𝒩)^(M^4)10^(M/ε_0), U:=(4r^4 M)^((2-ε_0)(3-ε_0)/ε_0);
- w:=(2r𝒩)^(2M^4)4^(M/ε_0), W:=𝒩^(3-ε_0)/(16r^4 M)^(2(3-ε_0)/ε_0);
- D:=1+floor(log(b c w ((𝒩+floor(N/log N))!)^(1/r))/log(W/C)), where b=b(P,s)>0 sufficiently large.

[p. 9] Assume S(𝒩,β_1,β_2)>N/(M^3(log N)), with S as (3.a). Then there exists n_0 in [𝒩,𝒩+floor(N/log N)) ∩ [N,2N) with sn_0!=P(x), s(n_0-β_i)!=P(x_i), and rational numbers p_(i,j), 0<=i,j<=2, such that:
1. det((p_(i,j))_(0<=i,j<=2))!=0.
2. There exists positive integer Z<=c C^D with Z p_(i,j) in Z for 0<=i,j<=2.
3. |p_(i,j)|<=u U^D.
4. For each 0<=j<=2, |sum_(i=0..2)p_(i,j)ω_i(1/n_0)|<=w W^(-D).

**Remark 3.5.** c,u,w negligible compared to main term; C,U,W of size fixed powers of N; D≍_(P,s)N. Conditions on M,ε_0 imply W/C>1 (indeed log(W/C)>>log N).

Proof of Proposition 3.2 from Proposition 3.4 ([23, Lemma 2.1]):
- Assume Proposition 3.2 false: S(𝒩,β_1,β_2)>N/(M^3(log N)). Use Proposition 3.4 with ε_0 optimized below; obtain n_0,p_(i,j).
- Choose x with sn_0!=P(x); ρ:=max_(i=1,2)|ω_i(1/n_0)-p_i/x|, p_i in Z from Lemma 3.3. ρ<<_P 1/x^(2-o(1)).
[p. 10]
- P(x)=a_r x^r+O(x^(r-2)), sn_0!=(1+o(1))a_r x^r, x≍_(P,s)(n_0!)^(1/r)=(𝒩!)^(1/r+o(1)) <= (5).
(7) ρ<<_(P,s)((𝒩!)^(1/r))^(-2+o(1)).
- Put p_0=x. For 0<=j<=2, sum_(i=0..2)p_(i,j)p_i=-x sum_(i=0..2)p_(i,j)(ω_i(1/n_0)-p_i/x)+x sum_(i=0..2)p_(i,j)ω_i(1/n_0).
- |sum_(i=0..2)p_(i,j)p_i|<=2x u U^D ρ+x w W^(-D) <= triangle inequality, ω_0=1, Proposition 3.4.
- Since (p_0,p_1,p_2) nonzero and det nonzero, some sum !=0; for that j its absolute value >=1/Z>=1/(c C^D).
(8) (W/C)^D>=2cwx.
- (8) implies 1/(c C^D)-xw/W^D>=1/(2c C^D). (8) holds by D definition: (W/C)^D>=b c w ((𝒩+floor(N/log N))!)^(1/r)>=b c w (n_0!)^(1/r)>=2cwx.
- 2x u U^D ρ>=1/(2c C^D); ρ>=1/(4cxu(CU)^D)>=(b c w ((𝒩+floor(N/log N))!)^(1/r))^(-χ)/(4cCuUx), where χ=log(CU)/log(W/C), by D definition.
[p. 11]
- c,u,w,C,U<=(𝒩!)^(o(1)) <= (4) and definitions. Thus
(9) ρ>>_(P,s)x^(-1)((𝒩+floor(N/log N))!)^(-χ/r-o(1))>>_(P,s)((𝒩!)^(1/r))^(-1-χ-o(1)) <= (5).
- (9) contradicts (7) if χ<=1-δ for some fixed δ>0 and N sufficiently large in terms of P,s,δ.
- χ=(1+θ(2-ε_0)(3-ε_0)/ε_0)/(2-ε_0-2θ(3-ε_0)/ε_0)+O_P(1/log N).
- Want fraction <1, equivalent to θ<ε_0(1-ε_0)/((3-ε_0)(4-ε_0)). For ε_0 in (0,1), RHS maximized at ε_0=2-sqrt(2)=0.5857..., where RHS=17-12sqrt(2)=0.0294... . Hence Proposition 3.2.

### 4. Binomial coefficients, and the initial Padé polynomials

[p. 11]
(10) ω_i(x)=sum_(ℓ>=0)b_(i,ℓ)x^ℓ, i=1,2.

**Lemma 4.1. (Denominators of binomial coefficients)** Let r>=2 be an integer; write (1-y)^(-1/r)=sum_(k>=0)(-1)^k binom(-1/r,k)y^k. Then denominator of binom(-1/r,k) divides r^k prod_(p|r)p^floor(k/(p-1)).

Proof ([11, Lemma 4.1, Theorem 4.3]):
- k<=1 immediate; assume k>=2. binom(-1/r,k)=((-1/r)(-1/r-1)...(-1/r-k+1))/k!=(-1)^k prod_(j=1..k-1)(jr+1)/(r^k k!).
[p. 12]
- Study v_p(prod_(j=1..k-1)(jr+1)/k!) for p<=k. For p|r, p∤jr+1 and v_p(k!)=sum_(j>=1)floor(k/p^j)<=sum_(j>=1)k/p^j=k/(p-1), hence <=floor(k/(p-1)).
- For p∤r, p<=k choose μ with kr<p^μ<=pkr, choose 1<=ℓ<p^μ with rℓ≡-1 (mod p^μ). p∤ℓ; rℓ>=p^μ-1>=kr => ℓ>=k.
- For 1<=j<=k-1, jr+1<kr<p^μ, hence v_p(jr+1)<μ and v_p(jr+1)=v_p(jr-rℓ)=v_p(j-ℓ).
- v_p(prod_(j=1..k-1)(jr+1)/k!)=v_p(prod_(j=1..k-1)(ℓ-j)/k!).
- If ℓ=k this equals v_p((k-1)!/k!)=v_p(1/k)=0 (p∤ℓ=k). If ℓ>k it equals v_p(binom(ℓ,k)/ℓ)>=0 (p∤ℓ). This gives claimed denominator.

**Lemma 4.2. (Coefficients of ω functions)** Let β,r>=2 be integers, ω(x)=prod_(j=1..β-1)(1-jx)^(-1/r)=sum_(ℓ>=0)b_ℓ x^ℓ. Then b_ℓ is rational with denominator dividing r^(2ℓ), and |b_ℓ|<=2^β(2β)^ℓ.

Proof:
- (4.a) b_ℓ=sum_(k_1+...+k_(β-1)=ℓ,k_j>=0) prod_(j=1..β-1)(-1)^(k_j) binom(-1/r,k_j) j^(k_j) <= multiply series.
[p. 13]
- Lemma 4.1: denominator of binom(-1/r,k_j) divides r^(k_j) prod_(p|r)p^floor(k_j/(p-1)) | r^(2k_j); sum k_j=ℓ => denominators divide r^(2ℓ).
- binom(-1/r,k+1)=-binom(-1/r,k)(k+1/r)/(k+1) => |binom(-1/r,k)|<=1 for every k>=0 by induction.
- |b_ℓ|<=sum_(sum k_j=ℓ,k_j>=0)prod_(j=1..β-1)j^(k_j)<=β^ℓ sum_(sum k_j=ℓ,k_j>=0)1=β^ℓ binom(ℓ+β-2,β-2)<=β^ℓ 2^(ℓ+β).

**Lemma 4.3. (Siegel's lemma)** Let sum_(j=1..N)a_(i,j)X_j=0 (i=1..M) be M>=1 homogeneous linear equations in N>M variables. Assume a_(i,j) in Z, |a_(i,j)|<=A, A>=1. There exists an integral solution, not all X_i zero, with |X_i|<=(3AN)^(M/(N-M)).

Proof:
- Φ=(a_(i,j)):Z^N->Z^M. For positive integer W, box B=[1,W]^N ∩ Z^N has W^N elements; Φ(B)⊂[-ANW,ANW]^M ∩ Z^M of size <=(2ANW+1)^M<=(3ANW)^M.
- If W^N>(3ANW)^M, distinct b,b' in B satisfy Φb=Φb'; X=b-b' nonzero, |X_i|<=W-1 <= pigeonhole.
- W^N>(3ANW)^M when W>(3AN)^(M/(N-M)); choose integer W with (3AN)^(M/(N-M))<W<=1+(3AN)^(M/(N-M)).

**Lemma 4.4. (Initial Padé polynomials)** Let D>=10 be a positive integer, 1/100<=ε_0<=99/100. Define O:=floor((3-ε_0)D); ω_i and β_i as in (6). There exist P_0,P_1,P_2 in Z[x] of degree <=D with:
1. At least one P_i not identically zero.
2. Coefficient of x^v in P_i has absolute value <=4^(M/ε_0)(4r^4 M)^((2-ε_0)(3-ε_0)D/ε_0)(2M)^v.
[p. 14]
3. R(x):=sum_(i=0..2)P_i(x)ω_i(x)=sum_(v=0..inf)r_v x^v satisfies r_v=0 for 0<=v<=O, and |r_v|<=4^(M/ε_0)(4r^4 M)^((2-ε_0)(3-ε_0)D/ε_0)(2M)^v.

**Remark 4.5.** Only powers of M consequential: interpret bounds as |p_(i,k)|,|r_v| ≲ M^((2-ε_0)(3-ε_0)D/ε_0) M^v.

Proof:
- Write P_i=sum_(k=0..D)p_(i,k)x^k, p_(i,k) in Z (not the rationals p_(i,j) of Proposition 3.4). Coefficient comparison: r_v=p_(0,v)1_(v<=D)+sum_(i=1..2)sum_(0<=k<=min(v,D))p_(i,k)b_(i,v-k), by (10).
- Lemma 4.2: denominator of b_(i,ℓ) divides r^(2ℓ); hence r^(2O)b_(i,v-k) in Z for 0<=v<=O. Solve homogeneous equations r^(2O)p_(0,v)1_(v<=D)+sum_(i=1..2)sum_(0<=k<=min(v,D))p_(i,k)r^(2O)b_(i,v-k)=0, 0<=v<=O.
- First solve D+1<=v<=O: O-D equations in 2D+2 variables p_(1,k),p_(2,k). Lemmas 4.2,4.3 give nontrivial integral solution with |p_(i,k)|<=(3(2D+2)r^(2O)2^M(2M)^O)^((O-D)/(2D+2-(O-D))) <= (6(D+1)2^M(2r^2 M)^O)^((2-ε_0)/ε_0).
- 6(D+1)=((6(D+1))^(1/O))^O<=((6(D+1))^(1/(2D)))^O<=(3/2)^O <= D>=10, elementary calculus.
- Thus |p_(i,k)|<=2^((2-ε_0)M/ε_0)(3r^2 M)^((2-ε_0)O/ε_0), i=1,2.
[p. 15]
- Dilate solution by r^(2O); keep same symbols p_(i,k) for dilated integers. Now each divisible by r^(2O), i=1,2, and
(11) |p_(i,k)|<=2^((2-ε_0)M/ε_0)(3r^4 M)^((2-ε_0)O/ε_0), i=1,2.
- At least one of P_1,P_2 nonzero <= nontrivial solution and nonzero dilation.
- For 0<=v<=D solve remaining equations r^(2O)p_(0,v)+sum_(i=1..2)sum_(0<=k<=v)p_(i,k)r^(2O)b_(i,v-k)=0 by p_(0,v)=-sum_(i=1..2)sum_(0<=k<=v)(p_(i,k)/r^(2O)) r^(2O)b_(i,v-k) in Z.
- |p_(0,v)|<=2(D+1) 2^((2-ε_0)M/ε_0)(3r^4 M)^((2-ε_0)O/ε_0) 2^M(2M)^v<=4^(M/ε_0)(4r^4 M)^((2-ε_0)(3-ε_0)D/ε_0)(2M)^v <= Lemma 4.2, (11), O<=(3-ε_0)D.
- For v>O, r_v=sum_(i=1..2)sum_(0<=k<=D)p_(i,k)b_(i,v-k); Lemma 4.2 and (11) again give |r_v|<=4^(M/ε_0)(4r^4 M)^((2-ε_0)(3-ε_0)D/ε_0)(2M)^v. For v<=O it is zero by construction.

### 5. Independent Padé polynomials

[p. 15] **Lemma 5.1. (Differential equation for ω)** Let β,r>=2 be integers, ω(x)=prod_(j=1..β-1)(1-jx)^(-1/r). Then ω'(x)=A(x)ω(x), where A(x)=sum_(j=1..β-1)(j/r)/(1-jx) in Q(x).

Proof: direct differentiation of product (no separate proof in paper).

[p. 16]
(12) A_0(x):=0; A_i(x):=sum_(j=1..β_i-1)(j/r)/(1-jx), i=1,2. Thus ω_i'=A_iω_i.

(13) T(x):=r prod_(j=1..M)(1-jx) in Z[x]; TA_i in Z[x], deg T=M, deg(TA_i)<=M for 0<=i<=2.

For P_i,R from Lemma 4.4, k>=0:
(14) R^[k]:=(T d/dx)^k R.
(15) P_i^[k]:=(T(d/dx+A_i))^k P_i.

**Lemma 5.2. (Properties of P_i^[k] and R^[k])** With (14),(15), for k>=0:
1. P_i^[k](x) in Z[x].
2. deg(P_i^[k])<=D+kM.
3. R^[k](x)=sum_(i=0..2)P_i^[k](x)ω_i(x).

Proof: induction using TA_i in Z[x], deg(T),deg(TA_i)<=M, ω_i'=A_iω_i ([18, Lemma 1.4]); paper states induction without details.

**Lemma 5.3. (Linear independence of ω functions)** Suppose U,V,W in C[x] satisfy U(x)ω_0(x)+V(x)ω_1(x)+W(x)ω_2(x)=0. Then U=V=W=0.

Proof:
- Suppose not all U,V,W zero. If W=0, UV!=0 (otherwise ω_i nonzero forces both zero); rename to obtain ω_1=U/V in C(x).
- Raising to rth power: U(x)^r prod_(j=1..β_1-1)(1-jx)=V(x)^r. Factor 1-x has order ≡1 (mod r) on LHS and ≡0 on RHS, contradiction.
- Assume W!=0; then
(16) ω_2=γ+δω_1, γ,δ in C(x), not both zero.
[p. 17]
- δ!=0 <= same nonrationality argument for ω_2 as for ω_1.
- Multiply (16) by A_2: A_2ω_2=γA_2+δA_2ω_1. Differentiate (16): A_2ω_2=γ'+(δ'+δA_1)ω_1 <= Lemma 5.1.
(17) γA_2-γ'=(δ'+δ(A_1-A_2))ω_1.
- δ'+δ(A_1-A_2)!=0 since δ'/δ is an integer linear combination of (x-ζ)^(-1), ζ in C, but A_1-A_2 is not.
- Divide (17) by nonzero rational factor => ω_1 in C(x), contradiction.

(18) Δ(x):=det((P_i^[k](x))_(0<=k<=2,0<=i<=2)) in Z[x] (rows k, columns i; first row P_i).

**Lemma 5.4. (Determinant polynomial is nonzero)** Let P_i^[k] be as (15), Δ as (18). Assume P_i(x)!=0 for each 0<=i<=2. Then Δ(x) is not identically zero.

Proof ([26, Ch. 2, Lemma 4]):
- If Δ=0, rows dependent over Q(x); clear denominators to get μ in {1,2}, B_0,...,B_μ in Z[x], B_μ!=0, such that sum_(k=0..μ)B_k P_i^[k]=0 for every 0<=i<=2.
- sum_(k=0..μ)B_k R^[k]=sum_(i=0..2)ω_i sum_(k=0..μ)B_k P_i^[k]=0 <= Lemma 5.2.
- Equivalent to sum_(j=0..μ)C_j(x)R^(μ-j)(x)=0, C_0=B_μ T^μ!=0, other C_j polynomials.
- Each of three nonzero P_iω_i solves homogeneous linear differential equation sum_(k=0..μ)B_k(T d/dx)^k=sum_(j=0..μ)C_j(d/dx)^(μ-j)=0, since (T d/dx)^k(P_iω_i)=P_i^[k]ω_i. Order μ<3.
[p. 18]
- Its solution space has dimension μ; hence complex constants c_i not all zero satisfy sum_(i=0..2)c_i P_iω_i=0. Lemma 5.3 forces c_i P_i=0 for each i, contradiction.

**Remark 5.5.** Simple differential equations for ω_i permit Siegel's simple effective argument for Δ!=0. More complicated differential equations might require harder-to-effectivize arguments (Shidlovskii [25, Ch. 3]).

**Lemma 5.6. (P_i^[k](α) matrix has full rank)** Let P_i^[k] be defined as in (15) and Δ as in (18). Let α in C \ {0} with T(α)!=0. Assume D>(M+2)/(1-ε_0). Then Δ!=0. If Δ!=0, write a=ord_(x=α)Δ (a a nonnegative integer). Then (P_i^[k](α))_(0<=k<=a+2,0<=i<=2) has rank three.

Proof ([26, Ch. 2, Lemma 5]):
- Lemma 4.4 gives at least one P_i nonzero. If exactly one nonzero, R=Pω nonzero and ord_0 R>=O>=(3-ε_0)D-1, but ord_0(Pω)<=D since ω_i(0)!=0. Contradiction for D>=1, ε_0<1.
- If exactly two nonzero, relabel temporarily P_0 P_1!=0, P_2=0. By proof of Lemma 5.4 for two functions, Δ̃=det([[P_0,P_1],[P_0^[1],P_1^[1]]])!=0; deg Δ̃<=2D+M.
(19) Δ̃ ω_0=P_1^[1](P_0ω_0+P_1ω_1)-P_1(P_0^[1]ω_0+P_1^[1]ω_1)=P_1^[1]R^[0]-P_1 R^[1].
- LHS ord_0<=2D+M; RHS ord_0>=O-1>=(3-ε_0)D-2 by Lemmas 4.4,5.2. Contradiction if D>(M+2)/(1-ε_0). All three P_i nonzero => Δ!=0 by Lemma 5.4.
- (5.a) Δ ω_k=sum_(ℓ=0..2)Δ_(k,ℓ)R^[ℓ], Δ_(k,ℓ) the (k,ℓ)-cofactor of matrix defining Δ, by determinant identity as in (19). [note: source calls these the (k,ℓ)-cofactors, whereas for displayed row-k/column-i matrix identity uses transposed cofactor indexing.]
[p. 19]
- Apply (T d/dx)^J to (5.a). By induction:
T(x)^J Δ^(J)(x)ω_k(x)+sum_(j=0..J-1)Δ^(j)(x)L_(J,k,j)(x)=sum_(ℓ=0..J+2)M_(J,k,ℓ)(x)R^[ℓ](x), where L_(J,k,j) linear forms in ω_0,ω_1,ω_2 with polynomial coefficients, M_(J,k,ℓ) polynomials.
- Compare coefficients using Lemma 5.3; replace ω_i by independent variables y_i, obtaining T(x)^J Δ^(J)(x)y_k+sum_(j=0..J-1)Δ^(j)(x)L_(J,k,j)=sum_(ℓ=0..J+2)M_(J,k,ℓ)(x)(P_0^[ℓ](x)y_0+P_1^[ℓ](x)y_1+P_2^[ℓ](x)y_2).
- At x=α, J=a, all Δ^(j)(α)=0 for j<a; T(α)^a Δ^(a)(α)y_k=sum_(ℓ=0..a+2)M_(a,k,ℓ)(α)(P_0^[ℓ](α)y_0+P_1^[ℓ](α)y_1+P_2^[ℓ](α)y_2).
- T(α)!=0 and Δ^(a)(α)!=0 => each y_k is a linear combination of a+3 forms P_0^[ℓ](α)y_0+P_1^[ℓ](α)y_1+P_2^[ℓ](α)y_2. Hence rank three.

### 6. Alternate Padé polynomials

[p. 19] For P_i,R from Lemma 4.4, A_i,T as (12),(13), k>=0 define:
(20) P_i^<k>(x):=(T(x)^k/k!)(d/dx+A_i(x))^k P_i(x); R^<k>(x):=(T(x)^k/k!)R^(k)(x).

**Lemma 6.1. (Relationship between Padé polynomials)** Let A in Q(x), P,T in Z[x]. For k>=0 there exist q_(k,j) in Z[x] with
(T(d/dx+A))^k P=T^k(d/dx+A)^k P+sum_(j=1..k-1)q_(k,j)T^j(d/dx+A)^j P,
and deg(q_(k,j))<=(k-j)deg(T). The q_(k,j) depend on T but are independent of A,P.

[p. 20] Proof ([18, Lemma 1.11]):
- Induct on k, trivial k=0,1. Assume identity for k with q_(k,k)=1.
- Apply T(d/dx+A). First term becomes k T^k T' (d/dx+A)^k P+T^(k+1)(d/dx+A)^(k+1) P.
- jth sum term becomes q_(k,j)'T^(j+1)(d/dx+A)^j P+j q_(k,j)T^j T'(d/dx+A)^j P+q_(k,j)T^(j+1)(d/dx+A)^(j+1)P.
(21) q_(k+1,k+1)=1; q_(k+1,1)=(d/dx)(q_(k,1)T); q_(k+1,j)=q_(k,j)'T+j q_(k,j)T'+q_(k,j-1), 2<=j<=k.
- These coefficients give asserted identity at k+1; integral coefficients, dependence on T only and degree <=(k+1-j)deg(T) follow inductively from (21).

**Lemma 6.2. (Properties of P_i^<k> and R^<k>)** With (20), for k>=0:
1. P_i^<k>(x) in Q[x].
2. deg(P_i^<k>)<=D+kM.
3. R^<k>(x)=sum_(i=0..2)P_i^<k>(x)ω_i(x).

Proof (cf. [18, Lemma 1.12]):
- (6.a) (d^k/dx^k)(P_i(x)ω_i(x))=ω_i(d/dx+A_i)^k P_i <= induction and (12). Multiply by T^k/k!, sum i => claim 3.
[p. 21]
(22) k! P_i^<k>(x)=P_i^[k](x)-sum_(j=1..k-1)q_(k,j)(x)j! P_i^<j>(x) <= Lemma 6.1.
- Since P_i^[k],q_(k,j) in Z[x], (22) gives P_i^<k> in Q[x] by induction.
- Degree induction: k=0,1 immediate; for j<k, deg(q_(k,j)P_i^<j>)<=(k-j)M+D+jM=D+kM <= Lemma 6.1 and induction hypothesis; deg(P_i^[k])<=D+kM by Lemma 5.2. deg(P_1+P_2)<=max(deg P_1,deg P_2) and (22) give claim 2.

**Lemma 6.3. (P_i^<k> matrix has full rank)** Let P_i^<k> be defined as in (15) and Δ as in (18). Let α in C \ {0} with T(α)!=0. Assume D>(M+2)/(1-ε_0). Write a=ord_(x=α)Δ (a a nonnegative integer). Then (P_i^<k>(α))_(0<=k<=a+2,0<=i<=2) has rank three. [note: source refers to (15); alternate polynomials are defined in (20).]

Proof ([18, Lemma 1.13]):
- For nonnegative integer L, by Lemma 6.1 matrix with rows (P_i^[k](x))_(i=0..2), k=0..L, equals M(x) times matrix with rows (P_i^<k>(x))_(i=0..2), k=0..L.
- M(x) is (L+1)x(L+1) lower triangular; diagonal entries 0!,1!,2!,...,L!, first column zero below top 1, entries below diagonal in column j>=1 equal j!q_(k,j)(x).
- det M(α)=prod_(j=0..L)j! !=0 for every α in C. Take L=a+2, apply Lemma 5.6 => rank three.

**Lemma 6.4. (Rational numbers from Padé polynomials)** Let P_i^<k> be defined as in (15), and n in [N,2N). Then:
1. P_i^<k> polynomial with rational coefficients whose denominators divide r^k.
2. P_i^<k>(1/n) rational (possibly zero) with denominator dividing r^k n^(D+kM).
3. |P_i^<k>(1/n)|<=(2rN)^k 10^(M/ε_0)(4r^4 M)^((2-ε_0)(3-ε_0)D/ε_0).
[note: source again refers to (15), not (20).]

[p. 22] Proof ([18, Lemma 2.6]):
- Define W_i=P_iω_i; W_i^(k)=ω_i(d/dx+A_i)^k P_i by (6.a). W_i^(k)/k!=(1/k!)sum_(ℓ=0..k)binom(k,ℓ)P_i^(k-ℓ)ω_i^(ℓ) by Leibniz.
(23) P_i^<k>(x)=sum_(ℓ=0..k)[T(x)^(k-ℓ)P_i^(k-ℓ)(x)/(k-ℓ)!][T(x)^ℓ ω_i^(ℓ)(x)/(ℓ!ω_i(x))].
- P_i^(k-ℓ)/(k-ℓ)! in Z[x] <= P_i in Z[x] and (d^h/dx^h)(x^n)/h! in Z[x] for h,n>=0.
- For ω_i product as (6), differentiation gives ω_i^(ℓ)(x)=sum_(sum k_j=ℓ,k_j>=0)(ℓ!/(k_1!...k_(β_i-1)!)) prod_(j=1..β_i-1)(d^(k_j)/dx^(k_j))((1-jx)^(-1/r))
=sum_(sum k_j=ℓ,k_j>=0)ℓ! prod_(j=1..β_i-1)j^(k_j)(-1)^(k_j)binom(-1/r,k_j)(1-jx)^(-1/r-k_j).
- Thus r^ℓ T(x)^ℓ ω_i^(ℓ)(x)/(ℓ!ω_i(x))=sum_(sum k_j=ℓ,k_j>=0)r^(2ℓ)prod_(j=1..β_i-1)[j^(k_j)(-1)^(k_j)binom(-1/r,k_j)(1-jx)^(ℓ-k_j)] prod_(j=β_i..M)(1-jx)^ℓ in Z[x] <= Lemma 4.1, sum k_j=ℓ and each k_j<=ℓ. With ℓ<=k, (23) proves claim 1.
- Claim 2 follows from degree <=D+kM (Lemma 6.2) and denominator dividing r^k.
- By (23), |P_i^<k>(1/n)|<=sum_(ℓ=0..k)(T(1/n)^(k-ℓ)/(k-ℓ)!)|P_i^(k-ℓ)(1/n)| * (T(1/n)^ℓ/ℓ!)|ω_i^(ℓ)(1/n)|/|ω_i(1/n)|.
- T(1/n)^(k-ℓ)=r^(k-ℓ)prod_(j=1..M)(1-j/n)^(k-ℓ)<r^(k-ℓ). [note: strict inequality is equality for k=ℓ.]
- P_i^(k-ℓ)(x)/(k-ℓ)!=x^(-(k-ℓ))sum_(v=k-ℓ..D)p_(i,v)binom(v,k-ℓ)x^v.
[p. 23]
- By Lemma 4.4, |P_i^(k-ℓ)(1/n)|/(k-ℓ)!<=(2N)^(k-ℓ)4^(M/ε_0)(4r^4 M)^((2-ε_0)(3-ε_0)D/ε_0)sum_(v=k-ℓ..D)(4M/N)^v<=(2N)^(k-ℓ)5^(M/ε_0)(4r^4 M)^((2-ε_0)(3-ε_0)D/ε_0).
- T(1/n)^ℓ |ω_i^(ℓ)(1/n)|/(ℓ!|ω_i(1/n)|)<=r^ℓ sum_(sum k_j=ℓ,k_j>=0)prod_(j=1..β_i-1)j^(k_j)<=(rM)^ℓ sum_(sum k_j=ℓ,k_j>=0)1<=2^M(2rM)^ℓ.
- Substitute: |P_i^<k>(1/n)|<=2^(M+1)(2rN)^k 5^(M/ε_0)(4r^4 M)^((2-ε_0)(3-ε_0)D/ε_0)<=(2rN)^k 10^(M/ε_0)(4r^4 M)^((2-ε_0)(3-ε_0)D/ε_0). (Geometric sum in M/N, N large.) This is claim 3.

### 7. Proof of Proposition 3.4

[p. 23] Assume hypotheses of Proposition 3.4; in particular
(24) S(𝒩,β_1,β_2)>N/(M^3(log N)), S as in (3.a) (same displayed sum).

- Apply Lemma 4.4 with D, β_i,ω_i from Proposition 3.4 and (6); D≍_(P,s)N>10^6 M, so Δ!=0 by Lemma 5.6.

**Lemma 7.1. (Polynomial vanishing to low order at a point)** Let Q in C[x] be nonzero of degree <=d. Let x_1,...,x_t be distinct complex numbers. Then some x_i satisfies ord_(x=x_i)Q(x)<=d/t.

Proof:
- Nonzero degree <=d has <=d roots counted with multiplicity; t min_(1<=i<=t)ord_(x=x_i)Q(x)<=sum_(i=1..t)ord_(x=x_i)Q(x)<=d.

Completion of Proposition 3.4:
- Δ!=0, deg Δ<=3D+3M<=4D by Lemma 5.2. Lemma 7.1 and (24) yield solution n_0 in [𝒩,𝒩+floor(N/log N)) ∩ [N,2N), α=1/n_0, a:=ord_(x=α)Δ<=4D M^3(log N)/N<<_(P,s)M^3(log N).
- T(α)!=0; by Lemma 6.3 there exist 0<=k_0<k_1<k_2<=a+2 with det((P_i^<k_j>(α))_(0<=j<=2,0<=i<=2))!=0.
[p. 24]
- Set p_(i,j):=P_i^<k_j>(α) in Q. Their matrix has nonzero determinant (claim 1).
- Define Z:=r^(a+2)n_0^(D+(a+2)M). Lemma 6.4 implies Zp_(i,j) in Z for 0<=i,j<=2, and Z<=(2r𝒩)^(M^5)(2𝒩)^D=c C^D (claim 2).
- Lemma 6.4 also yields |p_(i,j)|<=(4r𝒩)^(M^4)10^(M/ε_0){(4r^4 M)^((2-ε_0)(3-ε_0)/ε_0)}^D=u U^D (claim 3).
- sum_(i=0..2)p_(i,j)ω_i(α)=R^<k_j>(α)=T(α)^(k_j)sum_(v>=O)r_v(d^(k_j)/dx^(k_j))(x^v)|_(x=α)/k_j!=T(α)^(k_j)sum_(v>=O)r_v binom(v,k_j)α^(v-k_j) <= (20), Lemmas 4.4,6.2.
- |sum_(i=0..2)p_(i,j)ω_i(α)|<=(2r𝒩)^(a+2)sum_(v>=O)|r_v|(2α)^v.
- <=(2r𝒩)^(a+2)4^(M/ε_0)(4r^4 M)^((2-ε_0)(3-ε_0)D/ε_0)sum_(v>=O)(4Mα)^v <= Lemma 4.4.
- <=(1-4M/𝒩)^(-1)(2r𝒩)^(a+2)4^(M/ε_0)(4r^4 M)^((2-ε_0)(3-ε_0)D/ε_0)(4M/𝒩)^O <= geometric sum, α<=1/𝒩.
- <=(2r𝒩)^(a+3)4^(M/ε_0){(16r^4 M)^((2-ε_0)(3-ε_0)/ε_0+3-ε_0)/𝒩^(3-ε_0)}^D <= O=floor((3-ε_0)D).
- <=(2r𝒩)^(2M^4)4^(M/ε_0){𝒩^(3-ε_0)/(16r^4 M)^(2(3-ε_0)/ε_0)}^(-D)=w W^(-D) <= bound on a. Claim 4; Proposition 3.4 proved. With section 3, Theorem 1.1 follows.

## Computations

[p. 1] No new computational experiment in paper. Known solutions of (1): n=4,5,7. Existing computer calculations [6] require any further solution to be large; no range, algorithm or runtime stated. Numerical exponent optimization analytic (p. 11).

## Remarks

[p. 24] Section 8, possible extensions and investigations (paper's numbering):
1. Reduce exponent 33/34 of Theorem 1.1. Can P_i of Lemma 4.4 be made explicit, as in some situations replacing ω_i(x) by binomial functions (1+x)^α [23,1]? Study ω_i coefficients in depth and use more advanced Siegel's lemmas [8].
2. Obtain upper bound C N^(1-δ) with C depending only on deg P, rather than P itself.
3. For each degree r>=2, infinitely many integer polynomials of degree r represent r+1 factorial values (easy exercise; proof not supplied by authors). Are there degree-r polynomials representing >=r+2 factorial values? Generalizes [28, Question 2.6]. [p. 25] Conjecture: for any r>=2 there exists positive constant C_r such that for any degree-r polynomial P, n!=P(x) has <=C_r solutions. Does not seem to follow from ABC; perhaps from a combination of ABC, Bombieri–Lang, Vojta, etc.
4. Obtain bounds as in Theorem 1.1 for H_n=P(x), H_n a highly divisible sequence as in [3], e.g. H_n=lcm(1,2,...,n) or H_n=p_1 p_2...p_n (first n primes). Power saving appears difficult for both, but effective saving over trivial bound should be possible by adapting techniques.
5. For positive integer k>=2 and small positive constant δ, ABC implies only finitely many solutions (depending on k,δ, with n and x coprime) to n!=x^k+O(x^(k-1-δ)). Greedy argument gives infinitely many solutions to |n!-x^k|<<_k x^(k-1). Method can be adapted to count solutions of n!=x^k+O(x^(k-1-δ)) by <<_(k,δ) N^(1-ε(δ)), ε(δ)->0 as δ->0. Work with n>=n_0(δ) solutions instead of three as in Lemma 3.3; if M is a very small power of N, analogue of χ in proof of Proposition 3.2 satisfies χ≈1/n. [omitted: adaptation details, left to reader by authors, p. 25.] Greedy assertion and ABC implication stated without proof.

## Cites

[p. 25] References used in arguments or stated extensions (numbers as in paper):
- [1] Bennett 2001: possible explicit binomial Padé polynomials (section 8).
- [3] Berend–Harmse 2006: highly divisible sequences (section 8).
- [4] Berend–Osgood 1992: reduction to depressed polynomial (Lemma 1); simultaneous approximation argument (p. 191); previous o(N) count.
- [6] Berndt–Galway 2000: previous computation, further Brocard–Ramanujan solutions must be large.
- [7] Bombieri–Gubler 2006, Ch. 7: Schmidt subspace theorem for simultaneous approximation, illustrative proof outline.
- [8] Bombieri–Vaaler 1983: more advanced Siegel lemma, possible improvement.
- [11] Chudnovsky 1983, Lemma 4.1 and Theorem 4.3: binomial denominator result and proof method (Lemma 4.1).
[p. 26]
- [18] Nagata 1995: derivative Padé families, Lemmas 1.4, 1.11, 1.12, 1.13, 2.6 (Lemmas 5.2,6.1–6.4).
- [23] Rickert 1993, Lemma 2.1: determinant/linear-form rational approximation argument (Proposition 3.2); explicit binomial Padé approximation as possible extension.
- [25] Shidlovskii 1989, Ch. 3: more complicated determinant arguments (Remark 5.5).
- [26] Siegel 1949, Ch. 2, Lemmas 4,5: nonzero determinant and full-rank proof (Lemmas 5.4,5.6).
- [28] Ulas 2012, Question 2.6: question generalized in section 8(3).
