L138 | pp 1-27 of 27 | done

# Explicit zero-free regions for the Riemann zeta-function

## Results

[p. 2] **Theorem 1.1.** There are no zeros of ζ(σ+it) for |t| >= 3 and

(1.5) σ >= 1 - 1/(55.241 (log |t|)^(2/3) (loglog |t|)^(1/3)).

[p. 2] **Theorem 1.2.** For sufficiently large |t|, there are no zeros of ζ(σ+it) with

(1.6) σ >= 1 - 1/(48.1588 (log |t|)^(2/3) (loglog |t|)^(1/3)).

[p. 3] **Theorem 1.3.** There are no zeros of ζ(σ+it) for |t| >= 2 and

(1.7) σ >= 1 - 1/(5.558691 log |t|).

[p. 3] **Theorem 1.4 (Intermediate zero-free region).** There are no zeros of ζ(σ+it) for |t| >= exp(1000) and σ > 1 - 0.05035/h(t) + 0.0349/h(t)^2, where h(t) = (27/164) log |t| + 7.096.

### Comparison and applications

[p. 1] Earlier regions:

(1.1) σ >= 1 - 1/(57.54 (log |t|)^(2/3) (loglog |t|)^(1/3)), |t| >= 3 ([9]).
(1.2) σ >= 1 - 1/(49.13 (log |t|)^(2/3) (loglog |t|)^(1/3)), for sufficiently large |t| ([9]).
(1.3) σ >= 1 - 1/(49.08 (log |t|)^(2/3) (loglog |t|)^(1/3)), for sufficiently large |t| ([19]).
[p. 2]
(1.4) σ >= 1 - 1/(5.573412 log |t|), |t| >= 2 ([18]).
- (1.4) wider than (1.1) for |t| <= exp(10151.5); (1.7) wider than (1.5) for |t| < exp(8928).

[p. 3] [9, Thm. 3], for t >= 1.88*10^14, ζ(σ+it) != 0 if
(1.8) σ >= 1 - (0.04962 - 0.0196/(J(t)+1.15))/(J(t)+0.685+0.155 loglog t),
where here J(t) = (1/6) log t + loglog t + log 3 (different from (6.1)).
- Widest known region at time of paper: RH verified |t| <= 3*10^12; Theorem 1.3 for 3*10^12 < |t| <= exp(64.1); (1.8) for exp(64.1) < |t| <= exp(1000); Theorem 1.4 for exp(1000) < |t| <= exp(52238); Theorem 1.1 thereafter.

[p. 4] §2 applications:
- Prime between n^3 and (n+1)^3 for every n >= exp(exp(32.76)) <= substitute Theorem 1.1 in [4, §4], α = 1/3+10^(-13). Earlier thresholds exp(exp(33.3)) [6], exp(exp(32.892)) [4].
- A region (1.6) with constant c implies π(x)-li(x) << x exp(-d (log x)^(3/5) (loglog x)^(-1/5)), d = (5^6/(2^2*3^4*c^3))^(1/5) <= [21], [8, p. 566]. c = 48.1588 gives d >= 0.2123 (previous 0.2098).

## Notation

[p. 1] s = σ+it; ρ = β+iγ a nontrivial zero, 0 < β < 1; ζ(conj s) = conj ζ(s), so t > 0 suffices in proofs. γ in (3.2) is Euler's constant. Λ is the von Mangoldt function.

[p. 4] §3.1–3.2, bounds on ζ:
(3.1) |ζ(σ+it)| <= A |t|^(B(1-σ)^(3/2)) (log |t|)^(2/3), |t| >= 3, 1/2 <= σ <= 1; A,B > 0, existence [27,29], A = 76.2, B = 4.45 permissible [8].
(3.2) ζ(σ) <= exp(γ(σ-1))/(σ-1), σ > 1 ([1], Ramaré).
(3.3) |ζ(1/2+it)| <= 307.098 |t|^(27/164), |t| >= 3 ([20]).

[p. 5] §3.3–3.4:
- K >= 2; P_K(x) = sum_(k=0..K) b_k cos(kx), b_k >= 0, b_1 > b_0, P_K(x) >= 0 for every real x; b = sum_(k=1..K) b_k.
(3.4) P_4(x) = (0.225+cos x)^2 (0.9+cos x)^2 ([9]).
(3.5) P_5(x) = (1+cos x)(0.1974476...+cos x)^2(0.8652559...+cos x)^2 ([19]).
(3.6) K=40, b_0=1, b_1=1.74600190914994, b=3.56453965437134 (Theorems 1.1, 1.4).
(3.7) K=46, b_0=1, b_1=1.74708744081848, b=3.57440943022073 (Theorem 1.2).
- N(T) counts zeros with 0 <= t < T; N(t,v) counts zeros ρ with |1+it-ρ| <= v.
(3.8) |N(T)-(T/(2π)) log(T/(2πe))| <= 0.1038 log T + 0.2573 loglog T + 9.3675, T >= e ([11, Cor. 1.2]).
- L_1(t) = log(Kt+1), L_2(t) = loglog(Kt+1); assume (3.1) with A,B > 0 unless specified otherwise.

## Proofs

### Lemma 4.1 (Zero-detector for ζ)

