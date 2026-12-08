L045 | pp 1-7 of 7 | done

# Joint distribution of factorial units and valuations in translated intervals

## Results

[p. 1] All parameters are fixed; only the interval length and starting point vary.

**Theorem 1.1.** Let P be a nonempty finite set of distinct primes. For each p in P fix integers r_p, b_p >= 1; fix an integer Q >= 1. There exist C > 0, δ > 0 depending only on these parameters such that for every A in N_0, N >= 1, all residues a_p (mod r_p), c (mod Q), and all z_p in (Z/p^(b_p)Z)^×,

(1.1) #{A <= n < A+N : E_p(n) ≡ a_p (mod r_p), U_p(n) ≡ z_p (mod p^(b_p)) (p in P), n ≡ c (mod Q)} = N/(Q prod_(p in P) (r_p φ(p^(b_p)))) + O(C N^(1-δ)).

The implied absolute constant can be taken as 1 by enlarging C; no coprimality assumption on Q.

[p. 1-2] **Theorem 1.2.** Fix m > 1, distinct primes q_1,...,q_t, positive integers r_1,...,r_t, and Q >= 1, allowing t = 0. For every unit z (mod m), residues a_i (mod r_i), c (mod Q),

(1.2) #{A <= n < A+N : W_m(n) ≡ z (mod m), E_(q_i)(n) ≡ a_i (mod r_i) (1 <= i <= t), n ≡ c (mod Q)} = N/(Q φ(m) prod_(i=1..t) r_i) + O(N^(1-δ)),

where δ > 0 and the implied constant depend only on the fixed parameters; uniformly in A in N_0, N >= 1 and all displayed targets.

[p. 2] Q = 1 with t = 0 or arbitrary t gives the densities asked for in Problems 2 and 3 of Hajdu and Papp [2], respectively.

**Corollary 1.3.** Every set counted in Theorem 1.2 is infinite and relatively dense in N_0: some integer L >= 1 depending only on the fixed parameters makes every interval [A,A+L), A in N_0, contain a member. Its natural density is (Q φ(m) prod_i r_i)^(-1).

## Notation

[p. 1]

(1.a) N_0 = {0,1,2,...}; e(x) = exp(2πix).

(1.b) For prime p, n in N_0: E_p(n) = v_p(n!), U_p(n) = n!/p^(E_p(n)); E_p(0) = 0, U_p(0) = 1. U_p(n) is a unit modulo every power of p.

(1.c) For integer m > 1: W_m(n) = n!/(prod_(p|m) p^(E_p(n))), an integer coprime to m.

[p. 2] Fix prime p, integers r,b >= 1 for §2; unit identities are in (Z/p^b Z)^×.

(2.a) F(t) = prod_(1<=j<=t, p∤j) j; G = F(p^b); w_i(n) = floor(n/p^i) mod p^b, 0 <= w_i(n) < p^b; s_p(n) = base-p digit sum of n.

[p. 3] Zero-padded window product:

(2.3) T(t) = prod_(i>=0) F(w_i(p^(b-1)t)).

It contains every b-consecutive-digit window meeting the digits of t, with zeros on both sides.

[p. 4] For L = p^k, f_[k] is periodic of period L, equal to f on 0,...,L-1.

[p. 5] For a periodic v of period L with |v| = 1:

(4.a) v̂(ℓ) = (1/L) sum_(a=0..L-1) v(a)e(-ℓa/L); c_v(h) = (1/L) sum_(a=0..L-1) v(a+h)conj(v(a)).

conj denotes the complex conjugation indicated by overbars in the paper.

## Proofs

[p. 6-7] **Theorem 1.1.** Fourier inversion (proof in §5).

(5.a) For a finite abelian group H with character group Ĥ, 1_(x=y) = (1/|H|) sum_(ψ in Ĥ) ψ(x)conj(ψ(y)).

- (5.a) <= decompose H into cyclic factors, geometric-series identity on each factor, multiply.
- Apply (5.a) to H = (Z/QZ) × prod_(p in P) ((Z/r_p Z) × (Z/p^(b_p)Z)^×).
- Trivial character contributes exactly the main term of (1.1).
- Each character with a nontrivial prime pair contributes O(N^(1-δ)) <= Proposition 4.2 with β = v/Q for some integer v.
- All prime pairs trivial but index character nontrivial: geometric series of ratio e(v/Q) != 1, bounded by a constant depending only on Q.
- Take minimum positive exponent and maximum constant over finitely many characters; if none is nontrivial the formula is exact. Uniformity in every target follows.

[p. 7] **Theorem 1.2.** Composite moduli (proof in §5).

- Let P contain the prime divisors of m and q_1,...,q_t. For p|m write p^(b_p) || m, otherwise b_p = 1. Put r_p = r_i if p = q_i and 1 otherwise. Enlarge each valuation modulus:

(5.b) R_q = lcm(r_q, {φ(p^(b_p)) : p|m, p != q}); lcm with an empty additional list is r_q.

- For p|m, (5.1) holds in (Z/p^(b_p)Z)^× <= (1.b), (1.c).

(5.1) W_m(n) = U_p(n) prod_(q|m, q!=p) q^(-E_q(n)).

- Powers in (5.1) determined by E_q(n) (mod R_q) <= the order of a unit modulo p^(b_p) divides φ(p^(b_p)).
- Fix an enlarged valuation vector satisfying the original congruences. Multiplication by the known correction factor in (5.1) is bijective on (Z/p^(b_p)Z)^×; each p|m prescribes exactly one U_p(n) for target z (mod p^(b_p)). CRT identifies these prescriptions with z (mod m); other unit coordinates unrestricted.
- Theorem 1.1 with R_q gives equal weights to all enlarged valuation and unit vectors independently of n (mod Q).
- Number of allowed enlarged valuation vectors = prod_q (R_q/r_q); summing over them and the unrestricted unit coordinates leaves

(5.c) 1/(Q prod_(p|m) φ(p^(b_p)) prod_q r_q) = 1/(Q φ(m) prod_(i=1..t) r_i).

- Sum only a fixed finite number of errors => power saving and uniformity in A preserved.

[p. 2] **Corollary 1.3.**

- Put d = (Q φ(m) prod_i r_i)^(-1); choose L so large that C L^(1-δ) < d L.
- Every length-L interval has positive count <= (1.2).
- Natural density d <= divide (1.2) at A = 0 by N and take N -> inf; infinitude follows.

[p. 2-3] **Lemma 2.1.** For n in N_0,

(2.1) U_p(n) = G^(E_p(n)-sum_(j=1..b-1) floor(n/p^j)) prod_(i>=0) F(w_i(n)).

For every character χ : (Z/p^b Z)^× -> C^× and u in {0,...,r-1}, one may write

(2.2) e(u E_p(n)/r) χ(U_p(n)) = e(αn) f(n),  f(n) = B(n)e(θ s_p(n)) prod_(i>=0) χ(F(w_i(n))),

where |f(n)| = 1, B has period p^(b-1), and α, θ are real.

- U_p(n) = F(n) U_p(floor(n/p)) <= separate multiples of p from the factorial.
- U_p(n) = prod_(i>=0) F(floor(n/p^i)) <= iterate the preceding recurrence.
- F(t) = G^floor(t/p^b) F(t mod p^b) <= each length-p^b block has the same unit residues.
- The exponent of G after substitution is

(2.b) sum_(i>=0) floor(n/p^(i+b)) = E_p(n) - sum_(j=1..b-1) floor(n/p^j),

giving (2.1).

- E_p(n) = sum_(j>=1) floor(n/p^j) <= count each factorial factor once per dividing power of p.
- For n = sum_j d_j p^j, E_p(n) = (n-s_p(n))/(p-1) <= sum the preceding floor formula over digits.
- Choose γ in R with χ(G) = e(γ), choosing γ = 0 if χ is trivial. Substitute into (2.1) to obtain

(2.c) θ = -(u/r+γ)/(p-1),  α = -θ - γ sum_(j=1..b-1) p^(-j),  B(n) = e(γ sum_(j=1..b-1) (n mod p^j)/p^j).

- (2.2) and periodicity <= (2.c); all infinite sums/products above have finitely many nonidentity terms; empty sums, including b = 1, are zero.

[p. 3] **Lemma 2.2.** T(pt) = T(t) and

(2.4) T(t) = U_p(p^(b-1)t) G^(-E_p(t)).

For p∤t,

(2.5) T(t)/T(t-1) = R(t),  R(t) = t prod_(h=1..b-1) C_h(t),  C_h(t) = prod_(1<=a<=p^h, p∤a) (p^h(t-1)+a).

R permutes (Z/p^b Z)^×.

- T(pt) = T(t) <= shifting digits one position in (2.3) adds F(0) = 1.
- Exponent of G in (2.1) for n = p^(b-1)t is sum_(j>=b) floor(p^(b-1)t/p^j) = E_p(t) => (2.4).
- U_p(p^(b-1)t) = U_p(t) prod_(h=1..b-1) F(p^h t) <= recurrence in Lemma 2.1.
- If p∤t, E_p(t) = E_p(t-1), U_p(t)/U_p(t-1) = t; quotient of the hth F factors is C_h(t) => (2.5).
- Each C_h(t) is a unit constant modulo p => R is a permutation modulo p.
- For k >= 1, C_h(t+a p^k) ≡ C_h(t) (mod p^(k+1)) <= factorwise comparison, h >= 1.
- Hence for 0 <= a < p:

