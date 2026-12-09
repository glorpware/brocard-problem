L050 | pp 1-103 of 103 | done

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

### [pp. 99–100] Appendix B — notation reference

Source index, grouped without repeating definitions. References follow the paper's tables except that mismatched cross-references are explicitly noted.

|Symbols|Definition / equation|
|---|---|
|A_m(δ)|(2.4)|
|b(χ), m(χ)|6.6|
|b_ψ(q), b_θ(q), b_(θ#)(q), b_π(q)|(A.3)|
|B_(d,m,R), B^(1), B^(2)|3.7|
|c_0(q)|(1.10)|
|c_ψ(q), c_θ(q), c_π(q)|Theorems 1.1–1.3|
|C_1,C_2|2.4|
|D_(q,m,R)|4.32|
|E(u;q,a)|5.6|
|erfc(u)|4.5|
|F_(χ,m,R), g^(1),g^(2),g^(3)|3.2|
|F_(d,m,R), G_(q,m,R)(x;H,H_2)|3.3|
|G_(q,m,R)(x_2,r;H,H_2)|4.30|
|h_3(d)|2.6|
|H_1(m)|2.17|
|H^(1)_(d,m,R), H^(2)_(d,m,R)|3.5|
|Hypotheses Z(H,R), Z_1(R)|3.1|
|I_(n,m)(α,β;ℓ)|4.1|
|J_(1a),J_(1b),J_(2a),J_(2b)|4.6|
|K_n(z;y)|4.3|
|Li(x)|(1.4)|
|M_d(ℓ,u)|2.13|
|N(T), S(T)|proof of Proposition 2.3|
|N(T,χ), Z(χ)|2.2|
|P_*,Q_*|4.15,4.16|
|R_1|6.1|
|S_(d,m,R)|4.28|
|T_1,T_2,T_3,T_4|4.32|
|U_(q,m),V_(q,m),W_q|(2.5),(2.6),(2.7)|
|x_0(q)|(1.11)|
|x_ψ(q),x_θ(q),x_π(q)|Theorems 1.1–1.3|
|x_2(q)|(1.18)|
|x_3|4.23|
|Y_(d,m,R)|3.2|
|y_(d,m,R),z_(m,R)|4.17|
|α_(m,k)|2.19|
|Δ_k(x;q),Δ(x;q),ξ_k(q),ξ_k(q,a)|5.1|
|θ(x;q,a),ψ(x;q,a)|(1.5)|
|θ_#(x;q,a)|(5.1)|
|Θ(d,t)|2.8 (source table calls this equation (2.8), actually Definition 2.8)|
|ν(q,H_0,H),ν_1(χ,H_0),ν_2(q,H_0),ν_3(q,H)|2.10|
|Ξ_(m,λ,μ,R)(x)|4.10|
|τ_m,ω_m|4.12|
|π(x;q,a)|(1.6)|
|Υ_(q,m)(x;H),Ψ_(q,m,r)(x;H)|2.16|
|φ*(d)|2.9|

[note: source tables list c_θ,c_π,c_ψ and x_θ,x_π,x_ψ in a different order than theorem numbering; J_(1b)(x;y) instead of J_(1b)(z;y), S_(d,m,R)(r,H) without H_2, and x_3(m,q,H,R) rather than the arguments in Definition 4.23. The index above points to definitions as given.]

## Proofs

### [p. 3] §1. Introduction and statement of results

- PDF pp. 1–2 contain the abstract and contents (excluded by protocol); the mathematical text starts on p. 3.
- Statements and constants (1.9)–(1.18) above. Proofs of Theorems 1.1–1.5 are deferred to §§4.4, 5.1, 5.2, 6.3, 6.4; Corollary 1.6 to §5.2 and Appendix A.7; Corollaries 1.7–1.8 to Appendices A.8–A.9; Theorem 1.9 to Appendix A.3. Proposition 1.10 in Appendix A.10; Propositions 1.11–1.12 in §§6.1–6.2. [See §§4–6 and Appendix A below.]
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

### [p. 32] §4. Optimization of the upper bound for |ψ(x;q,a)-x/φ(q)|, q<=10^5

#### [p. 32] §4.1 Estimation of integrals using incomplete modified Bessel functions

**Definition 4.1.** For positive real n,m,α,β,ℓ, incomplete modified Bessel function of first kind:

(4.a) I_(n,m)(α,β;ℓ)=int_ℓ^inf (log(βu))^(n-1) exp(-α/log(βu)) du/u^(m+1).

**Proposition 4.2.** Let d,m be positive integers, x,H_2,R positive reals. Then
(4.b) int_(H_2)^inf (∂M_d(H_2,u)/∂u)Y_(d,m,R)(x,u)du <= I_(2,m)(log x/R,q;H_2)/π + ((1/π)log(1/(2π))+C_1/H_2) I_(1,m)(log x/R,q;H_2).
[note: statement prints q, whereas proof uses β=d.]

- α=log x/R, β=d; Y(u)=exp(-α/log(βu))/u^(m+1) <= equality by (3.d).
- Integral LHS (4.b)=int_(H_2)^inf ((1/π)log(du/(2π))+C_1/u) exp(-α/log(βu))du/u^(m+1) <= equality by (2.12).
- log(du/(2π))=log(βu)+log(1/(2π)), C_1/u<=C_1/H_2 => integral <= I_(2,m)(α,β;H_2)/π+((1/π)log(1/(2π))+C_1/H_2)I_(1,m)(α,β;H_2) <= (4.a).

[p. 33] **Definition 4.3.** For positive constants n,z,y, incomplete modified Bessel function of second kind [1, p.376, (9.6.24)]:

(4.c) K_n(z;y)=(1/2)int_y^inf u^(n-1) exp(-(z/2)(u+1/u))du.

**Lemma 4.4.** For positive constants n,m,α,β,ℓ,

(4.d) I_(n,m)(α,β;ℓ)=2β^m(α/m)^(n/2)K_n(2sqrt(αm); sqrt(m/α)log(βℓ)).

In particular for positive real n,m,x,R,d,H_2, x>1,

(4.e) I_(n,m)(log x/R,d;H_2)=2d^m(log x/(mR))^(n/2)K_n(2sqrt(m log x/R);sqrt(mR/log x)log(dH_2)).

- (4.d) <= substitution u=sqrt(m/α)log(βt) in (4.a); (4.e) <= α=log x/R,β=d.

**Definition 4.5.** For any real u, complementary error function erfc(u)=(2/sqrt(π))int_u^inf exp(-t^2)dt.

**Definition 4.6.** For positive reals y,z,

(4.f) J_(1a)(z;y)=(3sqrt(y)+8)/(16z exp(z(y+1/y)/2)).

(4.g) J_(1b)(z;y)=sqrt(π)erfc(sqrt(z/2)(sqrt(y)-1/sqrt(y)))*(8z+3)/(16sqrt(2)z^(3/2)e^z).

(4.h) J_(2a)(z;y)=((35y^(3/2)+128y+135y^(1/2)+128y^(-1))z+105y^(1/2)+256)/(256z^2 exp(z(y+1/y)/2)).

(4.i) J_(2b)(z;y)=sqrt(π)erfc(sqrt(z/2)(sqrt(y)-1/sqrt(y)))*(128z^2+240z+105)/(256sqrt(2)z^(5/2)e^z).

**Proposition 4.7.** For z,y>0, K_1(z;y)<=J_(1a)(z;y)+J_(1b)(z;y), K_2(z;y)<=J_(2a)(z;y)+J_(2b)(z;y).
- Essentially [36, (2.30),(2.31)].
- Change variables in (4.c): u=1+w^2+w sqrt(w^2+2), du=2(w+(w^2+1)/sqrt(w^2+2))dw; w=(sqrt(u)-1/sqrt(u))/sqrt(2), w^2=(u+1/u)/2-1.
- K_n(z;y)=e^(-z)int_v^inf (1+w^2+w sqrt(w^2+2))^(n-1)(w+(w^2+1)/sqrt(w^2+2))e^(-zw^2)dw, v=(sqrt(y)-1/sqrt(y))/sqrt(2).
- [p. 34] K_1=e^(-z)int_v^inf (w+(w^2+1)/sqrt(w^2+2))e^(-zw^2)dw; K_2=e^(-z)int_v^inf (2w^3+2w+(2w^4+4w^2+1)/sqrt(w^2+2))e^(-zw^2)dw.
- (w^2+1)/sqrt(w^2+2)<=3w^2/(4sqrt(2))+1/sqrt(2); (2w^4+4w^2+1)/sqrt(w^2+2)<=35w^4/(32sqrt(2))+15w^2/(4sqrt(2))+1/sqrt(2) <= squaring both sides, [36,(2.27),(2.28)].
- K_1<=e^(-z)int_v^inf (w+3w^2/(4sqrt(2))+1/sqrt(2))e^(-zw^2)dw.
- K_2<=e^(-z)int_v^inf (2w^3+2w+35w^4/(32sqrt(2))+15w^2/(4sqrt(2))+1/sqrt(2))e^(-zw^2)dw.
- Integrate: K_1<=e^(-z)((3sqrt(2)v+8)/(16z e^(v^2z))+sqrt(π)erfc(v sqrt(z))(8z+3)/(16sqrt(2)z^(3/2))).
- e^z K_2<=(70sqrt(2)v^3z+256v^2z+15sqrt(2)v(16z+7)+256(z+1))/(256z^2e^(v^2z))+sqrt(π)erfc(v sqrt(z))(128z^2+240z+105)/(256sqrt(2)z^(5/2)).
- Substitute v above, v^2+1=(y+1/y)/2 => K_1<=(3y+8sqrt(y)-3)/(16z exp(z(y+1/y)/2)sqrt(y))+J_(1b); K_2<=(((35y^3+128y^(5/2)+135y^2-135y+128sqrt(y)-35)z+105y^2+256y^(3/2)-105y)/(256z^2 exp(z(y+1/y)/2)y^(3/2)))+J_(2b).
- Drop negative numerator terms => (4.f),(4.h).

#### [p. 35] §4.2 Elementary estimation of erfc(u)

**Lemma 4.8.** Let v,w,y,z,μ,τ be positive constants with v>τ,yz>w; f positive differentiable, g(u)=f(v-u/y)u^(2μ)e^(-zu). Suppose

(4.1) -f'(u)/f(u)<=w for u<=τ.

Then g decreases for u>=max{y(v-τ),2μ/(z-w/y)}.
- (log g)'(u)=-f'(v-u/y)/(yf(v-u/y))+2μ/u-z.
- u>=y(v-τ) => v-u/y<=τ => (log g)'<=w/y+2μ/u-z<=0 <= (4.1), u>=2μ/(z-w/y).

**Lemma 4.9.** Given τ>=0, for u<=τ, -erfc'(u)/erfc(u)<=τ+sqrt(τ^2+2).

(4.2) -erfc'(u)/erfc(u)=(2/sqrt(π))/(e^(u^2)erfc(u)).

- [p. 36] u<=0 => erfc(u)>=1 => ratio <=2/sqrt(π)<sqrt(2)<=τ+sqrt(τ^2+2).
- u>=0:
(4.3) 1/(u+sqrt(u^2+2))<e^(u^2)(sqrt(π)/2)erfc(u)<=1/(u+sqrt(u^2+4/π)).
  <= [28,(7.8.2)].
- Ratio <=u+sqrt(u^2+2) <=τ+sqrt(τ^2+2) <= (4.2),(4.3), monotonicity.

**Definition 4.10.** For integer m>=2, positive constants λ,μ,R, x>1,

(4.j) Ξ_(m,λ,μ,R)(x)=sqrt(π)erfc(sqrt(mλ)-sqrt(log x/(Rλ)))exp(-2sqrt(m log x/R))log^μ x.

**Lemma 4.11.** Let m,λ,μ,R be positive constants. Choose τ>=0, w=τ+sqrt(τ^2+2). Suppose mλ>w^2/4 and sqrt(Rλ)(sqrt(mλ)-τ)>=2μ/(2sqrt(m/R)-w/sqrt(Rλ)), equivalently μ<=(sqrt(mλ)-w/2)(sqrt(mλ)-τ). Then Ξ_(m,λ,μ,R)(x) decreases for x>=exp(Rλ(sqrt(mλ)-τ)^2).
- In Lemma 4.8 take f(u)=sqrt(π)erfc(u), v=sqrt(mλ), y=sqrt(Rλ), z=2sqrt(m/R). (4.1) <= Lemma 4.9.
- mλ>τ^2 => v>τ; mλ>w^2/4 => yz>w.
- g(sqrt(log x))=Ξ(x); decreasing if sqrt(log x)>=max{sqrt(Rλ)(sqrt(mλ)-τ),2μ/(2sqrt(m/R)-w/sqrt(Rλ))}=sqrt(Rλ)(sqrt(mλ)-τ) <= hypothesis.

[p. 37] **Definition 4.12.** For integers m>=2:

| m | τ_m |
|---|---|
|2|4.0726|
|3|5.2067|
|4|6.1454|
|5|6.9631|
|6|7.6967|
|7|8.3675|
|8|8.9891|
|9|9.5709|
|10|10.1197|
|11|10.6405|
|12|11.1371|
|>=13|11.6126|

ω_m=2/(τ_m+sqrt(τ_m^2+4/π)).

**Lemma 4.13.** For given m>=2:
- (a) m+7/4<=(sqrt(mλ)-τ_m)(sqrt(mλ)-(τ_m+sqrt(τ_m^2+2))/2) for all λ>=log(10^8).
- (b) sqrt(π)erfc(u)<=ω_m e^(-u^2) when u>=τ_m.
- Proof (a): RHS convex in λ; for each m check difference RHS-LHS positive and increasing at λ=log(10^8).
- Proof (b): sqrt(π)erfc(u)<=e^(-u^2)*2/(u+sqrt(u^2+4/π))<=e^(-u^2)*2/(τ_m+sqrt(τ_m^2+4/π))=ω_m e^(-u^2) <= (4.3).

**Proposition 4.14.** Given m>=2, μ<=m+7/4, λ>=log(10^8), R positive, Ξ as Definition 4.10:
- (a) Ξ decreases for x>=exp(Rλ(sqrt(mλ)-τ_m)^2).
- (b) For 1<=x<=exp(Rλ(sqrt(mλ)-τ_m)^2), Ξ(x)<=ω_m e^(-mλ)exp(-log x/(Rλ))log^μ x.
- (a) <= Lemmas 4.13(a),4.11 with τ=τ_m.
- (b): u=sqrt(mλ)-sqrt(log x/(Rλ))>=τ_m in stated range; Ξ<=ω_m exp(-(sqrt(mλ)-sqrt(log x/(Rλ)))^2)exp(-2sqrt(m log x/R))log^μ x <= Lemma 4.13(b). Expand square, cancel ±2sqrt(m log x/R) => (b).

#### [p. 38] §4.3 Identification of maxima of bounding functions via calculus

- U_(q,m) initially appears to decay like a power of x, despite classical zero-free region giving exp(-c sqrt(log x)) asymptotically; maxima of the functions to be bounded occur at moderately sized x, where the power-type envelope applies (compare Lemma 6.12).

[p. 39] **Definition 4.15.** For integer m>=2, positive constants r,x,λ,H_2,R define (all P functions have arguments (x;m,r,λ,H_2,R)):

(4.k) P_(1a)=exp(-log x/(Rλ))/H_2^m * (3R^(1/4)λ^(1/2)log^(r-1/4)x/(16m^(3/4))+log^r x/(2m)).

(4.l) P_(1b)=ω_m exp(-log x/(Rλ))/H_2^m * (log^(r+1/4)x/(2m^(3/4)R^(1/4))+3R^(1/4)log^(r-1/4)x/(32m^(5/4))).

P_1=P_(1a)+P_(1b).

(4.m) P_(2a)=exp(-log x/(Rλ))/H_2^m * (log^(r+1)x/(2λm^2 R)+135λ^(1/2)log^(r+1/4)x/(256m^(5/4)R^(1/4))+(mλ+1)log^r x/(2m^2)+35(2mλ+3)λ^(1/2)R^(1/4)log^(r-1/4)x/(512m^(7/4))).

(4.n) P_(2b)=ω_m exp(-log x/(Rλ))/H_2^m * (log^(r+3/4)x/(2m^(5/4)R^(3/4))+15log^(r+1/4)x/(32m^(7/4)R^(1/4))+105R^(1/4)log^(r-1/4)x/(1024m^(9/4))).

P_2=P_(2a)+P_(2b).

**Definition 4.16.** For integer m>=2, positive constants r,λ,H_2,R (Q functions have arguments (m,r,λ,H_2,R)):

(4.o) Q_(1a)=R^r/(e^r H_2^m)*(3e^(1/4)(r-1/4)^(r-1/4)λ^(r+1/4)/(16m^(3/4))+r^r λ^r/(2m)).

(4.p) Q_(1b)=ω_m R^r/(e^r H_2^m)*((r+1/4)^(r+1/4)λ^(r+1/4)/(2e^(1/4)m^(3/4))+3e^(1/4)(r-1/4)^(r-1/4)λ^(r-1/4)/(32m^(5/4))).

Q_1=Q_(1a)+Q_(1b).

(4.q) Q_(2a)=R^r/(e^r H_2^m)*((r+1)^(r+1)λ^r/(2em^2)+135(r+1/4)^(r+1/4)λ^(r+3/4)/(256e^(1/4)m^(5/4))+(mλ+1)r^r λ^r/(2m^2)+35e^(1/4)(2mλ+3)(r-1/4)^(r-1/4)λ^(r+1/4)/(512m^(7/4))).

(4.r) Q_(2b)=ω_m R^r/(e^r H_2^m)*((r+3/4)^(r+3/4)λ^(r+3/4)/(2e^(3/4)m^(5/4))+15(r+1/4)^(r+1/4)λ^(r+1/4)/(32e^(1/4)m^(7/4))+105e^(1/4)(r-1/4)^(r-1/4)λ^(r-1/4)/(1024m^(9/4))).

Q_2=Q_(2a)+Q_(2b).

[p. 40] **Definition 4.17.** For positive integers d,m, m>=2, positive reals H_2,R,x with x>1:

(4.s) z_(m,R)(x)=2sqrt(m log x/R); y_(d,m,R)(x;H_2)=sqrt(mR/log x)log(dH_2).

**Lemma 4.18.** For positive reals m,R,x,d,H_2, x>1 (here y,z as in (4.s)),

(4.4) exp(-(z/2)(y+1/y))=(1/(dH_2))^m exp(-log x/(R log(dH_2))).

(4.5) sqrt(z/2)(sqrt(y)-1/sqrt(y))=sqrt(m log(dH_2))-sqrt(log x/(R log(dH_2))).

- zy/2=m log(dH_2), z/(2y)=log x/(R log(dH_2)) <= (4.s); e^(-m log(dH_2))=(dH_2)^(-m) => identities.

**Lemma 4.19.** For positive reals r,m,R,x,d,H_2, x>1,
(4.t) log^r x * 2d^m(log x/(mR))^(1/2)J_(1a)(z_(m,R)(x);y_(d,m,R)(x;H_2))=P_(1a)(x;m,r,log(dH_2),H_2,R).
- [p. 41] LHS=log^(r+1/2)x/(8sqrt(mR)H_2^m)*(3sqrt(y)+8)z^(-1) exp(-log x/(R log(dH_2))) <= equality by (4.f),(4.4).
- sqrt(y)=m^(1/4)R^(1/4)sqrt(log(dH_2))/log^(1/4)x, z^(-1)=sqrt(R)/(2sqrt(m log x)); substitute => (4.k).

**Lemma 4.20.** For positive reals r,m,R,x,λ,H_2, x>1,r>1/4, P_(1a)(x;m,r,λ,H_2,R)<=Q_(1a)(m,r,λ,H_2,R).
- Two summands maximize at log x=(r-1/4)Rλ, rRλ respectively <= Lemma 3.9.
- P_(1a)<=H_2^(-m)*(3R^(1/4)sqrt(λ)/(16m^(3/4))*(((r-1/4)Rλ)/e)^(r-1/4)+(rRλ/e)^r/(2m))=Q_(1a) <= (4.o).

**Lemma 4.21.** For positive reals r,m,R,x,d,H_2, x>1,
(4.u) log^r x * 2d^m log x/(mR) J_(2a)(z_(m,R)(x);y_(d,m,R)(x;H_2))=P_(2a)(x;m,r,log(dH_2),H_2,R).
- [p. 42] LHS=log^(r+1)x/(128mRH_2^m)*((35y^(3/2)+128y+135y^(1/2)+128y^(-1))/z+(105y^(1/2)+256)/z^2)*exp(-log x/(R log(dH_2))) <= equality by (4.h),(4.4).
- Substitute (4.s), combine log^r x and log^(r-1/4)x terms => (4.m).

**Lemma 4.22.** For positive reals r,m,R,x,λ,H_2, x>1,r>1/4, P_(2a)(x;m,r,λ,H_2,R)<=Q_(2a)(m,r,λ,H_2,R).
- Four summands maximize respectively at log x=(r+ε)Rλ, ε in {1,1/4,0,-1/4} <= Lemma 3.9.
- [p. 43] Substitute corresponding maxima log^(r+ε)x exp(-log x/(Rλ)) <= ((r+ε)Rλ/e)^(r+ε) into (4.m) => (4.q).

**Definition 4.23.** Given integers m>=2,d>=3, positive H_2,R, τ_m as Definition 4.12,

(4.v) x_3(m,d,H_2,R)=exp(R log(dH_2)(sqrt(m log(dH_2))-τ_m)^2).

**Lemma 4.24.** Let m>=2 be an integer, r,R,x,d,H_2 positive reals with x>1,r<=m+1,dH_2>=10^8. Then log^r x * 2d^m(log x/(mR))^(1/2)J_(1b)(z_(m,R)(x);y_(d,m,R)(x;H_2))<=max{P_(1b)(x;m,r,log(dH_2),H_2,R), P_(1b)(x_3(m,d,H_2,R);m,r,log(dH_2),H_2,R)}.
- Write y,z as in (4.s), λ=log(dH_2), μ=r+1/2. Substitute (4.5) into (4.g), e^(-z)=exp(-2sqrt(m log x/R)).
(4.6) log^r x * 2d^m(log x/(mR))^(1/2)J_(1b)(z;y) = (2d^m/sqrt(mR))*(8z+3)/(16sqrt(2)z^(3/2))*Ξ_(m,λ,μ,R)(x).
- [p. 44] Case x<=x_3: (4.6) <= (2d^m/sqrt(mR))*(8z+3)/(16sqrt(2)z^(3/2))*ω_m e^(-mλ)exp(-log x/(Rλ))log^(r+1/2)x <= Proposition 4.14(b).
- = ω_m log^(r+1/2)x/(8sqrt(2)H_2^m sqrt(mR))*(8z^(-1/2)+3z^(-3/2))*exp(-log x/(Rλ)).
(4.7) = (ω_m/H_2^m)*(log^(r+1/4)x/(2m^(3/4)R^(1/4))+3R^(1/4)log^(r-1/4)x/(32m^(5/4)))*exp(-log x/(Rλ)).
(4.8) = P_(1b)(x;m,r,log(dH_2),H_2,R).
- Case x>=x_3: Ξ decreasing <= Proposition 4.14(a); (8z+3)/(16sqrt(2)z^(3/2)) also decreasing. Bound product (4.6) by its value at x_3, then <= P_(1b)(x_3;m,r,log(dH_2),H_2,R) <= (4.8).

**Lemma 4.25.** For positive reals r,m,R,x,λ,H_2, x>1,r>1/4, P_(1b)(x;m,r,λ,H_2,R)<=Q_(1b)(m,r,λ,H_2,R).
- Maxima of two summands at log x=(r+1/4)Rλ,(r-1/4)Rλ <= Lemma 3.9. Replace factors log^(r±1/4)x exp(-log x/(Rλ)) by (((r±1/4)Rλ)/e)^(r±1/4) in (4.l) => (4.p).

[p. 45] **Lemma 4.26.** Let m>=2 be an integer, r,R,x,d,H_2 positive reals with x>1,r<=m+1,dH_2>=10^8. Then log^r x * 2d^m log x/(mR) J_(2b)(z_(m,R)(x),y_(d,m,R)(x;H_2)) <= max{P_(2b)(x;m,r,log(dH_2),H_2,R),P_(2b)(x_3(m,d,H_2,R);m,r,log(dH_2),H_2,R)}.
- Write y,z as in (4.s), λ=log(dH_2), μ=r+1. Substitute (4.5) into (4.i).
(4.9) log^r x * 2d^m log x/(mR) J_(2b)(z;y) = (2d^m/(mR))*(128z^2+240z+105)/(256sqrt(2)z^(5/2))*Ξ_(m,λ,μ,R)(x).
- [p. 46] Case x<=x_3: (4.9) <= (2d^m/(mR))*(128z^2+240z+105)/(256sqrt(2)z^(5/2))*ω_m e^(-mλ)exp(-log x/(Rλ))log^(r+1)x <= Proposition 4.14(b).
- = ω_m log^(r+1)x/(128sqrt(2)H_2^m mR)*(128z^(-1/2)+240z^(-3/2)+105z^(-5/2))*exp(-log x/(Rλ)).
- = (ω_m/H_2^m)*(log^(r+3/4)x/(2m^(5/4)R^(3/4))+15log^(r+1/4)x/(32m^(7/4)R^(1/4))+105R^(1/4)log^(r-1/4)x/(1024m^(9/4)))*exp(-log x/(Rλ)).
(4.10) = P_(2b)(x;m,r,log(dH_2),H_2,R).
- Case x>=x_3: Ξ decreasing <= Proposition 4.14(a); (128z^2+240z+105)/(256sqrt(2)z^(5/2)) also decreasing. Paper bounds product (2d^m/sqrt(mR))*(128z^2+240z+105)/(256sqrt(2)z^(5/2))*Ξ(x) by its value at x_3. [note: factor printed here is 2d^m/sqrt(mR), not 2d^m/(mR) as in (4.9).]
- Apply (4.10) at x_3 => bound P_(2b)(x_3;m,r,log(dH_2),H_2,R), via (4.9).

**Lemma 4.27.** For positive reals r,m,R,x,λ,H_2, x>1,r>1/4, P_(2b)(x;m,r,λ,H_2,R)<=Q_(2b)(m,r,λ,H_2,R).
- Summands maximize at log x=(r+ε)R log(dH_2), ε in {3/4,1/4,-1/4} <= Lemma 3.9.
- [p. 47] Substitute respective maxima (((r+ε)R log(dH_2))/e)^(r+ε) into (4.n) => (4.r). [note: proof uses log(dH_2) rather than general λ of statement.]

#### [p. 47] §4.4 Assembly of final upper bound for |ψ(x;q,a)-x/φ(q)|

**Definition 4.28.** Let d,m positive integers, m>=2, r,H_2,R positive reals. Define

(4.w) S_(d,m,R)(r,H,H_2)=B_(d,m,R)(r,H,H_2)+(H^(m+1)/π)Q_2(m,r,log(dH_2),H_2,R)+((1/π)log(1/(2π))+C_1/H_2)Q_1(m,r,log(dH_2),H_2,R)H^(m+1),

B as Definition 3.7, Q_j as Definition 4.16.

**Proposition 4.29.** Let d,m positive integers, m>=2, r,R,H,H_2 positive reals with 1/4<r<=m+1, 15<=H<=H_2, dH_2>=10^8; χ a character satisfying Hypothesis Z(H_2,R). For all x>1, H^(m+1)F_(χ,m,R)(x;H_2)log^r x<=S_(d,m,R)(r,H,H_2).
- Case log x<=R(m+1)log^2(dH_2). Proposition 3.6 and Proposition 3.8 => F_(χ,m,R)(x;H_2)log^r x is bounded above by [p. 48]
(4.11) B_(d,m,R)^(1)(x;r,H_2)+log^r x int_(H_2)^inf (∂M_d(H_2,u)/∂u)Y_(d,m,R)(x,u)du.
- Proposition 4.2, Lemma 4.4 and Proposition 4.7 give, writing y,z as (4.s),
(4.12) F_(χ,m,R)(x;H_2)log^r x <= B_(d,m,R)^(1)(x;r,H_2)+log^r x*(1/π)*2d^m log x/(mR)*(J_(2a)(z;y)+J_(2b)(z;y))+log^r x*((1/π)log(1/(2π))+C_1/H_2)*2d^m(log x/(mR))^(1/2)*(J_(1a)(z;y)+J_(1b)(z;y)).
- Lemmas 4.19,4.21,4.24,4.26 yield
(4.13) F_(χ,m,R)(x;H_2)log^r x <= B_(d,m,R)^(1)(x;r,H_2)+(1/π)(P_(2a)(x;m,r,log(dH_2),H_2,R)+M_2)+((1/π)log(1/(2π))+C_1/H_2)(P_(1a)(x;m,r,log(dH_2),H_2,R)+M_1),
  M_j=max{P_(jb)(x;m,r,log(dH_2),H_2,R),P_(jb)(x_3(m,d,H_2,R);m,r,log(dH_2),H_2,R)}, j=1,2.
- Lemmas 3.10,4.20,4.22,4.25,4.27 give
(4.14) H^(m+1)F_(χ,m,R)(x;H_2)log^r x <= B_(d,m,R)(r,H,H_2)+(H^(m+1)/π)(Q_(2a)(m,r,log(dH_2),H_2,R)+Q_(2b)(m,r,log(dH_2),H_2,R))+((1/π)log(1/(2π))+C_1/H_2)H^(m+1)(Q_(1a)(m,r,log(dH_2),H_2,R)+Q_(1b)(m,r,log(dH_2),H_2,R)).
- [note: coefficient (1/π)log(1/(2π))+C_1/H_2 is negative for H_2>=15; (4.12)–(4.14) as printed replace the terms multiplied by this coefficient with upper bounds. The direction of those substitutions requires scrutiny. No correction made.]
- Case log x>R(m+1)log^2(dH_2): replace B^(1)(x;r,H_2) by B^(2)(x;r) in (4.11)–(4.13) <= Proposition 3.8. [p. 49] Lemma 3.10(ii) yields same B_(d,m,R)(r,H,H_2) in (4.14). Hence (4.w).

**Definition 4.30.** Let q,m positive integers, m>=2; x_2,r,H positive reals, x_2>1,H>=1. Let H_2 be a function on divisors of q, H<=H_2(d) for d|q.

(4.x) G_(q,m,R)(x_2,r;H,H_2)=sum_(d|q) φ*(d)(g_(d,m,R)^(3)(x_2;H,H_2(d))log^r x_2+(1/2)S_(d,m,R)(r,H,H_2(d))).

g^(3) as Definition 3.2, S as Definition 4.28.

**Proposition 4.31.** Let q,m positive integers, 3<=m<=25; x,x_2,r,R,H positive reals, x>=x_2>=e^(2m+2), 1/4<r<=m+1, R>=0.435, H>=H_1(m). Let H_2 be a function on divisors of q with H_2(d)>=max{H,10^8/d} for all d|q, such that every χ mod q satisfies Hypothesis Z(H_2(q*),R), q* conductor of χ. Then Ψ_(q,m,r)(x;H)<G_(q,m,R)(x_2,r;H,H_2).
- Ψ=H^(m+1)Υ_(q,m)(x;H)log^r x<G_(q,m,R)(x;H,H_2)log^r x <= (2.o), Lemma 3.4.
(4.15) = sum_(d|q) φ*(d)g_(d,m,R)^(3)(x;H,H_2(d))log^r x+(1/2)sum_(d|q)F_(d,m,R)(x;H_2(d))log^r x.
- x>=x_2>=e^(2m+2)>=e^(2r) => log^r x/x^λ decreasing for λ>=1/2.
- R>=0.435,H_2(d)>=H>=H_1(m)>=102,d>=1 => 1-1/(R log(dH_2(d)))>=1/2.
- Thus g^(3)(x;H,H_2(d))log^r x = g^(1)(H,H_2(d))log^r x/sqrt(x)+g^(2)(H,H_2(d))x^(1/(R log(dH_2(d))))log^r x/x <= g^(3)(x_2;H,H_2(d))log^r x_2 <= (3.c), monotonicity.
- [p. 50] F_(d,m,R)(x;H_2(d))log^r x=sum_(χ mod q, q*=d) H^(m+1)F_(χ,m,R)(x;H_2(d))log^r x <= sum_(χ mod q,q*=d)S_(d,m,R)(r,H,H_2(d))=φ*(d)S_(d,m,R)(r,H,H_2(d)) <= Definition 3.3, Proposition 4.29.
- Combine bounds in (4.15) => (4.x). [note: last sentence of proof prints G with x, not x_2.]

**Definition 4.32.** Let H_0 be a function on characters mod q, H_2 a function on divisors of q; W_q(x) as Definition 2.7 [note: W defined by (2.7), Proposition 2.1], ν as Definition 2.10, G as Definition 4.30, α_(m,k) as Definition 2.19. Define

(4.y) D_(q,m,R)(x_2;H_0,H,H_2)=(T_1+T_2+T_3+T_4)/φ(q),

where
- T_1=ν(q,H_0,H)log x_2/sqrt(x_2).
- T_2=((m+1)/H)G_(q,m,R)(x_2,m+1;H,H_2)^(1/(m+1))(1+ν(q,H_0,H)/sqrt(x_2))^(m/(m+1)).
- T_3=sum_(k=1..m) [α_(m,k)/(2^(m-k)H^(k+1))]G_(q,m,R)(x_2,(m+1)/(k+1);H,H_2)^((k+1)/(m+1))(1+ν(q,H_0,H)/sqrt(x_2))^((m-k)/(m+1)).
- T_4=(2α_(m,m+1)/H^(m+2))G_(q,m,R)(x_2,(m+1)/(m+2);H,H_2)^((m+2)/(m+1))+W_q(x_2)log x_2.
- Dominant contributions to T_i discussed in Appendix A.5.

**Theorem 4.33.** Let q be integer, 3<=q<=10^5, a integer coprime to q; m integer, 3<=m<=25; x_2>=e^(2m+2),H>=H_1(m),R>=0.435 real. Let H_0 be function on characters mod q with 0<=H_0(χ)<=H for every χ. Let H_2 be function on divisors of q with H_2(d)>=max{H,10^8/d} for all d|q, such that every χ mod q satisfies Hypothesis Z(H_2(q*),R), q* conductor of χ. Then for all x>=x_2,

(4.z) |ψ(x;q,a)-x/φ(q)|/(x/log x)<=D_(q,m,R)(x_2;H_0,H,H_2), D as Definition 4.32.
- [p. 51] Proposition 2.20 (combine (2.15) and k=0 term of (2.16)), Proposition 4.31, Definition 4.32 => (4.z).

**Proposition 4.34 (Platt, Kadiri, Mossinghoff-Trudgian).** Let 1<=q<=10^5. Then q satisfies Hypothesis Z(10^8/q,5.6).
- Nontrivial zero β+iγ of L(s,χ), χ mod q: |γ|<=10^8/q => β=1/2 <= [31, Theorem 7.1].
- |γ|>10^8/q => β<=1-1/(5.6 log(q|γ|)) <= [17, Theorem 1.1] for q>=3, [26] for q in {1,2}.
- Hypothesis Z <= Definition 3.1.

**Proof of Theorem 1.1 for small moduli.**
- For 3<=q<=10^5, compute D as admissible c_ψ(q) <= Theorem 4.33. Choose m in {6,7,8,9}, R=5.6 <= Proposition 4.34; x_2=x_2(q) by (1.18) [note: paper calls this Definition 1.18]; x_2(q)>=10^11>e^22>=e^(2m+2).
- Set H_2(d)=h_3(d): 30,610,046,000 if d=1, 10^8/d if 1<d<=10^5 <= [30],[31], Definition 2.6. Maximal verified GRH heights used by paper.
- Optimize m in {6,7,8,9}, H in [H_1(m),H_2(q)]. For conductor d set H_0(d):
  - 1<=d<=12: largest of 10^2,10^3,10^4 smaller than H.
  - 12<d<=1000: larger of 10^2,10^3 smaller than H.
  - 1000<d<=2500: 100.
  - 2500<d<=10000: 10.
  - 10000<d<100000: 0.
- (1.9) holds for x>=x_2(q) or x>=x_2(q/2), respectively, by evaluations. [p. 52] Compute by brute force least positive real x_ψ(q) for which (1.9) holds for all x>=x_ψ(q), gcd(a,q)=1 (Appendix A.6).
- Verify c_ψ(q)<c_0(q), x_ψ(q)<x_0(q) <= (1.10),(1.11), computation.

### [p. 52] §5. Deduction of upper bounds for |θ(x;q,a)-x/φ(q)| and |π(x;q,a)-Li(x)/φ(q)|, q<=10^5

#### [p. 52] §5.1 Conversion of ψ bounds to θ bounds

**Definition 5.1.** ξ_k(q) counts kth roots of 1 modulo q; for fixed k it is multiplicative in q, with

(5.a) ξ_k(p^r)=gcd(k,p^(r-1)(p-1)) if p odd; gcd(k,2)gcd(k,2^(r-2)) if p=2,r>=2; 1 if p^r=2^1.

ξ_k(q,a) counts kth roots of a mod q; if gcd(a,q)=1, it is ξ_k(q) or 0 according as a has kth roots mod q or not.

For real x>1 define

(5.b) Δ_k(x;q)=min{(2ξ_k(q)/φ(q))(1+log(q^k)/log(x/q^k)),1+k/(2 log x)} if x>q^k; 1+k/(2 log x) if 1<x<=q^k.

(5.c) Δ(x;q)=sum_(k=2..floor(log x/log 2)) (log x)/x^(1-1/k) * Δ_k(x;q).

[p. 53] [omitted: Figure 1 (called Figure 5.1 in text), graph of Δ(x;3), p. 53; jump discontinuities at powers of 2 where new summands enter.]

**Lemma 5.2.** Let q>=3,gcd(a,q)=1. For all x>1, 0<=(ψ(x;q,a)-θ(x;q,a))/(x/log x)<=Δ(x;q).
- 0<=ψ-θ=sum_(k=2..floor(log x/log 2)) sum_(b mod q, b^k≡a mod q) θ(x^(1/k);q,b) <= equality by definitions; inner sum has 0 or ξ_k(q) terms.
- For x>q^k, θ(x^(1/k);q,b)<=log(x^(1/k))π(x^(1/k);q,b)<log(x^(1/k))*2x^(1/k)/(φ(q)log(x^(1/k)/q))=(2x^(1/k)/φ(q))(1+log(q^k)/log(x/q^k)) <= Brun–Titchmarsh [24, Theorem 2].
- Sum over b < x^(1/k)*(2ξ_k(q)/φ(q))(1+log(q^k)/log(x/q^k)) as printed.
- For x>1, sum_(b^k≡a) θ(x^(1/k);q,b)<=θ(x^(1/k))<x^(1/k)+x^(1/k)/(2log(x^(1/k)))=x^(1/k)(1+k/(2log x)) <= [35, Theorem 4, p.70].
- Hence sum_(b^k≡a)θ(x^(1/k);q,b)<=x^(1/k)Δ_k(x;q) <= (5.b).
- [p. 54] ψ-θ=sum_(k>=2,p^k<=x,p^k≡a mod q) log p=sum_(k=2..floor(log x/log 2))sum_(b^k≡a mod q)sum_(p<=x^(1/k),p≡b mod q)log p<=sum_(k=2..floor(log x/log 2)) x^(1/k)Δ_k(x;q)=(x/log x)Δ(x;q) <= (5.c).

- Limiting logarithmic distribution of (θ(x;q,a)-x/φ(q))/sqrt(x) is symmetric around -ξ_2(q,a)/φ(q), not necessarily 0, as stated. Thus consider the adjusted error |θ(x;q,a)-(x/φ(q)-ξ_2(q,a)sqrt(x)/φ(q))|, defining

(5.1) θ_#(x;q,a)=θ(x;q,a)+ξ_2(q,a)sqrt(x)/φ(q).

**Lemma 5.3.** Let q>=3,gcd(a,q)=1. For all x>=4, |(ψ(x;q,a)-θ_#(x;q,a))/(x/log x)|<=Δ(x;q).
- Upper bound on signed ratio <= Lemma 5.2, θ_#>=θ.
- Since ψ>=θ, negative of signed ratio <= (ξ_2(q,a)sqrt(x)/φ(q))/(x/log x)<=ξ_2(q)log x/(φ(q)sqrt(x)).
- ξ_2(q)log x/(φ(q)sqrt(x))<(1+k/(2log x))log x/sqrt(x) <= ξ_2(q)<=φ(q).
- [p. 55] For x>q^k, ξ_2(q)log x/(φ(q)sqrt(x))<(2ξ_k(q)/φ(q))(1+log(q^k)/log(x/q^k))log x/sqrt(x), as printed. [note: comparison is applied with k=2, not valid for arbitrary k.]
- Thus ξ_2(q)log x/(φ(q)sqrt(x))<=log x/sqrt(x)*Δ_2(x;q) <= (5.b) with k=2.
- For x>=4, paper writes log x/x^(1-1/2)*Δ_2(x;q)<=Δ_2(x;q)<=Δ(x;q). [note: Δ(x;q) includes the weighted term, but need not exceed unweighted Δ_2(x;q).]

**Lemma 5.4.** Let q>=3 integer,x_2>e^2. For x>x_2, Δ(x;q)<Δ(x_2;q)+6log x_2/x_2.
- For fixed q,k>=2, Δ_k decreasing in x <= (5.b); log x/x^(1-1/k) decreasing for x>e^(k/(k-1)), in particular x>e^2. Δ decreases except for positive jumps from new terms at powers of 2.
- At x=2^j, the new summand's value as printed: log(2^j)/(2^j)^(1-1/j)*Δ_j(2^j,q)=log(2^j)/(2^j)^(1-1/j)*(1+1/(2j log(2^j)))=j log 2/2^(j-1)+1/(j2^j), since 2^j<q^j.
- [note: (5.b) gives 1+j/(2log(2^j)), not 1+1/(2j log(2^j)); the jump formula consequently differs.]
- For d>=1, sum_(j=d..inf) j log 2/2^(j-1)=(d+1)log 2/2^(d-2), and sum_(j=d..inf)1/(j2^j)<(1/d)sum_(j=d..inf)1/2^j=1/(d2^(d-1)).
- [p. 56] First jump after x_2 occurs at 2^d>x_2. Sum of jumps bounded by
(5.2) (d+1)log 2/2^(d-2)+1/(d2^(d-1)) < ((log x_2/log 2+1)log 2)/(x_2/4)+1/((log x_2/log 2)(x_2/2))
  <= d/2^d decreasing for 2^d>e, as stated.
(5.3) = (4log(2x_2)+(2log 2)/log x_2)/x_2 < 6log x_2/x_2.
  <= inequality already valid at x_2=e^2, ratio of sides decreasing.

**Theorem 5.5.** Let q integer, 3<=q<=10^5, a integer coprime to q; m integer, 3<=m<=25; x_2>=e^(2m+2),H>=H_1(m),R>=0.435 real. Let H_0 be function on characters mod q with 0<=H_0(χ)<=H for every χ. Let H_2 be function on divisors of q, H_2(d)>=max{H,10^8/d} for all d|q, such that every χ mod q satisfies Hypothesis Z(H_2(q*),R), q* conductor of χ. For all x>=x_2,
(5.d) |θ(x;q,a)-x/φ(q)|/(x/log x)<=D_(q,m,R)(x_2;H_0,H,H_2)+Δ(x_2;q)+6log x_2/x_2,
D as Definition 4.32, Δ as Definition 5.1. Same upper bound for
(5.4) |θ(x;q,a)-(x-ξ_2(q,a)sqrt(x))/φ(q)|/(x/log x)=|θ_#(x;q,a)-x/φ(q)|/(x/log x),
ξ_2(q,a) as Definition 5.1, θ_# as (5.1).
- |θ-x/φ(q)|<=|ψ-x/φ(q)|+|ψ-θ| <= triangle inequality.
- (5.d) <= Theorem 4.33, Lemmas 5.2,5.4; (5.4) <= replace Lemma 5.2 by Lemma 5.3.

**Proof of Theorem 1.2 for small moduli.**
- Same method as proof of Theorem 1.1 at end of §4.4, using Theorem 5.5 instead of Theorem 4.33.

#### [p. 56–57] §5.2 Conversion of θ estimates to π and p_n(q,a) estimates

**Definition 5.6.** For positive integer q, integer a relatively prime to q, real u,
(5.e) E(u;q,a)=π(u;q,a)-Li(u)/φ(q)-(θ(u;q,a)-u/φ(q))/log u.

**Proposition 5.7.** Let q be positive integer, a integer relatively prime to q, κ,x_3 positive reals (possibly dependent on q,a). Suppose

(5.5) |θ(x;q,a)-x/φ(q)|<=κx/log x for x>=x_3,

(5.6) |E(x_3;q,a)|<=κx_3/((log x_3-2)log^2 x_3).

Then |π(x;q,a)-Li(x)/φ(q)|<=(κ(log x_3-1)/(log x_3-2))*x/log^2 x for x>=x_3.
- Partial summation gives π(x;q,a)-Li(x)/φ(q)=π(x_3;q,a)-Li(x_3)/φ(q)+int_(x_3)^x (1/log t)d(θ(x;q,a)-x/φ(q)) as printed.
(5.7) =E(x_3;q,a)+(θ(x;q,a)-x/φ(q))/log x+int_(x_3)^x (θ(x;q,a)-x/φ(q))dt/(t log^2 t).
  [note: integration variable t but printed θ(x;q,a)-x/φ(q), including in Stieltjes integrand. Subsequent use of (5.5) integrates the error bound at t.]
- [p. 58] |π-Li/φ(q)|<=|E(x_3;q,a)|+κx/log^2 x+int_(x_3)^x κ dt/log^3 t <= (5.5), triangle inequality.
- <= |E(x_3;q,a)|+κx/log^2 x+(κ/(log x_3-2))int_(x_3)^x (log t-2)dt/log^3 t <= log t>=log x_3.
- Integral=[t/log^2 t]_(x_3)^x. Thus error <=|E(x_3;q,a)|+(κ(log x_3-1)/(log x_3-2))*x/log^2 x-κx_3/((log x_3-2)log^2 x_3).
- Apply (5.6) => result.

**Proof of Theorem 1.3 for small moduli.**
- 3<=q<=10^5: (5.5) holds with κ=c_θ(q), any x_3>=x_θ(q) <= Theorem 1.2.
- x_θ(q)<=x_θ(3)=7,932,309,757<10^11 for all these q <= computation (Appendix A.6).
- Choose x_3=10^11. Verify (5.6) computationally with κ=c_θ(q), all q,a.
- By Proposition 5.7 set c_π(q)=c_θ(q)(log(10^11)-1)/(log(10^11)-2) and verify c_π(q)<c_0(q) (Appendix A.4).
- Gives (1.13) for all x>=10^11. Exhaustively compute π(x;q,a) for small x to find least positive real x_π(q) such that (1.9) holds for all x>=x_π(q), as printed [note: reference should be to π bound (1.13) rather than ψ bound (1.9)]; verify x_π(q)<x_0(q) (Appendix A.6).

**Lemma 5.8.** Li(x)>x/log x+x/log^2 x+2x/log^3 x+6x/log^4 x for all x>=190.
- Li(x)=int_0^x dt/log t-int_0^2 dt/log t. [p. 59] Repeated integration by parts gives Li(x)=x/log x+x/log^2 x+2x/log^3 x+6x/log^4 x+(int_0^x 24 dt/log^5 t-int_0^2 dt/log t).
- Parenthesized term increasing for x>1 and positive at x=190 <= direct calculation. [note: integrals across t=1 written as in paper; conventional interpretation/regularization needed.]

**Lemma 5.9.** Li(x)<x/log x+3x/(2log^2 x) for all x>=1865.
- f(x)=(Li(x)-x/log x)/(x/log^2 x).
- For x>=190, x^2 f'(x)=x(log x-1)-Li(x)(log x-2)log x < x(log x-1)-(x/log x+x/log^2 x+2x/log^3 x+6x/log^4 x)(log x-2)log x=2x(6-log x)/log^3 x <= Lemma 5.8.
- Negative for x>=404>e^6; f decreasing there, f(1865)<3/2 <= direct calculation.

**Proof of Theorem 1.4.**
- For x>x_π(q), π(x;q,a)>Li(x)/φ(q)-c_π(q)x/log^2 x <= Theorem 1.3.
(5.8) x_π(q)>=x_π(99,989)=14,735 for all 3<=q<=10^5.
  <= computations Appendix A.6.
- x_π(q)>190 => Li(x)>x/log x+x/log^2 x <= Lemma 5.8.
- π(x;q,a)>x/(φ(q)log x)*(1+(1-c_π(q)φ(q))/log x)>x/(φ(q)log x) <= c_π(q)φ(q)<1; direct calculation shows hypothesis for q<=1200 (Appendix A.4).
- π(x;q,a)<x/(φ(q)log x)*(1+(3+2c_π(q)φ(q))/(2log x))<x/(φ(q)log x)*(1+5/(2log x)) <= Theorem 1.3, Lemma 5.9, same hypothesis.

[p. 60] **Proof of upper bound in Theorem 1.5.**
- Abbreviate p_n=p_n(q,a). If p_n<=x_π(q), done; otherwise n=π(p_n;q,a)>p_n/(φ(q)log p_n) <= Theorem 1.4.
(5.9) nφ(q)>p_n/log p_n.
- log(nφ(q))>log(p_n/log p_n)=log p_n*(1-loglog p_n/log p_n).
- log(nφ(q))*(1+4loglog p_n/(3log p_n))>log p_n*(1-loglog p_n/log p_n)*(1+4loglog p_n/(3log p_n)).
- (1-t)(1+4t/3)>1 for 0<t<1/4; 0<loglog p/log p<1/4 for p>=6000; x_π(q)>6000 <= (5.8). Thus log(nφ(q))*(1+4loglog p_n/(3log p_n))>log p_n.
- loglog t/log t decreasing for t>=16>e^e. If p_n<=nφ(q), desired bound holds except trivial nφ(q)=2, for which p_n<=7<x_π(q) by hand check. Assume p_n>nφ(q).
- log(nφ(q))*(1+4loglog(nφ(q))/(3log(nφ(q))))>log(nφ(q))*(1+4loglog p_n/(3log p_n))>log p_n.
(5.10) nφ(q)log(nφ(q))*(1+4loglog(nφ(q))/(3log(nφ(q))))>nφ(q)log p_n>p_n
  <= (5.9), preceding bound.

**Proof of lower bound in Theorem 1.5.**
- p_n<=x_π(q) done; otherwise p_n>14,735 <= (5.8).
(5.11) f(log(nφ))=nφ(q)(log(nφ(q))+(4/3)loglog(nφ(q)))>p_n>14,735,
  f(t)=e^t(t+(4/3)log t) increasing for all t>0 as stated <= (5.10).
- f(7.2)<14,735 => log(nφ(q))>7.2.
- [p. 61] Assume p_n<=nφ(q)log(nφ(q)). Then
(5.12) n=π(p_n;q,a)<=π(nφ(q)log(nφ(q));q,a)<=Li(nφ(q)log(nφ(q));q,a)/φ(q)+c_π(q)nφ(q)log(nφ(q))/log^2(nφ(q)log(nφ(q))) < n log(nφ(q))/log(nφ(q)log(nφ(q)))+5n log(nφ(q))/(2log^2(nφ(q)log(nφ(q)))).
  <= monotonicity; Theorem 1.3 since nφ(q)log(nφ(q))>=p_n>x_π(q); Lemma 5.9 and nφ(q)log(nφ(q))>=p_n>x_π(q)>430 as printed. [note: Li written with q,a arguments in paper; Lemma 5.9 requires x>=1865, which follows from (5.8) for small q. Bound also uses c_π(q)φ(q)<1.]
- Define g(t)=t/(t+log t)+5t/(2(t+log t)^2); (5.12) => g(log(nφ(q)))>1.
- g decreasing for t<t_0≈21.8 then strictly increasing for t>t_0 as stated. lim_(t->inf)g(t)=1,g(7.2)<1 => g(t)<1 for t>7.2. Contradiction.

**Proof of Corollary 1.6.**
- q=1,2: π bounds <= [35, Theorem 1 and Corollary 1]; p_n bounds <= [35, Theorem 3 and its corollary].
- 3<=q<=1200: compute c_π(q)φ(q)<1 (Appendix A.4) => inequalities for x>x_π(q),p_n(q,a)>x_π(q) <= Theorems 1.4,1.5.
- Explicit computation for x up to x_π(q) verifies ranges x>=50q^2,p_n(q,a)>=22q^2 (Appendix A.7).

- Large moduli methods (e.g. Proposition 6.19 with Z=3) give Corollary 1.6 inequalities for q>10^5. Adjusting constants in §6 would give them for all q>1200, but with worse thresholds exp(κ sqrt(q)(log q)^3) for absolute κ.

### [p. 62] §6. Estimation of |ψ(x;q,a)-x/φ(q)|, |θ(x;q,a)-x/φ(q)| and |π(x;q,a)-Li(x)/φ(q)| for q>=10^5

- Large-modulus estimates require log x >> sqrt(q)log^3 q due to possible exceptional zeros; choose simple rather than optimized constants.

**Definition 6.1.** R_1=9.645908801. Exceptional zero of L(s,χ): real zero β>=1-1/(R_1 log q). Hypothesis Z_1(9.645908801) holds for q>=10^5 <= [21, Theorem 1]; at most one exceptional zero among all characters modulo q.

**Proposition 6.2.** Let x>2,H>=1 real; integers q>=10^5,m>=1; real 0<δ<(x-2)/(mx). For every integer a with gcd(a,q)=1,

(6.1) (φ(q)/x)|ψ(x;q,a)-x/φ(q)| < U_(q,m)(x;δ,H)+mδ/2+V_(q,m)(x;δ,H)+ε_1,

with U,V as (2.5),(2.6) and
(6.a) ε_1 < (φ(q)/x)(log q log x/log 2+0.2516 q log q).
- Variant of Proposition 2.1, replacing W_q(x) and not assuming GRH(1). Follows from Proposition 2.1 already for 29<=q<=4*10^5 by calculation and [31]. Proof below at end of §6.2; method similar to [9, Lemma 9].

#### [p. 63] §6.1 Explicit upper bound for exceptional zeros of quadratic Dirichlet L-functions

**Lemma 6.3.** If χ* is primitive quadratic of modulus q>=4*10^5, then

(6.b) L(1,χ*)>=min{46π,max{log((sqrt(q+4)+sqrt(q))/2),12}}q^(-1/2)
  =12q^(-1/2) for 4*10^5<=q<e^24-2;
  =(1/2)q^(-1/2)log q for e^24-2<q<e^(92π)-2;
  =46π q^(-1/2) for q>e^(92π)-2.
  [note: the middle equality is printed in this form, although log((sqrt(q+4)+sqrt(q))/2) is not exactly (1/2)log q. The exact transition values for the min/max expression are not the printed endpoints.]
- Every primitive quadratic χ*=χ_d, χ_d(n)=(d|n) Kronecker symbol, fundamental discriminant d, q=|d| <= [25, Theorem 9.13].
- d<=-400000: Dirichlet class-number formula L(1,χ_d)=2πh(sqrt(d))/(w_d sqrt(|d|)), h class number of Q(sqrt(d)), w_d=2 for d<-3 (number of roots of unity) <= [25,(4.36)]. q>319867 => h(sqrt(-q))>=46 <= Watkins [46, Table 4]. Therefore L(1,χ*)>=46π q^(-1/2).
- d>0: L(1,χ_d)=h(sqrt(d))log η_d/sqrt(d) <= [25,(4.35)], η_d=(v_0+u_0 sqrt(d))/2 with v_0,u_0 minimal positive integers satisfying v_0^2-du_0^2=4.
- h>=1, η_d>=(sqrt(d+4)+sqrt(d))/2 => [p. 64] L(1,χ*)>=log((sqrt(q+4)+sqrt(q))/2)q^(-1/2).
- log((sqrt(q+4)+sqrt(q))/2)>=12 for q>=2.65*10^10>e^24-2; for 4*10^5<=d=q<2.65*10^10 verify h(sqrt(d))log η_d>12 computationally (Appendix A.10). Thus L(1,χ*)>=12q^(-1/2). Combine.
- Proposition 1.10 stated to follow from this lemma and Appendix A.10.
- Goldfeld [11], explicit version by Oesterlé [27]: for negative fundamental discriminant d,
(6.2) h(sqrt(d))>log|d| exp(-10.4 sqrt(loglog|d|/logloglog|d|)).
  - Improves large-q L(1,χ*) bound by factor of order (log q)^(1-o(1)) as stated, but not enough for practical x ranges.

**Lemma 6.4.** Let integer q>=3, χ* primitive mod q. For real 1-1/(4sqrt(q))<=σ<=1 and y>4,

(6.3) |L'(σ,χ*)| <= y^(1-σ)(log^2 y/2+1/10)+(2sqrt(q)/π)log(4q/π)*log y/y^σ.
- f_(χ*)(u,v)=sum_(u<n<=v)χ*(n); f_(χ*)(u,v)<=(2/sqrt(q))sum_(a=1..(q-1)/2)1/sin(πa/q) <= [25, §9.4,p.307], in argument as [9, Lemma 3]. [note: bound written without absolute value; applied as absolute bound below.]
- 1/sin(πz/q) convex on 0<=z<=q/2 => 1/sin(πa/q)<int_(a-1/2)^(a+1/2) dz/sin(πz/q), each 1<=a<=(q-1)/2.
- f_(χ*)(u,v)<=(2/sqrt(q))int_(1/2)^(q/2) dz/sin(πz/q)=(2sqrt(q)/π)log cot(π/(4q))<(2sqrt(q)/π)log(4q/π) <= tan z>z for 0<z<π/2. [p. 65] This explicit Pólya–Vinogradov bound could be improved [32,10].
- Split L' series at y>4, |χ(n)|<=1, n^(1-σ)<=y^(1-σ) for n<=y:
(6.4) |L'(σ,χ*)| <= sum_(n<=y) log n/n^σ+|sum_(n>y)χ(n)log n/n^σ| <= y^(1-σ)sum_(n<=y)log n/n+|int_y^inf (log z/z^σ)df_(χ*)(y,z)|.
- log z/z decreasing for z>=4. First term <= y^(1-σ)(log 2/2+log 3/3+log 4/4+int_4^y(log z/z)dz)=y^(1-σ)(log 2+log 3/3+log^2 y/2-log^2 4/2).
(6.5) < y^(1-σ)(log^2 y/2+1/10).
- Integration by parts, zero boundary terms, Pólya–Vinogradov bound: second term = | -int_y^inf f_(χ*)(y,z)(d/dz)(log z/z^σ)dz| <= (2sqrt(q)/π)log(4q/π)int_y^inf |(d/dz)(log z/z^σ)|dz=(2sqrt(q)/π)log(4q/π)*log y/y^σ.
- Last equality <= log z/z^σ decreasing for z>e^(1/σ), and e^(1/(1-1/(4sqrt(q))))<e^(4sqrt(3)/(4sqrt(3)-1))<4<y (first strict comparison as printed, equality when q=3).
- Combine (6.4),(6.5).

**Lemma 6.5.** Let q>=4*10^5 integer, χ* primitive mod q. For real 1-1/(4sqrt(q))<=σ<=1, |L'(σ,χ*)|<0.27356 log^2 q.
- RHS (6.3) maximal at σ=1-1/(4sqrt(q)) as function of σ. [p. 66] Put y=q^α.
(6.6) |L'(σ,χ*)|/log^2 q <= q^(α/(4sqrt(q)))*(α^2/2+2α log(4q/π)/(π q^(α-1/2) log q)+1/(10log^2 q)).
- For fixed α>1/2 RHS decreasing for sufficiently large q. Numerically choose α=0.655; RHS decreasing for q>=3 by calculus and <0.27356 at q=4*10^5.

**Proof of Proposition 1.11.**
- For q<=4*10^5, Platt computations confirm no nontrivial real zeros of quadratic characters, hence vacuous. Assume q>4*10^5,0<β<1 real zero.
- Primitive χ: min{46π,max{log((sqrt(q+4)+sqrt(q))/2),12}}>=12, hence
(6.7) 12q^(-1/2)<L(1,χ)=L(1,χ)-L(β,χ)=(1-β)L'(σ,χ), β<=σ<=1,
  <= Lemma 6.3 and MVT. [note: Lemma 6.3 prints >=.]
- Case β<1-1/(4sqrt(q)): q>=4*10^5 => β<=1-40/(sqrt(q)log^2 q).
- Case β>=1-1/(4sqrt(q)): 1-β>=12q^(-1/2)/L'(σ,χ)>=12q^(-1/2)/(0.27356log^2 q)>40/(sqrt(q)log^2 q) <= Lemma 6.5,(6.7).
- Imprimitive χ induced by quadratic χ* mod q*: β<=1-40/(sqrt(q*)log^2 q*)<1-40/(sqrt(q)log^2 q).
- Oesterlé [27], (6.2), could improve denominator to explicit sqrt(q)(log q)^(1+o(1)); Haneke [14] theoretical bound with denominator sqrt(q)log q.

#### [p. 67] §6.2 Upper bound for ψ including possible exceptional zero

**Definition 6.6.** As [21,p.271,lines 9–11], b(χ) constant term of Laurent expansion of L'/L(s,χ) at s=0; m(χ) nonnegative integer order of zero there: L'/L(s,χ)=m(χ)/s+b(χ)+O(|s|) near s=0.
- Principal χ: L(s,χ)=ζ(s)prod_(p|q)(1-p^(-s)); ζ(0)!=0 and product factors simple zeros => m(χ)=ω(q), number of distinct primes dividing q.
- Nonprincipal χ induced by primitive χ* mod q*>1: L(s,χ)=L(s,χ*)prod_(p|q,p∤q*)(1-χ*(p)p^(-s)); primitive factor at most simple zero at s=0, each product factor has simple zero there as stated, => order <=1+ω(q)-ω(q*)<=ω(q). [note: a product factor has a simple zero at s=0 only if χ*(p)=1; the upper bound uses at most simple zeros.]
(6.8) m(χ)<=ω(q).

**Lemma 6.7.** For any positive integer q and any Dirichlet character χ mod q,

(6.9) sum_(ρ in Z(χ),|γ|<=1) 2/|ρ(2-ρ)| < sqrt(q)log^2 q/40+3.4596log^2 q+12.938log q+7.3912.
- |ρ|>=β, |2-ρ|>=2-β, so replace summand by 2/(β(2-β)).
- [p. 68] Hypothesis Z_1(9.645908801) <= [21, Theorem 1]; for these zeros except possible β_0 and 1-β_0, 1/(R_1 log q)<β<1-1/(R_1 log q) <= Definition 3.1, symmetry after (2.2).
- No exceptional zero: β=1/2 gives summand 8/3; if β!=1/2, pair β+iγ and 1-β+iγ with 1-β<1/2<β.
(6.10) 2/(β(2-β))+2/((1-β)(1+β))=1/(1-β)+1/(1+β)+2/(β(2-β))<1/(1-β)+2/3+8/3<R_1 log q+10/3.
- Average per zero <=R_1 log q/2+5/3 (paper invokes q>=10^5 despite statement "any positive integer q").
(6.11) sum_(ρ in Z(χ),|γ|<=1) 2/(β(2-β)) <= (R_1 log q/2+5/3)N(1,χ).
- Exceptional zero case: 0<1-β_0<=1/(R_1 log q)<1/2<1-1/(R_1 log q)<=β_0<1, and 40/(sqrt(q)log^2 q)<=1-β_0 <= Proposition 1.11.
- Pair contribution <1/(1-β_0)+10/3<=sqrt(q)log^2 q/40+10/3 <= (6.10).
(6.12) sum_(ρ in Z(χ),|γ|<=1) 2/|ρ(2-ρ)| < sqrt(q)log^2 q/40+10/3+(R_1 log q/2+5/3)(N(1,χ)-2).
- [p. 69] Proposition 2.5, q*<=q:
(6.13) N(1,χ)=N(1,χ*)<(1/π)log(q*/(2πe))+C_1 log q*+C_2<0.71731 log q+4.4347.
- RHS (6.12) larger than RHS (6.11) as stated. Insert (6.13), round constants up => (6.9).
- If no exceptional zero, first term of RHS (6.9) can be replaced by 2(0.71731 log q+4.4347).

**Proof of Proposition 1.12.**
- [21,(3.16)]:
(6.14) |b(χ)| <= |ζ'(2)/ζ(2)|+1+sum_(ρ in Z(χ))2/|ρ(2-ρ)|+q log q/4.
  Last term may be omitted for primitive χ <= [33,p.415].
- [21,p.275]:
(6.15) sum_(ρ in Z(χ),|γ|>1) 2/|ρ(2-ρ)|<4int_1^inf N(t,χ)dt/t^3.
- N(t,χ)<(t/π)log(q*t/(2πe))+C_1 log(q*t)+C_2<=(t/π)log(qt/(2πe))+C_1 log(qt)+C_2 <= Proposition 2.5.
- RHS (6.15) <=4int_1^inf ((t/π)log(qt/(2πe))+C_1 log(qt)+C_2)t^(-3)dt=4((log q-log(2π))/π+C_1(2log q+1)/4+C_2/2)<2.0713 log q+8.735.
- Combine with Lemma 6.7:
(6.16) sum_(ρ in Z(χ))2/|ρ(2-ρ)| <= sqrt(q)log^2 q/40+3.4596log^2 q+15.01 log q+16.126.
- [p. 70] (6.14),(6.16) => |b(χ)|<=|ζ'(2)/ζ(2)|+sqrt(q)log^2 q/40+3.4596log^2 q+15.01log q+17.126+q log q/4<0.2515 q log q <= q>=10^5.

**Proof of Proposition 6.2.**
- As [21, Theorem 3.6] without GRH(1), gives (6.1) with
(6.17) ε_1 < (φ(q)/x)(log 2/2+|d_2|log(2x)+|d_1+d_2|),
  d_1=(1/φ(q))sum_(χ mod q) conj(χ(a))(m(χ)-b(χ)), d_2=-(1/φ(q))sum_(χ mod q)conj(χ(a))m(χ) <= [21,(3.4),(3.5)].
(6.18) |d_2|<=(1/φ(q))sum_(χ mod q)m(χ)<=ω(q)<=log q/log 2
  <= (6.8).
(6.19) |d_1+d_2|=|(1/φ(q))sum_(χ mod q)conj(χ(a))b(χ)|<=(1/φ(q))sum_(χ mod q)|b(χ)|<0.2515q log q
  <= Proposition 1.12.
- Substitute into (6.17): ε_1<(φ(q)/x)(log 2/2+(log q/log 2)log(2x)+0.2515q log q).
- q>=10^5 => log 2/2+(log q/log 2)log(2x)+0.2515q log q<log q log x/log 2+0.2516q log q. Gives (6.a).

#### [p. 71] §6.3 Explicit upper bounds for ψ and θ

- Use Proposition 6.2 with m=2 and existing estimates, since exceptional zeros force x very large. Define

(6.20) X=sqrt(log x/R_1), α=X/log q-1, H=q^α=e^X/q.

**Lemma 6.8.** Let integer q>=10^5, χ mod q. For x>=exp(4R_1 log^2 q),
  sum_(ρ in Z(χ),ρ!=β_0,|γ|<=H) x^(β-1)/|ρ|<0.5001Xe^(-X),
  excluding exceptional zero β_0 if it exists.
- Exclude both β_0,1-β_0 initially. Sum <ε_2+ε_3+ε_4 <= [21, proof of Lemma 3.7], Proposition 2.5, with
  - ε_2 < (q log q+α log^2 q)/x+(1/(2sqrt(x)))*((1+4α+α^2)log^2 q/(2π)+(2+α)log q/π+(C_1(α+1)log q+C_2)/q^α+0.798 log q+11.075).
  - ε_3=(C_1 X+C_2)e^(-X)/q^α.
  - ε_4=(1/2)int_1^(q^α) t^(-1)exp(-log x/(R_1 log(qt)))log(qt/(2π))dt=(1/2)int_1^(q^α) t^(-1)exp(-X^2/log(qt))log(qt/(2π))dt.
- x=exp((1+α)^2 R_1 log^2 q), q>=10^5, α>=1 => ε_2<10^(-1000)Xe^(-X), ε_3<10^(-5)Xe^(-X) <= calculus.
- ε_4 < (1/2)int_1^(q^α) exp(-X^2/log(qt))log(qt)dt/t=(X^4/2)int_X^(X^2/log q) e^(-u)du/u^3 <(X^4/2)int_X^inf e^(-u)du/X^3=Xe^(-X)/2 <= substitution u=-X^2/log(qt) as printed, [9,p.1473]. [note: final integral has positive u; substitution sign in prose differs.]
- [p. 72] ε_2+ε_3+ε_4<0.50005Xe^(-X).
- If β_0 exists, β_0>=1-1/(R_1 log q)>=0.99 <= Definition 6.1, q>=10^5; β_0<=1-40/(sqrt(q)log^3 q) <= weaker consequence of Proposition 1.11 (which has log^2 q); log q<=X/2 by x hypothesis.
- x^((1-β_0)-1)/(1-β_0)<=sqrt(q)log^3 q*x^(-0.99)/40<=X^3 e^(X/4)/(320 x^0.99)<10^(-1000)Xe^(-X) <= calculus.
- Combine => sum <0.50005Xe^(-X)+10^(-1000)Xe^(-X)<0.5001Xe^(-X).

**Lemma 6.9.** Let integer q>=10^5, χ mod q. For x>=exp(4R_1 log^2 q),
  sum_(ρ in Z(χ),|γ|>H) x^(β-1)/|ρ(ρ+1)(ρ+2)|<0.511Xe^(-X)q^(-2α),
  H,X,α as (6.20).
- Sum <ε_5+ε_6+ε_7 <= [21, proof of Lemma 3.8], Proposition 2.5, with
  - ε_5 < (1/(2q^(3α)sqrt(x)))*(q^α(1+α)log q/(2π)+0.798(α+1)log q+10.809)+4log q/(xq^(2α)).
  - ε_6=(C_1/2)int_(q^α)^inf t^(-4)exp(-log x/(R_1 log(qt)))dt+(1/2)int_(q^α)^inf t^(-3)exp(-log x/(R_1 log(qt)))log(qt/(2π))dt.
  - ε_7=(C_1 X+C_2)e^(-X)/q^(3α).
- ε_5<10^(-1000)Xe^(-X)q^(-2α), ε_7<0.00001Xe^(-X)q^(-2α) <= calculus.
- ε_6<(1/2)int_(q^α)^inf t^(-3)exp(-log x/(R_1 log(qt)))log(qt)dt=(1/2)I_(2,2)((1+α)^2log^2 q,q;q^α) <= Definition 4.1.
- [p. 73] I_(2,2)((1+α)^2log^2 q,q;q^α)=(1+α)^2q^2log^2 q K_2(2sqrt(2)(1+α)log q;sqrt(2)) <= Lemma 4.4.
- ε_6<(1/2)(1+α)^2q^2log^2 q K_2(2sqrt(2)(1+α)log q;sqrt(2))<(1/2)q^2(X+1/2)e^(-3X)=(1/2)(1+1/(2X))Xe^(-X)q^(-2α)<0.5109Xe^(-X)q^(-2α) <= [36,Lemmas 4,5].
- Sum <0.511Xe^(-X)q^(-2α).

**Lemma 6.10.** For q>=10^5 and x>=exp(4R_1 log^2 q),
  |ψ(x;q,a)-x/φ(q)| <= (1.012/φ(q))x^β_0+1.4579x sqrt(log x/R_1) exp(-sqrt(log x/R_1)),
  first term only if some L(s,χ) mod q has exceptional β_0 (Definition 6.1).
- α>=1 by x hypothesis; m=2, δ=2/H<=2*10^(-5) in Proposition 6.2 gives error bounded above by
(6.21) (x/φ(q))*(U_(q,2)(x;2/q^α,q^α)+V_(q,2)(x;2/q^α,q^α)+2/q^α)+log q log x/log 2+0.2516q log q.
- U_(q,2)=A_2(δ)sum_(χ mod q)sum_(ρ in Z(χ),|γ|>H)x^(β-1)/|ρ(ρ+1)(ρ+2)|=(H^2+6H+18+20/H)*same sum <1.001q^(2α)φ(q)*0.511Xe^(-X)q^(-2α)<0.512φ(q)Xe^(-X) <= (2.4),(2.5), Lemma 6.9.
- V_(q,2)=(1+2/H)sum_(χ mod q)sum_(ρ in Z(χ),|γ|<=H)x^(β-1)/|ρ| <= (1+2q^(-α))x^(β_0-1)/β_0+(1+2q^(-α))φ(q)*0.5001Xe^(-X) <= (2.6), Lemma 6.8 (β_0 term if exists).
- [p. 74] Substitute into (6.21): error <= (1+2q^(-α))x^β_0/(φ(q)β_0)+0.5001x(1+2q^(-α))Xe^(-X)+0.512xXe^(-X)+2x/(φ(q)q^α)+log q log x/log 2+0.2516q log q.
- x=exp((1+α)^2R_1 log^2 q), α>=1. For 10^5<=q<3*10^5 verify computationally that
(6.22) 0.5001(1+2q^(-α))+0.512+2e^X/(φ(q)q^α X)+e^X log q log x/x X log 2+0.2516e^X q log q/(xX)
  is <=1.4579, maximal at α=1,q=120120. [note: fourth term printed with x, X, log 2 outside a single denominator, as in LaTeX source; normalization of (6.21) requires denominator xX log 2.]
- For q>=3*10^5, n/φ(n)<e^γ loglog n+2.50637/loglog n <= [35, Theorem 15] gives same bound.
- β_0>=1-1/(R_1 log q) => error <1.012x^β_0/φ(q)+1.4579xXe^(-X).

**Lemma 6.11.** Let a,q integers, q>=3,gcd(a,q)=1. If x>=10^500, |ψ(x;q,a)-θ(x;q,a)|<1.001sqrt(x) and |ψ(x;q,a)-θ_#(x;q,a)|<1.001sqrt(x), θ_# as (5.1).
- θ(y)<y+y/(2log y) for y>1 <= [35, Theorem 4,p.70].
- [p. 75] f(x)=x^(1/2)+x^(1/2)/log x+x^(1/3)log x/log 2+3x^(1/3)/(2log 2).
- 0<=ψ-θ<=sum_(k=2..floor(log x/log 2))θ(x^(1/k))<=θ(x^(1/2))+θ(x^(1/3))log x/log 2<=x^(1/2)+x^(1/2)/log x+(x^(1/3)+3x^(1/3)/(2log x))*log x/log 2=f(x).
- ξ_2(q,a)<=φ(q) => ξ_2(q,a)sqrt(x)/φ(q)<=sqrt(x) => -f(x)<-sqrt(x)<=ψ-(θ+ξ_2(q,a)sqrt(x)/φ(q))<=f(x).
- Both absolute errors bounded by f(x); f(x)/sqrt(x) decreasing, <1.001 for x>=10^500.

**Lemma 6.12.** For q>=10^5 and x>=exp(4R_1 log^2 q),
  |ψ(x;q,a)-x/φ(q)| <= (1.012/φ(q))x^(1-40/(sqrt(q)log^2 q))+1.4579x sqrt(log x/R_1)exp(-sqrt(log x/R_1)),
  |θ(x;q,a)-x/φ(q)| <= (1.012/φ(q))x^(1-40/(sqrt(q)log^2 q))+1.4579x sqrt(log x/R_1)exp(-sqrt(log x/R_1))+1.001sqrt(x).
  First term on each RHS only if exceptional zero for quadratic L-function with conductor q, as stated.
- <= Proposition 1.11, Lemmas 6.10,6.11, since exp(4R_1(log 10^5)^2)>10^500.
- Both bounds O(x/(log x)^Z) for fixed real Z. Exceptional-zero summand dictates huge x range.

[p. 76] **Lemma 6.13.** Let integer q>=10^5, real Z, real κ_1>=0.0132 satisfying 460.516κ_1/(log κ_1+13.087)>=Z. For all x>=exp(κ_1 sqrt(q)log^3 q),
  (1.012/φ(q))x^(1-40/(sqrt(q)log^2 q))<=10^(-4)x/(log x)^Z.
- κ_1 log q/log(κ_1 sqrt(q)log^3 q) increasing for q>=exp(e/κ_1^(1/3)) <= logarithmic derivative. κ_1>=0.0132 => increasing for q>10^5.
- Compare value at 10^5: κ_1 sqrt(q)log^3 q/log(κ_1 sqrt(q)log^3 q)>=(5κ_1 log 10/(log κ_1+log(10^(5/2)(log 10^5)^3)))sqrt(q)log^2 q>(11.5129κ_1/(log κ_1+13.087))sqrt(q)log^2 q.
- log x>=κ_1 sqrt(q)log^3 q>=0.0132sqrt(10^5)log^3(10^5)>e. log x/loglog x increasing for log x>=e => log x/loglog x>=(11.5129κ_1/(log κ_1+13.087))sqrt(q)log^2 q.
- 40log x/(sqrt(q)log^2 q)>=Z loglog x <= hypothesis, 40*11.5129=460.516.
- φ(q)>=20736 for q>=1.2*10^5 <= [35, Theorem 15]; extend to q>=10^5 by direct computation.
- 40log x/(sqrt(q)log^2 q)+log φ(q)>=log 20736+Z loglog x => φ(q)x^(40/(sqrt(q)log^2 q))>=20736(log x)^Z.
- x/(log x)^Z>=20736x^(1-40/(sqrt(q)log^2 q))/φ(q)>=10^4*(1.012/φ(q))x^(1-40/(sqrt(q)log^2 q)).

[p. 77] **Lemma 6.14.** Suppose real R,κ_2,Z, 1<=R<=10, κ_2>1, Z<=(sqrt(κ_2/R)+log(sqrt(R_1)/7.2895))/log κ_2-1/2. For all x>=e^κ_2,
  1.4579x sqrt(log x/R)exp(-sqrt(log x/R))<=(1/5)x/(log x)^Z.
- f(u)=log(e^u/(7.2895u))/log(Ru^2) for u>1/sqrt(R). f'(u)=((u-1)log(Ru^2)-2log(e^u/(7.2895u)))/(u log^2(Ru^2)).
- Denominator positive; numerator continuous, tends to inf, derivative log(Ru^2)>0, positive at u=1/sqrt(R) since 1<=R<=10 => f increasing.
- Hypothesis gives Z<=f(sqrt(κ_2/R)) as stated. [note: evaluating f actually gives log(sqrt(R)/7.2895), not log(sqrt(R_1)/7.2895) in statement. Application chooses R=R_1.]
- x>=e^κ_2,κ_2>1 => Z<=f(sqrt(log x/R)). Z<=f(u) iff (1/5)/(Ru^2)^Z>=1.4579u/e^u. Multiply by x.

**Lemma 6.15.** Let real κ_3,Z, κ_3>1,Z<=(κ_3-6.44)/(2log κ_3). For all x>=e^κ_3, 1.001sqrt(x)<=(1/25)x/(log x)^Z.
- f(u)=(u-6.44)/(2log u) increasing for u>1; Z<=f(κ_3)<=f(log x).
- Equivalent to 1.001sqrt(x)<=(1.001/e^3.22)x/(log x)^Z; 1.001/e^3.22<1/25.

[p. 78] **Proposition 6.16.** Let integer q>=10^5, real Z,κ_1>=0.0132,κ_2>1,κ_3>1 (as stated), satisfying

(6.23) Z<=min{460.516κ_1/(log κ_1+13.087), (sqrt(κ_2/R_1)-0.85317)/log κ_2-1/2, (κ_3-6.44)/(2log κ_3)},

R_1 as Definition 6.1. Then for all x>=exp(max{κ_1 sqrt(q)log^3 q,κ_2,κ_3}), |ψ(x;q,a)-x/φ(q)|<=(1/4)x/(log x)^Z and |θ(x;q,a)-x/φ(q)|<=(1/4)x/(log x)^Z.
- Need x>=4R_1 log^2 q as printed, with stronger q>=10^5, x>=κ_1 sqrt(q)log^3 q. [note: Lemma 6.12 requires these lower bounds for log x, not x; the proposition hypotheses imply the exponential threshold.]
- Choose R=R_1 in Lemma 6.14, log(sqrt(R_1)/7.2895)>-0.85317. Lemmas 6.12–6.15 yield
(6.24) max{|ψ(x;q,a)-x/φ(q)|,|θ(x;q,a)-x/φ(q)|}<=(1/5+1/25+10^(-4))x/(log x)^Z
  <=(1/4)x/(log x)^Z.

**Corollary 6.17.** Let integer q>=10^5 and real 1<=A<=8. If real x>=exp(0.03A sqrt(q)log^3 q), then |ψ(x;q,a)-x/φ(q)|<=(1/160)x/(log x)^A and |θ(x;q,a)-x/φ(q)|<=(1/160)x/(log x)^A.
- Set κ_1=0.03A,κ_2=κ_3=14400A,Z=A+0.4. Hypotheses (6.23) hold for 1<=A<=8 <= calculus.
- [p. 79] κ_1 sqrt(q)log^3 q>=0.03A sqrt(10^5)(log 10^5)^3>14400A=max{κ_2,κ_3}.
- Proposition 6.16 applies; log x>14400A => (1/4)x/(log x)^Z=(1/4)x/((log x)^A(log x)^(Z-A))<(1/(4*14400^0.4))x/(log x)^A<(1/160)x/(log x)^A.
- A=1 completes Theorems 1.1 and 1.2 for q>10^5 with c_ψ=c_θ=1/160, x_ψ=x_θ=exp(0.03sqrt(q)log^3 q).
- Oesterlé [27] could improve lower x threshold to exp(κ' sqrt(q)(log q)^(2+o(1))) for κ'>0, explicit o(1) from (6.2). Extra powers of log x allow prefactor decreasing with q; similar estimates [47, Theorem 1.2] for integer 1<=A<=10, not directly comparable because normalized by φ(q); Proposition 6.16 can sharpen [47] for q>10^5.

**Proposition 6.18.** Let integer q>=10^5; suppose no quadratic Dirichlet L-function with conductor q has real zero exceeding 1-R_1/log q (as printed). Let real κ_2,Z, κ_2>1 and Z<=(sqrt(κ_2/R_1)-0.85317)/log κ_2-1/2. Then for all x>=exp(max{κ_2,4R_1 log^2 q}), |ψ(x;q,a)-x/φ(q)|<=(1/4)x/(log x)^Z and |θ(x;q,a)-x/φ(q)|<=(1/4)x/(log x)^Z.
- First bound <= Lemmas 6.10 (no exceptional zero),6.14. Second <= Lemmas 6.12,6.14,6.15.
- [note: exceptional zero threshold in Definition 6.1 is 1-1/(R_1 log q), not 1-R_1/log q. Proof presumes absence of exceptional zeros among characters mod q, including possible inducing characters; statement specifies conductor q.]
- By Platt [31] no exceptional zero for 10^5<q<=4*10^5.

#### [p. 80] §6.4 Conversion of θ estimates to π estimates for large q

**Proposition 6.19.** Let integer q>=10^5 and real Z>0,κ_1>=0.0132,κ_2>1,κ_3>1 satisfying (6.23). If real x satisfies x/(log x)^(Z+1)>=2000 exp(max{κ_1 sqrt(q)log^3 q,κ_2,κ_3,Z+28}), then

(6.25) |π(x;q,a)-Li(x)/φ(q)|<=(1/4)x/(log x)^(Z+1).
- x_4=exp(max{κ_1 sqrt(q)log^3 q,κ_2,κ_3,Z+28}). f(x)=x/(log x)^(Z+1) increasing for x>e^(Z+1), hence x>=x_4. f(x_4)<2000x_4. Equation f(x)=2000x_4 has unique solution x_5>x_4; proposition asserts (6.25) for x>=x_5.
- Start at (5.7): π-Li/φ(q)=E(x_4;q,a)+(θ(x;q,a)-x/φ(q))/log x+int_(x_4)^x (θ(x;q,a)-x/φ(q))dt/(t log^2 t), as printed. [note: same x/t issue as (5.7); condition f(x)>=2000x_4 also has small-x solutions near x=1, not handled by the proof.]
- log x_4>=Z+28>Z+1; (6.24) => |π-Li/φ(q)|<=|E(x_4;q,a)|+0.2401x/(log x)^(Z+1)+0.2401int_(x_4)^x dt/(log t)^(Z+2).
- <=|E(x_4;q,a)|+0.2401x/(log x)^(Z+1)+(0.2401/(log x_4-(Z+1)))int_(x_4)^x (log t-(Z+1))dt/(log t)^(Z+2).
- Integral=[t/(log t)^(Z+1)]_(x_4)^x => error <=|E(x_4;q,a)|+(0.2401(log x_4-Z)/(log x_4-(Z+1)))x/(log x)^(Z+1)-(0.2401/(log x_4-(Z+1)))x_4/(log x_4)^(Z+1).
- Discard negative term.
- For u>3, |E(u;q,a)|<=max{π(u;q,a)+u/(φ(q)log u),Li(u)/φ(q)+θ(u;q,a)/log u}<=2u <= Definition 5.6, replace π(u;q,a),θ(u;q,a) by π(u),θ(u), [35].
- [p. 81] Thus error <=2x_4+(0.2401(log x_4-Z)/(log x_4-(Z+1)))x/(log x)^(Z+1)=x/(log x)^(Z+1)*(0.2401(log x_4-Z)/(log x_4-(Z+1))+2x_4(log x)^(Z+1)/x).
- (log x)^(Z+1)/x decreasing for x>e^(Z+1); log x_5>log x_4>=Z+28>Z+1. For x>=x_5 bound last term by 2x_4(log x_5)^(Z+1)/x_5=1/1000 <= definition x_5. [note: source prints equality rather than <= for this substitution.]
- First term in parentheses decreases with log x_4 when log x_4>Z+1, at Z+28 it is <0.249; sum <1/4 => (6.25).

**Corollary 6.20.** For all q>10^5 and x>=exp(0.03sqrt(q)log^3 q), |π(x;q,a)-Li(x)/φ(q)|<=(1/160)x/log^2 x.
- Choose Z=1.4,κ_1=0.0295,κ_2=κ_3=14200; hypotheses (6.23) hold by calculation.
- q>=10^5 => κ_1 sqrt(q)log^3 q>=κ_1 sqrt(10^5)(log 10^5)^3>14200>=max{κ_2,κ_3,Z+28}.
- Need x/(log x)^(Z+1)>=2000exp(κ_1 sqrt(q)log^3 q). x>=exp(0.03sqrt(q)log^3 q) implies x/(log x)^2.4>=exp(0.03sqrt(q)log^3 q)/(0.03sqrt(q)log^3 q)^2.4.
- Need exp(0.0005sqrt(q)log^3 q)>2000(0.03sqrt(q)log^3 q)^2.4. [p. 82] Verify at q=10^5 and quotient increasing by logarithmic derivative.
- Proposition 6.19 => error <=(1/4)x/(log x)^(Z+1)=(1/4)x/(log^2 x (log x)^(Z-1))<x/(4*14400^0.4 log^2 x)<(1/160)x/log^2 x.
- Completes Theorem 1.3 for large q.

### [pp. 87–88] Appendix A.3 — Lemma A.1 (moduli twice an odd integer)

**Lemma A.1.** Let k>=3 be odd, a odd and coprime to k. For all x>=2:
- |ψ(x;2k,a)-ψ(x;k,a)| <= (1+log(x/2)/log(k+1)) log 2 <= log x.
- |θ(x;2k,a)-ψ(x;k,a)| <= log 2 < 1.
- |π(x;2k,a)-π(x;k,a)| <= 1.

[note: the middle inequality prints ψ(x;k,a), but its proof and later applications use θ(x;k,a); retained as printed.]

Proof:
- ψ(x;k,a)=ψ(x;2k,a)+ψ(x;2k,a+k). The latter progression consists of even integers, hence counts only powers of 2; 2^j ≡ a+k (mod 2k) iff 2^j ≡ a (mod k).
- If there is a power, let 2^m be the smallest and n=ord_k(2). Powers in the class are 2^m,2^(m+n),2^(m+2n),…; for x>=2^m their count is 1+floor(log(x/2^m)/log(2^n)) <= 1+log(x/2^m)/log(2^n) <= 1+log(x/2)/log(k+1), since m>=1 and 2^n≡1 (mod k) gives 2^n>=k+1. If x<2^m the count is zero.
- Multiply by log 2 to obtain first bound; second and third follow by the same progression splitting, with only the prime 2 counted differently (hence the notation issue above).


## Computations

[p. 5–8] Individual leading constants and best-possible thresholds for q=3,...,10: (1.a). Full data for 3<=q<=10^5 at http://www.nt.math.ubc.ca/BeMaObRe/; computation methods and time deferred to Appendix A. In particular (1.15) uses q=3 and checks below x_π(3). Corollary 1.6 fits envelopes 50q^2,22q^2 to results for x<x_π(q), 1<=q<=1200. Corollaries 1.7–1.8 and Theorem 1.9 use Appendix A.8, A.9, A.3 respectively.
[p. 12–14] For each small q, optimization over m eventually selects m in {6,7,8,9}. Verification of (2.10) for principal χ for 1<=T<=1014 is computational (Appendix A.1). Platt's external verified heights: conductor q*<=4*10^5, 10^8/q*; ζ: 30,610,046,000 (Definition 2.6; Proposition 2.7). Authors use Rubinstein's lcalc [37] for direct zero computations. Lemma 2.18 invokes finite checks for 3<=m<=25 (with the printed discrepancies noted above).
[p. 37] τ_m and ω_m in Definition 4.12; Lemma 4.13(a) uses checks of positivity and increasing derivative at λ=log(10^8).
[p. 51–52] Small-modulus c_ψ(q): optimize m in {6,7,8,9}, H_1(m)<=H<=H_2(q); R=5.6, H_2(d)=h_3(d), H_0(d) by conductor ranges in proof of Theorem 1.1. Then exhaustive search below x_2(q) or x_2(q/2) for smallest x_ψ(q), verify (1.10)–(1.11). θ and θ_# use Theorem 5.5 with prime-power correction. [p. 58–61] π: use x_3=10^11, check (5.6), set c_π(q)=c_θ(q)(log(10^11)-1)/(log(10^11)-2), exhaustively find x_π(q). Maximum x_θ(3)=7,932,309,757; minimum x_π(99,989)=14,735. Check c_π(q)φ(q)<1 for 3<=q<=1200; exhaustive checks below x_π(q) give Corollary 1.6 thresholds. Direct computations: Lemma 5.8 remainder positive at x=190; Lemma 5.9 f(1865)<3/2; proof of Theorem 1.5 f(7.2)<14,735, g(7.2)<1.
### [p. 82] Appendix A — computational details

The authors used C++, Perl, Python and Sage, with awk, grep and sort for data handling; computations ranged from seconds on a laptop to thousands of cluster CPU-hours. Code/data index: http://www.nt.math.ubc.ca/BeMaObRe/. All computations here are reported from the paper, not independently rerun.

### [p. 82] A.1 — principal-character zero count and ν_2

To finish Proposition 2.5 for χ_0, check 1<=T<=1014 against ζ-zero tables (LMFDB [20] or Sage). For kth positive-height zero 1/2+iγ_k, evaluate upper/lower bounds at T=γ_k, with N(T,χ_0)=2(k-1) on the left and 2k on the right. Code and output: BeMaObRe/c-psi-theta-pi/prop2.6/.

### [pp. 82–84] A.2 — computation of ν_2 with lcalc

- H_0 is constant for characters of each conductor d; ν_2(q,H_0)=sum_(d|q) sum_(χ mod q, q*=d) ν_1(χ,H_0(d)). H_0(d)=0 or >=10.
- For h=0, sum_(χ mod q,q*=d) ν_1(χ,0)=ν_0(d,0)-barν_0(d,0), where ν_0(d,0)=0 and barν_0(d,0)=φ*(d)Θ(d,1)-φ*(d)floor((1/π)log(d/(2πe))+C_1 log d+C_2).
- For h>=1, lcalc reports only positive-height zeros for real χ and only one representative of each nonreal conjugate pair. N'(h,χ) counts zeros with imaginary part in [0,h] if χ real, and equals N(h,χ) otherwise. A prime on a character sum denotes one representative per conjugate pair.
- barν_0(d,h)=φ*(d)Θ(d,h)+(2/h) sum'_(χ mod q,q*=d) N'(h,χ).
- ν_0(d,h)=sum_(χ mod q,q*=d) sum_(ρ in Z(χ), |γ|<=h) 1/sqrt(γ^2+1/4) = 2(sum_(χ real,q*=d) sum_(ρ in Z(χ),0<γ<=h) 1/sqrt(γ^2+1/4) + sum'_(χ nonreal,q*=d) sum_(ρ in Z(χ),0<γ<=h) 1/sqrt(γ^2+1/4)).
- Thus sum_(χ mod q,q*=d) ν_1(χ,h)= -φ*(d)Θ(d,h)-sum_(χ,q*=d) N(h,χ)/h+ν_0(d,h)=ν_0(d,h)-barν_0(d,h). Summing over d|q yields ν_2(q,H_0)=sum_(d|q)(ν_0(d,H_0(d))-barν_0(d,H_0(d))).
[note: the printed second expression for ν_0 uses positive heights for nonreal χ as well, whereas N'(h,χ)=N(h,χ) for nonreal χ and conjugation relates opposite heights; the equality is retained as printed, without assuming symmetry within a nonreal character. Markdown contains malformed “0<γ<≤h”.]
- Available data heights: 10^4 for d<=12, 10^3 for d<=1000, 10^2 for d<=2500, 10 for d<=10^4. Use the largest available height strictly smaller than H. Example H=120: 100 for d<=2500, 10 for 2500<d<=10^4, 0 otherwise.

### [pp. 84–88] A.3 — worst-case errors for q<=10^5, x<=x_2(q)

- Independently for each q, generate primes with C++ primesieve [45] (wheel-factorized sieve of Eratosthenes; faster than reading stored primes), update π, θ, ψ by residue class. π uses integer arithmetic; θ and ψ sum up to 10^12 floating-point values, so use interval arithmetic.
- Maintain running maxima of (ψ-x/φ(q))/sqrt(x), (θ-x/φ(q))/sqrt(x), log(x)(π-Li(x)/φ(q))/sqrt(x), and (θ_#-x/φ(q))/sqrt(x). The expressions decrease between jumps, so check both limits at primes/prime powers and interval endpoints; record running extrema when they change. For 2<=x<=10^11, about one hour per modulus per single WestGrid core; overall about one month elapsed.
- Li(z)=Ei(log z)-Ei(log 2), Ei(u)=-int_(-u)^inf exp(-t)/t dt. Series [1,(5.1.10)]: Ei(u)=C_0+log|u|+sum_(k>=1)u^k/(k k!). Direct evaluation too slow; precompute at 33*1000 equally spaced points on 0<=u<=33 (1<=z<=exp(33)≈2*10^14), then Taylor expand around precomputed v:
(A.1) Ei(u)=Ei(v)+exp(v)((u-v)/v+(v-1)(u-v)^2/(2v^2)+(v^2-2v+2)(u-v)^3/(6v^3)+…).
- Cubic truncation suffices; bound Lagrange remainder within interval arithmetic. [note: Ei and the expansion are singular at v=0, although range is printed with endpoint 0.]
- For 3<=q<=10^5, q not≡2 (mod 4), 1<=x<=x_2(q), and gcd(a,q)=1:
(A.2) |ψ(x;q,a)-x/φ(q)|/sqrt(x)<=1.118034 (q=4,x=5^-); |θ(x;q,a)-x/φ(q)|/sqrt(x)<=1.817557 (q=8,x=11257^-); |θ_#(x;q,a)-x/φ(q)|/sqrt(x)<=1.053542 (q=3,x=227^-); log(x)|π(x;q,a)-Li(x)/φ(q)|/sqrt(x)<=2.253192 (q=4,x=229^-).
- Define optimal b constants over 1<=x<=x_2(q) by:
(A.3) |ψ(x;q,a)-x/φ(q)|<=b_ψ(q)sqrt(x); |θ(x;q,a)-x/φ(q)|<=b_θ(q)sqrt(x); |θ_#(x;q,a)-x/φ(q)|<=b_(θ#)(q)sqrt(x); |π(x;q,a)-Li(x)/φ(q)|<=b_π(q)sqrt(x)/log x.
- Sample b values (round up in last digit):

|q|x_2(q)|b_ψ|b_θ|b_(θ#)|b_π|
|---:|---:|---:|---:|---:|---:|
|3|4*10^13|1.070833|1.798158|1.053542|2.186908|
|4|4*10^13|1.118034|1.780719|1.034832|2.253192|
|5|4*10^13|0.886346|1.412480|0.912480|1.862036|
|7|10^13|0.782579|1.116838|0.829249|1.260651|
|8|10^13|0.926535|1.817557|0.887952|2.213119|
|9|10^13|0.788900|1.108042|0.899812|1.229315|
|11|10^13|0.878823|0.976421|0.885771|1.103821|
|12|10^13|0.906786|1.735501|0.906786|2.001350|
|101|10^12|0.709028|0.709028|0.717402|0.777577|
|10001|10^11|0.735215|0.735215|0.735215|0.735207|
|10^5|10^11|0.735419|0.735419|0.735419|0.735417|

- Earlier computations [33, Table 2] cover 1<=x<=10^10; such results historically support GRH (failure would permit larger-power errors). Skip q≡2 (mod 4) using Lemma A.1 above.
- Time tradeoff: x_2=10^12 for 100<q<=10^4 took similar time to 10^11 for q<=10^5; runs to 10^13 and 4*10^13 took about two weeks elapsed, for q<=5 and q<=100 respectively as printed [note: assignment of the two larger ranges is reversed relative to (1.18)]. Data: BeMaObRe/b-psi-theta-pi/.
- Many b entries approach log(7)/sqrt(7)≈0.735485: for large q in small x range, the first prime p in a class dictates |log p-p/φ(q)|/sqrt(p), near log(p)/sqrt(p); log(x)/sqrt(x) peaks at e^2, with nearest prime 7. Increasing x without limit would make b_ψ,b_θ,b_(θ#) grow irregularly without bound as reported. For small q, centering θ_# error at zero explains smaller b_(θ#) than b_θ.
- Theorem 1.9 reports uniform bounds for 1<=q<=10^5, with extremal cases at q=2; (A.2) and (A.3) give sharper individual bounds for 3<=q<=10^5 as above. [note: the text does not spell out a separate proof of the q=1,2 extremal constants here.]

### [pp. 88–89] A.4 — c_ψ,c_θ,c_π for q<=10^5

- Compute c_ψ with Theorem 4.33, c_θ with Theorem 5.5, c_π with Proposition 5.7. C++ evaluates the formulas; Sage precomputes φ and factorizations for Δ. Mathematica independently verifies these values (authors' report).
- A few seconds for q<=10^5 at fixed m,H,x_2. For each q,x_2 minimize over 4<=m<=12, H_1(m)<=H<=10^9, with optimum m in {6,7,8,9}. Data: BeMaObRe/c-psi-theta-pi/.
- Sample constants (first rows agree with introduction):

|q|c_ψ|c_θ|c_π|
|---:|---:|---:|---:|
|3|0.0003964|0.0004015|0.0004187|
|4|0.0004770|0.0004822|0.0005028|
|5|0.0003665|0.0003716|0.0003876|
|6|0.0003964|0.0004015|0.0004187|
|7|0.0004584|0.0004657|0.0004857|
|8|0.0005742|0.0005840|0.0006091|
|9|0.0005048|0.0005122|0.0005342|
|10|0.0003665|0.0003716|0.0003876|
|11|0.0004508|0.0004553|0.0004748|
|12|0.0006730|0.0006829|0.0007121|
|101|0.0008443|0.0008460|0.0008822|
|10001|0.0034386|0.0034403|0.0035878|
|10^5|0.0051178|0.0051196|0.0053391|

- Confirm x_1(q)<10^11 (A.6), so verifying (5.6) at x_3=10^11 suffices. Compute max_(gcd(a,q)=1)|E(10^11;q,a)| with code analogous to b_θ,b_π. About one hour per modulus, one month elapsed. Data: BeMaObRe/c-psi-theta-pi/E-bound/.

### [pp. 89–91] A.5 — contributions to c_ψ,c_θ,c_π

- Investigated 3<=q<=10^5, 10^11<=x_2<=4*10^13, R=5.6, 3<=m<=12, various H,H_0,H_2. D=(T_1+T_2+T_3+T_4)/φ(q) (Definition 4.32).
- Optimal m in {6,7,8,9}, unexplained. Optimal H reaches the floor called H_1(q) in source around q=5000 [note: Definition 2.17 uses H_1(m)]; smoothing increasingly helps as low-height zeros become more numerous.
- T_4 negligible; T_3 nearly always <2%. T_1 (low zeros) 20–50% for q<=100, ~60% near 10^5; T_2 (zeros possibly close to 1) 50–80% for small q, ~40% for large q. Variation for small q driven by extremely low zeros; near 10^5 zero-counting bounds used instead of direct computations, proportions ~59.5%,39.5%,1%.
- Numeric tables (figure label differs between supplied Markdown and PDF; numerical entries retained). T_i columns are percentages of c_ψ; T_4 essentially 0 throughout.

|q|factorization|m|x_2(q)|H|c_ψ(q)|T_1 %|T_2 %|T_3 %|
|---:|---|---:|---:|---:|---:|---:|---:|---:|
|3|3|8|4*10^13|492130|0.0003964|27.73|72.27|0|
|4|2^2|7|4*10^13|337539|0.0004770|22.18|77.82|0|
|5|5|8|4*10^13|276297|0.0003665|30.39|69.61|0|
|101|101|6|10^12|7484|0.0008443|69.27|30.71|0.02|
|5040|2^4*3^2*5*7|6|10^12|262|0.0011204|37.58|61.54|0.88|
|55440|2^4*3^2*5*7*11|7|10^11|137|0.0034065|62.09|37.30|0.61|
|55441|55441|8|10^11|120|0.0048288|69.93|29.40|0.67|
|99991|99991|8|10^11|120|0.0058889|59.14|39.87|0.99|
|100000|2^5*5^5|8|10^11|120|0.0051178|58.63|40.44|0.94|

### [pp. 91–94] A.6 — x_ψ,x_θ,x_(θ#),x_π,x_0 for q<=10^5

- Three steps: find crude bound x_1 from b and c; exhaustively search only up to x_1 rather than x_2; find simple common upper bound x_0(q).
(A.4) |θ(x;q,a)-x/φ(q)|<c_θ(q)x/log x for all x>=x_θ(q), gcd(a,q)=1.
- Since |θ-x/φ(q)|<b_θ(q)sqrt(x) for x<=x_2(q), solve c_θ(q)x_1/log x_1=b_θ(q)sqrt(x_1), choose relevant large root via Python scipy bisection and round up. x_θ(q)<=x_1(θ;q). For q≡2 (mod 4), use error <b_θ(q/2)sqrt(x)+1 from Lemma A.1; printed equation for x_1 is c_θ(q)x_1/log x_1=b_θ(q)sqrt(x_1)+1 [note: RHS in equation uses q rather than q/2].
- For ψ,θ_#,π when q not≡2 (mod 4), solve c_ψ(q)x_1/log x_1=b_ψ(q/2)sqrt(x_1), c_(θ#)(q)x_1/log x_1=b_(θ#)(q/2)sqrt(x_1), c_π(q)x_1/log^2 x_1=b_π(q/2)sqrt(x_1)/log x_1 as printed [note: q/2 inappropriate for odd q, in contrast to θ equation and intended use of b(q)].
- When q≡2 (mod 4), use same RHS with additional log x_1 for ψ, +1 for θ_# and π. See Lemma A.1.
- Sample x_1 (data BeMaObRe/x-psi-theta-pi/compute-x1/):

|q|x_1(ψ;q)|x_1(θ;q)|x_1(θ#;q)|x_1(π;q)|
|---:|---:|---:|---:|---:|
|3|3.5290*10^9|1.0701*10^10|3.3100*10^9|1.4980*10^10|
|4|2.5810*10^9|7.0120*10^9|2.1260*10^9|1.0712*10^10|
|5|2.7660*10^9|7.4690*10^9|2.8590*10^9|1.2479*10^10|
|6|3.5320*10^9|1.0701*10^10|3.3100*10^9|1.4983*10^10|
|7|1.2830*10^9|2.7140*10^9|1.4080*10^9|3.2310*10^9|
|8|1.1320*10^9|4.8160*10^9|9.9300*10^8|6.7670*10^9|
|9|1.0550*10^9|2.1630*10^9|1.3660*10^9|2.4790*10^9|
|10|2.7680*10^9|7.4690*10^9|2.8600*10^9|1.2482*10^10|
|11|1.7200*10^9|2.1220*10^9|1.7120*10^9|2.5350*10^9|
|12|7.6000*10^8|3.0840*10^9|7.3600*10^8|3.8480*10^9|
|10^5|5.0*10^6|5.0*10^6|5.0*10^6|5.0*10^6|

- For each reduced a mod q, exhaustively locate last prime or prime power p*=p*(q,a) where (A.4) fails, examining limits as in A.3. Printed test: |θ(p*;q,a)-p*/φ(q)|>c_θ(q)p*/log p*. For positive deviation θ(p*;q,a)-x/φ(q)>0, find x_θ(q,a) by Newton or bisection solving θ(p*;q,a)-x/φ(q)=c_θ x/log x. For negative deviation set x_θ(q,a)=p*; use appropriate left limit at jump. Then x_θ(q)=max_(gcd(a,q)=1)x_θ(q,a); analogues for ψ,θ_#,π. [note: strict inequality at a supremum and the printed last-prime test need the left/right-limit convention; x thresholds rounded up as below.]
- [omitted: p. 93 schematic graph of signed θ error versus ±c_θ x/log x; the two cases it illustrates are described above.]
- Sample thresholds rounded up to nearest integer; full data BeMaObRe/x-psi-theta-pi/compute-x0/:

|q|x_ψ(q)|x_θ(q)|x_(θ#)(q)|x_π(q)|
|---:|---:|---:|---:|---:|
|3|576470759|7932309757|576587783|7940618683|
|4|952930663|4800162889|952941971|5438260589|
|5|1333804249|3374890111|1333798729|3375517771|
|6|576470831|7932309757|576587783|7940618683|
|7|686060664|1765650541|500935442|1765715753|
|8|603874695|2261078657|603453377|2265738169|
|9|415839496|929636413|415620108|929852953|
|10|1333804249|3374890111|1333798729|3375517771|
|11|770887529|1118586379|770871139|838079951|
|12|501271535|1305214597|501062258|1970827897|
|10^5|17876|17870|17931|16871|

### [pp. 94–95] A.7 — small x bounds for π and p_n, q<=1200

- For 3<=q<=1200, to deduce Corollary 1.6 from Theorems 1.4–1.5, determine last failure for reduced a of:
  - π(x;q,a)>x/(φ(q)log x);
  - π(x;q,a)<x/(φ(q)log x)(1+5/(2log x));
  - x>π(x;q,a)φ(q)log(π(x;q,a)φ(q));
  - x<π(x;q,a)φ(q)(log(π(x;q,a)φ(q))+(4/3)loglog(π(x;q,a)φ(q))).
- It suffices to check x<x_0(q); integer π permits efficient C++ checking at left and right limits at each prime. Last-failure data BeMaObRe/pi-pn-bounds/ verify the quadratic thresholds in Corollary 1.6. For q=1,2 use [35,(3.2),(3.5),(3.12),(3.13)].

### [pp. 95–96] A.8 — uniform errors for very small x, Corollary 1.7

(A.5) (log x)/x*|ψ(x;q,a)-x/φ(q)|, (log x)/x*|θ(x;q,a)-x/φ(q)|, (log^2 x)/x*|π(x;q,a)-Li(x)/φ(q)|.
- For each 3<=q<=10^5, compute maxima on 10^3<=x<=max{x_ψ(q),x_θ(q),x_π(q)}, and compare the c constants for x beyond individual thresholds. Maxima tend near 10^3 (roughly log x/sqrt x decay). Authors report no maximum above 0.19,0.40,0.59 respectively [note: 0.59 printed, Corollary 1.7 instead uses 0.53; actual maxima below both]. Worst cases for ψ,θ,π respectively: (q=4,x=1423^-,0.1659), (q=4,x=1597^-,0.3126), (q=3,x=1009^-,0.4236).
- Repeat for 10^6<=x<=max thresholds against 0.011,0.024,0.027. Worst: (46,1015853^-,0.0106), (4,100117^-,0.0233), (4,1000117^-,0.0267). [note: printed θ location 100117 is below the stated 10^6 range.]
- For q=2 and x>=3:
  - ψ(x;2,1)=ψ(x;3,1)+ψ(x;3,2)+floor(log x/log 3)log 3-floor(log x/log 2)log 2.
  - θ(x;2,1)=θ(x;3,1)+θ(x;3,2)+log(3/2).
  - π(x;2,1)=π(x;3,1)+π(x;3,2).
- Theorems 1.1–1.3 and triangle inequality give |ψ(x;2,1)-x|<2c_ψ(3)x/log x+1 for x>=x_ψ(3); |θ(x;2,1)-x|<2c_θ(3)x/log x+log(3/2) for x>=x_θ(3); |π(x;2,1)-Li(x)|<2c_π(3)x/log^2 x for x>=x_π(3).
(A.6) |ψ(x)-x|<2c_ψ(3)x/log x+log x for x>=x_ψ(3); |θ(x)-x|<2c_θ(3)x/log x+log 3 for x>=x_θ(3); |π(x)-Li(x)|<2c_π(3)x/log^2 x+1 for x>=x_π(3).
- c_ψ(3)=0.0003964, c_θ(3)=0.0004015, c_π(3)=0.0004187; x_ψ(3)=576470759, x_θ(3)=7932309757, x_π(3)=7940618683. Direct calculation proves Corollary 1.7 for q∈{1,2} and x>=7940618683; exhaustive smaller-x check completes proof.
- For 1<=q<=10^5,x>=10^3, worst cases all q=2,x=1423^-, constants 0.18997,0.3987,0.5261. For x>=10^6, worst cases (q,x,constant) = (46,1015853^-,0.0106), (4,100117^-,0.0233), (2,1090697^-,0.0269). [note: same printed out-of-range θ location.]
- (A.6) yields |π(x)-Li(x)|<0.0008375x/log^2 x for x>=7940618683. Explicit checking below that threshold yields (1.15). Code/data BeMaObRe/cor1.7/, C++ similar to A.3.

### [pp. 96–97] A.9 — uniform range of validity, Corollary 1.8

- Need A>=0.03 with x_ψ(q),x_θ(q),x_(θ#)(q),x_π(q)<=exp(A sqrt(q)log^3 q) for 3<=q<=10^5. Define x_m(q)=max{x_ψ(q),x_θ(q),x_(θ#)(q),x_π(q)}. Compute max_(3<=q<=10^5) log(x_m(q))/(sqrt(q)log^3 q)≈9.92545 at q=3; <=4.21 for q>=4, <0.03 for q>=74.
- For q=3, directly check x<=x_m(3) to prove desired conclusion at x>=16548949≈exp(7.237439 sqrt(3)log^3 3). Similar checking 3<=q<=73 gives conclusion at exp(0.03 sqrt(q)log^3 q) for q>=58, completing Corollary 1.8. Code/data BeMaObRe/cor1.8/.

### [p. 97] A.10 — lower bounds for L(1,χ), Lemma 6.3 and Proposition 1.10

- Sage [38] checks positive fundamental discriminants 4*10^5<=d<=10^7: h(sqrt d)log η_d minimum at d=405173, h=1, η_d=(v_0+u_0 sqrt d)/2, with
  - v_0=25340456503765682334430473139835173;
  - u_0=39810184088138779581856559421585.
  Thus h(sqrt d)log η_d>79.2177 on this range.
- For fundamental d>10^7 and positive integer u_0 with d u_0^2<2.65*10^10 and du_0^2+4 square, check h(sqrt d)log η_d=h(sqrt d)log((sqrt(du_0^2+4)+u_0 sqrt d)/2)>417. Minimum at d=11109293, h=36, η=(10991+33 sqrt d)/2.
- Otherwise d u_0^2>=2.65*10^10: log η_d=log((v_0+u_0 sqrt d)/2)>log(u_0 sqrt d)>=(1/2)log(2.65*10^10)>12, hence h(sqrt d)log η_d>12. Sage code/output BeMaObRe/lemma5.3/.
- [note: the text names Proposition 1.10, but the explicit Sage range begins at 4*10^5, not 6677; the source does not detail the additional checks needed for 6677<q<4*10^5. The separate negative-discriminant bound for large q is in Lemma 6.3. This digest does not supply missing computations.]

### [p. 98] A.11 — computational concluding remarks

- Decreasing R from 5.6 by 10% with other parameters unchanged decreases c_ψ by much less than 1% in all cases. Doubling the quantity printed as c_2(q) typically reduces c_ψ by >=25% for 10^4<q<=10^5; smaller benefit from confirming GRH through 2*10^8/q for all L-functions of conductor q. [note: c_2(q) is not defined as such; compare x_2(q) and constants in main text. The reported small R effect differs from the rough statement in the introduction.]


## Remarks

[p. 6] For q>10^5, assuming absence of exceptional zeros allows substantially smaller x_0(q) (Proposition 6.18).
[p. 9–10] For larger q, Proposition 1.10 improves by a little more than a factor of 10; source refers to “Lemma 1.10” [note: reference printed this way; the detailed statement is later in the paper]. Without an exceptional zero, the proof of Proposition 1.12 would give a bound of shape C sqrt(q) log q. Free parameters (particularly zero-free-region constant R) are retained to facilitate future improvements. Constants in Theorem 1.1 decrease roughly linearly with R as stated. q=10^5 cutoff despite Platt computing up to 4*10^5 is due in part to time and convenience.
[p. 12] More flexible smoothing of [19] could sharpen bounds. The choice m in {6,7,8,9} is computationally optimal for the small moduli; no theoretical explanation given.
[p. 14] [42] has other C_1,C_2 giving better results for large q*T; impact here negligible.

[p. 38] High-zero sums initially decay like a power of x; the maximum of the envelopes occurs in that regime before eventual exp(-c sqrt(log x)) decay. [p. 61] Large-modulus methods may extend Corollary 1.6 to q>1200, at worse thresholds exp(κ sqrt(q)log^3 q).

## Cites

[p. 3–100] References used by the arguments:
- [1] Abramowitz–Stegun 1965: incomplete modified Bessel function K_n, p.376, (9.6.24); Ei series (5.1.10).
- [6] Dusart 2002: q=3 comparison, explicit formula Theorem 2, lower bound in Theorem 1.4 for q=3.
- [9] Ford–Luca–Moree 2014: explicit Pólya–Vinogradov/derivative and exceptional-zero estimates, Lemmas 3,9.
- [10] Frolenkov–Soundararajan 2013: improved Pólya–Vinogradov inequality.
- [11] Goldfeld 1976: effective class-number bound.
- [12] Gourdon 2004: unpublished zeta zero computation confirmed by [30].
- [14] Haneke 1973: real zeros of Dirichlet L-functions, theoretical bound.
- [16] Iwaniec–Kowalski 2004: primitive-character count, p.46.
- [17] Kadiri 2018: explicit zero-free regions.
- [19] Kadiri–Lumley, in preparation: alternate smoothing and Chebyshev-type estimates.
- [20] LMFDB 2013: zeta-zero tables.
- [21] McCurley 1984: explicit PNT-AP error, Theorems 1,2.1,3.6, Lemmas 3.7–3.8, Laurent-coefficient bound (3.16).
- [23] McCurley 1984: zero-free regions for Dirichlet L-functions.
- [24] Montgomery–Vaughan 1973: Brun–Titchmarsh theorem, Theorem 2.
- [25] Montgomery–Vaughan 2007: exceptional zero real and quadratic, §§11.1–11.2; primitive quadratic characters, Theorem 9.13; class-number formulas (4.35),(4.36); Pólya–Vinogradov §9.4.
- [26] Mossinghoff–Trudgian 2015: zero-free region for ζ, used in Proposition 4.34.
- [27] Oesterlé 1988: explicit class-number bound.
- [28] Olver et al. 2018: DLMF (7.8.2), complementary error-function estimates.
- [29] Platt 2011: details of rigorous degree-one L-function computations.
- [30] Platt 2017: verified zeta GRH height 30,610,046,000.
- [31] Platt 2016: verified Dirichlet GRH to 10^8/q*.
- [32] Pomerance 2011: improved Pólya–Vinogradov inequality.
- [33] Ramaré–Rumely 1996: explicit formula Theorem 4.3.1, comparisons Theorems 1–2.
- [34] Rosser 1941: precursor explicit estimates.
- [35] Rosser–Schoenfeld 1962: θ upper bound (Theorem 4, p.70); π and p_n bounds (Theorems 1,3 and corollaries; (3.2),(3.5),(3.12),(3.13)); n/φ(n) bound Theorem 15.
- [36] Rosser–Schoenfeld 1975: Bessel integral estimates, (2.27)–(2.31).
- [37] Rubinstein 2008: lcalc software.
- [38] SageMath 8.1 (2018): computational checks of quadratic class numbers and regulators.
- [40] Trudgian 2012: |S(T)| estimate, Theorem 1.
- [41] Trudgian 2014: N(T) versus S(T), (2.5).
- [42] Trudgian 2015: Dirichlet zero-counting estimate Theorem 1.
- [43] Trudgian 2016: comparison with (1.15), Theorem 2.

- [45] Walisch, primesieve: fast C/C++ prime generation.
- [46] Watkins 2003: imaginary quadratic class-number bounds, Table 4.
- [47] Yamada, arXiv:1306.5322v4: comparison of explicit PNT-AP error bounds.

[pp. 101–103] Acknowledgements, full bibliographic list and author affiliations omitted per digest protocol; argument citations retained above.
