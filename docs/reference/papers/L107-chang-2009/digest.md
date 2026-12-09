L107 | pp 1-17 of 17 | done
# Burgess inequality in F_(p^2)

## Results
[p. 2] Theorem 5 (introductory form). Given ε>0, there is δ>0 such that if ω∈F_(p^2) \ F_p, I,J are intervals of size p^(1/4+ε), and p sufficiently large, then for nontrivial multiplicative χ,
(0.1) |sum_(x∈I,y∈J) χ(x+ωy)| < p^(-δ)|I||J|.
Uniformity in ω is essential.

[p. 3] Theorem 11 (introductory form). Given ε>0, there is δ>0 such that if x^2+axy+by^2 is not a perfect square mod p and I,J⊂[1,p-1] are intervals with
(0.9) |I|,|J|>p^(1/4+ε),
then for sufficiently large p and nontrivial multiplicative χ of F_p,
[p. 4]
(0.10) |sum_(x∈I,y∈J) χ(x^2+axy+by^2)|<p^(-δ)|I||J|,
where δ=δ(ε)>0 is independent of the form.

[p. 8] Theorem 5. Given ρ>1/4, there is δ>0 such that if ω∈F_(p^2) \ F_p and I,J are intervals of size p^ρ, then for nontrivial multiplicative χ,
(4.1) |sum_(x∈I,y∈J) χ(x+ωy)|<p^(-δ)|I||J|.
Uniform in ω.

[p. 9] Corollary 6. Assume -k∈F_p is not a quadratic residue. For nontrivial χ and intervals I,J of size at least p^(1/4+ε),
(4.9) |sum_(x∈I,y∈J) χ(x^2+ky^2)|<p^(-δ)|I||J|,
where δ=δ(ε)>0 is uniform in k.

[p. 11] Theorem 10. Let ω∈F_(p^d) generate over F_p, and let J_0,...,J_(d-1) be intervals of size at least p^(ρ_d+ε), where
(5.11) ρ_d=(sqrt(d^2+2d-7)+3-d)/8.
Let Q={x_0+x_1ω+...+x_(d-1)ω^(d-1):x_i∈J_i, i=0,...,d-1}. Then
(5.12) sum_(q∈Q) χ(q)<p^(-δ)|J_0|...|J_(d-1)|,
where δ=δ(ε)>0 is independent of ω.
[note: the statement as printed lacks absolute-value signs on the sum and does not explicitly stipulate nontrivial χ.]

[p. 13] Theorem 11. Given ε>0, there is δ>0 such that the following holds: let p be a large prime, f(x,y)=x^2+axy+by^2 not a perfect square mod p, and I,J⊂[1,p-1] intervals with
(6.1) |I|,|J|>p^(1/4+ε).
Then for nontrivial multiplicative χ mod p,
(6.2) |sum_(x∈I,y∈J) χ(f(x,y))|<p^(-δ)|I||J|.
Uniform in f.

## Notation
[p. 4] R=F_(p^d) or F_p×F_p (coordinatewise multiplication), R* the group of units. For A,B⊂R,
(1) AB={ab:a∈A,b∈B}.
(2) aB={a}B.
(3) [a,b]={n∈Z:a<=n<=b}.
(4) E(A_1,...,A_n)=|{(a_1,...,a_n,a'_1,...,a'_n):a_1...a_n=a'_1...a'_n}|, all a_i,a'_i∈A_i∩R*.
(5) E(A_1,...,A_n)=(1/|R*|)sum_χ prod_(i=1..n)|sum_(ξ_i∈A_i)χ(ξ_i)|^2 (multiplicative-character orthogonality; sums restricted to units).
Energy always means multiplicative energy.

[p. 3]
(0.7) E(A,I)={(x_1,x_2,t_1,t_2)∈A^2×I^2:x_1t_1≡x_2t_2 mod p}, A⊂F_(p^n), I⊂[1,p-1].
[note: (0.7) writes the set rather than its cardinality; see (4).]

## Proofs

### 0. Introduction: comparison bounds
[p. 2] Burgess [B1]: nontrivial bound for sum_(x∈I)χ(x), I⊂[1,p-1], |I|>p^(1/4+ε). [B2], [K] establish (0.1) with ω satisfying a fixed
(0.2) ω^2+aω+b=0 mod p, a,b∈Q.
[p. 3] [DL] considers
(0.3) sum_(x_1∈I_1,...,x_n∈I_n)χ(x_1ω_1+...+x_nω_n), I_i⊂[1,p-1].
(0.4) sum_(x_1∈I_1,...,x_n∈I_n)χ(x_1ω_1+...+x_nω_n)<p^(-δ(ε))|I_1|...|I_n|
if for some ε>0,
(0.5) |I_i|>p^(ρ+ε), ρ=ρ_n=n/(2(n+1)).
[C2] obtains (0.4) with
(0.6) |I_i|>p^(2/5+ε), ε>0,
improving (0.5) for n>=5. [note: (0.4) lacks absolute-value signs in print.]
(0.8) sum_(x∈I,y∈J)χ(x^2+axy+by^2), x^2+axy+by^2∈F_p[x,y] not a perfect square, χ nontrivial.
[p. 4] [B3] proves (0.10) under |I|,|J|>p^(1/3+ε).