[p. 6] Let s=1+it with t != 0; ρ runs through nontrivial zeros of ζ(s). For all η > 0 except a set of Lebesgue measure 0,
(4.1.a) $-\Re(\zeta'/\zeta)(s)=\frac{1}{4\eta}\int_{-\infty}^{\infty}\frac{\log|\zeta(s-\eta+2\eta iu/\pi)|-\log|\zeta(s+\eta+2\eta iu/\pi)|}{\cosh^2u}\thinspace du+\frac{\pi}{2\eta}\sum_{|\Re(s-\rho)|\le\eta}\Re\cot(\pi(\rho-s)/(2\eta))$.
Each zero in sum counted with multiplicity.
- Apply [9, Lemma 2.2] to ζ(s), s=1+it.

### Smoothing function for Lemma 4.2

[p. 6] Construction from [9] based on [12, Lemma 7.5]:
(4.1) sin^2 θ = (b_1/b_0)(1-θ cot θ), unique solution 0 < θ < π/2.
(4.2) θ = 1.13331020636698... for (3.6); θ = 1.13269369969232... for (3.7).
- g(u) = (cos(u tan θ)-cos θ) sec^2 θ for |u| <= θ cot θ, 0 otherwise.
- w(u)=(g*g)(u)=int_(-inf)^inf g(t)g(u-t) dt.
(4.3) w(0) = (θ tan θ+3θ cot θ-3) sec^2 θ.
(4.4) f(u)=λ exp(λu) w(λu), λ > 0; f >= 0 <= g >= 0.

[p. 7] F(z)=int_0^inf exp(-zu) f(u) du, W(z)=int_0^inf exp(-zu) w(u) du. [9] gives W(z)=w(0)/z+W_0(z):
(4.5) W_0(z)=c_0{c_2[(z+1)^2 exp(-2θ cot θ z)+z^2-1]-c_1 z-c_3 z^3}/[z^2(z^2+tan^2 θ)^2],
where c_0=1/(sin θ cos^3 θ), c_1=(θ-sin θ cos θ)tan^4 θ, c_2=tan^3 θ sin^2 θ, c_3=(θ-sin θ cos θ)tan^2 θ.
(4.6) W'(0)=[csc θ (3(4θ^2-5)+θ(15-4θ^2)cot θ)-3θ sec θ]/(3 sin θ) <= direct substitution.
- For R >= 3, Re z >= -1, |z| >= R: |W_0(z)| <= H(R)/|z|^3 <= (4.5), where
  H(R)=c_0/(1-tan^2 θ/R^2)^2 * {c_2 (R+1)^2/R^3 * (exp(2θ cot θ)+1)+c_1/R^2+c_3}.
- F(z)=W(z/λ-1) <= (4.4).
- F_0(z)=F(z)-f(0)/z; |F_0(z)| <= C_5(R) λ f(0)/|z|^2 for Re z >= 0, |z| >= (R+1)λ.
(4.7) C_5(R)=H(R)(R+1)^2/(R^3 w(0))+1+1/R.

### Lemma 4.2

[p. 7] Let f be nonnegative compactly supported real with continuous derivative, absolutely convergent Laplace transform F(z)=int_0^inf f(t) exp(-zt) dt for Re z > 0; F_0(z)=F(z)-f(0)/z. Suppose 0 < η <= 3/2 and |F_0(z)| <= D/|z|^2 for every Re z >= 0, |z| >= η, for some absolute D. If s=1+it, t >= 1000, then

[p. 8]

$$
\begin{aligned}
\Re\sum_{n\ge1}\frac{\Lambda(n)f(\log n)}{n^s}&\le-\sum_{|1+it-\rho|\le\eta}\Re\left\lbrace F(s-\rho)+f(0)\left(\frac{\pi}{2\eta}\cot\frac{\pi(s-\rho)}{2\eta}-\frac1{s-\rho}\right)\right\rbrace\\
&+\frac{f(0)}{4\eta}\left\lbrace\int_{-\infty}^\infty\frac{\log|\zeta(s-\eta+2\eta ui/\pi)|}{\cosh^2u}\thinspace du-\int_{-\infty}^\infty\frac{\log|\zeta(s+\eta+2\eta ui/\pi)|}{\cosh^2u}\thinspace du\right\rbrace\\
&+D\left\lbrace1.8+\frac{\log t}{3}+\sum_{|s-\rho|\ge\eta}\frac1{|s-\rho|^2}\right\rbrace.
\end{aligned}
\tag{4.8}
$$

Also sum_(n>=1) Λ(n)f(log n)/n <= F(0)+1.8D.
- Combine [9, Lemmas 4.5, 4.6].
- Left contour bounded by (3.1), Lemma 4.3; right contour by Lemma 4.4, (3.2); distant zeros by Lemmas 4.5–4.6. Negligible improvements if t >= t_0 > 1000.

### Lemma 4.3 (Ford [9])

[p. 8] Suppose for fixed 1/2 <= σ < 1 and t >= 3, |ζ(σ+iτ)| <= X t^Y log^Z t for all 1 <= |τ| <= t, X,Y,Z positive, Y+Z > 0.1. If 0 < a <= 1/2, t >= 100, 1/2 <= σ <= 1-t^(-1), then
[p. 9] (4.3.a) (1/2) int_(-inf)^inf log|ζ(σ+it+iau)|/cosh^2 u du <= log X+Y log t+Z loglog t.
- [9, Lemma 3.4].

### Lemma 4.4

[p. 9] Let K > 1 and b_j be coefficients of a nonnegative trigonometric polynomial of degree K; t_1,t_2 real and η > 0. Then
(4.4.a) int_(-inf)^inf [sum_(j=1..K) b_j log|ζ(1+η+ijt_1+iut_2)|]/cosh^2 u du >= -2b_0 log ζ(1+η).
- Immediate generalization of [9, Lemma 5.1].

### Lemma 4.5

[p. 9] Let 0 < η <= 1/4 and t >= 100. Then
(4.5.a) N(t,η) <= 1.3478 η^(3/2) B log t + 0.479 + (log A-log η+(2/3)loglog t)/1.879.
- Follow [9, Lemma 4.2]. Its bound
(4.9) ζ(σ) <= 0.6+1/(σ-1), 1 < σ <= 1.06
  used σ=1+3.1421η, requiring 0 < η <= 0.019... rather than η <= 1/4; [8, Thm. 2] had η <= 0.01, so unaffected.
- Replace [9, eq. (4.1), second inequality] using η in place of R by 1/|ζ(s+2.5η+iv)| <= ζ(1+3.1421η) <= exp(3.1421 γ η)/(3.1421η), v real <= (3.2).
- log(exp(3.1421 γ η)/(3.1421η)) = 3.1421 γ η-log η-log 3.1421 <= -log η-0.6914 <= η <= 1/4.
(4.10) (1/0.3758)(1/3.1421-0.6914/5) <= 0.479, replaces 0.49 in [9].

### Lemma 4.6

[p. 9] Suppose t >= 10000 and 0 < η <= 1/4. Then
(4.6.a) sum_(|1+it-ρ|>=η) 1/|1+it-ρ|^2 <= [5.409+5.392B(1/sqrt(η)-2)]log t+206.7+η^(-2){(log A-log η+(2/3)loglog t)/1.879+0.213-N(t,η)}.
[p. 10]
- Follow [9, Lemma 4.3], use (3.8) instead of [28], and (4.10) in N(t,η): 0.479-1/(2*1.879) <= 0.213.

### Lemma 4.7

[p. 10] Let 0 < η <= 1/4, R >= 3 constants. Suppose β+it is a zero, t >= 10000, 1-β <= η/2, and no zeros in rectangle 1-λ < Re s <= 1, t-1 <= Im s <= Kt+1, where 0 < λ <= min{1-β,η/(R+1)} is constant. For b_0,b_1,b associated with degree-K nonnegative trigonometric polynomial,
(4.7.a) $(\cos^2\theta-\frac{W'(0)b_1}{w(0)b_0}(\frac{1-\beta}{\lambda}-1))/\lambda\le 0.087\pi^2\frac{b_1}{b_0}\frac{1-\beta}{\eta^2}+\frac1{2\eta}\lbrace\frac b{b_0}(\frac23 L_2+B\eta^{3/2}L_1+\log A)+\log\zeta(1+\eta)\rbrace+C_5(R)\frac b{b_0}\lambda\lbrace\frac{L_1}3+[5.409+5.392B(1/\sqrt\eta-2)]L_1+209.1+\frac1{\eta^2}[\frac{\log(A/\eta)+\frac23 L_2}{1.879}+0.213]\rbrace$.
C_5(R), w(0), W'(0) defined by (4.7),(4.3),(4.6).
- Follow [9, Lemma 7.1] replacing its Lemma 4.3 by Lemma 4.6, Lemma 5.1 by Lemma 4.4, and (3.4) by (3.6).
(4.11) η(t)=E(L_2/(BL_1))^(2/3), E>0.
- E=1.8821259 minimizes the uniform constant in Theorem 1.1 rather than Ford's asymptotic optimum:
(4.12) E=[(4/3)(1+b_0/b)]^(2/3).
A secondary error term significant at small t decreases as E increases.

### §5 Proof of Theorem 1.1

[p. 11]
- Let ν(t)=1/[55.241(log t)^(2/3)(loglog t)^(1/3)].
- 3 <= t <= H=3*10^12: RH verified by [24].
- H <= t < exp(8928): 1/(5.558691 log t) >= ν(t) <= Theorem 1.3.
- exp(8928) <= t < exp(52238): 0.05035/h(t)-0.0349/h(t)^2 > ν(t) <= Theorem 1.4.
- t >= T_0=exp(52238); set M_1=0.048976.
(5.1) Z(β,t)=(1-β) B^(2/3)(log t)^(2/3)(loglog t)^(1/3).
(5.2) M=inf_{ζ(β+it)=0, t>=T_0} Z(β,t).
- If M >= M_1, then M_1 <= M <= Z(β,t) and B^(2/3)/M_1 < 55.241 (with B=4.45); done.
(5.3) Assume M < M_1.
(5.4) Choose zero with t >= T_0, M <= Z(β,t) <= M(1+δ), δ=min{10^(-100)/log T_0,(M_1-M)/(2M)}; Z(β,t)<M_1.
- λ=λ(t)=M/(B^(2/3)L_1^(2/3)L_2^(1/3)).
(5.5) No zeros in 1-λ < Re s <= 1, t-1 <= Im s <= Kt+1.
- If β'+it' were there: log t' <= L_1(t'), loglog t' <= L_2(t'), 1-β' < λ(t') <= M/[B^(2/3)(log t')^(2/3)(loglog t')^(1/3)], so Z(β',t')<M, t'>=T_0-1. [note: the source writes λ(t') here, although the rectangle uses λ(t).]
[p. 12]
- If t' in [T_0-1,T_0), 1-β' >= 0.05035/h(t')-0.0349/h(t')^2 >= 0.05035/h(T_0)-0.0349/h(T_0)^2 > M_1/[B^(2/3)(log(T_0-1))^(2/3)(loglog(T_0-1))^(1/3)] >= M_1/[B^(2/3)(log t')^(2/3)(loglog t')^(1/3)] <= Theorem 1.4 and numerical third inequality. Hence Z(β',t') >= M_1 > M. If t' in [T_0,Kt+1], contradiction by (5.2).
(5.6) λ <= 1-β.
- η=E B^(-2/3)(L_2/L_1)^(2/3), E=1.8821259.
(5.7) λ <= M_1/(B^(2/3)L_1^(2/3)L_2^(1/3)) = η M_1/(E L_2) < η/417.48 <= K=40, t>=T_0.
(5.8) 1-β < M_1/[B^(2/3)(log t)^(2/3)(loglog t)^(1/3)] < E L_2^(2/3)/(417.48 B^(2/3)L_1^(2/3)) < η/2.
(5.9) η <= (E/B^(2/3))(L_2(T_0)/L_1(T_0))^(2/3) < 1/4.
- Lemma 4.7 applies with R=416 <= (5.6)–(5.9). Insert (3.6) and compute w(0),W'(0):
(5.10) [0.17949-0.20466((1-β)/λ-1)]/λ <= 1.5 T_1+T_2+C_5(R)(b/b_0)T_3,
where
T_1=(1-β)/η^2;
T_2=(1/(2η))[(b/b_0)((2/3)L_2+Bη^(3/2)L_1+log A)+log ζ(1+η)];
T_3=λ[L_1/3+[5.409+5.392B(1/sqrt(η)-2)]L_1+209.1+η^(-2){(log A-log η+(2/3)L_2)/1.879+0.213}].

