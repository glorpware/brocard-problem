L040 | pp 1-19 of 19 | done

# Explicit bounds for primes in residue classes

## Results

[p. 5] Theorem 3.1 (ERH). Let E/K be abelian, E != Q, Δ the absolute discriminant of E (Δ -> inf), n the degree of E, σ in G=Gal(E/K).
1. There exists a prime ideal p of K of residue degree 1 with (p,E/K)=σ and N p <= (1+o(1))(log Δ+2n)^2.
2. There exists a degree-1 prime ideal p of K with (p,E/K) equivalent to σ and N p <= (1+o(1))(log Δ)^2.
3. For K=Q there exists a prime p with (p,E/Q)=σ and p <= (1+o(1))(log Δ)^2.
In (1),(2) p may be taken unramified in K/Q. Equivalent elements generate the same subgroup.

Theorem 3.2. If Theorem 3.1 holds for cyclic extensions, then it holds for arbitrary abelian extensions.

Corollary 3.3 (ERH). Theorem 3.1 holds for Galois E/K if σ is replaced by its conjugacy class <σ>.

[p. 6] Corollary 3.4 (ERH). Let m,q be integers with gcd(m,q)=1. There is a prime p ≡ m (mod q) with p <= (1+o(1))(φ(q) log q)^2.

Corollary 3.5 (ERH). For a quadratic field K of discriminant D and class number h, each ideal class contains an unramified degree-1 prime p with N p <= (1+o(1))(h log |D|)^2.

[p. 13] Theorem 5.1 (ERH). Let E/K be a Galois extension of number fields, E != Q, Δ the absolute discriminant of E, n its degree, σ in G=Gal(E/K). There exists a prime ideal p of K with (p,E/K)=σ, of residue degree 1, with N p <= (4 log Δ+2.5n+5)^2. [note: equality to an element σ as printed; for nonabelian G see conjugacy-class interpretation in Corollary 3.3.] Tables 1–3 sharpen the three cases of Theorem 3.1 (see Computations).

[p. 15] Theorem 5.3 (ERH). Let m,q be integers with gcd(m,q)=1. There is a prime p ≡ m (mod q) with p < 2(q log q)^2. [note: printed statement does not restrict q; logarithm and nontrivial bound require q>1.]

## Notation

[p. 3–4] n=absolute degree, Δ=absolute discriminant (>0), n=r1+2r2 (real embeddings r1, complex embeddings 2r2). Subscripts E,K,E/K indicate field/extension; relative discriminant Δ_(E/K) is an ideal. N=absolute norm; prime of K=nonzero prime ideal of its integers; deg p=residue degree. (p,E/K)=Artin symbol. χ denotes both character of G and induced function on integral ideals; χ̂=primitive character inducing χ; Eχ=associated intermediate field; fχ=conductor of Eχ/K. φ=Euler totient, Λ=von Mangoldt function (Λ(p^k)=log N p for prime ideals, zero off prime powers), γ=Euler constant, ω(f)=number of distinct primes dividing f. ζE=Dedekind zeta function, ζ=rational zeta function, L(s,χ̂)=Hecke L-function, ψ(s)=Γ'(s)/Γ(s). E_χ̂=1 for principal χ̂, 0 otherwise. Zero sums restricted to critical strip, with multiplicities. α(χ̂),β(χ̂) nonnegative integers with α+β=r1; for principal χ̂, α=r1, β=0. ψ_ζK=ψ_χ̂ for principal character. Other notation [5,§3]. The paper assumes ζE,ζQ zero-free in Re(s)>1/2 hereafter; results marked ERH or RH use indicated hypothesis, other lemmas unconditional.

[p. 5–6] 0<a<1 real, x=search threshold. The ideal a in S(x,χ) is distinct from scalar exponent a. μ=σ^(-1). p(x),r(x),d(x) are contributions of proper prime powers, primes ramified in K/Q, and powers of primes of degree >1 to (3.2); i(x) is the error for replacing χ by χ̂.

[p. 8–11] I1,I_(1/2),I_(<=0),I_(-a) contour contributions at pole 1, critical-line poles, nonpositive integer poles and pole -a (I_(<=0) also includes integral). I_(-a)=A1+A2. Ψ(x)=sum_(n<x) Λ(n) for integers; θ=prime-only Chebyshev function. D_(K/Q)=different.

## Proofs

### §2. Background

[p. 3–5]
(2.1) ΔE=ΔK^(n_(E/K)) N Δ_(E/K) (tower formula [20,§15]).

