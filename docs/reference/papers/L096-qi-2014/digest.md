L096 | pp 1-15 of 15 | done

# Integral representations and complete monotonicity related to the remainder of Burnside's formula for the gamma function

## Results
[p. 4–5]

**Theorem 1.1.** The Burnside remainder b(x) and variant remainder w(x) satisfy:

1. For x > -1/2:
(1.28) b(x) = w(x)/(12x) = int_0^inf (1-e^t/(2t)+1/(e^(2t)-1)) e^(-2(x+1)t)/t dt.
-b(x) = -w(x)/(12x) is completely monotonic on (-1/2,inf). [note: the quotient at x=0 requires interpretation; the paper states this domain as printed; see (2.1).]

2. For x > 0:
(1.29) xb(x)+1/24 = (w(x)+1/2)/12 = (1/2) int_0^inf f_1(t)e^(-(2x+1)t)/(t^3(e^(2t)-1)^2) dt,
and this function is completely monotonic on (0,inf), where
(1.30) f_1(t) = (t+2)e^(4t)-2t(2t+1)e^(3t)-2(t+2)e^(2t)+2te^t+t+2
is absolutely monotonic on (0,inf). [note: the factor in (1.29) differs from the integration-by-parts calculation on p. 8; see (2.b).]

3. For x > 0:
(1.31) 1/6-x/3-8x^2 b(x) = (2/3)(1/4-x/2-xw(x)) = int_0^inf f_2(t)e^(-(2x+1)t)/(t^4(e^(2t)-1)^3) dt,
and this function is completely monotonic on (0,inf), where
(1.32) f_2(t) = (t^2+4t+6)e^(6t)-4t(2t^2+2t+1)e^(5t)-3(t^2+4t+6)e^(4t)-8t(t^2-t-1)e^(3t)+3(t^2+4t+6)e^(2t)-4te^t-t^2-4t-6
is absolutely monotonic on (0,inf).

4. For x > 0:
(1.33) 16x^3 b(x)+(2/3)x^2-x/3+23/180 = (4/3)(x^2 w(x)+x^2/2-x/4+23/240) = int_0^inf f_3(t)e^(-(2x+1)t)/(t^5(e^(2t)-1)^4) dt,
and this function is completely monotonic on (0,inf), where
(1.34) f_3(t) = (t^3+6t^2+18t+24)e^(8t)-4t(4t^3+6t^2+6t+3)e^(7t)-4(t^3+6t^2+18t+24)e^(6t)-4t(16t^3-12t-9)e^(5t)+6(t^3+6t^2+18t+24)e^(4t)-4t(4t^3-6t^2+6t+9)e^(3t)-4(t^3+6t^2+18t+24)e^(2t)+12te^t+t^3+6t^2+18t+24
is absolutely monotonic on (0,inf).

5. For x > -1/2:
(1.35) (2x+1)b(x)+1/12 = int_0^inf h_1(t)e^(-(2x+1)t)/((e^(2t)-1)^2 t^3) dt,
and this function is completely monotonic on (-1/2,inf), where
(1.36) h_1(t) = e^(4t)-t(t+1)e^(3t)-2e^(2t)-t(t-1)e^t+1
is absolutely monotonic on (0,inf).

[p. 6]

6. For x > -1/2:
(1.37) -(x+1)b(x)-1/24 = (1/4) int_0^inf h_2(t)e^(-(2x+1)t)/(t^3(e^(2t)-1)^2) dt,
and this function is completely monotonic on (-1/2,inf), where
(1.38) h_2(t) = e^(4t)(t-2)+2e^(3t)t-2e^(2t)(t-2)+2e^t t(2t-1)+t-2
is absolutely monotonic on (0,inf).

7. For x > -1/2:
(1.39) -(x+1)^2 b(x)-x/24-1/16 = (1/8) int_0^inf h_3(t)e^(-(2x+1)t)/((e^(2t)-1)^3 t^4) dt,
and this function is completely monotonic on (-1/2,inf), where
(1.40) h_3(t) = e^(6t)(t^2-4t+6)-4e^(5t)t-3e^(4t)(t^2-4t+6)-8e^(3t)(t^2+t-1)t+3e^(2t)(t^2-4t+6)-4e^t(2t^2-2t+1)t-t^2+4t-6
is absolutely monotonic on (0,inf).

