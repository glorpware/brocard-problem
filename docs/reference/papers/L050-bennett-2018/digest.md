L050 | pp 1-31 of 103 | partial

# Explicit bounds for primes in arithmetic progressions

## Results

[p. 4] **Theorem 1.1.** Let q >= 3 be an integer and a an integer coprime to q. There exist explicit positive constants c_ψ(q), x_ψ(q) such that

(1.9) |ψ(x;q,a) - x/φ(q)| < c_ψ(q) x/log x for all x >= x_ψ(q).

Moreover c_ψ(q) <= c_0(q), x_ψ(q) <= x_0(q), where

(1.10) c_0(q) = 1/840 if 3 <= q <= 10^4; 1/160 if q > 10^4.

(1.11) x_0(q) = 8*10^9 if 3 <= q <= 10^5; exp(0.03 sqrt(q) log^3 q) if q > 10^5.

[p. 5] **Theorem 1.2.** Let q >= 3 be an integer and a an integer coprime to q. There exist explicit positive constants c_θ(q), x_θ(q) such that

(1.12) |θ(x;q,a) - x/φ(q)| < c_θ(q) x/log x for all x >= x_θ(q).

Moreover c_θ(q) <= c_0(q), x_θ(q) <= x_0(q), with (1.10), (1.11).

**Theorem 1.3.** Let q >= 3 be an integer and a an integer coprime to q. There exist explicit positive constants c_π(q), x_π(q) such that

(1.13) |π(x;q,a) - Li(x)/φ(q)| < c_π(q) x/(log x)^2 for all x >= x_π(q).

Moreover c_π(q) <= c_0(q), x_π(q) <= x_0(q), with (1.10), (1.11).

(1.a) Individual constants for 3 <= q <= 10 (columns in the order of the paper):

| q | c_ψ(q) | c_θ(q) | c_π(q) | x_ψ(q) | x_θ(q) | x_π(q) |
|---|---|---|---|---|---|---|
|3|0.0003964|0.0004015|0.0004187|576470759|7932309757|7940618683|
|4|0.0004770|0.0004822|0.0005028|952930663|4800162889|5438260589|
|5|0.0003665|0.0003716|0.0003876|1333804249|3374890111|3375517771|
|6|0.0003964|0.0004015|0.0004187|576470831|7932309757|7940618683|
|7|0.0004584|0.0004657|0.0004857|686060664|1765650541|1765715753|
|8|0.0005742|0.0005840|0.0006091|603874695|2261078657|2265738169|
|9|0.0005048|0.0005122|0.0005342|415839496|929636413|929852953|
|10|0.0003665|0.0003716|0.0003876|1333804249|3374890111|3375517771|

(1.14) |θ(x;3,a) - x/2| < 4.015*10^(-4) x/log x for all x >= 7,932,309,757 and a in {1,2}.

- For 3 <= q <= 10^5, x_ψ(q), x_θ(q), x_π(q) are best-possible thresholds for their respective error bounds; c_ψ(q) <= c_θ(q) <= c_π(q) <= c_0(q).
- [p. 6] For q > 10^5, c_ψ(q) = c_θ(q) = c_π(q) = c_0(q), x_ψ(q) = x_θ(q) = x_π(q) = x_0(q) = exp(0.03 sqrt(q) log^3 q).

(1.15) |π(x) - Li(x)| < 0.0008375 x/log^2 x for all x >= 1,474,279,333.

- <= Theorem 1.3 with q=3 and computations in Appendix A.8. Stronger than [43, Theorem 2] for 1,474,279,333 <= x < 10^621.

**Theorem 1.4.** Let q >= 3 be an integer and a an integer coprime to q. Suppose c_π(q) φ(q) < 1. Then for x > x_π(q),

(1.16) x/(φ(q) log x) < π(x;q,a) < (x/(φ(q) log x))(1 + 5/(2 log x)).

**Theorem 1.5.** Let q >= 3 be an integer and a an integer coprime to q. Suppose c_π(q) φ(q) < 1. Then either p_n(q,a) <= x_π(q) or

(1.17) n φ(q) log(n φ(q)) < p_n(q,a) < n φ(q)(log(n φ(q)) + (4/3) loglog(n φ(q))).

**Corollary 1.6.** Let 1 <= q <= 1200 be an integer and a an integer coprime to q.
- For all x >= 50q^2, x/(φ(q) log x) < π(x;q,a) < (x/(φ(q) log x))(1 + 5/(2 log x)).
- [p. 7] For all positive integers n such that p_n(q,a) >= 22q^2, n φ(q) log(n φ(q)) < p_n(q,a) < n φ(q)(log(n φ(q)) + (4/3) loglog(n φ(q))).
- Thresholds 50q^2 and 22q^2 are envelopes fitted to computations for x < x_π(q), 1 <= q <= 1200 (Appendix A.7).

**Corollary 1.7.** Let a,q be integers with 1 <= q <= 10^5 and gcd(a,q)=1. If x >= 10^3,
- |ψ(x;q,a) - x/φ(q)| < 0.19 x/log x.
- |θ(x;q,a) - x/φ(q)| < 0.40 x/log x.
- |π(x;q,a) - Li(x)/φ(q)| < 0.53 x/log^2 x.

Moreover, if x >= 10^6,
- |ψ(x;q,a) - x/φ(q)| < 0.011 x/log x.
- |θ(x;q,a) - x/φ(q)| < 0.024 x/log x.
- |π(x;q,a) - Li(x)/φ(q)| < 0.027 x/log^2 x.

**Corollary 1.8.** Let a,q be integers with q >= 3, gcd(a,q)=1. Suppose x >= exp(8 sqrt(q) log^3 q). Then
- max{|ψ(x;q,a) - x/φ(q)|, |θ(x;q,a) - x/φ(q)|} < (1/160) x/log x.
- |π(x;q,a) - Li(x)/φ(q)| < (1/160) x/log^2 x.
- For q >= 58 the restriction on x can be weakened to x >= exp(0.03 sqrt(q) log^3 q) (Appendix A.9).

[p. 8] **Theorem 1.9.** Let q,a be integers with 1 <= q <= 10^5, gcd(a,q)=1, and suppose x <= x_2(q), where

(1.18) x_2(q) =
- 10^12 if q=1;
- x_2(q/2) if q ≡ 2 (mod 4);
- 4*10^13 if q in {3,4,5};
- 10^13 if 5 < q <= 100, q not ≡ 2 (mod 4);
- 10^12 if 100 < q <= 10^4, q not ≡ 2 (mod 4);
- 10^11 if 10^4 < q <= 10^5, q not ≡ 2 (mod 4).

