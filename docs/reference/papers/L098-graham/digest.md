L098 | pp 1-10 of 10 | done

# Van der Corput's method of exponential sums (excerpt)

## Results

[p. 1] **1.1 Basic definitions.** Exponential sum for real-valued f:

(1.1.1) sum_(a<n<=b) e(f(n)).

Bounding ζ(σ+it) reduces to bounding

(1.1.2) sum_(N<n<=2N) n^(-σ+it).

Partial summation removes n^(-σ), leaving (1.1.1) with f(n) = -t/(2π) log n. [note: the sign of it in (1.1.2) is positive, whereas the displayed phase is negative.] Details deferred to §2.5 (outside excerpt).

For the Dirichlet divisor problem,

(1.1.3) Δ(x) = sum_(n<=x) d(n) - x log x - (2γ-1)x.

Δ(x) << x^(1/2) by an elementary argument (Hardy and Wright 1979, Ch. 18.2); Voronoï (1903): Δ(x) = O(x^(1/3)).

(1.1.4) Δ(x) = -2 sum_(n<=x^(1/2)) ψ(x/n) + O(1).

Derivation deferred to Ch. 4 (outside excerpt). Since ψ is periodic of period 1, its Fourier series expresses (1.1.4) in terms of exponential sums. More generally consider sum_n ψ(f(n)).

[p. 2] **1.2 Historical overview (mathematical content).** Put S equal to (1.1.1).

(1.2.1) |S|^2 = sum_(a<m,n<=b) e(f(m)-f(n)) = sum_(|h|<b-a) sum_(n∈I_h) e(f(n+h)-f(n)).

For every positive integer H,

(1.2.2) |S|^2 <= (|b-a|+H)/H sum_(|h|<H) (1-|h|/H) sum_(n∈I_h) e(f(n+h)-f(n)).

Weyl's identity (1.2.1) reduces the degree of a polynomial phase of degree k by one; k-1 iterations give linear phases (geometric series). (1.2.2) resembles (1.2.1) for H=b-a.

Under suitable conditions on f (not stated here), Poisson summation with stationary phase gives

(1.2.3) sum_(n∈I) e(f(n)) = sum_(α<=ν<=β) e(-φ(ν)-1/8)/|f''(x_ν)|^(1/2) + error terms,

where α, β are defined in terms of f', f'(x_ν)=ν, φ(ν)=-f(x_ν)+ν*x_ν. Full conditions and errors deferred to Ch. 3 (outside excerpt).

Van der Corput:

(1.2.4) Δ(x) << x^(33/100).

[p. 3] In fact the exponent 163/494 was proved. Walfisz (1924), by the same method:

(1.2.5) ζ(1/2+it) << t^(163/998).

Van der Corput (1928) improved the divisor exponent to 27/82; Titchmarsh (1931) improved the exponent in (1.2.5) to 27/164; Phillips (1933) to 229/1392.

Exponent system (van der Corput 1922): a set {(k_1,l_1),...,(k_r,l_r)} such that if |f'| ≈ y and N_1<=2N, then
(1.2.a) sum_(N<n<=N_1) e(f(n)) << y^(k_1) N^(l_1) + ... + y^(k_r) N^(l_r),
provided f satisfies further hypotheses (full definition deferred to Ch. 3).
Phillips uses a single pair (k,l), an exponent pair. The trivial bound << N yields the pair (0,1).
If (k,l) is an exponent pair, so are
(1.2.b) A(k,l) = (k/(2k+2), (k+l+1)/(2k+2)); B(k,l) = (l-1/2, k+1/2).
A follows from (1.2.2), B from (1.2.3); theory deferred to Ch. 3.
For an exponent pair (k,l), set θ(k,l)=(k+l-1/2)/2. Then
(1.2.c) ζ(1/2+it) << t^θ(k,l) log t.
Phillips's exponent 229/1392 equals θ(k,l) for (k,l) = ABA^3BA^2BA^2B(0,1) = (97/696,480/696).

