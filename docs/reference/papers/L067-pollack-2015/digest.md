L067 | pp 1-12 of 12 | done

# Bounds for the first several prime character nonresidues

## Results

[p. 1] For n_p the least quadratic nonresidue modulo a prime p, Burgess's bounds with Vinogradov's method give

(1) n_p <<_ε p^(1/(4*sqrt(e))+ε).

[p. 1] Theorem 1.1. For each ε > 0 there are numbers m_0(ε), κ=κ(ε)>0 such that for all m>m_0 and each nontrivial character χ mod m there are more than m^κ prime χ-nonresidues <= m^(1/(4*sqrt(e))+ε).

[p. 2] Theorem 1.2. Let ε>0 and k_0>=2. There are numbers m_0(ε,k_0), κ=κ(ε,k_0)>0 such that for all m>m_0 and each nontrivial character χ mod m of order k>=k_0 there are more than m^κ prime χ-nonresidues <= m^(1/(4*u_(k_0))+ε).

[p. 2-3] Remarks. ρ(u)=1-log u for 1<=u<=2; u_2=e^(1/2)=1.6487..., u_3=e^(2/3)=1.9477...; for k>3 no simple closed form for u_k seems known. Theorem 1.1 is Theorem 1.2 with k_0=2.

[p. 3] Theorem 1.3. Let ε>0, A>0. There is m_0=m_0(ε,A) such that if m>m_0 and χ is a quadratic character modulo m, there are at least (log m)^A primes ℓ<=m^(1/4+ε) with χ(ℓ)=1.

[p. 3] Application: in a quadratic field of discriminant Δ, more than |Δ|^κ inert primes p<=|Δ|^(1/(4*sqrt(e))+ε) and more than (log|Δ|)^A split primes p<=|Δ|^(1/4+ε), respectively by Theorems 1.1 and 1.3, for |Δ| large enough in terms of ε (and A).

[p. 3-4] Proposition 2.1. Let χ be a nontrivial character modulo m of order dividing k, r a positive integer and ε>0. For all x>0,

(2.a) sum_(n<=x) χ(n) <<_(ε,r) R_k(m)^(1/r)*x^(1-1/r)*m^((r+1)/(4*r^2)+ε),

where R_k(m)=min(M(m)^(3/4),Q(k)^(9/8)), M(m)=prod_(p^e || m, e>=3) p^e, Q(k)=prod_(p^e || k, e>=2) p^e. The factor R_k(m)^(1/r) may be omitted if r<=3.

[p. 4] Proposition 2.2. For positive integers q and real x,y with P^+(q)<=y<=x and ω(q)<=y^(1/log(1+u)), u=log x/log y,

(2.b) Ψ_q(x,y)=(φ(q)/q)*Ψ(x,y)*(1+O(log(1+u)*log(1+ω(q))/log y)).

[p. 4] Remark. If q' is the largest divisor of q supported on primes <=y, then Ψ_q(x,y)=Ψ_(q')(x,y); the restriction P^+(q)<=y in Proposition 2.2 entails no loss of generality.

[p. 4] Theorem 2.3. Let ε>0, k_0>=2. There are numbers m_0(ε,k_0), κ=κ(ε,k_0)>0 such that for all m>m_0 and each nontrivial character χ mod m of order k>=k_0 there are more than m^κ prime χ-nonresidues <=m^(1/(3*u_(k_0))+ε).

[p. 4] Theorem 2.4. Let ε>0, k_0>=2. There are numbers m_0(ε,k_0), κ=κ(ε,k_0)>0 such that for all m>m_0 and each nontrivial character χ mod m of order k>=k_0 there are more than m^κ prime χ-nonresidues <=R_k(m)*m^(1/(4*u_(k_0))+ε), with R_k(m) as in Proposition 2.1.

[p. 5] Lemma 2.5. There are constants η=η(δ,k_0)>0, κ=κ(δ,k_0)>0 and m_0=m_0(δ,k_0) such that if m>m_0 and ω(q)<=x^κ (with x,q as below), then

(2.c) sum_(n<=x, gcd(n,mq)=1) (1+χ(n)+...+χ(n)^(k-1)) >= (1+(2k/3)*η)*(φ(mq)/(mq))*x.

[p. 6] Lemma 2.6. Let β>0. There are numbers η'=η'(δ)>0, κ'=κ'(δ,β)>0 and m_0=m_0(δ,β) such that if m>m_0 and ω(q)<=x^κ', then