Then
- max_(1<=y<=x) |ψ(y;q,a) - y/φ(q)| <= 1.745 sqrt(x).
- max_(1<=y<=x) |θ(y;q,a) - y/φ(q)| <= 2.072 sqrt(x).
- max_(1<=y<=x) |π(y;q,a) - Li(y)/φ(q)| <= 2.734 sqrt(x)/log x.

Extremal cases for each function correspond to q=2; sharper bounds for most individual moduli in Appendix A.3.

[p. 9] **Proposition 1.10.** If χ is a primitive quadratic character of conductor q > 6677, L(1,χ) > 12/sqrt(q).

**Proposition 1.11.** Let q >= 3 be an integer and χ a quadratic character modulo q. If β > 0 is real and L(β,χ)=0, then β <= 1 - 40/(sqrt(q) log^2 q).

**Proposition 1.12.** Let q >= 10^5 be an integer and χ a Dirichlet character (mod q). Then |b(χ)| <= 0.2515 q log q. This includes primitive and imprimitive χ.

## Notation

[p. 3] p always prime; φ Euler's totient; log natural; f(x) ~ g(x) means lim_(x->inf) f(x)/g(x)=1.

(1.1) π(x) = sum_(p<=x) 1 ~ x/log x.

(1.2) θ(x) = sum_(p<=x) log p ~ x; ψ(x) = sum_(p^n<=x) log p ~ x.

(1.3) Classical errors |π(x)-Li(x)|, |θ(x)-x|, |ψ(x)-x|.

(1.4) Li(x) = int_2^x dt/log t ~ x/log x.

(1.5) For relatively prime positive integers a,q, θ(x;q,a) = sum_(p<=x, p≡a mod q) log p; ψ(x;q,a) = sum_(p^n<=x, p^n≡a mod q) log p (prime powers).

(1.6) π(x;q,a) = sum_(p<=x, p≡a mod q) 1.

(1.7) Errors |π(x;q,a)-Li(x)/φ(q)|, |θ(x;q,a)-x/φ(q)|, |ψ(x;q,a)-x/φ(q)|.

(1.8) Chebyshev-type example: |ψ(x;q,a)-x/φ(q)| < δ_(q,a) x/φ(q) for small positive δ_(q,a) and all sufficiently large x; de la Vallée Poussin-type means an error of genuinely smaller order than the main term.

[p. 6] p_n(q,a) = nth smallest prime ≡ a (mod q).

[p. 9] b(χ) = constant term of Laurent expansion of L'/L(s,χ) at s=0 (Definition 6.6).

[p. 10–11] Modulus q includes primitive and imprimitive characters χ; q* = conductor of χ, χ* = inducing primitive character modulo q*. There are φ(q) characters modulo q.

(2.1) L(s,χ) = sum_(n>=1) χ(n)/n^s for Re s > 1, by analytic continuation elsewhere.

(2.2) Z(χ) = {ρ in C : 0 < β < 1, L(ρ,χ)=0}, multiset with multiplicities; ρ=β+iγ. No imaginary-axis zeros; Z(χ)=Z(χ*). By symmetry and functional equation, ρ in Z(χ) => 1-conj(ρ)=1-β+iγ in Z(χ).

(2.a) GRH(H): ρ in Z(χ), |γ| <= H => β=1/2.

## Proofs

### [p. 3] §1. Introduction and statement of results

- PDF pp. 1–2 contain the abstract and contents (excluded by protocol); the mathematical text starts on p. 3.
- Statements and constants (1.9)–(1.18) above. Proofs of Theorems 1.1–1.5 are deferred to §§4.4, 5.1, 5.2, 6.3, 6.4; Corollary 1.6 to §5.2 and Appendix A.7; Corollaries 1.7–1.8 to Appendices A.8–A.9; Theorem 1.9 to Appendix A.3. Proposition 1.10 in Appendix A.10; Propositions 1.11–1.12 in §§6.1–6.2. [omitted: these proofs are beyond the present coverage, pp. 32–98]
- [p. 9] Explicit formula motivating the proof (ρ runs through critical-strip zeros of ζ in increasing |Im ρ|):
(1.b) lim_(ε->0) (ψ(x-ε)+ψ(x+ε))/2 = x - sum_ρ x^ρ/ρ - log(2π) + (1/2)log(1-1/x^2).
- Bound ψ first, then θ and π. Ingredients: zero-free regions [17,23], zero-counting estimates [42], verified GRH to finite heights [31], and explicit bounds for L(1,χ), exceptional real zeros and b(χ).

### [p. 10] §2. Preparation of the upper bound for |ψ(x;q,a) - x/φ(q)|, q <= 10^5

#### [p. 11] §2.1 Previous work based on the explicit formula

**Proposition 2.1.** Let q be a positive integer and a an integer coprime to q; x>2, H>=1 real; m a positive integer; 0<δ<(x-2)/(mx) real. Suppose every Dirichlet L-function modulo q satisfies GRH(1). Then

(2.3) (φ(q)/x)|ψ(x;q,a)-x/φ(q)| < U_(q,m)(x;δ,H) + mδ/2 + V_(q,m)(x;δ,H) + W_q(x),

where [p. 12]

(2.4) A_m(δ) = δ^(-m) sum_(j=0..m) binom(m,j)(1+jδ)^(m+1).

(2.5) U_(q,m)(x;δ,H) = A_m(δ) sum_(χ mod q) sum_(ρ in Z(χ), |γ|>H) x^(β-1)/|ρ(ρ+1)...(ρ+m)|.

(2.6) V_(q,m)(x;δ,H) = (1+mδ/2) sum_(χ mod q) sum_(ρ in Z(χ), |γ|<=H) x^(β-1)/|ρ|.

(2.7) W_q(x) = (φ(q)/x)((1/2 + sum_(p|q) 1/(p-1)) log x + 4 log q + 13.4).

- Cited directly from [33, Theorem 4.3.1, p.415], also [6, Theorem 2, pp.1139–40], modifying [21, Theorem 3.6] and [34]. No proof reproduced by paper.
- m-fold integration over an interval of length δx smooths the explicit formula; U bounds high zeros, V low zeros, mδ/2 unsmoothing, W correction from using primitive characters to exclude imaginary-axis zeros.
- For q<=10^5 choose H<=10^8/q so GRH(H) holds by [31]; δ tends to 0 roughly as exp(-c sqrt(log x)). U nearly δ/2 by choice of δ; U + mδ/2 dominates for most moduli, V for very small moduli.