(2.2) ζE(s)=prod_χ L(s,χ̂) (Hecke [19]).

(2.3) Δ_(E/K)=prod_χ fχ (conductor-discriminant formula from (2.2), [5,(3.11),(3.12)]).

(2.4) 2ψ(2s)=ψ(s)+ψ(s+1/2)+2 log 2 (duplication).

(2.5) ψ(1+s)=ψ(s)+1/s (recurrence).

(2.6) 4ψ'(2s)=ψ'(s)+ψ'(s+1/2) (differentiate (2.4)).

(2.7) ψ'(1+s)=ψ'(s)-1/s^2 (differentiate (2.5)).

(2.8) L'/L(s,χ̂)=sum_(L(ρ,χ̂)=0) [1/(s-ρ)-1/(2-ρ)]-[ψ_χ̂(s)-ψ_χ̂(2)]-E_χ̂[1/s-1/(s-1)+3/2]+L'/L(2,χ̂) ([5]). [note: principal-character bracket signs are as printed; compare pole at 1.]

(2.9) ψ_χ̂(s)=((r2+α(χ̂))/2)ψ(s/2)+((r2+β(χ̂))/2)ψ((s+1)/2)-n log π/2.

(2.10) ψ_ζE(s)=sum_χ ψ_χ̂(s) (from (2.2),(2.9)).

(2.11) z^a log(1/z)<=1/(ea) for 0<z<=1, 0<a<1.

### §3. Asymptotic bounds

[p. 5] Theorem 3.2. If Theorem 3.1 holds for cyclic extensions, it holds for arbitrary abelian extensions.

- L fixed field of σ in E => E/L cyclic ([12,26]).
- Choose prime P of L satisfying cyclic case; P lies above p of K, N p=N P=rational prime p (P degree 1).
- For all integral x and any prime ℘ of E over P, x^σ ≡ x^(N P)=x^(N p) (mod ℘).
- Replacing ℘ by another prime divisor of p conjugates σ, hence fixes it for abelian G => (p,E/K)=σ.
- Bound on N P gives bound on N p; same reduction for equivalent symbols.

[p. 5] Corollary 3.3 (ERH). Theorem 3.1 holds for Galois E/K with σ replaced by its conjugacy class <σ>.

- Theorem 3.2 proof applies with Artin symbols as conjugacy classes.

[p. 5–6] Theorem 3.1 (ERH). All hypotheses and conclusions in Results.

- Reduce to cyclic G by Theorem 3.2.

(3.1) S(x,χ)=sum_(N a<x) Λ(a)χ(a)(N a/x)^a log(x/N a).

(3.2) sum_χ χ(μ)S(x,χ)=|G| sum_(N a<x; χ(a)=χ(σ)) Λ(a)(N a/x)^a log(x/N a) (character orthogonality; condition for all χ).

- If no primes <x meet case (1), sum_χ χ(μ)S(x,χ)<=p(x)+r(x)+d(x).

(3.3) sum_χ χ(μ)S(x,χ̂)<=i(x)+p(x)+r(x)+d(x).

- Set a=1/loglog Δ; for sufficiently large Δ, 0<a<1.
- sum_χ χ(μ)S(x,χ̂)=x(1+o(1))-(1+o(1))sqrt(x)(log Δ-2n)-O(n(loglog Δ)^2)-log x(log Δ+n loglog Δ) <= §4.2 residue computation. [note: printed as equality, although §4.2 bounds the zero contribution.]
- i(x)=O(log x log Δ loglog n loglog Δ); r(x)=O(log x log Δ loglog Δ) <= Lemmas 4.3,4.13.
- d(x)<=2n sqrt(x)(1+o(1)); p(x)<=2n sqrt(x)(1+o(1)) <= Lemmas 4.12,4.11.
- n=O(log Δ) <= Minkowski.
- x(1+o(1))<=sqrt(x)(log Δ+2n)+log x(log Δ)^(1+o(1)) <= (3.3).
- Assume x>=(log Δ)^2; divide by sqrt(x), square => (1).
- Case (2): substitute zero for p(x) (a prime power with generating symbol in cyclic G has a prime base with generating symbol).
- Case (3): substitute zero for d(x),r(x).

[p. 6] Corollary 3.4 (ERH). For integers m,q with gcd(m,q)=1 there exists prime p ≡ m (mod q), p<=(1+o(1))(φ(q) log q)^2.

