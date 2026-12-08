L123 | pp 1-33 of 33 | done
# Conditional estimates

## Results

[p. 1] 13.1 Estimates for primes

**Theorem 13.1.** Assume RH. For x >= 2,
(13.2) ψ(x) = x + O(x^(1/2)(log x)^2).
(13.3) ϑ(x) = x + O(x^(1/2)(log x)^2).
(13.4) π(x) = li(x) + O(x^(1/2) log x).

[p. 2] **Theorem 13.2.** Assume RH.
(13.9) ϑ(x) = ψ(x) − x^(1/2) + O(x^(1/3)).
(13.10) π(x) − li(x) = (ϑ(x) − x)/log x + O(x^(1/2)/(log x)^2).

[p. 3] **Theorem 13.3 (Cramér).** There is C > 0 such that, if RH holds, for every x >= 2 the interval (x, x+C x^(1/2) log x) contains at least x^(1/2) primes.

[p. 4] **Conjecture 13.4.** For 2 <= h <= x, ψ(x+h)−ψ(x) = h + O_ε(h^(1/2)x^ε).

[p. 5] **Theorem 13.5.** Assume RH. For X >= 2, int_X^(2X) (ψ(x)−x)^2 dx ≪ X^2.

[p. 6] **Theorem 13.6.** Assume RH and define f by (13.17). lim_(U->inf) (1/U) int_0^U |f(u)|^2 du = sum_(distinct γ) m_ρ^2/|ρ|^2, where m_ρ is the multiplicity of ρ.

[p. 7] **Theorem 13.7.** Given q, suppose GRH holds for all L-functions modulo q. For x >= 2,
(13.19) ψ(x,χ) = E_0(χ)x + O(x^(1/2)(log x)(log qx)).
(13.20) ϑ(x,χ) = E_0(χ)x + O(x^(1/2)(log x)(log qx)).
(13.21) π(x,χ) = E_0(χ)li(x) + O(x^(1/2) log qx).
Here E_0(χ)=1 for χ=χ_0, 0 otherwise.

[p. 8] **Corollary 13.8.** Given q, assume GRH for all L-functions modulo q and (a,q)=1. For x >= 2,
(13.22) ψ(x;q,a) = x/φ(q) + O(x^(1/2)(log x)^2).
(13.23) ϑ(x;q,a) = x/φ(q) + O(x^(1/2)(log x)^2).
(13.24) π(x;q,a) = li(x)/φ(q) + O(x^(1/2) log x).

**Conjecture 13.9.** If (a,q)=1 and q <= x, then ψ(x;q,a) = x/φ(q) + O_ε(x^(1/2+ε)/q^(1/2)).

[p. 9] **Corollary 13.10.** Assume GRH for all L-functions modulo q. If 2 <= q <= x, then sum_(1<=a<=q,(a,q)=1) (ψ(x;q,a)−x/φ(q))^2 ≪ x(log x)^4.

**Theorem 13.11.** Let χ be non-principal modulo q; assume L(s,χ)!=0 for σ>1/2. Then n(χ) ≪ (log q)^2.

[p. 10] **Theorem 13.12.** Let χ be non-principal modulo q. Choose 1/log q <= δ <= 1/2 so that L(s,χ)!=0 for 1−δ<σ<1, 0<|t|<=δ^2 log q. Then n(χ) < (Aδ log q)^(1/δ) for a suitable absolute A.

[p. 15] 13.2 Estimates for the zeta function

[p. 16] **Theorem 13.13.** Assume RH.
(13.36) |ζ'/ζ(s)| <= sum_(n<=(log τ)^2) Λ(n)/n^σ + O((log τ)^(2−2σ)),
uniformly for 1/2+1/loglog τ <= σ <= 3/2, |t|>=1.

[p. 17] **Corollary 13.14.** Assume RH. ζ'/ζ(s) ≪ ((log τ)^(2−2σ)+1) min(1/|σ−1|,loglog τ), uniformly for 1/2+1/loglog τ <= σ <= 3/2, |t|>=1.

**Corollary 13.15.** Assume RH.
(13.40) |log ζ(s)| <= sum_(n<=(log τ)^2) Λ(n)/(n^σ log n) + O((log τ)^(2−2σ)/loglog τ),
uniformly for 1/2+1/loglog τ <= σ <= 3/2, |t|>=1.

[p. 18] **Corollary 13.16.** Assume RH, |t|>=1.
(13.42) |log ζ(s)| <= log(1/(σ−1))+O(σ−1) for 1+1/loglog τ <= σ <= 3/2.
(13.43) |log ζ(s)| <= logloglog τ+O(1) for 1−1/loglog τ <= σ <= 1+1/loglog τ.
(13.44) |log ζ(s)| <= log(1/(1−σ))+O((log τ)^(2−2σ)/((1−σ)loglog τ)) for 1/2+1/loglog τ <= σ <= 1−1/loglog τ.

[p. 20] **Corollary 13.17.** Assume RH. |ζ(1+it)| <= 2e^C_0 loglog τ + O(1).

**Theorem 13.18.** Assume RH. There is an absolute C>0 such that |ζ(s)| < exp(C log τ/loglog τ), uniformly for σ>=1/2, |t|>=1.

[p. 21] **Lemma 13.19.** Assume RH. For T>=4, N(T+1/loglog T)−N(T) ≪ log T/loglog T.

**Lemma 13.20.** Assume RH. If |σ−1/2| <= 1/loglog τ, then ζ'/ζ(s) = sum_(ρ: |γ−t|<=1/loglog τ) 1/(s−ρ) + O(log τ).

[p. 22] **Theorem 13.21.** Assume RH. arg ζ(s) ≪ log τ/loglog τ, uniformly for σ>=1/2, |t|>=1.

**Theorem 13.22.** Assume RH. There is an absolute C such that for every T>=4 there is t in [T,T+1] with |ζ(s)| >= exp(−C log T/loglog T) uniformly for −1<=σ<=2.

[p. 24] **Theorem 13.23.** Assume RH. There is C>0 such that if |t|>=1 then
- 1/|ζ(s)| <= exp(C log τ/loglog τ) for σ>=1/2+1/loglog τ;
- 1/|ζ(s)| <= exp((C log τ/loglog τ) log(e/((σ−1/2)loglog τ))) for 1/2<σ<=1/2+1/loglog τ.

**Theorem 13.24.** Assume RH. There is an absolute C>0 such that M(x) ≪ x^(1/2) exp(C log x/loglog x) for x>=4.

## Notation