#### [p. 13] §2.2 Some useful facts about the zeros of L-functions

**Definition 2.2.** N(T,χ) = #{ρ in Z(χ): |γ|<=T} with multiplicity (0<β<1).

**Proposition 2.3.** Let χ_0 be the principal character for any modulus q. If T>e, then

(2.8) |N(T,χ_0) - ((T/π) log(T/(2πe)) + 7/4)| < 0.34 log T + 3.996 + 25/(24πT).

- Write N(T) for number of critical-strip ζ zeros with imaginary part between 0 and T, S(T)=(1/π)arg ζ(1/2+iT).
(2.9) |S(T)| <= 0.17 log T + 1.998 for T>e <= [40, Theorem 1].
(2.b) |N(T) - ((T/(2π))log(T/(2πe))+7/8)| <= (1/(4π)) arctan(1/(2T)) + (T/(4π))log(1+1/(4T^2)) + 1/(3πT) + |S(T)| for T>=1 <= [41, (2.5)].
- [p. 14] N(T,χ_0)=2N(T). LHS (2.8) <= 2((1/(4π))arctan(1/(2T)) + (T/(4π))log(1+1/(4T^2)) + 1/(3πT) + 0.17 log T + 1.998) <= (2.9),(2.b).
- arctan y <= y and log(1+y)<=y for y>=0 => LHS <= 2(1/(8πT)+1/(16πT)+1/(3πT)+0.17 log T+1.998), giving (2.8).

**Definition 2.4.** C_1=0.399, C_2=5.338.

**Proposition 2.5.** Let χ have conductor q*. If T>=1,

(2.10) |N(T,χ) - (T/π)log(q*T/(2πe))| < C_1 log(q*T) + C_2.

- For nonprincipal χ, <= [42, Theorem 1], sharpening [21, Theorem 2.1].
- Principal χ: q*=1; (2.8) implies (2.10) for T>=1014; 1<=T<=1014 checked computationally (Appendix A.1).

**Definition 2.6.** h_3(d)=30,610,046,000 if d=1; 10^8/d if 1<d<=10^5.

**Proposition 2.7 (Platt).** Let χ have conductor d<=10^5. If ρ=β+iγ is a zero of L(s,χ) and |γ|<=h_3(d), then β=1/2.
- <= [31] (details [29]): verified GRH(10^8/q*) for every Dirichlet L-function with q*<=4*10^5; [30] verified GRH(30,610,046,000) for ζ(s), confirming [12].
- [note: statement says “a zero” rather than “a nontrivial zero”; GRH(H) is defined on Z(χ) in (2.a).]

#### [p. 14–15] §2.3 Upper bounds for V_(q,m)(x;δ,H), exploiting verification of GRH up to bounded height

**Definition 2.8.** For positive real d,t,

(2.c) Θ(d,t) = (1/(2π))log^2(dt/(2πe)) - (C_1 log(edt)+C_2)/t.

(2.d) ∂Θ(d,t)/∂t = ((t/π)log(dt/(2πe))+C_1 log(dt)+C_2)/t^2.

**Definition 2.9.** φ*(d) is the number of primitive characters modulo d.

(2.e) sum_(d|q) φ*(d)=φ(q); φ*(d)=d prod_(p||d)(1-2/p) prod_(p^2|d)(1-1/p)^2 <= [16, p.46].

**Definition 2.10.** Suppose χ has conductor q*. Define, for H_0>=1,

(2.f) ν_1(χ,H_0) = -Θ(q*,H_0) - N(H_0,χ)/H_0 + sum_(ρ in Z(χ*), |γ|<=H_0) 1/sqrt(γ^2+1/4).

For 0<=H_0<1,

(2.g) ν_1(χ,H_0) = -Θ(q*,1) + sum_(ρ in Z(χ*), |γ|<=H_0) 1/sqrt(γ^2+1/4) + (1/sqrt(H_0^2+1/4)-1) floor((1/π)log(q*/(2πe))+C_1 log q*+C_2) - N(H_0,χ)/sqrt(H_0^2+1/4).

For each positive integer q and each function H_0 on characters modulo q with nonnegative real values,

(2.h) ν_2(q,H_0)=sum_(χ mod q) ν_1(χ,H_0(χ)).

(2.i) ν_3(q,H)=-φ(q)(1/(2π)+C_1/H)+(1/(2π))sum_(d|q) φ*(d) log^2(dH/(2π)).

(2.j) ν(q,H_0,H)=ν_2(q,H_0)+ν_3(q,H).

[p. 16] **Lemma 2.11.** Let χ have conductor q*, H,H_0 real with H>=1, 0<=H_0<=H. If χ satisfies GRH(max{H_0,1}), then

(2.k) sum_(ρ in Z(χ), |γ|<=H) 1/|ρ| < ν_1(χ,H_0)+(1/(2π))log^2(q*H/(2π)) - 1/(2π) - C_1/H.

