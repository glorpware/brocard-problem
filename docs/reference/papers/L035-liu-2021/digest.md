L035 | pp 1-9 of 9 | done

# A variant of the prime number theorem

## Results
[p. 2] **Theorem 1.** For any ε > 0,

(1.2) S_Λ(x) = x sum_(d>=1) Λ(d)/(d(d+1)) + O_ε(x^(9/19+ε)) as x -> inf.

## Notation
[p. 1] Λ(n): von Mangoldt function; [t] = floor(t).

(1.1) S_f(x) := sum_(n<=x) f([x/n]).

[p. 2] m ~ M means M < m <= 2M. (κ, λ), (κ', λ'): exponent pairs.

[p. 3] ψ(t) := {t} - 1/2, {t} the fractional part; e(t) := exp(2πit); Φ(t) := πt(1-|t|)cot(πt) + |t|.

[p. 3] α, β, γ > 0 and δ ∈ R constants; X > 0, H,M,N >= 1; complex a_(h,m), b_n with |a_(h,m)| <= 1, |b_n| <= 1.

(3.1) S_δ = S_δ(H,M,N) := sum_(h~H) sum_(m~M) sum_(n~N) a_(h,m)b_n e((XM^β N^γ/H^α) h^α/(m^β n^γ+δ)).

[p. 5] (4.1) defines 𝔖_δ(x,D) := sum_(d~D) Λ(d)ψ(x/(d+δ)).

## Proofs

### Lemma 2.1.
[p. 2] Let α,β ∈ R*, M,N >= 1 and Δ > 0. Define 𝒟(M,N;Δ) := number of (m,m̃,n,ñ) ∈ N^4 with m,m̃ ~ M, n,ñ ~ N and |(m/m̃)^α - (n/ñ)^β| <= Δ. Then

(2.a) 𝒟(M,N) ≪_(α,β) MN log(2MN) + Δ(MN)^2,

uniformly for M,N >= 1 and Δ > 0; implied constant depends on α,β. [note: the displayed bound omits the argument Δ on the left in the source.]

- Cited from [6, Lemma 1]; no proof in paper.

### Lemma 2.2.
[p. 2] There are six real arithmetical functions α_k(n) with |α_k(n)| ≪_ε n^ε (n >= 1, 1 <= k <= 6) such that for all D >= 100 and any arithmetical function g,

(2.1) sum_(D<d<=2D) Λ(d)g(d) = S_1 + S_2 + S_3 + S_4,

[p. 3] where

- S_1 := sum_(m<=D^(1/3)) α_1(m) sum_(D<mn<=2D) g(mn);
- S_2 := sum_(m<=D^(1/3)) α_2(m) sum_(D<mn<=2D) g(mn) log n;
- S_3 := sum_(D^(1/3)<m,n<=D^(2/3); D<mn<=2D) α_3(m)α_4(n)g(mn);
- S_4 := sum_(D^(1/3)<m,n<=D^(2/3); D<mn<=2D) α_5(m)α_6(n)g(mn).

S_1,S_2 are type I; S_3,S_4 are type II.

- Cited Vaughan identity [14, formula (3)]; no proof in paper.

### Lemma 2.3.
[p. 3] With ψ,e,Φ as in Notation, for x >= 1 and H >= 1,

(2.b) ψ(x) = -sum_(1<=|h|<=H) Φ(h/(H+1)) e(hx)/(2πih) + R_H(x),

with

(2.2) |R_H(x)| <= 1/(2H+2) sum_(0<=|h|<=H) (1-|h|/(H+1)) e(hx).

- Cited Vaaler inequality [7, Theorem A.6]; no proof in paper.

### Proposition 3.1.
[p. 3] Under the notation of (3.1), for any ε > 0,

(3.2) S_δ ≪ ((XHMN)^(1/2) + (HM)^(1/2)N + HM N^(1/2) + X^(-1/2)HMN)X^ε,

(3.3) S_δ ≪ ((X^κ H^(2+κ) M^(2+κ) N^(1+κ+λ))^(1/(2+2κ)) + HM N^(1/2)

(3.4) + (HM)^(1/2)N + X^(-1/2)HMN)X^ε,

