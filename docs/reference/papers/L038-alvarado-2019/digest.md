L038 | pp 1-40 of 40 | done

# A robust implementation for solving the S-unit equation and several applications

## Results
[p. 2] For a number field K and finite set S of its places containing all infinite places, solve the finite equation
(1) x + y = 1, x,y ∈ O_(K,S)^×.
For fixed a,b ∈ O_(K,S), ax+by=1 reduces to (1) after adjoining all primes dividing a,b to S (not the most efficient reduction). The algorithm obtains effective exponent bounds by Yu/Baker–Wüstholz, reduces by LLL when the lattice tests succeed, and sieves the resulting finite space by split primes outside S. If the lattice tests fail, the unreduced bounds are still valid; the bounded sieve can also be run to an arbitrary specified bound.

[p. 16] Lemma 4.2. B <= max{4,w,K_0,K_1}.
[p. 23] Lemma 5.4. Assume for each ℓ there exists u=u(ℓ) or C=C(ℓ) for which the hypotheses of one of Lemmas 5.1, 5.2, 5.3 hold. Then the maximum exponent B in any solution (τ_1,τ_2) of (1) satisfies (20) below.
[p. 32] Lemma 7.1. Let K be a number field and S a finite set of places containing all infinite places and at most one finite place (i.e. |S_fin|=1). Let (τ_1,τ_2) solve (1). At least one element of C(τ_1) belongs to a solution with p_ℓ infinite. [note: “at most one” and “=1” both occur in the statement.]
[p. 34] All 13 totally real cubic fields with 2 totally ramified and |Δ_K|<=2000 satisfy asymptotic Fermat, by the computed S-unit solutions and Theorem 8.1. This is ineffective in B_K.
[p. 36] Theorem 8.2. Let q be prime, 3<q<=500. All integer solutions of the cubic Ramanujan–Nagell equation (22) with k,n>0 are in Table 8.2 (below).

## Notation
[p. 5] §2.1. K ⊂ Qbar ⊂ C; d_K=[K:Q]; w=# roots of unity in K; Δ_K absolute discriminant; O_K ring of integers; e_p,f_p ramification index and residue degree of prime ideal p over its rational prime; r=rank O_K^×. S_fin={p_1,...,p_s}; S_inf={p_(s+1),...,p_(r+s+1)} all infinite places; S=S_fin ∪ S_inf, S_Q the places of Q extending to places in S. O_(K,S) the S-integers; O_(K,S)^× the S-units, rank t=r+s. ρ_0 generates torsion, ρ_1,...,ρ_t ordered basis of free part, ρ=[ρ_0,...,ρ_t]. K_f=Q(ξ) for monic irreducible f∈Z[x], f(ξ)=0. log is principal complex logarithm (argument in (-π,π]).

[p. 5] §2.2. Infinite place p with embedding σ_p: |α|_p=|σ_p(α)| for p real, |α|_p=|σ_p(α)| for p complex [note: both cases printed identically; §4.3 uses the square for a complex place]. Finite p above rational prime p: ord_p(β)=m for β∈p^m\p^(m+1) (stated on O_K^×), extend to K^×; |α|_p=p^(-f_p ord_p(α)), completion K_p. For clarity ord_p with subscript a prime ideal means its integral valuation, with rational prime its valuation on C_p (completion of Q_pbar): |α|_p=p^(-ord_p α). Embed K_p in Q_pbar using a suitable θ:K→Q_pbar and prolongation [21, §18.5]; (K_p,|.|_p) value-isomorphic to (θ(K)Q_p,|.|_p).
(2) ord_(prime ideal p) β=e_p ord_(rational p) β, β∈K_p.

[p. 6] §2.3. Weil height h(x_0:...:x_n)=(1/d_K) sum_p log(max_j |x_j|_p), n>=1, all places; h(α)=h(1:α), absolute and independent of coordinates by product formula [21, Ch.20 pp.326–327]. For α_1,...,α_n∈K, K'=Q(α_1,...,α_n), β∈K'^×,
(2.a) h'(β)=max{d_K' h(β), |log β|,1}/d_K'.

[p. 7] §2.4. Δ_1={z∈C_p:|z-1|_p<1}.
(3) log_p z= -sum_(n>=1) (1-z)^n/n, z∈Δ_1 (convergent).
(4) log_p(xy)=log_p x+log_p y on Δ_1.
(5) ord_p(log_p(1+z))=ord_p z if |z|_p<p^(-1/(p-1)).
Iwasawa extension to |z|_p=1 preserves (4) [37, II.2.4].

[p. 7] §2.5. A_(K,S)=(Z/wZ)×Z^t, Φ_ρ(a)=prod_(i=0..t) ρ_i^a_i=ρ^a isomorphism to O_(K,S)^×. Exponent vector a=(a_0,...,a_t); |a|<=B means max_(0<i<=t)|a_i|<=B (torsion coordinate excluded).
X_(K,S)={τ∈O_(K,S)^×:1-τ∈O_(K,S)^×}, E_(K,S)=Φ_ρ^(-1)(X_(K,S)). Solving (1) amounts to finding X_(K,S).
[p. 8] For a solution τ_1+τ_2=1, unique b_i∈A_(K,S):
(6) τ_i=ρ^b_i=prod_(j=0..t) ρ_j^b_(i,j), i=1,2.
B=max_(i,j)|b_(i,j)| (represent torsion by 0,...,w-1); for the bounds assume B>=max{4,w}, relabel τ_1,τ_2 so B=|b_(1,j)|, 1<=j<=t.
p_k maximizes |log |τ_1|_p| over S, p_ℓ minimizes |τ_1|_p over S (extremal place). Local constants and auxiliary notation below; S and t are reused locally in lattice formulas.

## Proofs

### §3 Bounds of Baker–Wüstholz and Yu