- K=Q, E=Q(ω), ω primitive qth root; n=φ(q), Δ<=q^φ(q); d(x)=r(x)=0 as nK=1 => Theorem 3.1(3).

[p. 6–7] Corollary 3.5 (ERH). For quadratic K of discriminant D and class number h, each ideal class contains unramified degree-1 prime p with N p<=(1+o(1))(h log |D|)^2.

- E Hilbert class field of K; E/K unramified => ΔE=|D|^h by (2.1).
- Apply Theorem 3.1 (n=2h, negligible versus log ΔE as |D| grows).

### §4. Technical estimates

[p. 7] Lemma 4.1. If n>=2, sum_(d|n;d>1) φ(n/d)<=φ(n)(e^γ loglog n+2).

- n=sum_(d|n) φ(n/d) => sum_(d|n;d>1) φ(n/d)=n-φ(n)=φ(n)(n/φ(n)-1).
- n/φ(n)<=e^γ loglog n+3 for n>=2 <= [30,(3.41)].

[p. 7] Lemma 4.2. Let E/K be cyclic of degree n, with (primitive) character χ and conductor f, Δ absolute discriminant of E. Then (N f)^φ(n)<=Δ.

- If χ,χ' generate same character subgroup, p ≡ 1 (mod f) => χ(p)=1 => χ'(p)=1; hence f|f'; by symmetry f'|f, so f=f'. Interpret conductors as ray moduli [24].
- φ(n) generating characters => (N f)^φ(n)<=prod_χ N fχ<=Δ by (2.3),(2.1).

[p. 7–8] Lemma 4.3. Under Lemma 4.2 hypotheses, if E/K unramified (in particular E=K), i(x)=0. Otherwise |i(x)|<=((e^γ loglog n_(E/K)+2)/(ea log 2)) log x log ΔE, which is O((log x log Δ loglog n)/a).

(4.1) i(x)=sum_χ χ(μ)S(x,χ̂)-sum_χ χ(μ)S(x,χ).

- Only χ^d with gcd(d,n)>1 can be imprimitive (n relative here; φ(n/d) for each divisor d>1).
- |i(x)|<=sum_(d|n;d>1) φ(n/d) sum_(N p^k<x;p|f) Λ(p^k)(N p^k/x)^a log(x/N p^k).
- <=(1/(ea))(sum_(d|n;d>1) φ(n/d)) sum_(N p^k<x;p|f) Λ(p^k) <= (φ(n)(e^γ loglog n+2)/(ea)) ω(f) log x by (2.11), Lemma 4.1, k<=log x/log N p.
- ω(f)<=log N f/log 2 => |i(x)|<=((e^γ loglog n+2)/(ea log 2)) log x (φ(n) log N f) <= desired bound by Lemma 4.2.
- Unramified => no missing finite Euler factors.

[p. 8] §4.2. Residues (justification [5]):

(4.a) sum_χ S(x,χ̂)χ(μ) = -1/(2πi) $\int_{2-i\infty}^{2+i\infty}$ x^s/(s+a)^2 sum_χ χ(μ)L'/L(s,χ̂) ds = I1+I_(1/2)+I_(<=0)+I_(-a).

[p. 8] Lemma 4.4. I1=x/(1+a)^2.

- Only principal character contributes pole at 1 => formula from (4.a).

[p. 8–9] Lemma 4.5. If s>1, ψ_ζE(s)<=(nE/2)(ψ(s)-log 2π).

- ψ_ζE(s)=((r1+r2)/2)ψ(s/2)+(r1/2)ψ((s+1)/2)-nE log π/2.
- = (nE/2)[(r1/nE)ψ(s/2)+(2r2/nE)(ψ(s/2)+ψ((s+1)/2))/2]-nE log π/2, by (2.9), nE=r1+2r2. [note: first equality has r1 instead of r2 on second digamma term, inconsistent with next equality and (2.9).]
- ψ increasing => ψ(s/2)<(ψ(s/2)+ψ((s+1)/2))/2.
- Bound convex combination by larger term, apply (2.4).

[p. 9] Lemma 4.6 (ERH). If 0<a<1,

(4.b) sum_(ζE(ρ)=0) 1/|ρ+a|^2 <= (log ΔE+nE(ψ(1+a)-log 2π)+2/(a+1)+2/a)/(2a+1),

where zeros have 0<Re(ρ)<1.