(2.d) sum_(n<=x, gcd(n,mq)=1) (1+χ(n)+χ(n)^2+...+χ(n)^(k-1)) <= (1+β)*(φ(mq)/(mq))*x+O_δ(k*x^(1-η')).

[p. 8] Remark. A minor modification yields Theorem 2.7; Theorem 1.2 is its case H=ker χ.

[p. 8] Theorem 2.7. Let ε>0, k_0>=2. There are numbers m_0(ε,k_0), κ=κ(ε,k_0)>0 such that for all m>m_0 and every proper subgroup H of G=(Z/mZ)^× of index k>=k_0, there are more than m^κ primes ℓ<=m^(1/(4*u_(k_0))+ε) with ℓ not dividing m and ℓ mod m not in H.

[p. 9] Proposition 3.1. For each ε>0 there is a constant η=η(ε)>0 such that if χ is a quadratic character modulo m and x>=m^(1/4+ε), then

(3.a) sum_(n<=x) r(n)=L(1,χ)*x+O_ε(x^(1-η)).

## Notation

[p. 1-2] χ nonprincipal Dirichlet character mod m; order k; χ-nonresidue n iff χ(n) not in {0,1}; prime χ-residue ℓ iff χ(ℓ)=1. Least χ-nonresidue prime by complete multiplicativity. p,ℓ primes. P^+(n) largest prime factor of n, P^+(1)=1; n y-smooth (y-friable) iff P^+(n)<=y; Ψ(x,y) counts y-smooth n<=x, x>=y>=2. u=log x/log y. Dickman ρ defined by ρ(u)=1 for 0<=u<=1, u*ρ'(u)=-ρ(u-1) for u>1. ρ strictly decreasing for u>1, ρ(u)<=1/Γ(u+1); for k>1 unique u_k>1 with ρ(u_k)=1/k.

(1.a) Ψ(x,y) ~ x*ρ(u) as x->inf for y>=exp((loglog x)^(5/3+λ)), any fixed λ>0 [11].

[p. 4] R_k(m), M(m), Q(k) as in Proposition 2.1; φ Euler totient, ω counts distinct prime factors, μ Möbius, τ divisor count; p^e || n means exact prime power. For x>=y>=2 the paper defines Ψ_q(x,y)=#{n<=x: gcd(n,q)=1, P^+(q)<=y}. [note: the displayed definition has P^+(q) instead of P^+(n), also in the PDF; its stated purpose, the following remark and Lemma 2.5 use the count of smooth n.]

[p. 4-5] For §2.2, χ of order k>=k_0>=2 with k_0 fixed; δ∈(0,1/4),

(2.e) x=R_k(m)*m^(1/4+δ), y=x^(1/u_(k_0)+δ), q=prod_(ℓ<=y, χ(ℓ) not in {0,1}) ℓ, gcd(q,m)=1.

S denotes the sum to be bounded:

(2) S=sum_(n<=x, gcd(n,mq)=1) (1+χ(n)+χ(n)^2+...+χ(n)^(k-1)).

[p. 9] §3: r_χ(n)=sum_(d|n) χ(d), written r(n); L(1,χ) the character L-value.

## Proofs

[p. 2-3] Theorem 1.1.
- Theorem 1.2 with k_0=2 and u_2=sqrt(e).

[p. 8] Theorem 1.2 (§2.3).
- Fix ε>0, k_0>=2; χ nonprincipal of order k>=k_0. Goal as printed: at least m^κ prime χ-nonresidues <=x^(1/(4*u_(k_0))+ε), κ=κ(ε,k_0)>0, m sufficiently large. [note: the theorem and subsequent inequalities use m rather than x.]
- k_1 least positive integer with 3*u_(k_1)>4*u_(k_0).
- If k>=k_1: at least m^κ_0 prime χ-nonresidues <=m^(1/(3*u_(k_1))+ε)<=m^(1/(4*u_(k_0))+ε) <= Theorem 2.3 with κ_0=κ(ε,k_1).
- If k_0<=k<k_1: R_k(m) bounded in terms of k_0 <= R_k(m)<=Q(k)^(9/8). For large m, at least m^κ_1 prime χ-nonresidues <=R_k(m)*m^(1/(4*u_(k_0))+ε/2)<=m^(1/(4*u_(k_0))+ε) <= Theorem 2.4, κ_1=κ(ε/2,k_0).
- κ=min(κ_0,κ_1).

[p. 9-10] Theorem 1.3.
- ε∈(0,1/4), χ quadratic mod m; x=m^(1/4+ε); q=prod_(ℓ<=x, χ(ℓ)=1) ℓ. Assume ω(q)<=(log m)^A; show m bounded in terms of ε,A. Dependence on ε,A suppressed in O-notation.
- (5) sum_(n<=x) r(n)=L(1,χ)*x+O(x^(1-η)) <= Proposition 3.1.
- (6) r(n)=prod_(ℓ^e || n) (1+χ(ℓ)+...+χ(ℓ^e))>=0.
- If 𝒮⊆[1,x] contains the support of r, then 0<=sum_(n<=x) r(n)<=#𝒮*max_(n∈𝒮) r(n).
- Take 𝒮={n<=x: each prime appearing to the first power in n divides mq} <= (6). Each n∈𝒮 is n_1*n_2, n_1 squarefree divisor of mq, n_2 squarefull.
- n_2>x^(1/2): O(x^(3/4)) such elements.
- Remaining n_2<=x^(1/2): n_1<=x/n_2. Bijection ι:{squarefree divisors of mq}->{squarefrees composed of first ω(mq) primes}, ι(r)<=r. For fixed n_2, number of choices <= number of integers <=x/n_2 supported on those first ω(mq) primes.
- Those primes <=(log x)^(A+1) for large x <= assumption on ω(q); choices of n_1 <=Ψ(x/n_2,(log x)^(A+1)).
- (3.b) Ψ(X,(log X)^θ)=X^(1-1/θ+o(1)) as X->inf, fixed θ>=1 <= de Bruijn [6].
- Ψ(x/n_2,(log x)^(A+1))<=(x/n_2)^(1-1/(A+2)) for large x <= (3.b), x/n_2>=x^(1/2).
- Sum over squarefull n_2<=x^(1/4): O(x^(1-1/(A+2))) elements. [note: x^(1/4) is printed in both source files; the remaining range above is n_2<=x^(1/2).]
- #𝒮 << x^(3/4)+x^(1-1/(A+2)) << x^(1-η'), η'=min(1/4,1/(A+2)).
- r(n)<=τ(n)<<x^(η'/2) for n<=x.
- (7) sum_(n<=x) r(n) << #𝒮*x^(η'/2) << x^(1-η'/2).
- L(1,χ)<<x^(-min(η'/2,η)) <= (5),(7); contradicts Siegel's theorem [16, Theorem 11.14, p.372] for large x.

[p. 3-4] Proposition 2.1.
- Norton's refinement of Burgess [18, Theorem 1.6]; invoked, not proved.

[p. 4] Proposition 2.2.
- Main result of [21] with A=1.

[p. 8] Theorem 2.3 (sketch).
- Same argument as Theorem 2.4 except x=m^(1/3+δ).
- Use Proposition 2.1 with r=3, omitting R_k(m) in the estimates. [note: the source supplies only this sketch.]

[p. 4-5,7-8] Theorem 2.4.
- Setup (2.e); suffice for large m depending only on k_0,δ to obtain at least x^κ prime χ-nonresidues in [1,y], κ=κ(k_0,δ)>0.
- Bound (2) below and above under the assumption of few prime χ-nonresidues (Lemmas 2.5, 2.6).
- Let η,κ from Lemma 2.5; choose β=η/2 and η',κ' from Lemma 2.6. Assume large m and ω(q)<=x^κ'', κ''=min(κ,κ').
- (1+(2k/3)*η)*(φ(mq)/(mq))*x <= (1+η/2)*(φ(mq)/(mq))*x+O_δ(k*x^(1-η')) <= Lemmas 2.5,2.6.
- k*η*(φ(mq)/(mq))*x << ((4k-3)/6)*η*(φ(mq)/(mq))*x <<_δ k*x^(1-η').
- mq/φ(mq) >>_(k_0,δ) x^η'.
- m<x^4, q<=y^ω(q)<=x^ω(q); mq/φ(mq)<<loglog(mq+2)<<loglog x+log(ω(q)+2)<<log x for large x.
- Contradiction for large x => x, hence m, bounded under assumption; for large m at least x^κ'' prime χ-nonresidues in [1,y].
- [note: source heads the last argument "Completion of the proof of Theorem 1.2" on p. 7, although its parameters are those of Theorem 2.4 and §2.3 then deduces Theorem 1.2. The proofs use "at least" where the theorem statements say "more than".]

[p. 5] Lemma 2.5.
- S=k*sum_(n<=x, gcd(n,q)=1, χ(n)=1) 1 >= k*sum_(n<=x, gcd(n,mq)=1, p|n => p<=y) 1=k*Ψ_(mq)(x,y) <= character orthogonality and multiplicativity; every prime factor of such smooth n has χ(p)=1.
- u≍_(k_0)1, equivalently log y≍_(k_0) log x. For κ sufficiently small in terms of k_0 and ω(q)<=x^κ, Proposition 2.2 and its remark give

(2.f) Ψ_(mq)(x,y)=Ψ(x,y)*prod_(p|mq, p<=y)(1-1/p)*(1+O_(k_0)(log(1+x^κ)/log x)) >= Ψ(x,y)*(φ(mq)/(mq))*(1+O_(k_0)(log(1+x^κ)/log x)).

- Ψ(x,y)=Ψ(x,x^(1/u_(k_0)+δ))>=(1/k_0+η)*x for some η=η(k_0,δ)>0 and all large x <= (1.a), strict decrease of ρ.
- For κ fixed sufficiently small depending on k_0,δ and x sufficiently large, Ψ_(mq)(x,y)>(1/k_0+(2/3)*η)*(φ(mq)/(mq))*x <= (2.f).
- sum_(n<=x, gcd(n,q)=1) (1+χ(n)+...+χ(n)^(k-1)) >= (k/k_0+(2k/3)*η)*(φ(mq)/(mq))*x >= (1+(2k/3)*η)*(φ(mq)/(mq))*x.
- [note: last displayed sum in paper has gcd(n,q)=1 instead of gcd(n,mq)=1; preceding bound is for S.]

[p. 6-7] Lemma 2.6.
- 𝒜={n<=x: gcd(n,m)=1, χ(n)=1}.
- (3) S=k*sum_(n∈𝒜, gcd(n,q)=1) 1.
- For squarefree d|q, 1<=d<=x: sum_(n∈𝒜, d|n) 1=(1/k)*sum_(n<=x, gcd(n,m)=1, d|n)(1+χ(n)+...+χ(n)^(k-1)).
- For j=0,1,...,k-1: sum_(n<=x, gcd(n,m)=1, d|n) χ(n)^j=χ(d)^j*sum_(e<=x/d, gcd(e,m)=1) χ(e)^j.
- j=0: RHS=(x/d)*(φ(m)/m)+O_ε(m^ε) <= inclusion-exclusion.
- 1<=j<=k-1: sum_(e<=x/d, gcd(e,m)=1) χ(e)^j=sum_(e<=x/d) χ(e)^j*sum_(f|e, f|m) μ(f)=sum_(f|m) μ(f)*χ(f)^j*sum_(g<=x/(d*f)) χ(g)^j.
- This is <<_(ε,r) R_k(m)^(1/r)*x^(1-1/r)*d^(-1+1/r)*m^((r+1)/(4*r^2)+ε)*sum_(f|m) f^(-1+1/r) <<_ε R_k(m)^(1/r)*x^(1-1/r)*d^(-1+1/r)*m^((r+1)/(4*r^2)+2ε) <= Proposition 2.1; r>=2, ε>0 to be chosen, O_ε(m^ε) summands each O(1).
- (2.g) sum_(n∈𝒜,d|n) 1=(x/(d*k))*(φ(m)/m)+r(d), r(d)<<_(ε,r) R_k(m)^(1/r)*x^(1-1/r)*d^(-1+1/r)*m^((r+1)/(4*r^2)+2ε).
- Fundamental lemma of sieve [7, Theorem 4.1,p.29] with real z>=2,v>=1,z^(2v)<x gives
  sum_(n∈𝒜,gcd(n,q)=1) 1 <= sum_(n∈𝒜, p|gcd(n,q) => p>=z) 1 = ((x/k)*(φ(m)/m)*prod_(p|q,p<z)(1-1/p))*(1+O(v^(-v))) + O_(ε,r)(R_k(m)^(1/r)*x^(1-1/r)*m^((r+1)/(4*r^2)+2ε)*sum_(d<z^(2v), d|q) μ(d)^2*3^ω(d)*d^(-1+1/r)).
- Choose r=ceil(1/(2δ)), so δ>=1/(2r). By (2.e), R_k(m)^(1/r)*x^(1-1/r)*m^((r+1)/(4*r^2))=x*m^(-1/(4r)-δ/r)*m^((r+1)/(4*r^2))=x*m^((1/r)*(1/(4r)-δ))<=x*m^(-δ/(4*r^2)).
- Choose ε=δ/(16*r^2), so m^(2ε)=m^(δ/(8*r^2)).
- Each d-summand O(1) <= r>=2 and 3^ω(d)<<d^(1/2).
- Sieve O-term <<_δ x*m^(-δ/(4*r^2))*m^(δ/(8*r^2))*z^(2v).
- x=R_k(m)*m^(1/4+δ)<=m^(3/4)*m^(1/4+δ)<m^2 => O-term <<_δ x^(1-δ/(16*r^2))*z^(2v).
- z=x^(δ/(64*r^2*v)) => O-term <<_δ x^(1-η'), η'=δ/(32*r^2).
- Fix v large enough that 1+O(v^(-v))<1+β/2.
- Main term <=(x/k)*(φ(mq)/(mq))*(1+β/2)*prod_(p|q,p>=z)(1-1/p)^(-1) <=(x/k)*(φ(mq)/(mq))*(1+β/2)*exp(2*sum_(p|q,p>=z)1/p) <=(x/k)*(φ(mq)/(mq))*(1+β/2)*exp(2*ω(q)/z).
- κ'=δ/(128*r^2*v); if ω(q)<=x^κ', then 2*ω(q)/z<=2*x^(-δ/(128*r^2*v)), exp(2*ω(q)/z)=1+O(x^(-δ/(128*r^2*v))).
- For large x (equivalently m), main term <(x/k)*(φ(mq)/(mq))*(1+β).
- Thus sum_(n∈𝒜,gcd(n,q)=1) 1 <=(x/k)*(φ(mq)/(mq))*(1+β)+O_δ(x^(1-η')); multiply by k <= (3).

[p. 8] Theorem 2.7.
- Replace 1+χ(n)+...+χ(n)^(k-1) by sum_(χ∈widehat(G/H)) χ(n), where widehat(G/H) is the group of characters χ mod m with ker χ containing H. Remaining details left to the reader by author.

[p. 9] Proposition 3.1.
- υ=(1/4+ε/2)/(1/4+ε); y=x^υ>=m^(1/4+ε/2); z=x/y.
- (4) sum_(n<=x) r(n)=sum_(d<=y) χ(d)*sum_(e<=x/d)1 + sum_(e<=z)sum_(d<=x/e) χ(d) - sum_(d<=y)χ(d)*sum_(e<=z)1 <= Dirichlet hyperbola method.
- (3.c) sum_(d<=T) χ(d)<<_ε T^(1-η_0) for all T>=y and some η_0=η_0(ε)>0 <= Proposition 2.1 with k=2, R_k(m)^(1/r)=1.
- Second double sum in (4) <<_δ x^(1-η_0)*sum_(e<=z) e^(η_0-1)<<_δ x*(z/x)^η_0=x*y^(-η_0). [note: subscript δ is printed; this proof uses ε.]
- Third double sum <<_ε z*y^(1-η_0)=x*y^(-η_0).
- First double sum=sum_(d<=y) χ(d)*(x/d+O(1))=x*L(1,χ)-x*sum_(d>y)χ(d)/d+O(y)=x*L(1,χ)+O_ε(x*y^(-η_0))+O(y) <= (3.c), partial summation for tail.
- Collect with y=x^υ: 1-η=max(υ,1-v*η_0). [note: source prints v in the final exponent instead of υ.]

## Computations

[p. 1-12] No computational experiments reported.

## Remarks

[p. 10] Remark. Improving Siegel's lower bound for L(1,χ) boosts the number of primes ℓ in Theorem 1.3; substantial improvements would also have related consequences. Modification of Wolke's argument [27]: for any quadratic character χ mod m,

(3.d) sum_(ℓ<=m, χ(ℓ)=1) 1/ℓ >= (1/2)*log((φ(m)/m)*L(1,χ)*log m)+O(1),

with absolute O(1) constant.
- (1/m)*sum_(n<=m) r(n) >> L(1,χ) <= Proposition 3.1.
- (1/m)*sum_(n<=m)r(n) << (1/log m)*sum_(n<=m) r(n)/n << (1/log m)*(m/φ(m))*exp(2*sum_(ℓ<=m, χ(ℓ)=1) 1/ℓ) <= [22, Theorem 5,p.308].
- (3.d) follows by rearranging and taking logs.

## Cites

[p. 11-12]
- [4] Burgess 1957: character sum estimates underlying (1).
- [6] de Bruijn 1966: smooth-number estimate (3.b).
- [7] Diamond–Halberstam 2008, Theorem 4.1, p.29: fundamental lemma of sieve in Lemma 2.6.
- [11] Hildebrand 1986: Ψ(x,y)~x*ρ(u) in (1.a), used in Lemma 2.5.
- [16] Montgomery–Vaughan 2007, Theorem 11.14, p.372: Siegel lower bound for L(1,χ).
- [18] Norton 1998, Theorem 1.6: character sum bound Proposition 2.1.
- [21] Tenenbaum 1993: main result with A=1 gives Proposition 2.2.
- [22] Tenenbaum 1995, Theorem 5, p.308: nonnegative multiplicative-function bound in final remark.
- [27] Wolke 1969/1970: argument modified for (3.d).