[p. 13]
(5.11) T_1 = Z(β,t)/(B^(2/3)(log t)^(2/3)(loglog t)^(1/3)) * (B^(4/3)/E^2)(L_1/L_2)^(4/3)
 <= (M_1 B^(2/3)/E^2)(L_1/L_2)^(2/3)(L_1/log t)^(2/3)/(L_2^(2/3)(loglog t)^(1/3))
 <= κ_1 (M_1 B^(2/3)/E^2)(L_1/L_2)^(2/3),
where κ_1=(L_1(T_0)/L_2(T_0))^(2/3)/((log T_0)^(2/3)(loglog T_0)^(1/3)).
- log ζ(1+η) <= γη-log η <= (2/3)L_2+(2/3)log(B/L_2)-log E+κ_2 E/B^(2/3) <= (3.2),(5.9), κ_2=γ(L_2(T_0)/(B L_1(T_0)))^(2/3). [note: κ_2 in source already contains B^(-2/3), yet the displayed bound multiplies by B^(-2/3) again.]

$$
\begin{aligned}
T_2&\le\frac1{2\eta}\left[\frac b{b_0}(\frac23 L_2+B\eta^{3/2}L_1+\log A)+\frac23 L_2+\frac23\log(B/L_2)-\log E+\frac{\kappa_2 E}{B^{2/3}}\right]\\
&=\left[\frac1{3E}(\frac b{b_0}+1)+\frac{bE^{1/2}}{2b_0}\right]B^{2/3}L_1^{2/3}L_2^{1/3}+\frac1{2E}\left[\frac b{b_0}\log A+\frac23\log(B/L_2)-\log E+\frac{\kappa_2 E}{B^{2/3}}\right]B^{2/3}\frac{L_1^{2/3}}{L_2^{2/3}}.
\end{aligned}
\tag{5.12}
$$

