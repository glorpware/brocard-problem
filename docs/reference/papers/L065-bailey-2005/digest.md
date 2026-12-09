L065 | pp 1-28 of 28 | done

# Experimental Mathematics: Examples, Methods and Implications

## Results

[p. 7] **Theorem 1 (Bang, 1886).** The only cases where b^m - 1 has no primitive prime factor(s) are b = 2, m = 6, b^m - 1 = 3^2 * 7, or b = 2^N - 1, N in Z, m = 2, b^m - 1 = 2^(N+1)(2^(N-1) - 1). [note: the range m = 1 is not excluded in the printed statement.]

[p. 8] **Theorem 2.** Given b > 2 and not a proper power, there is no Q-linear Machin-type BBP arctangent formula for π (definition below). The degree-1 exclusion for bases other than powers of 2 does not exclude other digit-extraction methods [20].

[p. 9] **Theorem 3.** Let p(x), q(x) be integer-coefficient polynomials, deg p < deg q, and q(x) have no zeros at positive integers. A constant α = sum_(n>=1) p(n)/(b^n q(n)) is b-normal iff x_0 = 0, x_n = {b x_(n-1) + p(n)/q(n)} for n >= 1 is equidistributed in [0,1] [11,15].

[p. 9] For every r in [0,1), with r_n its n-th binary digit:

(13) α_r = sum_(n>=1) 1/(3^n 2^(3^n+r_n)).

α_r is 2-normal and transcendental, and r != s implies α_r != α_s; hence an uncountable explicit family. Similarly for any relatively prime integer pair > 1 in place of 2,3 [12].

[p. 10–12] Multi-zeta evaluations: (14), (16)–(18) are established; (19) is conjectural. In particular (18) holds for all n.

[p. 12–14] Euler–Maclaurin (20) motivates high-precision transformed quadrature. Integral evaluations below distinguish proven and experimental identities; (21) is unproved in this paper.

[p. 15–19] Ramanujan AGM continued-fraction identity and diagonal evaluations (22)–(23); recurrence (24) has computer-provable hypergeometric representation (25) when a = b != 0. For a = b = i, neither even nor odd continued-fraction subsequence converges.

[p. 20–24] Very high numerical agreement can be false: π_2 != π/8 (26), and I_8 != π/2 although I_1,...,I_7 = π/2. Parseval gives an exact volume criterion for when the latter equality fails. The proposed π-digit recurrence remains experimental, despite 10^6 matching hex digits.

## Notation

[p. 3–4] Integer relation: for real/complex x = (x_1,...,x_n), seek a in Z^n, a != 0, with sum_(j=1..n) a_j x_j = 0 to available precision, or exclude a relation in the Euclidean ball of radius A = sqrt(sum_(j=1..n) a_j^2). d = log10 A. PSLQ is the principal algorithm [26]; LLL is related. {x} denotes fractional part.

[p. 7] Re(z), Im(z) denote real and imaginary parts; b > 1 is not a proper power iff b != c^m for all integers c, m > 1. ord_p(z) is p-adic order for z in Q: ord_p(p) = 1, ord_p(q) = 0 for other primes q; ord_p(wz) = ord_p(w)+ord_p(z). ν_b(p) = multiplicative order of b mod p; p is a primitive prime factor of b^m-1 iff m is the least positive exponent for which p | b^m-1, i.e. ν_b(p) = m. For z in Q[i] and rational prime p ≡ 1 (mod 4), write p = 𝔭 conjugate(𝔭), choosing the Gaussian prime 𝔭 with 0 < Im(𝔭) < Re(𝔭); θ_p(z) = ord_𝔭(z)-ord_(conjugate(𝔭))(z).

(8) θ_p(wz) = θ_p(w)+θ_p(z).

κ in R has a Z-linear or Q-linear Machin-type BBP arctangent formula to base b, 2 <= b in Z and b not a proper power, iff it is a Z- or Q-linear combination respectively of generators

(9) arctan(1/b^m) = Im log(1+i/b^m) = b^m sum_(k>=0) (-1)^k/(b^(2mk)(2k+1)).

[note: the prefactor b^m in (9) is printed as such; it does not agree with the arctangent Taylor series.]

[p. 8–9] For positive integer b, α is b-normal iff every m-digit base-b string occurs with limiting frequency b^(-m). Almost all real numbers are b-normal for all bases b. Equidistributed (x_n) in the unit interval means the fraction of the first n points in each (a,b) tends to b-a.