[p. 3] **1.3 Two dimensional sums.** For a simple region D in R^2, consider sum_((m,n)∈D) e(f(m,n)).
[p. 4] One-dimensional reduction by triangle inequality:
(1.3.a) |sum_((m,n)∈D) e(f(m,n))| <= sum_m |sum_(n:(m,n)∈D) e(f(m,n))|.
This can lose efficiency; two-dimensional analogues of A and B are preferable.
Kolesnik (1985):
ζ(1/2+it) << t^(139/858+ε),
(1.3.1) Δ(x) << x^(139/429+ε).
The Ch. 5 algorithm adapts to two-dimensional methods; Ch. 6 shows the exponent in (1.3.1) cannot thereby be reduced below 0.32392... (139/429 = 0.324009...). Ch. 6 also proves two-dimensional analogues of B and AB (outside excerpt).

[p. 4] **1.4 The method of Bombieri and Iwaniec.** Bombieri and Iwaniec (1985a,b), for any ε>0: ζ(1/2+it) << t^(9/56+ε). This outperforms both preceding methods, using (1.2.2), stationary phase, an elaborate large-sieve inequality and mean-value theorems akin to Vinogradov's method.
Huxley and Watt (1988): for every ε>0, (9/56+ε,37/56+ε) is an exponent pair (proof deferred to Ch. 7).
[p. 5] Iwaniec and Mozzochi (1988): Δ(x) << x^(7/22+ε). Watt (1989): ζ(1/2+it) << t^(89/560+ε).

[p. 6] **2.1 Estimates using first and second derivatives.** Throughout Ch. 2, I=(a,b], a,b integers.
(2.1.1) S = sum_(n∈I) e(f(n)).
(2.1.2) |S| <= sum_(n∈I) |e(f(n))| = |I| = b-a.
The trivial estimate is attained for f(n)=xn+y, x integer. For f(n)=xn+y, x noninteger,
(2.1.3) |sum_(n∈I) e(xn+y)| = |e(bx)-e(ax)|/|e(x)-1| <= 1/|sin πx|.
Consequently |sum_(n∈I) e(xn+y)| << ||x||^(-1).

[p. 7] **Theorem 2.1. (Kusmin-Landau)** If f is continuously differentiable, f' is monotonic, and ||f'|| >= λ > 0 on I, then sum_(n∈I) e(f(n)) << λ^(-1).

[p. 8] **Theorem 2.2. (van der Corput)** Let f be real-valued with two continuous derivatives on I. Suppose there exist λ>0 and α>=1 such that λ <= |f''(x)| <= αλ on I. Then sum_(n∈I) e(f(n)) << α|I|λ^(1/2)+λ^(-1/2).

[p. 8] **2.2 Some simple inequalities.**
**Lemma 2.3.** If X_1,...,X_k are positive numbers and a_1,...,a_k are nonnegative numbers with a_1+...+a_k=1, then min(X_1,...,X_k) <= X_1^(a_1)...X_k^(a_k) <= max(X_1,...,X_k). Called the convexity principle.

[p. 9] **Lemma 2.4.** Suppose
(2.4.a) L(H)=sum_(i=1..m) A_i H^(a_i) + sum_(j=1..n) B_j H^(-b_j),
where A_i, B_j, a_i, b_j are positive. Assume H_1<=H_2. Then some H with H_1<=H<=H_2 satisfies
(2.4.b) L(H) << sum_(i=1..m) sum_(j=1..n) (A_i^(b_j) B_j^(a_i))^(1/(a_i+b_j)) + sum_(i=1..m) A_i H_1^(a_i) + sum_(j=1..n) B_j H_2^(-b_j).
The implied constants depend only on m and n.

[p. 10] **2.3 The Weyl-van der Corput inequality.**
**Lemma 2.5. (Weyl-van der Corput)** Suppose ξ(n) is complex-valued and ξ(n)=0 if n∉I. If H is a positive integer, then
(2.5.a) |sum_n ξ(n)|^2 <= (|I|+H)/H sum_(|h|<H) (1-|h|/H) sum_n ξ(n) conj(ξ(n-h)).