(2.6) R(t+a p^k) ≡ R(t) + a p^k prod_(h=1..b-1) C_h(t) (mod p^(k+1)).

- Coefficient of a p^k is a unit => the p lifts of a unit class modulo p^k map bijectively to the p lifts of its image; induction from k = 1 gives the permutation modulo p^b. If b = 1, R(t) = t.

[p. 3-4] **Lemma 3.1.** Suppose (u,χ) nontrivial, i.e. u != 0 (mod r) or χ != 1. With θ as in Lemma 2.1, set h_0 = b+1, W(t) = e(θ s_p(t))χ(T(t)). There exists ρ < 1 such that for every real λ,

(3.1) |p^(-h_0) sum_(0<=t<p^(h_0)) W(t)e(λt)| <= ρ.

- LHS continuous on λ (mod 1), <= 1, attains its maximum.
- Suppose maximum = 1; all modulus-one summands agree by equality in the triangle inequality, and the t = 0 summand equals 1. Thus

(3.2) W(t)e(λt) = 1 (0 <= t < p^(h_0)).

- (p-1)λ in Z <= compare t = 1 and t = p in (3.2), since s_p(pt) = s_p(t) and T(pt) = T(t).
- χ(T(t)) = e(-(λ+θ)s_p(t)) for 0 <= t < p^(h_0) <= (3.2), t ≡ s_p(t) (mod p-1).
- For 1 <= t < p^b, p∤t: s_p(t)-s_p(t-1) = 1 (only last nonzero digit changes); χ(R(t)) = e(-(λ+θ)) <= (2.5).
- χ constant on whole unit group <= R permutes it; χ(identity) = 1 => χ = 1.
- γ = 0 by choice, and λ+θ in Z <= (3.2) at t = 1.
- u/r = -(p-1)θ in Z <= (2.c), (p-1)λ in Z, λ+θ in Z. Contradicts nontriviality. Compactness gives (3.1).

[p. 4] **Proposition 3.2.** For a nontrivial pair (u,χ), f of (2.2) satisfies for some K > 0, η > 0,

(3.3) sup_(ξ in R) |p^(-k) sum_(0<=n<p^k) f(n)e(ξn)| <= K p^(-ηk) (k >= 0).

- Regard k digits as independent uniform digits. Fix the bottom b-1 digits to fix B(n); among remaining positions choose J disjoint consecutive blocks:

(3.a) J = max(0, floor((k-b+1)/(h_0+2b-2))).

- Each block has b-1 lower buffer digits, h_0 free digits, b-1 upper buffer digits. Fix all buffers and unused digits.
- No length-b window meets two free blocks => summand of (3.3) factors over free blocks times a modulus-one constant; digit-sum and linear phases factor likewise.
- Both adjoining buffers zero: window factors χ(T(t)), digit-sum phase e(θ s_p(t)), linear phase e(λt) for some real λ, with block value 0 <= t < p^(h_0). Normalized block sum has modulus <= ρ by Lemma 3.1. Otherwise <= 1 by triangle inequality. Windows wholly in fixed digits contribute only constants.
- Average fixed digits. The 2(b-1) buffer digits of different blocks are disjoint, so their two-zero-buffer events are independent, each of probability p^(-2(b-1)).
- Absolute normalized sum <= (1-p^(-2(b-1))(1-ρ))^J; exponential decay in k => (3.3) after adjusting K for small k.
- b = 1: buffers and bottom fixed digits empty, each block gives factor ρ; same proof.

[p. 5] **Lemma 4.1.** Suppose k >= b-1 and 1 <= h < p^(k-b+1). Except for at most h(N/p^(k-b+1)+2) integers n in [A,A+N),

(4.1) f(n+h)conj(f(n)) = f_[k](n+h)conj(f_[k](n)).

The bound is independent of A in N_0.

- D = p^(k-b+1); exclude the h integers immediately preceding each multiple of D, at most N/D+2 relevant multiples => at most h(N/D+2) exceptions.
- Else floor((n+h)/D) = floor(n/D) => digits in positions k-b+1 and above unchanged.
- Truncation mod p^k keeps lower k digits; contributions of omitted digits to both digit sums equal and cancel in the ratio.
- Windows crossing or above the truncation have lowest position >= k-b+1, hence unchanged and cancel. All remaining windows agree with truncated integers.
- B has period p^(b-1) dividing p^k => agrees with truncated values. These cancellations give (4.1).

[p. 5] Analytic facts used in Proposition 4.2.

- For v as in (4.a), orthogonality of Lth roots of unity yields