8. For x > -1/2:
(1.41) -(x+1)^3 b(x)-x^2/24-5x/48-203/2880 = int_0^inf h_4(t)e^(-(2x+1)t)/((e^(2t)-1)^4 t^5) dt,
and this function is completely monotonic on (-1/2,inf), where
(1.42) h_4(t) = e^(8t)(t^3-6t^2+18t-24)+12e^(7t)t-4e^(6t)(t^3-6t^2+18t-24)+4e^(5t)(4t^3+6t^2+6t-9)t+6e^(4t)(t^3-6t^2+18t-24)+4e^(3t)(16t^3-12t+9)t-4e^(2t)(t^3-6t^2+18t-24)+4e^t(4t^3-6t^2+6t-3)t+t^3-6t^2+18t-24
is absolutely monotonic on (0,inf). [note: (1.41) has no prefactor, but the calculation on p. 11 gives a different factor; see (2.g).]

**Theorem 1.2.** The functions
- (Γ(x+1)/sqrt(2π) (e/(x+1/2))^(x+1/2))^x,
- (sqrt(2π)/Γ(x+1) ((x+1/2)/e)^(x+1/2))^(8x^2) e^(-x/3),
- (Γ(x+1)/sqrt(2π) (e/(x+1/2))^(x+1/2))^(16x^3) e^(x(2x-1)/3)

are logarithmically completely monotonic on (0,inf).

[p. 6–7] The functions
- sqrt(2π)/Γ(x+1) ((x+1/2)/e)^(x+1/2),
- (Γ(x+1)/sqrt(2π) (e/(x+1/2))^(x+1/2))^(2x+1),
- (sqrt(2π)/Γ(x+1) ((x+1/2)/e)^(x+1/2))^(x+1),
- (sqrt(2π)/Γ(x+1) ((x+1/2)/e)^(x+1/2))^((x+1)^2) e^(-x/24),
- (sqrt(2π)/Γ(x+1) ((x+1/2)/e)^(x+1/2))^((x+1)^3) e^(-(2x+5)/48)

are logarithmically completely monotonic on (-1/2,inf). [note: the last exponent is as printed; it does not match the nonconstant polynomial subtracted in (1.41).]

## Notation
[p. 1]

- Completely monotonic: f has derivatives of all orders on I and (-1)^n f^(n)(x) >= 0 for all x in I, integers n >= 0.
- Absolutely monotonic: f has derivatives of all orders on I and f^(n)(x) >= 0 for all x in I, integers n >= 0.
- Logarithmically completely monotonic: positive f has derivatives of all orders on I subset R and (-1)^k (log f)^(k)(x) >= 0 for all k in N (positive integers) and x in I.
(1.1) Γ(x) = int_0^inf t^(x-1)e^(-t) dt, x > 0.
- ψ(x) = Γ'(x)/Γ(x); ψ^(k)(x), k in N, are polygamma functions.
(1.2) log Γ(x) = (x-1/2)log x-x+log sqrt(2π)+θ(x), x > 0 (Binet [17, p. 11]).
(1.3) θ(x) = int_0^inf (1/(e^t-1)-1/t+1/2)e^(-xt)/t dt.