- Under ERH, 1/|ρ+a|^2=(1/(2a+1))(1/(1+a-ρ)+1/(1+a-conj(ρ))).
- sum_(ζE(ρ)=0) (1/(1+a-ρ)+1/(1+a-conj(ρ)))=log ΔE+2/(1+a)+2/a+2ψ_ζE(1+a)+2ζE'/ζE(1+a) by [23,(5.11)].
- ζE'/ζE(1+a)<=0 and Lemma 4.5 => (4.b).

[p. 9] Lemma 4.7 (ERH). I_(1/2)<=sqrt(x)/(2a+1) [log ΔE+nE(ψ(1+a)-log 2π)+2/(1+a)+2/a].

- ERH => I_(1/2)<=sqrt(x) sum_χ sum_(L(ρ,χ̂)=0) 1/|ρ+a|^2=sqrt(x) sum_(ζE(ρ)=0) 1/|ρ+a|^2 by (2.2) and triangle inequality (also bounds absolute value).
- Apply Lemma 4.6.

[p. 9–10] Lemma 4.8. |I_(<=0)|<=nE(1/a^2+1/(x(1-a)^2)+3/x^2)=O_a(nE).

- For k=0,1,2,..., term at -k is -x^(-k)/(a-k)^2 sum_χ χ̂(μ) Res_(-k) L'/L(s,χ̂).
- Residues nonnegative (L analytic in left half-plane even for principal character).
- Absolute value <=x^(-k)/(a-k)^2 sum_χ Res_(-k) L'/L(s,χ̂)=x^(-k)/(a-k)^2 Res_(-k) ζE'/ζE(s)<=nE x^(-k)/(a-k)^2 by [5,§2].
- Sum over k>=0, x>=1 => stated bound.

[p. 10] Double pole at s=-a:

(4.c) I_(-a)=-sum_χ χ(μ) (d/ds)[x^s L'/L(s,χ̂)]_(s=-a)
= -(log x)x^(-a) sum_χ χ(μ)L'/L(-a,χ̂)-x^(-a) sum_χ χ(μ)(L'/L)'(-a,χ̂)=A1+A2.

[p. 10–11] Lemma 4.9. |A1| <= (log x)/x^a [sum_(ζE(ρ)=0) (2+a)/|ρ+a|^2+(nE/2)(ψ(-a/2)-ψ((1-a)/2)+4-2 log 2)+1/a].

- Expand sum_χ χ(μ)L'/L(-a,χ̂) using (2.9) as cited in source (logarithmic derivative is (2.8)).
- Zero term: |sum_χ sum_(L(ρ,χ̂)=0) χ(μ)[1/(-a-ρ)-1/(2-ρ)]|<=sum_(ζE(ρ)=0) |1/(ρ+a)+1/(2-ρ)|<=sum_(ζE(ρ)=0) (2+a)/|ρ+a|^2 since zeros closer to -a than to 2.
- Gamma term sum_χ χ(μ)(ψ_χ̂(-a)-ψ_χ̂(2)) equals sum_χ χ(μ)[((r2+α(χ̂))/2)(ψ(-a/2)-ψ(1))+((r2+β(χ̂))/2)(ψ((1-a)/2)-ψ(3/2))].
- 0<a<1 => ψ(-a/2)-ψ(1)>0; ψ((1-a)/2)-ψ(3/2)<0; absolute value <=sum_χ [(nK/2)(ψ(-a/2)-ψ(1))-(nK/2)(ψ((1-a)/2)-ψ(3/2))]<=(nE/2)[ψ(-a/2)-ψ(1)-ψ((1-a)/2)+ψ(3/2)].
- Principal term -sum_χ χ(μ)E_χ̂[1/(-a)-1/(-a-1)+3/2]=1/a-1/(a+1)-3/2, absolute value <=1/a.
- |sum_χ χ(μ)L'/L(2,χ̂)|<=sum_χ sum_a Λ(a)/(N a)^2<=-n_(E/K)ζK'/ζK(2)<=-nE ζ'/ζ(2)<nE since ζ'/ζ(2)=-0.569960... .
- ψ(3/2)-ψ(1)+2=4-2 log 2 => combine four bounds, multiply by log x/x^a.
- Under ERH, Lemma 4.6 bounds zero sum.