- Z(χ)=Z(χ*). First case 1<=H_0<=H: |ρ|=sqrt(γ^2+1/4) for |γ|<=H_0 by GRH(H_0); |ρ|>|γ| otherwise. Thus sum_(|γ|<=H)1/|ρ| <= sum_(|γ|<=H_0)1/sqrt(γ^2+1/4)+sum_(H_0<|γ|<=H)1/|γ|.
- sum_(H_0<|γ|<=H)1/|γ| = int_(H_0)^H dN(T,χ*)/T = N(H,χ*)/H - N(H_0,χ*)/H_0 + int_(H_0)^H N(T,χ*)/T^2 dT <= partial summation.
- int_(H_0)^H N(T,χ*)/T^2 dT < int_(H_0)^H ((T/π)log(q*T/(2πe))+C_1 log(q*T)+C_2)/T^2 dT = Θ(q*,H)-Θ(q*,H_0) <= (2.10),(2.d).
- N(H,χ*)/H < (1/π)log(q*H/(2πe)) + (C_1 log(q*H)+C_2)/H <= (2.10).
- N(H,χ*)/H+Θ(q*,H) < (1/(2π))log^2(q*H/(2π))-1/(2π)-C_1/H <= (2.c) and previous bound.
(2.11) sum_(H_0<|γ|<=H) 1/|γ| < -N(H_0,χ*)/H_0 - Θ(q*,H_0) + (1/(2π))log^2(q*H/(2π)) - 1/(2π) - C_1/H.
- (2.k) <= (2.f),(2.11). [note: the intermediate integral strict inequality becomes equality if H_0=H; the final bound has a separate strict inequality for N(H,χ*)/H.]
- [p. 17] Second case 0<=H_0<1: split into |γ|<=H_0, H_0<|γ|<=1, 1<|γ|<=H.
- Middle sum has N(1,χ)-N(H_0,χ) terms. Paper writes 1/|ρ| <= 1/|γ| <= 1/sqrt(H_0^2+1/4) by GRH(1). [note: second comparison does not follow as printed; GRH(1) directly gives 1/|ρ|=1/sqrt(γ^2+1/4).]
- Last sum <= -N(1,χ)-Θ(q*,1)+(1/(2π))log^2(q*H/(2π))-1/(2π)-C_1/H <= (2.11) with H_0=1.
- Total <= sum_(|γ|<=H_0)1/sqrt(γ^2+1/4) + (N(1,χ)-N(H_0,χ))/sqrt(H_0^2+1/4) - N(1,χ) - Θ(q*,1) + (1/(2π))log^2(q*H/(2π))-1/(2π)-C_1/H.
- (N(1,χ)-N(H_0,χ))/sqrt(H_0^2+1/4)-N(1,χ) = (1/sqrt(H_0^2+1/4)-1)N(1,χ)-N(H_0,χ)/sqrt(H_0^2+1/4) <= (1/sqrt(H_0^2+1/4)-1)floor((1/π)log(q*/(2πe))+C_1 log q*+C_2)-N(H_0,χ)/sqrt(H_0^2+1/4) <= (2.10) as written.
- (2.k) follows as stated using (2.g). [note: the coefficient of N(1,χ) in the preceding comparison is negative for sqrt(3)/2 < H_0 < 1; the printed proof uses an upper bound for N(1,χ) without discussing that sign.]

**Lemma 2.12.** Let q,m be positive integers, x,δ,H real satisfying x>2 and 0<δ<(x-2)/(mx). Let H_0 be a function on characters modulo q with 0<=H_0(χ)<=H. If every Dirichlet L-function modulo q satisfies GRH(H), then

(2.l) V_(q,m)(x;δ,H) < (1+mδ/2)ν(q,H_0,H)/sqrt(x).

- [p. 18] x^(β-1)=x^(-1/2) for |γ|<=H <= GRH(H); hence (2.6) becomes (1+mδ/2)/sqrt(x) times sum_(χ mod q) sum_(|γ|<=H)1/|ρ|.
- Apply Lemma 2.11 to each χ. Sum ν_1(χ,H_0(χ))=ν_2(q,H_0); sum_(χ mod q)((1/(2π))log^2(q*H/(2π))-1/(2π)-C_1/H)=ν_3(q,H) <= (2.e),(2.h),(2.i).
- (2.l) <= (2.j).

#### [p. 18] §2.4 Further estimates related to vertical distribution of zeros of Dirichlet L-functions

**Definition 2.13.** Let d,u,ℓ be positive reals satisfying 1<=ℓ<=u. Define

(2.m) M_d(ℓ,u)=(u/π)log(du/(2πe))-(ℓ/π)log(dℓ/(2πe))+C_1 log(d^2ℓu)+2C_2.

(2.12) ∂M_d(ℓ,u)/∂u=(1/π)log(du/(2π))+C_1/u.

- For fixed d,ℓ, M_d(ℓ,u) << u log u.

**Lemma 2.14.** Let χ have conductor d, and ℓ,u be real, 1<=ℓ<=u. Then N(u,χ)-N(ℓ,χ)<M_d(ℓ,u).
- N(u,χ)<(u/π)log(du/(2πe))+C_1 log(du)+C_2; N(ℓ,χ)>(ℓ/π)log(dℓ/(2πe))-C_1 log(dℓ)-C_2 <= (2.10).
- Subtract <= (2.m).

[p. 19] **Lemma 2.15.** Let d,u,ℓ be real, d>=1, 15<=ℓ<=u. Then M_d(ℓ,u)<(u/π)log(du).
- ε=π((u/π)log(du)-M_d(ℓ,u))=u log(2πe)-2C_2π-C_1π log(d^2ℓu)+ℓ log(ℓd/(2πe)).
- ∂ε/∂u=log(2πe)-C_1π/u>0 if u>C_1π/log(2πe)≈0.44; ∂ε/∂d=(ℓ-2C_1π)/d>0 if ℓ>2C_1π≈2.51.
- u>=ℓ>=15, d>=1 => minimum at u=ℓ,d=1: ε=(ℓ-2C_1π)log ℓ-2C_2π increasing in ℓ and positive at ℓ=15.

#### [p. 19] §2.5 Preliminary statement of the upper bound for |ψ(x;q,a)-x/φ(q)|

**Definition 2.16.** Let q be a positive integer; m,r,x,H positive reals with x>=1,H>=1. Define

(2.n) Υ_(q,m)(x;H)=sum_(χ mod q) sum_(ρ in Z(χ), |γ|>H) x^(β-1)/|γ|^(m+1).

(2.o) Ψ_(q,m,r)(x;H)=H^(m+1) Υ_(q,m)(x;H) (log x)^r.

**Definition 2.17.** For integers 3<=m<=25, H_1(m) as follows:

|m|3|4|5|6|7|8|9|>=10|
|---|---|---|---|---|---|---|---|---|
|H_1(m)|1011|391|231|168|137|120|109|102|

For eventually selected m, mH_1(m) roughly constant and somewhat below 1000.

[p. 20] **Lemma 2.18.** Let q,m be integers, 3<=q<=10^5, 3<=m<=25; x,H real, x>=1000, H>=H_1(m). Then Υ_(q,m)(x;H)<((x-2)/(2mx))^(m+1).