$$
\begin{aligned}
T_3&\le\frac{M_1}{B^{2/3}L_1^{2/3}L_2^{1/3}}\left[(\kappa_3+\frac{5.392B^{4/3}}{E^{1/2}}(L_1/L_2)^{1/3}-10.784B)L_1+\frac1{E^2}(BL_1/L_2)^{4/3}\left\lbrace\frac{\log A+\frac43L_2+\frac23\log(B/L_2)-\log E}{1.879}+0.213\right\rbrace\right]\\
&=M_1(BL_1/L_2)^{2/3}\left[\frac{5.392}{E^{1/2}}+\frac4{5.637E^2}+\frac{\kappa_3-10.784B}{B^{4/3}}(L_2/L_1)^{1/3}+\frac1{E^2L_2}\left\lbrace\frac{\log A+\frac23\log(B/L_2)-\log E}{1.879}+0.213\right\rbrace\right].
\end{aligned}
\tag{5.13}
$$

Here κ_3=1/3+5.409+209.1/(log K+log T_0) <= t>=T_0 and L_1(T_0)>log(KT_0).

[p. 14]
(5.14) (1-β)/λ-1 <= (1+δ)(L_1/log t)^(2/3)(L_2/loglog t)^(1/3)-1 < (1+10^(-100)/log T_0)L_1/log t-1 <= κ_4/log T_0,
κ_4=10^(-100)(1+log(K+T_0^(-1))/log T_0)+log(K+T_0^(-1)).
- [0.17949-0.20466κ_4/log T_0]/λ <= [0.17949-0.20466((1-β)/λ-1)]/λ <= 1.5T_1+T_2+C_5(R)(b/b_0)T_3 <= sum of corresponding RHS of (5.11),(5.12),(5.13) with coefficients 1.5,1,C_5(R)b/b_0 <= (5.10),(5.14).
- Substitute A=76.2,B=4.45,K=40,b_0=1,b=3.56453965437134,M_1=0.048976,E=1.8821259,R=416, C_5(R) from (4.2),(4.7):
  (0.17949-0.755/log T_0)/λ <= (BL_1)^(2/3)L_2^(1/3)[3.25351+Y(t)],
  Y(t)=4.940431/L_2+0.136899/L_2^2-1.031863/(L_1^(1/3)L_2^(2/3))-0.177104 log L_2/L_2-0.0179076 log L_2/L_2^2.
- Y(t) decreasing for t>=T_0 <= short Mathematica computation; Y(t)<=Y(T_0)<0.4110503. This avoids inequality from [9, eq. (8.9)] after [10] corrections: (0.04893/L_2)(log A+(2/3)log(B/L_2)) <= 0.0048 log A+0.0031 log(B/L_2) for t>=exp(30000), which reverses for sufficiently large t (both sides negative).
[p. 15]
(5.15) M=λ B^(2/3)L_1^(2/3)L_2^(1/3) >= (0.17949-0.755/log T_0)/(3.25351+Y(t)) >= (0.17949-0.755/52238)/(3.25351+0.4110503) > 0.04897601 > M_1.
- Contradiction to (5.3); Theorem 1.1.

### §6 Lemma 6.1

[p. 15] Fix η=1/2, contours σ=1/2 and 3/2; width O(1/log t).
(6.1) J(t)=(27/164)log t+log 307.098.
**Lemma 6.1.** Suppose ζ(β+it)=0, t>=exp(1000), β>=1-1712^(-1). Let b,b_0,K be defined in (3.6). Suppose there exists λ in (0,1-β] with no zeros in 1-λ<Re s<=1, t-1<=Im s<=Kt+1. Then
(6.1.a) [0.17949-0.20466((1-β)/λ-1)]/λ <= 5.746(1-β)+(b/b_0)J(Kt+1)+0.851+1.0146 λ(b/b_0)(3.5691L_1+5.316L_2+18.439),
where J as (6.1).

- Adapt [9, Lemma 9.2], change J, polynomial, height, secondary bounds.
- R=1/[2(1-β)]-1 >=855, so η <= 856λ as printed. For |z| >= (R+1)λ, source says |z| >= 1/2. [note: λ<=1-β gives (R+1)λ<=1/2, not >=; the asserted direction η<=856λ does not follow from the hypotheses.]
- C_5(R)<=1.0146 <= (3.6),(4.7); |F_0(z)|<=C_5(R)λ f(0)/|z|^2 <= 1.0146 λ f(0)/|z|^2, Re z>=0, |z| >= (R+1)λ.
[p. 16]
- Lemma 4.2 with D=1.0146λ f(0), η=1/2. For Re s=1, Im s>=1000:

$$
\begin{aligned}
\Re\sum_{n\ge1}\frac{\Lambda(n)f(\log n)}{n^s}&\le-\sum_{|s-\rho|\le1/2}\Re\lbrace F(s-\rho)+f(0)(\pi\cot(\pi(s-\rho))-1/(s-\rho))\rbrace\\
&+\frac{f(0)}2\int_{-\infty}^{\infty}\frac{\log|\zeta(s-1/2+ui/\pi)|-\log|\zeta(s+1/2+ui/\pi)|}{\cosh^2u}\thinspace du\\
&+D\lbrace1.8+\frac{\log t}3+\sum_{|s-\rho|\ge1/2}|s-\rho|^{-2}\rbrace.
\end{aligned}
\tag{6.2}
$$