[p. 1] s=σ+it; ρ=β+iγ nontrivial zero of ζ or of L(s,χ) as appropriate, counted with multiplicity unless distinct γ specified. RH: Riemann hypothesis; GRH: generalized RH for indicated L-functions; LH: Lindelöf hypothesis. Λ von Mangoldt function; ψ(x)=sum_(n<=x)Λ(n), ψ_0 its half-weight version at jumps; ϑ(x)=sum_(p<=x)log p; π(x)=sum_(p<=x)1; li logarithmic integral. χ_0 principal character modulo q; χ' primitive inducing χ (mod d | q); E_0(χ) indicator of χ_0; twisted counting functions ψ(x,χ),ϑ(x,χ),π(x,χ) insert χ at summands, and ψ(x;q,a),ϑ(x;q,a),π(x;q,a) restrict to a mod q. φ Euler totient.
[p. 2] (13.6) ψ_1(x)=sum_(n<=x)(x−n)Λ(n).
[p. 6] (13.17) f(u)=(ψ(e^u)−e^u)/e^(u/2); m_ρ multiplicity of ρ.
[p. 9] n(χ)=least positive n with χ(n)!=1 and χ(n)!=0.
[p. 11] κ is parity parameter of χ in the trivial-zero term; n(R;0,χ) is the local zero count in the cited earlier theorems.
[p. 15] τ is the chapter's height parameter (inherited from earlier chapters); Re, Im real and imaginary parts; C_0 Euler's constant; N(T) zero-counting function; ξ completed zeta function.
[p. 21] arg ζ(σ+it) is obtained by continuous variation from +inf+it, argument 0, on the horizontal ray when t is not a zero ordinate. At a zero ordinate use the mean of the upper and lower limiting arguments.
[p. 23] M(x)=sum_(n<=x) μ(n), μ Möbius function.
[p. 28] Q(x)=number of square-free positive integers <=x. e(v)=exp(2πiv); (n|p) Legendre symbol. ≪,≫ retain the book's implied-constant notation.

## Proofs

### [p. 1] 13.1 Estimates for primes

**Theorem 13.1.**
- A zero ρ contributes −x^ρ/ρ to the explicit formula for ψ_0(x)−x, magnitude about x^β/|γ|; 1−ρ also a zero.
(13.1) sum_(ρ: |γ|<=T) 1/|ρ| ≪ sum_(1<=n<=T) (log 2n)/n ≪ (log T)^2. <= Theorem 10.13.
- (13.2) <= explicit formula Theorem 12.5 with T=x, RH, (13.1).
- (13.3) <= (13.2), Corollary 2.5.
(13.5) π(x)=int_2^x du/log u + (ϑ(x)−x)/log x + 2/log 2 + int_2^x (ϑ(u)−u)/(u(log u)^2) du. <= partial integration.
- (13.4) <= (13.3), (13.5).

[p. 2] Smoothed formula, for x>=2:
(13.7) ψ_1(x)=x^2/2 − sum_ρ x^(ρ+1)/(ρ(ρ+1)) − (ζ'/ζ)(0)x + (ζ'/ζ)(−1) + O(x^(−1/2)).
(13.8) ψ_1(x)=x^2/2+O(x^(3/2)) under RH <= (13.7).

**Theorem 13.2.**
- ϑ(x)=ψ(x)−ψ(x^(1/2))+O(x^(1/3)) <= Corollary 2.5 elaborated; (13.9) <= (13.2).
- ϑ_1(x)=sum_(p<=x)(x−p)log p=int_2^x ϑ(u) du=x^2/2+O(x^(3/2)) <= (13.8),(13.9).
- Last integral of (13.5) = [(ϑ_1(u)−u^2/2)/(u(log u)^2)]_2^x + int_2^x ((ϑ_1(u)−u^2/2)/(u log u)^2)(1+2/log u) du.
- This is ≪ x^(1/2)/(log x)^2 + int_2^x u^(−1/2)(log u)^(−2)du ≪ x^(1/2)/(log x)^2; hence (13.10).

[p. 3] **Theorem 13.3.**
- From (13.4), π(x+h)−π(x)=int_x^(x+h)du/log u + O(x^(1/2)log x); main term dominates for h>=C x^(1/2)(log x)^2.
- Choose w(u)=1−|u−x|/h if |u−x|<=h, 0 otherwise.
(13.11) sum_n Λ(n)w(n) = (ψ_1(x+h)−2ψ_1(x)+ψ_1(x−h))/h = h − (1/h)sum_ρ ((x+h)^(ρ+1)−2x^(ρ+1)+(x−h)^(ρ+1))/(ρ(ρ+1)) + O(1/(hx)). <= (13.7) three times.
(13.12) Each zero summand (before 1/h) ≪ x^(3/2)/γ^2 under RH.
(13.13) Same summand = int_(x−h)^(x+h) (h−|x−u|)u^(ρ−1)du ≪ h^2 x^(−1/2), improving (13.12) if |γ|<x/h.
- Use (13.13) for |γ|<=x/h, (13.12) above, Theorem 10.13: zero sum ≪ h x^(1/2) log(x/h).
- h=C x^(1/2)log x gives sum_(x−h<n<x+h)Λ(n)>=h/2.
- Squares: ≪log x many, contribute ≪(log x)^2. For each k>2 at most one kth power; p^k in interval implies k≪log x; total ≪(log x)^2. [p. 4] Remove prime powers to obtain theorem.

**Conjecture 13.4: heuristic (not proof).**
(13.14) ψ(x+h)−ψ(x)−h=−sum_ρ ((x+h)^ρ−x^ρ)/ρ+... .
- Smooth high zeros |γ|>x/h; for 0<=h<=x, β=1/2, ((x+h)^ρ−x^ρ)/ρ=int_x^(x+h)u^(ρ−1)du≪hx^(−1/2).
- More precisely this quotient=h x^(ρ−1)+O(h^2|γ|x^(β−2)).
(13.15) Low-zero part resembles −h x^(−1/2) sum_(|γ|<=x/h) x^(iγ).
- Number of terms about xh^(−1)log(x/h); independent-random-variable analogy suggests the exponential sum ≪(x/h)^(1/2+ε), motivating 13.4.