[p. 11] Lemma 4.10. |A2| <= (1/x^a)[sum_(ζE(ρ)=0) 1/|ρ+a|^2+nE(ψ'(2-a)+1/(1-a)^2+1/a^2)+1/a^2+1/(1+a)^2].

- Differentiate (2.9) (source citation; logarithmic derivative is (2.8)) to represent sum_χ χ(μ)(L'/L)'(-a,χ̂).
- |sum_χ χ(μ)ψ'_χ̂(-a)|<=sum_χ ψ'_χ̂(-a)=ψ'_ζE(-a)=(nE/4)[ψ'(-a/2)+ψ'((1-a)/2)], as printed; ψ' positive. [note: last equality is printed, but in general the symmetric expression is an upper bound rather than equality.]
- Apply (2.6),(2.7) twice => gamma term; estimate zero and principal terms => bound.

[p. 11–12] Lemma 4.11. p(x)<=2nE(sqrt(x)+O(x^(1/3))).

- p(x)<=|G| sum_(N p^k<x;k>1) Λ(p^k)(N p^k/x)^a log(x/N p^k)<=n_(E/K) sum_(N p^k<x;k>1) Λ(p^k) log(x/N p^k) since (N p^k/x)^a<=1.
- For rational prime p, sum_(p_ideal|p) Λ(p_ideal^k) log(x/N p_ideal^k)<=nK Λ(p^k) log(x/p^k) (contributing powers).
- n_(E/K)nK=nE => p(x)<=nE sum_(p^k<x;k>1) Λ(p^k) log(x/p^k).
- =nE int_1^x log(x/t) d(Ψ(t)-θ(t))=nE int_1^x (Ψ(t)-θ(t))/t dt by integration by parts; asymptotic 2nE(sqrt(x)+O(x^(1/3))).
- Ψ(t)-θ(t)<1.001 sqrt(t)+(4/3)t^(1/3) for t>0 <= [11,Theorems 2,4,5].

(4.2) p(x)<=2nE(1.001 sqrt(x)+2x^(1/3)) (integrate).

(4.3) p(x)<=(nE/(ea))(1.001 sqrt(x)+(4/3)x^(1/3)) (use (2.11) before summing; better for a near 1).

[p. 12] Lemma 4.12 (RH). If nK>1, d(x)<=2nE(sqrt(x)+O(x^(1/4))). If nK=1, d(x)=0.

- d(x)<=|G| sum_(N p^k<x;deg p>1) Λ(p^k)(N p^k/x)^a log(x/N p^k).
- For p_ideal|p, deg p_ideal>1 => N p_ideal>=p^2; as in Lemma 4.11, d(x)<=nE sum_(p^(2k)<x) Λ(p^k) log(x/p^(2k))=2nE sum_(p^k<sqrt(x)) Λ(p^k) log(sqrt(x)/p^k).
- =2nE int_1^sqrt(x) log(sqrt(x)/t) dΨ(t)=2nE int_1^sqrt(x) Ψ(t)/t dt=2nE(sqrt(x)+O(x^(1/4))) under RH.
- Ψ(t)<1.04t <= [30,(3.35)].

(4.4) d(x)<=2nE(1.04 sqrt(x)).

(4.5) d(x)<=(nE/(ea))(1.04 sqrt(x)) (use (2.11)).

- nK=1 => no primes of degree >1.

[p. 13] Lemma 4.13. If nK>1, r(x)<=(log x/(ea log 2)) log ΔE. If nK=1, r(x)=0.

- r(x)<=|G| sum_(N p^k<x;p ramified) Λ(p^k)(N p^k/x)^a log(x/N p^k).
- Ramified primes of K/Q exactly those dividing D_(K/Q) [24,p.62].
- r(x)<=(n_(E/K) log x/(ea log 2)) sum_(N p<x;p ramified) log N p<=(n_(E/K) log x/(ea log 2)) log N D_(K/Q) by (2.11).
- =(n_(E/K) log x/(ea log 2)) log ΔK <= (log x/(ea log 2)) log ΔE by (2.1).
- nK=1 => no ramified primes in K/Q.

### §5. Explicit bounds

[p. 13] Theorem 5.1 (ERH). For Galois E/K, E != Q, Δ absolute discriminant of E, n its degree, σ in G=Gal(E/K), a degree-1 prime ideal p of K with (p,E/K)=σ exists with N p<=(4 log Δ+2.5n+5)^2.

- Use cyclic reduction, (3.3),(4.a) and §4 estimates to bound I1 by exceptional and other residue contributions.
- Compute explicit coefficients as in §5.3 (Computations); no separate numerical calculation for the uniform triple is supplied.
- Tables 1,2,3 (pp.14–15) sharpen the three cases of Theorem 3.1: put p(x)=0 for equivalent symbols, d(x)=r(x)=0 for K=Q. Infeasible cells by Minkowski.

[p. 15] Lemma 5.2. Let K=Q and E=Q(ω), ω primitive qth root of unity. Then i(x)<=(log x/(ea log 2)) log Δ.

- For each χ modulo q let χ̂ induce χ with conductor q̂.
- |S(x,χ)-S(x,χ̂)|<=(1/(ea)) sum_(p^k<x;p|q) Λ(p)<=(1/(ea)) sum_(p|q) log p floor(log x/log p)<=ω(q) log x/(ea) by (2.11).
- ω(q)<=log_2 q, Δ<=q^φ(q); sum over φ(q) characters => claimed bound, as in paper. [note: last discriminant inequality has opposite direction to that needed to deduce the bound from φ(q) log q; printed proof does not give the needed comparison.]

[p. 15–16] Theorem 5.3 (ERH). For integers m,q with gcd(m,q)=1, prime p ≡ m (mod q) exists with p<2(q log q)^2.

- q>=1000 => n=φ(q)>170 by [30,(3.41)].
- E=Q(ω), ω primitive qth root => Δ=q^φ(q)/prod_(p|q) p^(φ(q)/(p-1)).
- Δ>=(q/2)^(φ(q)/2)>=22^170.
- Improve program using Lemma 5.2 and lower bounds on Δ,n => p<=(1.1 log Δ+0.7n+11)^2 <= (1.1q log q+0.7q+11)^2.
- q>=1000 => <=(1.3q log q)^2<2(q log q)^2.
- q<=1000: second program finds least p ≡ m (mod q) for all coprime pairs, yielding p<=1.56(q log q)^2.

## Computations

[p. 14] Tables 1–3. Each (A,B,C) gives N p<=(A log ΔE+B n+C)^2, n=deg(E/Q). — denotes impossible combinations by Minkowski. Both halves of each table joined.

Table 1. deg p=1, (p,E/K)=σ.

| log ΔE | 2 | 3–4 | 5–9 | 10–14 | 15–49 | 50+ |
|---|---|---|---|---|---|---|
| 1–5 | (3.798,2.59,4.7) | — | — | — | — | — |
| 5–10 | (3.039,2.12,4.6) | (3.075,1.98,4.6) | — | — | — | — |
| 10–25 | (2.614,1.97,4.9) | (2.77,1.9,4.7) | (2.879,1.81,4.6) | (2.373,1.67,4.7) | — | — |
| 25–100 | (2.111,1.86,5.3) | (2.229,1.8,5.2) | (2.371,1.74,5) | (2.359,1.7,4.9) | (2.249,1.6,4.7) | — |
| 100–1000 | (1.574,1.89,6.3) | (1.641,1.82,6.1) | (1.725,1.75,5.9) | (1.742,1.72,5.8) | (1.796,1.65,5.6) | (1.743,1.48,4.9) |
| 1000–10000 | (1.163,2.77,9.8) | (1.183,2.61,9.4) | (1.21,2.44,8.9) | (1.219,2.38,8.7) | (1.239,2.23,8.3) | (1.336,1.37,5.2) |
| 10000–100000 | (1.042,3.17,17.9) | (1.047,3.25,17) | (1.054,3.36,16) | (1.057,3.39,15.6) | (1.062,3.45,15.1) | (1.196,1.29,5.3) |
| 100000+ | (1.011,2.23,45.7) | (1.013,2.26,42.9) | (1.014,2.3,39.6) | (1.015,2.31,38.5) | (1.016,2.34,36.6) | (1.019,2.41,32.9) |

Table 2. deg p=1, (p,E/K) equivalent to σ.

| log ΔE | 2 | 3–4 | 5–9 | 10–14 | 15–49 | 50+ |
|---|---|---|---|---|---|---|
| 1–5 | (4.251,0.58,4.9) | — | — | — | — | — |
| 5–10 | (3.231,-0.02,4.7) | (3.316,-0.1,4.6) | — | — | — | — |
| 10–25 | (2.717,-0.15,4.9) | (2.93,-0.18,4.8) | (3.133,-0.21,4.7) | (2.58,-0.28,4.8) | — | — |
| 25–100 | (2.151,-0.23,5.3) | (2.293,-0.25,5.2) | (2.486,-0.27,5) | (2.57,-0.27,5) | (2.509,-0.29,5) | — |
| 100–1000 | (1.582,-0.21,6.3) | (1.653,-0.24,6.1) | (1.749,-0.26,5.9) | (1.787,-0.27,5.8) | (1.884,-0.29,5.6) | (2.192,-0.31,5.3) |
| 1000–10000 | (1.164,0.23,9.8) | (1.184,0.16,9.4) | (1.211,0.08,8.9) | (1.222,0.06,8.7) | (1.243,0,8.4) | (1.331,-0.12,7.5) |
| 10000–100000 | (1.042,0.4,17.9) | (1.047,0.44,17) | (1.054,0.5,15.9) | (1.057,0.52,15.6) | (1.062,0.55,15) | (1.096,0,8.5) |
| 100000+ | (1.011,-0.03,41.2) | (1.012,0,37.4) | (1.014,0.01,36) | (1.014,0.02,35) | (1.016,0.04,33.4) | (1.019,0.08,30.2) |

[p. 15] Table 3. K=Q, (p,E/Q)=σ (bound on rational p).

| log ΔE | 2 | 3–4 | 5–9 | 10–14 | 15–49 | 50+ |
|---|---|---|---|---|---|---|
| 1–5 | (3.29,1.48,4.9) | — | — | — | — | — |
| 5–10 | (2.662,0.75,4.8) | (2.808,0.58,4.7) | — | — | — | — |
| 10–25 | (2.301,0.52,5) | (2.524,0.45,4.9) | (2.736,0.35,4.7) | (2.303,0.19,4.8) | — | — |
| 25–100 | (1.881,0.34,5.5) | (2.035,0.27,5.3) | (2.231,0.21,5.1) | (2.297,0.19,5) | (2.228,0.1,4.9) | — |
| 100–1000 | (1.446,0.23,6.8) | (1.527,0.17,6.4) | (1.629,0.11,6.1) | (1.667,0.09,6) | (1.745,0.04,5.8) | (1.755,0,5.7) |
| 1000–10000 | (1.125,0.63,10.9) | (1.148,0.5,10.2) | (1.178,0.37,9.5) | (1.189,0.32,9.2) | (1.212,0.24,8.8) | (1.257,0,7.3) |
| 10000–100000 | (1.032,0.44,20.2) | (1.038,0.5,18.7) | (1.046,0.56,17.3) | (1.049,0.59,16.8) | (1.054,0.63,16) | (1.095,0,8.2) |
| 100000+ | (1.008,-0.06,47.7) | (1.01,-0.03,41.9) | (1.012,0,37.8) | (1.012,0,37.8) | (1.014,0.02,35.9) | (1.017,0.07,31.8) |

[p. 16–17] §5.3. Explicit-bound program for Theorems 5.1,5.3.

Inputs: lower/upper n_- , n_+ and Δ_- , Δ_+, theorem/case. Turbo C++, CompuAdd 486/33MHz, 80-bit floating-point long double, ψ,ψ' via McCullagh [27]. No elapsed time or rounding/error certification reported.

Bottom layer:
- For p(x),d(x),i(x),r(x),I_(<=0),I_(1/2),A1,A2 compute triples (v0,v1,v2) bounding absolute contributions by v0 log Δ+v1 n+v2 using §4; v_i depend on x,a, v0 for i(x) also on n_+.
- If multiple bounds apply, return smaller (e.g. (4.2),(4.3)).
- Example x=100, a=0.5: I_(1/2) triple = (sqrt(x)/(2a+1), sqrt(x)(ψ(1+a)-log 2π)/(2a+1), 2sqrt(x)/((a+1)(2a+1))+2sqrt(x)/(a(2a+1))) <= (5,-9.01,26.7).
- Sum triples to Σ bounding I1=x/(1+a)^2 under nonexistence.

(5.a) T(x,a)=(t0,t1,t2)=((1+a)^2/sqrt(x))Σ; inequality sqrt(x)<=T(x,a) (paper's shorthand for its scalar evaluation t0 log Δ+t1 n+t2).

Middle layer:
- Given x minimize maximal bound over specified ranges: t0 log Δ_+ + t1 n*+t2=(log Δ_+,n*,1)·T(x,a), n*=n_+ if t1>0, n*=n_- if t1<0.
- Optimize a by Fibonacci unimodal minimization, write opt(x).

Top layer:

(5.b) val(x)=(log Δ_-,n*,1)·T(x,opt(x)), now n*=n_- if t1>0, n*=n_+ if t1<0; retain n_+ in estimate for i(x).

- Coefficients of T(x,opt(x)) decreasing with x => val(x) decreasing (as asserted).
- Require x<=(val(x))^2; maximize x => x=(val(x))^2.
- Other Δ,n in ranges only increase scalar evaluation => N p<=(t0 log Δ+t1 n+t2)^2 for (t0,t1,t2)=T(x,opt(x)).
- Assume x>=(log Δ_-)^2 and x<=[val((log Δ_-)^2)]^2; bisect (val(x))^2-x on interval.

Additional remarks (numbered in §5.3, p.17):
1. If Δ_+ unspecified use 1000n_+ (as printed); Δ_+ only appears in middle layer, emphasizing leading coefficient.
2. If n_+ unspecified, use Minkowski to bound n by log Δ_+; if Δ_+ also unspecified use sqrt(x) instead since sqrt(x)>=log Δ. Then n_+ changes with x and affects i(x)'s leading coefficient. Paper argues larger n permits larger x and smaller leading coefficient for i(x), preserving validity.
3. Explicit Minkowski-type inequality from 0<sum_(ζE(ρ)=0;Re(ρ)=1/2) 1/|ρ+a|^2 and Lemma 4.6:
   
   (5.c) nE < (log ΔE+2/(a+1)+2/a)/(log 2π-ψ(1+a)).
   
   Minimize over a; technique due to Stark and Odlyzko.

[p. 15–16] Arithmetic progressions: rerun with Lemma 5.2, n>170, Δ>=22^170 (q>=1000) => bound (1.1 log Δ+0.7n+11)^2. Second program computes least primes in all coprime classes for q<=1000 => p<=1.56(q log q)^2. Neither elapsed time nor enumeration code supplied.

## Remarks

[p. 2–3] For proper subgroup G of (Z/pZ)* the least prime outside G is O((log p)^2) under ERH [4]; least primitive root mod p is O((log p)^6) under ERH [32]; present method gives O((p log p)^2) in both cases. Authors expect growth rates not optimal: taking absolute values of oscillatory terms discards cancellation. Probabilistic models [8,18,36] suggest least p ≡ m (mod q) is O(φ(q)(log q)^2); ERH estimates essentially square the scale. Computational investigation proposed. [omitted: illustrative special-case proof sketch, p. 3; full argument in §3–4.]

[p. 7] Can 2n in Theorem 3.1(1) be eliminated? Proof permits any coefficient larger than ψ(1)-log 2π-4=1.584907... [note: expression and decimal inconsistent as printed; no replacement made]. If E/Q abelian, n/log Δ=o(1). If Gal(E/Q) solvable in r steps, Ankeny [3] gives n/log Δ=O(1/(log iterated r times of n)). Some condition on E seems necessary: infinite class field towers [15,16,p.46] imply n/log Δ need not tend to zero. Alternatively bound n via discriminant bounds [28].

[p. 13] For smaller n better bounds may be possible by explicit computations.

## Cites

[p. 3–19] References as numbered in the paper (argument and estimate dependencies only).

- [1] Abramowitz & Stegun 1970: digamma/trigamma identities and properties.
- [3] Ankeny 1951: n/log Δ bound in solvable extensions.
- [4] Ankeny 1952: small prime outside a proper subgroup under ERH.
- [5] Bach 1990: notation, explicit formulas (3.11),(3.12), contour justification, residues §2.
- [8] Bach & Huelsbergen 1993: probabilistic expectations for least primes/generators.
- [11] Costa Pereira 1985: Theorems 2,4,5, bound for Ψ-θ.
- [12] Deuring 1935: cyclic reduction of Chebotarev.
- [15] Golod & Shafarevich 1964: infinite class field towers.
- [16] Hasse 1970: tower consequence for degree/discriminant (p.46).
- [18] Heath-Brown 1978: probabilistic scale for least primes.
- [19] Heilbronn 1967: Hecke factorization.
- [20] Hilbert 1897: discriminant tower formula §15.
- [23] Lagarias & Odlyzko 1977: zero-sum identity (5.11).
- [24] Lang 1970: ray modulus interpretation of conductor; ramification/different (p.62).
- [26] MacCluer 1967: reduction of Chebotarev to cyclic case.
- [27] McCullagh 1981: evaluation of digamma and derivatives.
- [28] Odlyzko 1990: discriminant bounds.
- [30] Rosser & Schoenfeld 1962: n/φ(n) (3.41), Ψ(t)<1.04t (3.35).
- [32] Shoup 1992: primitive-root bound under ERH.
- [36] Wagstaff 1979: probabilistic/empirical least-prime scale.