- sum_(n>=1) Λ(n)f(log n)/n <= F(0)+1.8D.
- Weighted combination: log(jt)<=L_1, J increasing, (3.3), P_K>=0:

$$
\begin{aligned}
0&\le\sum_{n=1}^\infty\frac{\Lambda(n)}n f(\log n)\sum_{j=0}^K b_j\cos(jt\log n)=\Re\sum_{j=0}^K b_j\sum_{n=1}^\infty\frac{\Lambda(n)}{n^{1+ijt}}f(\log n)\\
&\le-\Re\sum_{j=0}^K b_j\sum_{|1+ijt-\rho|\le1/2}\lbrace F(1+ijt-\rho)+f(0)(\pi\cot(\pi(1+ijt-\rho))-1/(1+ijt-\rho))\rbrace\\
&+bf(0)J(Kt+1)-\frac12\sum_{j=1}^K b_j\int_{-\infty}^\infty\frac{\log|\zeta(3/2+ijt+ui/\pi)|}{\cosh^2u}\thinspace du+b_0F(0)\\
&+D\lbrace b(1.8+L_1/3)+1.8b_0+\sum_{j=1}^K b_j\sum_{|1+ijt-\rho|\ge1/2}|1+ijt-\rho|^{-2}\rbrace.
\end{aligned}
\tag{6.3}
$$

- Right contour: $-\frac12\int_{-\infty}^\infty\frac{\sum_{j=1}^K b_j\log|\zeta(3/2+ijt+iu/\pi)|}{\cosh^2u}\thinspace du\le0.851b_0$ <= [9, Thm. 3 proof], special properties of σ=3/2, sharper than Lemma 4.4.
(6.4) sum_(j=1..K) b_j sum_(|1+ijt-ρ|>=1/2) |1+ijt-ρ|^(-2)
 <= sum_(j=1..K) b_j[3.2357 log(jt)+5.316 loglog(jt)+16.134-4N(jt,1/2)]
 <= b[3.2357L_1+5.316L_2+16.134]-4 sum_(j=1..K) b_j N(jt,1/2) <= [9, eq. (9.2)].

[p. 17]
- For Re z>=πλ and |1+ijt-ρ|<=1/2, [9, Lemma 7.1], maximum modulus:
(6.5) -Re{F(1+ijt-ρ)+f(0)[π cot(π(1+ijt-ρ))-1/(1+ijt-ρ)]} <= c π^2 λ f(0),
c=4/π^2+π(1-β)H(R)/[w(0)(π/2-π(1-β))^2].
- Use (6.5) for j!=1. For j=1, 1+ijt-ρ=1-β and cot x-1/x >= -0.3334x for 0<x<=π(1-β):
(6.6) -Re{F(1+it-ρ)+f(0)[π cot(π(1+it-ρ))-1/(1+it-ρ)]} <= F(1-β)-0.3334π^2 f(0)(1-β).
[note: signs in the printed RHS of (6.6) differ from those obtained by applying the cotangent bound to the negative real part; (6.7) uses the negative of that RHS. Retained as printed.]
- c π^2 λ f(0)b_1 N(t,1/2)>=0:
(6.7) $-\Re\sum_{j=0}^K b_j\sum_{|1+ijt-\rho|\le1/2}\lbrace F(1+ijt-\rho)+f(0)(\pi\cot(\pi(1+ijt-\rho))-1/(1+ijt-\rho))\rbrace\le-b_1[F(1-\beta)-0.3334\pi^2f(0)(1-\beta)]+c\pi^2\lambda f(0)\sum_{j=0}^K b_jN(jt,1/2)$ <= (6.5),(6.6) as cited.

$$
\begin{aligned}
0&\le-b_1[F(1-\beta)-0.3334\pi^2 f(0)(1-\beta)]+(c\pi^2\lambda f(0)-4D)\sum_{j=1}^K b_jN(jt,1/2)\\
&+f(0)[bJ(Kt+1)+0.851b_0]+b_0F(0)+D\lbrace b(1.8+L_1/3+3.2357L_1+5.316L_2+16.134)+1.8b_0\rbrace.
\end{aligned}
\tag{6.8}
$$

<= (6.3),(6.4),(6.5),(6.7).
- H(R)<=134.87, w(0)>=5.64531:
(6.9) cπ^2 λ f(0)-4D=[4+π(1-β)H(R)/(w(0)(β-1/2)^2)-4.0584]λ f(0)<=0.
- Drop sum in (6.8) <= (6.9).
(6.10) b_0F(0)-b_1F(1-β)=b_0W(-1)-b_1W((1-β)/λ-1)
 =b_1[W(0)-W((1-β)/λ-1)]-[b_1 W(0)-b_0 W(-1)]
 =b_1[W(0)-W((1-β)/λ-1)]-b_0 f(0) cos^2 θ/λ.
[p. 18]
- W'(z)=(d/dz)int_0^inf exp(-zu)w(u)du=-int_0^inf u exp(-zu)w(u)du<0 for real z; W' increasing.
(6.11) W(0)-W((1-β)/λ-1)=(1-(1-β)/λ)W'(ξ) <= (1-(1-β)/λ)W'(0) <= 0.6617195((1-β)/λ-1), some 0<ξ<(1-β)/λ-1 <= mean value, (4.6). [note: strict intermediate-point range is empty in endpoint λ=1-β, when the difference is zero.]
- Substitute (6.9),(6.10),(6.11) into (6.8): Lemma 6.1.

### §6 Proof of Theorem 1.4

[p. 18]
- t>=t_0=exp(1000); J(Kt+1)-J(t)=(27/164)log((Kt+1)/t)<=0.60732.
- Define c(t)=1/(J(t)+1.3686); target 1-β>c(t)(0.05035-0.0349 c(t)) for zeros.
(6.12) 1-β=(0.05035-0.0349 c(t))/(J(t)+Y(β,t)).
- Y(β,t)->-inf as t->inf (stated); M=max_{t>=t_0} Y(β,t) well-defined and finite. If M<=1.3686 done; otherwise take zero β+it with Y(β,t)=M>1.3686.
- Rectangle 1-λ<Re s<=1, t-1<=Im s<=Kt+1 zero-free by maximality, where λ=(0.05035-0.0349 c(t))/(J(Kt+1)+M).
- (1-β)/λ-1=(J(Kt+1)+M)/(J(t)+M)-1=(J(Kt+1)-J(t))/(J(t)+M)<=0.60732/(J(t)+M).
[p. 19]
- Lemma 6.1:
  J(Kt+1)+M=(0.05035-0.0349 c(t))/λ
  <= (b_0/b)[0.17949-0.20466(0.60732/(J(t)+M))]/λ
  <= 5.746(b_0/b)(1-β)+J(Kt+1)+0.851(b_0/b)+1.0146λ(3.5691L_1+5.316L_2+18.439).