- β<1 => sum_(ρ in Z(χ), |γ|>H)x^(β-1)/|γ|^(m+1) < sum_(|γ|>H)1/|γ|^(m+1).
- Last sum = int_H^inf d(N(u,χ)-N(H,χ))/u^(m+1) = [(N(u,χ)-N(H,χ))/u^(m+1)]_H^inf + (m+1)int_H^inf (N(u,χ)-N(H,χ))/u^(m+2) du = integral term only <= partial summation, N(u,χ)-N(H,χ)<=N(u,χ)<<u log u.
- H>=100>15 => N(u,χ)-N(H,χ)<(u/π)log(q*u)<=(u/π)log(qu) <= Lemmas 2.14–2.15, q*<=q.
- Υ_(q,m)(x;H) < sum_(χ mod q)((m+1)/π)int_H^inf u log(qu)/u^(m+2) du = (φ(q)/H^m)((m+1)/π)(m log(qH)+1)/m^2.
(2.13) <= (10^5/H^m)((m+1)/π)(m log(10^2 H)+1)/m^2
- < (10^5/100^m)((m+1)/π)(m log(10^7)+1)/m^2 <= monotonicity in H,q, as printed.
- ((x-2)/(2mx))^(m+1) >= (499/(1000m))^(m+1) <= monotonicity, x>=1000.
- For 11<=m<=25, check (10^5/400^m)((m+1)/π)(m log(10^7)+1)/m^2 < (499/(1000m))^(m+1).
- For 3<=m<=10, continue from (2.13) using H>=H_1(m), otherwise similarly.
- [note: (2.13) prints 10^2 H despite q<=10^5; the subsequent sufficient check prints 400^m although the preceding bound uses 100^m and H_1(m)=102 for m>=10. These are retained verbatim; the stated chain requires scrutiny.]

[p. 21] **Definition 2.19.** Let m be a positive integer and δ a positive real number. α_(m,0)=2^m and, for 1<=k<=m+1,

(2.p) α_(m,k)=binom(m+1,k)sum_(j=0..m)binom(m,j)j^k.

(2.q) A_m(δ)=sum_(k=0..m+1) α_(m,k)δ^(k-m).

**Proposition 2.20.** Let q,m be integers, 3<=q<=10^5, 3<=m<=25; a an integer coprime to q; x,x_2,H reals with x>=x_2>=1000, H>=H_1(m); H_0 a function on characters modulo q with 0<=H_0(χ)<=H for every χ. If every Dirichlet L-function modulo q satisfies GRH(H), then (φ(q)/x)|ψ(x;q,a)-x/φ(q)| log x is strictly less than the sum of (2.14)–(2.17):

(2.14) W_q(x_2)log x_2 + ν(q,H_0,H)(log x_2)/sqrt(x_2)

(2.15) + (m/H) Ψ_(q,m,m+1)(x;H)^(1/(m+1)) (1+ν(q,H_0,H)/sqrt(x_2))^(m/(m+1))

(2.16) + sum_(k=0..m) [α_(m,k)/(2^(m-k) H^(k+1))] Ψ_(q,m,(m+1)/(k+1))(x;H)^((k+1)/(m+1)) (1+ν(q,H_0,H)/sqrt(x_2))^((m-k)/(m+1))

(2.17) + [2α_(m,m+1)/H^(m+2)] Ψ_(q,m,(m+1)/(m+2))(x;H)^((m+2)/(m+1)).

- (2.15) is m times the k=0 term of (2.16), by α_(m,0)=2^m; combined in Definition 4.32.
- For 0<δ<(x-2)/(mx), start with (2.3). For each χ, sum_(|γ|>H)x^(β-1)/|ρ(ρ+1)...(ρ+m)| < sum_(|γ|>H)x^(β-1)/|γ|^(m+1).
- [p. 22] U_(q,m)(x;δ,H)<A_m(δ)Υ_(q,m)(x;H) <= (2.5),(2.n). V_(q,m) bounded by (2.l); multiply (2.3) by log x.
(2.18) (φ(q)/x)|ψ(x;q,a)-x/φ(q)|log x < W_q(x)log x + ν(q,H_0,H)(log x)/sqrt(x) + m(1+ν(q,H_0,H)/sqrt(x))δ log x/2 + A_m(δ)Υ_(q,m)(x;H)log x.
- W_q(x)log x (as (log x)^2/x), (log x)/sqrt(x) decreasing for x>=1000>e^2 <= (2.7); first two terms <= (2.14).
(2.19) δ = 2(Υ_(q,m)(x;H)/(1+ν(q,H_0,H)/sqrt(x)))^(1/(m+1)).
- δ must tend to 0 for de la Vallée Poussin-type bound; A_m(δ)~(2/δ)^m, so (2.19) minimizes m(1+ν(q,H_0,H)/sqrt(x))δ log x/2 + (2/δ)^m Υ_(q,m)(x;H)log x <= differentiation. δ>0 and δ<(x-2)/(mx) <= Lemma 2.18.
- m(1+ν(q,H_0,H)/sqrt(x))δ log x/2 = m Υ_(q,m)(x;H)^(1/(m+1))(1+ν(q,H_0,H)/sqrt(x))^(m/(m+1)) log x = (m/H) Ψ_(q,m,m+1)(x;H)^(1/(m+1))(1+ν(q,H_0,H)/sqrt(x))^(m/(m+1)) <= (2.o),(2.19).
- [p. 23] 1+ν(q,H_0,H)/sqrt(x) <= 1+ν(q,H_0,H)/sqrt(x_2) => (2.15).
- A_m(δ)Υ_(q,m)(x;H)log x = sum_(k=0..m+1) [α_(m,k)/2^(m-k)](Υ_(q,m)(x;H)(log x)^((m+1)/(k+1)))^((k+1)/(m+1))(1+ν(q,H_0,H)/sqrt(x))^((m-k)/(m+1)) <= equality by (2.q),(2.19).
- = sum_(k=0..m+1) [α_(m,k)/(2^(m-k) H^(k+1))] Ψ_(q,m,(m+1)/(k+1))(x;H)^((k+1)/(m+1))(1+ν(q,H_0,H)/sqrt(x))^((m-k)/(m+1)) <= equality by (2.o).
- For 0<=k<=m the last factor is nonincreasing in x, so replace x with x_2 => (2.16). For k=m+1 it increases but <=1 => (2.17).
- All dependence on x is through Ψ_(q,m,r)(x;H), 4/5<=r<=m+1. §§3–4 bound these terms.

### [p. 23] §3. Elimination of explicit dependence on zeros of Dirichlet L-functions

#### [p. 23] §3.1 Estimates using a zero-free region for L(s,χ)

**Definition 3.1.** For positive reals H_2,R, a character χ of conductor q* satisfies Hypothesis Z(H_2,R) if every nontrivial zero β+iγ of L(s,χ) satisfies either
- [p. 24] |γ|<=H_2 and β=1/2, or |γ|>H_2 and β<=1-1/(R log(q*|γ|)).