For ξ(n)=e(f(n)) if n∈I, 0 otherwise, with S as in (2.1.1),
(2.3.1) S_1(h)=sum_(n∈I(h)) e(f(n+h)-f(n)),
where I(h)={n : n∈I and n+h∈I}. Then |S|^2 <= (|I|+H)/H sum_(|h|<H) |S_1(h)|.
If also H<=|I|, then
(2.3.2) |S|^2 <= (2|I|/H) sum_(|h|<H) |S_1(h)|.

## Notation

[p. 1] e(x)=exp(2πix); d(n) = number of divisors of natural n; γ = Euler's constant; Δ(x) as in (1.1.3); ψ(w)=w-[w]-1/2.

[p. 2] I_r={n : a<n,n+r<=b} (both n and n+r belong to (a,b]); S as in (1.1.1). φ(ν), x_ν, α, β as in (1.2.3).

[p. 3] A, B as in (1.2.b); θ(k,l)=(k+l-1/2)/2; D is a simple region in R^2 (pp. 3-4).

[p. 5] [x]=floor(x). For functions f,g with g nonnegative real-valued, f<<g means |f|<=C|g| for some unspecified constant C; equivalent to f=O(g). If f is also nonnegative, f>>g means g<<f; f≈g means f<<g and g<<f.
||x||=min_(n∈Z) |x-n| (distance to nearest integer).
Generalized factorial (α)_n for nonnegative integer n: (α)_0=1, (α)_(n+1)=(α+n)(α)_n.

[p. 6] Ch. 2: I=(a,b], a,b integers, |I|=b-a; S as in (2.1.1).

[p. 10] ξ is zero off I; conj(z) denotes complex conjugation (plain-text rendering of overbar). I(h) and S_1(h) as in (2.3.1).

## Proofs

[p. 1] **§1.1.** Reduction for ζ by partial summation, and Fourier expansion of ψ for Δ, as stated above; the detailed reductions and (1.1.4) are not proved in the supplied excerpt.

[p. 2] **(1.2.1) and (1.2.2).**
- |S|^2=sum_(a<m,n<=b) e(f(m)-f(n)) <= expand S times its conjugate (equality).
- (1.2.1) <= collect terms with m=n+h, n∈I_h.
- HS=sum_(h=1..H) sum_(a-h<n<=b-h) e(f(n+h)) <= shift each copy of S.
- (1.2.2) <= square, apply Cauchy's inequality; derivation in Lemma 2.5.
- For polynomial f of degree k, f(n+r)-f(n) has degree k-1; after k-1 applications of (1.2.1), use geometric series for linear f.
- (1.2.3) <= Poisson summation and stationary phase under suitable conditions; detailed proof deferred to Ch. 3.

[p. 3] **Exponent pairs.**
- (0,1) is an exponent pair <= trivial sum bound << N.
- (1.2.b) <= (1.2.2) for A and (1.2.3) for B; details deferred to Ch. 3.
- (1.2.c) is stated without derivation here.

[p. 4] **(1.3.a).**
- (1.3.a) <= sum first over n with m fixed; triangle inequality.

[p. 6] **(2.1.2), (2.1.3).**
- (2.1.2) <= triangle inequality, |e(f(n))|=1.
- For f(n)=xn+y with x noninteger, (2.1.3) <= geometric series; |e(bx)-e(ax)|<=2, |e(x)-1|=2|sin πx|.
- sin πx>=2x for 0<=x<=1/2 <= compare graphs of y=sin πx and y=2x.
- (2.1.a) |sin πx|>=2||x|| for all real x <= period 1 of |sin πx| and sin π(1-x)=sin πx.
- |sum_(n∈I) e(xn+y)| << ||x||^(-1) <= (2.1.3), (2.1.a).