- M<=1.612(1-β)+0.23875+1.0146λ(3.5691L_1+5.316L_2+18.439)
  <=0.23875+c(t)(0.05035-0.0349 c(t))(34.384+3.6227 log t+5.3958 loglog t) <= (3.6),(6.12), M>1.3686.
- 34.384+3.6227 log t+5.3958 loglog t <=3.69436 log t <=22.4399(J(t)+1.3686)=22.4399/c(t), t>=exp(1000).
- M<=0.23875+22.4399(0.05035-0.0349 c(t))<=1.3686: contradiction.
- J(t)+1.3686 <= (27/164)log t+7.096, completes theorem. [note: source does not separately justify maximality for the portion of the rectangle below t_0, nor the strict inequality in the stated intermediate target when M=1.3686; theorem itself has σ strictly greater than boundary.]

### §7 Proof of Theorem 1.2

[p. 19]
(7.1) M_1 <= min_{t>=T_0}{(cos^2 θ-Y_1(T_0))/[(1/(3E))(b/b_0+1)+b E^(1/2)/(2b_0)+Y(t)]} <= requirement from (5.15), with Y_1(t),Y(t)->0 as t->inf.
- Choose E as (4.12); (7.1) holds for any M_1<cos^2 θ(4/3)^(2/3)(b_0/b)(1+b_0/b)^(-1/3) if T_0 sufficiently large.
- Zero-density theorems [9, §1]: number of zeros in rectangle 3/4<=Re s<=1, T_0-1<=Im s<=T_0 is O(T_0^(1-δ)), δ>0, as stated; for sufficiently large T_0 most such rectangles are zero-free.
- Repeat §5: no zeros for σ>1-M_1 B^(-2/3)/((log |t|)^(2/3)(loglog |t|)^(1/3)), |t|>=T_0 for sufficiently large T_0.
(7.2) cos^2 θ(4/3)^(2/3)(b_0/b)(1+b_0/b)^(-1/3)B^(-2/3) >= 0.05617776 B^(-2/3) > (48.1588)^(-1) <= P_46, (3.7).
- Choose M_1 with strict margin to obtain (1.6).
[p. 20] **Remark.** 0.05617776 improves on 0.05507 in [9] and 0.055127 in [19].

### §9 Proof of Theorem 1.3 (classical region)

[p. 22] Kadiri's [15] iterative method uses compactly supported f in C^2[0,1] with Laplace transform nonnegative on positive real axis. Four Heath-Brown [12] families f^(i)_(η,λ,θ)(t)=η h^(i)_(λ,θ)(ηt), i=1..4, λ>0, θ,η real.
[p. 23]
(9.1) h^(4)_(λ,θ)(u)=λ sec^2 θ {λ sec^2 θ(-θ/(λ tan θ)-u/2)cos(λu tan θ)-2θ/tan θ-λu-sin(2θ+λu tan θ)/sin(2θ)+2(1+sin(θ+λu tan θ)/sin θ)}, π/2<θ<π.
- [15] λ=1,θ=1.848,T_0≈3.3*10^9, R_0=5.69693.
- [13] optimizes λ,θ and degree-4 P; T_0=3.06*10^10; families i=1,2,3,4 give R_0=5.68372,5.68483,5.68484,5.68486 respectively.
(9.2) h^(1)_(λ,θ)(u)=λ sec^2 θ {λ sec^2 θ(θ/(λ tan θ)-u/2)cos(λu tan θ)+2θ/tan θ-λu+sin(2θ-λu tan θ)/sin(2θ)-2(1+sin(θ-λu tan θ)/sin θ)}, 0<θ<π/2.
[p. 24]
- [13] λ=1.03669,θ=1.13537 for (9.2); h^(5) from [31] gives slightly better R_0=5.68371.
- [18] optimizes error term and degree-16 P, uses T_0=3.06*10^10, obtains R_0=5.573412; source also reports R_0=5.574312 for h^(4)_(1,θ) with suitable θ. [note: both different numbers printed.]
- Combine [13],[18], RH verification T_0=3*10^12 ([24]; §9 cites [25]), P_16 from [18, Table 5], (9.2), λ=1, θ=1.13489. [note: source says adjusting λ "did produce any further gains of significance".]
- Change d_1(θ)=2θ cot θ, g_1(θ)=h^(1)_(1,θ)(0)=(θ tan θ+3θ cot θ-3)sec^2 θ.
- exp y<=1+y+y^2/2+y^3/3.47, valid for d_1(θ)<=1.89355, thus 0<=θ<=1.13544 (previous denominator 3.45 in [18]).
- Iteration lower bound r=5, initial upper bound R_0=5.573412.
- Verify C(η)<=0 on [0,1/(5 log(3*10^12))], K(w) increasing on [0,1] at θ=1.13489 <= definitions [15, §2.4].
- Use [18] for full method; seven iterations (Table 3) give R_0=5.5586904517, hence (1.7).
- h^(4) instead gives R_0=5.5608403; change to h^(1) improves by ~2.15*10^(-3), about twice marginal gain in [13]. Did not investigate [31]'s function (very small gain in [13]).
- [omitted: underlying iteration formulas and degree-16 coefficients are not reproduced in this paper; see [18], pp. 24–25 of source for changes and numerical outputs.]

## Computations

