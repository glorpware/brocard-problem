L025 | pp 1-12 of 12 | done

# Computational Approaches to the Brocard–Ramanujan Equation n! + 1 = m^2: Algorithms, Complexity, and Experimental Evidence

## Results
[p. 2] The problem is to determine all positive integers n, m with

(1) n! + 1 = m^2.

[p. 3] Known solutions: 4! + 1 = 25 = 5^2, 5! + 1 = 121 = 11^2, 7! + 1 = 5041 = 71^2. No others are known.

Lemma 2. Let (n,m) solve (1) with n >= 2. Then:
- (i) m is odd; writing m = 2t + 1 gives t(t+1) = n!/4 for n >= 4.
- (ii) For every prime p <= n, m ≡ ±1 (mod p^v_p(n!)), where v_p(n!) is given by Legendre's formula (2).
[note: the statement of (ii) is false for p = 2, including (n,m) = (4,5); retained as printed.]

Theorem 5 (Overholt, 1993; conditional). Conjecture 4 implies that (1) has only finitely many solutions.

[p. 5] Proposition 8. The naive search to bound N operates on integers of Θ(n log n) bits at step n and, with quasi-linear arithmetic M(b) = Õ(b), runs in Õ(N^2) bit operations.

Lemma 9 (Local certificate). If n! + 1 = m^2, then for every prime p not dividing m, ((n!+1)|p) = (m^2|p) = +1. Equivalently, if there exists a prime p with ((n!+1)|p) = -1, then n! + 1 is not a perfect square and n is eliminated.

[p. 7] Proposition 10. Under the fair-coin model, for a non-solution n:
- (i) Pr[n survives all k tests] = 2^(-k); expected false survivors in [1,N] <= N 2^(-k).
- (ii) The number of Legendre-symbol evaluations needed to eliminate n (Algorithm 1, inner loop) is geometric with mean 2.
- (iii) The total number of test primes a value passes is distributed as Bin(k,1/2), with mean k/2.

Hence the sieve to N performs Θ(kN) modular multiplications for residue maintenance and an expected (2+o(1))N symbol evaluations to eliminate non-solutions. With word-sized primes, each modular operation takes O(1) machine instructions, and total cost O(N(k+log p_max)) = Õ(N).
[note: these are model-dependent cost claims, not an unconditional bit-complexity theorem; the finite test loop is truncated, and the bound requires control of k, p_max and exact verification costs.]

[p. 5] The paper reports the unconditional exclusion of 7 < n < 10^15 [10,15,16]; (1) remains open. Its own experiments cover n <= 10^6. [note: the historical exclusion bound is reported by the paper, not independently verified here.]

## Notation
[p. 2-7]
- B = {(n,m) : n! + 1 = m^2}, with n,m in N; n is the factorial index, m the square root.
- v_p(n!) is the p-adic valuation; e = v_p(n!).
- rad(k) = prod_(p|k) p, for nonzero integer k; θ(n) is the first Chebyshev function, sum_(p<=n) log p.
- ε, K_ε are the parameters of abc; C_ε, D_ε the derived constants in Theorem 5.
- X_n = n! in the random-integer model; E_(>=N0) the heuristic expected solution count for n >= N0.
- N is the inclusive search bound; M(b) is the bit cost of multiplying two b-bit integers, M(b) = Õ(b) with modern arithmetic. Õ suppresses polylogarithmic factors.
- F = n!, s = floor(sqrt(F+1)); p_1 < ... < p_k are test primes > N, p_max the largest; f_j = n! mod p_j (also f_p for prime p).
- (a|p) is the Legendre symbol; S is the survivor set; Bin(k,1/2) is the fair binomial distribution; S_j is the set passing prime p_j.
- 2 = a_0 < a_1 < ... < a_r = N+1 are segment boundaries; f_j(a_i) = (a_i-1)! mod p_j is a checkpoint.

## Proofs

[p. 2] Definition 1. A pair (n,m) in N x N is a Brown number if it satisfies (1). The Brocard–Ramanujan problem asks for B = {(n,m) : n! + 1 = m^2}.