A modulus q satisfies Hypothesis Z_1(R) if every nontrivial zero β+iγ of every Dirichlet L-function modulo q satisfies β<=1-1/(R log(q max{1,|γ|})), except possibly one exceptional zero (real, from a quadratic character; [25, §§11.1–11.2]).

**Definition 3.2.** Let m,d be positive integers; R,H,H_2,x,u positive reals satisfying 1<=H<=H_2; χ of conductor q*. Define

(3.a) g_(d,m)^(1)(H,H_2) = H/(π m^2) [(1+m log(dH/(2π))) - (H/H_2)^m(1+m log(dH_2/(2π)))] + [2 log(dH) + (1/(m+1))(1-(H/H_2)^(m+1))]C_1 + 2C_2.

(3.b) g_(d,m)^(2)(H,H_2) = (H/H_2)^m H/(2π m^2)(1+m log(dH_2/(2π))) + (H/H_2)^(m+1)(1/(2(m+1))+log(dH_2))C_1 + (H/H_2)^(m+1)C_2.

(3.c) g_(d,m,R)^(3)(x;H,H_2) = g_(d,m)^(1)(H,H_2)/sqrt(x) + g_(d,m)^(2)(H,H_2) x^(1/(R log(dH_2)))/x.

(3.d) Y_(d,m,R)(x,u) = u^(-(m+1)) x^(-1/(R log(du))) = exp(-log x/(R log(du)))/u^(m+1).

(3.e) F_(χ,m,R)(x;H_2) = sum_(ρ in Z(χ), |γ|>H_2) Y_(q*,m,R)(x,|γ|).

The paper states all these functions strictly positive.

**Definition 3.3.** Let q,m be positive integers; R,H,x,u positive reals, H>=1; H_2 a function on divisors of q, 1<=H<=H_2(d) for d|q. Define

(3.f) F_(d,m,R)(x;H_2) = H^(m+1) sum_(χ mod q, q*=d) F_(χ,m,R)(x;H_2(d)).

[p. 25]
(3.g) G_(q,m,R)(x;H,H_2) = sum_(χ mod q)(g_(q*,m,R)^(3)(x;H,H_2(q*)) + (H^(m+1)/2) F_(χ,m,R)(x;H_2(q*))) = sum_(d|q)(φ*(d)g_(d,m,R)^(3)(x;H,H_2(d)) + F_(d,m,R)(x;H_2)/2).

**Lemma 3.4.** Let q,m be positive integers. Let x,H,R be reals satisfying x>1,H>=1, and H_2 a function on divisors of q with H<=H_2(d) for d|q. Suppose every χ modulo q satisfies Z(H_2(q*),R), q* its conductor. Then H^(m+1) Υ_(q,m)(x;H) < G_(q,m,R)(x;H,H_2).

- For fixed χ of conductor d it suffices to show
(3.1) sum_(ρ in Z(χ), |γ|>H) x^(β-1)/|γ|^(m+1) < g_(d,m,R)^(3)(x;H,H_2(d))/H^(m+1) + F_(χ,m,R)(x;H_2(d))/2.
- Multiply by H^(m+1) and sum over characters <= (2.n),(3.g).
(3.2) sum_(ρ in Z(χ), |γ|>H) x^(β-1)/|γ|^(m+1) = (1/sqrt(x)) sum_(H<|γ|<=H_2(d)) 1/|γ|^(m+1) + (1/x)sum_(|γ|>H_2(d)) x^β/|γ|^(m+1).
  <= Hypothesis Z(H_2(d),R).
- [p. 26] First sum = int_H^(H_2(d)) d(N(t,χ)-N(H,χ))/t^(m+1) = (N(H_2(d),χ)-N(H,χ))/H_2(d)^(m+1) + (m+1)int_H^(H_2(d)) (N(t,χ)-N(H,χ))/t^(m+2) dt.
(3.3) < M_d(H,H_2(d))/H_2(d)^(m+1) + (m+1)int_H^(H_2(d)) M_d(H,t)/t^(m+2) dt = g_(d,m)^(1)(H,H_2(d))/H^(m+1).
  <= Lemma 2.14, Definitions 2.13,3.2, integration.
- For high zeros, sum_(|γ|>H_2(d)) x^β/|γ|^(m+1) = (1/2)sum_(|γ|>H_2(d))(x^β+x^(1-β))/|γ|^(m+1) <= functional equation β ↔ 1-β at fixed γ.
- x^β+x^(1-β) increasing away from β=1/2; 1/(R log(d|γ|))<=min{β,1-β}<=max{β,1-β}<=1-1/(R log(d|γ|)) <= Hypothesis Z and symmetry.
- Hence (1/2)sum_(|γ|>H_2(d))(x^β+x^(1-β))/|γ|^(m+1) <= (1/2)sum_(|γ|>H_2(d))(x^(1/(R log(d|γ|)))+x^(1-1/(R log(d|γ|))))/|γ|^(m+1) = (x^(1/(R log(dH_2(d))))/2)sum_(|γ|>H_2(d))1/|γ|^(m+1) + (x/2)F_(χ,m,R)(x;H_2(d)).
- [note: the final comparison in the preceding line is an equality sign in the paper, although the substitution of H_2(d) for |γ| is a bound.]
- [p. 27] (1/2)sum_(|γ|>H_2(d))1/|γ|^(m+1) < ((m+1)/2)int_(H_2(d))^inf M_d(H_2(d),t)/t^(m+2) dt = g_(d,m)^(2)(H,H_2(d))/H^(m+1) <= partial summation, integration, (3.b).
- (1/x)sum_(|γ|>H_2(d))x^β/|γ|^(m+1) < (x^(1/(R log(dH_2(d))))/x)g_(d,m)^(2)(H,H_2(d))/H^(m+1) + F_(χ,m,R)(x;H_2(d))/2.
- (3.1) <= (3.2),(3.3),(3.c), last bound. Sum as above.
- g_(d,m,R)^(3)(x;H,H_2(d))=O(1/sqrt(x)) as stated; thus g^(3)(log x)^r easily majorized. It remains to majorize F_(χ,m,R)(x;H_2)(log x)^r and hence Ψ_(q,m,r)(x;H), eventually in Proposition 4.31.

#### [p. 27] §3.2 Conversion to integrals involving bounds for N(T,χ)

**Definition 3.5.** Let d,m be positive integers, R>0,x>=1,H_2>=1 real. Define