[p. 20] §8 optimization of nonnegative trigonometric polynomials; θ from (4.1):
(8.1) b_0 sin^2 θ=b_1(1-θ cot θ), 0<θ<π/2; b=sum_(k=1..K) b_k=P_K(0)-b_0.
(8.2) R_2=(1/cos^2 θ)(3/4)^(2/3)(b/b_0)(1+b_0/b)^(1/3) B^(2/3).
- Construct g(x)=sum_(k=0..K) c_k exp(ikx), c_0=1, real c_k; P_K(x)=|g(x)|^2/sum_(j=0..K)c_j^2. Then b_0=1, b_k=2 sum_(j=0..K-k)c_j c_(j+k)/sum_(j=0..K)c_j^2 for k>0. P_K>=0 identically.
[p. 21]
- Initialize c_k independently uniform on [0,H], 1<=k<=K, H>0. b_k>=0; restart unless b_1>b_0. Compute R_2 by (8.2).
- Simulated annealing: maximum step S, temperature T, N iterations per temperature. Choose random integer 0<k<K, random s in [-S,S], propose c_k+s. O(K) update of b_k; reject if any b_k<0 or b_1<=b_0. Otherwise Newton solve (8.1), evaluate R_2. Accept improvements; worsening by ΔR_2 accepted with probability exp(-ΔR_2/T), otherwise revert. Decrease T to 0; repeat for exponentially decreasing S.
- Asymptotic search 10<=K<=72; typical H in [100,200], S from 50 or 60 down to ~2, ~12 temperatures, N≈8000. Many R_2<48.18; best P_46 gives R_2=48.1587921551117.
- Uniform objective R_1 for all |t|>=3: direct search expensive, K<=28. Alternative R_2 objective with faster decay of S, N between 10^5 and 10^6, more searches per K, K<=55; evaluate each resulting P for R_1. Degree 40 with R_2≈48.162 best for R_1; further annealing on R_1 gives P_40, R_1=55.241.
- Time per run not stated.
- Numeric steps for §5: verify third inequality on p. 12, evaluate w(0),W'(0),C_5(R), κ_i, and Y(T_0); Mathematica monotonicity check (p. 14) as above. Code not supplied.
- §6: numeric C_5(R),H(R),w(0), W'(0) and inequalities retained above.

[p. 22] Table 1: P_46 coefficients (k, c_k, b_k). Values as printed, scientific notation e-n = *10^(-n).
~~~text
0 1 1
1 338.377844758599 1.74708744081848
2 -219.537480547081 1.14338015090023
3 -736.781312848966 0.521864216745001
4 914.902037465737 0.132187571762225
5 1915.78694475716 1.44250682908725e-7
6 -1310.28600595906 4.69075278525482e-9
7 -3389.853917904 0.0141904926848435
8 1732.46060916218 0.00859097729886965
9 6943.01235038993 5.05758761820625e-7
10 -278.171504957099 4.42284301054098e-10
11 -11594.9052445657 0.00262452919575262
12 -4279.8222109347 0.0018969952017721
13 14539.7736361703 4.69472495111911e-10
14 11710.3298598379 2.18058618368512e-7
15 -18824.0950949349 0.000818384876659817
16 -33323.9900467912 0.000639651965532567
17 -663.769351563045 3.11262094946825e-8
18 34162.7992046244 7.74994211145798e-7
19 7425.01374396162 0.000329183630974004
20 -56820.1949038606 0.000268358318561904
21 -60583.1989268389 4.43747297378809e-7
22 27278.3371854473 1.87358718910571e-7
23 101206.908417904 0.000151428354073652
24 49282.888742825 0.000127104592072581
25 -72469.9665724928 1.74058423843506e-7
26 -80343.7855839228 6.156980223188e-9
27 130557.454262211 7.4923012998548e-5
28 456655.665589724 6.29610657045172e-5
29 686366.255781866 4.51492091998615e-7
30 690091.748824027 1.76696516341167e-8
31 504386.928024044 3.57616762286565e-5
32 256781.756010027 2.9356535048273e-5
33 60405.4597040306 2.6547976338407e-7
34 -37039.4291423529 7.39578841754684e-7
35 -49829.9664619879 1.5703528751761e-5
36 -22696.5925525196 1.16349907747152e-5
37 1689.57285600626 1.01423339047177e-7
38 9780.98700327532 1.71248131672039e-6
39 10336.0633101459 7.84636117271159e-6
40 9993.04428459519 5.93829512034697e-6
41 9558.78229646887 9.47232309558493e-7
42 7861.68784142526 4.84440446543232e-8
43 6657.72906076572 9.72548049252508e-7
44 4736.89926522741 8.45180184576162e-7
45 2233.04706685592 2.25111200007826e-7
46 504.683217557847 6.56678999833493e-10
~~~
b=3.57440943022073.
[omitted: Figure 1(a,b), plots of P_40 and P_46 on [π/2,π], p. 22; coefficients retained in Tables 1–2.]

[p. 23] Table 2: P_40 coefficients (k, c_k, b_k).
~~~text
0 1 1
1 8.70590487645377 1.74600190914994
2 253.542513581082 1.14055431833244
3 538.912985014916 0.518966962914028
4 1421.76588050758 0.130885859164882
5 3062.1230018832 8.86418531143308e-8
6 5755.1498181548 1.79787121328335e-6
7 9653.05616924715 0.0137716529944408
8 14967.239037407 0.00825900683475376
9 21237.398416925 4.91544374578637e-6
10 27168.5781338032 2.20263007866541e-6
11 31408.8257398599 0.00243120523137902
12 32409.0713030987 0.00172926530269636
13 28642.8233658012 1.35500078722447e-6
14 19217.7742754807 2.20879127662495e-6
15 6084.93971979693 0.00069712400164774
16 -6971.7133423118 0.000530583559753362
17 -16051.2777747034 6.3973072524226e-7
18 -17900.8974008674 5.37323136636712e-7
19 -10944.9022767045 0.000234320877800568
20 2745.65474520683 0.000177364641910045
21 14616.1664568754 4.66702819061453e-7
22 15112.6306248979 8.88183754657211e-7
23 3281.48150931095 6.61799442215331e-5
24 -9858.76392710328 3.70153227317542e-5
25 -11913.1717506499 6.2332255794641e-8
26 -2607.30174667086 3.29243016002061e-5
27 6649.42849986177 4.89938220699415e-5
28 6689.88754688983 1.50988491954013e-5
29 193.678093993709 1.13051732969427e-7
30 -3912.86637215382 2.11823533257304e-5
31 -2318.83016640653 2.13859401551174e-5
32 911.79644433382 1.55071932288034e-6
33 1499.03441911128 1.51812185041036e-6
34 159.800369623307 1.67615806595912e-5
35 -551.30680615611 1.60031224178442e-5
36 -146.185445028008 3.94634065729451e-6
37 160.626530894317 4.08859029078879e-7
38 9.7531801403406 1.77819241241605e-6
39 -46.7104974975636 5.06885733758335e-8
40 23.9407317021713 7.50406436813653e-9
~~~
b=3.56453965437134.