[p. 5] **Theorem 13.5.**
- ψ(x)=x−sum_(|γ|<=X)x^ρ/ρ+R(x) <= Theorem 12.5, T=X.
- int_X^(2X) R(x)^2 dx ≪ X(log X)^4 + sum_(X/2<p^k<3X)(log p^k)^2(1+int_1^inf u^(−2)du) ≪ X(log X)^4.
- int_X^(2X)|sum_(|γ|<=X)x^ρ/ρ|^2 dx = sum_(γ_1,γ_2: |γ_i|<=X) (1/(ρ_1 conjugate(ρ_2))) int_X^(2X)x^(1+i(γ_1−γ_2))dx ≪ X^2 sum_(γ_1,γ_2) 1/(|ρ_1ρ_2| |2+i(γ_1−γ_2)|).
(13.16) sum_(γ_1,γ_2) 1/(|γ_1γ_2|(1+|γ_1−γ_2|)) < inf. Prove by symmetry γ_1>0, splitting the inner sum of 1/(|γ_2|(1+|γ_1−γ_2|)):
- γ_2<−γ_1: ≪ sum_(γ_2<−γ_1)1/γ_2^2 ≪ sum_(n>γ_1)(log n)/n^2 ≪ log γ_1/γ_1 <= Theorem 10.13.
- |γ_2|<=γ_1/2: ≪ (1/γ_1)sum_(0<γ_2<=γ_1)1/γ_2 ≪ (1/γ_1)sum_(1<=n<=γ_1)(log n)/n ≪ (log γ_1)^2/γ_1.
- [p. 6] γ_1/2<γ_2<3γ_1/2: ≪ (1/γ_1)sum_(|γ_2−γ_1|<=γ_1/2)1/(1+|γ_2−γ_1|) ≪ (log γ_1)/γ_1 sum_(1<=n<=γ_1)1/n ≪ (log γ_1)^2/γ_1.
- γ_2>=3γ_1/2: ≪ sum_(γ_2>=3γ_1/2)1/γ_2^2 ≪ sum_(n>γ_1)(log n)/n^2 ≪ log γ_1/γ_1.
- Sum bounds, multiply by 1/γ_1 and sum: (13.16) ≪ sum_(γ_1>0)(log γ_1)^2/γ_1^2 ≪ sum_(n>=1)(log n)^3/n^2 < inf. Thus 13.5.
- 13.5 improves the direct pointwise-square bound by (log X)^4, giving ψ(x)=x+O(x^(1/2)) on average.
- With x=e^u, x^(iγ)=e^(iγu); f(u)=−sum_ρ e^(iγu)/ρ+o(1) as u->inf <= Theorem 12.5, RH.
- int_U^(U+1)|f(u)|^2 du=int_(e^U)^(e^(U+1))(ψ(x)−x)^2 dx/x^2 ≍ e^(−2U)int_(e^U)^(e^(U+1))(ψ(x)−x)^2 dx.
(13.18) int_U^(U+1)|f(u)|^2 du ≪ 1. <= 13.5; equivalent under RH.

[p. 7] **Theorem 13.6.**
- Explicit formula for ψ_0 uniformly converges on intervals without prime powers and boundedly near them.
- (1/U)int_1^U |f(u)|^2 du = lim_(T->inf) sum_(γ_1,γ_2: |γ_i|<=T) (1/(ρ_1 conjugate(ρ_2)))(1/U)int_1^U e^(i(γ_1−γ_2)u)du+o(1).
- = (1−1/U)sum_(γ_1=γ_2)1/|ρ_1|^2 + O(sum_(γ_1!=γ_2) min(1,1/(U|γ_1−γ_2|))/|γ_1γ_2|)+o(1).
- Off-diagonal sum finite at U=1 by (13.16); each term ->0 as U->inf, so limit is diagonal.
- γ_i=γ has m_ρ solutions for each i, hence m_ρ^2 pairs for each distinct γ. Obtain 13.6.

**Theorem 13.7.**
- χ=χ_0: <= Theorem 1 and (12.14).
- Otherwise χ' primitive modulo d|q, 1<d<=q: ψ(x,χ') ≪ x^(1/2)(log qx)(log x) <= explicit formula T=x, Theorem 10.17.
- (13.19) <= (12.14). |ψ(x,χ)−ϑ(x,χ)|<=ψ(x)−ϑ(x)≪x^(1/2) <= Corollary 2.5; gives (13.20).
- π(x,χ)=ϑ(x,χ)/log x + int_2^x ϑ(u,χ)/(u(log u)^2)du; (13.21) <= (13.20).

[p. 8] **Corollary 13.8.**
- 0<=ψ(x;q,a)<=(log x)sum_(0<n<=x,n≡a(q))1<=(log x)(1+x/q); q>x^(1/2) makes (13.22) weaker than trivial. Thus restrict q<=x^(1/2).
(13.25) ψ(x;q,a)−x/φ(q) = (ψ(x,χ_0)−x)/φ(q) + (1/φ(q))sum_(χ!=χ_0) conjugate(χ(a))ψ(x,χ). <= (11.22).
(13.26) |ψ(x;q,a)−x/φ(q)| <= |ψ(x,χ_0)−x|/φ(q) + (1/φ(q))sum_(χ!=χ_0)|ψ(x,χ)|.
- (13.22) <= (13.19),(13.26); (13.23),(13.24) similarly. For q<=x^θ, θ<1/2, this is PNT in progressions with better error than Corollary 11.17.

**Conjecture 13.9: heuristic (not proof).**
- About log q zeros with γ≪1 suggest |ψ(x,χ)| typically about (x log q)^(1/2) under GRH. Independent-random-variable analogy applied to φ(q) terms in (13.25) suggests typical size (x(log q)/φ(q))^(1/2); (13.26) loses cancellation.

[p. 9] **Corollary 13.10.**
(13.27) sum_(1<=a<=q,(a,q)=1)|sum_χ c(χ)χ(a)|^2 = φ(q)sum_χ |c(χ)|^2, arbitrary complex c(χ).
- Expand as sum_(χ_1,χ_2)c(χ_1)conjugate(c(χ_2)) sum_(a=1..q,(a,q)=1)χ_1(a)conjugate(χ_2(a)); inner sum=φ(q) for χ_1=χ_2, 0 otherwise <= (4.14).
- Take c(χ)=(ψ(x,conjugate(χ))−E_0(χ)x)/φ(q) and (11.22):
  sum_(a=1..q,(a,q)=1)(ψ(x;q,a)−x/φ(q))^2=(1/φ(q))sum_χ |ψ(x,χ)−E_0(χ)x|^2.
- Apply (13.19), q<=x.