[p. 8] Theorem 3.1 (Yu [47, p.190]). Let n>=1, p a prime of O_K over rational prime p. Let q be the smallest rational prime other than p (q=2 unless p=2, then q=3); ζ_m=exp(2πi/m). K satisfies Yu's auxiliary condition: (i) q=2 and p^f_p ≡ 1 (mod 4), or (ii) q=2 and ζ_4∈K, or (iii) q=3 and ζ_3∈K. Suppose μ_0,...,μ_(n-1)∈K^× satisfy
(7) ord_p μ_j=0, 0<=j<=n-1.
Let b_j∈Z, Θ=prod_(j=0..n-1) μ_j^b_j !=1, B>=max{|b_0|,...,|b_(n-1)|,3}. Then ord_p(Θ-1)<C_1^* Ω log B with explicit constants below. Invoked from [47], not reproved.
- Decompose {μ_j} into disjoint a∪b, a a maximal multiplicatively independent subset (not necessarily unique).
- h_p(μ)=max{h(μ), f_p/(κ_1(n+4)d_K)}.
- Ω(n,d_K,p)=prod_(μ∈a) h(μ) * prod_(μ∈b) h_p(μ).
- Any maximal a works [47]; minimize over choices if necessary.

[p. 9] Corollary 3.2. Under Theorem 3.1's hypotheses, also suppose μ_1,...,μ_(n-1) multiplicatively independent. Set Ω'(n,d_K,p)=h_p(μ_0) prod_(j=1..n-1) h(μ_j). Then ord_p(Θ-1)<C_1^* Ω' log B.
- b is unique, either {μ_0} or empty (as stated). Ω<=Ω' in either case => theorem. [note: one can choose an independent subset containing μ_1,...,μ_(n-1); the printed claim of uniqueness need not hold for arbitrary maximal subsets.]
- Algorithm uses Ω' rather than decide independence of μ_0.

[p. 9] §3.3. Let u=ord_q w, e base of natural logarithm.
k_2=c^(1) a^(1) n^n (n+1)^(n+1)/n!.
k_3=(p^f_p/q^u)(d_K/(f_p log p))^(n+2) log(max{d_K,e}).
k_4=max{log(e^4(n+1)d_K), e_p, f_p log p}.
(8) C_1^*(n,d_K,p)=(n+1) k_2 k_3 k_4.
[p. 10] Table 3.1:
| Case | a^(1) | κ_1 |
|---|---:|---:|
| p=2 |32|40|
| p=3 |16|20|
| p>3, e_p>=2 |16|20|
| p>3, e_p=1 |8(p-1)/(p-2)|10|

Table 3.2:
| Case | c^(1) |
|---|---:|
| p=2 |160|
| p=3,d_K=1 |537|
| p=3,d_K>=2 |759|
| p=5,e_p=1 |1473|
| p=5,e_p>=2 |319|
| p>5, p≡1 (mod 4), e_p=1 |1473|
| p>5, p≡1 (mod 4), e_p>=2 |1502|
| p>5, p≡3 (mod 4), e_p=1,d_K=1 |1288|
| p>5, p≡3 (mod 4), e_p=1,d_K>=2 |1282|
| p>5, p≡3 (mod 4), e_p>=2 |2190|

