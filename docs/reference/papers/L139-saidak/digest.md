L139 | pp 1-48 of 48 | done

# Riemann and his zeta function

## Results

[p. 6] Riemann hypothesis (RH): every non-trivial zero s = σ + it of ζ satisfies σ = 1/2.

[p. 11] Prime Number Theorem (13): π(x) ~ Li(x). Remark 4.5: RH is equivalent to π(x) − Li(x) = O(sqrt(x) log x).

[p. 14] 4.6 Explicit formula (Riemann–von Mangoldt [66], 1895): for x > 1, ψ̃(x) = x − sum_ρ x^ρ/ρ + (1/2)log(x^2/(x^2−1)) − log(2π); all critical-strip zeros with multiplicity, in increasing |ρ| (cf. §2).

[p. 16] (18), functional equation: ζ(s) = 2^s π^(s−1) Γ(1−s) sin(πs/2) ζ(1−s), s ∈ C \ Z_(>=0). Remark 5.1: simple trivial zeros −2, −4, −6, ... are the only real zeros; all non-trivial zeros have 0 <= σ <= 1.

[p. 17] Proposition 5.3 (Riemann [74], 1859). ξ satisfies (a) ξ(s) = ξ(1−s); (b) ξ is entire and ξ(conj(s)) = conj(ξ(s)); (c) ξ(1/2+it) ∈ R; (d) ξ(s)=0 => 0 <= σ <= 1; (e) ξ(0)=ξ(1)=1/2; (f) ξ(s)>0 for all s ∈ R.

[p. 18] Corollary 5.4. The zeros of ξ are identical to the non-trivial zeros of ζ.