(3.h) H_(d,m,R)^(1)(x) = (1/d)exp(sqrt(log x/(R(m+1)))).

(3.i) H_(d,m,R)^(2)(x;H_2) = max{H_2,H_(d,m,R)^(1)(x)}
- = H_2 if 1<=x<=exp(R(m+1)log^2(dH_2));
- = H_(d,m,R)^(1)(x) if x>=exp(R(m+1)log^2(dH_2)).

[p. 28] Y_(d,m,R)(x,u) increases in u for 1/q<u<H_(d,m,R)^(1)(x) and decreases for u>H_(d,m,R)^(1)(x) <= calculus. [note: the paper prints 1/q rather than 1/d.]

**Proposition 3.6.** Let m,d be positive integers; H,H_2,R positive reals, 1<=H<=H_2; χ with conductor d satisfying Z(H_2,R). Then

(3.4) F_(χ,m,R)(x;H_2) <= M_d(H_2,H_(d,m,R)^(2)(x;H_2)) Y_(d,m,R)(x,H_(d,m,R)^(2)(x;H_2)) + int_(H_2)^inf (∂M_d(H_2,u)/∂u)Y_(d,m,R)(x,u) du,

with F_(χ,m,R),Y_(d,m,R) as Definition 3.2, M_d as Definition 2.13.