### 1. Preliminaries and notation: (6) Burgess' method
[p. 4] Estimate
(1.1) |sum_(x∈I,y∈J)χ(x+ωy)|.
- Translate (x,y) by (tu,tv)∈T M, M=I'×J', T=[1,T], with T|I'|<p^(-ε)|I| and T|J'|<p^(-ε)|J|, ε small; suffices to estimate
(1.2) (1/(T|M|))|sum_(t∈T,(u,v)∈M)sum_(x∈I,y∈J)χ(x+tu+(y+tv)ω)|.
- (1.a) w(μ)=|{(x,y,u,v)∈I×J×M:μ=(x+ωy)/(u+ωv)}|.
[p. 5]
- Extract χ(u+ωv), bound double sum by sum_μ w(μ)|sum_(t∈T)χ(t+μ)|; Hölder gives
(1.3) sum_(μ∈F_(p^2))w(μ)|sum_(t∈T)χ(t+μ)|<=αβ,
α=(sum_μ w(μ)^(2k/(2k-1)))^(1-1/(2k)), β=(sum_μ|sum_(t∈T)χ(μ+t)|^(2k))^(1/(2k)), k a large integer to choose.
- (1.b) α<=(sum_μ w(μ))^(1-1/k)(sum_μ w(μ)^2)^(1/(2k))=(|I||J||I'||J'|)^(1-1/k)E(I+ωJ,I'+ωJ')^(1/(2k)) <= Hölder, (1.a).
- (1.c) β<=k T^(1/2)p^(n/(2k))+2T p^(n/(4k)) <= Weil's multiplicative-character theorem over F_(p^n), here n=2; [C2, sec. 2].
- Remaining task: bound E(I+ωJ,I'+ωJ').

### 2. Multiplicative energy of two intervals in F_(p^2)
[p. 5] Lemma 1. Let ω∈F_(p^2) \ F_p and Q={x+ωy:x,y∈[1,(1/10)p^(1/4)]}. Then
(2.a) max_(ξ∈F_(p^2))|{(z_1,z_2)∈Q×Q:ξ=z_1z_2}|<exp(c log p/loglog p).
Uniform in ω; any p^o(1) estimate suffices.
- Fix ξ with at least two factorizations; form S⊂Z[X] of polynomials
(2.1) (y_1y_2-y'_1y'_2)X^2+(x_1y_2+x_2y_1-x'_1y'_2-x'_2y'_1)X+(x_1x_2-x'_1x'_2),
where x_i+ωy_i,x'_i+ωy'_i∈Q (i=1,2), and
(2.2) (x_1+ωy_1)(x_2+ωy_2)=ξ=(x'_1+ωy'_1)(x'_2+ωy'_2) in F_(p^2).
- Every f∈S mod p is a scalar multiple of the minimal polynomial g(X)=X^2+aX+b∈F_p[X] of ω.
- Coefficients of (2.1) have absolute value <=(1/25)p^(1/2); proportionality of nonzero polynomials mod p implies proportionality over Q (cross-products of coefficients).
[p. 6]
- Thus (2.1) have a common root ω̃∈C, and
(2.3) (x_1+ω̃y_1)(x_2+ω̃y_2)=(x'_1+ω̃y'_1)(x'_2+ω̃y'_2) in Q(ω̃) whenever (2.2) holds.
- Suffices for fixed ξ̃∈Q(ω̃) to show
(2.4) |{(z_1,z_2)∈Q̃×Q̃:ξ̃=z_1z_2}|<exp(c log p/loglog p),
where Q̃={x+ω̃y:x,y∈[1,(1/10)p^(1/4)]}.
- For nonzero uX^2+vX+w∈S, uω̃^2+vω̃+w=0; η=uω̃ integral since η^2+vη+uw=0.
- u^2ξ̃=(ux_1+ηy_1)(ux_2+ηy_2) in the integers of Q(η), heights bounded by p. Usual divisor estimate uniform in number fields of bounded degree gives (2.4), hence Lemma 1.
[note: the proof does not explicitly handle S={0}, or detail the uniform number-field divisor bound including units.]