[p. 19] Theorem 5.6 (Cauchy's principle of the argument). f meromorphic on a simple closed curve C and in its interior, no zero or pole on C => (1/(2π))Δ_C arg(f(z)) = Z−P, where Z counts interior zeros with multiplicities, P interior poles with orders, and Δ_C is the net change of argument on one counterclockwise circuit.

[p. 23] Proposition 6.6 (Backlund [5], 1914). (a) For any T>0 with ζ(s)!=0 on C=C(T), N(T)=ϑ(T)/π+1+(1/π)Im(int_C ζ'(s)/ζ(s) ds). (b) If also Re(ζ(s))!=0 on C, N(T)=nearest_integer(ϑ(T)/π+1).

[p. 25] Remark 6.8: three zeros ζ(1/2+iα_j)=0 with 0<α_1<18, 18<α_2<23, 23<α_3<27; these are all zeros in the upper critical strip up to height 28, simple (§6.5).

[p. 26] Theorem 7.1 (Weierstrass [94], 1876). Given an infinite sequence {c_n}, 0<|c_1|<=|c_2|<=... with only limit point inf, there exists an entire function with zeros of prescribed multiplicities precisely at these numbers.

[p. 26] Theorem 7.3 (Weierstrass [94], 1876). An entire g of order <=1 without zeros in C has g(s)=exp(a+bs); an entire f of order <=1 having N<=inf zeros c_1,c_2,c_3,...!=0 has f(s)=exp(a+bs) prod_(n=1..N)[(1−s/c_n)exp(s/c_n)], a,b constants, product absolutely convergent (if N=inf) for all s∈C.

[p. 28] Theorem 7.5 (von Mangoldt [67], 1905). For T>=2, N(T)=(T/(2π))log(T/(2π))−T/(2π)+O(log T).

[p. 32] A.1 Prime Number Theorem: π(x)~Li(x); proof via ψ(x)~x and exclusion of zeros on σ=1.

[p. 34] Remark A.3: if Re(ρ_n)<=Δ for every non-trivial zero of ζ and fixed 1/2<=Δ<1, π(x)=Li(x)+O(x^Δ log x); RH <=> error O(x^(1/2) log x).

[p. 35] Theorem B.1 (von Mangoldt [67], 1905). For T>=2, N(T)=(T/(2π))log(T/(2π))−T/(2π)+O(log T), with proof in Appendix B.

[p. 38] C.2: explicit formula for Π̃(x) (47), x>1; Möbius inversion (48) yields explicit formula (49) for π̃(x).

## Notation

[p. 3] log z=ln z; floor(x)=greatest integer <=x; nearest_integer(x)=integer nearest x for x∉1/2+Z; {x}=x−floor(x). f~g iff lim_(x->inf) f(x)/g(x)=1; ≈ approximate equality. γ=lim_(N->inf)(sum_(n=1..N)1/n−log N)≈0.5772. sum_n over positive integers, sum_p and prod_p over primes; sum_(n<=x) over n=1..floor(x), sum_(p<=x) over primes <=x. sum_ρ over all critical-strip zeros of ζ or ξ with multiplicity in increasing |Im ρ|. For g positive, f(z)=o(g(z)) iff lim_(|z|->inf)|f(z)|/g(z)=0; f(z)=O(g(z)) iff |f(z)|<=Cg(z) for some C>0 as |z|->inf. For piecewise continuous f with only jumps, f̃(x)=(1/2)lim_(ε->0)(f(x+ε)+f(x−ε)).
[p. 4] s=σ+it, σ=Re(s), t=Im(s); conj(s) complex conjugate. Γ gamma function, ζ zeta function. Simple: zero of multiplicity 1 or pole of order 1.
[p. 10] Λ(p^m)=log p for prime powers, Λ(n)=0 otherwise; ψ(x)=sum_(n<=x)Λ(n)=sum_(p^m<=x)log p.
[p. 11] Li(x)=int_2^x dt/log t; π(x)=sum_(p<=x)1; θ(x)=sum_(p<=x)log p.
[p. 17] ξ(s) defined in (19); B_n Bernoulli numbers, defined in Remark 5.2.
[p. 19] N(T) counts zeros of ζ in 0<=Re(s)<=1, 0<=Im(s)<=T, with multiplicity; N in §6 counts sign changes. D(T), C(T), ϑ(T) as in §6.5.
[p. 27] ρ_n=β_n+iγ_n, all zeros of ξ, |γ_1|<=|γ_2|<=..., repeated for multiplicities.
[p. 38] Π(x) defined in (46); li(x)=PV int_0^x dt/log t, distinct from Li(x); N in C.2=floor(log x/log 2). μ(n)=0 if divisible by a prime square, otherwise (−1)^r for r distinct prime divisors.

## Proofs

### §3 Meromorphic functions

[p. 3] Entire f:C->C: holomorphic at every point. Meromorphic on A⊆C: defined on open neighbourhood U of A except discrete S⊆A, holomorphic on U \ S, poles at S.

[p. 4] Example 3.1. f(s)=p(s)/q(s) with relatively prime polynomials of degrees m,n has m zeros with multiplicities and n poles with orders. E.g. (s^3+1)/(s^2−4is−4) has simple zeros −1, 1/2±i sqrt(3)/2 and pole 2i of order 2. Arbitrary disjoint finite sets of zeros and poles with prescribed multiplicities/orders are realizable by a rational function.

[p. 4] Remark 3.2. A non-constant meromorphic function has at most countably infinitely many zeros and poles <= discreteness of each set in C [56, III §1, V §3].

[p. 4] Example 3.3. sin(s) entire, zeros exactly s=nπ, n∈Z.
- sin(σ+it)=sin σ cosh t+i cos σ sinh t.
- |sin(s)|^2=sin^2 σ+sinh^2 t => zero iff t=0 and σ=nπ.
- sin(s+π)=−sin(s); sin(−s)=−sin(s).

[p. 4] Example 3.4. Γ.
(1) Γ(s)=int_0^inf x^(s−1)/e^x dx=int_0^inf (x^s/e^x) dx/x, s∈R, s>0 [27].
- Converges for s>0; integration by parts gives Γ(s)=(s−1)Γ(s−1), s>1; Γ(1)=1 => Γ(n)=(n−1)!, n∈N.
[p. 5]
- Same arguments for complex s, σ>0, give holomorphy there, recurrence for σ>1; continue using recurrence => simple poles 0,−1,−2,...
(2) Γ(s)Γ(1−s)=π/sin(πs), s∉Z (Euler).
(3) Γ(s)Γ(s+1/2)=sqrt(π) 2^(1−2s) Γ(2s), 2s∉Z_(<=0) (Legendre).
- Γ(s)!=0 throughout domain <= (2). [omitted: proofs of (2), (3), referred to [3] and [56, XV §2] via (30), p. 5.]

[p. 5] Example 3.5. ζ.
(4) ζ(s)=sum_(n=1..inf)1/n^s=prod_p 1/(1−p^(−s))=(1/Γ(s))int_0^inf x^s/(e^x−1) dx/x, σ>1.
- Substitute x=tn in (1): Γ(s)/n^s=int_0^inf t^(s−1)e^(−nt) dt.
[p. 6]
- Sum n>=1 and geometric series => Γ(s)ζ(s)=int_0^inf t^(s−1)/(e^t−1) dt.
- Paper states σ>1 necessary for all three convergences; ζ continues meromorphically to C with only simple pole at 1 ((10), (16), (17)); functional equation (18); simple trivial zeros at −2,−4,..., all other zeros in 0<=σ<=1 (proved in §5). Critical line σ=1/2. RH: every non-trivial zero has σ=1/2.

[p. 6] Remark 3.6. For all f of Examples 3.3–3.5, f(s)∈R at all real s in domain; equivalent for a meromorphic f on C to f(conj(s))=conj(f(s)). Thus zeros real or conjugate pairs σ±it.

### §4 Arithmetic, prime distribution, continuation and explicit formula

[p. 6] Fundamental theorem of arithmetic: every n∈N uniquely factors up to order:
(5) n=p_1^m_1 p_2^m_2 ... p_k^m_k=prod_(p_i|n) p_i^m_i, m_i>=1.
[p. 7]
- Existence induction; uniqueness induction + Euclid's lemma p|ab => p|a or p|b. Existence also gives infinitely many primes [26, IX Props. 14, 20, 30].
- Fundamental theorem of algebra [35]: degree n>0 complex polynomial has n roots counted with multiplicity and unique factorization up to order:
(6) P(z)=a(z−z_1)...(z−z_n)=a prod_(i=1..n)(z−z_i), z_i∈C, a∈C\{0}.
- (5) => Euler product (4), real s>1 [31]; divergence ζ(1)=sum_n 1/n => infinitely many primes.
(7) log ζ(s)=sum_p log((1−1/p^s)^(−1))=sum_p 1/p^s+sum_p sum_(m=2..inf)1/(mp^(ms))=sum_p 1/p^s+R(s), s>1.
[p. 8]
- 0<R(s)<sum_p sum_(m=2..inf)1/(2p^m)=(1/2)sum_p 1/(p(p−1))<(1/2)sum_(n=2..inf)1/(n(n−1))=1/2.
- s->1+ in (7) => sum_p 1/p=inf.

[p. 8] Remark 4.1.
(8) sum_(n<=x)1/n=int_1^x dt/t−int_1^x {t}/t^2 dt+1−{x}/x ∈ (log x,1+log x).
- Euler–Maclaurin [28,65]; Mertens [69]: sum_(p<=x)1/p ~ log log x.
- log(sum_(n<=x)1/n)<sum_(p<=x)1/p+(1/2)sum_(p<=x)1/(p(p−1)), similarly to (7).
- sum_(p<=x)1/p>log(prod_(p<=x)(1−1/p)^(−1))−(1/2)sum_(p<=x)1/(p(p−1))>log log x−1/2, x>=2 <= (8).
- Euler [29,30] factors sin x as though polynomial: sin x=x prod_(n>=1)[(1−x/(πn))(1+x/(πn))]=x prod_(n>=1)(1−x^2/(π^2 n^2))=x−x^3/3!+x^5/5!−x^7/7!+...
- Coefficient of x^3: −sum_n 1/(π^2 n^2)=−1/3! => ζ(2)=π^2/6. Alternative: Fourier series x^2 on [−π,π] at π; see also 5.2.

[p. 9] Remark 4.2. Dirichlet [23] generalizes to real s>1 and
(9) L(s,χ)=sum_n χ(n)/n^s=prod_p(1−χ(p)/p^s)^(−1), s>1, χ a Dirichlet character modulo a prime q.
- Generalized Euler argument => sum_(p≡b mod a)1/p=inf for coprime a,b => progression {an+b:n∈N} for relatively prime integers a,b contains infinitely many primes. [omitted: details of Dirichlet's proof not given, p. 9.]
- For σ>0, n^(−s)=s int_n^inf x^(−s−1) dx.
(10) ζ(s)=sum_(n>=1)1/n^s=sum_(n>=1)s int_n^inf dx/x^(s+1)=s sum_(n>=1) int_n^inf dx/x^(s+1)
[p. 10]
= s int_1^inf (sum_(n<=x)1) dx/x^(s+1)=s int_1^inf floor(x)/x^(s+1) dx=s int_1^inf (x−{x})/x^(s+1) dx=s/(s−1)−s int_1^inf {x}/x^(s+1) dx, σ>1.
- 0<={x}<1 => last integral converges for σ>0; simple pole at 1 of residue 1. Iterate continuation to all C\{1} (see (16),(17)).

[p. 10] Remark 4.3. Real s>0: last integral (10)>0 => ζ(s)<0 on (0,1); ζ(s)>1 on (1,inf) <= (4).

[p. 10] Remark 4.4. Next continuation step:
(4.4.a) ζ(s)=s/(s−1)−1/2−(s(s+1)/2)int_1^inf ({x}^2−{x})/x^(s+2) dx, σ>−1.
- ζ(0)=−1/2 immediately; ζ'(0)=−(1/2)log(2π) <= (22), definition γ.
(11) −ζ'(s)/ζ(s)=sum_p sum_(m>=1)log p/p^(ms)=sum_(n>=2)Λ(n)/n^s, σ>1 <= logarithmic derivative of (4), (7).
(12) −ζ'(s)/ζ(s)=sum_p sum_(m>=1)log p/p^(ms)=int_1^inf x^(−s) dψ(x)=s int_1^inf ψ(x)/x^(s+1) dx, σ>1.

[p. 11]
(13) π(x)~Li(x) (PNT).
[p. 11] Remark 4.5. PNT proved 1896 (Appendix A); RH iff error in (13) is O(sqrt(x) log x) [52,24 §5.5]; see A.2,A.3.
- Legendre approximation x/(log x−1.08366) implies π(x)~x/log x, equivalent to (13) via (15).
- Chebyshev [12,13]: sufficiently large x, Ax<ψ(x)<Bx, A=0.92129, B=1.10555.
(14) 0.89 x/log x<π(x)<1.11 x/log x, x large.
[p. 12]
- Bertrand's postulate [13], [55 §4]: each integer x>=7 has a prime p∈(x/2,x−2]; in fact π(2x)−π(x)>(3/5)x/log(2x) for sufficiently large x.
- For any positive non-increasing F(n), n∈N, sum_n F(n) and sum_p F(p)log p either both converge or both diverge [13].
- Chebyshev [12]: lim_(x->inf)(x/π(x))/log x, if exists (possibly infinite), equals 1; lim_(x->inf)(x/π(x)−log x), if exists (possibly infinite), equals −1.
(15) Li(x)=x/log x+x/log^2 x+...+(n−1)! x/log^n x+o(x/log^n x), any fixed n.
- n=1,2 in (15) => x/(log x−1) best approximation among x/(A log x−B), provided both limits exist (confirmed 1899, A.2).

[p. 13] 4.6 Explicit formula, derivation continued in C.1.
- Fourier inversion of (12): for σ=a>1 let f(t)=−ζ'(a+it)/(ζ(a+it)(a+it)), g(y)=ψ̃(e^y)/e^(ay), t,y∈R. Then f(t)=int_0^inf e^(−ity)g(y) dy, g(y)=lim_(T->inf)(1/(2π))int_(−T)^T e^(ity) f(t) dt.
(4.6.a) ψ̃(x)=lim_(T->inf)(1/(2πi))int_(a−iT)^(a+iT) (−ζ'(s)/ζ(s))x^s ds/s, x>0.
- Rectangle C counterclockwise, vertices a±iT, −(2n+1)±iT, a>1 fixed, T->inf suitably (C.1(a)), n∈N, n>=T log T. Horizontal edges and left edge contribute ->0 (C.1).
(4.6.b) ψ̃(x)=lim_(T->inf)(1/(2πi))int_C (−ζ'(s)/ζ(s))x^s ds/s, x>1.
- Poles/residues: 1 -> x ((10)); non-trivial ρ -> −m(ρ)x^ρ/ρ; trivial −2n -> x^(−2n)/(2n) (simple, 5.1); 0 -> −ζ'(0)/ζ(0)=−log(2π) (4.4).
- Residue theorem [56 VI §1] => (38); geometric logarithm series => 4.6.
[p. 14] 4.6 (Riemann–von Mangoldt [66], 1895). For x>1, ψ̃(x)=x−sum_ρ x^ρ/ρ+(1/2)log(x^2/(x^2−1))−log(2π); sum over all zeros in critical strip with multiplicities, in increasing |ρ| (compare §2).

[p. 14] Riemann continuation [74]:
(16) ζ(s)=Γ(1−s)H(s)/(2πi), H(s)=int_C ((−z)^s/(e^z−1)) dz/z, s∈C\N.
- C=C_1∪C_2∪C_3 from +inf to +inf: upper positive-real ray inward from inf to ε, circle radius ε counterclockwise, lower ray out, 0<ε<2π (Fig. 1). (−z)^s=exp(s log(−z)), principal log on slit plane, Im log(−z) from −π to π on C_2; log(−z)=log|z|−πi on C_1, log|z|+πi on C_3.
- e^z−1 vanishes only at z=0 inside/on C; exponential decay and differentiation under integral [56 XV Lemma 1.1] => H entire.
[p. 15]
- σ>1: lim_(ε->0+) (int_C1+int_C3)=2i sin(πs)int_0^inf (x^s/(e^x−1)) dx/x.
- int_C2 is 2πi times average of (−z)^s/(e^z−1)=(−z)^(s−1)(−z)/(e^z−1), tends to 0 as ε->0+.
- Hence (16) for σ>1 <= (2),(4), and continuation to C\{1}.

### §5 Symmetry and ξ

[p. 15]
(17) φ(s)=sum_(n>=1)(−1)^(n+1)/n^s=(1−2^(1−s))ζ(s).
- Uniform convergence on σ>=ε for any ε>0 [55 §42], continuation to σ>0 as stated in footnote 6. [note: the printed claim of uniform convergence on the entire unbounded half-plane is not qualified in t.]
- φ(s,x)=sum_n ((−1)^(n+1)/n^s)x^n absolutely convergent |x|<1, s∈R. Euler [34], [44 §2.3]: for integer m>=2,
  lim_(x->1−) φ(1−m,x)/φ(m,x) = (−1)^(m/2+1)(2^m−1)(m−1)!/(π^m(2^(m−1)−1)) if m even; 0 if m odd.
- Formally replace lim by φ(s): φ(1−m)/φ(m)=−(2^m−1)(m−1)! cos(πm/2)/(π^m(2^(m−1)−1)), m∈N\{1}.
- Euler conjectures φ(1−s)/φ(s)=−(2^s−1)Γ(s)cos(πs/2)/(π^s(2^(s−1)−1)), s∈R\{1,0,−1,−2,...}.
[p. 16]
(18) ζ(s)=2^s π^(s−1) Γ(1−s) sin(πs/2) ζ(1−s), originally conjectured for s∈R\Z_(>=0) <= (2),(17); Euler verified s=1/2,3/2,2/5.
- Riemann [74]: reverse contour C of (16) and apply residue theorem outside C at poles z=2πki, k∈Z\{0}, for σ<0 => (18) for σ<0. Analytic continuation/3.2 gives (18) for s∈C\Z_(>=0).
- Make domain bounded by square Q: |Re(z)|<(2n+1)π, |Im(z)|<(2n+1)π. On boundary |e^z−1|>1/2 => lim_(n->inf)int_Q (−z)^s/(e^z−1) dz/z=0 for σ<0 [24 §1.6].

[p. 16] Remark 5.1. (18) undefined when Γ(1−s) has poles s=1,2,3,...
- s=3,5,7,...: ζ(s)>0, |sin(πs/2)|=1, continuity => ζ(1−s)=0.
- Trivial zeros −2,−4,... simple, only real zeros <= (18),3.3,3.4,4.3,4.4.
- ζ(s)!=0 for σ>1 <= convergent Euler product (4) with nonzero factors.
- For σ<0, (18), 3.3,3.4 => no zeros except trivial zeros. All non-trivial zeros lie in 0<=σ<=1.

[p. 17] Remark 5.2. Alternative formula from Hankel integral (16) [24 §1.5]:
(5.2.a) ζ(−n)=(−1)^n B_(n+1)/(n+1), n=0,1,2,...
(5.2.b) z/(e^z−1)=sum_(n>=0) B_n z^n/n! [7].
- B_0=1, B_2=1/6, B_4=−1/30, B_6=1/42, B_8=−1/30, B_10=5/66, B_1=−1/2, B_3=B_5=B_7=...=0.
- n=2k−1 and (18) at s=−2k+1 => Euler [33]: ζ(2k)=(−1)^(k+1)(2π)^(2k) B_(2k)/(2(2k)!), k∈N.

(19) ξ(s)=(1/2)s(s−1)ζ(s)Γ(s/2)π^(−s/2)=(s−1)ζ(s)Γ(s/2+1)π^(−s/2).
[p. 17] Proposition 5.3 (Riemann [74], 1859).
- (a) ξ(s)=ξ(1−s) <= (18),(2),(3).
- (b) ξ entire and ξ(conj(s))=conj(ξ(s)) <= second expression (19) holomorphic for σ>=0 (s−1 removes pole at 1, no other poles there), (a) gives holomorphy everywhere; conjugation by (19),3.6.
[p. 18]
- (c) ξ(1/2+it)∈R <= (a),(b),3.6.
- (d) ξ(s)=0 => 0<=σ<=1 <= ξ nonzero for σ>1 and symmetry (a),(b).
- (e) ξ(0)=ξ(1)=1/2 <= Γ(1)=1 (3.4), ζ(0)=−1/2 (4.4), (19), (a).
- (f) ξ(s)>0 for all s∈R <= Γ(s)>0 for real s>0 by (1), 4.3, (19) give s>0 except 1; (e) covers 0,1; (a) covers s<0.
[note: footnote marker 7 at (e), referenced by 5.5 and p. 38, but no corresponding footnote appears in the supplied PDF.]

[p. 18] Corollary 5.4. Zeros of ξ identical to non-trivial zeros of ζ <= 5.1, (19),5.3. RH iff all zeros of complex-variable function ξ(1/2+iu) have u real.

[p. 18] Remark 5.5. Riemann's notation t for the variable of ξ(1/2+iu) differs from this article's t; confusion and a minor error in [74], cf. (e) of 5.3 and footnote to (47).

[p. 19]
(20) N(T):= #{s∈C:0<=Re(s)<=1, 0<=Im(s)<=T, ζ(s)=0}, counting multiplicities.
- ξ(1/2+it) real (5.3(c)); N sign changes on 0<=t<=T imply at least N distinct zeros along line by IVT. If N>=N(T), exactly N zeros in this part of strip, all simple, on line.

[p. 19] Theorem 5.6 (Cauchy's principle of the argument): f meromorphic on simple closed C and interior, no zeros/poles on C => (1/(2π))Δ_C arg(f(z))=Z−P (interior zeros with multiplicity, poles with orders; net change counterclockwise). For f=ξ, P=0.
(21) Δ_C arg(f(z))=Im(int_C f'(z)/f(z) dz)=(1/i)int_C f'(z)/f(z) dz.
- First equality holds also for any nonclosed path C (no zeros/poles on path). [omitted: proof of standard argument principle not supplied, p. 19.]

### §6 Location of first three zeros

[p. 19] 6.1 Demonstration N>=3, T=28.
- ξ(1/2)>0 (5.3(f)); ξ(1/2+18i)<0, ξ(1/2+23i)>0, ξ(1/2+27i)<0 (computations below) => >=3 zeros on 0<t<28 by IVT.
[p. 20] Example 6.2. Sharp Stirling series [82,81,24 §6.3], s=r exp(iθ), r>0, −π<θ<π.
(6.2.a) log Γ(s)=(s−1/2)log s−s+(1/2)log(2π)+sum_(k=1..n) B_(2k)/((2k−1)2k s^(2k−1))+R_(2n)(s).
(6.2.b) |R_(2n)(s)|<=(1/cos(θ/2))^(2n+2) |B_(2n+2)/((2n+1)(2n+2)s^(2n+1))|.
- Divergence from rapid growth B_26=8553103/6≈1425517.17; |B_(2n)|~4 sqrt(πn)(n/(πe))^(2n). At n=13 asymptotic gives B_26≈1420956; deduced from [57] or [20].
[p. 21]
(22) Γ(s)~sqrt(2π/s) s^s/e^s, σ>=0, |s|->inf <= (6.2.a),(6.2.b).
- s_0=5/4+9i, n=1; log Γ(s_0)=(s_0−1/2)log s_0−s_0+(1/2)log(2π)+(1/6)/(1·2·s_0)+R_2(s_0).
- |s_0|>9, (6.2.b) => |R_2(s_0)|<4(1/30)/(3·4·9^3)≈1.52416×10^(−5); numerical values in Computations.
- log(r exp(iθ))=log r+iθ, θ unique mod 2π. Choose 0<=θ<π/2 for log(s_0); MAPLE may give different branch of log Γ(s_0), irrelevant after exponentiating.
(23) Γ'(s)/Γ(s)=log s−1/(2s)+R'_0(s), |R'_0(s)|<=sec^3(θ/2)|B_2/(2s^2)|, s=r exp(iθ), r>0, −π<θ<π.
- Euler–Maclaurin derivative of (6.2.a) for n=0, [24 §6.3]; for all n>=0 see [75 §8].

[p. 22] Example 6.3. Euler–Maclaurin for ζ(s) (including critical strip):
(6.3.a) ζ(s)=sum_(j=1..N−1)1/j^s+N^(1−s)/(s−1)+1/(2N^s)+B_2 s/(2N^(s+1))+...+B_(2n) s(s+1)...(s+2n−2)/((2n)!N^(s+2n−1))+R_(2n,N)(s).
(6.3.b) |R_(2n,N)(s)|<=|(s+2n+1)/(σ+2n+1) · B_(2n+2) s(s+1)...(s+2n)/((2n+2)!N^(s+2n+1))|, σ>−2n [6,24 §6.4].

[p. 22] Example 6.4. Compute ζ(1/2+18i), N=6,n=4.
- ζ(s)=1+1/2^s+1/3^s+1/4^s+1/5^s+1/((s−1)6^(s−1))+1/(2·6^s)+(1/6)s/(2!6^(s+1))−(1/30)s(s+1)(s+2)/(4!6^(s+3))+(1/42)s(s+1)...(s+4)/(6!6^(s+5))−(1/30)s(s+1)...(s+6)/(8!6^(s+7))+R_(8,6)(s).
- Printed bound: |R_(8,6)(s)|<=|(s+9)/(1/2+9) · (5/66)s(s+1)...(s+8)/(10!6^(s+9))|, σ>−8. [note: 1/2 in denominator specializes σ before s is specialized.]
- m^(x+iy)=m^x(cos(y log m)+i sin(y log m)); use e.g. 1/6^(s_1+1)=6^(−3/2−18i), s_1=1/2+18i.
- |s_1(s_1+1)...(s_1+8)|<|s_1+8|^9<20^9 => |error|<10^(−3); ζ(s_1)≈2.32922−0.18865i.
[p. 23]
- Paper writes ξ(1/2+18i)=(−1/2+18i)ζ(1/2+18i)Γ(5/4+9i)π^(−1/4−8i); π^(−1/4−8i)≈−0.4798582+0.5778631i. [note: exponent −8i disagrees with (19) and the displayed numerical factor; reference to Examples 5.1,5.3 should be read as printed, though Γ and ζ calculations are in 6.2,6.4.]
- ξ(1/2+18i)≈−10^(−4)·2.986<0; similar computations ξ(1/2+23i)≈10^(−6)·5.622>0, ξ(1/2+27i)≈−10^(−7)·5.656<0 => N>=3.

[p. 23] 6.5 Demonstration N(28)=3.
- D=D(T): rectangle vertices −1,2,2+iT,−1+iT in that order; C=C(T): portion from 2 to 2+iT to 1/2+iT.
(24) ϑ(t)=Im(log Γ(1/4+it/2))−(t/2)log π.
(25) ϑ(T)=(T/2)log(T/(2π))−T/2−π/8+O(1/T), T->inf <= (6.2.a) n=0; refine to O(1/T^(2n+1)) for any n using 6.2 [24 §6.5,51 III §4].
- Riemann's estimate N(T)~(T/(2π))log(T/(2π))−T/(2π), see 7.5,B.2.

[p. 23] Proposition 6.6 (Backlund [5], 1914).
(a) For any T>0 with ζ(s)!=0 on C,
(26) N(T)=ϑ(T)/π+1+(1/π)Im(int_C ζ'(s)/ζ(s) ds).
(b) If also Re(ζ(s))!=0 on C, N(T)=nearest_integer(ϑ(T)/π+1).

[p. 24] Remark 6.7. Both nonvanishing hypotheses need be checked only on horizontal part t=T,1/2<=σ<=2: vertical part outside critical strip gives (a); Re ζ(2+it)>2−ζ(2)>0 for any t∈R <= (4), ζ(2)=π^2/6. Absolute variation of arg ζ(2+it)<π on any [t_1,t_2].
- T=28 gives nearest_integer(3.078...)=3 by 6.6(b); Re ζ(s)!=0 for s=σ+28i,1/2<=σ<=2 can be proved like 6.4 [24 §6.6]. [omitted: actual horizontal-segment nonvanishing estimates explicitly not given by authors, p. 24.] In particular ξ nowhere zero on D.
[p. 24] Proof of 6.6.
- N(T)=(1/(2πi))int_D ξ'(s)/ξ(s) ds=(1/(2π))Im(int_D ξ'/ξ ds) <= 5.6,(21), ξ entire.
- ξ positive on real base of D (5.3(f)) => zero argument variation there; symmetry of ξ,D about σ=1/2 => N(T)=(1/π)Im(int_C ξ'/ξ ds).
(27) ξ'(s)/ξ(s)=1/s+1/(s−1)−(1/2)log π+ζ'(s)/ζ(s)+(1/2)Γ'(s/2)/Γ(s/2) <= (19).
- Integrate imaginary parts using (24) => (26).
- For (b), Re ζ(s) nonzero on C and ζ(2)>0 => Re ζ(s)>0 throughout C, arg starts at 0, net variation modulus <π/2 => |(1/π)Im(int_C ζ'/ζ ds)|<1/2 <= (21).
[p. 25]
- N(T) integer => (b). N(28)=3 and 6.1 => all three zeros simple and on critical line.

[p. 25] Remark 6.8. ζ(1/2+it) has zeros t=α_1,α_2,α_3 with 0<α_1<18,18<α_2<23,23<α_3<27. Gram [40] located first 15, with α_1≈14.134725, α_2≈21.022040, α_3≈25.010856. More computations of same type narrow intervals; Riemann used more efficient Riemann–Siegel formula, see [78],§7.

### §7 Entire functions and density of zeros

[p. 25] Definition of finite order: entire f of finite order if
(28) log|f(s)|=O(|s|^A), for some A>0.
Order is lower bound of all A for which (28) holds.

[p. 26] Theorem 7.1 (Weierstrass [94], 1876). Infinite sequence {c_n}, 0<|c_1|<=|c_2|<=... with only limit point inf => entire f having zeros with prescribed multiplicities precisely at these numbers. [omitted: theorem quoted without proof, p. 26.]

[p. 26] Remark 7.2. In 7.1 and 7.3, arbitrary multiplicities by e.g. c_j=c_(j+1)=...=c_(j+r).

[p. 26] Theorem 7.3 (Weierstrass [94], 1876). Entire g(s) of order <=1, no zeros in C => g(s)=exp(a+bs), a,b constants. Entire f(s) of order <=1 with N<=inf zeros c_1,c_2,c_3,...!=0:
(29) f(s)=exp(a+bs) prod_(n=1..N)[(1−s/c_n)exp(s/c_n)], a,b constants, absolutely convergent (N=inf) for all s∈C. [omitted: theorem quoted without proof, p. 26.]

[p. 26] Remark 7.4. γ Euler constant; Weierstrass product:
(30) 1/Γ(s)=s exp(γs) prod_(n>=1)[(1+s/n)exp(−s/n)].

[p. 26] Order of ξ.
- (6.3.a) n=0,N=1 and 6.2 n=0 give constants C_1,C_2,C_3 such that for all s∈C\{1}, σ>=1/2: |s(s−1)ζ(s)|<C_1|s|^4, |Γ(s/2)|<exp(C_3|s|log|s|), |π^(−s/2)|<exp(C_2|s|).
(31) |ξ(s)|<exp(C|s|log|s|), s∈C, some C>0 <= (19),5.3(a,b).
[note: source states these growth bounds globally on the indicated domains, not only for large |s|; (31) includes s=0 where log|s| is undefined.]
- Stirling => |ξ(s)|<exp(C|s|) fails as s=σ->inf; ξ order 1.
[p. 27]
(32) ξ(s)=exp(A+Bs) prod_(n>=1)[(1−s/ρ_n)exp(s/ρ_n)], A,B constants, ρ_n=β_n+iγ_n, all zeros ordered by nondecreasing |γ_n|, repetitions permitted (7.2).
- Hadamard [41], general Weierstrass theorem [94] and (31) => infinitely many zeros of ζ and ξ in critical strip, constants a,A>0:
(33) γ_n>=a n/log n, equivalently N(T)<=AT log T, n>=2,T>=2.
[note: (33) prints γ_n without modulus despite (32) ordering zeros of both signs by |γ_n|.]
(34) sum_(n>=1)1/|ρ_n|^c<inf, all c>1 <= (33).
(35) ξ(s)=ξ(0) prod_(n>=1)(1−s/ρ_n) <= Hadamard [41], (34); cf. [24].
(36) ξ'(s)/ξ(s)=sum_ρ 1/(s−ρ) <= von Mangoldt [66], log derivative (35), convergence on disks |s|<=R by (34) as stated. [note: product/sum use ordered zeros of both signs; source's uniform-convergence statement does not explicitly exclude the poles of the logarithmic derivative.]
(37) N(T+1)−N(T)<=sum_(T<=γ_n<=T+1)1<2 log T, large T>0.
[p. 28] Proof of (37).
- Im(int_(2+iT)^(2+i(T+1)) ξ'/ξ ds)=Im(sum_(ρ_n) int_(2+iT)^(2+i(T+1)) ds/(s−ρ_n))>sum_(T<=γ_n<=T+1) Im(int_(2+iT)^(2+i(T+1)) ds/(s−ρ_n))>=sum_(T<=γ_n<=T+1) arctan(1/2) <= (34),(36).
- int_(2+iT)^(2+i(T+1)) ξ'/ξ ds=(i/2)log T+O(1) <= (27),6.2 n=0,(21), bounded arg ζ(2+it) variation on [T,T+1] (6.7, [24 §3.4]).
- Hence (37) for large T. (34),(36),(37) used for explicit formula 4.6 [66].
- Hadamard [42] and de la Vallée-Poussin [86] show lim_(x->inf) θ(x)/x=1 and PNT; key zero-free line Re(s)=1 (Appendix A).
[p. 28] Theorem 7.5 (von Mangoldt [67], 1905). For T>=2, N(T)=(T/(2π))log(T/(2π))−T/(2π)+O(log T). Proof B.1.
[p. 29] Riemann–Siegel formula: from a Hankel-type integral for ξ(s), gives more efficient evaluation of ξ(1/2+it). [omitted: formula and proof explicitly not supplied in source, p. 29; see [78],[24],[51].]

[p. 30] Other mathematical results cited (not proved in article).
- Hardy [43] (1914): infinitely many zeros on critical line. Bohr–Landau [8] (1914): asymptotic proportion of zeros within ε of critical line is 1 for every ε>0. Selberg [76] (1942): positive proportion on line; Levinson [60]: >=1/3; Conrey [16]: >=2/5. Deligne [22] (1974): Weil conjecture for zeta functions of algebraic varieties over finite fields.
- Bertrand [13]: prime in [n+1,2n−2], n>3; Montgomery [70] (1969): [n,n+n^(3/5+ε)]; Lou–Yau [64] (1992): [n,n+n^(6/11+ε)] for all ε>0,n>=n_0(ε). RH => prime in [n,n+c n^(1/2)log n] [18,19,48 §12.6]; Cramér's conjecture limsup_(n->inf)(p_(n+1)−p_n)/log^2 p_n=1 => prime in [n,n+c log^2 n] [19]. Westzynthius [96]: limsup_(n->inf)(p_(n+1)−p_n)/log p_n=inf.
- n(p) least quadratic non-residue mod prime p: Vinogradov [88,89] n(p)<p^(1/(2sqrt(e))) log^2 p for all sufficiently large p (also [73]).
[p. 31]
- Burgess [11]: n(p)=O(p^α) for any fixed α>1/(4sqrt(e)); extended RH (Dirichlet L-functions, (9)) => Ankeny [2] n(p)=O(log^2 p), Bach [4] n(p)<=2 log^2 p. Graham–Ringrose [39]: limsup_(p->inf) n(p)/(log p log log log p)>0 unconditionally; Montgomery [71]: limsup_(p->inf) n(p)/(log p log log p)>0 under extended RH.
- Horizontal approach [75,80]: Q=1/2+Δ+it non-trivial zero, 0<=Δ<=1/2 => P=1/2−Δ+it, conj(P),conj(Q) zeros by functional equation. [75] gives upper/lower bounds for |ζ(P)/ζ(Q)|, in particular |ζ(P)|>=|ζ(Q)|. Strict inequality for 0<Δ<=1/2 would imply RH. [omitted: explicit bounds and hypotheses of [75] not stated in article, p. 31.]

### Appendix A. Prime Number Theorem

[p. 32] A.1 π(x)~Li(x).
- Enough ψ(x)~x (Chebyshev, [24 §4.4]); absolute convergence sum_ρ 1/ρ^2 <= (34).
(38) ψ̃(x)=x−sum_ρ x^ρ/ρ+sum_n x^(−2n)/(2n)−log(2π), x>1 <= 4.6.
- Termwise integration justified by de la Vallée-Poussin [86], x>1:
(39) ψ_1(x):=int_0^x ψ(t)dt=x^2/2−sum_ρ x^(ρ+1)/(ρ(ρ+1))−sum_n x^(−2n+1)/(2n(2n−1))−x log(2π)+const.
- Last three terms o(x^2) as x->inf. To handle zero sum need Re(ρ)<1 (proved next).
- Integrate (11) termwise for σ>1, constant 0 from real σ->inf:
(A.1.a) log ζ(s)=sum_(n>=2)Λ(n)/(n^s log n).
[p. 33]
- Re(log ζ(s))=sum_(n>=2)Λ(n)/(n^σ log n) cos(t log n).
- 3+4cos t+cos(2t)=2(1+cos t)^2>=0 => 3Re log ζ(σ)+4Re log ζ(σ+it)+Re log ζ(σ+2it)>=0.
(40) |ζ(σ)|^3 |ζ(σ+it)|^4 |ζ(σ+2it)|>=1, σ>1 (exponentiation).
- lim_(s->1)(s−1)ζ(s)=1 <= (10). Suppose zero of order m>=1 at s_0=1+it_0 => lim_(s->s_0)(s−s_0)^(−m)ζ(s)=c∈C\{0}.
- s=σ+it_0, σ>1: (40) gives |ζ(σ)|^3 |σ−1|^3 · |ζ(σ+it_0)|^4/|s−s_0|^(4m) · |ζ(σ+2it_0)| >= |σ−1|^3/|s−s_0|^(4m)=|σ−1|^3/|σ−1|^(4m)=1/|σ−1|^(4m−1).
[note: final exponent printed 4m−1, inconsistent with the preceding quotient and following 4m−3.]
- σ->1+ and two limits imply pole of order >=4m−3>=1 at 1+2it_0; impossible, so ζ(1+it)!=0 for t∈R\{0}. By symmetry (5.3) strip reduces to 0<σ<1.
- Re ρ<1 => |x^(ρ−1)|<1 for x>1. sum_ρ 1/(ρ(ρ+1)) absolutely convergent by (34) => sum_ρ x^(ρ−1)/(ρ(ρ+1)) uniformly convergent in x.
- lim_(x->inf) sum_ρ x^(ρ−1)/(ρ(ρ+1))=sum_ρ lim_(x->inf) x^(ρ−1)/(ρ(ρ+1))=sum_ρ 0=0.
- Second term (39) o(x^2), ψ_1(x)~x^2/2.
- ψ=ψ'_1 monotone nondecreasing => ψ(x)~x [24 §4.3] => PNT. [omitted: equivalence of ψ(x)~x and PNT, detailed justification of (39), monotonicity-to-asymptotic step, not proved in article, pp. 32–33.]

[p. 34] Remark A.2.
- de la Vallée-Poussin [87] (1899) zero-free region: ζ(s)!=0 for Re(s)>=1−c/log(|t|+2), c>0. [note: the pole at s=1 is not excluded explicitly in the printed region.]
- (34),(39), inequality like (40) => ψ(x)=x+O(x exp(−A sqrt(log x))), π(x)=Li(x)+O(x exp(−B sqrt(log x))), A,B>0 [24 §5.3].
- (15) => Li(x) better approximation than x/log x, x/(log x−1), Legendre's formula.
- Littlewood [62] uses Weyl exponential sums sum_(n=a..b)n^(−1−it) in Euler–Maclaurin for ζ(1+it); improvements by Chudakov [15], Vinogradov [90,91,92], Korobov (1958). Richert (unpublished) improves zero-free region to σ>=1−c(log t)^(−2/3)(log log t)^(−1/3), t>=t_0 [93].
- Walfisz [93] using Richert: ψ(x)=x+O(x exp(−C (log x)^(3/5)(log log x)^(−1/5))), π(x)=Li(x)+O(x exp(−C_1 (log x)^(3/5)(log log x)^(−1/5))), C,C_1>0 (best known at article date).

[p. 34] Remark A.3. Landau [54,55 §§93–94]: if every non-trivial zero ρ_n of ζ has Re(ρ_n)<=Δ, fixed 1/2<=Δ<1, then π(x)=Li(x)+O(x^Δ log x). In particular RH implies O(x^(1/2) log x) PNT error [52].
[p. 35] Converse true [55 §§93,201;24 §5.5]: proving PNT with that sharp error term proves RH.

### Appendix B. Von Mangoldt's theorem

[p. 35] Theorem B.1 (von Mangoldt [67], 1905). For T>=2,
(41) N(T)=(T/(2π))log(T/(2π))−T/(2π)+O(log T).

[p. 35] Remark B.2. [66] (1895) analogous formula with O(log^2 T); first correct main term as predicted by Riemann, whose relative-error description also predicted correct error [24 §1.9].

[p. 35] Proof of B.1 (Backlund method, [48]; cf. [24,47,51,55]).
- Discreteness 3.2 => may assume no zero ordinate T. By (25),(26), suffice Im(int_C ζ'(s)/ζ(s) ds)=O(log T).
(B.1.a) I:=Im(int_(1/2)^2 ζ'(σ+iT)/ζ(σ+iT) dσ)=O(log T) is equivalent <= (21), bounded change of arg ζ(2+it) on [0,T] (6.7).
(42) ζ'(s)/ζ(s)=−1/s−1/(s−1)+(1/2)log π+sum_ρ 1/(s−ρ)−(1/2)Γ'(s/2)/Γ(s/2)=sum_ρ 1/(s−ρ)+O(log|t|), σ>=−1, |t|>=2 <= (27),(36),(23).
[note: (42) prints only the lower bound on σ, whereas (43),(44) use −1<=σ<=2.]
[p. 36]
- S_1(s):=sum_(|γ_n−t|<=1)1/(s−ρ_n); S_2(s):=sum_(|γ_n−t|>1)1/(s−ρ_n).
(43) S_2(s)=O(log|t|), −1<=σ<=2, |t|>=2 (to prove).
- ζ'(2+it)/ζ(2+it)=O(1) <= (4),(11).
- |S_1(2+it)|<=sum_(|γ_n−t|<=1)1/|2+it−ρ_n|<=sum_(|γ_n−t|<=1)1=O(log|t|) <= (37).
- S_2(2+it)=O(log|t|), |t|>=2 <= (42) and preceding bounds.
- O(log|t|)=Re S_2(2+it)=sum_(|γ_n−t|>1)Re(1/(2+it−ρ_n))=sum_(|γ_n−t|>1)(2−β_n)/((2−β_n)^2+(t−γ_n)^2)>sum_(|γ_n−t|>1)1/(4+(t−γ_n)^2), |t|>=2.
- Write sum' = sum_(|γ_n−t|>1). |S_2(s)−S_2(2+it)|<=sum' |1/(s−ρ_n)−1/(2+it−ρ_n)|=sum' (2−σ)/(|s−ρ_n|·|2+it−ρ_n|)<sum' 3/(t−γ_n)^2<sum' 15/(4+(t−γ_n)^2)=O(log|t|), −1<=σ<=2, |t|>=2.
- Thus (43) <= S_2(2+it)=O(log|t|) and last inequality.
(44) ζ'(s)/ζ(s)=sum_(|γ_n−t|<=1)1/(s−ρ_n)+O(log|t|), −1<=σ<=2, |t|>=2 <= (42),(43).
- Suffices for I=O(log T) to prove
(45) sum_(|γ_n−T|<=1) Im(int_(1/2)^2 dσ/(σ+iT−ρ_n))=O(log T).
[p. 37]
- Each summand = net change of arg(s−ρ_n) along [1/2+iT,2+iT], absolute value <π <= (21), horizontal segment avoiding zeros.
- Number of terms <4 log T for large T <= (37).
- |LHS (45)|<4π log T for large T => I=O(log T) => (41).

### Appendix C. Riemann–von Mangoldt explicit formula

[p. 37] C.1. Justification of vanishing edge integrals in 4.6, [55 §87,48 §12.2] (alternative [24 §§3.2–3.5]).
- C rectangle vertices a±iT, −(2n+1)±iT, fixed 1<a<=2, n∈N,n>=T log T, suitably chosen T->inf.
- (a) T can be chosen arbitrarily large with |γ−T|>1/(4 log T) for any zero ρ=β+iγ of ζ <= (37).
- (b) ζ'(s)/ζ(s)=O(log^2 T), s=σ+iT,−1<=σ<=2,T as in (a) <= (44),(37),(a).
- (c) ζ'(s)/ζ(s)=O(log|s|), σ<=−1, |s+2j|>=1/2 for j∈N.
- For (c), logarithmic derivative of (18): ζ'/ζ(s)=log(2π)+(π/2)cot(πs/2)−Γ'(1−s)/Γ(1−s)−ζ'(1−s)/ζ(1−s).
- σ<=−1 => 1−σ>=2; cot(πs/2) bounded for |s+2j|>=1/2,j∈Z.
[p. 38]
- ζ'(1−s)/ζ(1−s) bounded for 1−σ>=2 <= (11); Γ'(1−s)/Γ(1−s)=O(log|1−s|)=O(log|s|) <= (23) => (c).
- (b) makes integral on top/bottom portions −1<=σ<=a tend to zero; (c) does same on remaining horizontal portions and left edge; hence 4.6. [omitted: details of deductions (a),(b) and edge-integral estimates left to reader by source, pp. 37–38.]

[p. 38] C.2. Explicit π formula.
(46) Π(x)=sum_(p^m<=x)1/m=sum_n π(x^(1/n))/n.
- N=floor(log x/log 2) terms nonzero (π(u)=0 for u<2); Π(x)−π(x)=(1/2)π(x^(1/2))+O(x^(1/3))=O(x^(1/2)/log x) <= (14),[55 §5].
(47) Π̃(x)=li(x)−sum_ρ li(x^ρ)+int_x^inf du/((u^2−1)u log u)−log 2, x>1 (Fourier inversion, [74],[66],[55 §88]).
- li(x)=PV int_0^x dt/log t=lim_(ε↓0)(int_0^(1−ε)+int_(1+ε)^x) dt/log t; li(x)−Li(x)=li(2)≈1.04516 [24 §§1.14–1.16].
- Riemann's form (footnote 9): f(x)=Li(x)−sum_α[Li(x^(1/2+αi))+Li(x^(1/2−αi))]+int_x^inf (1/(u^2−1))du/(u log u)+log ξ(0); α over positive roots (or roots with positive real parts) of ξ(α)=0 ordered by size. His f=Π̃, F=π̃, Li=li, ξ(u)=present ξ(1/2+ui), α=(1/2−ρ)i. Source notes erroneous log ξ(0), cf. 5.5 and 5.3(e).

[p. 39]
(48) π̃(x)=Π̃(x)+sum_(n=2..inf)(μ(n)/n)Π̃(x^(1/n))=Π̃(x)+sum_(n=2..N)(μ(n)/n)Π̃(x^(1/n)) <= Möbius inversion (46).
(49) π̃(x)=sum_(n=1..N)(μ(n)/n)li(x^(1/n))−sum_(n=1..N)sum_ρ (μ(n)/n)li(x^(ρ/n))+lesser terms <= (47),(48), [24 §§1.17,5.4].
- For fixed x may restrict sum_ρ to sufficiently large finite number of terms and round RHS to nearest half-integer, as π̃(x) always half-integer.
- Riemann speculates main term of (49) is first finite sum:
(50) π(x)≈li(x)+sum_(n=2..N)(μ(n)/n)li(x^(1/n))=li(x)−(1/2)li(x^(1/2))−(1/3)li(x^(1/3))−(1/5)li(x^(1/5))+(1/6)li(x^(1/6))+...
- He predicts error of π(x)≈li(x) negative of order O(x^(1/2)); observed overestimate within computational range at date of article. Littlewood [61]: sign changes infinitely often; limsup_(x->inf)(π(x)−li(x))/(li(x^(1/2))log log log x)>=1/6 and liminf_(x->inf) same <=−1/6.
- For some sequence x_n->inf, li(x_n)<π(x_n). Skewes [79] gives x_1<10_4(3), with 10_1(x)=10^x,10_2(x)=10^(10_1(x)), etc.; Lehman [59] improves x_1<1.65×10^1165, then further improvements.
- x<=10^7: (50) substantially more accurate than π(x)≈li(x), [24 §1.17 Table III].
[p. 40]
- For large x, Littlewood's result necessitates periodic terms sum_ρ li(x^(ρ/n)) in (49) [24 §5.4]; number of significant terms grows with x; eventually each periodic term becomes as significant as −(1/2)li(x^(1/2)).
- [24 §§1.17,5.5]: li(x^(ρ_n))=x^(ρ_n)/(ρ_n log x)+O(x^(β_n)/log^2 x), not less in magnitude than O(x^(β_n)/log x) as x->inf (wording of source).
- If RH false, some β_n>1/2 => individual contribution grows faster than O(x^(1/2+ε)) for some ε>0, also total error (4.5,A.3,[24 §5.5]); suggests Riemann implicitly assumed RH in final-page estimate.

## Computations

[p. 11] Historical empirical π and ψ: Gauss compared Legendre formula and Li(x) at x=5×10^5,10^6,1.5×10^6,...,3×10^6; deviations of Legendre formula appeared smaller but growing faster. For n=10^2,10^3,10^4,10^5, Chebyshev ψ(n)/n=0.94045,0.99668,1.00134,1.00051 respectively. Time not given.

[p. 20] 6.2: Bernoulli growth approximation at n=13: B_26≈1420956 vs 8553103/6≈1425517.17. Sharp Stirling, s_0=5/4+9i, n=1; remainder <1.52416×10^(−5); log Γ(s_0)≈−11.5698+11.9265i (~6 significant digits), Γ(s_0)≈10^(−6)(7.57806−5.64057i). MAPLE log Γ(s_0)≈−11.56982768−0.6398651938i (ten digits, difference 4πi). Time not given.

[p. 22] 6.4: Euler–Maclaurin with N=6,n=4, ζ(1/2+18i)≈2.32922−0.18865i, error <10^(−3); combine with Γ and π factor (printed as π^(−1/4−8i)≈−0.4798582+0.5778631i, 7 digits; discrepancy noted above). ξ values at t=18,23,27 respectively −2.986×10^(−4),5.622×10^(−6),−5.656×10^(−7) (~3 digits). 6.1 thereby proves N>=3. Time not given; computations possible by hand, modern tools facilitate evaluation.

[p. 24] Backlund formula at T=28: nearest_integer(3.078...)=3. Nonvanishing required on σ+28i, 1/2<=σ<=2; estimates not supplied. Gram [40] first 15 zeros, first three ordinates 14.134725,21.022040,25.010856 approximately.

[p. 31] Hutchinson [46] first 138 on critical line; Titchmarsh and Comrie [84,85] first 1041; article reports >=10^10 on line as of 2005. Time not given.

[p. 39] Numerical comparison of (50) to li(x) for x<=10^7, [24 §1.17 Table III], and bounds on first sign reversal as above; no running times reported.

## Remarks

[p. 25] 6.8: refine first three zero locations by more evaluations; Riemann–Siegel more efficient than §6.
[p. 29] RH and extended RH remain motivating conjectures as of the article. The horizontal approach seeks strict inequality |ζ(1/2−Δ+it)|>|ζ(1/2+Δ+it)| for 0<Δ<=1/2 at potential off-line zeros (cf. §7, [75,80]); paired zeros would be impossible.
[p. 34] A.3: sharp PNT error bound O(x^(1/2)log x) is equivalent to RH.
[p. 39] C.2: Riemann's proposal (50) and negative O(x^(1/2)) error are not a proof; periodic terms matter, Littlewood's sign changes contradict permanent overestimation; authors suggest Riemann saw dependence of error on RH.

## Cites

[p. 41] References used for statements, formulas or reasoning above (original numbering; not the full bibliography).
- [1] Abel 1823: integral for ζ in (4).
- [2] Ankeny 1952: extended RH least quadratic non-residue.
- [3] Artin 1964: gamma reflection and duplication.
- [4] Bach 1990: explicit least non-residue bound under extended RH.
- [5] Backlund 1914: exact zero-count formula 6.6.
- [6] Backlund 1916: Euler–Maclaurin ζ remainder.
- [7] Bernoulli 1713: Bernoulli numbers.
- [8] Bohr–Landau 1914: concentration near line.
- [11] Burgess 1957: least non-residue estimate.
- [12] Chebyshev 1852: conditional prime-counting limits.
- [13] Chebyshev 1852: ψ,θ, bounds, convergence comparison and Bertrand postulate.
- [15] Chudakov 1936: improvement of zero-free region.
- [16] Conrey 1989: proportion on critical line.
- [18] Cramér 1920: RH prime interval.
- [19] Cramér 1936: prime gaps and conjecture.
- [20] d'Aniello 1994: Bernoulli asymptotics.
- [22] Deligne 1974: Weil conjecture.
- [23] Dirichlet 1839 (presented 1837): L-series, primes in progressions.
- [24] Edwards 1974: standard proofs/estimates and Riemann translation, especially §§1.5–1.6,1.9,1.14–1.17,3.2–3.5,4.3–4.4,5.3–5.5,6.2–6.6,9.8.
- [26] Euclid, Heath translation 1926, IX: factorization, divisibility and infinitude.
- [27] Euler 1738 (presented 1729): gamma integral.
- [28] Euler 1738 (presented 1732): summation.
- [29] Euler 1740 (read 1735): Basel sum.
- [30] Euler 1740 (presented 1734): Basel sum.
- [31] Euler 1744 (presented 1737): Euler product and prime reciprocal sum.
- [33] Euler 1755: even ζ values.
- [34] Euler 1768 (read 1749): alternating series functional equation.
- [35] Gauss 1799: polynomial factorization.
- [36] Gauss 1801: unique integer factorization.
- [39] Graham–Ringrose 1990: unconditional lower bound on least non-residue.
- [40] Gram 1902/1903: first 15 zeros.
- [41] Hadamard 1893: growth, distribution, canonical product.
- [42] Hadamard 1896: PNT.
- [43] Hardy 1914: infinitely many critical-line zeros.
- [44] Hardy 1949 §2.3: Euler's φ limit calculation.
- [46] Hutchinson 1925: first 138 zeros.
- [47] Ingham 1990: PNT and zero-count proof references.
- [48] Ivić 1985: PNT, zero distribution, Appendix B, §12.2 explicit formula, §12.6 prime gaps.
- [51] Karatsuba–Voronin 1992: ϑ asymptotics, PNT and zero-count estimates.
- [52] von Koch 1901: RH PNT error.
- [54] Landau 1909: PNT error for Re ρ<=Δ.
- [55] Landau 1909: §§4–5 Bertrand and Π bound, §42 alternating series, §§87–88 explicit formulas, §§93–94,201 PNT error and converse.
- [56] Lang 1999: discreteness, residue theorem, gamma formulas, differentiating Hankel integral.
- [57] Leeming 1977: Bernoulli asymptotics.
- [58] Legendre 1798: empirical formula and progression conjecture.
- [59] Lehman 1966: sign-reversal upper bound.
- [60] Levinson 1974: proportion on line.
- [61] Littlewood 1914: sign changes and limsup/liminf.
- [62] Littlewood 1924: zero-free region improvement.
- [64] Lou–Yau 1992: short prime interval.
- [65] Maclaurin 1742: summation.
- [66] von Mangoldt 1895: logarithmic derivative, zero density, explicit formulas and earlier O(log^2 T) count.
- [67] von Mangoldt 1905: N(T) error O(log T).
- [69] Mertens 1874: sum of prime reciprocals asymptotic.
- [70] Montgomery 1969: short prime interval.
- [71] Montgomery 1971: extended RH least non-residue lower bound.
- [73] Pólya 1918: quadratic residues estimate.
- [74] Riemann 1859: analytic continuation, functional equation, ξ, zero count and explicit prime-counting formulas.
- [75] Saidak–Zvengrowski 2003: Euler–Maclaurin estimates §§3,8 and horizontal modulus bounds.
- [76] Selberg 1942: positive proportion on line.
- [78] Siegel 1932: Riemann–Siegel formula, numerical method.
- [79] Skewes 1955: first sign reversal bound.
- [80] Spira 1965: ζ modulus inequality.
- [81] Stieltjes 1889: gamma remainder.
- [82] Stirling 1730: sharp log Γ series.
- [84] Titchmarsh 1935: zero computation.
- [85] Titchmarsh 1936: zero computation.
- [86] de la Vallée-Poussin 1896: termwise integration and PNT.
- [87] de la Vallée-Poussin 1899–1900: nonvanishing, zero-free region, PNT error.
- [88] Vinogradov 1918: least non-residue.
- [89] Vinogradov 1927: least non-residue.
- [90] Vinogradov 1935: exponential sums.
- [91] Vinogradov 1942: exponential sum estimate.
- [92] Vinogradov 1958: ζ(1+it) estimate.
- [93] Walfisz 1963: Richert zero-free region and PNT error.
- [94] Weierstrass 1876: entire-function theorems and product formulas.
- [96] Westzynthius 1931: limsup of normalized prime gaps.