**Theorem 13.11.**
- Preliminary ψ(x,χ_0)=ψ(x)+O((log q)(log x))≫x for x>=C(log q)(loglog q); (13.19) at x=C(log q)^2(loglog q)^2 gives n(χ)≪(log q)^2(loglog q)^2.
- [p. 10] sum_(n<=x)χ(n)Λ(n)(x−n)=−1/(2πi) int_(σ_0−i inf)^(σ_0+i inf) (L'/L)(s,χ)x^(s+1)/(s(s+1)) ds <= (5.17)–(5.19), k=1.
- Shift to σ=1/4: equals −sum_ρ x^(ρ+1)/(ρ(ρ+1)) − (x^(5/4)/(2π))int_(−inf)^inf (L'/L)(1/4+it,χ)x^(it)/((1/4+it)(5/4+it))dt.
- Zero sum ≪ x^(3/2)log q <= Theorem 10.17. L'/L(1/4+it,χ)≪log qτ <= Theorem 10.17, Lemma 12.7; integral term ≪x^(5/4)log q.
(13.28) sum_(n<=x)χ(n)Λ(n)(x−n) ≪ x^(3/2)log q.
(13.29) sum_(n<=x)χ_0(n)Λ(n)(x−n)=sum_(n<=x)Λ(n)(x−n)+O(x(log x)(log q)) ≫ x^2 if x>=C(log q)(loglog q).
- If χ(n)=χ_0(n) for all prime powers n<=x, LHS equal, incompatible at x=C(log q)^2 for sufficiently large C. Obtain n(χ) bound.

**Theorem 13.12.**
(13.30) sum_(|ρ−1|>R)1/|ρ−1|^2 ≪ log q/R, initially 1/log q<=R<=1.
- sum_(R<|ρ−1|<=2R)1/|ρ−1|^2 ≪ R^(−2)n(2R;0,χ) ≪ log q/R <= Theorems 11.5,10.17.
- [p. 11] Sum dyadically R -> 2^k R up to 1: sum_(R<|ρ−1|<=1)1/|ρ−1|^2 ≪ log q/R.
- sum_(|ρ−1|>1)1/|ρ−1|^2 ≪ sum_(n>=1)(log 2qn)/n^2 ≪ log q <= Theorem 10.17. Text concludes (13.30) for all R>=1/log q. [note: for R>1 the displayed estimate of the full far tail only supplies O(log q), not O(log q/R).]
- Choose 2<y<=x^(1/3); w(u)=(2log y−|log(x/u)|)x/u for x/y^2<=u<=xy^2, 0 otherwise.
(13.31) sum_n w(n)χ(n)Λ(n)=−1/(2πi) int_(σ_0−i inf)^(σ_0+i inf) (L'/L)(s,χ)((y^(s−1)−y^(1−s))/(s−1))^2 x^s ds, σ_0>1.
(13.32) Same sum=−sum_ρ ((y^(ρ−1)−y^(1−ρ))/(ρ−1))^2 x^ρ − (1−κ)(y−1/y)^2 − 1/(2πi) int_(−1/2−i inf)^(−1/2+i inf) (L'/L)(s,χ)((y^(s−1)−y^(1−s))/(s−1))^2 x^s ds. <= shift to σ=−1/2; trivial zero at s=0 for χ(−1)=1.
- L'/L(s,χ)=L'/L(s,χ')+sum_(p|q)χ'(p)log p/(p^s−χ'(p)) <= (10.20); at σ=−1/2 each added term≪log p, so L'/L≪log qτ <= Lemma 12.9. Integral term ≪x^(−1/2)y^3 log q.
- Include imprimitive zeros on imaginary axis in (13.30),(13.32). Real zero gives negative contribution. For β<=1−δ contribution ≪x^(1−δ)y^(2δ)/|ρ−1|^2; total ≪x^(1−δ)y^(2δ)(log q)/δ <= (13.30), R=δ.
- [p. 12] For β>1−δ and nonreal ρ, |γ|>=δ^2 log q by hypothesis. Summand in (13.32) ≪x/|ρ−1| as printed; total ≪x/δ^2 by (13.30), R=δ^2 log q. [note: the displayed pointwise bound lacks the square on |ρ−1| needed for that invocation.]
(13.33) Re sum_n w(n)χ(n)Λ(n) <= c_1(x^(1−δ)y^(2δ)δ^(−1)log q + xδ^(−2)), c_1>0 absolute.
(13.34) sum_n w(n)χ_0(n)Λ(n)=4(log y)^2 x+O(x exp(−c sqrt(log x)))+O(y^2 log q). <= (13.31) for χ_0, PNT argument; last error imaginary-axis zeros of L(s,χ_0).
- If χ=χ_0 on support of w, LHS identical. Choose x=(C^3 δ log q)^(1/δ), y=C^(1/δ), C>=2. Text gives RHS (13.33) as (1+1/C)x/δ^2, RHS (13.34) as (log C)^2 x/δ^2 uniformly for C>=2. [note: (13.33) includes c_1; main term in (13.34) has factor 4; retained text's comparison.]
- Sufficiently large absolute C makes equality impossible; xy^2=(C^5 δ log q)^(1/δ), yielding theorem.

### [p. 12] 13.1.1 Exercises (statements only; no solutions in source)

1. Θ=sup_ρ β over nontrivial ζ zeros. Show ψ(x)=x+O(x^Θ(log x)^2), ϑ(x)=x+O(x^Θ(log x)^2), π(x)==li(x)+O(x^Θ log x). [note: doubled equality printed.]
2. F(x) as in proof of 13.3 [note: source calls it F although proof uses ψ_1]. 2<=Δ<=h<=x; w(u)=0 for u<=x−Δ, (u−x+Δ)/Δ for x−Δ<=u<=x, 1 for x<=u<=x+h, (x+h+Δ−u)/Δ for x+h<=u<=x+h+Δ, 0 for u>=x+h+Δ.
   - (a) sum_n Λ(n)w(n)=(F(x+h+Δ)−F(x+h)−F(x)+F(x−Δ))/Δ=h+Δ−(1/Δ)sum_ρ S(ρ)+O(1/(Δx)).
   - [p. 13] S(ρ)=((x+h+Δ)^(ρ+1)−(x+h)^(ρ+1)−x^(ρ+1)+(x−Δ)^(ρ+1))/(ρ(ρ+1)).
   - (b) RH: S(ρ)≪hΔx^(−1/2) for |γ|<=x/h; S(ρ)<=Δx^(1/2)/|γ| for x/h<=|γ|<=x/Δ; S(ρ)≪x^(3/2)/γ^2 for |γ|>=x/Δ. [note: middle inequality printed without absolute value.]
   - (c) RH: ψ(x+h)−ψ(x)=h+O(x^(1/2)(log x)log(2h/(x^(1/2)log x))) uniformly for x^(1/2)log x<=h<=x.
3. RH: int_2^X (ψ(x)−x)^2 dx/x^2 ~ (log X)sum_ρ m_ρ^2/|ρ|^2 as X->inf.
4. RH, given T>=2, f as (13.17): lim_(U->inf)(1/U)int_1^U|f(u)+sum_(ρ:|γ|<=T)e^(iγu)/ρ|^2 du=sum_(ρ:|γ|>T)m_ρ^2/|ρ|^2.
5. GRH for all L-functions mod q:
   - (a) sum_(n<=x)χ(n)Λ(n)(x−n)=E_0(χ)x^2/2+O(x^(3/2)log q); sum_(p<=x)χ(p)(log p)(x−p)=same.
   - (b) (a,q)=1: sum_(n<=x,n≡a(q))Λ(n)(x−n)=x^2/(2φ(q))+O(x^(3/2)log q); sum_(p<=x,p≡a(q))(log p)(x−p)=same.
   - (c) Deduce least prime p≡a(mod q) ≪φ(q)^2(log q)^2.
6. Conjecture 13.9 implies, if (a,q)=1, existence of p≡a(mod q), p≪_ε q^(1+ε).
7. χ non-principal: n(χ) is prime.
[p. 14] 8. [1] χ mod q of order d:
   - (a) (1/d)sum_(k=1..d)χ(n)^k e(−ak/d)=1 if χ(n)=e(a/d), 0 otherwise.
   - (b) GRH for d−1 functions L(s,χ^k), 0<k<d: for each dth root e(a/d), a prime p with χ(p)=e(a/d), p≪d^2(log q)^2.
9. [1] Let 𝒫(y)={p prime: (n|p)=1 for all n<=y}, P(y)=prod_(p<=y)p. Suppose 2<=y<=x.
   - (a) sum_(x<p<=2x,p in 𝒫(y))log p=2^(−π(y))sum_(x<p<=2x)(log p)prod_(p_1<=y)(1+(p_1|p)).
   - (b) For m|P(y), m>1, quadratic χ_m determined by reciprocity with χ_m(p)=prod_(p_1|m)(p_1|p); χ_1(n)=1 for all n. Show (a)=2^(−π(y))sum_(m|P(y))(ϑ(2x,χ_m)−ϑ(x,χ_m)).
   - (c) GRH for all quadratic L-functions implies this =2^(−π(y))x(1+o(1))+O(x^(1/2)(log x)^2).
   - (d) y=(2/3)(log x)(loglog x) makes it positive for all sufficiently large x.
   - (e) n_2(p)=least positive n with (n|p)=−1. Under GRH for all quadratic L-functions infinitely many primes p have n_2(p)>(2/3)(log p)(loglog p).
10. [2,3]
   - (a) Unconditionally ψ(x)<=x−sum_ρ ((x+h)^(ρ+1)−x^(ρ+1))/(hρ(ρ+1))+O(h) for 2<=h<=x/2.
   - (b) Unconditionally ψ(x)>=x−sum_ρ (x^(ρ+1)−(x−h)^(ρ+1))/(hρ(ρ+1))−O(h) for 2<=h<=x/2.
   - [p. 15] (c) Now assume RH throughout: sum_(ρ:|γ|>x/h) ((x+h)^(ρ+1)−x^(ρ+1))/(hρ(ρ+1))≪x^(1/2)log(x/h).
   - (d) |γ|<=x/h: ((x+h)^(ρ+1)−x^(ρ+1))/(hρ(ρ+1))=x^ρ/ρ+O(x^(−1/2)h).
   - (e) sum_(ρ:|γ|<=x/h) ((x+h)^(ρ+1)−x^(ρ+1))/(hρ(ρ+1))=sum_(ρ:|γ|<=x/h)x^ρ/ρ+O(x^(1/2)log(x/h)).
   - (f) ψ(x)=x−sum_(ρ:|γ|<=sqrt(x)/log x)x^ρ/ρ+O(x^(1/2)log x).

### [p. 15] 13.2 Estimates for the zeta function

- For x,y>=2 let w(u)=w(x,y;u)=1 on [1,x], 1−log(u/x)/log y on [x,xy], 0 for u>=xy.
- sum_(n<=xy)w(n)Λ(n)/n^s = −1/(2πi log y) int_(σ_0−i inf)^(σ_0+i inf) (ζ'/ζ)(s+w)((xy)^w−x^w)/w^2 dw <= two applications of (5.20).
(13.35) Same sum=−ζ'/ζ(s)+((xy)^(1−s)−x^(1−s))/((1−s)^2 log y) − sum_ρ ((xy)^(ρ−s)−x^(ρ−s))/((ρ−s)^2 log y) − sum_(k>=1)((xy)^(−2k−s)−x^(−2k−s))/((2k+s)^2 log y), unconditionally if s!=1, ζ(s)!=0. <= contour shift left.

[p. 16] **Theorem 13.13.**
- σ>=1/2, RH: |y^(ρ−s)−1|<=2; for σ>1/2 zero sum bounded by (2x^(1/2−σ)/log y)sum_ρ 1/|s−ρ|^2 (printed reference (13.25), actually (13.35)).
- (σ−1/2)sum_ρ 1/((σ−1/2)^2+(t−γ)^2)=Re ζ'/ζ(s)+(1/2)Re Γ'/Γ(s/2+1)−(1/2)log π+(σ−1)/((σ−1)^2+t^2)=Re ζ'/ζ(s)+(1/2)log τ+O(1) <= (10.29),(10.30), Theorem C.1.
(13.37) ζ'/ζ(s)=−sum_(n<=xy)w(n)Λ(n)/n^s + (2θ x^(1/2−σ)/((σ−1/2)log y))|Re ζ'/ζ(s)| + O(x^(1/2−σ)log τ/((σ−1/2)log y))+O((xy)^(1−σ)/τ^2)+O(y^(1−σ)/τ^2), |θ|<=1.
(13.38) ζ'/ζ(s) ≪ |sum_(n<=xy)w(n)Λ(n)/n^s| + x^(1/2−σ)log τ/((σ−1/2)log y) + (xy)^(1−σ)/τ^2 + y^(1−σ)/τ^2, provided
(13.39) 2x^(1/2−σ)/((σ−1/2)log y)<=c<1.
- y=exp(1/(σ−1/2)), x=(log τ)^2/y. LHS (13.39)=2e(log τ)^(1−2σ) <=2/e if σ>=1/2+1/loglog τ.
- [p. 17] sum_(n<=xy)w(n)Λ(n)/n^s ≪ sum_(n<=(log τ)^2)Λ(n)/n^(1/2) ≪ log τ uniformly σ>=1/2.
- (13.38) gives ζ'/ζ(s)≪log τ uniformly σ>=1/2+1/loglog τ, |t|>=1; insert in (13.37) to obtain (13.36).

**Corollary 13.14.**
- sum_(U<=n<eU)Λ(n)/n^σ ≪ U^(1−σ) <= Chebyshev Theorem 2.4.
- Sum over U=e^k, 0<=k<=2loglog τ; (13.36) yields bound.

**Corollary 13.15.**
- log ζ(σ+it)=log ζ(3/2+it)−int_σ^(3/2)(ζ'/ζ)(α+it)dα.
- Triangle inequality then (13.36) (source calls it Corollary 13.13): |log ζ(σ+it)| <= |log ζ(3/2+it)|+sum_(n<=(log τ)^2)(Λ(n)/log n)(n^(−σ)−n^(−3/2))+O((log τ)^(2−2σ)/loglog τ).
- [p. 18] |log ζ(3/2+it)|=|sum_(n>=1)(Λ(n)/log n)n^(−3/2−it)|<=sum_(n>=1)(Λ(n)/log n)n^(−3/2).
(13.41) |log ζ(σ+it)|<=sum_(n<=(log τ)^2)(Λ(n)/log n)n^(−σ)+sum_(n>(log τ)^2)(Λ(n)/log n)n^(−3/2)+O((log τ)^(2−2σ)/loglog τ).
- Chebyshev ψ(x)≪x gives sum_(U<n<=2U)(Λ(n)/log n)n^(−3/2)≪U^(−1/2)/log U. Sum U=(log τ)^2 2^k,k>=0: tail≪1/((log τ)loglog τ), absorbed in error of (13.41). Obtain (13.40).

**Corollary 13.16.**
- For 1<σ<=3/2, |log ζ(s)|=|sum_(n>=1)(Λ(n)/log n)n^(−s)|<=sum_(n>=1)(Λ(n)/log n)n^(−σ)=log ζ(σ)=log(1/(σ−1))+O(1)=log(1/(σ−1))+O(σ−1); (13.42).
- sum_(n<=z)Λ(n)/(n log n)=loglog z+O(1) <= Mertens Theorem 2.7.
- [p. 19] If σ=1+O(1/log z), for 1<=n<=z, n^(−σ)−n^(−1)=int_1^σ n^(−α)dα log n≪|σ−1|n^(−1)log n. [note: printed integral has positive sign.]
- sum_(n<=z)(Λ(n)/log n)(n^(−σ)−n^(−1))≪|σ−1|sum_(n<=z)Λ(n)/n≪|σ−1|log z≪1. With z=(log τ)^2, (13.40) gives (13.43).
(13.45) sum_(n<=z)(Λ(n)/log n)n^(−σ)=int_(2−)^z dψ(u)/(u^σ log u)=int_2^z du/(u^σ log u)+(ψ(z)−z)/(z^σ log z)+2^(1−σ)/log 2+int_2^z ((ψ(u)−u)/(u^(σ+1)log u))(σ+1/log u)du.
- v=u^(1−σ): first integral=li(z^(1−σ))−li(2^(1−σ)).
- li(z^(1−σ))≪z^(1−σ)/((1−σ)log z) for σ<=1−1/log z.
- −li(2^(1−σ))=int_(2^(1−σ))^2 dv/log v=int_(2^(1−σ))^2 (1/(v−1)+O(1))dv=−log(2^(1−σ)−1)+O(1)=log(1/(σ−1))+O(1) as printed. [note: σ<1 here, so the final logarithm has wrong sign in denominator; the next displayed sum uses 1−σ.]
- Second term of (13.45)≪z^(1/2−σ)log z; final integral≪int_2^inf u^(−σ−1/2)log u du≪(σ−1/2)^(−2) <= 13.1.
- Sum=log(1/(1−σ))+O(z^(1−σ)/((1−σ)log z)), uniformly 1/2<σ<=1−1/log z. z=(log τ)^2, (13.40) imply (13.44).

[p. 20] **Corollary 13.17.**
- 13.16 implies 1/loglog τ ≪ |ζ(1+it)| ≪ loglog τ for |t|>=1.
- sum_(n<=z)Λ(n)/(n log n)=sum_(p^k<=z)1/(kp^k)<=sum_(p<=z)sum_(k>=1)1/(kp^k)=log prod_(p<=z)(1−1/p)^(−1)=C_0+loglog z+O(1/log z) <= Mertens Theorem 2.7.
- Insert z=(log τ)^2 in 13.15, exponentiate.

**Theorem 13.18.**
- σ_1=1/2+1/loglog τ. For σ>=σ_1 use Corollary 13.14 as cited.
- For 1/2<=σ<=σ_1, Re(1/(s−ρ))>=0 for all zeros. Thus there is absolute A>0 with Re ζ'/ζ(s)>=−A log τ uniformly 1/2<=σ<=2, |t|>=1 <= Lemma 12.1.
- log|ζ(s)|=log|ζ(σ_1+it)|−int_σ^σ_1 Re ζ'/ζ(α+it)dα<=log|ζ(σ_1+it)|+A(σ_1−σ)log τ.
- 13.15 and 0<=σ_1−σ<=1/loglog τ yield bound (quantitative LH).

[p. 21] **Lemma 13.19.**
- s=1/2+1/loglog T+iT, ζ'/ζ(s)≪log T <=13.14. Then sum_(ρ:|γ−T|<=1)1/(s−ρ)≪log T <= Lemma 12.1.
- Each term has positive real part; for T<=γ<=T+1/loglog T, Re term >=(1/2)loglog T. Obtain count.

**Lemma 13.20.**
- σ_1=1/2+1/loglog τ, s_1=σ_1+it. Difference Lemma 12.1 at s,s_1:
  ζ'/ζ(s)=ζ'/ζ(s_1)+sum_(|γ−t|<=1)(1/(s−ρ)−1/(s_1−ρ))+O(log τ).
- First term≪log τ <=13.14.
- For positive integers k, k/loglog τ<=|γ−t|<=(k+1)/loglog τ, count≪log τ/loglog τ <=13.19; individual difference≪(loglog τ)/k^2. Summing k gives contribution outside |γ−t|<=1/loglog τ of O(log τ).
- |1/(s_1−ρ)|<=loglog τ, and text says for zeros with |γ−t|<=1 there are ≪log τ/loglog τ such zeros; subtracting those terms leaves claimed formula. [note: the last count is for the short window in 13.19, not the full unit window as printed.]
- Cutoff may be changed to δ≍1/loglog τ: terms gained/lost have size ≍loglog τ, count≪log τ/loglog τ, hence error O(log τ) by 13.19.

[p. 22] **Theorem 13.21.**
- Assume t not zero ordinate; σ>=σ_1 handled by 13.16; otherwise 1/2<=σ<=σ_1 as in 13.20.
- arg ζ(s)=arg ζ(s_1)−int_σ^σ_1 Im ζ'/ζ(α+it)dα
  =−sum_(|γ−t|<=1/loglog τ)int_σ^σ_1 Im(1/(α+it−ρ))dα+O(log τ/loglog τ) <= 13.20,13.16, σ_1−σ<=1/loglog τ.
- The summand with the leading minus is arctan((σ−1/2)/(γ−t))−arctan((σ_1−1/2)/(γ−t)). Text assigns range [0,π/2] for γ>t and [−π/2,0] for γ<t. [note: signs of ranges are reversed for the written difference; size bound unaffected.]
- Each bounded; ≪log τ/loglog τ terms <=13.19. At zero ordinates take limiting mean.

**Theorem 13.22.**
- For −1<=σ<=1/2, |ζ(s)|≫|ζ(1−σ+it)| <= Corollary 10.5; reduce to [1/2,2].
- σ_1=1/2+1/loglog T. For σ_1<=σ<=2 lower bound for all heights <=13.16; I=[1/2,σ_1].
- [p. 23] Aim:
(13.46) int_T^(T+1) log(1/min_(σ in I)|ζ(σ+it)|) dt ≪ log T/loglog T.
- s_1=σ_1+it; δ=1/loglog T. log|ζ(s)|=log|ζ(s_1)|−int_σ^σ_1 Re ζ'/ζ(α+it)dα
  =−int_σ^σ_1 sum_(ρ:|γ−t|<=δ) Re(1/(α+it−ρ)) dα+O(log T/loglog T) <= 13.16,13.20.
- Nonnegative integrand: >=−int_(1/2)^σ_1 sum_(ρ:|γ−t|<=δ) Re(1/(α+it−ρ))dα+O(log T/loglog T); holds for all σ in I, so bounds log min.
- int_(1/2)^σ_1 int_(γ−δ)^(γ+δ) Re(1/(α+it−ρ))dt dα = int_0^δ int_(−δ)^δ x/(x^2+y^2)dy dx <= int_(−π/2)^(π/2)int_0^(2δ) (r cos θ/r^2)r dr dθ =4δ.
- int_T^(T+1) int_(1/2)^σ_1 sum_(ρ:|γ−t|<=δ)Re(1/(α+it−ρ))dα dt ≪ sum_(ρ:T−1<=γ<=T+2)δ ≪log T/loglog T. Obtain (13.46) and hence existence of t.

[p. 23] Preliminary Mertens-function estimate: σ_0=1+1/log x, 1<=T<=x.
(13.47) M(x)=(1/(2πi))int_(σ_0−iT)^(σ_0+iT) x^s/(ζ(s)s)ds+O(x log x/T). <= Theorem 5.2, Corollary 5.3.
- Under RH |ζ(1/2+ε+it)|≫_ε τ^(−ε) <=13.16; moving contour to 1/2+ε yields M(x)≪_ε x^(1/2+ε).

[p. 24] **Theorem 13.23.**
- First region follows from Corollary 13.14 as cited.
- σ_1,s_1 as 13.20, 1/2<σ<=σ_1: log ζ(s)=log ζ(s_1)−int_σ^σ_1 ζ'/ζ(α+it)dα.
- log ζ(s_1)≪log τ/loglog τ <=13.16; short zero sum in 13.20 has ≪log τ/loglog τ terms <=13.19, each absolute <=1/(α−1/2).
- ζ'/ζ(α+it)≪log τ/((α−1/2)loglog τ) for 1/2<α<=σ_1.
- Integrate: log ζ(s)≪(1+log((σ_1−1/2)/(σ−1/2)))log τ/loglog τ. Exponentiate reciprocal.

**Theorem 13.24.**
- σ_1=1/2+1/loglog x; C contour through σ_0−ix, σ_1−ix, σ_1+ix, σ_0+ix by segments. int_(σ_0−ix)^(σ_0+ix)x^s/(ζ(s)s)ds=int_C x^s/(ζ(s)s)ds by analyticity in rectangle.
- Horizontal upper integral ≪exp(C log x/loglog x)int_σ_1^σ_0 x^(σ−1)dσ ≪exp(C log x/loglog x); lower likewise (text cites first case of 13.22).
- Vertical integral ≪x^σ_1 int_0^x exp((C log τ/loglog τ)log(e loglog x/loglog τ))dt/τ (text cites second part of 13.22). [note: two cases used here occur in 13.23, not 13.22.]
- [p. 25] Exponent increasing on 0<=t<=x by logarithmic differentiation. Set T=x in (13.47), obtain 13.24.

### [p. 25] 13.2.1 Exercises (statements only; no solutions in source)

1. (a) Unconditionally Re ξ'/ξ(s)=sum_ρ Re(1/(s−ρ)) for ξ(s)!=0.
   - (b) Unconditionally Re ξ'/ξ(1/2+it)=0 for all t with ξ(1/2+it)!=0.
   - (c) RH: Re ξ'/ξ(s)>0 if σ>1/2, =0 if σ=1/2 and ξ(s)!=0, <0 if σ<1/2.
   - (d) RH: ξ'(s)=0 implies Re s=1/2.
   - (e) RH: fixed real t, |ξ(σ+it)| strictly increasing for 1/2<=σ<inf, strictly decreasing for −inf<σ<=1/2.
   - (f) RH: fixed real t, (σ−1/2)Re ξ'/ξ(σ+it) increasing for 1/2<=σ<inf.
   - (g) RH: for 1/2<σ_2<=σ_1, |ξ(σ_2+it)|>=|ξ(σ_1+it)|((σ_2−1/2)/(σ_1−1/2))^((σ_1−1/2)Re ξ'/ξ(σ_1+it)).
2. (a) Unconditionally ξ(s)!=0 implies ξ''/ξ(s)−(ξ'/ξ(s))^2=−sum_ρ 1/(s−ρ)^2.
   - (b) Unconditionally real t: ξ'(1/2+it) in iR.
   - (c) Unconditionally real t: ξ''(1/2+it) in R.
   - (d) Unconditionally real t: sum_ρ 1/(1/2+it−ρ)^2 real.
   - [p. 26] (e) RH: if ξ(1/2+it)!=0, then ξ''/ξ(1/2+it)>(ξ'/ξ(1/2+it))^2.
   - (f) RH: if ξ(1/2+it)!=0, ξ'(1/2+it)=0, then sgn ξ''(1/2+it)=sgn ξ(1/2+it).
   - (g) Same hypotheses: sgn (∂^2/∂t^2)ξ(1/2+it)=−sgn ξ(1/2+it).
   - (h) RH: ξ(1/2+iγ)=ξ(1/2+iγ')=0 and ξ(1/2+it)!=0 for γ<t<γ'; exactly one zero of ξ' on line with γ<t<γ', necessarily simple.
   - (i) RH: same notation, number of zeros of ξ' on line in [γ,γ'), counted with multiplicity, equals that of ξ there.
   - (j) RH: N_1(T)=number of zeros of ξ' with Im part in [0,T]; N_1(T)=N(T)+O(1).
3. χ primitive mod q>1, L(s,χ)!=0 for σ>1/2: |L'/L(s,χ)|<=sum_(n<=(log qτ)^2)Λ(n)/n^σ+O((log qτ)^(2−2σ)/loglog τ), uniformly 1/2+1/loglog qτ<=σ<=3/2.
4. Same hypotheses and uniform range: L'/L(s,χ)≪((log qτ)^(2−2σ)+1) min(1/|σ−1|,loglog qτ).
5. Same hypotheses and uniform range: |log L(s,χ)|<=sum_(n<=(log qτ)^2)Λ(n)/(n^σ log n)+O((log qτ)^(2−2σ)/loglog qτ).
6. Same hypotheses:
   - (a) |L(s,χ)|<=log(1/(σ−1))+O(σ−1), uniformly 1+1/loglog qτ<=σ<=3/2.
   - [p. 27] (b) |L(s,χ)|<=loglog qτ+O(1), uniformly 1−1/loglog qτ<=σ<=1+1/loglog qτ.
   - (c) |L(s,χ)|<=log(1/(1−σ))+O((log qτ)^(2−2σ)/((1−σ)loglog qτ)), uniformly 1/2+1/loglog qτ<=σ<=1−1/loglog qτ. [note: the exercise prints |L|, not |log L|, throughout.]
7. Same hypotheses: |L(1+it,χ)|<=2e^C_0 loglog qτ.
8. Same hypotheses: absolute C>0 with |L(s,χ)|<=exp(C log qτ/loglog qτ), uniformly 1/2<=σ<=3/2.
9. Same hypotheses: count of zeros ρ=1/2+iγ with T<=γ<=T+1/loglog qτ ≪log qτ/loglog qτ uniformly in T.
10. Same hypotheses: if |σ−1/2|<=1/loglog qτ then L'/L(s,χ)=sum_(|γ−t|<=1/loglog qτ)1/(s−ρ)+O(log qτ).
11. [4] Same hypotheses: arg L(s,χ)≪log qτ/loglog qτ uniformly σ>=1/2.
12. χ mod q induced by primitive χ' mod d|q: L'/L(s,χ)−L'/L(s,χ')≪((log q)^(1−σ)+1)min(1/|σ−1|,loglog q).
13. [5] χ primitive mod q>1, L(s,χ)!=0 for σ>1/2: lim_(T->inf)sum_(|r|<=T)1/ρ=(1/2)log q+O(loglog q). [note: cutoff printed |r|, not |γ|.]
[p. 28] 14. [6] RH.
   - (a) c=1/4+ε: int_(c−iT)^(c+iT)|ζ(s)x^s/(ζ(2s)s)| |ds|≪x^(1/4+ε)T^(1/4+ε).
   - (b) Q(x)=(6/π^2)x+O(x^(2/5+ε)).
15. RH.
   - (a) c=1/2+ε: int_(c−iT)^(c+iT)|ζ(s)x^s/(ζ(2s)s(s+1))| |ds|≪x^(1/4+ε)T^ε. [note: printed c=1/2+ε despite x exponent 1/4+ε.]
   - (b) sum_(n<=x)μ(n)^2(1−n/x)=(3/π^2)x+O(x^(1/4+ε)).
16. [7]
   - (a) Q(x)=sum_(d,m:d^2m<=x)μ(d); Σ_1 terms d<=y, Σ_2 d>y, 1<=y<=x^(1/2).
   - (b) S(x,y)=sum_(d<=y)μ(d)B_1(x/d^2), B_1(u)=u−1/2 first Bernoulli polynomial. Show Σ_1=x sum_(d<=y)μ(d)^2/d − M(y)/2 − S(x,y). [note: printed μ(d)^2/d and polynomial rather than periodic Bernoulli function.]
   - (c) RH, σ>=1/2+2ε: sum_(d<=y)μ(d)/d^s=(1/(2πi))int_C_0 y^(w−s)/(ζ(w)(w−s))dw.
   - [p. 29] C_0 path: σ_0−i inf, σ_0−iy, 1/2+ε−iy, 1/2+ε+iy, σ_0+iy, σ_0+i inf; σ_0=1+1/log y. Deduce sum_(d<=y)μ(d)/d^s=1/ζ(s)+O(y^(1/2−σ+ε)τ^ε).
   - (d) f_y(s)=1/ζ(s)−sum_(d<=y)μ(d)/d^s. Σ_2=(1/(2πi))int_(σ_1−i inf)^(σ_1+i inf)ζ(s)f_y(2s)x^s ds/s, σ_1=1+1/log x.
   - (e) Unconditionally Σ_2=f_y(2)+(1/(2πi))int_C_1 ζ(s)f_y(2s)x^s ds/s, C_1 path σ_1−i inf, σ_1−ix, 1/2−ix, 1/2+ix, σ_1+ix, σ_1+i inf. [note: residue printed without x factor.]
   - (f) RH: Σ_2≪x^(1/2+ε)y^(−1/2).
   - (g) S(x,y)≪y trivial.
   - (h) RH: Q(x)=(6/π^2)x+O(x^(1/3+ε)).

## Computations
[p. 1–33] No numerical experiments or computation timings reported.

## Remarks

### [p. 4] Limits of short-interval estimates
- Authors conjecture for every ε>0 and all x>x_0(ε), [x,x+x^ε] contains a prime. Smoothing alone cannot remove small zeros in (13.14); improvement through zeta zeros needs cancellation, e.g. approximate uniformity of γ log x mod 2π. 13.5 demonstrates mean-square cancellation, not for every x.
- [p. 1] 13.1 errors are within (log x)^2 of best possible (chapter 15); a single zero contributes order x^(1/2). [p. 29] 13.5 order optimal by 13.6.

### [p. 29] 13.3 Notes (mathematical content)
- Wintner [8], RH: weakly monotonic F with F(−inf)=0,F(+inf)=1 and lim_(U->inf)(1/U)meas{u in [0,U]:f(u)<=x}=F(x) at continuity points. Exercise 13.1.4 useful.
- With RH and γ>0 linearly independent over Q, F is law of X=2 sum_(γ>0) cos(2πX_γ)/ρ as printed, X_γ independent uniform on [0,1]. [note: denominator printed ρ, not |ρ|, although X is treated as real.]
- [p. 30] Unconditionally, for distribution F_X:
(13.48) exp(−c_1 sqrt(x) exp(sqrt(2πx))) < 1−F_X(x) < exp(−c_2 sqrt(x) exp(sqrt(2πx))) for x>=2, c_1,c_2 positive absolute constants.
- Selberg [9], RH: int_0^X (ψ((1+δ)x)−ψ(x)−δx)^2 dx/x^2≪δ(log X)^2 uniformly 1/X<=δ<=1/log X.
- Ankeny's least quadratic non-residue theorem [10] uses Selberg [4]; 13.11 generalization/proof from [1]; 13.12 from [11], see also [12].
- Littlewood [13], RH: |ζ(1+it)|>=π^2/(12e^C_0 loglog τ)+O((loglog τ)^(−2)).
- Titchmarsh [14], unconditional: limsup_(t->+inf)|ζ(1+it)|/loglog t>=e^C_0. Titchmarsh [15], unconditional: liminf_(t->+inf)|ζ(1+it)|loglog t>=π^2/(6e^C_0) as printed. [note: latter is a lower bound with direction as printed, inconsistent with stated factor-of-two comparison of extreme-value bounds.]
- [p. 31] α(σ)=least number with ζ(σ+it)≪exp((log τ)^(α(σ)+ε)) as t->inf. From 13.16 under RH α(σ)<=2−2α as printed; [14] unconditional α(σ)>=1−α as printed. [note: RHS uses α rather than σ.]
- More precisely for 1/2<=σ<1 some c(σ)>0 with |ζ(σ+it)|=Ω(exp(c(σ)(log τ)^(1−σ)/(loglog τ)^σ)); σ>1/2 from [16], σ=1/2 from [17]. True extreme-value scale between bounds unsettled.
- M(x)≪x^(1/2+ε) equivalent to RH [18]. 13.24 improved by [19], assuming RH: M(x)≪x^(1/2) exp((log x)^(39/61)).
[p. 31–33] 13.4 bibliography excluded as required by protocol.

## Cites
[p. 12–33] External sources explicitly used or attached to mathematical results/exercises above (chapter-internal cross-references retained in proofs; earlier chapters not supplied).
- [1] Montgomery 1971, pp. 120–122: least character non-residue proof; exercises 13.1.8–9.
- [2] Littlewood 1924a: smoothed prime explicit-formula exercise 13.1.10.
- [3] Goldston 1982: related Littlewood result.
- [4] Selberg 1946b, §5: conditional Dirichlet L estimates and character non-residues.
- [5] Vorhauer 2006: exercise 13.2.13, reciprocal zero sum.
- [6] Axer 1911: exercise 13.2.14, square-free error.
- [7] Montgomery & Vaughan 1981: exercise 13.2.16, square-free error.
- [8] Wintner 1941: limiting distribution of normalized prime-counting error.
- [9] Selberg 1943: conditional short-interval mean square.
- [10] Ankeny 1952: least quadratic non-residue.
- [11] Montgomery 1994, p. 164: 13.12, zero-free-region bound.
- [12] Lagarias, Montgomery & Odlyzko 1979: related least-prime-ideal estimates.
- [13] Littlewood 1928: conditional lower bound for |ζ(1+it)|.
- [14] Titchmarsh 1928: unconditional large-value lower bounds.
- [15] Titchmarsh 1933: extreme small values at σ=1.
- [16] Montgomery 1977: Ω bound for σ>1/2.
- [17] Balasubramanian & Ramachandra 1977: Ω bound at σ=1/2.
- [18] Littlewood 1912: RH equivalent to M(x)≪x^(1/2+ε).
- [19] Maier & Montgomery 2006: sharper conditional M(x) bound.