[p. 3] Lemma 2. Let (n,m) solve (1) with n >= 2. Then (i) m is odd, and writing m = 2t + 1 gives t(t+1) = n!/4 for n >= 4; (ii) for every prime p <= n, m ≡ ±1 (mod p^v_p(n!)), where

(2) v_p(n!) = sum_(i>=1) floor(n/p^i).

Proof:
- m^2 = n! + 1 is odd, hence m odd <= n >= 2 gives 2 | n!.
- m-1 = 2t, m+1 = 2t+2 <= m = 2t+1.
- n! = m^2-1 = (m-1)(m+1) = 4t(t+1) <= (1).
- t(t+1) = n!/4 <= 4 | n! for n >= 4.
- Fix prime p <= n, e = v_p(n!) from (2); m^2 = n!+1 ≡ 1 (mod p^e) <= p^e | n!.
- x^2 ≡ 1 (mod p^e) has exactly x ≡ ±1 (mod p^e) <= (Z/p^e Z)^× is cyclic for odd p; the paper says p = 2 is handled by (i).
- m ≡ ±1 (mod p^e) <= preceding congruence.
[note: (i) does not establish (ii) at p = 2. At n = 4, m = 5, v_2(4!) = 3 and 5 is neither 1 nor -1 mod 8. This also affects the later suggested small-prime filter.]

[p. 3] Remark 3. Combining m ≡ ±1 (mod p) for all primes p <= n with CRT is said to force m ∓ 1 divisible by the primorial prod_(p<=n) p = e^θ(n), while m ≈ sqrt(n!); the two constraints are very restrictive. The paper associates this with Gérardin's nineteenth-century estimate [4] and incomplete elementary attempts using Wilson's theorem (p-1)! ≡ -1 (mod p) to constrain n! mod p.
[note: the signs can vary by prime; CRT does not force the entire primorial to divide one of m-1, m+1. The source assertion is retained.]

[p. 3] Conjecture 4 (abc conjecture). For every ε > 0 there exists K_ε > 0 such that for all coprime positive integers a,b,c with a+b=c,

(4.a) c < K_ε rad(abc)^(1+ε).
[note: (4.a) is an auxiliary label, not a source equation number.]

[p. 3-4] Theorem 5 (Overholt, 1993; conditional). Conjecture 4 implies that the Brocard–Ramanujan equation (1) has only finitely many solutions. Overholt [8] used weak Szpiro; this proof uses abc in the Masser–Oesterlé formulation [21,22].

Proof:
- Suppose (n,m) solves (1), n >= 2; take a = 1, b = n!, c = m^2 = n!+1.
- a+b=c, gcd(1,n!) = 1 <= (1); the triple is admissible.

(3) rad(abc) = rad(n! m^2) <= rad(n!) rad(m^2) = rad(n!) rad(m) <= rad(n!) m.

- (3) <= radical product bound and rad(m) <= m.
- rad(n!) = prod_(p<=n) p = e^θ(n).

(4) prod_(p<=n) p < 4^n (n >= 1).

- (4) <= classical explicit bound from Erdős's proof of Bertrand's postulate.
- rad(abc) < 4^n m <= (3), (4).
- Fix ε in (0,1).
- m^2 = c < K_ε (4^n m)^(1+ε) = K_ε 4^((1+ε)n) m^(1+ε) <= Conjecture 4.
- m^(1-ε) < K_ε 4^((1+ε)n) <= divide by m^(1+ε).
- m < K_ε^(1/(1-ε)) 4^(((1+ε)/(1-ε))n) = C_ε D_ε^n <= take power 1/(1-ε).
- log m = O_ε(n) <= preceding bound.
- m = sqrt(n!+1) > sqrt(n!) <= (1).
- log n! = n log n - n + O(log n) <= Stirling.
- log m > (1/2) log n! = (1/2)n log n (1+o(1)) <= preceding two steps.
- (1/2)n log n (1+o(1)) = O_ε(n), i.e. log n = O_ε(1) <= compare bounds.
- This fails for sufficiently large n, so finitely many n satisfy (1) <= log n unbounded.