[p. 6] Lemma 2. For Q as in Lemma 1,
(2.5) E(Q,Q)<exp(c log p/loglog p)|Q|^2.
- Sum squared multiplicities and use maximum multiplicity from Lemma 1.

[p. 6] Lemma 2'. For Q as in Lemma 1 and z_1,z_2∈F_(p^2),
(2.6) E(z_1+Q,z_2+Q)<exp(c log p/loglog p)|Q|^2.
- E(z_1+Q,z_2+Q)<=|Q|^2+E(Q+Q,z_2+Q).
- E(Q+Q,z+Q)<=E(Q+Q,Q+Q)^(1/2) E(z+Q,z+Q)^(1/2) <= Cauchy–Schwarz [TV, Cor. 2.10].
- (2.6) follows from (2.5), as stated. [note: enlargement Q+Q and the rearrangement for translated energy are not detailed.]

### 3. Further amplification
[p. 6] Lemma 3. Let Q be as in Lemma 1, I=[1,p^(1/k)], k∈Z+, z_1,z_2∈F_(p^2). Then
(3.1) E(I,z_1+Q,z_2+Q)<exp(c log p/loglog p)p^(1+3/(2k)).
[p. 7]
- Sum over multiplicative characters of F_(p^2):
(3.2) E(I,z_1+Q,z_2+Q)=(1/p^2)sum_χ A^2B^2C^2,
A=|sum_(t∈I)χ(t)|, B=|sum_(ξ∈Q)χ(ξ+z_1)|, C=|sum_(ξ∈Q)χ(ξ+z_2)|, excluding ξ+z_i=0.
- Hölder: E<=((1/p^2)sum_χ [A^2(BC)^(2/k)]^k)^(1/k)((1/p^2)sum_χ [(BC)^(2-2/k)]^(k/(k-1)))^(1-1/k)
    =((1/p^2)sum_χ A^(2k)B^2C^2)^(1/k)((1/p^2)sum_χ B^2C^2)^(1-1/k).
(3.3) ((1/p^2)sum_χ A^(2k)B^2C^2)^(1/k).
(3.4) E<=(3.3) exp(c log p/loglog p)|Q|^(2(1-1/k)) <= (2.6).
- Bound C<=|Q| and use divisor bound on products of k integers in I:
(3.5) (3.3)<=|Q|^(2/k)((1/p^2)sum_χ |sum_(t∈I)χ(t)|^(2k)|sum_(ξ∈Q)χ(ξ+z_1)|^2)^(1/k)
    <exp(c log p/loglog p)|Q|^(2/k)((1/p^2)sum_χ |sum_(t∈F_p)χ(t)|^2|sum_(ξ∈Q)χ(ξ+z_1)|^2)^(1/k)
    =exp(c log p/loglog p)|Q|^(2/k) E(F_p,Q+z_1)^(1/k).
- Write z=a+ωb, a,b∈F_p, Q=J+ωJ, J=[1,p^(1/4)]. E(F_p,Q+z)=|{(t_1,t_2,ξ_1,ξ_2)∈F_p^2×Q^2:t_1(ξ_1+z)=t_2(ξ_2+z)!=0}|:
(3.6) E(F_p,Q+z)=|{(t_1,t_2,x_1,x_2,y_1,y_2)∈F_p^2×J^4:t_1((x_1+a)+ω(y_1+b))=t_2((x_2+a)+ω(y_2+b))!=0}|.
- Match coefficients: t_1(x_1+a)=t_2(x_2+a), t_1(y_1+b)=t_2(y_2+b); hence (x_1+a)/(y_1+b)=(x_2+a)/(y_2+b).
[p. 8]
- Quadruple count <= E(a+J,b+J)<=p^(1/2)log p by [FI]; E(F_p,Q+z)≲p^(3/2)log p.
- (3.3)<=exp(c log p/loglog p)|Q|^(2/k)p^(3/(2k)) <= (3.5).
- E(I,z_1+Q,z_2+Q)<=exp(c log p/loglog p)|Q|^2 p^(3/(2k)) <= (3.4),(3.5); gives (3.1).
[note: (3.2)–(3.5) use p^2 rather than |F_(p^2)*|=p^2-1; J=[1,p^(1/4)] differs by a factor 1/10 from Lemma 1; zero denominators in the ratio are not discussed.]