[p. 25] Table 3: classical iteration, T_0=3*10^12, r initially 5, θ=1.13489; all values rounded at last recorded decimal.
| R_0 | η_0*10^3 | η_1*10^3 | κ | δ | r |
|---|---|---|---|---|---|
|5.5734120|6.259945|0.7565797|0.4410554|0.61994498|5.5603156|
|5.5603156|6.261572|0.7581420|0.4410415|0.61994923|5.5588702|
|5.5588702|6.261752|0.7583148|0.4410400|0.61994971|5.5587103|
|5.5587103|6.261772|0.7583339|0.4410399|0.61994976|5.5586927|
|5.5586927|6.261774|0.7583360|0.4410398|0.61994976|5.5586907|
|5.5586907|6.261775|0.7583362|0.4410398|0.61994976|5.5586905|
|5.5586905|6.261775|0.7583363|0.4410398|0.61994976|5.5586905|

Table 4: allowable R_0 conditional on future verification of RH to T_0, same h^(1)_(1,θ), θ=1.13489, P_16; rounded up at last decimal.
| T_0 | R_0 |
|---|---|
|10^13|5.5559836|
|3*10^13|5.5536904|
|10^14|5.5513505|
|3*10^14|5.5493579|
|10^15|5.5473149|

## Remarks

[p. 2] Potential improvements to asymptotic region: better mollifier ([12],[32] explored), improved P_K, smaller B in (3.1). Higher-degree polynomials may improve Dirichlet L-function analogues [16]; other ingredients here may not transfer.
[p. 4] [26] may slightly lower B in [8]. Bound (3.8) can improve below verified RH height and for intermediate heights using [23]; best at time of paper for T>=10^410; (3.3) could reduce it.
[p. 6] Smoothing of [32] improved classical constant via [13] but no significant Korobov–Vinogradov gains here.

[p. 25] §10 future work: bootstrap the §5 mechanism. If σ>=1-ν(t) zero-free on [T_0-1,T_0), suitable conditions propagate it to all t>=T_0. Sequence ν_1,...,ν_N and unconditional first region can generate envelope by induction.
- Candidate ν_j(t)=1/[r_j (log t)^(φ_j)(loglog t)^(1-φ_j)], t>=T_0^(j), φ_j>2/3. Set η=(E/B^(2/3))(L_2/L_1)^φ_j replacing (4.11), then follow §5.
[p. 26]
- With r_j small, wider than Theorem 1.1 on finite [T_1^(j),T_2^(j)]. Union covers [3,T_0]; extend above T_0 by §5. Larger T_0 reduces R_1.
- For nontrivial improvement require ν_j(T_0^(j))>ν_(j-1)(T_0^(j)-1); potential zeros in gap:
(10.1) T_0-1<=t<=T_0, ν_j(t)<=σ<=ν_(j-1)(t).
[note: (10.1) is transcribed as printed, without replacing σ by 1-σ or reversing bounds; compare preceding zero-free-region formulation.]
- Judicious φ_j: 355 regions suffice for conditional R_1=52.74 if all such gaps zero-free. Heights t≈exp(40000) to exp(5*10^7); raw computation and zero-density estimates cannot exclude every zero there. Need a new method to exclude zeros in small finite regions at known locations.

## Cites

[p. 26–27] References used for statements, arguments, or computational methods (numbering as in source).
- [1] Bastien–Rogalski 2002: Ramaré's real-axis bound (3.2).
- [4] Cully-Hugill, preprint 2021: §4 prime between cubes substitution.
- [6] Dudek 2016: earlier explicit prime-between-cubes threshold.
- [8] Ford 2002: explicit A=76.2, B=4.45 in (3.1); PNT application, η<=0.01 in Thm. 2.
- [9] Ford 2002: (1.1),(1.2),(1.8), P_4, zero detector and mollified detector, smoothing construction and W, integral estimates, local/distant zero bounds, contradiction scheme, asymptotic optimization, half-line estimate and zero-density argument. Lemmas 2.2, 3.1, 3.4, 4.2, 4.3, 4.5, 4.6, 5.1, 7.1, 9.2; eqs. (4.1),(8.9),(9.2); Thm. 3.
- [10] Ford 2022: corrections to [9].
- [11] Hasanalizade–Shen–Wong 2021: Cor. 1.2, zero counting (3.8).
- [12] Heath-Brown 1992: Lemma 7.5 and smoothing families for zero-free regions.
- [13] Jang–Kwon 2014: optimized smoothing in classical zero-free region.
- [15] Kadiri 2005: classical iteration; §2.4 functions C(η),K(w).
- [16] Khale 2022: analogous Dirichlet L-function regions, possible transfer of polynomial optimization.
- [17] Korobov 1958: asymptotic form of zero-free region.
- [18] Mossinghoff–Trudgian 2015: (1.4), annealing, classical iteration, degree-16 polynomial Table 5, iteration Table 3.
- [19] Nielsen 2022: (1.3), (3.5), asymptotic constant.
- [20] Patel 2021: sub-Weyl bound (3.3).
- [21] Pintz 1980: PNT error term from asymptotic zero-free region.
- [22] Platt 2015: earlier RH verification height.
- [23] Platt–Trudgian 2015: intermediate height bound used in discussion of zero counting.
- [24] Platt–Trudgian 2021: rigorous RH verification through 3*10^12.
- [25] Platt–Trudgian 2021: PNT error bounds; cited as verification in §9, whereas [24] is the verification reference.
- [26] Preobrazhenskiĭ 2011: possible improvement to B in (3.1).
- [27] Richert 1967: existence of A,B in (3.1).
- [28] Rosser 1941: zero-counting estimate replaced by (3.8) in Lemma 4.6.
- [29] Titchmarsh 1986: p. 135, Richert bound.
- [30] Vinogradov 1958: asymptotic form of zero-free region.
- [31] Xylouris 2009: fifth smoothing function used in [13].
- [32] Xylouris 2011: smoothing for L-functions.