(4.2) sum_(ℓ=0..L-1) |v̂(ℓ)|^2 = 1;  sum_(h=0..L-1) |c_v(h)|^2 = L sum_(ℓ=0..L-1) |v̂(ℓ)|^4.

- First identity <= expand squares and sum geometric series; second <= c_v(h) = sum_ℓ |v̂(ℓ)|^2 e(ℓh/L), then orthogonality.
- If max_ℓ |v̂(ℓ)| <= K L^(-η) and H < L, Cauchy-Schwarz and (4.2) give

(4.3) (1/H) sum_(h=1..H) |c_v(h)| <= K (L/H)^(1/2) L^(-η).

- For z_n supported on an interval of N integers with |z_n| <= 1, 1 <= H <= N, van der Corput:

(4.4) |(1/N) sum_n z_n|^2 <= (1+H/N)(1/H+(2/H) sum_(h=1..H-1) |(1/N) sum_n z_(n+h)conj(z_n)|).

- (4.4) <= H sum_n z_n = sum_j sum_(h=0..H-1) z_(j+h); at most N+H-1 inner sums nonzero. Apply Cauchy-Schwarz, expand squared moduli, bound each off-diagonal correlation in absolute value.

[p. 5-6] **Proposition 4.2.** For each p in P choose a character pair (u_p,χ_p) as in Lemma 2.1. If at least one pair is nontrivial, then for some δ > 0,

(4.5) sum_(A<=n<A+N) e(βn) prod_(p in P) (e(u_p E_p(n)/r_p) χ_p(U_p(n))) ≪ N^(1-δ),

uniformly for A in N_0, N >= 1 and β in R.
[note: p. 5 writes (4.5) without modulus bars; the Vinogradov bound is in magnitude, as in its proof.]

- g(n) = e(β' n) prod_p f_p(n) for real β' <= (2.2).
- Choose p_* with nontrivial pair; take 0 < η <= 1/4 for which Proposition 3.2 holds in this base. For positive integer H choose powers

(4.b) L_p = p^(k_p) ≍_p H^(1+η),  L = prod_(p in P) L_p.

- For sufficiently large H: k_p >= b_p-1, H < L_p/p^(b_p-1) for every p.
- For 1 <= h <= H replace each f_p(n+h)conj(f_p(n)) by its periodic version; normalized average changes by O(sum_p h/L_p + h/N) <= Lemma 4.1, fixed prime-power-dependent constants. Requiring both n and n+h in the interval changes full average by at most h/N.
- Product of periodic ratios has period L; interval average differs from complete period average by O(L/N), uniformly in A.
- Complete period average = prod_p c_p(h) <= CRT, pairwise coprime L_p, where

(4.c) c_p(h) = (1/L_p) sum_(a=0..L_p-1) f_(p,[k_p])(a+h) conj(f_(p,[k_p])(a)).

- Linear twist contributes only e(β'h); |c_p(h)| <= 1. The absolute normalized correlation of g restricted to the interval is at most

(4.6) |c_(p_*)(h)| + O(sum_p h/L_p + h/N + L/N).

- Every discrete Fourier coefficient of f_(p_*,[k_(p_*)]) is bounded by K L_(p_*)^(-η) <= Proposition 3.2.
- (4.2)-(4.3), (4.b) =>

(4.d) (1/H) sum_(h=1..H) |c_(p_*)(h)| ≪ (L_(p_*)/H)^(1/2) L_(p_*)^(-η) ≪ H^(-η/2-η^2).

- Set s = |P|, H = floor(N^(1/(2s(1+η)))); then L ≪ N^(1/2), H/L_p ≪ H^(-η).
- Average (4.6) in (4.4), using (4.d):

(4.e) |(1/N) sum_(A<=n<A+N) g(n)|^2 ≪ H^(-1) + H^(-η/2-η^2) + H^(-η) + H/N + N^(-1/2) ≪ N^(-η/(4s(1+η))).

- Square root proves (4.5), e.g. δ = η/(8s(1+η)). Absorb N too small for these choices by increasing implied constant; no bound depends on A or β.

## Computations

[p. 1-7] No computational experiments, ranges, timings or numerical results reported.

## Remarks

[p. 2] **Remark 1.4.** n ≡ c (mod Q) allows any fixed restriction on finitely many terminal digits, or other fixed periodic restriction on the index, by a union of residue classes. No independence from unrestricted digit-sum conditions is asserted. Parameters do not grow with N. Results concern fixed local data and give no conclusion about isolated solutions of n!+1 = x^2.

## Cites

[p. 2, 7] No external results are invoked in the proofs. The reference used to identify the application is:

[2] Hajdu and Papp 2018: Problems 2 and 3, the densities obtained by Theorem 1.2 for Q = 1, respectively t = 0 and arbitrary t.