[p. 8] Lemma 4. Let I_j=[a_j,b_j], b_j-a_j>=p^(1/4), j=1,...,4, R=I_1+ωI_2, S=I_3+ωI_4, and I=[1,p^(1/k)], k∈Z+. Then
(3.7) E(I,R,S)<exp(c log p/loglog p)p^(3/(2k)-1)|R|^2|S|^2.
- Subdivide R,S into translates of Q; apply Lemma 3, multiplying the bound (3.1) by (|R|/|Q|)^2(|S|/|Q|)^2.

### 4. Proof of Theorem 5
[p. 8] Theorem 5: (4.1), stated in Results.
- I_0=[1,p^(1/4)], K=[1,p^κ], κ reciprocal of a positive integer;
(4.2) ρ>1/4+2κ.
- Translate I+ωJ by KK(I_0+ωI_0), estimate by section 1
(4.3) (1/(|K|^2|I_0|^2))sum_(x_1,y_1∈I_0,s∈K,x∈I,y∈J)|sum_(t∈K)χ(x+ωy+st(x_1+ωy_1))|
    =(1/(|K|^2|I_0|^2))sum_(x∈I,y∈J,x_1,y_1∈I_0,s∈K)|sum_(t∈K)χ(t+(x+ωy)/(s(x_1+ωy_1)))|.
[p. 9]
- (4.a) α<=(|I_0|^2|K||I||J|)^(1-1/k)E(K,I_0+ωI_0,I+ωJ)^(1/(2k))
    <=exp(c log p/loglog p)(|I_0|^2|K||I||J|)^(1-1/k)(|K|^(3/2)|I_0|^4|I|^2|J|^2/p)^(1/(2k))
    =exp(c log p/loglog p)|I_0|^2|I||J||K|^(1-1/(4k))p^(-1/(2k)) <= Lemma 4.
- (4.b) β≲|K|^(1/2)p^(1/k)+|K|p^(1/(2k)) <= (1.c).
- Take κ=1/k; (4.3) bounded by |I||J|p^(-1/(4k^2)); any δ<1/(4k^2) works for large p.
[note: (4.a) retains exp(c log p/loglog p), absorbable using strict δ; (4.4) and (4.5) are absent in print although (4.4) is cited in section 6.]

[p. 9] Remark 5.1. [DL] obtains (4.1) when ρ>1/3; if ω_1,...,ω_d are a basis of F_(p^d), then
(4.6) |sum_(x_i∈I_i)χ(x_1ω_1+...+x_dω_d)|<p^(-δ)|I_1|...|I_d|
for intervals I_1,...,I_d in F_p of sizes at least p^ρ with
(4.7) ρ>d/(2(d+1)).
For d>=5, the better uniform result [C2] uses
(4.8) ρ>2/5+ε.

[p. 9] Corollary 6: (4.9), stated in Results.
- Set ω=sqrt(-k). Since x^2+ky^2 irreducible mod p, χ(x^2+ky^2) is a character mod p of x+ωy in quadratic extension Q(ω); apply Theorem 5.
[note: Q(ω) is printed, though the character argument concerns the finite-field extension.]