[p. 7] **Theorem 2.1.**
- |sum_(n∈I) e(f(n))|=|sum_(n∈I) e(-f(n))|; assume f' increasing <= conjugation.
- Some integer k has k+λ<=f'(n)<=k+1-λ <= continuity and ||f'||>=λ>0 on I.
- sum_(n∈I) e(f(n))=sum_(n∈I) e(f(n)-kn); assume λ<=f'(n)<=1-λ <= subtract kn.
- g(n)=f(n+1)-f(n)=f'(x_n) for some n<=x_n<=n+1 <= mean value theorem.
- g increasing and λ<=g(n)<=1-λ <= bounds and monotonicity of f'.
- (2.1.b) C_n=(1+i cot(πg(n)))/2; e(f(n))=(e(f(n))-e(f(n+1)))/(1-e(g(n)))=(e(f(n))-e(f(n+1)))C_n.
- S=sum_(n=a+1..b-1) (e(f(n))-e(f(n+1)))C_n+e(f(b)) <= (2.1.b).
- S=sum_(n=a+2..b-1) e(f(n))(C_n-C_(n-1))+e(f(a+1))C_(a+1)+e(f(b))(1-C_(b-1)) <= rearrange.
- |S|<=1/2 sum_(n=a+2..b-1) |cot(πg(n-1))-cot(πg(n))|+|C_(a+1)|+|1-C_(b-1)| <= triangle inequality, (2.1.b).
- |S|<=1/2 (cot(πg(a+1))-cot(πg(b-1)))+|C_(a+1)|+|1-C_(b-1)| <= cot(πg(n)) decreasing, telescope.
- S<<λ^(-1) <= |cot πx|<<||x||^(-1), λ<=g(n)<=1-λ, (2.1.b).
[note: the endpoint expressions use C_(a+1) and C_(b-1); the excerpt does not separately treat intervals of length less than 2.]

[p. 8] **Theorem 2.2.**
- Choose δ<1/2 later.
- I splits into <=α|I|λ+2 intervals with ||f'||>=δ, and <=α|I|λ+1 other intervals of length <=2δ/λ <= λ<=|f''|<=αλ.
- S<< (α|I|λ+1)(1/δ+δ/λ+1) <= Theorem 2.1 on former intervals; trivial estimate on latter.
- Choose δ=λ^(1/2): obtain S<<α|I|λ^(1/2)+λ^(-1/2) if λ<=1/4; if λ>1/4 use trivial estimate.
[note: δ<1/2 is stated strictly, but δ=λ^(1/2) at λ=1/4 is 1/2.]

[p. 8] **Lemma 2.3.** Proof stated to be obvious; no further argument supplied.

[p. 8] **Balancing principle preceding Lemma 2.4.**
- If U<<AH^a+BH^(-b) with A,B,a,b positive constants and H freely chosen, choose AH^a=BH^(-b).
- U<<(A^b B^a)^(1/(a+b)) <= substitute H; best possible up to implied constant.

[p. 9] **Lemma 2.4.**
- Define L_+(H)=max(A_1 H^(a_1),...,A_m H^(a_m)), L_-(H)=max(B_1 H^(-b_1),...,B_n H^(-b_n)).
- L<=m L_+ + n L_- <= (2.4.a).
- L_+ strictly increasing continuous, L_+(0)=0, L_+(inf)=inf; L_- strictly decreasing continuous, L_-(0)=inf, L_-(inf)=0.
- Unique H_0 with L_+(H_0)=L_-(H_0) <= preceding monotonicity and limits.
- Case (a) H_1<=H_0<=H_2: some i,j satisfy L_+(H_0)=A_i H_0^(a_i)=L_-(H_0)=B_j H_0^(-b_j).
- L_+(H_0)=L_-(H_0)=(A_i^(b_j) B_j^(a_i))^(1/(a_i+b_j)) <= solve equality.
- Case (b) H_0<H_1: L_-(H_1)<L_+(H_1)<=sum_(i=1..m) A_i H_1^(a_i).
- Case (c) H_0>H_2: L_+(H_2)<L_-(H_2)<=sum_(j=1..n) B_j H_2^(-b_j).
- (2.4.b) <= respective bounds for L_+, L_-, L<=m L_++n L_-.