uniformly for M,N >= 1, H <= M^(β-1)N^γ and |δ| <= 1/ε, where (κ,λ) is an exponent pair and the implied constant depends on (α,β,γ,ε) only. Equations (3.3)-(3.4) are one bound, numbered on both lines as in the source.

[note: the stated range of real δ does not explicitly exclude zeros of m^β n^γ+δ; X>0 is unrestricted, although the proof absorbs logarithms in X^ε.]

Proof (adapted from Heath-Brown [8]; see also [9]):

- h^α m^(-β) <= C_1 H^α M^(-β) =: Ξ for h~H, m~M; C_j = C_j(α,β,γ) positive constants.
- [p. 4] Choose K >= 1 later; T_k := {(h,m): h~H, m~M, Ξ(k-1) < h^α m^(-β)K <= Ξk}. Partition (3.1) as sum_(n~N) b_n sum_(k<=K) sum_((h,m)∈T_k) a_(h,m)e((XM^β N^γ/H^α)h^α/(m^β n^γ+δ)).
- Cauchy-Schwarz: |S_δ|^2 <= NK sum_(n~N) sum_(k<=K) sum_((h,m),(h',m')∈T_k) a_(h,m) conjugate(a_(h',m')) e((XM^β N^γ/H^α)(h^α/(m^β n^γ+δ)-h'^α/(m'^β n^γ+δ))).
- Exchange sums, use |a_(h,m)| <= 1: |S_δ|^2 <= NK sum_(k<=K) sum_((h,m),(h',m')∈T_k) |𝒮(h,h',m,m')|, where

(3.5) 𝒮(h,h',m,m') := sum_(n~N) e((XM^β N^γ/H^α)(h^α/(m^β n^γ+δ)-h'^α/(m'^β n^γ+δ))).

- Both pairs in T_k => |h^α m^(-β) - h'^α m'^(-β)| <= Ξ/K.

(3.6) |S_δ|^2 <= NK sum_(h,h'~H; m,m'~M; |h^α m^(-β)-h'^α m'^(-β)|<=Ξ/K) |𝒮(h,h',m,m')| <= NK(S_δ^† + S_δ^♯),

where

- S_δ^† := sum_(h,h'~H; m,m'~M; |h^α m^(-β)-h'^α m'^(-β)|<=Ξ/(HM)) |𝒮(h,h',m,m')|;
- S_δ^♯ := sum_(h,h'~H; m,m'~M; Ξ/(HM)<|h^α m^(-β)-h'^α m'^(-β)|<=Ξ/K) |𝒮(h,h',m,m')|.
- Convention in paper: S_δ^♯ = 0 if K <= HM. [note: the displayed defining interval is empty for K >= HM, not for K < HM.]
- |h^α/m^β - h'^α/m'^β| <= Ξ/(HM) => |h^α/h'^α - m^β/m'^β| <= (C_2/Ξ)|h^α/m^β - h'^α/m'^β| <= C_2/(HM).
- Number of such quadruples ≪ 𝒟(H,M;C_2/(HM)) ≪_ε HM X^ε by Lemma 2.1; trivially |𝒮| <= N, hence

(3.7) S_δ^† ≪_ε HMN X^ε.

- For the other sum expand:

(3.8) h^α/(m^β n^γ+δ) - h'^α/(m'^β n^γ+δ) = n^(-γ)(h^α/m^β-h'^α/m'^β) - δ n^(-γ)(h^α/(m^β(m^β n^γ+δ))-h'^α/(m'^β(m'^β n^γ+δ))) =: f(n).

- Since H <= M^(β-1)N^γ, for h,h'~H, m,m'~M,

(3.a) |h^α/(m^β(m^β n^γ+δ)) - h'^α/(m'^β(m'^β n^γ+δ))| <= C_3 Ξ/(M^β N^γ) ≪ Ξ/(HM).

- [p. 5] For Ξ/(HM) < |h^α m^(-β)-h'^α m'^(-β)| <= Ξ/K, the paper asserts the first term of (3.8) dominates the second. [note: (3.a) is only a big-O estimate and the asserted domination is not justified by the displayed constants and threshold alone.]
- Split (Ξ/(HM), Ξ/K] into dyadic intervals (ΔΞ,2ΔΞ], 1/(HM) <= Δ <= 1/K.
- Take K = max{2C_4 X/N,1}; for ΞΔ < |h^α m^(-β)-h'^α m'^(-β)| <= 2ΞΔ,

(3.b) max_(n~N) |f'(n)| = C_4 XΔ/N <= 1/2.

[note: f(n) in (3.8) is the unscaled difference, whereas this derivative estimate contains X; the phase in (3.5) is XM^β N^γ/H^α times f(n). The equality is printed in the source.]

- Kusmin-Landau inequality and Lemma 2.1 give

(3.9) S_δ^♯ ≪_ε X^ε max_(4/(HM)<=Δ<=1/K) Δ(HM)^2 (XΔ/N)^(-1) ≪_ε X^(-1+ε)(HM)^2 N.

[note: the lower endpoint in (3.9) and (3.11) is 4/(HM), unlike the dyadic range just stated.]

- (3.6),(3.7),(3.9) => |S_δ|^2 ≪_ε (HMN^2 K + X^(-1)(HMN)^2 K)X^ε ≪_ε (XHMN + HMN^2 + (HM)^2N + X^(-1)(HMN)^2)X^ε. Square root gives (3.2).
- For (3.3)-(3.4) split cases. If X <= HM, (3.2) gives

(3.10) S_δ ≪_ε ((HM)^(1/2)N + HM N^(1/2) + X^(-1/2)HMN)X^ε.

- If X >= HM, apply exponent pair (κ,λ) to 𝒮 and Lemma 2.1:

(3.11) S_δ^♯ ≪_ε X^ε max_(4/(HM)<=Δ<=1/K) Δ(HM)^2((XΔ/N)^κ N^λ + (XΔ/N)^(-1)) ≪_ε X^ε(X^κ H^2 M^2 N^(-κ+λ) K^(-1-κ) + X^(-1)H^2 M^2 N).

- (3.6),(3.7),(3.11) => |S_δ|^2 ≪_ε (X^κ H^2 M^2 N^(1-κ+λ) K^(-κ) + HMN^2 K)X^ε for all K ∈ [1,HM]; discard X^(-1)H^2 M^2 N^2 K <= HMN^2 K since X >= HM.
- Estimate trivial if K >= HM; optimize K ∈ [1,inf) to obtain |S_δ|^2 ≪_ε ((X^κ H^(2+κ) M^(2+κ) N^(1+κ+λ))^(1/(1+κ)) + HMN^2)X^ε.
- Combine with (3.10) to get (3.3)-(3.4).

### Proposition 4.1.
[p. 5] Let δ ∉ -N be a fixed constant. Then

(4.2) 𝔖_δ(x,D) ≪ ((x^(2κ) D^(3+λ))^(1/(4κ+4)) + D^(5/6) + (x^(3κ') D^(-2κ'+2λ'+1))^(1/(3κ'+3)) + (x^(3κ') D^(-5κ'+2λ'+1))^(1/3))x^ε

uniformly for x >= 3 and 1 <= D <= x^(2/3), where (κ,λ), (κ',λ') are exponent pairs. In particular, uniformly for x^(6/13) <= D <= x^(2/3),

(4.3) 𝔖_δ(x,D) ≪_ε (x^2 D^7)^(1/12)x^ε.

Proof:

- [p. 6] Apply (2.1) with g(d)=ψ(x/(d+δ)):

(4.4) 𝔖_δ(x,D) = 𝔖_(δ,1) + 𝔖_(δ,2) + 𝔖_(δ,3) + 𝔖_(δ,4),

where 𝔖_(δ,j) is exactly S_j of Lemma 2.2 with g(mn)=ψ(x/(mn+δ)), j=1,2,3,4 (same coefficients, log n in j=2 and same product ranges).

- First estimate type II, j=3. Dyadically split h,m,n, with MN ≍ D (i.e. D ≪ MN ≪ D), α(h):=(H'/h)Φ(h/(H+1)) ≪ 1. By Lemma 2.3,

(4.5) 𝔖_(δ,3) = -1/(2πi) sum_(H',M,N) (𝔖^♭_(δ,3)(H',M,N) + conjugate(𝔖^♭_(δ,3)(H',M,N))) + sum_(M,N) 𝔖^†_(δ,3)(M,N),

where

- 𝔖^♭_(δ,3)(H',M,N) := (1/H') sum_(h~H';m~M;n~N;D<mn<=2D) α(h)α_3(m)α_4(n)e(hx/(mn+δ));
- 𝔖^†_(δ,3)(M,N) := sum_(m~M;n~N;D<mn<=2D) α_3(m)α_4(n)R_H(x/(mn+δ)).
- [note: (4.5) has a plus sign between a sum and its conjugate; the signed 1/h Fourier coefficient in (2.b) instead gives a difference when grouping positive and negative h. The printed plus is retained.]
- Remove the condition D<mn<=2D at cost log x; by symmetry of m,n assume

(4.6) D^(1/3) <= M <= D^(1/2) <= N <= D^(2/3).

- Apply Proposition 3.1 with α=β=γ=1 and (X,H,M,N)=(xH'/(MN),H',M,N):

(4.7) 𝔖^♭_(δ,3)(H',M,N) ≪_ε ((x^κ M^2 N^(1+λ))^(1/(2+2κ)) + M N^(1/2) + M^(1/2)N + (x^(-1)DH')^(1/2))x^ε,

provided H' <= H <= N.

- For the remainder use (2.2):

(4.a) 𝔖^†_(δ,3)(M,N) ≪ x^ε sum_(m~M;n~N) |R_H(x/(mn+δ))| ≪ (x^ε/H) sum_(m~M;n~N;0<=|h|<=H) (1-|h|/(H+1))e(hx/(mn+δ)) ≪ x^ε(D/H + max_(1<=H'<=H) |S̃^†_(δ,3)(H',M,N)|),

where S̃^†_(δ,3)(H',M,N) := (1/H) sum_(m~M;n~N;h~H') (1-|h|/(H+1))e(hx/(mn+δ)). [note: the paper uses the mathfrak S notation for this tilde sum.]

- [p. 7] Bound this tilde sum like 𝔖^♭_(δ,3):

(4.8) 𝔖^†_(δ,3)(M,N) ≪_ε (D/H + (x^κ M^2 N^(1+λ))^(1/(2+2κ)) + M N^(1/2) + M^(1/2)N + (x^(-1)DH)^(1/2))x^ε,

provided H <= N.

- (4.5)-(4.8) => 𝔖_(δ,3) ≪_ε (D/H + (x^κ M^2 N^(1+λ))^(1/(2+2κ)) + M N^(1/2) + M^(1/2)N + (x^(-1)DH)^(1/2))x^ε ≪_ε (D/H + (x^(2κ) D^(3+λ))^(1/(4+4κ)) + D^(5/6) + (x^(-1)DH)^(1/2))x^ε for H <= D^(1/2) (<= N).
- Optimize H ∈ [1,D^(1/2)]:

(4.9) 𝔖_(δ,3) ≪_ε ((x^(2κ) D^(3+λ))^(1/(4+4κ)) + D^(5/6) + (x^(-1)D^2)^(1/3))x^ε.

- Same bound for 𝔖_(δ,4).
- Type I: by [11, (5.16)], for exponent pair (κ',λ') and j=1,2,

(4.10) 𝔖_(δ,j) ≪ ((x^(3κ') D^(-2κ'+2λ'+1))^(1/(3κ'+3)) + x^κ' D^((-5κ'+2λ'+1)/3) + x^(-1)D^2)x^ε.

- max{(x^(-1)D^2)^(1/3), x^(-1)D^2} <= D^(5/6) for 1 <= D <= x^(2/3); insert (4.9),(4.10) in (4.4) to get (4.2).
- Take (κ,λ)=(κ',λ')=(1/2,1/2): 𝔖_δ(x,D) ≪ ((x^2 D^7)^(1/12) + D^(5/6) + (x^3 D^2)^(1/9) + (x^3 D^(-1))^(1/6))x^ε.
- Last three terms absorbed by the first for x^(6/13) <= D <= x^(2/3), giving (4.3).

[note: the proof uses Lemma 2.2, whose statement requires D>=100, while Proposition 4.1 starts at D>=1; the source does not separately treat small D.]

### Theorem 1 (proof in Section 5).
[p. 7] Choose N ∈ [x^(6/13), x^(1/2)) later. Split

(5.1) sum_(n<=x) Λ([x/n]) := S_1(x)+S_2(x),

where S_1(x):=sum_(n<=N) Λ([x/n]), S_2(x):=sum_(N<n<=x) Λ([x/n]).

- Trivial Λ([x/n]) ≪_ε x^ε gives

(5.2) S_1(x) ≪_ε N x^ε.

- Put d=[x/n]; x/n-1 < d <= x/n <=> x/(d+1) < n <= x/d. Thus

(5.3) S_2(x) = sum_(d<=x/N) Λ(d) sum_(x/(d+1)<n<=x/d) 1 = sum_(d<=x/N) Λ(d)(x/d - ψ(x/d) - x/(d+1) + ψ(x/(d+1))) = x sum_(d>=1) Λ(d)/(d(d+1)) + ℛ_1(x) - ℛ_0(x) + O(N).

- [p. 8] Used the bounds

(5.a) x sum_(d>x/N) Λ(d)/(d(d+1)) ≪_ε N x^ε; sum_(d<=N) Λ(d)(ψ(x/(d+1))-ψ(x/d)) ≪_ε N x^ε,

and defined ℛ_δ(x) := sum_(N<d<=x/N) Λ(d)ψ(x/(d+δ)).

- [note: (5.3) as printed drops the condition n>N in the inner sum at the cutoff d=floor(x/N); its final O(N) is also stated without x^ε, whereas the two bounds cited in (5.a) are O_ε(Nx^ε).]
- Let D_j := x/(2^j N). Then x^(6/13) <= N <= D_j <= x/N <= x^(7/13) for 0 <= j <= log(x/N^2)/log 2 since x^(6/13) <= N <= x^(1/2).
- Apply Proposition 4.1 (4.3):

(5.b) |ℛ_δ(x)| <= sum_(0<=j<=log(x/N^2)/log 2) |𝔖_δ(x,D_j)| ≪ sum_(0<=j<=log(x/N^2)/log 2) (x^2 D_j^7)^(1/12)x^ε ≪ (x^9 N^(-7))^(1/12)x^ε.

- [note: with d~D defined as D<d<=2D and the printed D_j, the j=0 block is above x/N, while a final truncated block at N is not explicitly treated. The dyadic inequality is retained as printed.]
- Substitute (5.b) in (5.3), take N=x^(9/19):

(5.4) S_2(x) = x sum_(d>=1) Λ(d)/(d(d+1)) + O_ε(x^(9/19+ε)).

- Insert (5.2) with N=x^(9/19) and (5.4) in (5.1) to obtain (1.2).

## Computations
[p. 8] No computational experiment, numerical search, or runtime is reported.

## Remarks
[p. 2] Previous general estimate (Bordellès [3, Theorem 1.1]):

(1.3) S_Λ(x) = x sum_(d>=1) Λ(d)/(d(d+1)) + O_ε(x^(14(κ+1)/(29κ-λ+30)+ε)) as x -> inf,

where (κ,λ) is an exponent pair satisfying κ <= 1/6 and λ^2+λ+3-κ(5+9κ-λ)>0. Bourgain's exponent pair (13/84+ε,55/84+ε) [5, Theorem 6] yields 97/203. Under the exponent pair hypothesis (ε,1/2+ε) [7], (1.3) gives 28/59 ≈ 0.4745, still larger than 9/19 ≈ 0.4736. No further open question or suggested improvement is stated.

## Cites
[p. 8] References used in the arguments or the comparison (1.3):
- [3] Bordellès 2020: Theorem 1.1, previous exponent-pair bound (1.3).
- [5] Bourgain 2017: Theorem 6, exponent pair for the comparison.
- [6] Fouvry–Iwaniec 1989: Lemma 1, near-collision count (Lemma 2.1); also unshifted multiple exponential sums.
- [7] Graham–Kolesnik 1991: Theorem A.6, Vaaler approximation (Lemma 2.3); exponent pair hypothesis.
- [8] Heath-Brown 1983: approach for Proposition 3.1.
- [9] Liu–Wu 1999: related approach to multiple exponential sums.
- [11] Ma–Wu 2021: (5.16), type I estimates (4.10).
- [14] Vaughan 1980: formula (3), identity (2.1).

[p. 9] Final reference-list entries and affiliations only; no further argument.