- Write Y(u)=Y_(d,m,R)(x,u), H^(2)=H_(d,m,R)^(2)(x;H_2).
- F_(χ,m,R)(x;H_2) = int_(H_2)^inf Y(u)d(N(u,χ)-N(H_2,χ)) = int_(H_2)^inf (N(u,χ)-N(H_2,χ))(-Y'(u)) du <= (3.e), integration by parts; boundary at H_2=0 since counting difference zero, limit at inf zero since N(u,χ)-N(H_2,χ)<M_d(H_2,u)<<u log u by Lemmas 2.14–2.15 and Y(u)<u^(-m-1)<=u^(-2).
- -Y'(u)<0 below H^(1), >0 above H^(1); H^(2)=max{H_2,H^(1)}.
- F_(χ,m,R)(x;H_2) < int_(H^(2))^inf (N(u,χ)-N(H,χ))(-Y'(u)) du < int_(H^(2))^inf M_d(H_2,u)(-Y'(u)) du <= Lemma 2.14 as printed.
- [note: the first integral here uses N(H,χ), not N(H_2,χ); the next inequality invokes M_d(H_2,u), whose bound is for the latter difference. The first strict inequality also needs care when H^(2)=H_2.]
- [p. 29] Last integral = -lim_(u->inf) M_d(H_2,u)Y(u) + M_d(H_2,H^(2))Y(H^(2)) + int_(H^(2))^inf (∂M_d(H_2,u)/∂u)Y(u)du <= integration by parts.
- Limit zero as before; extend lower integral limit H^(2) down to H_2 since last integrand positive as stated => (3.4). [note: sign of ∂M_d is not established for all d,H_2>=1 by (2.12).]

**Definition 3.7.** Let d,m be positive integers; x,r,H,H_2,R real satisfying x>1, 1/4<r<=m+1, and x>1 [note: repeated condition in source]. Define

(3.j) B_(d,m,R)^(1)(x;r,H_2) = M_d(H_2,H_2)Y_(d,m,R)(x,H_2)(log x)^r = 2(C_1 log(dH_2)+C_2) exp(-log x/(R log(dH_2)))(log x)^r/H_2^(m+1).

(3.k) B_(d,m,R)^(2)(x;r) = (d^m/π)(log^(r+1/2) x)/sqrt(R(m+1)) exp(-(2m+1)sqrt(log x)/sqrt(R(m+1))).

(3.l) B_(d,m,R)(r,H,H_2) = (H/H_2)^(m+1) R^r (log(dH_2))^r max{M_d(H_2,H_2)(r/e)^r, (m+1)^r log^(r+1)(dH_2)/(π d^(m+1) H_2^m)}.

**Proposition 3.8.** Let d,m be positive integers; x,r,H,H_2 reals satisfying 15<=H<=H_2, 1/4<r<=m+1. If 0<log x<=R(m+1)log^2(dH_2), then

(3.5) M_d(H,H_(d,m,R)^(2)(x;H_2)) Y_(d,m,R)(x,H_(d,m,R)^(2)(x;H_2))(log x)^r = B_(d,m,R)^(1)(x;r,H_2),

while if log x>R(m+1)log^2(dH_2), then

(3.6) M_d(H,H_(d,m,R)^(2)(x;H_2)) Y_(d,m,R)(x,H_(d,m,R)^(2)(x;H_2))(log x)^r < B_(d,m,R)^(2)(x;r).

- [p. 30] First case 0<log x<=R(m+1)log^2(dH_2) => H^(2)=H_2 <= (3.i); (3.5) asserted. [note: (3.5) prints M_d(H,H_2), whereas (3.j) defines B^(1) using M_d(H_2,H_2). They need not be equal for H<H_2; the boundary term in (3.4) does use H_2.]
- Second case log x>=R(m+1)log^2(dH_2) => H^(2)=H^(1)>=H_2>=15.
- M_d(H,H^(2)) < (H^(1)/π)log(dH^(1)) = (1/(π d))sqrt(log x/(R(m+1))) exp(sqrt(log x/(R(m+1)))) <= Lemma 2.15,(3.h).
- Y_(d,m,R)(x,H^(2)) = (H^(1))^(-(m+1))exp(-log x/(R log(dH^(1)))) = d^(m+1) exp(-2 sqrt((m+1)log x/R)) <= (3.d),(3.h).
- 2 sqrt((m+1)/R)-sqrt(1/(R(m+1)))=(2m+1)/sqrt(R(m+1)); multiply by (log x)^r => (3.6) by (3.k).

**Lemma 3.9.** Let c_1,c_2,λ,μ positive reals, and

(3.m) Φ(u;c_1,c_2,λ,μ)=c_1 exp(-c_2 log^λ u) log^μ u.

Then as function of u, Φ increases for 1<u<u_0, decreases for u>u_0, where u_0=exp((μ/(λ c_2))^(1/λ)). In particular Φ(u;c_1,c_2,λ,μ)<=Φ(u_0;c_1,c_2,λ,μ)=c_1(μ/(e λ c_2))^(μ/λ) for all u>=1.
- Straightforward calculus.

**Lemma 3.10.** Let d,m be positive integers and u,μ,H,H_2,R positive reals, u>1, μ<=m+1, 15<=H<=H_2. With B^(1),B^(2),B as Definition 3.7:
- (i) H^(m+1) B_(d,m,R)^(1)(u;μ,H_2) <= B_(d,m,R)(μ,H,H_2).
- (ii) If log u>=R(m+1)log^2(dH_2), then H^(m+1) B_(d,m,R)^(2)(u;μ) <= B_(d,m,R)(μ,H,H_2).

[p. 31] Proof (i).
- H^(m+1) B_(d,m,R)^(1)(u;μ,H_2) = Φ(u; H^(m+1)M_d(H_2,H_2)/H_2^(m+1), 1/(R log(dH_2)), 1, μ).
- <= H^(m+1)M_d(H_2,H_2)/H_2^(m+1) (μ R log(dH_2)/e)^μ = (H/H_2)^(m+1) R^μ(log(dH_2))^μ M_d(H_2,H_2)(μ/e)^μ <= Lemma 3.9.
- <= B_(d,m,R)(μ,H,H_2) <= (3.l).

Proof (ii).

(3.7) H^(m+1) B_(d,m,R)^(2)(u;μ) = Φ(u; H^(m+1)d^m/(π sqrt(R(m+1))), (2m+1)/sqrt(R(m+1)), 1/2, μ+1/2).

- (3.7) decreasing for u>exp(R(m+1)((2μ+1)/(2m+1))^2) <= Lemma 3.9.
- log(dH_2)>=log 15>5/3>=(2μ+1)/(2m+1) <= hypotheses, so log u>=R(m+1)log^2(dH_2)>R(m+1)((2μ+1)/(2m+1))^2.
- Thus H^(m+1) B_(d,m,R)^(2)(u;μ) <= Φ(exp(R(m+1)log^2(dH_2)); H^(m+1)d^m/(π sqrt(R(m+1))), (2m+1)/sqrt(R(m+1)), 1/2, μ+1/2).
- = H^(m+1) R^μ(m+1)^μ log^(2μ+1)(dH_2)/(π d^(m+1) H_2^(2m+1)).
- = (H/H_2)^(m+1)R^μ(log(dH_2))^μ [(m+1)^μ log^(μ+1)(dH_2)/(π d^(m+1) H_2^m)] <= B_(d,m,R)(μ,H,H_2) <= (3.l).
- First term of (3.4) now bounded; remaining integral is

(3.8) int_(H_2)^inf (∂M_d(H_2,u)/∂u) Y_(d,m,R)(x,u) du,

treated in §4.

[omitted: §§4–6 and Appendices A–B, pp. 32–100, not yet digested. Resume at §4, PDF p. 32. References pp. 101–103 are consulted selectively for citations, not counted as digested argument.]

## Computations

[p. 5–8] Individual leading constants and best-possible thresholds for q=3,...,10: (1.a). Full data for 3<=q<=10^5 at http://www.nt.math.ubc.ca/BeMaObRe/; computation methods and time deferred to Appendix A. In particular (1.15) uses q=3 and checks below x_π(3). Corollary 1.6 fits envelopes 50q^2,22q^2 to results for x<x_π(q), 1<=q<=1200. Corollaries 1.7–1.8 and Theorem 1.9 use Appendix A.8, A.9, A.3 respectively.
[p. 12–14] For each small q, optimization over m eventually selects m in {6,7,8,9}. Verification of (2.10) for principal χ for 1<=T<=1014 is computational (Appendix A.1). Platt's external verified heights: conductor q*<=4*10^5, 10^8/q*; ζ: 30,610,046,000 (Definition 2.6; Proposition 2.7). Authors use Rubinstein's lcalc [37] for direct zero computations. Lemma 2.18 invokes finite checks for 3<=m<=25 (with the printed discrepancies noted above).
[omitted: detailed computational algorithms, runtimes, verification and data in Appendix A, pp. 82–98, pending continuation; no computations have been rerun in this digest.]

## Remarks

[p. 6] For q>10^5, assuming absence of exceptional zeros allows substantially smaller x_0(q) (Proposition 6.18).
[p. 9–10] For larger q, Proposition 1.10 improves by a little more than a factor of 10; source refers to “Lemma 1.10” [note: reference printed this way; the detailed statement is later in the paper]. Without an exceptional zero, the proof of Proposition 1.12 would give a bound of shape C sqrt(q) log q. Free parameters (particularly zero-free-region constant R) are retained to facilitate future improvements. Constants in Theorem 1.1 decrease roughly linearly with R as stated. q=10^5 cutoff despite Platt computing up to 4*10^5 is due in part to time and convenience.
[p. 12] More flexible smoothing of [19] could sharpen bounds. The choice m in {6,7,8,9} is computationally optimal for the small moduli; no theoretical explanation given.
[p. 14] [42] has other C_1,C_2 giving better results for large q*T; impact here negligible.

## Cites

[p. 3–31] Only references used by the arguments covered here:
- [6] Dusart 2002: q=3 comparison, explicit formula Theorem 2, lower bound in Theorem 1.4 for q=3.
- [12] Gourdon 2004: unpublished zeta zero computation confirmed by [30].
- [16] Iwaniec–Kowalski 2004: primitive-character count, p.46.
- [17] Kadiri 2018: explicit zero-free regions.
- [19] Kadiri–Lumley, in preparation: alternate smoothing and Chebyshev-type estimates.
- [21] McCurley 1984: explicit PNT-AP error, Theorems 2.1,3.6.
- [23] McCurley 1984: zero-free regions for Dirichlet L-functions.
- [25] Montgomery–Vaughan 2007: exceptional zero real and quadratic, §§11.1–11.2.
- [29] Platt 2011: details of rigorous degree-one L-function computations.
- [30] Platt 2017: verified zeta GRH height 30,610,046,000.
- [31] Platt 2016: verified Dirichlet GRH to 10^8/q*.
- [33] Ramaré–Rumely 1996: explicit formula Theorem 4.3.1, comparisons Theorems 1–2.
- [34] Rosser 1941: precursor explicit estimates.
- [35] Rosser–Schoenfeld 1962: precursor smoothing method for classical PNT.
- [37] Rubinstein 2008: lcalc software.
- [40] Trudgian 2012: |S(T)| estimate, Theorem 1.
- [41] Trudgian 2014: N(T) versus S(T), (2.5).
- [42] Trudgian 2015: Dirichlet zero-counting estimate Theorem 1.
- [43] Trudgian 2016: comparison with (1.15), Theorem 2.