[p. 10] Corollary 3.3. For this subsection suppose all hypotheses of Theorem 3.1 except Yu's auxiliary condition hold. Let K'=K(ζ_4) for q=2, K(ζ_3) for q=3; P above p, e_(P|p) relative ramification index. Then ord_p(Θ-1)<e_(P|p) C_1^*(n,d_K',P) Ω'(n,d_K',P) log B.
- ord_p α=e_(P|p) ord_P α, α∈K^× (printed relation) => ord_P μ_j=0.
- K' satisfies auxiliary condition => apply Theorem 3.1 (with Ω' as in Corollary 3.2).
- If p splits P P', either choice gives identical bound.
[note: printed valuation identity has the ramification factor in the opposite direction to the usual normalized ideal valuations; Corollary 3.3 also uses Ω' although §3.4 only explicitly assumes Theorem 3.1's hypotheses.]

[p. 11] Theorem 3.4 (Baker–Wüstholz [3, p.20]). L(z_0,...,z_t)=sum_(j=0..t) b_j z_j with b_j∈Z; B=max{|b_0|,...,|b_t|}. Let ρ_0,...,ρ_t∈Qbar\{0,1}, K'=Q(ρ_0,...,ρ_t). If B>3 and Λ=L(log ρ_0,...,log ρ_t)!=0, then
log|Λ|> -C(t,d_K') log B prod_(j=0..t) h'(ρ_j),
where C(t,d_K')=18(t+2)! (t+1)^(t+2) (32d_K')^(t+3) log(2(t+1)d_K').
- Invoked from [3]; Λ!=0 if {log ρ_i} Q-linearly independent.

[p. 11] Lemma 3.5 (Pethő–de Weger [29, Lemma 2.2]). For real a,b,h with a>=0, h>=1, b>(e^2/h)^h, let x∈R be largest solution of x=a+b(log x)^h. Then x<2^h(a^(1/h)+b^(1/h) log(h^h b))^h. Invoked, not reproved.

### §4 Initial exponent bounds

[p. 11] §4.1. Extremal-place upper bound.
[p. 12] Remark 4.1. Constants numbered consistently with Smart [35]; c_4(i), c_6(i), c_7(i),... are trivial in this application of his more general equation, so gaps intentional. Adjusting implementation to the general setting is not difficult, but discussion matches its current state.
- For U={u_1,...,u_t}⊆S, M=(log|ρ_j|_(u_i)); choose U making M invertible [15, §5.1]. (b_(1,1),...,b_(1,t))^T=M^(-1)(log|τ_1|_(u_1),...,log|τ_1|_(u_t))^T.
- ||M|| row norm of M^(-1), i.e. max_i sum_(j=1..t)|m_(i,j)| as printed. c_1=max{1,max_(U⊆S){||M||: M invertible}}. [note: displayed entries m_(i,j) originally denote M, not M^(-1).]
- B<=c_1 |log|τ_1|_(p_k)|. Set c_2=1/c_1, c_3=0.9999999 c_2/(r+s).
(9) |τ_1|_(p_ℓ)<=exp(-c_3 B) <= [35, Lemma 2].
- Need lower bound at p_ℓ to bound B, taking larger of K_0,K_1 over places. [note: §4.1 says “each possible index 1<=ℓ<=t” although S has t+1 places.]

[p. 13] §4.2. Case I: p_ℓ finite. e_ℓ,f_ℓ indices over rational p.
(10) N_(K/Q)(p_ℓ)^(-ord_(p_ℓ) τ_1)<=exp(-c_3 B) <= (9).
- Set c_5(ℓ)=c_3/(e_ℓ log N_(K/Q)(p_ℓ)).
(11) ord_(p_ℓ) τ_1>=c_3 B/log N_(K/Q)(p_ℓ)=e_ℓ c_5(ℓ) B>0 <= (10).
- ord_(p_ℓ) τ_2=0 since τ_2=1-τ_1; replace generators to meet (7) [35, pp.824–825].
- n_i=ord_(p_ℓ)ρ_i; some n_i!=0. Choose i_0 with |n_i0|=min{|n_i|:n_i!=0}, relabel i_0=t.
- For 1<=i<=t-1, μ_i=ρ_i^n_t ρ_t^(-n_i), ord_(p_ℓ)μ_i=0. They are multiplicatively independent by the free basis.
- Choose integers d_i,r_i with 0<=r_i<|n_t|, b_(2,i)=n_t d_i+r_i; |d_i|<=B. Set N=sum_(i=1..t-1)n_i r_i.

Lemma 4.1. N≡0 (mod n_t).
- sum_(i=1..t)n_i b_(2,i)=0 <= ord_(p_ℓ)(τ_2 ρ_0^(-b_(2,0)))=0.
- n_t b_(2,t)=-sum_(i=1..t-1)n_i b_(2,i)=-n_t sum_(i=1..t-1)n_i d_i -sum_(i=1..t-1)n_i r_i => n_t|N.
- Put N_0=N/n_t, μ_0=ρ_0^b_(2,0) ρ_t^(-N_0) prod_(i=1..t-1)ρ_i^r_i.
(12) τ_2=μ_0 prod_(i=1..t-1)μ_i^d_i, |d_i|<=B, ord_(p_ℓ)μ_i=0.
- Since 0<=b_(2,0)<w, 0<=r_i<|n_t|, possible μ_0 finite, computable independently of exponents and B.
[p. 14]
- For each μ_0, ord_(p_ℓ) τ_1=ord_(p_ℓ)(τ_2-1)<c'_8(ℓ,μ_0) log B <= Cor.3.2 or 3.3.
- c_8(ℓ)=max{e^2/log 2,max_(μ_0)c'_8(ℓ,μ_0)}.
(13) ord_(p_ℓ)τ_1<c_8(ℓ) log B.
- B<[c_8(ℓ)/(e_ℓ c_5(ℓ))] log B <= (11),(13).
- c_8(ℓ)/(e_ℓ c_5)>=e^2 <= c_1>=1,c_8(ℓ)>=e^2/log 2.
- B<=K_0(ℓ)=[2c_8(ℓ)/(e_ℓ c_5(ℓ))] log(c_8(ℓ)/(e_ℓ c_5)) <= Lemma 3.5 with a=0,b=c_8(ℓ)/(e_ℓ c_5(ℓ)),h=1.
- K_0=max{K_0(ℓ):p_ℓ∈S_fin}; extremal finite => B<=K_0.
- Implementation: mus, possible_mu0s recover μ_i; Yu_bound computes c_8(ℓ); K0_func computes K_0.

[p. 14] §4.3. Case II: p_ℓ infinite. |α|_(p_ℓ)=|σ_(p_ℓ)(α)|^δ(ℓ), δ(ℓ)=1 real, 2 complex. Write α^(ℓ)=σ_(p_ℓ)(α).
- c_11(ℓ)=δ(ℓ) log 4/c_3, c_13(ℓ)=c_3/δ(ℓ).
- |τ_1^(ℓ)|<=exp(-c_13(ℓ) B) <= (9).
[p. 15]
- B>=c_11(ℓ) => |τ_1^(ℓ)|<=1/4. Λ=log τ_2^(ℓ); |log z|<=2|z-1| for |z-1|<=1/4.
(14) |Λ|<=2|τ_2^(ℓ)-1|=2|τ_1^(ℓ)|<=2exp(-c_13(ℓ)B).
- ζ=exp(2πi/w), choose 0<=k<w with (ρ_0^(ℓ))^b_(2,0)=ζ^k.
(15) Λ=log((ρ_0^(ℓ))^b_(2,0) prod_(j=1..t)(ρ_j^(ℓ))^b_(2,j))=log ζ^k+sum_(j=1..t)b_(2,j)log ρ_j^(ℓ)+A 2πi=k log ζ+sum_(j=1..t)b_(2,j) log ρ_j^(ℓ)+Aw log ζ=(Aw+k)log ζ+sum_(j=1..t)b_(2,j)log ρ_j^(ℓ).
- A∈Z for principal branch; |A|<=tB, |Aw+k|<=(t+1)Bw. b'_(2,0)=Aw+k, b'_(2,j)=b_(2,j) for j>0. L'(z_0,...,z_t)=sum_(j=0..t)b'_(2,j)z_j, |Λ|=|L'(log ζ,log ρ_1^(ℓ),...,log ρ_t^(ℓ))|.
- K'=Q(ρ_0,...,ρ_t)≅Q(ζ,ρ_1^(ℓ),...,ρ_t^(ℓ)); c_14(ℓ)=C(t,d_K') prod_(j=0..t)h'(ρ_j).
- |b'_(2,j)|<=B'=(t+1)Bw, log|Λ|> -c_14(ℓ) log B'=-c_14(ℓ)log((t+1)wB) <= Theorem 3.4.
[note: h' uses the principal logarithm and is not generally invariant under embeddings; c_14 is written with unembedded ρ_j, even though Theorem 3.4 is applied to embedded generators. Also (15) absorbs the principal-branch discrepancy for log ζ^k into the integer A.]
[p. 16]
(16) 2 exp(-c_13(ℓ) B)>=|Λ|>=exp(-c_14(ℓ) log B') <= (14), Theorem 3.4.
- B<a(ℓ)+b(ℓ) log B with a(ℓ)=[log 2+c_14(ℓ)log((t+1)w)]/c_13(ℓ), b(ℓ)=c_14(ℓ)/c_13(ℓ).
- c_13(ℓ)<=1/t, c_14(ℓ)>=32^3 => a(ℓ)>=0,b(ℓ)>=e^2.
- B<c_15(ℓ)=2(a(ℓ)+b(ℓ)log b(ℓ)) provided B>=c_11(ℓ) <= Lemma 3.5.
- K_1(ℓ)=max{c_11(ℓ),c_15(ℓ)}, K_1=max{K_1(ℓ):p_ℓ infinite}; B<=K_1. K1_func computes K_1.

Lemma 4.2. B<=max{4,w,K_0,K_1}.
- B<max{4,w} already bounded; else one extremal place finite or infinite => respective bound by §4.2/§4.3.

### §5 LLL reduction

[p. 16] Integer-matrix LLL as in [12], rather than classical [24]. For lattice L⊂R^n, L*=L\{0}; y∈R^n.
[p. 17] ℓ(L,y)=min_(x∈L*)||x|| if y∈L; else min_(x∈L)||x-y||. minimal_vector returns lower bound via reduced basis, [37, Ch.V]. Keep §4 extremal place, B>=max{4,w}.

[p. 17] §5.1. Finite places.
- c_16(ℓ)=1+1/c_5(ℓ); assume B>=c_16(ℓ).
- Δ_2=log_p τ_2 ∈ K_(p_ℓ); ord_p τ_1>1 <= (11),(2),B>=c_16(ℓ).
- |τ_1|_p<p^(-1/(p-1)) => ord_p Δ_2=ord_p log_p τ_2=ord_p log_p(1-τ_1)=ord_p τ_1>1 <= (5).
- Δ_2=log_p μ_0+sum_(i=1..t-1)d_i log_p μ_i <= (4),(12).
- Choose θ with K_(p_ℓ)=Q_p(θ); D_p(θ)=ord_p Disc(θ), n=[K_(p_ℓ):Q_p]=e_ℓ f_ℓ; Δ_2=sum_(k=0..n-1) Δ_(2,k) θ^k.
(17) Δ_(2,k)=a_(0,k)+sum_(j=1..t-1)d_j a_(j,k), a_(j,k)∈Q_p, 0<=k<=n-1.
- ord_p Δ_(2,k)>=c_5(ℓ) B-D_p(θ)/2 <= Evertse [42,p.257].
[p. 18]
- c_17(ℓ)=min{ord_p a_(j,k):1<=j<=t-1,0<=k<=n-1}; c_18(ℓ)=c_17(ℓ)+D_p(θ)/2; choose λ∈Q_p with ord_p λ=c_17(ℓ).
- If c_17(ℓ)>ord_p a_(0,k) for some k: ord_p Δ_(2,k)=ord_p a_(0,k)<c_17(ℓ) => B<c_18(ℓ)/c_5(ℓ).
- Else c_17(ℓ)<=min{ord_p a_(0,k):0<=k<=n-1}. κ_(j,k)=a_(j,k)/λ ∈ Z_p for all j,k.
- Δ_(2,k)/λ=κ_(0,k)+sum_(j=1..t-1)d_j κ_(j,k); ord_p(Δ_(2,k)/λ)>=c_5(ℓ)B-c_18(ℓ).
- For a∈Z_p,z positive integer, a^(z) unique integer between 0 and p^z congruent a mod p^z.
- For u positive integer, L generated by columns of integer (t+n-1)×(t+n-1) block matrix
$ \begin{pmatrix} I_{t-1}&0\\(\kappa^{(u)}_{j,k})_{k=0,\ldots,n-1;\ j=1,\ldots,t-1}&p^u I_n\end{pmatrix} $.
- y=(0,...,0,-κ_(0,0)^(u),...,-κ_(0,n-1)^(u))^T ∈ Z^(t+n-1).
- K_0^LLL(ℓ)=max{4,w,(u+c_18(ℓ))/c_5(ℓ),c_16(ℓ)}.

Lemma 5.1. If ℓ(L,y)>sqrt(t-1) K_0, then B<K_0^LLL(ℓ). Restatement of [35,Lemma 5] (s_d there=t-1); no separate proof given.

[p. 19] Implementation and precision.
- p_adic_LLL_bound uses log_p and embedding_to_Kp to compute a_(j,k) to precision M (stored pairs of integers mod p^M). Need M>u, and shifting by λ requires c_17(ℓ) extra digits; check M>u+c_17(k) as printed, increase precision and repeat if false. [note: c_17 defined with ℓ, not k.]
- log_p based on [37,p.30]. Let ω_1,...,ω_n∈K a Q_p-basis of K_p, α∈K, β=log_p α=sum_j b_j ω_j. Need rational approximations b̃_j close in |.|_p individually, not merely β̃∈K close to β at prime ideal p.
- If p splits and α has negative valuation at another p'|p, (3) used for β̃ diverges there, so coefficients need not converge p-adically.
- Choose η∈K with ord_(p')η>=0 for all p'|p, ord_(p')(ηα)>=0, ord_p(ηα)=ord_p η=0 (last p is the prime ideal).
- log_p α=log_p(ηα)-log_p η; evaluating the difference avoids divergence at p' and provides coefficient-wise approximations.
- p_adic_LLL_bound_one_prime seeks u satisfying Lemma 5.1. The lemma needs extremality and a known K_0>=c_16(ℓ); replace K_0 by improved K_0^LLL(ℓ), repeat until no further improvement.
[p. 20] K_0^LLL=max{K_0^LLL(ℓ):p_ℓ∈S_fin}.

[p. 20] §5.2. Non-real infinite place. Set κ_0=log ζ; κ_j=log ρ_j^(ℓ), j>0. Λ=sum_(j=0..t)b'_(2,j) κ_j. |b'_(2,0)|<=(t+1)Bw, |b'_(2,j)|<=B, 1<=j<=t.
- σ=1 if all κ_j purely imaginary, otherwise 0. S=(t-1+σ)K_1^2, T=(1/sqrt(2))^(1+σ)(t+w+tw)K_1.
- If not all purely imaginary, relabel κ_1,...,κ_t so Re κ_t!=0. a_tt=[C Re κ_t] if Re κ_t!=0, 1 otherwise. [.] denotes rounding as used in the proof.
(18) $A=\begin{pmatrix}I_{t-1}&0&0\\ [C\Re\kappa_1]\ \cdots\ [C\Re\kappa_{t-1}]&a_{tt}&0\\ [C\Im\kappa_1]\ \cdots\ [C\Im\kappa_{t-1}]&[C\Im\kappa_t]&[C\,2\pi/w]\end{pmatrix}$, integer (t+1)×(t+1).
[p. 21]
- If all κ_j purely imaginary, upper-left t×t block I_t. L generated by columns of A, m_L>0 lower bound for ℓ(L,0).
- K_1^LLL(ℓ)=max{4,w, (1/c_13(ℓ)) log(2C/(sqrt(m_L^2-S)-T))}.

Lemma 5.2. Suppose p_ℓ non-real infinite. With above notation, if C chosen so m_L^2>T^2+S, then B<=K_1^LLL(ℓ).
- It suffices to establish
(19) sqrt(m_L^2-S)-T<=2C exp(-c_13(ℓ)B)
and isolate B.
- Case σ=0: Φ_1=sum_(j=1..t)b'_(2,j)[C Re κ_j], Φ_2=b'_(2,0)[C 2π/w]+sum_(j=1..t)b'_(2,j)[C Im κ_j].
- |CΛ-(Φ_1+iΦ_2)|<=T <= rounding errors and bounds on b'.
- |Φ_1+iΦ_2|<=T+|CΛ|<=T+2C exp(-c_13(ℓ)B) <= (16).
- y=(b'_(2,1),...,b'_(2,t-1),Φ_1,Φ_2)^T∈L, |y|>=m_L.
- m_L^2<=|y|^2=sum_(j=1..t-1)(b'_(2,j))^2+Φ_1^2+Φ_2^2<=(t-1)K_1^2+|Φ_1+iΦ_2|^2<=S+(T+2C exp(-c_13(ℓ)B))^2 => (19).
[p. 22]
- Case σ=1: Φ=b'_(2,0)[C 2π/w]+sum_(j=1..t)b'_(2,j)[C Im κ_j].
- |CΛ-iΦ|<=T => |Φ|<=T+|CΛ|<=T+2C exp(-c_13(ℓ)B) <= (16).
- y=(b'_(2,1),...,b'_(2,t),Φ)^T∈L, |y|>=m_L.
- m_L^2<=|y|^2=sum_(j=1..t)(b'_(2,j))^2+Φ^2<=tK_1^2+|Φ|^2<=S+(T+2C exp(-c_13(ℓ)B))^2 => (19).
[note: the argument invokes (16), obtained with the threshold B>=c_11(ℓ) in §4.3, which is not stated again in Lemmas 5.2–5.3.]

[p. 22] §5.3. Real place. Replace ρ_j by -ρ_j as needed to make ρ_j^(ℓ)>0, 1<=j<=t. w=2, 0<=b_(2,0)<=1; κ_0=πi, κ_j=log ρ_j^(ℓ)∈R, 1<=j<=t. Λ=sum_(j=0..t)b_(2,j)κ_j (no branch adjustment). S=(t-1)K_1^2, T=(tK_1+1)/2. L from (18); same formula K_1^LLL(ℓ)=max{4,w,(1/c_13(ℓ)) log(2C/(sqrt(m_L^2-S)-T))}.
[p. 23] Lemma 5.3. Suppose p_ℓ real infinite. With above notation and definitions, if C chosen so m_L^2>T^2+S, then B<=K_1^LLL(ℓ).
- Φ_1=sum_(j=1..t)b_(2,j)[Cκ_j], Φ_2=b_(2,0)[Cπ].
- |CΛ-Φ_1-iΦ_2|<=T, y=(b_(2,1),...,b_(2,t-1),Φ_1,Φ_2)^T∈L.
- |b_(2,j)|<=B for j>0 and |b_(2,0)|<=1 => Lemma 5.2 proof applies, gives (19) and bound.

[p. 23] §5.4. minimal_vector computes bound m_L^2. cx_LLL_bound chooses C, adjusts to meet m_L^2>T^2+S (S,T depend on place); increase precision until rounding of A is assured. Repeated application as for finite places, stopping when no further improvement. K_1^LLL=max{K_1^LLL(ℓ):p_ℓ∈S_inf}.
Lemma 5.4. Assume for each ℓ a value u=u(ℓ) or C=C(ℓ) exists for which hypotheses of one of Lemmas 5.1, 5.2, 5.3 are met. Then maximum exponent B appearing in any solution (τ_1,τ_2) of (1) satisfies
(20) B<=K^LLL=max{K_0^LLL,K_1^LLL}.
[p. 24]
- Empty solution set: nothing to show. Otherwise finite solutions; choose one maximizing B=|a_i|, one place p_ℓ extremal.
- If finite, B<=max{4,w,K_0(ℓ)} <= Yu corollaries and §4.2; if infinite, B<=max{4,w,K_1(ℓ)} <= Baker–Wüstholz and §4.3.
- Each extremal-place bound can be reduced if lattice tests succeed; assumed for all ℓ => (20).
- Existence of successful u,C unproved. Without success only very large linear-form bounds are assured; §6 can still enumerate all solutions satisfying |a_i|<=any prescribed B_0.

### §6 Further reducing the search space: sieving

[p. 24] §6.1. Let m>0; A_(K,S,m)=(Z/wZ)×(Z/mZ)^t. π_m:A_(K,S)→A_(K,S,m) reduces the free coordinates, identity on torsion. For a∈A_(K,S), b is its complement if ρ^a+ρ^b=1; unique when it exists, exactly for a∈E_(K,S).
[p. 25] Problem 6.1. Find a small Y_(K,S) with E_(K,S)⊆Y_(K,S)⊆A_(K,S). Then search Y_(K,S) (with exponent bound).
- Rational prime q avoids S iff q∉p for all ideals p∈S. If q splits completely, q_0,...,q_(d_K-1) prime ideals above q; F_(q_j)≅F_q.
- For τ∈O_(K,S), rfv_q(τ)=(τ+q_0,...,τ+q_(d_K-1))∈prod_(j=0..d_K-1)F_(q_j); fix ordering of q_j.
[p. 26]
- Exact rows: 1→O_(K,S)^×∩(1+q O_(K,S))→O_(K,S)^×→rfv_q(O_(K,S)^×)→1, the last nontrivial group in prod_j F_(q_j)^×. Also 0→{0}×((q-1)Z)^t→A_(K,S)→A_(K,S,q-1)→0. Φ_ρ maps the middle groups isomorphically and maps the left exponent subgroup into (O_(K,S)^×)^(q-1)⊆kernel of rfv_q.
- Any lifts a',a'' of a∈A_(K,S,q-1) differ by a multiple of q-1 in free coordinates and by zero in torsion. Their S-units differ by a (q-1)th power => same residue vectors. Thus rfv_q(a)=rfv_q(Φ_ρ(a')) well-defined map into prod_j F_(q_j)^×.

Lemma 6.1. Suppose τ∈X_(K,S), η=1-τ. Then (a) rfv_q τ+rfv_q η=(1,1,...,1)∈prod_j F_(q_j); (b) rfv_q τ∈prod_j F_(q_j)^×; (c) no entry of rfv_q τ is 1.
- (a) τ+η=1 mod every q_j.
- (b) q avoids S => τ∉q_j for all j.
- (c) (b) for η as well as τ, together with (a).
- For a∈A_(K,S,q-1), b in same group is (q-1)-complement iff rfv_q(a)+rfv_q(b)=(1,...,1). Necessary, not sufficient, for lift to solution; b need not be unique. E_(K,S)(q-1)={a∈A_(K,S,q-1):a has a (q-1)-complement}.

[p. 27] §6.2. Choose Q=[q_0,...,q_(k-1)] split completely in K, avoiding S, lcm(q_0-1,...,q_(k-1)-1)>=2B+1.
- Each true exponent vector reduces into E_(K,S)(q_i-1) for every i; given a_i in each set, at most one joint lift a with |a|<=B (congruences and lcm condition).
- π_Q=prod_i π_(q_i-1):A_(K,S)→prod_i A_(K,S,q_i-1).
- E_(K,S)⊆π_Q^(-1)(prod_i E_(K,S)(q_i-1)). Seek subsets Y_i⊆E_(K,S)(q_i-1) retaining
(21) E_(K,S)⊆π_Q^(-1)(prod_i Y_i).
- a_i∈Y_i,a_j∈Y_j (i!=j) compatible iff some a∈A_(K,S) reduces to both. Any true exponent vector gives compatible pairs.
- Complement compatible iff a_i,a_j compatible and there exist b_i∈Y_i,b_j∈Y_j respectively (q_i-1)- and (q_j-1)-complements of a_i,a_j, with b_i,b_j compatible.

Lemma 6.2. Suppose Y_i⊆E_(K,S)(q_i-1) satisfy (21); a_i∈Y_i. Set Y'_j=Y_j for j!=i, Y_i\{a_i} for j=i. If some j!=i has no vectors in Y_j complement compatible to a_i, then E_(K,S)⊆π_Q^(-1)(prod_i Y'_i).
[p. 28]
- Assume for contradiction a∈E_(K,S), π_(q_i-1)(a)=a_i. Unique b∈E_(K,S) with Φ_ρ(a)+Φ_ρ(b)=1.
- a_j=π_(q_j-1)(a), b_i=π_(q_i-1)(b), b_j=π_(q_j-1)(b) in corresponding Y sets by (21).
- a_i,a_j compatible by definition; complements b_i,b_j compatible since lifts from b, contrary to no complement compatibility.
- Thus removing a_i loses no true solution.

Sieve (fixed K,S and computed generators).
- Input Q=[q_0,...,q_(k-1)]; output Y_0,...,Y_(k-1) satisfying (21).
- Initialize Y_i=E_(K,S)(q_i-1) for all i.
- Loop i∈{0,...,k-1}, a_i∈Y_i: remove a_i if no (q_i-1)-complement in Y_i; for every j∈{0,...,i-1,i+1,...,k-1} remove a_i if no complement compatible a_j∈Y_j.
- Repeat loop if any deletion occurred; otherwise stop. Lemma 6.2 and necessity of complements ensure (21).
- Exhaustively search π_Q^(-1)(prod_i Y_i) subject to the known exponent bound; joint bounded lifts unique, test (1). [note: last sentence of paper omits explicit boundedness; earlier lcm condition concerns bounded lifts.]

### §7 Experimental observations and computational choices

[p. 29] sieve_below_bound(K,S,B) returns all solutions with exponents bounded by B. Three strategies: simple exhaustion, sieve at primes outside S (implemented §6), or sieve modulo powers of primes in S (not implemented generally here).
[p. 30] Naïve pair search: |A_(K,S)|^2=w^2(2B+1)^(2t), complexity O(w^2(2B+1)^(2t)). Check whether 1-τ_1 is an S-unit for each τ_1: O(w(2B+1)^t) if check constant-time for fixed K,S. [note: |A_(K,S)|^2 here means the size of its bounded portion squared, not the infinite module.]
[p. 30] §7.2. K in collection Kcal of 85 fields, 1<=[K:Q]<=5, Δ_K=±2^a 3^b. For N∈Z, S_fin,K,N={p⊆O_K:p|N}, S_K,N=S_fin,K,N∪S_inf. B_1(K),B_2(K) finite- and infinite-extremal bounds of §5 for S=S_K,2.
[p. 32]
- From solution (τ_1,τ_2), (1/τ_1,-τ_2/τ_1) and (1/τ_2,-τ_1/τ_2) are solutions. Cycle
C(τ_1)={τ_1,1-τ_1,1/τ_1,1-1/τ_1,1/(1-τ_1),1-1/(1-τ_1)}.
Lemma 7.1. Let K be a number field, S a finite set of places containing all infinite places and at most one finite place (i.e. |S_fin|=1); let (τ_1,τ_2) solve (1) over K. At least one element of C(τ_1) belongs to a solution with p_ℓ infinite.
- Restatement of [26,Lemma 6.3], proof not given here.
- One representative per cycle has exponent vector bounded by B_2(K); recover whole cycle even when others exceed this bound.
- For S=S_K,p, when p ramifies, |S_fin|=1 is stated equivalent to p totally ramified. [note: uniqueness of a prime above p and ramification alone do not generally imply total ramification if residue degree>1.]
- Relative size of pair search spaces R(K)=w^2(2B_1(K)+1)^(2t)/(w^2(2B_2(K)+1)^(2t)≈(B_1(K)/B_2(K))^(2t).

### §8 Applications

[p. 33] §8.1. For K/Q, consider Fermat equation C_p:a^p+b^p+c^p=0, (a,b,c)∈K^3, abc!=0, p>3 prime. For fixed p, C_p(K) finite by Faltings (projective points understood). Finiteness of union_p C_p(K) stated equivalent to emptiness for sufficiently large p. K satisfies asymptotic Fermat if exists B_K such that p>B_K => C_p(K)=empty.
[note: finiteness requires projectivizing the homogeneous equation; the stated equivalence with finiteness of the union is not justified in the paper.]
[p. 34] For K totally real let S={nonzero prime ideals p of O_K dividing 2}, T={p∈S:f_p=1}; infinite places implicit for S-units.
Theorem 8.1 (Freitas–Siksek). Let K/Q be a totally real number field with either [K:Q] odd or T nonempty. Suppose for every solution (τ_1,τ_2) to (1) some p∈T satisfies max{|ord_p τ_1|,|ord_p τ_2|}<=4 ord_p(2). Then K satisfies asymptotic Fermat.
- Invoked from [16]; given Fermat solution, construct elliptic curve E/K related to Frey curve with arithmetically constrained j-invariant; λ-invariants of E arise from S-unit solutions and determine j. Delicate analysis of constraints yields the criterion. [omitted: details of external Freitas–Siksek proof, not supplied in paper, p.34.]
Remark 8.1. Freitas–Siksek's result actually stronger, additional conditions force asymptotic Fermat; Şengün–Siksek [33] give similar criteria for arbitrary number fields. Above formulation sufficient here.
- Kcal_X=totally real cubic fields where 2 totally ramified, |Δ_K|<=X.
[p. 35]
- Kcal_2000 has 13 fields, Table 8.1. Since 2 totally ramified, |S_fin|=1 => Lemma 7.1: each cycle has solution τ_i=ρ^a_i with |a_i|<=K_1^LLL; recover remaining solutions by cycle.
- Compute all solutions and test Theorem 8.1's condition, verified for each K∈Kcal_2000 => asymptotic Fermat. Ineffective since theorem does not provide B_K.

[p. 36] §8.2. General Ramanujan–Nagell Ax^2+B=C^n, A,B,C∈Z; cubic variant f(x)=C^n, f∈Z[x], C∈Z. Consider
(22) x^3+3^k=q^n, q>3 prime, n,k>0.
Theorem 8.2. Let q be prime with 3<q<=500. All integer solutions of (22) with k,n>0 are listed in Table 8.2.
- Let K splitting field of f(x)=x^3+3, unramified outside {3,inf}, class number 1, totally ramified at 3. p=π O_K unique prime above 3. S=all places over 3,q,inf.
[p. 37]
- For solution (q,x,k,n), β root of f, ζ primitive cube root of unity; α_i=x+ζ^i β^k, a_i=α_i O_K, 0<=i<=2.
- α_0α_1α_2=q^n, a_0a_1a_2=q^n O_K (as printed).
- For i!=j, α_i-α_j=ζ^i(1-ζ^(i-j))β^k∈p^(2k+3) (as printed).
- ord_p α_i=0 since (3,q)=1. a_i pairwise coprime. For q ideal dividing q O_K, exactly one a_i divisible by q, ord_q α_i=n.
- Choose i'∈{0,1,2} with ord_q α_i'=n for some q|q; j'!=i'. τ_1=α_i'/(α_i'-α_j'), τ_2=-α_j'/(α_i'-α_j').
- (τ_1,τ_2) solves S-unit equation, ord_q τ_1=n for some q|q. Choose root of unity ρ_0 and free basis ρ_1,...,ρ_t; τ_i=prod_(j=0..t)ρ_j^b_(i,j), b_(i,j)∈Z, bound |b_(i,j)|<=B.
- c_3=sum_(j=1..t)|ord_p ρ_j|; c_q (prime ideal)=sum_(j=1..t)|ord_q ρ_j|; c_q (rational prime)=max{c_q (prime ideal):q|q}.
- |2k+3|<=c_3 B, |n|<=c_q (printed).
- Exhaust these bounds => Table 8.2.
[note: multiple apparent errors in printed proof: with β^3=-3, product of α_i is x^3+(-3)^k, not x^3+3^k for odd k; displayed difference has ζ^i(1-ζ^(i-j)) rather than ζ^i(1-ζ^(j-i)); final n inequality lacks B despite the exponent bound |b_(i,j)|<=B. No correction made.]
- Final observation: choose generators so c_3=c_q=1. For q_1,...,q_g above q, PID O_K gives λ_i with q_i=λ_i O_K. ξ_1,ξ_2 free basis of O_K^×; ρ=[ρ_0,ξ_1,ξ_2,π,λ_1,...,λ_g] gives c_3=c_q=1.
- Method also works for x^3+p^k=q^n, p,q distinct odd primes; similar proof stated. More general q=2 case in [5].

## Computations
[p. 3] Python package for SageMath [32] computes (1) for arbitrary K and finite S_fin; impractical for large [K:Q] or |S| but no theoretical obstruction. Claimed first publicly available implementation over fields other than Q at time of writing. Authors report explicit bounds for fields ramified only above a subset of {2,3}, [K:Q]<=5, S_fin⊆{p:p|6}, and improvement of previously known bounds related to a class of genus 2 curves over Q with good reduction away from 3. [omitted: individual exponent-bound data, not tabulated in paper, pp.3–4,31.]

[p. 29] K_g, g=x^3-3x+1, S_fin={p:p|2}: provable LLL bound 101, all actual solutions satisfy bound 5; sieve_below_bound(K,S,5) <2 s.
[p. 30] Table 7.1. sieve_below_bound(K,S,40), S_fin primes above 3, all LLL bounds <40 => complete solutions. Paid CoCalc account, late 2018.
| g(x) | t | w | N (distinct solutions) | time (s) |
|---|---:|---:|---:|---:|
| x^4-x^2+1 |2|12|16|1.16|
| x^4+9 |2|4|0|2.06|
| x^4+12x^2+18 |2|2|0|64.|

[p. 31] For all 85 fields Kcal (defined §7.2), N∈{2,3,6}, computed LLL finite and infinite extremal bounds for S_K,N. Complete bound data available by email to Malmskog or Rasmussen. For S_K,2, root discriminants range 1.74–26.56; B_1 usually >B_2, on average by factor ≈3.00. Figure 1 plots both in increasing Δ_K^(1/d_K) order. [omitted: individual plotted point heights, p.31.]
[p. 32] For S_K,2, Lemma 7.1 applies in 72 of 85 fields; can use B_2 rather than max(B_1,B_2). Figure 2 plots R(K) for these 72 fields against root discriminant, p.33. [omitted: individual plotted point heights, p.33.]

[p. 35] Table 8.1. All fields Kcal_2000; minimal polynomial f_K, Δ_K, K_1^LLL, N(S,K) number of distinct unordered S-unit solutions (τ_1,τ_2); (-1,2) and (1/2,1/2) counted in every field. Verified criterion Theorem 8.1 for all fields; no runtimes stated.
| f_K | Δ_K | K_1^LLL | N(S,K) |
|---|---|---:|---:|
| x^3-x^2-3x+1 |2^2·37|225|53|
| x^3-x^2-5x-1 |2^2·101|175|11|
| x^3-x^2-5x+3 |2^2·3·47|156|5|
| x^3-6x-2 |2^2·3^3·7|161|5|
| x^3-x^2-7x-3 |2^2·197|156|8|
| x^3-8x-6 |2^2·269|176|8|
| x^3-10x-10 |2^2·5^2·13|156|8|
| x^3-x^2-7x+5 |2^2·349|199|8|
| x^3-x^2-9x-5 |2^2·373|162|8|
| x^3-x^2-7x+1 |2^2·3·127|180|2|
| x^3-x^2-9x+11 |2^2·389|198|8|
| x^3-12x-14 |2^2·3^4·5|164|2|
| x^3-8x-2 |2^2·5·97|176|5|
[omitted: individual S-unit solutions and per-field valuation checks; paper gives counts and asserts verification rather than lists, p.35.]

[p. 36] Table 8.2. Solutions to (22), primes 3<q<=500, k,n>0. Exhaustion after §8.2's bounds; no explicit B by q or runtime supplied.
| q | x | k | n |
|---:|---:|---:|---:|
|11|2|1|1|
|17|-4|4|1|
|17|2|2|1|
|19|-2|3|1|
|67|4|1|1|
|73|-2|4|1|
|73|4|2|1|
|89|2|4|1|
|179|-4|5|1|
|251|2|5|1|
|307|4|5|1|

## Remarks
[p. 2] No proof de Weger's LLL reduction always makes the linear-logarithm bounds practical; succeeds in practice. In failure case the absolute bounds remain but full exhaustion may be infeasible.
[p. 12] Remark 4.1: more general unit equation implementation possible; see §4.1 above.
[p. 29] Future work: implement sieve modulo powers of primes in S, initiated over Q by de Weger [12]; generalized for Thue/Thue–Mahler [40–42], full generalization [43,38], simplified [15], special-case implementations [23,6,30].
[p. 30] Cost of sieve varies substantially even for fixed degree/rank and is sensitive to choices and ordering of Q. Sometimes brute force faster; predict difficult cases or use third sieve method. Minimize LLL bound for either.
[p. 34] Remark 8.1: stronger criteria for asymptotic Fermat and extensions to arbitrary number fields [16,33]; application ineffective for B_K.
[p. 37] Generalization to distinct odd p,q stated in §8.2; PID generator choice reduces valuation constants.

## Cites
[p. 37–40] Argument references (original numbering).
[3] Baker–Wüstholz 1993: explicit complex logarithmic form bound, Theorem 3.4, p.20 of reference.
[5] Bauer–Bennett 2018: more general cubic Ramanujan–Nagell case q=2.
[6] Bennett–Gherga–Rechnitzer 2019: special-case implementation of alternative sieve.
[12] de Weger 1987: integer lattice basis reduction, approach to S-unit equation over Q, sieve modulo powers of primes in S.
[13] de Weger 1988; [14] de Weger 1989: lattice-reduction algorithms for exponential Diophantine equations.
[15] Evertse–Győry 2015: unit equation background; invertibility of logarithmic matrix §5.1 of reference; alternative sieve.
[16] Freitas–Siksek 2015: asymptotic Fermat criterion, Theorem 8.1.
[18] Győry 1979: effective exponent bounds for unit equations.
[21] Hasse 2002: prolongation theorem §18.5; product formula Ch.20 pp.326–327.
[23] Koutsianas 2017: elliptic curves with prescribed bad reduction; alternative sieve.
[24] Lenstra–Lenstra–Lovász 1982: classical LLL.
[26] Malmskog–Rasmussen 2016: solution-cycle result Lemma 6.3, restated as Lemma 7.1.
[29] Pethő–de Weger 1986: Lemma 2.2 on x=a+b(log x)^h (Lemma 3.5).
[30] von Känel–Matschke 2016: modularity methods and special-case sieve.
[32] Sage Developers 2018: SageMath version 8.4.
[33] Şengün–Siksek 2018: similar asymptotic Fermat criteria for arbitrary number fields.
[35] Smart 1995: numbering/constants, Lemma 2 extremal-place bound; pp.824–825 generator replacement; Lemma 5 finite-place LLL; split-prime sieve.
[36] Smart 1997: genus 2 curves with good reduction away from 2, sieve context.
[37] Smart 1998: extension of log_p II.2.4; log_p implementation p.30; reduced lattice bound Ch.V; complex reduction Lemma VI.2.
[38] Smart 1999: improved enumeration/sieve for small solutions.
[40] Tzanakis–de Weger 1989; [41] Tzanakis–de Weger 1991: Thue and Thue–Mahler sieve methods, attribution of sieve approach.
[42] Tzanakis–de Weger 1992: p-adic coefficient valuation estimate due to Evertse, p.257, and alternative sieve.
[43] Wildanger 2000: sieve of bounded search spaces, generalization to arbitrary fields.
[47] Yu 2007: p-adic logarithmic form bound p.190, modified heights, constants in §3.