[p. 10] **Lemma 2.5.**
- H sum_n ξ(n)=sum_(k=1..H) sum_n ξ(n+k)=sum_n sum_(k=1..H) ξ(n+k) <= shifts, interchange finite sums.
- Inner sum empty unless a-H<n<=b-1 <= support of ξ.
- H^2 |sum_n ξ(n)|^2 <= (|I|+H) sum_n |sum_(k=1..H) ξ(n+k)|^2 <= Cauchy's inequality.
- Right side = (|I|+H) sum_(k=1..H) sum_(l=1..H) sum_n ξ(n+k) conj(ξ(n+l)) <= expand square.
- (2.5.a) <= group l-k=h with H-|h| pairs, shift n (and reverse h in symmetric sum), divide by H^2.

[p. 10] **(2.3.1), (2.3.2).**
- ξ(n)=e(f(n)) on I, 0 otherwise; sum_n ξ(n)=S.
- Inner correlation in (2.5.a) = S_1(h) <= shift index n by h, restrict to I(h).
- |S|^2<=(|I|+H)/H sum_(|h|<H) |S_1(h)| <= (2.5.a), triangle inequality, 0<1-|h|/H<=1.
- (2.3.2) <= H<=|I|.

## Computations

[p. 3] Phillips's exponent pair: ABA^3BA^2BA^2B(0,1)=(97/696,480/696); θ=229/1392. Rankin (1955) determined the minimum of θ over pairs obtained from (0,1) via A and B; Graham (1985) extended the minimization to rational functions of k,l. Algorithm deferred to Ch. 5. No explicit minimum value for the one-dimensional case or computation time is given in the excerpt.
[p. 4] Two-dimensional limitation for the divisor exponent: 0.32392...; compare 139/429=0.324009.... Computation details deferred to Ch. 6. No numerical search ranges, runtime or experimental computation protocol stated.

## Remarks

[p. 3] Minimize θ(k,l) over exponent pairs generated by A and B from (0,1); the text reports the problem solved by Rankin and its extension by Graham.
[p. 4] Two-dimensional analogues of A and B can avoid losses from (1.3.a), but the method itself has a limit as stated above.
[p. 5] Authors anticipate further advances along Bombieri-Iwaniec lines.
[p. 7] Theorem 2.1 is sharp by (2.1.3); the distance-from-integers assumption on f' is restrictive.
[p. 8] Theorem 2.2 relaxes that assumption. The balancing estimate preceding Lemma 2.4 is optimal apart from the implied constant.
[p. 10] Theorem 2.2 is worse than the trivial estimate for λ>1; differencing via Lemma 2.5 replaces f by phases with smaller derivatives.

## Cites

[p. 1] Hardy and Wright (1979), Ch. 18.2: elementary argument for Δ(x)<<x^(1/2).
[p. 1] Voronoï (1903): divisor bound O(x^(1/3)).
[p. 2] Weyl (1916): differencing identity (1.2.1); van der Corput (1922): weighted differencing (1.2.2), exponent systems and improved divisor estimates.
[p. 3] Walfisz (1924), van der Corput (1928), Titchmarsh (1931), Phillips (1933): divisor/zeta exponents; Phillips: exponent pairs, A and B. Rankin (1955): minimization over A/B exponent pairs; Graham (1985): rational-function minimization.
[p. 4] Titchmarsh (1934a): two-dimensional method applied to Epstein zeta; Kolesnik (1985): two-dimensional bounds in §1.3. Bombieri and Iwaniec (1985a,b): improved zeta estimate via differencing, stationary phase, large sieve and mean values; Huxley and Watt (1988): exponent pair.
[p. 5] Iwaniec and Mozzochi (1988), Watt (1989): improved divisor and zeta exponents as stated in §1.4. The excerpt uses author-year citations, not numbered references.
