L119 | pp 1-35 of 35 | done

# The smallest prime that does not split completely in a number field

## Results

[p. 4] **Theorem 1.** Let K be a number field of degree l and discriminant d_K. Let N be the least prime that does not split completely in K. Then

N <<_ε d_K^((1+ε)/(4A(l-1))),

A = sup_(λ>=0) (1-l exp(-λ)/(l-1))/λ >= 1-sqrt(2/(l-1)) = 1+O(1/sqrt(l)) -> 1 as l -> inf.

More explicitly, N << (log d_K/l)^2 d_K^((1+o(1))/(4A(l-1))), where o(1) -> 0 as either l or d_K grows. If d_K <= C^l for constant C along a sequence of fields, N is bounded by a constant; if log d_K/l -> inf, N << d_K^((1+o(1))/(4A)). [note: the latter exponent lacks l-1 present in the theorem.]

**Theorem 2.** Let κ be the residue of ζ_K at s=1 and d = log(d_K^(1/l)). Then

κ << (((1/4+B) exp(γ+sqrt(2/l)) log d_K)/l)^(l-1),

B = 2 loglog d/log d + O(1/log d). If d_K grows faster than exponential in l (no C>0 with d_K << C^l), B=o(1). [note: d and constants differ from parts of the proof on pp. 11-13; retained separately.]

[p. 5] **Theorem 3.** Let K have degree l and discriminant d_K. Let f(n) be real multiplicative, with 0<=f(p)<=l on primes, and sum_n f(n)/n^s = ζ(s) sum_n g(n)/n^s for Re s>1, for multiplicative g with sum_(n<=x) g(n)=o(x) for all x>d_K^(1/2+o(1)). Then there exists p<d_K^((1+O(l^(-1/2+ε)))/(2(l-1))) with f(p)!=l. Essentially best possible for large l: there is a real multiplicative function satisfying all these properties with f(p)=l for all p<d_K^(1/(2(l-1)(1+O(l^(-1/2+ε))))).

[p. 6] **Theorem 4.** With notation as in Theorem 1, for cubic K, N << d_K^(1/6.64).

**Theorem 5.** Let K be biquadratic with moduli q_1,q_2. Then N << (q_1 q_2)^(0.146/2). Furthermore if q_1 ≍ q_2, N << (q_1 q_2)^(0.141/2).

## Notation

[p. 2] K: number field; l: degree; d_K: discriminant (used positively in logarithms); N: least rational prime not splitting completely; ζ_K, ζ: Dedekind and Riemann zeta functions. For Re s>1,

(1.2.a) ζ_K(s) = prod_(prime ideals 𝔭) (1-N(𝔭)^(-s))^(-1), where N(𝔭) is the ideal norm.

ζ_K has a simple pole at s=1. If all rational primes split, ζ_K=ζ^l, which has a pole of order l: contradiction for l>1.

[p. 3] κ: residue at s=1; r_1 real and 2r_2 complex embeddings, l=r_1+2r_2; h class number, R regulator (also used for a radius), ω number of roots of unity; γ=0.577... Euler's constant. Class number formula:

(1.3.a) κ = 2^r_1 (2π)^r_2 hR/(ω sqrt(d_K)).

[p. 6] O(g) and <<g mean |f|<=C|g|, with C absolute (independent of K) unless otherwise stated; C may depend on arbitrary ε>0 in O_ε or <<_ε. o(1) ->0 as d_K->inf or l->inf, except §3, where d_K->inf and l/log d_K->0 and uniformity in l is not sought. ≍ denotes comparability. Λ: rational von Mangoldt function.

[p. 13] §3: ζ_K(s)=sum_n a(n)/n^s; f denotes the coefficients of ζ_K/ζ, hence f(p)=a(p)-1; k=l-1. y>=2 is a cutoff up to which f(p)=k; d_k(n) counts ordered products of k positive integers. For §3, σ(u)=sum_(n<=y^u) f(n)/(y^u log^(k-1)y); P(u)=sum_(p<=y^u) f(p) log p/y^u. σ also denotes the convolution solution (11), with o(1) suppressed. The functions f,g,σ,P,A,B,E and γ are locally redefined in several sections; definitions below follow the source.

## Proofs

### 1. Introduction

[p. 1] §1.1. Cancellation of a quadratic character χ modulo prime p at x=x(p) means sum_(n<=x) χ(n)=o(x).
- Pólya–Vinogradov: cancellation at p^(1/2+o(1)); Vinogradov [21]: then N << p^(1/(2sqrt(e))+o(1)).
- Burgess [2]: cancellation at p^(1/4+o(1)); hence
(1) N << p^(1/(4sqrt(e))+o(1)).
- Vinogradov conjecture: for any ε>0, N <<_ε p^ε.
- RH for L(s,χ) implies
(2) N << log^2 p.
- [p. 2] Probabilistic suspected bound N << log p loglog p.

[p. 2] §1.2. Murty [15], assuming GRH for ζ_K: N << (log d_K/(l-1))^2. Unconditional main-term form:
(3) N << d_K^(1/(2(l-1))).
Vaaler–Voloch [20]:
(4) N <= 26 l^2 d_K^(1/(2(l-1))),
provided d_K >= (1/8) exp(2(l-1) max(105,25 log^2 l)); improvement over [12].

[p. 3] §1.3. Louboutin [13]:
(5) κ <= (e log d_K/(2(l-1)))^(l-1).
Theorem 2 aims at κ <= ((1+o(1)) e^γ log d_K/(4l))^(l-1) when l/log d_K=o(1).

### 2. Working with the Dedekind zeta function