[p. 10–12] ζ(s) = sum_(n>=1) n^(-s); for nonzero integers s_1,...,s_k, σ_j = signum(s_j):

(6.a) ζ(s_1,...,s_k) := sum_(n_1>...>n_k>0) prod_(j=1..k) n_j^(-|s_j|) σ_j^(-n_j).

{a_1,...,a_m}_n denotes the string of those arguments repeated n times in ζ; Li is the polylogarithm.

[p. 12–14] B_(2i) = Bernoulli numbers; G = sum_(k>=0) (-1)^k/(2k+1)^2 (Catalan's constant).

[p. 15–18] For a,b,η > 0, R_η(a,b) = a/(η+b^2/(η+4a^2/(η+9b^2/(η+...)))). R(a) := R_1(a,a). K(k) = complete elliptic integral of first kind; θ_2, θ_3 = Jacobi theta functions; k' = sqrt(1-k^2); β = beta function; Γ = gamma function; F = hypergeometric function.

[p. 22–23] sinc(x) := sin(x)/x; Vol denotes volume.

## Proofs

### §2–3. Integer relations and arbitrary digit calculation

[p. 3–5] Integer relation computations require at least dn digits of precision to obtain meaningful numerical results. For PSLQ and variants see [10,26]; [omitted: algorithm implementation details delegated to these references, p. 4].

(1) π = sum_(k>=0) 16^(-k) [4/(8k+1)-2/(8k+4)-1/(8k+5)-1/(8k+6)].

- (3.a) log 2 = sum_(n>=1) 1/(n 2^n).
- Binary digits of log 2 starting at position d+1 are the leading bits of {2^d log 2}.
- Split (3.a) at n = d; reduce the integer numerator of the first sum mod n without changing its fractional part.

(2) {2^d log 2} = {sum_(n>=1) 2^(d-n)/n} = {sum_(n=1..d) 2^(d-n)/n} + {sum_(n>=d+1) 2^(d-n)/n} = {sum_(n=1..d) ((2^(d-n) mod n)/n)} + {sum_(n>=d+1) 2^(d-n)/n}.

[note: the displayed (2) adds two fractional parts without an outer fractional part; their sum need not be < 1.]

- Evaluate the modular powers by binary exponentiation, reducing every multiplication mod n; compute the tail directly, using ordinary 64- or 128-bit arithmetic.
- Apply analogous computation to each of the four summands of (1) to obtain the binary or hex digits of π starting at any position without computing preceding digits [8].

[p. 5] Further proved BBP-type identities (proofs not supplied here; [5]):

(3) π sqrt(3) = (9/32) sum_(k>=0) 64^(-k) [16/(6k+1)-8/(6k+2)-2/(6k+4)-1/(6k+5)].

(4) π^2 = (1/8) sum_(k>=0) 64^(-k) [144/(6k+1)^2-216/(6k+2)^2-72/(6k+3)^2-54/(6k+4)^2+9/(6k+5)^2].

(5) π^2 = (2/27) sum_(k>=0) 729^(-k) [243/(12k+1)^2-405/(12k+2)^2-81/(12k+4)^2-27/(12k+5)^2-72/(12k+6)^2-9/(12k+7)^2-9/(12k+8)^2-5/(12k+10)^2+1/(12k+11)^2].

(6) sqrt(3) arctan(sqrt(3)/7) = sum_(k>=0) 27^(-k) [3/(3k+1)+1/(3k+2)].

(7) (25/2) log[(781/256)((57-5sqrt(5))/(57+5sqrt(5)))^5] = sum_(k>=0) 5^(-5k) [5/(5k+2)+1/(5k+3)].

(3),(4) give arbitrary binary digits, (5),(6) ternary, (7) base-5.

[p. 5–7] Hyperbolic volume V of the figure-eight knot complement:
(3.b) V = 2sqrt(3) sum_(n>=1) [sum_(k=n..2n-1) 1/k]/(n binom(2n,n)) = 2.029883212819307250042405108549...

(3.c) V = (sqrt(3)/9) sum_(n>=0) (-1)^n/27^n [18/(6n+1)^2-18/(6n+2)^2-24/(6n+3)^2-6/(6n+4)^2+2/(6n+5)^2].

(3.c) was found by PSLQ and is proved in [15, Ch. 2, Prob. 34]. [omitted: Figure 1 photograph of knot-complement sculpture, p. 6.]

### §4. Nonbinary BBP

[p. 7] Theorem 1: cited as Bang's theorem, no proof supplied.

[p. 8] Theorem 2, contradiction:

- Assume a Q-linear formula for π. Clearing denominators using the definition yields

(10) π = (1/n) sum_(m=1..M) n_m Im log(b^m-i), n > 0 in Z, n_m in Z, M >= 1, n_M != 0.

(11) prod_(m=1..M) (b^m-i)^(n_m) in e^(niπ) Q^× = Q^×.

- For b > 2 not a proper power, the paper states M_b <= 2; b^(4M)-1 has a primitive prime p <= Theorem 1, since 4M >= 4, b > 2. [note: M_b is not defined in the paper.]
- p is odd <= 2 can be primitive only for odd b and m = 1.
- p does not divide b^(2M)-1 by primitivity, so p divides b^(2M)+1 = (b^M+i)(b^M-i).
- p cannot divide both factors, since then p | 2i. Thus p ≡ 1 (mod 4), splitting as 𝔭 conjugate(𝔭) in Z[i]; exactly one of these Gaussian primes divides b^M-i. Hence θ_p(b^M-i) != 0.
- If m < M, neither Gaussian prime divides b^m-i, else p | b^(4m)-1 with 4m < 4M, impossible. Thus θ_p(b^m-i) = 0.
- By (8), (10)–(11) and n_M != 0:

(12) 0 != n_M θ_p(b^M-i) = sum_(m=1..M) n_m θ_p(b^m-i) = θ_p(Q^×) = 0.

- Contradiction. [note: the source uses p for both the rational prime and its Gaussian factor in the divisibility step; distinguish 𝔭 from p as in its definition.]

### §5. Normality

[p. 9] Theorem 3: proof in [11,15, §3.8], not reproduced in the paper.
- log 2 is 2-normal iff the recurrence x_0 = 0, x_n = {2x_(n-1)+1/n} is equidistributed.
- For π, the recurrence is

(5.a) x_0 = 0, x_n = {16x_(n-1)+(120n^2-89n+16)/(512n^4-1024n^3+712n^2-206n+21)}.

[p. 9–10] Sketch for α_0 = sum_(n>=1) 1/(3^n 2^(3^n)), a special case of (13).
- (5.b) x_0 = 0, x_n = {2x_(n-1)+c_n}, c_n = 1/n if n is a power of 3, 0 otherwise.
- |{2^n α_0}-x_n| < 1/(2n).
- Sequence starts 0,0,0,(1,2)/3 repeated 3 times; then (4,8,7,5,1,2)/9 repeated 3 times; then (13,26,25,23,19,11,22,17,7,14,1,2,4,8,16,5,10,20)/27 repeated 3 times; etc. Triply repeated segments of length 2*3^m, with numerators running through integers < 3^(m+1) relatively prime to 3^(m+1).
- For any (c,d) in [0,1], at most 3n(d-c)+3 of first n iterates lie in (c,d) if n > 1/(d-c).
- Therefore at most 8n(d-c) of first n values of ({2^j α_0}) lie there if n >= 1/(d-c)^2.
- α_0 is 2-normal <= uniform-distribution criterion [28, p. 77]. Full bounds and general family/transcendence proof in [6,12,15, §4.3]; not given here.

### §6. Euler multi-zeta sums

[p. 10] Empirically identified, subsequently recognized as established:

(14) sum_(k>=1) (1+1/2+...+1/k)^2 k^(-2) = 4.59987... ≈ (17/4)ζ(4) = 17π^4/360.

(15) (1/(2π)) int_0^π (π-t)^2 log^2(2 sin(t/2)) dt = sum_(n>=1) (sum_(k=1..n) 1/k)^2/(n^2+1).

- Use Fourier analysis/Parseval to express (14) via (15); numerical quadrature for the LHS. [note: (15) has denominator n^2+1 as printed; the link claimed with (14) is not explained.] (14) follows from De Doelder (1991), also posed in 1952.

[p. 11–12] A high-precision multi-zeta evaluation example:

(16) S_(2,3) = sum_(k>=1) (1-1/2+...+(-1)^(k+1)/k)^2 (k+1)^(-3).

- Expanding the square in (16), identify diagonal and off-diagonal nested sums using (6.a):

(17) sum_(0<i,j<k; k>0) (-1)^(i+j+1)/(i j k^3) = -2ζ(3,-1,-1)+ζ(3,2).

[note: the numerator sign in (17) is as printed and is opposite to the expansion of the squared sum in (16).]

- Compute using Hölder convolution in EZFace+ [22]. Search an integer relation with candidate constants in Computations.
- Identified result, subsequently proved analytically and algebraically:

(6.b) S_(2,3) = 4Li_5(1/2) -(1/30)log^5(2) -(17/32)ζ(5) -(11/720)π^4 log(2) +(7/4)ζ(3)log^2(2) +(1/18)π^2 log^3(2) -(1/8)π^2 ζ(3).

- Evaluations of ζ(±a_1,...,±a_m) of weight w := sum_k a_m for k < 8, as in (17), are established. [note: index and bound k < 8 reproduced from source; weight notation is inconsistent.]

(18) ζ({3}_n) = ζ({2,1}_n), for all n.

- Proof by change of variables in a multiple integral representation [21]; no details given.

(19) ζ({2,1}_n) ?= 2^(3n) ζ({-2,1}_n).

Conjecture, supported numerically, not proved by the method for (18).

### §7. Integral evaluation

[p. 12–13] Euler–Maclaurin [3, p. 180]: integers m >= 0,n >= 1; h = (b-a)/n, x_j = a+jh, 0 <= j <= n; f at least (2m+2) times continuously differentiable on [a,b].

(20) int_a^b f(x) dx = h sum_(j=0..n) f(x_j) -(h/2)(f(a)+f(b)) - sum_(i=1..m) [h^(2i) B_(2i)/(2i)!][f^((2i-1))(b)-f^((2i-1))(a)] - E(h).

(7.a) E(h) = h^(2m+2)(b-a) B_(2m+2) f^((2m+2))(ξ)/(2m+2)!, some ξ in (a,b).

- If f and all its derivatives vanish at a,b, endpoint corrections vanish, so error decreases faster than any power of h.
- Transform integral of C^inf f on [-1,1] by x=g(t): g monotone, infinitely differentiable, g(t)->±1 as t->±inf, derivatives decay rapidly.
- For h>0:

(7.b) int_(-1)^1 f(x) dx = int_(-inf)^inf f(g(t))g'(t) dt = h sum_(j in Z) w_j f(x_j) + E(h), x_j=g(hj), w_j=g'(hj).

- Precompute weights and abscissas. Even with vertical derivatives or integrable endpoint singularities, transformed integrand is often smooth and bell-shaped, enabling the same superalgebraic decay.
- Choices: g_1(t)=tanh(t), g_2(t)=erf(t), g_3(t)=tanh((π/2)sinh(t)); g_3 (tanh-sinh) typically best. For many integrals, halving h approximately doubles the correct digits; heuristic, not general proof [13,14,16].

[p. 13] (7.c) C(a) = int_0^1 arctan(sqrt(x^2+a^2))/(sqrt(x^2+a^2)(x^2+1)) dx.
Tanh-sinh + PSLQ give
C(0)=π log(2)/8+G/2,
C(1)=π/4-π sqrt(2)/2+3 arctan(sqrt(2))/sqrt(2),
C(sqrt(2))=5π^2/96.
These led to the rigorous result (proof not supplied; range not specified):

(7.d) int_0^inf arctan(sqrt(x^2+a^2))/(sqrt(x^2+a^2)(x^2+1)) dx = π/(2sqrt(a^2-1)) [2 arctan(sqrt(a^2-1))-arctan(sqrt(a^4-1))].

[p. 14] Empirical evaluation:
(7.e) (2/sqrt(3)) int_0^1 log^6(x) arctan[x sqrt(3)/(x-2)]/(x+1) dx = (1/81648)[-229635 L_3(8)+29852550 L_3(7)log(3)-1632960 L_3(6)π^2+27760320 L_3(5)ζ(3)-275184 L_3(4)π^4+36288000 L_3(3)ζ(5)-30008 L_3(2)π^6-57030120 L_3(1)ζ(7)],
where L_3(s)=sum_(n>=1) [1/(3n-2)^s-1/(3n-1)^s]. Generalizations conjectured, not established.

(21) (24/(7sqrt(7))) int_(π/3)^(π/2) log| (tan(t)+sqrt(7))/(tan(t)-sqrt(7)) | dt ?= L_(-7)(2),

(7.f) L_(-7)(s)=sum_(n>=0) [1/(7n+1)^s+1/(7n+2)^s-1/(7n+3)^s+1/(7n+4)^s-1/(7n+5)^s-1/(7n+6)^s].

- Arises from hyperbolic ideal tetrahedron volume [15, pp. 90–91]; algebraic topology implies ratio of the two sides is rational. No equality proof.
- For J_n the integral in (21) with limits nπ/60,(n+1)π/60, further experimentally:

(7.g) 0 ?= -2J_2-2J_3-2J_4+2J_10+2J_11+3J_12+3J_13+J_14-J_15-J_16-J_17-J_18-J_19+J_20+J_21-J_22-J_23+2J_25.

[p. 14–15] Expected distance between two random points on different sides of a unit square (all integration variables range 0..1):

(7.h) (2/3) int int sqrt(x^2+y^2) dx dy + (1/3) int int sqrt(1+(u-v)^2) du dv = sqrt(2)/9+(5/9)log(sqrt(2)+1)+2/9.

Unit cube:
(7.i) (4/5) int int int int sqrt(x^2+y^2+(z-w)^2) dw dx dy dz + (1/5) int int int int sqrt(1+(y-u)^2+(z-w)^2) du dw dy dz = 4/75+(17/75)sqrt(2)-(2/25)sqrt(3)-(7/75)π+(7/25)log(1+sqrt(2))+(7/25)log(7+4sqrt(3)).
Found experimentally, checked by Monte Carlo; details [7].

### §8. Ramanujan's AGM continued fraction

[p. 15–16] For a,b,η>0:
(8.a) [R_η(a,b)+R_η(b,a)]/2 = R_η((a+b)/2,sqrt(ab)).
Diagonal convergence is slow. For 0<b<a, [16, formula 1.11.70] gives

(22) R_1(a,b) = (π/2) sum_(n in Z) [a K(k)/(K(k)^2+a^2 n^2 π^2)] sech(nπ K(k')/K(k)), k=b/a=θ_2^2/θ_3^2, k'=sqrt(1-k^2).

- Write as Riemann sum in diagonal limit:

(23) R(a)=R_1(a,a)=int_0^inf sech(πx/(2a))/(1+x^2) dx = 2a sum_(k>=1) (-1)^(k+1)/(1+(2k-1)a).

- Last equality by Cauchy–Lindelöf theorem.
- Hypergeometric form: R(a)=(2a/(1+a)) F(1/(2a)+1/2,1;1/(2a)+3/2;-1). Use Maple or Mathematica to compute.
- Recognize R(2)/sqrt(2) using Inverse Symbolic Calculator:

(8.b) R(2)=sqrt(2)[π/2-log(1+sqrt(2))].
- Indeed, [19] gives

(8.c) R(a)=2 int_0^1 t^(1/a)/(1+t^2) dt, hence R(1)=log(2).

- No nontrivial off-diagonal closed form known; a near-closed one:

(8.d) R_1(β(1/4,1/4)/(4π),sqrt(2)β(1/4,1/4)/(8π)) = (1/2) sum_(n in Z) sech(nπ)/(1+n^2).

[p. 16–18] Related recurrence, t_0=t_1=1:

(24) t_n := t_n(a,b) = 1/n + ω_(n-1)(1-1/n)t_(n-2),

ω_n=a^2 or b^2 according as n is even or odd (from continued fraction).
- Numerical plots of sqrt(n)t_n in complex plane with even/odd distinguished reveal attractors (Fig. 2, p. 17); raw numbers hide structure.
- Jacobsen–Masson theory [17,18]: for a=b=i, even/odd fractions R_1(i,i) both fail to converge. t_n(i,i) exhibits fourfold quasi-oscillation mod 4 (Fig. 3).
- Set θ=arg Γ((1+i)/2). Asymptotic (factor times two cases):

(8.e) t_n(i,i)=sqrt((2/π)cosh(π/2))*(1/sqrt(n))*(1+O(1/n))* [(-1)^(n/2) cos(θ-log(2n)/2) if n even; (-1)^((n+1)/2) sin(θ-log(2n)/2) if n odd].

[p. 18] For a=b!=0:

(25) t_n(a,a)=(1/2)F_n(a)+(1/2)F_n(-a),

(8.f) F_n(a):= -a^n 2^(1-ω)/(ω β(n+ω,-ω)) * _2F_1(ω,ω;n+1+ω;1/2),
β(n+1+ω,-ω):=Γ(n+1)/(Γ(n+1+ω)Γ(-ω)), ω:=(1-1/a)/2.
- Both sides of (25) satisfy the same recursion and initial conditions, checked in Maple [18].
- Inspect symbolic proof to identify the hypergeometric identities for an explicit human proof; the identities themselves are not printed.

[p. 18–19] Generalized fraction S_1(a)=1^2 a_1^2/(1+2^2 a_2^2/(1+3^2 a_3^2/(1+...))) for arbitrary sequence a=(a_n)_(n>=1). [23] obtains convergence results for deterministic and random sequences; strongest deterministic results for periodic a_j=a_(j+c) for all j and finite c. Fig. 4 shows period-3 odd/even iterates. [omitted: exact plotted coordinates/parameters not given, Figs. 2–4, pp. 17–19.]

### §9. Coincidence and fraud

[p. 19–20] π ≈ (3/sqrt(163))log(640320) (15 places); π ≈ sqrt(2)*9801/4412 (8 places), both number-theoretic.
e^π-π = 19.999099979189475768... apparently coincidental. e=10.10110111111000010101000101100... (base 2); π=11.0010010000111111011010101000... (base 2); 19 bits agree when one is read backwards.

(9.a) sum_(n>=1) floor(n tanh(π/2))/10^n ≈ 1/81 (12 decimal places);
sum_(n>=1) floor(n tanh(π))/10^n ≈ 1/81 (268 places).
- Explain by continued-fraction expansions: third entries of tanh(π/2), tanh(π) are 11 and 267 respectively.
- α=1.4331274267223117583... has CF beginning [1,2,3,4,5,6,7,8,9,...], suggesting Bessel-function ratio; generated by I_0(2)/I_1(2).

[p. 20–22] False high-precision identity:
(26) π_2 := int_0^inf cos(2x) prod_(n>=1) cos(x/n) dx.
Fig. 5 plots product approximations n=2,5,10 for x from 0 to 4. Directly multiplying thousands of terms yields only a few digits; rewrite.

(27) f(x)=cos(2x)[prod_(k=1..m) cos(x/k)] exp(f_m(x)), m>x.

(28) f_m(x)=sum_(k>=m+1) log cos(x/k).

- Taylor series [1, p. 75], convergent for k>m>x:
(9.b) log cos(x/k)=sum_(j>=1) [(-1)^j 2^(2j-1)(2^(2j)-1) B_(2j)/(j(2j)!)](x/k)^(2j).
- Insert (9.b) into (28), exchange sums and express Bernoulli coefficients by ζ(2j):
f_m(x)=-sum_(j>=1) [(2^(2j)-1)ζ(2j)/(jπ^(2j))] [sum_(k>=m+1) 1/k^(2j)] x^(2j).
- Replace inner sum by ζ minus initial sum:

(29) f_m(x)=-sum_(j>=1) a_j b_(j,m) x^(2j).

(30) a_j=(2^(2j)-1)ζ(2j)/(jπ^(2j)), b_(j,m)=ζ(2j)-sum_(k=1..m) 1/k^(2j).

- Evaluate b_(j,m) at much higher precision than quadrature target to avoid cancellation. Apply tanh-sinh.
- π_2 differs from π/8 by about 7.407*10^(-43); proof governed by sum_(n=1..55) 1/(2n+1) > 2 > sum_(n=1..54) 1/(2n+1) [16, Ch. 2].

[p. 22–23] I_j=int_0^inf prod_(n=1..j) sinc(x/(2n-1)) dx.
I_1=I_2=I_3=...=I_6=I_7=π/2, but
I_8=467807924713440738696537864469π/935615849440640907310521750000 ≈ 0.499999999992646π.
Limit is 2π_1, where

(31) π_1 := int_0^inf cos(x) prod_(n>=1) cos(x/n) dx.

[note: the paper prints the limit as 2π_1.]

- General I_N=int_0^inf sinc(a_1 x)...sinc(a_N x) dx.
- For x=(x_2,...,x_N), define P_N={x : |sum_(k=2..N) a_k x_k| <= a_1, |x_k| <= 1, 2 <= k <= N}; C_N={x : -1 <= x_k <= 1, 2 <= k <= N}.
- Parseval gives I_N = π Vol(P_N)/(2a_1 Vol(C_N)).
- Integral decreases precisely when sum_(k=2..N) a_k > a_1, as the constraint cuts the hypercube (positive coefficients in the example).
- 1/3+1/5+...+1/13 < 1, but adding 1/15 makes sum > 1. Thus volume drops and I_N != π/2. Similar analysis for π_2. The paper does not give the intermediate volume calculation for the exact I_8 rational.

### §10. Further directions and implications

[p. 23–24] Strong probable-prime test: [25] bounds the probability that a k-bit integer passing the usual probabilistic test is prime by >1-k^2 4^(2-sqrt(k)); higher for certain k.
For k=500, reported >1-1/4^(28m), false-prime probability <1/(6*10^23); after four pseudo-random bases a, <1/10^100. [note: p. 24 prints 1-1/4^(28m), with m undefined; numerical examples are retained as reported. The result is a probability conditional on passing a test, not a proof of primality of a fixed integer.]
- For π, apply (5.a); question of 2-normality reduces to equidistribution (Theorem 3).
- Set y_n=floor(16x_n), 0<=y_n<=15. Sequence interpreted as hex digits matches π in all checked digits (Computations).
- Expected number of mismatches finite [11,15, §4.3]. Using the second Borel–Cantelli lemma heuristically, probability of any mismatch after first 10^6 digits <1.465*10^(-8). Not a rigorous identity proof.

## Computations

[p. 4–5] Integer relation detection: [9] required 50,000-digit arithmetic. In 1995 PSLQ discovered (1); as reported in 2005, Colin Percival's distributed computation extracted bits of π beginning at 10^15. BBP implementation also used in g95 transcendental functions.

[p. 7] Broadhurst (1998) used PSLQ to identify (3.c). Searches for nonbinary π BBP formulas were unsuccessful before exclusion [20]; ranges not stated.

[p. 10–12] Au-Yeung (1993) summed (14) for 500,000 terms, yielding 5–6 decimals; quadrature of (15) in Maple/Mathematica matched the conjecture to >30 digits. 17/360=0.047222... has period one.
Hölder convolution via EZFace+ evaluated (16)/(17) as
0.156166933381176915881035909687988193685776709840303872957529354497075037440295791455205653709358147578...
PSLQ basis π^5,π^4 log(2),π^3 log^2(2),π^2 log^3(2),π log^4(2),log^5(2),π^2ζ(3),π log(2)ζ(3),log^2(2)ζ(3),ζ(5),Li_5(1/2) gave (6.b). (19) found in 1996: Lisonek tested first 85 instances to 1000 decimals, plus n=163 (10 hours, 2004-era computer).

[p. 12–15] Contemporary Maple/Mathematica quadrature typically limited practically to ~100 digits; newer methods reach ~1000 digits in seconds to minutes on 2004 personal computers, amenable to parallelization. Tanh-sinh + PSLQ for C(a); (7.e) empirically identified; (21) verified >2000 decimal digits, (7.g) 1000 digits. Klein's square and cube distance formulas verified by Monte Carlo; sample size not given.

[p. 15–19] Direct R_1(1,1) computation yielded only 3 reliable digits (0.693...); R_1(2,2) depth 20000 gave 2 digits. Hypergeometric computation gave R(2)=0.974990988798722096719900334529...; divided by sqrt(2), ISC recognized π/2-log(1+sqrt(2)). Visualize sqrt(n)t_n in complex plane, color odd/even blue/red; Fig. 2 shows circular/point attractors; Fig. 3 four interlaced oscillatory curves (log10 iteration axis); Fig. 4 toroidal period-three structure. (25) discovered by experiment and verified by recurrence and initial values in Maple.

[p. 20–22] Continued fractions expose coincidences (9.a). Using (27)–(30) with tanh-sinh quadrature gives π_2 =
0.392699081698724154807830422909937860524645434187231595926812...
whereas π/8 =
0.392699081698724154807830422909937860524646174921888227621868...
The difference is ~7.407*10^(-43), provably nonzero. CAS evaluation of I_8 was initially mistaken for a software bug, but exact volume argument shows genuine drop.

[p. 23] Kanada computed π to >1 trillion decimal and >1 trillion hexadecimal digits. Two different arctangent-based formulas gave hex digits at position 1,000,000,000,001: B4466E8D21 5388C4E014. Independent BBP direct digit extraction matched exactly. Independent algorithms strengthen evidence against hardware/software bugs.

[p. 24] Tested (5.a) and y_n through 1,000,000 hexadecimal digits, zero disagreements; heuristic error bound above. No runtime stated.

## Remarks

[p. 7–10] Nonbinary degree-1 exclusion leaves other individual-digit schemes possible. Normality of π, e, γ, log 2, sqrt(2) in any base was unproved as of the paper; (5.a) and log 2 recurrence provide targets for equidistribution proofs. Explicit family (13) provides a tractable case.

[p. 12–15] Open: general proof of (19); no known approach from (18); rigorous convergence guarantees for tanh-sinh in general; irrationality of G; generalizations of (7.e); (21) and (7.g); higher-dimensional cube distance closed forms.

[p. 16–19] Seek direct proof of (23); nontrivial off-diagonal closed form for R(a,b); complex continued-fraction dynamics and generalizations (see [23]).

[p. 19–24] High precision alone is insufficient to identify an exact identity. Use independent computational formulations, analyze structural reasons for coincidences (continued fractions, Parseval, explicit threshold), and distinguish heuristic/probabilistic evidence from proof. Further test the π digit recurrence to lower heuristic probability of mismatch; a rigorous proof, or disproof, remains unknown in the paper. Authors raise the possibility of experimentally accessible but formally irreducible truths.

[p. 25–26] [omitted: figures 6–7, photographs of mathematical visualization environments, p. 25.] Authors discuss Chaitin's argument that an explanatory theory should be simpler than the data it explains [24]; experiments may furnish evidence where proof is unavailable.

## Cites

[p. 26–28] References used for mathematical arguments and computations (numbers as in source):

- [1] Abramowitz & Stegun 1970: Taylor expansion of log cos, p. 75.
- [2] Ahmed 2002: integral problem motivating C(a).
- [3] Atkinson 1989: Euler–Maclaurin, p. 180.
- [5] Bailey 2003: BBP formula compendium.
- [6] Bailey 2005: hot-spot proof for α constants.
- [7] Bailey, Borwein, Kapoor & Weisstein 2004: experimental problems, expected distances.
- [8] Bailey, Borwein & Plouffe 1997: BBP arbitrary digit method and identities.
- [9] Bailey & Broadhurst 1999: 50,000-digit relation computation.
- [10] Bailey & Broadhurst 2000: parallel PSLQ and variants.
- [11] Bailey & Crandall 2001: normality recurrence; π digit-error analysis.
- [12] Bailey & Crandall 2004: explicit normal/transcendental family.
- [13] Bailey & Li 2004: high-precision quadrature comparison.
- [14] Bailey & Robins 2004: parallel high-precision quadrature.
- [15] Borwein & Bailey 2004: knot volume proof Ch. 2 Prob. 34, §§3.8,4.3 normality/π errors; pp. 90–91 tetrahedron integral.
- [16] Borwein, Bailey & Girgensohn 2004: quadrature p. 312; formula 1.11.70; Ch. 2 false integral identities.
- [17] Borwein & Crandall 2004: AGM fraction, complex parameters.
- [18] Borwein, Crandall, Borwein & Mayer 2005: recurrence dynamics and hypergeometric parametrization.
- [19] Borwein, Crandall & Fee 2004: AGM fraction, real parameters and diagonal integral.
- [20] Borwein, Borwein & Galway 2004: Machin-type BBP exclusions.
- [21] Borwein & Bradley 2005: Euler sum identities, multiple-integral proof.
- [22] Borwein, Bradley, Broadhurst & Lisonek 2001: multiple polylogarithms, Hölder convolution.
- [23] Borwein & Luke 2004: generalized AGM fraction dynamics, divergence.
- [24] Chaitin 2004: irreducibility and limits of explanation.
- [25] Damgard, Landrock & Pomerance 1993: average-case error estimates for strong probable-prime test.
- [26] Ferguson, Bailey & Arno 1999: PSLQ algorithm.
- [28] Kuipers & Niederreiter 1974: normality criterion p. 77.