[p. 2] Background definitions and cited results:
(1.4) f_(p,q,r)(x) = r(θ(px)-qθ(x)), x > 0, p > 0, q in R, r != 0. Complete monotonicity of these functions and star-shaped/subadditive properties of θ were studied in [4,5,12].
(1.5) ψ(x) = log x-1/(2x)-2 int_0^inf t/((t^2+x^2)(e^(2πt)-1)) dt, x > 0.
(1.6) ψ(x+1/2) = log x+2 int_0^inf t/((t^2+4x^2)(e^(πt)+1)) dt, x > 0 ([6, p. 892], [17, p. 17]).
(1.7) Λ_(p,q)(x) = λ(px)-qλ(x); Φ_(p,q)(x) = φ(px)-qφ(x), x > 0, p > 0, q in R.
(1.8) λ(x) = int_0^inf t/((t^2+x^2)(e^(2πt)-1)) dt; φ(x) = int_0^inf t/((t^2+4x^2)(e^(πt)+1)) dt.
[38,39] give sufficient conditions on (0,inf):
- Λ_(p,q) positive and decreasing: q <= 0; or 0 < p < 1 and pq <= 1; or 0 < q = 1/p^2 <= 1.
- Λ_(p,q) negative and increasing: p >= 1 and pq >= 1; or 1/p^2 = q >= 1.
- Φ_(p,q) positive and decreasing: p >= 1 and q <= 0; or 0 < p < 1 and q <= 1; or p^2 q < 1 and q(p^2-1)((1+3q)p^2-4) <= 0; or p^2 q = 1 and 0 < q <= 1.
- Φ_(p,q) negative and increasing: 4 <= p^2(1+3q) <= 1+3q; or p > 1 and q >= 1.
[note: p=q=1 gives Λ=Φ=0 in (1.7), despite some of the stated strict sign conditions.]
(1.9) Γ(x+1) = sqrt(2πx)(x/e)^x e^(θ(x)).
(1.10) n! ~ sqrt(2πn)(n/e)^n, n -> inf.
θ is also called Stirling's remainder.
(1.11) F_α(x) = e^x Γ(x+1)/(x^x sqrt(2πx) e^(ψ'(x+α)/12)).

[p. 3] [21,22,41]: F_α logarithmically completely monotonic on (0,inf) iff α >= 1/2; 1/F_α so iff α=0. Consequently [41, Cor. 2.1]:
(1.12) exp(ψ'(x+1/2)/12) < e^x Γ(x+1)/(x^x sqrt(2πx)) < exp(ψ'(x)/12).
[20]:
(1.13) n! ~ (n^n/e^n)sqrt(2πn) exp(ψ'(n+1/2)/12), n -> inf, is most accurate among
(1.14) n! ~ (n^n/e^n)sqrt(2πn) exp(ψ'(n+a)/12), a in R.
(1.15) Γ(x+1) ~ sqrt(2π)x^(x+1/2) exp(ψ'(x+1/2)/12-x+1/(240x^3)-11/(6720x^5)+107/(80640x^7)-2911/(1520640x^9)+...), x -> inf.
(1.16) exp(1/(240x^3)-11/(6720x^5)) < e^x Γ(x+1)/(x^x sqrt(2πx) exp(ψ'(x+1/2)/12)) < exp(1/(240x^3)), every integer x >= 1.
(1.17) g_α(x) = e^x Γ(x+1)/(x+α)^(x+α), α in R, x in (max{0,-α},inf). [11,13]: g_α logarithmically completely monotonic iff α >= 1; 1/g_α iff α <= 1/2.
[2, Thm. 1]:
(1.18) (x-1/2)(log(x-1/2)-1)+log sqrt(2π)-1/(24(x-1)) <= log Γ(x) <= (x-1/2)(log(x-1/2)-1)+log sqrt(2π)-1/(24(sqrt(x^2+x+1/2)-1/2)), x > 1.
(1.19) exp(-1/(24x)) < e^(x+1/2) Γ(x+1)/(sqrt(2π)(x+1/2)^(x+1/2)) <= exp(-1/(24(sqrt(x^2+3x+5/2)-1/2))), x > 0 (paper's rewriting of (1.18)).
(1.20) H(x) = e^(x+1/(24(x+1/2))) Γ(x+1)/(x+1/2)^(x+1/2), logarithmically completely monotonic on (0,inf) [41, Thm. 2.3].

[p. 4]
(1.21) α_1 < e^(x+1/(24(x+1/2))) Γ(x+1)/(x+1/2)^(x+1/2) <= α_2 holds for x > 0 iff α_1 <= sqrt(2π/e) and α_2 >= sqrt(2)e^(1/12) [41, Cor. 2.4]. Its lower bound is stronger than (1.19); for x >= 1 its upper bound is weaker. [15, Thm. 2] is weaker than (1.21).
(1.22) H_λ(x) = e^(x+1/(24(x+λ))) Γ(x+1)/(x+1/2)^(x+1/2). [35] obtains some necessary and sufficient conditions on λ >= 0 for logarithmic complete monotonicity on (0,inf).
(1.23) Γ(x+1) = sqrt(2πx)(x/e)^x e^(ϑ(x)/(12x)), x > 0; ϑ(x) is the variant remainder of Stirling's formula.
[42]: ϑ strictly increasing on [1,inf). [19]: strictly decreasing on (0,β), strictly increasing on (β,inf), β=0.34142... the unique positive real satisfying
(1.24) log Γ(β+1)+βψ(β+1)-log sqrt(2π)-2β log β+β=0.
For x > -1/2:
(1.25) Γ(x+1) = sqrt(2π)((x+1/2)/e)^(x+1/2)e^(b(x)).
(1.26) Γ(x+1) = sqrt(2π)((x+1/2)/e)^(x+1/2)e^(w(x)/(12x)).
b and w are Burnside's remainder and variant remainder, respectively. [note: (1.26) is written for x > -1/2 including x=0; the quotient is undefined there without a limiting interpretation.]
(1.27) n! ~ sqrt(2π)((n+1/2)/e)^(n+1/2), n -> inf [3].
[43]: -b(x), xb(x)+1/24, w(x)+1/2 completely monotonic on (1/2,inf). The first also follows from logarithmic complete monotonicity of 1/g_α on (0,inf) at α=1/2. Theorem 1.1 extends/generalizes these results.

## Proofs
[p. 7]

### Theorem 1.1(1)
(2.1) w(x) = 12xb(x) = 12x(log Γ(x+1)-(1/2)log(2π)-(x+1/2)log(x+1/2)+x+1/2).
(2.2) b(x) = w(x)/(12x) = (1/2)((2x+1)log(1+1/(2x+1))-1)+θ(x+1).
(2.3) x^2 log(1+1/x)-x+1/2 = int_0^inf (2-(t^2+2t+2)e^(-t)) e^(-xt)/t^3 dt, x > 0 [40, pp. 322–323, Entry 46].
- (2.1) <= (1.25), (1.26).
- log Γ(x+1) = (x+1/2)log(x+1)-x-1+log sqrt(2π)+θ(x+1) <= (1.2).
- (2.2) <= substitution in (2.1).
- b(x) = (1/(2(2x+1)))(int_0^inf (2-(t^2+2t+2)e^(-t))e^(-(2x+1)t)/t^3 dt-1/2)+θ(x+1) <= (2.2), (2.3) at 2x+1 > 0.
- Integrand factor (2-(t^2+2t+2)e^(-t))/t^3 = d/dt [e^(-t)(1+t-e^t)/t^2] <= differentiation.
- b(x) = (1/2) int_0^inf (1+t-e^t)e^(-2(x+1)t)/t^2 dt+θ(x+1) <= integration by parts; boundary term [e^(-t)(1+t-e^t)e^(-(2x+1)t)/t^2]_(0..inf) cancels -1/2.
- θ(x+1) = int_0^inf (1/(e^(2t)-1)-1/(2t)+1/2)e^(-2(x+1)t)/t dt <= (1.3), change of variable.
- (1.28) <= add integrands; e^(-2(x+1)t)=e^(-t)e^(-(2x+1)t).
- (2.a) 1-e^t/(2t)+1/(e^(2t)-1) = -e^t(e^(2t)-2te^t-1)/(2t(e^(2t)-1)) < 0 for t>0 <= algebra and kernel sign.
- -b completely monotonic on (-1/2,inf) <= (1.28), (2.a), Laplace kernel.

[p. 8]

### Theorem 1.1(2)–(4)
Repeated integration by parts (x>0):
- (2.b) -xb(x) = (1/2) int_0^inf (1-e^t/(2t)+1/(e^(2t)-1))(e^(-2t)/t)(d/dt e^(-2xt)) dt = (1/2)(1/12-int_0^inf e^(-t) f_1(t)e^(-2xt)/(2t^3(e^(2t)-1)^2) dt) <= (1.28), integration by parts.
- (2.c) -xb(x) = (1/2)(1/12+(1/(4x)) int_0^inf e^(-t) f_1(t)(d/dt e^(-2xt))/(t^3(e^(2t)-1)^2) dt) = (1/2)(1/12+(1/(4x))(-1/6+int_0^inf e^(-t) f_2(t)e^(-2xt)/(t^4(e^(2t)-1)^3) dt)) <= (2.b), integration by parts.
- (2.d) -xb(x) = (1/2)(1/12+(1/(4x))(-1/6-(1/(2x)) int_0^inf e^(-t) f_2(t)(d/dt e^(-2xt))/(t^4(e^(2t)-1)^3) dt)) = (1/2)(1/12+(1/(4x))(-1/6-(1/(2x))(-23/180+int_0^inf e^(-t) f_3(t)e^(-2xt)/(t^5(e^(2t)-1)^4) dt))) <= (2.c), integration by parts.
- (1.29), (1.31), (1.33) are the asserted representations from these steps. [note: (2.b) gives a prefactor 1/4 for the integral in (1.29), not the printed 1/2. The theorem is retained as printed.]

Absolute monotonicity of f_1: the source computes the following derivatives; all arrows in this chain are limits as t -> 0.
- f_1'(t) = e^(4t)(4t+9)-2e^(3t)(6t^2+7t+1)-2e^(2t)(2t+5)+2e^t(t+1)+1 -> 0 <= (1.30).
- f_1''(t) = 2e^t[4e^(3t)(2t+5)-e^(2t)(18t^2+33t+10)-4e^t(t+3)+t+2] = 2e^t f_11(t) -> 0 <= differentiation, definition of f_11.
- f_11'(t) = 4e^(3t)(6t+17)-e^(2t)(36t^2+102t+53)-4e^t(t+4)+1 -> 0 <= differentiation.
- f_11''(t) = 4e^t[3e^(2t)(6t+19)-e^t(18t^2+69t+52)-t-5] = 4e^t f_12(t) -> 0 <= differentiation, definition of f_12.
- f_12'(t) = 12e^(2t)(3t+11)-e^t(18t^2+105t+121)-1 -> 10 <= differentiation.
- f_12''(t) = e^t[12e^t(6t+25)-18t^2-141t-226] = e^t f_13(t) -> 74 <= differentiation, definition of f_13.
- f_13'(t) = 3[4e^t(6t+31)-12t-47] -> 231 <= differentiation.
- f_13''(t) = 12[e^t(6t+37)-3] -> 408 <= differentiation.
- f_13'''(t) = 12e^t(6t+43) <= differentiation; absolutely monotonic on (0,inf).
- f_1 absolutely monotonic on (0,inf) <= nonnegative limits at zero and terminal derivative, successively integrating back through the chain; products of finitely many absolutely monotonic functions are absolutely monotonic.
- xb(x)+1/24 completely monotonic on (0,inf) <= nonnegative kernel in (2.b)/(1.29).

[p. 9] Absolute monotonicity of f_2; arrows again denote t -> 0:
- f_2'(t) = e^(6t)(6t^2+26t+40)-4e^(5t)(10t^3+16t^2+9t+1)-6e^(4t)(2t^2+9t+14)-e^(3t)(24t^3-40t-8)+6e^(2t)(t^2+5t+8)-4e^t(t+1)-2(t+2) -> 0 <= (1.32).
- f_2''(t) = 2[e^(6t)(18t^2+84t+133)-2e^(5t)(50t^3+110t^2+77t+14)-3e^(4t)(8t^2+40t+65)-4e^(3t)(9t^3+9t^2-15t-8)+e^(2t)(6t^2+36t+63)-2e^t(t+2)-1] -> 0 <= differentiation.
- f_2'''(t) = 4e^t[9e^(5t)(6t^2+30t+49)-e^(4t)(250t^3+700t^2+605t+147)-6e^(3t)(8t^2+44t+75)-6e^(2t)(9t^3+18t^2-9t-13)+e^t(6t^2+42t+81)-t-3] = 4e^t f_21(t) -> 0 <= differentiation, definition of f_21.
- f_21'(t) = 9e^(5t)(30t^2+162t+275)-e^(4t)(1000t^3+3550t^2+3820t+1193)-6e^(3t)(24t^2+148t+269)-6e^(2t)(18t^3+63t^2+18t-35)+3e^t(2t^2+18t+41)-1 -> 0 <= differentiation.
- f_21''(t) = e^t[9e^(4t)(150t^2+870t+1537)-4e^(3t)(1000t^3+4300t^2+5595t+2148)-6e^(2t)(72t^2+492t+955)-12e^t(18t^3+90t^2+81t-26)+6t^2+66t+177] = e^t f_22(t) -> 0 <= differentiation, definition of f_22.
- f_22'(t) = 2[9e^(4t)(300t^2+1890t+3509)-2e^(3t)(3000t^3+15900t^2+25385t+12039)-6e^(2t)(72t^2+564t+1201)-6e^t(18t^3+144t^2+261t+55)+6t+33] -> 0 <= differentiation.
- f_22''(t) = 4[9e^(4t)(600t^2+4080t+7963)-e^(3t)(9000t^3+56700t^2+107955t+61502)-6e^(2t)(72t^2+636t+1483)-3e^t(18t^3+198t^2+549t+316)+3] -> 1288 <= differentiation.
- f_22'''(t) = 12e^t[12e^(3t)(600t^2+4380t+8983)-e^(2t)(9000t^3+65700t^2+145755t+97487)-4e^t(72t^2+708t+1801)-18t^3-252t^2-945t-865] = 12e^t f_23(t) -> 26880 <= differentiation, definition of f_23.
- f_23'(t) = 36e^(3t)(600t^2+4780t+10443)-e^(2t)(18000t^3+158400t^2+422910t+340729)-4e^t(72t^2+852t+2509)-9(6t^2+56t+105) -> 24238 <= differentiation [pp. 9–10].

[p. 10]
- f_23''(t) = 4[9e^(3t)(1800t^2+15540t+36109)-e^(2t)(9000t^3+92700t^2+290655t+276092)-e^t(72t^2+996t+3361)-9(3t+14)] -> 181608 <= differentiation.
- f_23'''(t) = 4[81e^(3t)(600t^2+5580t+13763)-e^(2t)(18000t^3+212400t^2+766710t+842839)-e^t(72t^2+1140t+4357)-27] -> 1070320 <= differentiation.
- f_23^(4)(t) = 4e^t[243e^(2t)(600t^2+5980t+15623)-4e^t(9000t^3+119700t^2+489555t+613097)-72t^2-1284t-5497] = 4e^t f_24(t) -> 5354016 <= differentiation, definition of f_24.
- f_24'(t) = 2[243e^(2t)(600t^2+6580t+18613)-2e^t(9000t^3+146700t^2+728955t+1102652)-72t-642] -> 4634026 <= differentiation.
- f_24''(t) = 4[243e^(2t)(600t^2+7180t+21903)-e^t(9000t^3+173700t^2+1022355t+1831607)-36] -> 13963144 <= differentiation.
- f_24'''(t) = 4e^t[486e^t(600t^2+7780t+25493)-9000t^3-200700t^2-1369755t-2853962] = 4e^t f_25(t) -> 38142544 <= differentiation, definition of f_25.
- f_25'(t) = 9[54e^t(600t^2+8980t+33273)-5(600t^2+8920t+30439)] -> 14800923 <= differentiation.
- f_25''(t) = 18[27e^t(600t^2+10180t+42253)-100(30t+223)] -> 20133558 <= differentiation.
- f_25'''(t) = 54[9e^t(600t^2+11380t+52433)-1000] -> 25428438 <= differentiation.
- f_25^(4)(t) = 486e^t(600t^2+12580t+63813) <= differentiation; absolutely monotonic on (0,inf).
- f_2 absolutely monotonic on (0,inf) <= same backward argument as f_1 (nonnegative limits and product closure).
- 1/6-x/3-8x^2 b(x) completely monotonic on (0,inf) <= (1.31), f_2 absolutely monotonic.
- f_3 absolutely monotonic on (0,inf) <= by similar arguments to f_1 and f_2 (author does not exhibit derivative chain).
- 16x^3 b(x)+(2/3)x^2-x/3+23/180 completely monotonic on (0,inf) <= (1.33), f_3 absolutely monotonic.

### Theorem 1.1(5)
[p. 10–11]
- (2.e) -(2x+1)b(x) = int_0^inf (1-e^t/(2t)+1/(e^(2t)-1))(e^(-t)/t)(d/dt e^(-(2x+1)t)) dt = 1/12-int_0^inf h_1(t)e^(-(2x+1)t)/((e^(2t)-1)^2 t^3) dt <= (1.28), integration by parts.
- h_1 absolutely monotonic on (0,inf) <= same verification as f_1, f_2 (not expanded in paper).
- (2x+1)b(x)+1/12 completely monotonic on (-1/2,inf) <= (2.e), (1.35), h_1 absolutely monotonic.

### Theorem 1.1(6)–(8)
[p. 11]
- (2.f) -2(x+1)b(x) = int_0^inf (1-e^t/(2t)+1/(e^(2t)-1))(1/t)(d/dt e^(-2(x+1)t)) dt = 1/12+(1/2) int_0^inf e^t h_2(t)e^(-2(x+1)t)/(t^3(e^(2t)-1)^2) dt <= (1.28), integration by parts.
- -2(x+1)b(x) = 1/12-(1/(4(x+1))) int_0^inf e^t h_2(t)(d/dt e^(-2(x+1)t))/(t^3(e^(2t)-1)^2) dt = 1/12-(1/(4(x+1)))(-1/6-int_0^inf e^t h_3(t)e^(-2(x+1)t)/((e^(2t)-1)^3 t^4) dt) <= (2.f), integration by parts.
- (2.g) -2(x+1)b(x) = 1/12-(1/(4(x+1)))(-1/6+(1/(2(x+1))) int_0^inf e^t h_3(t)(d/dt e^(-2(x+1)t))/((e^(2t)-1)^3 t^4) dt) = 1/12-(1/(4(x+1)))(-1/6+(1/(2(x+1)))(-23/180-int_0^inf e^t h_4(t)e^(-2(x+1)t)/((e^(2t)-1)^4 t^5) dt)) <= further integration by parts.
- (1.37), (1.39), (1.41) are the asserted representations. [note: (2.g) gives a prefactor 1/16 for the integral in (1.41), not the printed 1. The theorem is retained as printed.]
- h_2,h_3,h_4 absolutely monotonic on (0,inf) <= by similar arguments to f_1, f_2 (author supplies no derivative chains).
- -(x+1)b(x)-1/24, -(x+1)^2 b(x)-x/24-1/16, -(x+1)^3 b(x)-x^2/24-5x/48-203/2880 completely monotonic on (-1/2,inf) <= corresponding nonnegative kernels.

### Theorem 1.2
[p. 11]
- Logarithmic complete monotonicity of the listed positive functions <= reformulation of the functions involving b in Theorem 1.1 via (1.25). The paper gives no further proof. [note: the logarithm of the last function printed in Theorem 1.2 is -(x+1)^3 b(x)-(2x+5)/48, whereas the nonconstant terms subtracted in Theorem 1.1(8) are x^2/24+5x/48. Thus the stated reformulation does not directly give this last claim.]

## Computations
[p. 8–10, 12–13]
Exact differentiation and evaluation at t=0 of f_1, f_2 and auxiliary functions (ranges t>0, limits t->0; see proof chains); exact differentiation and limiting calculation for F in Remark 3.5. No computational search, runtime, software or independent numerical experiment reported. The comparisons e^(7/12)=1.79... and sqrt(π)=1.77... are used in Remark 3.4; β=0.34142... in (1.24) is cited from [19].

## Remarks
[p. 11]

**Remark 3.1.** Bernstein–Widder theorem [18,40,44]: f completely monotonic on (0,inf) iff f is Laplace transform of some nonnegative measure μ:
(3.1) f(x) = int_0^inf e^(-xt) dμ(t),
where μ(t) is non-decreasing and the integral converges for 0<x<inf. Every logarithmically completely monotonic function is completely monotonic, but not conversely [1,7,28,29,40].

**Remark 3.2.** Theorem 1.2's monotonicity gives double inequalities bounding
(3.2) Γ(x+1)/sqrt(2π) (e/(x+1/2))^(x+1/2)
or its reciprocal on (0,inf) and (-1/2,inf); these would be better than (1.19) and (1.21). No explicit new bounds are given.

[p. 12]

**Remark 3.3.** 
- sqrt(x)(x/e)^x e^(ϑ(x)/(12x)) = ((x+1/2)/e)^(x+1/2)e^(w(x)/(12x)) <= (1.23), (1.26).
(3.3) ϑ(x) = w(x)-6x+12x(x+1/2)log(1+1/(2x)).
(3.4) θ(x) = b(x)+(x+1/2)log(1+1/(2x))-1/2.
- (3.3), (3.4) <= take logarithms, use ϑ(x)=12xθ(x), w(x)=12xb(x).
- Combining with Theorem 1.1 yields complete monotonicity of some functions related to θ and ϑ, and double inequalities for
(3.5) e^x Γ(x+1)/(x^x sqrt(2πx))
or its reciprocal on (0,inf). No specific additional functions or bounds are given here.

**Remark 3.4.** [14, Thm. 1.2]:
(3.6) Γ(x+1) < sqrt(2π)((x+1/2)/e)^(x+1/2)[1-k/(24x)+(k^2/1152+k/48)/x^2]^(1/k),
valid for x >= m_1 and every positive integer k, m_1 >= 0 depending on k.
- To compare upper bound (1.21) with (3.6), consider
(3.7) e^(7/12)/sqrt(π) <= e^(1/(24(x+1/2)))[1-k/(24x)+(k^2/1152+k/48)/x^2]^(1/k).
- x -> inf yields e^(7/12)=1.79... <= sqrt(π)=1.77..., contradiction <= (3.7).
- Therefore (3.6) is better than the upper bound in (1.21) when x sufficiently large.
[16, Thm. 1.2]:
(3.8) Γ(x+1) < sqrt(2πx)(x/e)^x(1+k/(12x)+k^2/(288x^2))^(1/k)
for x >= m_1 and 1 <= k <= 5, reversed for x >= m_2 and k >= 6, with m_1,m_2 depending on k. Because (3.6) and (3.8) derive from an asymptotic approximation of Γ(x+1), they may be more accurate for sufficiently large x, but not (possibly invalid) close to zero.

**Remark 3.5.**
(3.9) F(x) = 1+4x-8x(x+1/2)log(1+1/(2x)).
(3.10) G(x) = (x+1/2)log(1+1/(2x))-1/2.
F(x)=1-8xG(x). Claim: F and G completely monotonic on (0,inf).

[p. 13] Proof:
- F'(x) = 4[2-(4x+1)log(1+1/(2x))] <= (3.9).
- F''(x) = 4(4x+1)/(x(2x+1))-16log(1+1/(2x)) <= differentiation.
- (3.a) F'''(x) = -4/(x^2(2x+1)^2) <= differentiation.
- lim_(x->inf) F''(x) = 0 <= its expression.
- F'(x) = 4[2-2log((1+1/(2x))^(2x))-log(1+1/(2x))] -> 4(2-2log e-0)=0 as x->inf <= limit.
- F(x)=1-2log((1+1/(2x))^(2x))+8x^2[1/(2x)-log(1+1/(2x))] -> 1-2log e+2 lim_(u->0+) (u-log(1+u))/u^2=0, x->inf, u=1/(2x).
- F(x)>0, F'(x)<0, F''(x)>0 <= limits at infinity and, as printed, F'''(x)>0 on (0,inf). [note: the printed sign F'''>0 contradicts (3.a), which gives F'''<0.]
- -F''' completely monotonic on (0,inf) <= (3.a), complete monotonicity of 1/x and 1/(1+2x), closure under finite products.
- F completely monotonic on (0,inf) <= preceding steps.
- G completely monotonic on (0,inf) <= author says straightforward verification; details not supplied.

## Cites
[p. 13–15; numbers as in paper; only references used for retained results, formulas and arguments]

[1] Berg 2004: logarithmic complete monotonicity implies complete monotonicity (Remark 3.1).
[2] Bukac, Burić, Elezović 2011: Thm. 1, (1.18)–(1.19).
[3] Burnside 1917: asymptotic (1.27).
[4] Chen, Qi 2005; [5] Chen, Qi, Srivastava 2010 (Sec. 5); [12] Guo, Qi 2009: complete monotonicity of (1.4) and star-shaped/subadditive properties of θ.
[6] Gradshteyn, Ryzhik 2000, p. 892: digamma integrals (1.5)–(1.6).
[7] Guo, Qi 2010: logarithmic complete monotonicity implies complete monotonicity.
[11] Guo 2006; [13] Guo, Qi, Srivastava 2007: conditions for g_α and its reciprocal.
[14] Lu 2014: Thm. 1.2, (3.6).
[15] Lu 2014 (in press in source): Thm. 2, weaker bound than (1.21).
[16] Lu, Wang 2013: Thm. 1.2, (3.8).
[17] Magnus, Oberhettinger, Soni 1966: Binet formula p. 11, digamma integrals p. 17.
[18] Mitrinović, Pečarić, Fink 1993: Bernstein–Widder theorem.
[19] Mortici 2011: ϑ monotonicity and β, (1.24).
[20] Mortici, Qi, arXiv:1312.5881: (1.13)–(1.16).
[21] Qi 2014 (in press); [22] Qi, arXiv:1307.5407; [41] Şevli, Batır 2011: conditions for F_α and reciprocal; [41, Cor. 2.1, Thm. 2.3, Cor. 2.4]: (1.12), (1.20), (1.21).
[28] Qi, Chen 2004; [29] Qi, Guo 2004: logarithmic complete monotonicity implies complete monotonicity.
[35] Qi, Luo 2014 (in press): conditions on λ in (1.22).
[38] Qi, Niu, Guo 2007; [39] Qi, Niu, Guo 2005: sign and monotonicity of Λ_(p,q), Φ_(p,q) as reported on p. 2.
[40] Schilling, Song, Vondraček 2012 (2nd ed.): pp. 322–323, Entry 46, (2.3); Bernstein–Widder theorem and implication of logarithmic complete monotonicity.
[42] Shi, Liu, Hu 2006: ϑ strictly increasing on [1,inf).
[43] Shi, Liu, Qu 2010: complete monotonicity of -b, xb+1/24, w+1/2 on (1/2,inf).
[44] Widder 1946: Bernstein–Widder theorem.