[p. 4] Remark 6. The proof uses only radical bound (4) and super-exponential growth of n!. With rad(n!)rad(m) replaced by rad(n!)rad(P(m)), the same template is said to yield Luca [11]: under abc, n! = P(x) has finitely many solutions for any P in Z[x] of degree >= 2; and Dąbrowski [9]: under abc, n! + A = m^2 has finitely many solutions for each fixed A.
[note: Section 2.4 restricts Dąbrowski's statement to fixed non-square A; the remark does not. The generalizations are asserted here, not proved by the given replacement.]

[p. 4] Section 2.3: random-integer heuristic.
- X_n = n!, model n!+1 as random near X_n; consecutive squares near X are spaced approximately 2 sqrt(X).
- Probability of a square ≈ 1/(2 sqrt(X)) <= reciprocal spacing.
- Treat distinct n as independent; expected number of solutions with n >= N0:

(5) E_(>=N0) ≈ sum_(n>=N0) 1/(2 sqrt(n!)).

- Convergence is super-exponential; E_(>=8) ≈ 3.7 x 10^(-3), E_(>=50) ≈ 3.3 x 10^(-33) (Table 4).

[p. 4] Remark 7 (Limits of the heuristic). Only suggestive: n!+1 is not random (Wilson's theorem and Lemma 2 constrain residues), and squares it must hit are not independent across n. Formula (5) predicts E_(>=4) ≈ 0.18 < 1, yet there are three genuine solutions at small n. Small factorials deviate strongly from the model. The heuristic explains the absence of large solutions but not the small-solution cluster; it is not a proof.

[p. 5] Section 3.1: naive method. Maintain F = n!, multiply once per n, compute s = floor(sqrt(F+1)) and test s^2 = F+1.

Proposition 8. The naive search to bound N operates on integers of Θ(n log n) bits at step n and, with quasi-linear arithmetic M(b) = Õ(b), runs in Õ(N^2) bit operations.

Proof:
- log_2(n!) = Θ(n log n) <= Stirling.
- Updating F <- F*n costs Õ(n log n) = Õ(n) <= M(b) = Õ(b).
- Integer square root of Θ(n log n)-bit integer costs O(M(n log n)) = Õ(n) <= Newton iteration.
- sum_(n<=N) Õ(n) = Õ(N^2) <= sum per-step costs.
- At N = 10^12 the paper estimates order 10^24 bit operations; stores Θ(n log n) bits at step n; useful as oracle for rare sieve survivors.

[p. 5] Lemma 9 (Local certificate). If n!+1 = m^2, for every prime p not dividing m, ((n!+1)|p) = (m^2|p) = +1. Equivalently, if there exists a prime p with ((n!+1)|p) = -1, then n!+1 is not a perfect square and n is eliminated.

- ((n!+1)|p) = (m^2|p) = +1 <= (1), nonzero square mod p.
- Reject n if a -1 occurs; +1 or 0 passes, since a square can be divisible by p.
[note: Legendre symbols are defined for odd primes; the algorithm uses primes > N.]

[p. 6] Algorithm 1. Quadratic-residue sieve for n!+1 = m^2 (with early termination).
Input N; p_1 < p_2 < ... < p_k, all > N. Output S of survivors n <= N (every solution lies in S).

    f_j <- 1 for j = 1,...,k  # n! mod p_j initialized at 0!
    S <- empty
    for n = 2,...,N:
        for j = 1,...,k:
            f_j <- (f_j*n) mod p_j
        survives <- true
        for j = 1,...,k:
            if ((f_j+1)|p_j) = -1:
                survives <- false; break
        if survives:
            verify n exactly: test floor(sqrt(n!+1))^2 = n!+1; add n to S
    return S

[note: line 14 as printed does not explicitly condition insertion on a successful exact check. The stated output is the survivor set, not necessarily the solution set. The loop starts at 2; 1 is trivial.]

- p > N => p does not divide n! for n <= N, so n! mod p != 0; symbols are ±1 except the claimed rare event p | n!+1.
- p <= n => n! ≡ 0, n!+1 ≡ 1 (mod p), so symbol +1 and no rejection. [note: a prime <= N but > n is still potentially useful at that n.]
- f_p <- f_p*n (mod p) advances one index, O(1) modular multiplication per prime; all k residues are advanced regardless of early termination.
- Legendre evaluation methods (both O(log p) as stated): Euler's criterion (a|p) ≡ a^((p-1)/2) (mod p), binary exponentiation, with Montgomery multiplication [19] for word-sized p (Matson [15]); or quadratic reciprocity via binary-GCD-style Jacobi-symbol reduction (shifts, additions, small multiplications) [20].

[p. 6-7] Proposition 10. For fixed non-square integer X, quadratic reciprocity / Chebotarev for Q(sqrt(X))/Q gives (X|p) = +1 for asymptotically half of all primes. Model the k symbols ((n!+1)|p_j) for a non-solution n as independent fair ±1 variables. Under this model:
- (i) Pr[survives k tests] = 2^(-k); expected false survivors in [1,N] <= N 2^(-k).
- (ii) Number of Legendre-symbol evaluations needed to eliminate n (Algorithm 1, inner loop) is geometric with mean 2.
- (iii) Total number of test primes passed is Bin(k,1/2), mean k/2.
Hence Θ(kN) modular multiplications, expected (2+o(1))N symbol evaluations; with word-sized primes each modular operation uses O(1) machine instructions; total O(N(k+log p_max)) = Õ(N).

Proof:
- Pr[all +1] = 2^(-k) <= independence.
- Expected false survivor count <= N 2^(-k) <= linearity of expectation over n <= N.
- First -1 has geometric distribution, success probability 1/2; mean 1/(1/2) = 2 <= fair independent trials.
- Count of +1 among k fair independent trials is Bin(k,1/2) <= model.
- Θ(kN) modular multiplications <= all k residues maintained per index.
- 2+o(1) symbol evaluations per value on average, O(log p_max) machine operations each <= (ii), evaluation methods.
- Additional survivor cost O(N 2^(-k)(k log p_max + M(N log N))) is claimed negligible <= expected false survivor count and exact oracle.
- O(N(k+log p_max)) = Õ(N) <= sum.
- k = 40, N = 10^12 => expected N 2^(-k) ≈ 0.9 false survivors; every candidate passing all tests is checked exactly, any genuine solution is found.
- Claimed gain: Õ(N^2) to Õ(N), a full factor N.

[note: equidistribution for fixed X over all primes does not establish independent fair symbols at a fixed finite set of primes just above N, uniformly in n. Zeros are ignored in this model but allowed in Algorithm 1. The first-failure index is geometric for unbounded trials, not the actual finite loop; a survivor incurs k tests without elimination. N 2^(-k) bounds an expectation, not the realized count; true solutions also pass. The stated total cost assumes suitable growth of k and p_max, negligible exact-oracle costs, and word arithmetic. The bound M(N log N) for exact verification does not account explicitly for constructing N! from scratch. These qualifications do not affect the soundness of a -1 certificate.]

[p. 7-8] Section 3.4: refinements and parallelization.
- Complementary small-prime constraints: a surviving n must admit m ≡ ±1 (mod p^v_p(n!)) for all p <= n (Lemma 2(ii)); the paper proposes sharpening exact verification this way. [note: p = 2 issue above; no concrete additional rejection algorithm or cost supplied.]
- Prime-parallel: each worker streams n = 2,...,N for one p_j, maintains f_j, records S_j = {n : ((f_j+1)|p_j) != -1}; S = intersection_j S_j. No communication until intersection, but every prime tests every n, losing early termination.
- Range-parallel: partition [2,N]; one sequential residue-only pass computes f_j(a_i) = (a_i-1)! mod p_j, then independent segments start from their checkpoints and use early termination, retaining the claimed two evaluations/value.

[p. 8] Algorithm 2. Checkpointed residues for range-parallel search.
Input N; p_1,...,p_k > N; 2 = a_0 < a_1 < ... < a_r = N+1.
Output starting residues f_j(a_i) = (a_i-1)! mod p_j for each segment i and prime j.

    f_j <- 1 for j = 1,...,k; i <- 0
    for n = 2,...,N:
        if n = a_i:
            record (f_1,...,f_k) as start of segment i; i <- i+1
        for j = 1,...,k:
            f_j <- (f_j*n) mod p_j
    dispatch each segment with recorded residues to Algorithm 1 restricted to that range

[note: a_r = N+1 is the terminal boundary and not a segment start; no checkpoint there is recorded by the loop. The sequential pass already costs Θ(kN) modular updates; the segment pass repeats residue maintenance.]

## Computations
[p. 5-7] Historical search: Berndt–Galway [10] used the QR sieve (n < 10^9); Matson [15] used the first 40 primes > 10^12, all fitting in 64 bits, with Euler/Montgomery arithmetic; Epstein–Glickman [16] open implementation reported n < 10^15. GMP is proposed for exact survivors; PARI/GP and SageMath for prototypes; hand-tuned C for production.

[p. 8] Original experiments: CPython 3.12, native arbitrary-precision integers and built-in modular exponentiation pow, single CPU core, no low-level optimization. Absolute timings are conservative. No hardware specification, program listing or raw experiment data supplied in the paper.

Section 4.1, Table 1: exact verification.

| n | n!+1 | m | equality |
|---:|---:|---:|:---|
| 4 | 25 | 5 | yes |
| 5 | 121 | 11 | yes |
| 7 | 5041 | 71 | yes |

- Exhaustive arbitrary-precision search 1 <= n <= 10^4 gives {4,5,7}.
- QR sieve on same range, k = 50 primes immediately above 10^4, returns survivors {4,5,7}, no spurious survivors; model predicts 10^4 * 2^(-50) ≈ 10^(-11).

[p. 8-9] Section 4.2, Table 2: 2 <= n <= 10^5, k = 40 primes each > 10^5; record number of symbols +1 or 0 for each n. Observed fraction passing >= t versus Bin(40,1/2) upper tail:

| t | observed | binomial | absolute difference |
|---:|---:|---:|---:|
| 10 | 0.999730 | 0.999660 | 0.000070 |
| 12 | 0.996670 | 0.996787 | 0.000117 |
| 14 | 0.980580 | 0.980761 | 0.000182 |
| 16 | 0.922149 | 0.923070 | 0.000921 |
| 18 | 0.782938 | 0.785205 | 0.002267 |
| 20 | 0.563506 | 0.562685 | 0.000820 |

- Maximum absolute deviation 2.3 x 10^(-3); no non-solution passed all 40; worst non-solution passed 34/40 at n = 23,826.
- Paper interprets this as confirming fair-coin model and 2^(-k) false-survivor rate. [note: these central-tail comparisons and absence of rare survivors do not establish the extreme-tail probability or independence.]

[p. 8-9] Section 4.3: Algorithm 1 on 2 <= n <= 10^6, k = 40 primes; survivors {4,5,7}; no Brown number in 7 < n <= 10^6. Total 2,000,665 symbol evaluations, average 2.001/value, 7.1 s on one interpreted core. For a genuine search to 10^12–10^15 paper says primes must exceed bound, e.g. Matson's first 40 > 10^12, i.e. 40-bit rather than 20-bit test primes; claimed implementation-independent invariant is two evaluations/value. [note: 40 bits suffice near 10^12, not near 10^15; prime choice is part of this algorithm, not a necessary condition on all QR searches.]

[p. 9] Section 4.4, Table 3: identical ranges, verified-identical output, wall-clock seconds on one interpreted core.

| N | naive (s) | sieve (s) | speedup |
|---:|---:|---:|---:|
| 2,000 | 0.136 | 0.0135 | 10.1x |
| 4,000 | 1.048 | 0.0266 | 39.4x |
| 8,000 | 7.198 | 0.0602 | 119.6x |
| 16,000 | 48.076 | 0.1092 | 440.1x |

- Naive time multiplies by roughly 6.7–7.7 per doubling of N; empirical exponent near 2.8, attributed to CPython Karatsuba multiplication and per-step square root. Sieve time near-linear; reported speedup 10x to 440x, said to increase without bound as Õ(N^2) vs Õ(N) analysis requires. [note: timings in this finite range do not prove an asymptotic lower bound or unbounded speedup; Proposition 8 uses quasi-linear arithmetic, unlike the benchmark.]

[p. 9-10] Section 4.5, Table 4: (5) evaluated with high-precision arithmetic to 60 significant digits (table reports three).

| N0 | E_(>=N0) |
|---:|---:|
| 4 | 1.77 x 10^(-1) |
| 8 | 3.69 x 10^(-3) |
| 10 | 3.73 x 10^(-4) |
| 13 | 8.61 x 10^(-6) |
| 20 | 4.09 x 10^(-10) |
| 50 | 3.33 x 10^(-33) |

[p. 9-10] Section 4.6: Matson [15] reports first n passing 38/40 tests = 208,463,325,489; first passing 39/40 = 246,433,859,065; none passed all 40 in 7 < n < 4 x 10^11. Near-misses are interpreted as expected sieve noise, not progress toward a solution.

## Remarks
[p. 5] Section 2.4: related results as stated in the paper.
- Dąbrowski [9]: under abc, n!+A = m^2 has finitely many solutions for each fixed non-square A.
- Luca [11]: under abc, n! = P(x) has finitely many solutions for any P in Z[x], deg P >= 2.
- Berend–Harmse [13]: unconditional finiteness for irreducible P and certain reducible P; Berend–Osgood: attainable n have density zero; Takeda [17]: further finiteness results.
- Cushing–Pascoe [14]: under abc, n!+K is powerful (of form a^2 b^3) for only finitely many n for each fixed K.
- Kihel–Luca [12]: n_1!+...+n_r! = m^2 and related variants; Takeda [18]: norm-form analogue.

[p. 9-10] Limitations: a completed search to N only excludes 7 < n <= N, not all n > 7. Theorem 5 is ineffective as stated; qualitative abc yields existence of a finite bound but no specified numerical largest n, so cannot certify a particular search as exhaustive. An effective explicit abc bound could in principle be followed by exhaustive QR search. The local certificate idea is proposed for shifted squares, low-degree polynomial values and multi-factorial sums after adaptation to the relevant ring.

[p. 10-11] Future directions:
- Montgomery or Barrett reduction on 64-bit words, SIMD across primes, GPUs for Θ(kN) residue updates.
- Combine primes p > N with small-prime conditions of Lemma 2(ii) and higher-power-residue tests to reduce survivors below 2^(-k) at equal arithmetic budget. [note: proposed only; no proof that such additional tests are necessary conditions for squares or achieve the stated rate.]
- Sharpen unconditional solution-counting estimates toward absolute finiteness, inspired by Berend–Osgood density bounds and Bui–Pratt–Zaharescu (no numbered reference supplied).
- Lean/Mathlib formalization and machine-checked large-scale search certificates.

## Cites
[p. 11-12] References actually invoked for mathematical or computational claims:
- [4] Gérardin 1906: earlier estimate using congruence conditions (Remark 3).
- [8] Overholt 1993: conditional finiteness via weak Szpiro (Theorem 5).
- [9] Dąbrowski 1996: conditional shifted-square finiteness.
- [10] Berndt & Galway 2000: QR sieve and earlier search bound.
- [11] Luca 2002: polynomial-factorial conditional finiteness.
- [12] Kihel & Luca 2008: variants involving factorial sums.
- [13] Berend & Harmse 2006: unconditional polynomial-factorial finiteness results.
- [14] Cushing & Pascoe 2016: powerful numbers under abc.
- [15] Matson 2017: QR search, test-prime choice, near-miss counts.
- [16] Epstein & Glickman 2020: software repository and reported search bound.
- [17] Takeda 2021: additional polynomial-factorial finiteness results.
- [18] Takeda 2023: norm-form analogue.
- [19] Montgomery 1985: modular multiplication without trial division.
- [20] Cohen 1993: Jacobi-symbol computation.
- [21] Masser 1985; [22] Oesterlé 1988: abc formulation.