[p. 6] Write s=σ+it, zeros ρ=β+iγ. Set
(2.a) F(s)=Re sum_ρ 1/(s-ρ)=sum_ρ (σ-β)/((σ-β)^2+(t-γ)^2), s!=ρ.
(2.b) ξ_K(s)=s(s-1)(d_K/(4^r_2 π^l))^(s/2) Γ(s/2)^r_1 Γ(s)^r_2 ζ_K(s), entire of order 1, = exp(A+Bs) prod_ρ (1-s/ρ) exp(s/ρ).
- Logarithmic differentiation; Re B=-Re sum_ρ 1/ρ (argument as for ζ in [3], p.82, (11)):
(6) F(s)=Re( (1/2) log(d_K/(2^(2r_2) π^l)) + ζ'_K(s)/ζ_K(s) + G(s) + 1/s + 1/(s-1)).
[p. 7] G(s)=Re((r_1/2) Γ'(s/2)/Γ(s/2)+r_2 Γ'(s)/Γ(s)).
(2.c) -ζ'_K(s)/ζ_K(s)=sum_(n>=1) Λ_K(n)/n^s; Λ_K(n)=0 unless n is a prime power, 0<=Λ_K(p^r)<=l log p.
(7) sum_(n>=1) Λ_K(n)/n^σ=(1/2) log(d_K/(2^(2r_2) π^l))+1/(σ-1)-F(σ)+G(σ)+1/σ.
- F(σ)>0 and ζ'_K(σ)/ζ_K(σ)<0 for σ>1 (Stark [17]); G(σ)<0 near 1. For 1<σ<5/4:
(8) sum_(n>=1) Λ_K(n)/n^σ <= (1/2) log(d_K/(2^(2r_2) π^n))+1/(σ-1)+1.
[note: (8) prints π^n instead of π^l in (7).]

[p. 7] **Lemma 1.** Suppose for some c>0
(9) sum_(n>=1) Λ_K(n)/n^σ <= c log d_K+1/(σ-1)
for all 1+1/log d_K<=σ<=1+10 sqrt(l)/log d_K. Let a(λ)=(1-l exp(-λ)/(l-1))/λ and A=sup_(λ>=0) a(λ). Then N << d_K^(c(1+o(1))/(A(l-1))).

Proof.
- All p<=x (x>2) split => Λ_K(n)=lΛ(n) for n<=x.
- [p. 8] PNT over Q: sum_(n<=x) Λ_K(n)/n^σ = l sum_(n<=x) Λ(n)/n^σ = l(int_1^x t^(-σ) dt+O(1)) = l/(σ-1)-lx^(1-σ)/(σ-1)+O(l).
- (9) => (l-1)/(σ-1)-lx^(1-σ)/(σ-1)<=c log d_K+O(l).
- σ=1+λ/log x => (l-1)(log x+O(1))(1-l exp(-λ)/(l-1))/λ<=c log d_K+O(l).
- Assume O(1)=o(log x) (else obvious); log x <= (c+o(1)) log d_K/(a(λ)(l-1))+O(1).
- a has global maximum A at λ>0; choose it. With c=1/2 from (8), N << d_K^((1+O(1/sqrt(l)))/(2(l-1))) as in (3).

[p. 8] **Lemma 2.** Assume (9) as in Lemma 1 for some σ=1+α/log d_K. If some T satisfies l sum_(n<=T) Λ(n)/n^σ >= c log d_K+1/(σ-1), then
log κ <= cα+l sum_(n<=T) Λ(n)/(n^σ log n)+log(σ-1).

Proof.
- Want
(10) log ζ_K(σ)<=l sum_(n<=T) Λ(n)/(n^σ log n).
- S(t)=sum_(n<=t) Λ_K(n)/n^σ; S̃(t)=min(l sum_(n<=t) Λ(n)/n^σ,c log d_K+1/(σ-1)). S<=S̃, constant S̃(t)=c log d_K+1/(σ-1) for t>=T.
- [p. 9] log ζ_K(σ)=sum_(n>=1) Λ_K(n)/(n^σ log n).
- Partial summation: log ζ_K(σ)=int_1^inf S(t)/(t log^2 t) dt <= int_1^inf S̃(t)/(t log^2 t) dt = int_1^T S̃(t)/(t log^2 t) dt+S̃(T)/log T = l sum_(n<=T) Λ(n)/(n^σ log n).
[note: final equality is printed; the cap may be reached before T or truncate the final jump.]
- Integrate (9): log κ-log((σ-1)ζ_K(σ))<=c(σ-1)log d_K=cα.
[note: (9) is stated away from 1, but this integration uses the limit at 1.]
- (8), c=1/2, gives roughly κ << ((1+o(1)) e^γ log d_K/(2(l-1)))^(l-1) when l/log d_K small.

[p. 9] **Lemma 3.** Let σ_0>1+1/log d_K, 1/4<R<1/2, C_1 right semicircle of radius R about σ_0, D=log(log d_K/l) (the paper uses calligraphic D). Then
(1/(πR)) int_(C_1) |log((s-1)ζ_K(s))| ds <= lD+O(l).

Proof.
- For Re s=σ>1+1/log d_K, |log ζ_K(s)|<=|log ζ_K(σ)|<=log ζ_K(1+1/log d_K) by positive Dirichlet coefficients.
- [p. 10] (8),(10): log ζ_K(σ)<=l sum_(n<=T) Λ(n)/(n^σ log n) provided l sum_(n<=T) Λ(n)/n^σ>= (log d_K)/2+1/(σ-1)+1.
- For σ=1+1/log d_K, l sum_(n<=T) Λ(n)/n^σ >= l exp(-log T/log d_K) sum_(n<=T) Λ(n)/n >= l exp(-log T/log d_K) log T+O(l).
- Thus some absolute C has l sum_(n<=T) Λ(n)/n^σ >= (log d_K)/2+1/(σ-1) for T=d_K^(C/l).
- log ζ_K(σ)<=l loglog T+O(l)=l log(C log d_K/l)+O(l)=lD+O(l), uniform in d_K,l. Semicircle bound follows.

[p. 10] **Lemma 4.** For any 1+1/log d_K<σ_0<=1+10 sqrt(l)/log d_K and D=log(log d_K/l),
-ζ'_K(σ_0)/ζ_K(σ_0) <= (1/4+o(1)) log d_K+1/(σ_0-1)+2lD+O(l),
uniformly in σ_0.

Proof.
- f(s)=(s-1)ζ_K(s), analytic; C_R circle centered at σ_0, no zeros of f on it. [9], Lemma 3.2 (Jensen-type formula):
(2.d) -Re(f'(σ_0)/f(σ_0)) = sum'_ρ (1/(σ_0-ρ)-(σ_0-ρ)/R^2) -(1/(πR)) int_0^(2π) cos θ log|f(σ_0+R exp(iθ))| dθ,
where sum' runs over zeros within C_R.
[note: this display has +sum', while the later estimate has -Re sum'.]
- Split integral into 0<=θ<=π/2 or 3π/2<=θ<=2π, and π/2<=θ<=3π/2. First contribution bounded by lD+O(l) (Lemma 3).
- [p. 11] Second: convexity ζ_K(σ+it)<<d_K^((1-σ)/2) exp(lD+Cl), C>0. Since cos θ<=0:
cos θ log|f(σ_0+R exp(iθ))| >= cos θ (1-σ_0-R cos θ) log d_K(1+o(1))/2+cos θ(lD+Cl) >= -R cos^2 θ log d_K(1+o(1))/2+cos θ(lD+Cl).
- Uses 1-σ_0=o(1). Assume 2/π<R<1, so second term contributes <=lD+Cl. [note: radius range differs from Lemma 3's 1/4<R<1/2.]
- First term contribution <= ((log d_K+o(1))/(2πR))(int_(π/2)^(3π/2) R cos^2 θ dθ+o(1))=(1/4+o(1))log d_K.
- Hence -ζ'_K(σ_0)/ζ_K(σ_0) <= 1/(σ_0-1)-Re sum'_ρ (1/(σ_0-ρ)-(σ_0-ρ)/R^2)+(1+o(1))log d_K/4+2lD+O(l) <= 1/(σ_0-1)+(1+o(1))log d_K/4+2lD+O(l), since Re(1/(σ_0-ρ)-(σ_0-ρ)/R^2)=(σ_0-β)(1/|σ_0-ρ|^2-1/R^2)>=0.

[p. 11] **Theorem 1, proof (§2.1).**
- Lemmas 1,4 with c=1/4+o(1)+(2lD+O(l))/log d_K.
- Set d=d_K^(1/l); (2lD+O(l))/log d_K=2 loglog d/log d+O(1/log d).
- d_K^((2 loglog d+O(1))/((l-1)log d)) << (log d)^2. [note: exponent in this display omits A and an l-factor relative to direct substitution in Lemma 1.]
- [p. 12] (1-l exp(-λ)/(l-1))/λ=(1-exp(-λ))/λ-exp(-λ)/((l-1)λ) >= 1-λ/2-1/((l-1)λ)=1-sqrt(2/(l-1)) at λ=sqrt(2/(l-1)); hence claimed lower bound for A.

[p. 12] **Theorem 2, proof (§2.2).**
- Here d=log(d_K^(1/l)). With σ=1+α/log d_K, c=1/4+2 loglog d/log d+O(1/log d)+o(1), choose T with l sum_(n<=T) Λ(n)/n^σ>=c log d_K+1/(σ-1). [note: d differs from §2.1.]
- Lemma 2 and log of [16], (3.27): log κ<=cα+l sum_(n<=T) Λ(n)/(n^σ log n)+log(σ-1) <= cα+log(σ-1)+l(loglog T+γ+2/log^2 T).
- α=4 sqrt(l). Minimize admissible T. Write S(x)=sum_(n<=x) Λ(n)/n=log x-C+E(x); -1/log x<E(x)<1/log x by [16].
- sum_(n<=T) Λ(n)/n^σ = int_(2^-)^T x^(-(σ-1)) dS(x) = int_(2^-)^T x^(-σ) dx+E(T)/T^(σ-1) = (2^(σ-1)-T^(σ-1))/(σ-1)+E(T)/T^(σ-1) = log T+E(T)/T^(σ-1)+O((σ-1)T^(σ-1)).
[note: powers in evaluated integral printed positive; the displayed Stieltjes integration omits other terms.]
- T<<d_K^(1/l) => (σ-1)T^(σ-1)=o(1). Thus log T=(log d_K/l)(c+1/α)+R(T).
- [p. 13] |R(T)|<1/log T. If log T>=log d_K/(4l), absorb R(T) into O(l/log d_K) in c, giving log T=(log d_K/l)(c+1/α); else log T<=log d_K/(4l)<=(log d_K/l)(c+1/α).
- Either way κ <= exp(sqrt(l)) (4 sqrt(l)/log d_K)(e^γ log T)^l <= (4 e^γ c/sqrt(l))(c exp(γ+2/sqrt(l)) log d_K/l)^(l-1), using c+1/α<=c exp(1/(cα)).
- Set B=2 loglog d/log d+O(l/log d); κ << (((1/4+B) exp(γ+2/sqrt(l)) log d_K)/l)^(l-1).
- d_K grows at least exponentially in l, so B always bounded; focus d growing, B=o(1).
[note: final B error O(l/log d) and exponent correction 2/sqrt(l) differ from O(1/log d) and sqrt(2/l) in Theorem 2; no correction made.]

### 3. On multiplicative functions

[p. 13] §3.1. For Re s>1,
(3.a) D(s)=ζ_K(s)/ζ(s)=ζ_K(s) prod_p (1-p^(-s))=sum_n f(n)/n^s.
f(p)=a(p)-1; cancellation at d_K^(1/2+o(1)) from Perron's formula and the standard zero-free region for ζ. Problem: maximal y with f(p)=l-1 for all p<=y given this cancellation.

[p. 14] -1<=f(p)<=k=l-1, f(p)=k for p<=y (y>=2), so for y-smooth n, f(n)=d_k(n). Define σ,P as in Notation. [note: the claim about all smooth n uses the local Euler factors, not just the values at primes; the d_k mean-value normalization below lacks a factor 1/(k-1)!.]
(11) u σ̃(u)=(σ̃*P)(u)=int_0^u σ̃(u-t)P(t) dt, for u>1 with σ̃(u)=u^(k-1) for u<=1.
- σ̃(u)=σ(u)+o(1): adapt [6], §4, Proposition 4.1. Define multiplicative g(p^k)=f(p^k)-f(p^(k-1)) on prime powers (the exponent here is a local index). |g| meets [10], Theorem 2:
sum_(n<=x) |g(n)| <= (kx/log x) sum_(n<=x) |g(n)|/n (1+O(1/log x)).
- Replace subsequent O(A) by O(kA) in [6]. The source refers to [6] for the unchanged steps.
(12) I_j(u) = $\int_{\substack{t_1+\cdots+t_j\le u\cr t_i\ge1}} ((u-\sum_{i=1}^j t_i)/u)^{k-1}\prod_{i=1}^j ((k-P(t_i))/t_i)\thinspace dt_1\cdots dt_j$.
(13) σ̃(u)=u^(k-1) sum_(j>=0) ((-1)^j/j!) I_j(u).
I_0=1; finite sum since I_j(u)=0 for u<=j.
- σ̃(u)<=u^(k-1)+o(1) since f(n)<=d_k(n). [p. 15] For p>=y, sum_(n<=y^u,p|n,p>=y) 1 = (sum_(n<=y^u,p|n,p^2 does not divide n,p>=y) 1)(1+O(1/y)).
- sum_(n<=y^u) f(n) >= y^u log^(k-1)(y^u)(1+o(1))-sum_(y<=p<=y^u) sum_(n<=y^u,p|n)(d_k(n)-f(n))
>= y^u log^(k-1)(y^u)(1+o(1))-sum_(y<=p<=y^u) sum_(m<=y^u/p) d_k(m)(k-f(p))
>= y^u log^(k-1)(y^u)(1+o(1))-sum_(y<=p<=y^u) (k-f(p))(y^u/p)(log(y^u/p))^(k-1).
- Partial summation gives σ(u)>=u^(k-1)(1-I(1)+o(1)) [note: I(1) printed, presumably refers to first integral in (12)]. One can obtain (13) this way; instead use uniqueness of solution to (11) by [6], Theorem 3.3.
- Set J_j(u)=u^(k-1)I_j(u). Need (13) to satisfy (11), by [6], Lemma 3.2 and
(14) (k*J_j)(u)=uJ_j(u)-j((k-P)*J_(j-1))(u).
- Summing (14) with weights (-1)^j/j!:
u sum_(j>=1) (-1)^j J_j(u)/j!+u^k=u^k+k*sum_(j>=1) (-1)^j J_j(u)/j!-sum_(j>=0) (-1)^j ((k-P)*J_(j-1))(u)/j!.
Use u^k=k*J_0 to recover (13) via (11). [note: the final displayed sum starts at j=0 with J_(-1), undefined; sign/index retained as printed.]

[p. 15] **Lemma 5.** For J_j(u) as above, (k*J_j)(u)=u I_j(u)-j((k-P)*J_(j-1))(u). [note: the statement has uI_j, whereas (14) and proof have uJ_j.]

Proof.
- [p. 16] S=sum_(i=1..j)t_i. Integrate in t first:

$$
(k\ast J_j)(u)=\int_0^u k\int_{S\le t,\ t_i\ge1}(t-S)^{k-1}\prod_{i=1}^j ((k-P(t_i))/t_i)\thinspace dt_1\cdots dt_j\thinspace dt=\int_{S\le u,\ t_i\ge1}\prod_{i=1}^j ((k-P(t_i))/t_i)\int_S^u k(t-S)^{k-1}\thinspace dt\thinspace dt_1\cdots dt_j.
$$

- Inner integral (u-S)^k=(u-S)^(k-1)(u-S). Separate u and S; by symmetry each t_i contributes equally:

$$
(k\ast J_j)(u)=uJ_j(u)-j\int_{S\le u,\ t_i\ge1} t_j (u-S)^{k-1}\prod_{i=1}^j ((k-P(t_i))/t_i)\thinspace dt_1\cdots dt_j.
$$

- Cancel t_j and integrate first in t_1,...,t_(j-1) to obtain uJ_j(u)-j((k-P)*J_(j-1))(u). Henceforth write σ for σ̃, suppress o(1).

[p. 16] **Proposition 1.** Suppose f,f^♯ multiplicative. Define P(u)=sum_(p<=y^u) f(p)log p/y^u and P^♯(u)=sum_(p<=y^u) f^♯(p)log p/y^u, and σ,σ^♯ solutions of (11) for P,P^♯. If P=P^♯ for u<=1 and P<=P^♯ always, then for u<=u_0, the first zero of σ, 0<=σ(u)<=σ^♯(u).

Proof.
- Suffices P^♯(t)=P(t)+δ 1_(a,a+ε)(t) for all δ>0,a>1 and arbitrarily small ε, by L^2 density of linear combinations of such increments (also [6], Lemma 3.4).
- S(t)=(k-P(t))/t, Q(t)=δ 1_(a,a+ε)(t)/t. Assume u>1+a (else σ=σ^♯ as printed); fix 1+a<u<u_0, N least integer >=u. [note: (12) allows a contribution from I_1 once u>a.]
- [p. 17] (13):
$\sigma^\sharp(u)-\sigma(u)=u^{k-1}\sum_{j=0}^N (-1)^j(I_j^\sharp-I_j)/j!$
$=\sum_{j=1}^N\frac{(-1)^j}{j!}\int_{\sum t_i\le u,\ t_i\ge1}(u-\sum t_i)^{k-1}(\prod_{i=1}^j(S(t_i)-Q(t_i))-\prod_{i=1}^j S(t_i))\thinspace dt_1\cdots dt_j$
$=\sum_{j=1}^N (-1)^{j-1}(\mathcal T_j+O(\epsilon^2))/(j-1)!$,
where $\mathcal T_j=\int_{\sum t_i\le u,\ t_i\ge1}Q(t_1)(u-\sum t_i)^{k-1}\prod_{i=2}^j S(t_i)\thinspace dt_1\cdots dt_j$. Terms with >=2 factors Q are O(ε^2); terms with exactly one Q coincide by symmetry.
- Replace t_1 by a (a<=t_1<=a+ε) in remaining integral:
$\mathcal T_j=\int_a^{a+\epsilon}Q(t_1)\thinspace dt_1\left(\int_{\sum_{i=2}^jt_i\le u-a,\ t_i\ge1}(u-a-\sum_{i=2}^jt_i)^{k-1}\prod_{i=2}^jS(t_i)\thinspace dt_2\cdots dt_j+O(\epsilon)\right)$
$=\int_a^{a+\epsilon}Q(t_1)\thinspace dt_1\thinspace(u^{k-1}I_{j-1}(u-a)+O(\epsilon)).$
- σ^♯(u)-σ(u)=int_a^(a+ε) Q(t_1) dt_1 (u^(k-1) σ(u-a)/(u-a)^(k-1)+O(ε))>0 for ε sufficiently small since int Q>0 and σ(u-a)>0.
[note: the penultimate equality uses u^(k-1) rather than (u-a)^(k-1) as suggested by (12); same factor carried into the last line.]

[p. 18] **Remark 3.** In all uses f^♯(p)>=f(p). Alternative sketch: define g by f^♯=f*g, i.e. f^♯(n)=sum_(d|n) f(d)g(n/d). Then f^♯(p)=f(p)+g(p) => g(p)>=0. sum_(n<=x) f^♯(n)=sum_(n<=x) sum_(d|n)f(d)g(n/d)=sum_(d<=x)f(d) sum_(n<=x/d)g(n). Argue prime-power g contribution benign to obtain upper bound for sum_(n<=x)f(n).

[p. 18] §3.2. Generalization of Vinogradov's method. Proposition 1 reduces to P(u)=k for u<=1 and -1 otherwise. Differentiate (11):
(15) u σ'(u)+(1-k)σ(u)+(k+1)σ(u-1)=0.

**Lemma 6.** If u_0 is a zero of σ, u_0>>k/log k.

Proof.
- Assume u_0 first. τ(u)=σ(u)u^(1-k) => by (15), τ'(u)=-(k+1)(1-1/u)^k τ(u-1). [note: differentiating (15) with the stated substitution yields a different power of 1-1/u; kept as printed.]
- τ positive and decreasing on [0,u_0), so -τ'(u)<=(k+1)(1-1/u)^k << (k+1) exp(-k/u).
- Mean value theorem: 1 << (u_0-1)(k+1) exp(-k/u) for some u in [1,u_0); thus bound.

[p. 18] §3.3. Saddlepoint method. σ̂(s)=int_0^inf σ(t) exp(-st) dt, entire by Lemma 7. Laplace inversion:
(16) σ(u)=(1/(2π)) int_(-inf)^inf σ̂(s) exp(us) dt, s=x+it, fixed x.

**Lemma 7.** σ̂(s)=(k-1)! s exp((k+1)(I(-s)+γ)) = ((k-1)!/s^k) exp(-(k+1)J(s)),
I(s)=int_0^s (exp(t)-1)/t dt, J(s)=int_0^inf exp(-(s+t))/(s+t) dt; γ Euler constant. [p. 19] J holomorphic extension only to C ∖ (-inf,0]; first expression extends σ̂ to all C.

Proof.
- t=v/s: sσ̂(s)=int_0^inf exp(-v) σ(v/s) dv.
- Differentiate: (d/ds)(sσ̂(s))=(1/s) int_0^inf exp(-v)(-(v/s)σ'(v/s)) dv=(1/s) int_0^inf exp(-v)((k+1)σ(v/s-1)-(k-1)σ(v/s)) dv=((k+1)exp(-s)-(k-1))σ̂(s), by (15).
- Solve: sσ̂(s)=C exp(-(k+1)J(s))/s^(k-1). Since J(s)->0 as s->inf, s^k σ̂(s)->C.
- Initial σ(t)=t^(k-1) for t<=1 and rapid decay exp(-v): lim_(s->inf) s^k σ̂(s)=lim_(s->inf) s^(k-1) int_0^inf exp(-v)(v/s)^(k-1) dv=int_0^inf exp(-v)v^(k-1) dv=(k-1)!.
- By [19], §5.4 Lemma 7.1, -J(s)=I(-s)+γ+log s on C ∖ (-inf,0]. Gives first form.

[p. 19] Lambert W defined x=W(x) exp(W(x)); two real branches for x>=-1/e (as stated), W_0(0)=0,W_(-1)(0)=-inf. [note: W_(-1) real only on [-1/e,0), with limit -inf at 0.]

[p. 20] **Lemma 8.** Φ(s)=σ̂(s) exp(us), ξ(u)=-W(-(k+1) exp(-k/u)/u)-k/u, W a Lambert branch. Then Φ'(ξ)=0. If |u-k|>=2 sqrt(k), choose ξ(u) real; specifically
(17) ξ(u)=-W_0(-(k+1) exp(-k/u)/u)-k/u for u<=k-2 sqrt(k); ξ(u)=-W_(-1)(-(k+1) exp(-k/u)/u)-k/u for u>k+2 sqrt(k).
For |u-k|>>k^(1/2+ε), ξ(u)>>k^(-1/2+ε); ξ(u)<0 if u<k-2 sqrt(k), ξ(u)>0 if u>k+2 sqrt(k). [note: statement Φ'(ξ)=0 conflicts with s=-ξ in proof and later inversion; size bound interpreted there for |ξ|.]

Proof.
- (d/ds)(s exp((k+1)I(-s)+us))=exp((k+1)I(-s)+us)(1+s(u-(k+1)I'(-s))).
- Zero at s=-ξ if (k+1) exp(ξ)=k+uξ; solve:
(18) ξ(u)=-W(-(k+1) exp(-k/u)/u)-k/u.
- -(k+1) exp(-k/u)/u>=-1/e iff k+1<=u exp((k-u)/u). RHS global minimum at u=k, decreasing on [0,k), increasing on [k,inf); suffice |u-k|=2 sqrt(k).
- u exp((k-u)/u)=k+(k-u)^2/(2u)+(k-u)^3/(3!u^2)+... >= k+(1/2-1/3!)(k-u)^2/u >= k+4/3>k+1.
[note: last lower bound as printed, without qualification for the positive E case.]
- u=k+E, |E|>2 sqrt(k). E<0: -W_0(x)<=1 (x<=0) => ξ<=1-k/(k+E)=E/(k+E)<0. E>0: -W_(-1)(x)>=1 (x<=0) => ξ>=E/(k+E)>0.
- [p. 21] |E/(k+E)|>>1/k^(1/2-ε) for |E|>>k^(1/2+ε); ξ has sign of E.

[p. 21] **Remark 4.** k/u approximately satisfies the defining equation of W(-(k+1) exp(-k/u)/u), so use the other branch. Near u=k the branches meet at -1/e and ξ changes sign.

[p. 21] **Lemma 9.** ξ as in Lemma 8; s=-ξ+iτ, τ real, 1<u<=10k, |k-u|>>k^(1/2+ε). For |τ|>=k+u|ξ|,
(19) σ̂(s)=((k-1)!/s^(k-1))(1+O((uξ+k)/|s|)).
Moreover some c>0 gives for |τ|<=π,
(20) σ̂(s) << (k-1)! s exp((k+1)(γ+I(ξ))) exp(-c(k+1)τ^2/(|ξ|+1)),
and for |τ|>π,
(21) σ̂(s) << (k-1)! s exp((k+1)(γ+I(ξ))) exp(-c(k+1)/(|ξ|+1)).
[note: (19) and its proof use s^(k-1) rather than s^k of Lemma 7.]

Proof.
- (19) from σ̂(s)=((k-1)!/s^(k-1))exp(-(k+1)J(s)) and J(s)<<|exp(ξ)/s|=|(uξ+k)/((k+1)s)|.
- H(τ)=I(ξ)-I(-s)=int_0^1 exp(hξ)(1-exp(-iτh))/h dh; Re H(τ)=int_0^1 exp(hξ)(1-cos(τh))/h dh.
- For (20), |τ|<=π => 1-cos(hτ)>=2τ^2 h^2/π^2. By [19], Lemma 8.2, Re H(τ)>=(τ^2/(2π^2)) |int_0^1 exp(hξ) dh| >> τ^2/(|ξ|+1); use Lemma 7.
- For (21), Re H(τ)>>1/(|ξ|+1): [p. 22] take open E⊂[0,1] of small measure outside which 1-cos(τh)>>1, with int_E exp(hξ) dh bounded by int_([0,1]\E) exp(hξ) dh. Possible since ξ<=C absolutely for range of u: u<k uses -W_0(x)<=1 for x<=0, u>k uses argument of W_(-1) bounded away from 0 for u<=10k.
[note: lower bound in (20)'s proof is quoted as printed, without rederivation.]

[p. 22] Set δ=sqrt(log^3(k+1)/(c(k+1))), c as in Lemma 9;
K(u)=(1/(2π)) int_(-δ)^δ σ̂(s) exp(us) dτ,
H(u)=(1/(2π)) int_(R ∖ [-δ,δ]) σ̂(s) exp(us) dτ, s=-ξ+iτ.
σ(u)=K(u)+H(u).

**Lemma 10.** Assume k>=3, u>>k/log k, |k-u|>>k^(1/2+ε). Then
H(u) << (k-1)! exp((k-1)(γ+I(ξ)))/(k+1)^(log^2 k).

Proof.
- (18) => ξ<<log k for u>>k/log k. Three ranges:
- δ<|τ|<=π: by (20), integral << (k-1)! exp((k-1)(γ+I(ξ))) int_δ^inf exp(-c(k+1)τ^2/log k) dτ <<
((k-1)! exp((k-1)(γ+I(ξ)))/(sqrt(k+1))^(1-ε)) int_(log^(3/2)(k+1))^inf exp(-τ^2) dτ
<< (k-1)! exp((k-1)(γ+I(ξ)))/(k+1)^(log^2 k).
- π<|τ|<=k+u|ξ|: (21) gives << (k-1)! exp((k-1)(γ+I(ξ))) exp(-k^(1-ε)), using u<<k.
- |τ|>=k+u|ξ|: (19) gives << (k-1)!/k^(k-1).
[note: this proof invokes u<<k, not in the lemma's stated range; estimates quote source without inserting missing exp(-uξ) factors.]

[p. 22] **Lemma 11.** Suppose k>=3 and k/log k<<u<=10k, with |k-u|>>k^(1/2+ε). Then
K(u)=-(k-1)! ξ exp((k+1)(γ+I(ξ))-uξ)/sqrt(2π(k+1)I''(ξ)) (1+O(1/(k+1)^ε)).

Proof.
- [p. 23] I'(ξ)=(exp(ξ)-1)/ξ=u/(k+1)-1/((k+1)ξ).
- I(-s)=I(ξ)-iτ u/(k+1)+iτ/((k+1)ξ)-τ^2 I''(ξ)/2+O(τ^3).
- Since 1/k^(1/2-ε)<<ξ<<log k in stated range, for |τ|<=δ,
exp((k+1)I(-s)+us)=exp((k+1)I(ξ)-uξ-(k+1)τ^2 I''(ξ)/2)(1+O(1/k^ε)).
- K(u)=(k-1)! exp((k+1)(γ+I(ξ))-uξ) int_(-δ)^δ exp(-(k+1)τ^2 I''(ξ)/2)(-ξ+iτ) dτ (1+O(1/k^ε))
=-(k-1)! ξ exp((k+1)(γ+I(ξ))-uξ) int_(-δ)^δ exp(-(k+1)τ^2 I''(ξ)/2) dτ (1+O(1/k^ε)), by symmetry.
[note: intermediate displays omit the factor 1/(2π) from K's definition; result retains it.]
- I''(ξ)=(ξ exp(ξ)-exp(ξ)+1)/ξ^2; 1/log^2 k<<I''(ξ)<<1.
- int_(-δ)^δ exp(-(k+1)τ^2 I''(ξ)/2) dτ = int_(-inf)^inf exp(-(k+1)τ^2 I''(ξ)/2) dτ + O(1/(sqrt(I''(ξ))(k+1)^(3/2))) = sqrt(2π/((k+1)I''(ξ)))(1+O(1/(k+1)^(1/2))).

[p. 23] **Proposition 2.** Say k>=3, k/log k<<u<=10k, |u-k|>>k^(1/2+ε). Then
σ(u)=-(k-1)! ξ exp((k+1)(γ+I(ξ))-uξ)/sqrt(2π(k+1)I''(ξ)) (1+O(1/(k+1)^ε)).
Moreover the first zero of σ is k+O(k^(1/2+ε)).

Proof.
- σ=K+H => Lemmas 10,11, with I''(ξ)>>1/log^2 k.
- Lemma 8: σ changes sign when ξ does; Lemma 6: first zero >>k/log k. Hence first zero in k+O(k^(1/2+ε)).

[p. 24] **Theorem 3, proof.** Immediate from Proposition 2 (as stated in paper): extremal P=k for u<=1 and -1 after, with first zero k+O(k^(1/2+ε)); Proposition 1 compares all admissible P to it. Relate cancellation at d_K^(1/2+o(1)) to y^u and k=l-1.
[note: source gives no separate construction ensuring the sharpness example cancels for every x past the cutoff; it only says the theorem follows immediately.]

### 4. Cubic and Biquadratic Fields

[p. 24] §4.1. Extremal behavior. χ quadratic modulo q, χ(p)=1 for p<=y whenever p does not divide q. Set ν(x)=sum_(p<=x) log p, P(u)=sum_(p<=y^u) χ(p)log p/ν(y^u), σ(u)=sum_(n<=y^u) χ(n)/y^u. Put
(4.a) I_j(u) = $\int_{\substack{t_1+\cdots+t_j\le u\cr t_i\ge1\ (1\le i\le j)}}\prod_{i=1}^j ((1-P(t_i))/t_i)\thinspace dt_1\cdots dt_j$.
σ(u)=sum_(j>=0) (-1)^j I_j(u)/j!, I_0=1, finite sum. For any m>=0,
(4.b) sum_(j=0..2m-1) (-1)^j I_j(u)/j! <= σ(u) <= sum_(j=0..2m) (-1)^j I_j(u)/j!,
by [6]. Let A>0 satisfy y^A=q^(1/4), so σ(u)=o(1) for u>A. Extremal A=sqrt(e) as in (1); earlier analysis by Heath-Brown in [4] and [8].

[p. 24] **Lemma 12.** Suppose sqrt(e)<=A<=2; E=2 log A-1 (deviation from extremality, E=0 when A=sqrt(e)). Then:
1. [p. 25] For any interval (a,b)⊂(1,A),
int_a^b (1-P(t))/t dt >= 2 log(b/a)-E+o(1).
2. For all t∈[2,3] except a set of measure 0,
(1-P(t))/t = (1/2) int_1^(t-1) ((1-P(u))/u)((1-P(t-u))/(t-u)) du.
For all t∈[2,4] except a set of measure 0, the same RHS is an upper bound.
3. For all t∈[2,1+A] except a set of measure 0,
(4/t) log(t-1)-2E <= (1-P(t))/t <= (4/t) log(t-1).
4. For all t∈[1+A,3] except a set of measure 0,
(1-P(t))/t >= (4/t) log(A/(t-A))-2E+o(1);
for t∈[3,4],
(1-P(t))/t >= (4/t) log(A/(t-A))-2E-(2/3)(t-3)^2+o(1).
For all t∈[1+A,2A] except a set of measure 0,
(1-P(t))/t <= (4/t) log(A/(t-A))+o(1).

Proof.
- σ(u)=o(1) for u>A => int_1^A (1-P(t))/t dt=1+o(1); 1-P<=2 => (1) of lemma.
- At points of continuity of P, (1-P(t))/t=lim_(ε->0) (I_1(t+ε)-I_1(t))/ε. For t∈[2,3], I_1(t+ε)-I_1(t)=(I_2(t+ε)-I_2(t))/2. For t∈[2,4], same difference=(I_2(t+ε)-I_2(t))/2-(I_3(t+ε)-I_3(t))/6 <= (I_2(t+ε)-I_2(t))/2.
- [p. 26] Limit of (I_2(t+ε)-I_2(t))/(2ε) is limit of $(1/(2\epsilon))\int_{t\le t_1+t_2\le t+\epsilon,\ t_1,t_2\ge1} ((1-P(t_1))/t_1)((1-P(t_2))/t_2)\thinspace dt_1dt_2$ = (1/2) int_1^(t-1) ((1-P(t_1))/t_1)((1-P(t-t_1))/(t-t_1)) dt_1 a.e.; proves (2).
- Upper bound in (3): convolution <=2 int_1^(t-1) 1/(u(t-u)) du=(4/t) log(t-1).
- Lower bound in (3): set f(t)=(1-P(t))/t, m(t)=2/t>=f(t). For t∈[2,1+A],
int_1^(t-1) f(u)f(t-u) du = int_1^(t-1) (f(u)-m(u))f(t-u) du + int_1^(t-1) m(u)(f(t-u)-m(t-u)) du + int_1^(t-1) m(u)m(t-u) du >= (8/t) log(t-1)-4E.
Each first term >=-2E by (1), since f(u)<=m(u)<=2 for u∈[1,A]. Divide by 2.
- For (4), int_A^2 (1-P(u))/u du=o(1). For 1+A<=t=1+A+δ<=2A,
int_1^(t-1) ((1-P(u))/u)((1-P(t-u))/(t-u)) du = int_(1+δ)^(t-1-δ) ((1-P(u))/u)((1-P(t-u))/(t-u)) du+o(1).
As in (3), bound f by m and integral deficits by E; the m*m integral gives (8/t) log(A/(t-A)).
- For middle bound of (4), (1-P(t))/t = lim_(ε->0) ((I_2(t+ε)-I_2(t))/2-(I_3(t+ε)-I_3(t))/6)/ε >= (1/2) lim_(ε->0) (I_2(t+ε)-I_2(t))/ε-(2/3)(t-3)^3.
- Indeed lim_(ε->0)(I_3(t+ε)-I_3(t))/ε = $\int_{t_1+t_2\le t-1,\ t_1,t_2\ge1}((1-P(t_1))/t_1)((1-P(t_2))/t_2)((1-P(t-t_1-t_2))/(t-t_1-t_2))\thinspace dt_1dt_2$ <= $8\int_{t_1+t_2\le t-1,\ t_1,t_2\ge1}(1/(t_1t_2(t-t_1-t_2)))\thinspace dt_1dt_2$ <= 8(t-3)^2/2 (volume).
[note: the preceding display has cubic (t-3)^3 while the statement and volume calculation yield quadratic (t-3)^2; finite-q o(1) is suppressed in the convolution equalities.]

[p. 27] §4.2. Cubic fields. Galois cubic => abelian, ζ_K=ζ L(s,χ_1)L(s,χ_2), conductors q_1<=q_2. χ_1 order 3 => cancellation at q^(1/4+ε) by [9], Lemma 2.4; N <<_ε q_1^(1/4+ε) << d_K^(1/8+ε).

For non-Galois cubic, ζ_K(s)=ζ(s)L(f,s), f a holomorphic modular Hecke eigenform of weight k, level N. Euler product
(4.c) L(f,s)=prod_p (1-α_p/p^s)^(-1)(1-β_p/p^s)^(-1)=prod_p (1-a(p)/p^s+χ(p)/p^(2s))^(-1),
χ quadratic mod q<=d_K. χ(p)=-1 excludes complete splitting, so
(22) N << d_K^(1/4 sqrt(e)+o(1)).
[note: exponent is printed as 1/4 sqrt(e), without parentheses; (1) and the discussion identify 1/(4 sqrt(e)) as the intended comparison.]
Define completely multiplicative f(n) by f(p)=a(p); cancellation at d_K^(1/2+o(1)). [note: f denotes both form and multiplicative function; the cancellation assertion for the completely multiplicative f is as stated.]

**Remark 5.** Improvement over (22), not full optimization; in particular do not use available subconvexity result for ζ_K giving cancellation by d_K^(1/2-δ) for some δ>0 ([5], Appendix A).

Let P(t),P'(t) denote averages of f(p),χ(p) as in §4.1. σ(t)=sum_(n<=y^t)f(n)/(y^t log(y^t)), differs from §3 by factor t. Assume y=d_K^A with all p<=y split; may assume A>1/8. [note: this A differs from §4.1 and the A of Lemmas 14–15/Maple computation, which satisfy y^A=q^(1/4) or y^A=d_K^(1/4).]

[p. 27] **Lemma 13.** For f and χ above, f(p)>=-(χ(p)+1)/2 for all unramified p. Thus P(t)>=-(P'(t)+1)/2+o(1), o(1)->0 as d_K->inf uniformly for t>=1.

Proof.
- [p. 28] f(p)=α_p+β_p, χ(p)=α_pβ_p. Unramified local factors of ζ_K (three cases):
  - Complete splitting: (1-p^(-s))^(-3); α_p=β_p=1 => f(p)=2, χ(p)=1.
  - Inert: (1-p^(-3s))^(-1); α_p=1/β_p=exp(±2πi/3) => f(p)=-1, χ(p)=1.
  - Two ideals of norms p,p^2: (1-p^(-s))(1-p^(-2s)) as printed; α_p=-β_p=±1 => f(p)=0, χ(p)=-1.
- All satisfy inequality. Ramified primes <=log d_K in number; contribution at most O(log^2 d_K/y)=O(log^2 d_K/d_K)=o(1).
[note: local factors in third case are printed without inverse powers; final equality of O-terms uses a stronger denominator than assumed for y.]

[p. 28] §4.2.1. Proposition 1 + Lemma 13 allow first-zero comparison with P(t)=-(P'(t)+1)/2 after t=1; cancellation then contradicts positivity at u=2A. Source outline cites Lemma 8 for estimates on P' [note: actual near-extremal character estimates are in Lemma 12].
- Set
I_j(u) = $\int_{\sum_{k=1}^j t_k\le u,\ t_k\ge1} ((u-\sum_{k=1}^j t_k)/u)\prod_{k=1}^j ((2-P(t_k))/t_k)\thinspace dt_1\cdots dt_j$.
For u<=4, σ(u)=1-I_1(u)+I_2(u)/2-I_3(u)/6.
- I'\_3(u)= $\int_{t_1+t_2+t_3\le u,\ t_k\ge1} (u-t_1-t_2-t_3)/(ut_1t_2t_3)\thinspace dt_1dt_2dt_3$.
I_3(u)/6 <= (9/2) I'\_3(u) since 2-P(t)<=3.
[p. 29]
(23) σ(u)>=1-I_1(u)+I_2(u)/2-(9/2)I'\_3(u).
By Proposition 1 + Lemma 13 this bound still holds with P(t) replaced by -(P'(t)+1)/2. Henceforth set P(t)=-(P'(t)+1)/2 for t>=1.

[p. 29] **Lemma 14.** Set g(t,u)=g(t)=(u-t)/(tu). For all t∈[A,4] except a set of measure 0, -P(t)<=U(t), where
- U(t)=1 if A<t<=2;
- U(t)=min(1,1-2 log(t-1)+Et) if 2<t<=1+A;
- U(t)=min(1,1-2 log(A/(t-A))+Et) if 1+A<t<=3;
- U(t)=min(1,1-2 log(A/(t-A))+Et+(1/3)t(t-3)^3) if 3<=t<=4.
For u=2A<=4,
int_1^u (2-P(t))g(t) dt <= 2 int_1^u g(t) dt + int_A^u U(t)g(t) dt + (1/2)(log A-1+(1+A-2A/sqrt(e))/u+int_1^A g(t) dt).

Proof.
- P=-(P'+1)/2; Lemma 12 applied to P' implies -P<=U on [A,u].
[note: cubic power in U differs from quadratic bound in Lemma 12.]
- int_1^u (2-P)g <= 2 int_1^u g+int_A^u Ug+int_1^A ((1+P')/2)g.
- int_1^A ((1+P')/2)g=(1/2)(int_1^A g+int_1^A P'(t)/t dt-int_1^A P'(t)/u dt).
- int_1^A (1-P'(t))/t dt=1 => int_1^A P'(t)/t dt=log A-1.
- int_1^A P'(t) dt >= int_1^(A/sqrt(e)) 1 dt-int_(A/sqrt(e))^A 1 dt=2A/sqrt(e)-1-A: take γ(t)=1 on [1,A/sqrt(e)], -1 on (A/sqrt(e),A]; int_1^A γ(t)/t dt=log A-1.
- For any λ:[1,A]->[-1,1] with int_1^A λ(t)/t dt=log A-1, put h=λ-γ; suffice int_1^A h>=0.
- (A/sqrt(e))int_1^(A/sqrt(e)) h(t)/t dt+(A/sqrt(e))int_(A/sqrt(e))^A h(t)/t dt=0.
- [p. 30] h<=0 on first interval, >=0 on second, hence each scaled integral <= corresponding int h(t) dt; add => desired bound.
- Substitute to get int_1^A ((1+P')/2)g <= (1/2)(log A-1+(1+A-2A/sqrt(e))/u+int_1^A g).

[p. 30] **Lemma 15.** Let
- L(t)=0 if 1<=t<=A;
- L(t)=1 if A<t<=2;
- L(t)=min(1,1-2 log(t-1)) if 2<t<=1+A;
- L(t)=min(1,1-2 log(A/(t-A))) if 1+A<t<=2A.
For all t∈[1,2A] except a set of measure 0, -P(t)>=L(t). Thus for u=2A,
I_2(u) >= $\int_{t_1+t_2\le u,\ t_k\ge1} ((2+L(t_1))/t_1)((2+L(t_2))/t_2)((u-t_1-t_2)/u)\thinspace dt_1dt_2$.

Proof. Immediate from Lemma 12 and P=-(1+P')/2.

[p. 30] **Theorem 4, proof.**
- Since σ(u)=o(1) for u=2A, (23) and preceding lemmas give the displayed inequality:
$o(1)\ge 1-2\int_1^u g(t)\thinspace dt+\int_A^u U(t)g(t)\thinspace dt+\int_1^A ((1+P'(t))/2)g(t)\thinspace dt$
$+\frac12\int_{t_1+t_2\le u,\ t_k\ge1}((2+L(t_1))/t_1)((2+L(t_2))/t_2)((u-t_1-t_2)/u)\thinspace dt_1dt_2-(9/2)I' _ 3(u).$
[note: the two positive single-integral terms are parts of the upper bound for I_1, so subtraction in (23) suggests minus signs there; preserved as printed.]
- Maple + above lemmas: RHS positive when A=1.6625. Thus A>1.6625, 4A>6.65; since N<<_ε d_K^(1/(4A)+ε), paper concludes N<<d_K^(1/6.65), compared to 4sqrt(e)=6.59....
[note: proof concludes 6.65, while stated Theorem 4 has 6.64; no changed bound in Results.]

[p. 31] §4.3. Biquadratic fields. ζ_K(s)=ζ(s)L(s,χ_1)L(s,χ_2)L(s,χ_1χ_2), quadratic χ_i mod q_i. Need least prime non-residue for either character. [note: ramified primes also obstruct complete splitting.] Trivial N <<_ε min(q_1,q_2)^(1/(4sqrt(e))+ε). Set q=max(q_1,q_2), χ=χ_1χ_2. Both χ_i cancel by q^(1/4+o(1)).
Assume all p<=y split. P_i(u)=sum_(p<=y^u)χ_i(p)log p/ν(y^u), i=1,2; P(u) analogously for χ; σ_i,σ as in §4.1. I_(i,j)(u) as (4.a) replacing P by P_i; I_j(u) for P.

[p. 31] **Lemma 16.** Let S_1=sum_(p<=y^u,χ_1(p)=χ_2(p)=1)log p/ν(y^u), S_(-1)=sum_(p<=y^u,χ_1(p)=χ_2(p)=-1)log p/ν(y^u). Then P(u)=2S_1+2S_(-1)-1+o(1). Furthermore if P_i(t)>=α>0 for all i∈{1,2}, or P_i(t)<=-α<0 for all i∈{1,2}, then P(u)>=2α-1. [note: statement mixes u and t; proof uses t throughout and suppresses o(1).]

Proof.
- [p. 32] S_(1,-1)(u)=sum_(p<=y^u,χ_1(p)=-χ_2(p)=1)log p/ν(y^u); similarly S_(-1,1).
- S_1+S_(-1)+S_(1,-1)+S_(-1,1)=1+o(1) (ramification); P=S_1+S_(-1)-S_(1,-1)-S_(-1,1) by χ=χ_1χ_2. Add.
- If P_i(t)>=α>0, then α<=P_1=S_1-S_(-1)+S_(1,-1)-S_(-1,1), and α<=P_2=S_1-S_(-1)-S_(1,-1)+S_(-1,1).
- 2α<=2(S_1-S_(-1))<=P(t)+1; negative case same way.

[p. 32] §4.3.1. Use first-zero positivity of σ, cancellation of χ=χ_1χ_2, Lemma 16 coupling P to P_i, and near-extremal estimates (outline refers to Lemma 8; see Lemma 12).

**Lemma 17.** Let A satisfy y^A=q^(1/4), B<=2A satisfy y^B=(q_1q_2)^(1/4). Then
0>=3-4 log A-int_2^B (1-P(t))/t dt+o(1).

Proof.
- For A<=u<=2, 0=σ_i(u)=1-I_(i,1)(u). Add for i=1,2:
log u-1=int_1^u (P_1(t)+P_2(t))/(2t) dt=int_1^u (S_1(t)-S_(-1)(t))/t dt.
- S_1>=0 => int_1^u S_(-1)(t)/t dt>=1-log u.
- Lemma 16 => int_1^u P(u)/u du>=int_1^u (2S_(-1)(t)-1)/t dt>=2-3 log u.
- u=A => 1-int_1^A (1-P(u))/u du>=3-4 log A+o(1).
- int_A^2 (1-P_i(u))/u du=o(1) for each i => int_A^2 (1-P(u))/u du=o(1).
- o(1)=σ(B)>=1-I_1(B)>=3-4 log A-int_2^B (1-P(t))/t dt by (4.b).
[note: proof uses A<=2, B>=2 and asymptotic cancellation at endpoints; these restrictions are not explicit in the statement.]

[p. 33] **Theorem 5, proof.** Bound int_2^B (1-P(t))/t dt via Lemmas 12,16; nontrivial means below 1-P<=2.
- For 2<=u<=1+A, P(t)>=1-8 log(t-1); hence int_2^(1+e^(1/4)) (1-P(t))/t dt <= int_2^(1+e^(1/4)) 8 log(t-1)/t dt <0.13538.
- For 2<=u<=1+A, P_i(t)<=1-4 log(t-1)+2Et; Lemma 16 gives 1-P(t)<=4(1-2 log(t-1)+Et), useful when RHS<=2. Let t_0<1+A solve 2(1-2 log(t_0-1)+Et_0)=1.
- int_(t_0)^(1+A) (1-P(t))/t dt<=4 int_(t_0)^(1+A) ((1-2 log(t-1))/t+E) dt.
- For 1+A<=u<=3, P_i(t)<=1-4 log(A/(t-A))+2Et+o(1), so (1-P(t))/t<=4(1-2 log(A/(t-A))+Et)/t+o(1). Let t_1>1+A solve 2(1-2 log(A/(t_1-A))+Et_1)=1.
- int_(1+A)^(t_1) (1-P(t))/t dt<=4 int_(1+A)^(t_1) ((1-2 log(A/(t-A)))/t+E) dt+o(1).
- Let t_2=A(1+e^(1/4))/e^(1/4). For t_2<=u<=B<=2A, 1-P_i(t)<=4 log(A/(t-A))+o(1). Then int_(t_2)^B (1-P(t))/t dt<=8 int_(t_2)^B log(A/(t-A))/t dt.
- Other ranges use 1-P<=2. For given B use integral upper bound in Lemma 17: 4 log A>=3-int_2^B (1-P(t))/t dt+o(1).
- Write q_1=q^(1-δ), q_2=q (δ>=0); B=(2-δ)A. If q_1 much smaller, use N<<q^((1-δ)/(4sqrt(e))).
- [p. 34] Maple numerical optimization over δ: worst δ=0.061..., N<<q^0.142, or equivalently N<<(q_1q_2)^(0.146/2). If q_1≍q_2=q, δ=0, N<<(q_1q_2)^(0.141/2).

[p. 34] **Remark 6.** Including I_2,I_3 as in cubic case may improve the result with care, but limited gains: for 1<=t<=A expect P_i(t) near -1; for A<t<=2, P_i(t)=1. Thus P(t) near 1 for 1<=t<=2, so I_2(u),I_3(u) expected small for u<=4.

## Computations

[p. 4] A in Theorem 1 can be computed numerically for small l; improvement over d_K^(1/(2(l-1))) when l>=4 (Remark 1). No table or timings.
[p. 30] Theorem 4: Maple evaluation of integral inequality from (23), Lemmas 14–15, at A=1.6625, u=2A. Reported RHS positive, 4A>6.65. No code, precision, error certification, exact value of RHS or timing supplied.
[p. 33] Theorem 5: integrate bounds on the four subranges determined by 1+e^(1/4), t_0, 1+A, t_1,t_2 and B (use trivial bound elsewhere); first integral <0.13538; Maple optimization over δ>=0 with B=(2-δ)A, compare with one-character bound for disparate moduli. Worst δ=0.061...; exponent 0.142 in q, or 0.146/2 in q_1q_2; comparable q_i gives 0.141/2. No code, grid, numerical error bound or timings supplied. [p. 34]

## Remarks

[p. 4] **Remark 1.** A can be calculated for small l. Theorem 1 beats d_K^(1/(2(l-1))) when l>=4; best result for l=2 remains (1); for l=3 the best result is not of the form d_K^(1/(2(l-1))) but Theorem 4.

[p. 5] **Remark 2.** Results can be made explicit; exposition chooses not to. Improvements possible to coefficient in B and quantification of ε in Theorem 1. Stechkin [18] yields more explicit results replacing 1/4 by (1-1/sqrt(5))/2=0.276...>0.25=1/4 (cf. Lemma 1). Theorem 2 is not optimal for very small d_K compared with l; Hoffstein [11], Bessassi [1] optimize that case.

[p. 6] Theorem 5 trivial comparison (q_1q_2)^(1/(8sqrt(e))); cubic d_K^(1/(4sqrt(e))+ε). Numerical results not fully optimized; see Remarks 5 and 6. The aim is to exhibit interaction of multiplicative functions. Remark 3 (p. 18) gives alternate comparison argument; Remark 4 (p. 21) motivates saddlepoint branch; both retained above. For abelian cubic case stronger bounds than d_K^(1/8+ε) should be possible (p. 27). [p. 3] Lemma 12 quantification may be of independent interest; for q_1≍q_2≍q, non-residue for either modulus << q^((1-δ)/(4sqrt(e))) for some δ>7/100.

## Cites

[p. 34] References used for mathematical statements, proofs or comparisons (numbers as in source; pp. 34–35):
- [1] Bessassi 2003: residue bounds for small discriminant relative to degree.
- [2] Burgess 1957: quadratic-character cancellation at p^(1/4+o(1)), (1).
- [3] Davenport 2000: Pólya–Vinogradov; p. 82 (11), relation Re B=-Re sum 1/ρ in (6).
- [4] Diamond, Montgomery & Vorhauer 2006: appendix reproducing Heath-Brown's extremal-character analysis, §4.1.
- [5] Einsiedler, Lindenstrauss, Michel & Venkatesh (to appear, as cited): Appendix A, subconvexity for cubic fields (Remark 5).
- [6] Granville & Soundararajan 2001: spectrum of multiplicative functions; §4 and Prop. 4.1 for (11), Theorem 3.3 uniqueness, Lemmas 3.2 and 3.4 for inclusion-exclusion and comparison; bounds in §4.1.
- [8] Granville & Soundararajan, unpublished: notes on Burgess, extremal characters.
- [9] Heath-Brown 1992: Lemma 3.2, Jensen-type logarithmic derivative formula in Lemma 4; Lemma 2.4, cubic-character cancellation in §4.2.
- [10] Halberstam & Richert 1979: Theorem 2, mean-value estimate for |g| in §3.1.
- [11] Hoffstein 1979: bounds for residues with small discriminant relative to degree.
- [p. 35] [12] Lagarias, Montgomery & Odlyzko 1979: earlier general least-prime Chebotarev bound.
- [13] Louboutin 2000: residue bound (5).
- [15] Murty 1994: GRH bound and unconditional main-term form (3).
- [16] Rosser & Schoenfeld 1962: prime-sum estimate and (3.27) in proof of Theorem 2.
- [17] Stark 1981: discriminant lower bounds from positivity in (7).
- [18] Stechkin 1970: explicit coefficient (1-1/sqrt(5))/2 (Remark 2).
- [19] Tenenbaum 1995: §5.4 saddlepoint analysis of Dickman's function; Lemma 7.1, exponential-integral identity; Lemma 8.2, bound in Lemma 9.
- [20] Vaaler & Voloch 2000: (4) and discriminant threshold.
- [21] Vinogradov 1927: conversion of cancellation to bound for least non-residue.