### 5. Extension to F_(p^d)
[p. 9] Lemma 7. Let ω∈F_(p^d) generate over F_p, 0<σ<1/2, Q={x_0+x_1ω+...+x_(d-1)ω^(d-1):x_i∈[1,p^σ]}, Q_1={y_0+y_1ω:y_i∈[1,p^(1/2-σ)]}. Then
(5.1) max_(ξ∈F_(p^d))|{(z,z_1)∈Q×Q_1:ξ=zz_1}|<exp(c_d log p/loglog p).
[p. 10]
- As in Lemma 1, if (x_0+x_1ω+...+x_(d-1)ω^(d-1))(y_0+y_1ω)=ξ=(x'_0+...+x'_(d-1)ω^(d-1))(y'_0+y'_1ω), then the polynomial
(x_0+x_1X+...+x_(d-1)X^(d-1))(y_0+y_1X)-(x'_0+x'_1X+...+x'_(d-1)X^(d-1))(y'_0+y'_1X)
is irreducible in F_p[X] or vanishes. The proof follows that of Lemma 1; no further steps given.

[p. 10] Lemma 8. Let Q,Q_1 be as in Lemma 7 and z∈F_(p^d). Then
(5.2) E(z+Q,Q_1)<exp(c_d log p/loglog p)|Q||Q_1|+|Q_1|^2.
- Analogues of Lemmas 2 and 2' follow from Lemma 7, as stated.

[p. 10] Lemma 9. Let Q,Q_1 be as in Lemma 7 with |Q_1|<=|Q|, I_s=[1,p^(1/k_s)] for s=1,...,r, k_s∈Z+, sum_s 1/k_s<1. Then
(5.3) E(I_1,...,I_r,z+Q,Q_1)<exp(c_d log p/loglog p)p^(1+(d-2)σ+2(1-σ)sum_(s=1..r)1/k_s)
    =exp(c_d log p/loglog p)|Q||Q_1|prod_s |I_s|^(2(1-σ)).
- Energy equals (1/p^d)sum_χ (prod_s |sum_(t∈I_s)χ(t)|^2)|sum_(ξ∈Q)χ(z+ξ)|^2|sum_(ξ∈Q_1)χ(ξ)|^2 by (5), normalization as printed.
- Hölder gives
(5.4) E<=(prod_(s=1..r)A_s^(1/k_s)) B^(1-sum_s 1/k_s),
A_s=(1/p^d)sum_χ |sum_(t∈I_s)χ(t)|^(2k_s)|sum_(ξ∈Q)χ(z+ξ)|^2|sum_(ξ∈Q_1)χ(ξ)|^2,
B=(1/p^d)sum_χ |sum_(ξ∈Q)χ(z+ξ)|^2|sum_(ξ∈Q_1)χ(ξ)|^2.
(5.5) B=E(z+Q,Q_1)<exp(c log p/loglog p)|Q||Q_1| <= Lemma 8 and |Q_1|<=|Q|.
- A_s<=|Q_1|^2 E(I_s,...,I_s,z+Q) (k_s copies of I_s)
    <=|Q_1|^2 exp(c_(k_s) log p/loglog p) E(F_p,z+Q) <= divisor bound on products.
- Write z=a_0+a_1ω+...+a_(d-1)ω^(d-1).
(5.6) E(F_p,z+Q)=sum_(i=0..d-1) Θ_i.
[p. 11]
- Θ_0 counts tuples (t,t',x_0,...,x_(d-1),x'_0,...,x'_(d-1))∈F_p^2×[1,p^σ]^(2(d-1)) satisfying equality of
(5.7) (1+((x_1+a_1)/(x_0+a_0))ω+...+((x_(d-1)+a_(d-1))/(x_0+a_0))ω^(d-1))
(5.8) = t'(1+((x'_1+a_1)/(x'_0+a_0))ω+...+((x'_(d-1)+a_(d-1))/(x'_0+a_0))ω^(d-1)).
Other Θ_i similarly.
- Equate coefficients: t=t';
(5.9) (x_i+a_i)/(x_0+a_0)=(x'_i+a_i)/(x'_0+a_0), i=1,...,d.
- For i=1, quadruple count <=E([1,p^σ]+a_0,[1,p^σ]+a_1)<=p^(2σ)log p; choices of t and x_2,...,x_(d-1) <=p p^(σ(d-2)).
- E(F_p,z+Q)<=d p^(1+σd)log p. Thus
(5.10) A_s<=|Q_1|^2 exp(c_(k_s) log p/loglog p)p^(1+σd).
- |Q|=p^(dσ), |Q_1|=p^(1-2σ). Insert (5.5),(5.10) in (5.4):
  E<=exp(c_d log p/loglog p)|Q_1|^(2 sum_s 1/k_s)p^((1+σd)sum_s 1/k_s)(|Q||Q_1|)^(1-sum_s 1/k_s)
    =exp(c_d log p/loglog p)|Q_1|^(1+sum_s 1/k_s)|Q|^(1-sum_s 1/k_s)p^((1+σd)sum_s 1/k_s)
    =exp(c_d log p/loglog p)p^((1+sum_s 1/k_s)(1-2σ)+(1-sum_s 1/k_s)dσ+(1+σd)sum_s 1/k_s), giving (5.3).
[note: normalization is p^d instead of p^d-1. In (5.7) the left multiplier t is missing, ambient exponent 2(d-1) does not match the listed 2d coordinates, and (5.9) includes i=d although highest coordinate is d-1. Disjoint choice of pivot for equality (5.6) is not specified. Sizes written without floors.]

[p. 11] Theorem 10: (5.11),(5.12), stated in Results.
[p. 12]
- Put ρ=ρ_d. By (5.11),
(5.13) 1/4<=ρ<=1/2.
- Q_0={y_0+y_1ω:y_i∈[1,c_d p^(1/2-ρ)]}; choose k_1,...,k_r∈Z+ with
(5.14) 2ρ-1/2-2ε<sum_s 1/k_s<2ρ-1/2-ε,
ε>0 sufficiently small, r<r(ε).
- I=[1,p^(ε/2)], I_s=[1,p^(1/k_s)] for s=1,...,r. Translate Q by I(prod_s I_s)Q_0; section 1 gives
(5.15) sum_(q∈Q)χ(q)<=p^(-(ε/2+sum_s 1/k_s+1-2ρ))αβ.
(5.16) α<=(|Q||Q_0|p^(sum_s 1/k_s))^(1-1/k)E(Q,Q_0,I_1,...,I_r)^(1/(2k))
    <=(|Q||Q_0|p^(sum_s 1/k_s))^(1-1/k)exp(c_d log p/loglog p)(|Q||Q_0|p^(2(1-ρ)sum_s 1/k_s))^(1/(2k)) <= Lemma 9.
(5.17) β<=k|I|^(1/2)p^(d/(2k))+2|I|p^(d/(4k))<p^(ε/4+d/(2k))+p^(ε/2+d/(4k)),
where k∈Z+ to choose.

Claim.
(5.18) |Q||Q_0|p^(2(1-ρ)sum_s 1/k_s)<|Q|^2|Q_0|^2 p^(2 sum_s 1/k_s-d/2-τ) for some τ>0.
- Suffices to prove
(5.19) dρ+(1-2ρ)+2(1-ρ)sum_s 1/k_s<2dρ+2(1-2ρ)+2 sum_s 1/k_s-d/2.
- Equivalent to dρ+(1-2ρ)+2ρ sum_s 1/k_s-d/2>0.
- By (5.14), ε small, suffices that dρ+(1-2ρ)+2ρ(2ρ-1/2)-d/2>0, i.e. 4ρ^2+(d-3)ρ-(d-2)/2>0, attributed to (5.11). End of Claim.
- Combine (5.15)–(5.18):
  sum_(q∈Q)χ(q)<=p^(-(ε/2+sum_s 1/k_s+1-2ρ))(|Q||Q_0|p^(sum_s 1/k_s))^(1-1/k)
    (|Q|^2|Q_0|^2 p^(2 sum_s 1/k_s-d/2-τ))^(1/(2k))(p^(ε/4+d/(2k))+p^(ε/2+d/(4k)))
[p. 13]
    =|Q|(p^(-ε/4+(1/(2k))(d/2-τ))+p^(-τ/(2k))).
- Choose k>d/ε; Theorem 10.
[note: ρ=ρ_d in (5.11) gives equality, not strict positivity, in the final quadratic of the Claim. For d=2, ρ_2=1/4 makes (5.14) impossible with nonnegative sum. (5.17) omits its leading constants in the second bound; final combination omits exp(c_d log p/loglog p); passage from translated box of Lemma 9 to Q in (5.16) is not detailed.]

[p. 13] Remark 10.1. Returning to Remark 1.1 (see (4.7)), ρ_d<d/(2(d+1)), with ρ_2=1/4, ρ_3=1/sqrt(8), ρ_4=(sqrt(17)-1)/8, ρ_5=(sqrt(7)-1)/4.
[note: the reference is to Remark 5.1 above, rather than a printed Remark 1.1.]

### 6. Character sums of binary quadratic forms
[p. 13] Theorem 11: (6.1),(6.2), stated in Results.
Case 1: irreducible f mod p.
- χ(f(x,y)) is a character mod p of x+ωy, with ω=(1/2)a+(1/2)sqrt(a^2-4b), in Q(ω); result follows from Corollary 6 as stated.

Case 2: reducible f in F_p[x,y].
- f(x,y)=(x-λ_1y)(x-λ_2y), λ_1!=λ_2 mod p. Estimate sum_(x∈I,y∈J)χ((x-λ_1y)(x-λ_2y)) using F_p×F_p instead of F_(p^2).
- I_0=[1,(1/10)p^(1/4)], K=[1,p^κ], κ=ε/4. Translate (x,y) by (stx_1,sty_1), x_1,y_1∈I_0, s,t∈K; estimate
(6.3) (1/(|K|^2|I_0|^2))sum_(x∈I,y∈J,x_1,y_1∈I_0,s∈K)|sum_(t∈K)χ((t+(x-λ_1y)/(s(x_1-λ_1y_1)))(t+(x-λ_2y)/(s(x_1-λ_2y_1))))|.
- For (z_1,z_2)∈F_p×F_p,
(6.a) ω(z_1,z_2)=|{(x,y,x_1,y_1,s)∈I×J×I_0×I_0×K:z_1=(x-λ_1y)/(s(x_1-λ_1y)), z_2=(x-λ_2y_1)/(s(x_1-λ_2y_1))}|.
[note: printed y instead of y_1 in the first denominator, and y_1 instead of y in the second numerator; unlike ratios in (6.3). Zero denominator cases not specified.]
[p. 14]
(6.4) (6.3)=(1/(|K|^2|I_0|^2))sum_(z_1,z_2∈F_p)ω(z_1,z_2)|sum_(t∈K)χ((t+z_1)(t+z_2))|.
- Hölder and Weil as before; need
(6.5) sum_(z_1,z_2)ω(z_1,z_2)^2<|I|^2|J|^2|K|^2 p^(-τ) for some τ>0 (cf. (4.4)).
- Assume |I|,|J|<p; define as subsets of F_p*×F_p*
(6.6) R={(x-λ_1y,x-λ_2y):x∈I,y∈J}, T={(x_1-λ_1y_1,x_1-λ_2y_1):x_1,y_1∈I_0}, S={(s,s):s∈K}.
- (6.5) is said equivalent to
(6.7) E(R,T,S)<p^(-τ)|I|^2|J|^2|K|^2.
- Prove analogues of Lemmas 1–4 (Lemmas 12–14 below).

[p. 14] Lemma 12. Let R,T be as in (6.6). Then
(6.8) E(R,T)<exp(c log p/loglog p)|R|^2.
- Write R=union_(α≲|R|/|T|)(T+ξ_α); E(R,T)<=(|R|^2/|T|^2)max_(ξ∈F_p×F_p) E(T+ξ,T).
- Suffices:
(6.9) max_(ζ,ξ∈F_p×F_p)E(T+ζ,T+ξ)<exp(c log p/loglog p)|T|^2.
- As in Lemma 2', reduce (6.9) to ζ=ξ=0 (Lemma 13).

[p. 14] Lemma 13. Let T be as in (6.6). Then
(6.10) E(T,T)<exp(c log p/loglog p)|T|^2.
- Follows from stronger multiplicity assertion Lemma 14.

[p. 14] Lemma 14. Let T be as in (6.6). Then
(6.11) max_(ρ∈F_p*×F_p*)|{(z_1,z_2)∈T×T:ρ=z_1z_2}|<exp(c log p/loglog p).
[p. 15]
- Write z_1=(x_1-λ_1y_1,x_1-λ_2y_1), z_2=(x_2-λ_1y_2,x_2-λ_2y_2), x_1,x_2,y_1,y_2∈I_0. Count solutions of
(6.12) (x_1-λ_1y_1)(x_2-λ_1y_2)=ρ_1 mod p, (x_1-λ_2y_1)(x_2-λ_2y_2)=ρ_2 mod p.
- F⊂I_0^4 set of solution quadruples. For two members (x_1,x_2,y_1,y_2),(x'_1,x'_2,y'_1,y'_2) of F, λ_1,λ_2 are distinct roots mod p of
(6.13) (y_1y_1-y'_1y'_2)X^2+(x'_1y'_2+y'_1x'_2-x_1y_2-y_1x_2)X+(x_1x_2-x'_1x'_2)=0.
[note: y_1y_1 is printed, rather than y_1y_2.]
- By I_0 coefficients have absolute values <=(1/25)p^(1/2). Nonvanishing polynomials (6.13) proportional in F_p[X] are proportional in Z[X]; have common roots λ̃_1,λ̃_2 and conjugate ρ̃_1,ρ̃_2∈Q(λ̃_1); for all quadruples in F,
(6.14) (x_1-λ̃_1y_1)(x_2-λ̃_1y_2)=ρ̃_1, (x_1-λ̃_2y_1)(x_2-λ̃_2y_2)=ρ̃_2.
- As in Lemma 1, divisor estimate in integers of Q(λ̃_1) gives at most exp(c log p/loglog p) solutions in x_1-λ̃_1y_1,x_2-λ̃_1y_2,x_1-λ̃_2y_1,x_2-λ̃_2y_2. Since λ̃_1!=λ̃_2, these determine x_1,y_1,x_2,y_2. Hence |F|<exp(c log p/loglog p).
[note: all-zero polynomial case, split rational roots and vanishing lifted factors not separately treated.]

[p. 15] Theorem 11, Case 2, conclusion: proof of (6.7).
- Set κ=1/k in K as in Lemma 3. Let χ=χ_1χ_2 range over product characters of F_p×F_p.
- E(R,T,S)=(1/p^2)sum_χ |sum_(z∈S)χ(z)|^2|sum_(z_1∈R)χ(z_1)|^2|sum_(z_2∈T)χ(z_2)|^2.
- Hölder bounds this by (6.15)^(1/k)E(R,T)^(1-1/k), where
(6.15) (1/p^2)sum_χ |sum_(z∈S)χ(z)|^(2k)|sum_(z_1∈R)χ(z_1)|^2|sum_(z_2∈T)χ(z_2)|^2.
(6.16) E(R,T,S)<(6.15)^(1/k)exp(c log p/loglog p)|R|^(2(1-1/k)) <= Lemma 12.
- (6.15)<=(|T|^2/p^2)sum_χ |sum_(z∈S)χ(z)|^(2k)|sum_(z_1∈R)χ(z_1)|^2
    <exp(c_k log p/loglog p)(|T|^2/p^2)sum_(χ_1,χ_2)|sum_(t∈F_p)χ_1(t)χ_2(t)|^2|sum_(x∈I,y∈J)χ_1(x-λ_1y)χ_2(x-λ_2y)|^2 <= divisor bound, κ=1/k.
[p. 16]
(6.17) =exp(c log p/loglog p)|T|^2 E(R,Δ), Δ={(t,t):t∈F_p}.
- E(R,Δ) counts (x,x',y,y',t,t')∈I^2×J^2×(F_p*)^2, all factors nonzero, satisfying
(6.18) t(x-λ_1y)≡t'(x'-λ_1y') mod p, t(x-λ_2y)≡t'(x'-λ_2y') mod p.
- Rewrite tx-t'x'≡λ_1(ty-t'y')≡λ_2(ty-t'y') mod p. Since λ_1!=λ_2 mod p, tx≡t'x', ty≡t'y' mod p. Hence
(6.19) xy'≡x'y mod p.
- Quadruple count bounded by
(6.20) E(I,J)≲(log p)|I||J|, since |I|,|J|<p.
- At most p-1 choices of (t,t') per quadruple. (6.18) has at most p(log p)|I||J| solutions. Substitute in (6.17):
(6.21) (6.15)<exp(c log p/loglog p)p|R||T|^2.
- Substitute (6.21) in (6.16):
(6.22) E(R,TS)<exp(c log p/loglog p)p^(1/k)|R|^(2-1/k)|S|^(2/k).
- Text states |S|=|I_0|^2=p^(1/2), κ=1/k, |K|=p^(1/k); hence
(6.23) (6.22)=exp(c log p/loglog p)p^(2/k)(|I||J|)^(2-1/k)
    =exp(c log p/loglog p)|K|^2(|I||J|)^(2-κ).
- (6.7) follows; proves Theorem 11.
[note: (6.22) prints E(R,TS) rather than E(R,T,S) and |S|^(2/k) rather than |T|^(2/k) supplied by (6.21); text then attributes size of T to S, factor 1/10 in I_0 suppressed. Character orthogonality uses p^2 instead of (p-1)^2. (6.20) is stated for |I|,|J|<p without a short-interval size restriction or additional main term; subdivision is not detailed. Change from κ=ε/4 to κ=1/k and z_1=z_2 exceptional terms in Weil's bound not detailed.]

## Computations
[p. 2–16] No computational experiment, algorithmic search, runtime or numerical range reported. Remark 10.1 gives explicit exponents for d=2,3,4,5.

## Remarks
[p. 2] Conjectural Burgess threshold over F_p: |I|>p^ε.
[p. 3] Aim is a nontrivial estimate under the weakest possible interval-size hypothesis, not qualitative optimization. Energy estimates replace abstract sum-product theory of [C2]; the mixed energy with scalar intervals relates to multiplicative Plünnecke–Ruzsa [TV].
[p. 4] Classical applications to primitive roots and quadratic residues not developed (text refers to Theorem 1).
[p. 5] Uniform p^o(1) multiplicity bound suffices for Lemma 1's use. Remark 5.1 and Remark 10.1 retained in Proofs. No further explicit open question or proposed quantitative improvement.

## Cites
[p. 17] References invoked in the mathematical text:
- [B1] Burgess 1962: prime-field character-sum interval threshold.
- [B2] Burgess 1967: quadratic-field result for fixed quadratic equation (0.2).
- [B3] Burgess 1968: binary quadratic forms, threshold 1/3+ε.
- [C2] Chang 2008: arbitrary-basis 2/5+ε result; section 2 for Burgess procedure and moment estimate.
- [DL] Davenport and Lewis 1963: arbitrary-basis threshold n/(2(n+1)), quadratic-field threshold 1/3.
- [FI] Friedlander and Iwaniec 1993: interval multiplicative-energy estimate in Lemma 3; analogous scalar-energy estimates.
- [K] Karacuba 1970: fixed-quadratic-equation character sums.
- [TV] Tao and Vu 2006: Corollary 2.10, energy Cauchy–Schwarz; multiplicative Plünnecke–Ruzsa context.
- Weil's theorem: complete multiplicative-character sum bound underlying high moments (not separately listed in References).
- Usual uniform number-field and integer divisor bounds: invoked in Lemmas 1, 3, 7, 9, 14 and section 6, without explicit bibliographic citation.
