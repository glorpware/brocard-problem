L070 | pp 1-12 of 12 | done

# Some results on pseudosquares

## Results

[p. 1] For odd prime p, the pseudosquare L_p is the least positive nonsquare integer satisfying
(i) L_p ≡ 1 (mod 8);
(ii) (L_p|q)=1 for all odd primes q<=p.
(iii) Least positive nonsquare as above.
L_p unbounded as p increases [10]. Under ERH, a nonsquare must fail to be a square modulo a small prime [8].

[p. 2] Throughout Section 2, N is an odd positive integer.

Theorem 2.1. If all factors (not necessarily prime factors) of N are below L_p, and {-1,2,-3,...,(-1)^((p-1)/2)p} can be divided into two classes A={a_1,...,a_r}, apparent residues of N, and B={b_1,...,b_n}, apparent nonresidues of N, such that every a_i is a quadratic residue of N and every b_i b_j is a quadratic residue of N, then N is a prime or prime power. [10]

[p. 3] For any prime p define M_p:
(i) (q|M_p)=1 (Jacobi symbol) for all primes 2<=q<=p;
(ii) M_p is the least positive nonsquare integer satisfying (i).

Theorem 2.2. (Selfridge–Weinberger test [23]) If
(1) all prime factors of N must exceed B,
(2) N/B<=M_p,
(3) p_i^((N-1)/2) ≡ ±1 (mod N) for all primes p_i with 2<=p_i<=p,
(4) p_j^((N-1)/2) ≡ -1 (mod N) for some prime p_j with 2<=p_j<=p,
then N is a prime or prime power.

Theorem 2.3. [3] Let G be a nontrivial subgroup of Z/(m)* such that n in G for all 0<n<x. If ERH holds, then x<2(log m)^2.

(2.1) M_p > e^(sqrt(p/2)) under ERH.
For B=1, this gives a deterministic polynomial-time (in log N) primality test via Theorem 2.2 under ERH.

[p. 4] Theorem 2.7. If
(1) all prime divisors of N exceed B,
(2) N/B<L_p for some prime p,
(3) p_i^((N-1)/2) ≡ ±1 (mod N) for all primes p_i with 2<=p_i<=p,
(4) 2^((N-1)/2) ≡ -1 (mod N) when N≡5 (mod 8); p_j^((N-1)/2) ≡ -1 (mod N) for some odd p_j<=p when N≡1 (mod 8),
then N is a prime or prime power.

For odd primes p define negative pseudosquares N_p [18]:
(i) N_p ≡ -1 (mod 8);
(ii) (-N_p|p_i)=1 for all odd primes 2<p_i<=p;
(iii) N_p is the least positive integer satisfying (i),(ii).

[p. 5]
(2.2) M_p=min{L_p,N_p}.
(2.3) L_p > e^(sqrt(p/2)) (under ERH by (2.1),(2.2); authors ask for an unconditional bound of this type).
Theorem 2.7 with B=1 gives a simple primality test when N<L_p; it may be better than Theorem 2.2 when L_p>N_p. Practical range suggested: N<10^26 or thereabouts.

[p. 7–9] MSSU computations extend positive pseudosquares from L_223 through L_271 and negative ones through N_269 (Tables 4.1,4.2 below); least prime solutions also computed where available.
[p. 9–11] Heuristic growth of L_p for p=p_n: L_p≈2e^γ 2^n log p, hence L_p of order 2^((p/log p)(1+o(1))) in the stated heuristic sense. Numerical data support growth faster than (2.3); not an unconditional asymptotic theorem.

## Notation

[p. 1–2] L_p,N_p,M_p defined in Results; p_i ith prime (p_1=2 in Section 4), ERH Extended Riemann Hypothesis, (a|q) Legendre symbol for odd prime q, (a|N) Jacobi symbol for odd positive N; a^s || b means a^s divides b exactly (a prime in the uses below).

For odd prime p, (-1)^((p-1)/2)p is an apparent (quadratic) residue of N if (N|p)=1, apparent nonresidue if (N|p)=-1. -1 is an apparent residue/nonresidue according as (-1|N)=1/-1; likewise 2 and -2 by (2|N),(-2|N). For prime N, apparent residues and nonresidues are genuine quadratic residues and nonresidues by quadratic reciprocity.

[p. 5] General sieving problem: pairwise coprime positive integers m_1,...,m_k, R_i={r_i1,...,r_(i n_i)} a set of n_i admissible residues mod m_i, A,B integers with A<B. Find x with A<=x<=B and x (mod m_i) in R_i for i=1,...,k. Ring for m_i is the list {0,1,...,m_i-1} (called reduced residues in the paper). K_p defined by L_p=1+24K_p.

[p. 7] K=Q(sqrt(D)), h(D) its class number, d its discriminant, χ(n)=(d|n) Kronecker symbol. L(s,χ)=sum_(n=1..inf) χ(n)n^(-s); L(1,χ) its value at s=1. γ Euler's constant. Upper Littlewood Index (ULI) [21] = L(1,χ)/(2e^γ loglog |d|).

## Proofs

### Theorem 2.1.
[p. 2]
- Hall's rigorous version of Kraitchik's test <= [10]; proof not reproduced in this paper.
- Beeger [7] used the test to prove primality of a 13-digit factor of 12^45+1.
- Difficulty: determining whether m is a quadratic residue of N, formerly via trial-and-error representations of multiples of N as x^2-m^k y^2; S-W test avoids this.

### Theorem 2.2.
[p. 3]
- Selfridge–Weinberger test <= [23]; proof referred there. Paper provides Lemmas 2.4–2.6 as main ideas, then proves Theorem 2.7 similarly.
- Randomized version in [14].

### Theorem 2.3 and (2.1).
[p. 3]
- Theorem 2.3 <= Bach [3]; proof not reproduced.
- G={k in Z/(M_p)* : (k|M_p)=1}.
- M_p nonsquare => some odd prime q with q^a || M_p and a odd.
- Choose quadratic nonresidue t mod q; r≡t (mod q^a), r≡1 (mod M_p/q^a) by CRT.
- r in Z/(M_p)* and (r|M_p)=-1 => G is a nontrivial subgroup in the sense used in Theorem 2.3.
- For all 0<n<p, n in G <= definition of M_p and multiplicativity.
- p<2(log M_p)^2 <= Theorem 2.3 under ERH => (2.1).
- Paper: if N<M_p, there is some prime 2<=q<=p with (q|N)!=1 <= definition of M_p. [note: this argument needs N nonsquare; the following application is to prime N.]
- If N prime, either (q|N)=-1 and q^((N-1)/2)≡-1 (mod N), or q=N. In latter case choose prime r<q with (r|q)=-1 => r^((N-1)/2)≡-1 (mod N).
- Authors conclude that for B=1 and prime N<M_p, conditions (3),(4) of Theorem 2.2 must hold; hence (2.1) gives deterministic polynomial-time prime test for B=1. [note: condition (3) as printed includes p_i=N if N<=p, giving 0 rather than ±1; no preliminary handling of this case is described.]

### Lemma 2.4.
[p. 3] Let 2^s || N-1 (s>=1), and suppose some c in Z satisfies c^((N-1)/2)≡-1 (mod N). If q is a prime divisor of N, then 2^s | q-1.
- [note: lemma stated without proof in the paper; part of the proof sketch referring to [23].]

### Lemma 2.5.
[p. 4] Let 2^s || N-1 (s>=1), and suppose some c in Z satisfies c^((N-1)/2)≡±1 (mod N). If (c|q)!=1 for some prime factor q of N with q≡1 (mod 2^s), then 2^s || q-1.
- [note: lemma stated without proof.]

### Lemma 2.6.
[p. 4] If 2^s || N-1 (s>=1), 2^s || q_1-1, 2^s || q_2-1, where q_1,q_2 are primes and c is some integer with (c|q_1 q_2)!=1, then c^((N-1)/2) not ≡ ±1 (mod q_1 q_2).
- [note: lemma stated without proof.]

### Theorem 2.7.
[p. 4]
- Assume N neither prime nor prime power.
- If N≡-1 (mod 4), (-1)^((N-1)/2)≡-1 (mod 4) [note: paper prints modulus 4 here rather than N].
- If N not ≡-1 (mod 4), there exists c in Z with c^((N-1)/2)≡-1 (mod N) <= (4).
- Write 2^s || N-1. All primes q | N satisfy q≡1 (mod 2^s) <= Lemma 2.4.
- Any q | N has q<N/B<L_p <= (1),(2) and N not prime. For q≡1 (mod 8), some p_k<=p has (p_k|q)=(q|p_k)!=1 <= definition of L_p and quadratic reciprocity. For q≡5 (mod 8), (2|q)=-1; for q≡-1 (mod 4), (-1|q)=-1.
- Lemma 2.5 and condition (3) =>
(2.7.a) N=1+2^s t=prod_(i=1..k) q_i, q_i=1+2^s t_i, 2 not dividing t_i, q_i prime (i=1,...,k).
- t odd => k odd by reducing (2.7.a) mod 2^(s+1); k>=3 since N not prime.
- At least two distinct primes q_1,q_2 with q_1 q_2 | N and q_1 q_2<N/B<L_p <= N not prime power, k>=3 and (1),(2).
- If q_1 q_2≡1 (mod 8), some prime p_k<=p has (p_k|q_1 q_2)=(q_1 q_2|p_k)!=1 <= definition of L_p, quadratic reciprocity. If q_1 q_2≡5 (mod 8), (2|q_1 q_2)=-1; if q_1 q_2≡-1 (mod 4), (-1|q_1 q_2)=-1.
- Contradiction <= Lemma 2.6, condition (3) (and -1 case as above).
- Conversely, for prime N condition (3) holds by Euler's criterion; if N≡5 (mod 8), 2^((N-1)/2)≡-1 (mod N). For prime N≡1 (mod 8) and N<L_p, (p_k|N)=-1 for some odd p_k<=p by same reasoning as earlier.
- Thus B=1 and prime N<L_p imply conditions (3),(4), as stated. [note: same p_i=N caveat as in Theorem 2.2; the definition of L_p alone gives a symbol different from 1, which can be 0.]

### (2.2), (2.3).
[p. 5]
- (p_i|L_p)=(p_i|N_p)=1 for all primes 2<=p_i<=p <= quadratic reciprocity and definitions.
- M_p=min{L_p,N_p} <= definitions and quadratic reciprocity, as asserted in the paper.
- L_p>=M_p>e^(sqrt(p/2)) under ERH <= (2.2),(2.1).
- Sufficiently rapid L_p growth => deterministic polynomial-time test for N by Theorem 2.7. With table of L_p, test easy to implement even on pocket calculator.

### (4.1) and heuristic growth.
[p. 8] Let p_i be ith prime (p_1=2). Assume solutions of
(4.1) x≡1 (mod 8), (x|p_i)=1 (i=1,...,n)
are equidistributed in 0<x<8p_2 p_3 ... p_n (fluctuations expected). [note: p_1=2 included in printed symbol range; x≡1 mod 8 already imposes the corresponding supplementary condition.]
- For p=p_n, L_p≈8p_2...p_n/S, S the number of solutions of (4.1) in this region. Footnote 2: assumes the least solution of (4.1) is not a perfect square. [note: x=1 itself satisfies the local conditions; this is a heuristic assumption, not a proof of nonsquare spacing.]
[p. 9]
- S=prod_(i=2..n)((p_i-1)/2) <= CRT and counts of nonzero quadratic residues.
- L_p≈2^(n+1) prod_(i=1..n) p_i/(p_i-1) <= substitute S and p_1=2.
- L_p≈c_1 2^n log p with c_1=2e^γ <= Mertens' theorem.
- p_n~n log n => log(L_p/log n)≈n(log 2+o(1))+c_2, c_2=γ+log 2.
[p. 10]
- n~p_n/log p_n => heuristic L_p growth of form 2^((p/log p)(1+o(1))); numerical support from Figure 4.10.
[p. 11]
- Alternative heuristic [4]: if pseudosquares provide extreme values of G(p), where G(n) is smallest x such that primes<=x generate the multiplicative group mod n, and G(n) asymptotically <= (log 2)^(-1)log n loglog n (p. 2), then p≈log L_p loglog L_p/log 2; hence log L_p≈p log 2/log p.

## Computations

[p. 5–7] Manitoba Scalable Sieve Unit (MSSU).
- Naive pseudosquare sieve: m_1=8, m_i=p_i (i>=2), n_1=1, n_i=(p_i-1)/2, r_(1,2)=1, r_ij for i>1 the quadratic residues mod m_i. [note: r_(1,2)=1 printed although n_1=1.] Use nonzero residues as required by Legendre symbol 1.
- Since L_p≡1 (mod 24), sieve K_p in L_p=1+24K_p with transformed residue sets => 24-fold speed-up.
- OASiS II (OASiS [22] plus one sieve unit) ran continuously for many months and found only L_227,L_229; replaced with MSSU.
- Patterson VLSI chips [19,20]: 2 μm CMOS gate arrays, equivalent to 10000 logic gates each; accommodates first 30 primes (2 through 113) as moduli, first four rings instead 16,9,25,49. Ring clock 24 million shifts/s; 8 taps/ring => effective 192 million/s per chip.
- 32 parallel chips (2 arrays of 16); reported raw aggregate rate in excess of 6.4 billion integers/s. [note: 32×192 million/s=6.144 billion/s using the stated individual rate.]
- Partition moduli 8,3,5,7,11 => implicit modulus 9240, 30 admissible classes; assign one per chip to 30 chips => 9240×192 million/s=1.774 trillion/s=6.387 quadrillion/hour (paper's rounded values).
- Add modulus 13 => 180 classes in 6 subproblems of 30 chips each; increase maximum rate by factor 13/6.
- Hardware: controller (microprocessor, memory, communications) translates high-level host commands via serial terminal into chip operations; array board routes admissible residues/solutions, 16 chips per board, max 2 boards. Parallel membership checks in all rings. Local controller filters solutions (square rejection, or prime requirement), avoiding host bottleneck. Initial square density makes filtering limiting.
- Starting count 1: realized 35.6% of theoretical maximum first hour, 86.5% second, 94.1% third; at higher counts >99%. Unix host stores text problem definitions and solutions; hourly consistency checkpoints allow restart from last successful checkpoint after hardware errors; off-line arbitrary-precision solution processing.
- [p. 7] Search all L_p,N_p up to 10^19 (L_p search a little farther); also least prime solutions. Tables extend Tables I,II of [18]. Full search time not given.

[p. 8] Table 4.1. Positive pseudosquares. '?' as printed; factorizations retained where given.

| p | least solution | least prime solution |
|---:|---|---:|
| 83 | 2805544681 = 127 × 859 × 25717 | 8114538721 |
| 89 | 2805544681 | 9176747449 |
| 97 | 2805544681 | 23616331489 |
| 101 | 10310263441 = 4007 × 2573063 | 23616331489 |
| 103 | 23616331489 | 23616331489 |
| 107 | 85157610409 = 397 × 214502797 | 196265095009 |
| 109 | 85157610409 | 196265095009 |
| 113 | 196265095009 | 196265095009 |
| 127 | 196265095009 | 196265095009 |
| 131 | 2871842842801 | 2871842842801 |
| 137 | 2871842842801 | 2871842842801 |
| 139 | 2871842842801 | 2871842842801 |
| 149 | 26250887023729 = 389 × 67483000061 | 26437680473689 |
| 151 | 26250887023729 | 89436364375801 |
| 157 | 112434732901969 | 112434732901969 |
| 163 | 112434732901969 | 112434732901969 |
| 167 | 112434732901969 | 112434732901969 |
| 173 | 178936222537081 | 178936222537081 |
| 179 | 178936222537081 | 178936222537081 |
| 181 | 696161110209049 = 3793 × 59471 × 3086183 | 6072205049848081 |
| 191 | 696161110209049 | 6072205049848081 |
| 193 | 2854909648103881 = 331 × 16451 × 524290601 | 6072205049848081 |
| 197 | 6450045516630769 = 9529397 × 676857677 | 11641399247947921 |
| 199 | 6450045516630769 | 11641399247947921 |
| 211 | 11641399247947921 | 11641399247947921 |
| 223 | 11641399247947921 | 11641399247947921 |
| 227 | 190621428905186449 = 1033661 × 184413873509 | 196640248121928601 |
| 229 | 196640248121928601 | 196640248121928601 |
| 233 | 712624335095093521 = 28099 × 25361199156379 | 781158046093912369 |
| 239 | 1773855791877850321 = 356366341 × 4977618781 | 6938117179828687609 |
| 241 | 2327687064124474441 = 479 × 4859471950155479 | 9064125655411231729 |
| 251 | 6384991873059836689 = 112741 × 56634160359229 | ? |
| 257 | 8019204661305419761 = 6151 × 15329 × 85049496359 | ? |
| 263 | 10198100582046287689 = 277 × 1091 × 1151 × 29318344777 | ? |
| 269 | 10198100582046287689 | ? |
| 271 | 10198100582046287689 | ? |

[p. 9] Table 4.2. Negative pseudosquares. † indicates negative pseudosquare larger than corresponding positive pseudosquare (marks retained in both columns as printed).

| p | least solution | least prime solution |
|---:|---|---:|
| 137 | 844276851239 = 794239 × 1063001 | †4306732833311 |
| 139 | 1043702750999 = 389 × 5689 × 471619 | †4306732833311 |
| 149 | 4306732833311 | 4306732833311 |
| 151 | 8402847753431 | 8402847753431 |
| 157 | 47375970146951 = 151717 × 312265403 | 70864718555231 |
| 163 | 52717232543951 = 223 × 1747 × 6863 × 19717 | †317398900373231 |
| 167 | 100535431791791 = 9873817 × 10182023 | †501108392233679 |
| 173 | †251109340045079 = 2777 × 90424681327 | †501108392233679 |
| 179 | †493092541684679 = 4723 × 104402401373 | †501108392233679 |
| 181 | 493092541684679 | 501108392233679 |
| 191 | 493092541684679 | 5551185799073591 |
| 193 | 1088144332169831 = 293 × 464941 × 7987687 | 5551185799073591 |
| 197 | 1088144332169831 | 5551185799073591 |
| 199 | 1088144332169831 | 7832488789769159 |
| 211 | 1088144332169831 | 7832488789769159 |
| 223 | †71608584429428591 = 397 × 2083 × 86593503641 | †102097158739597271 |
| 227 | 88163809868323439 = 96757 × 911187923027 | 102097158739597271 |
| 229 | †218748706425968039 = 12241 × 17870166361079 | †315759454565514431 |
| 233 | 423414931359807911 = 241 × 1756908428878871 | †868116409360316399 |
| 239 | 695681268077667119 = 3413 × 203832777051763 | 3412527725201978759 |
| 241 | 1116971853972029831 = 1721 × 869521 × 746416591 | 3546374752298322551 |
| 251 | 1116971853972029831 | 3546374752298322551 |
| 257 | 3546374752298322551 | 3546374752298322551 |
| 263 | 3546374752298322551 | 3546374752298322551 |
| 269 | 3546374752298322551 | 3546374752298322551 |

[p. 7–8] Class numbers and L-functions:
- RH for L(s,χ) implies L(1,χ)<{1+o(1)}2e^γ loglog |d| (so ULI expected not to greatly exceed 1).
- Evaluate h(D),L(1,χ),ULI for D=L_p or -N_p from Tables 4.1,4.2; results in Tables 4.3–4.6. No evidence against RH for these D even with choice to maximize L(1,χ).
- During sieve accumulate all L,N<10^19 satisfying L≡1 (mod 8), (L|p)=1, L nonsquare, and N≡-1 (mod 8), (-N|p)=1, respectively, for all odd primes p<=199.
- Two lists each about 4000 numbers. Evaluate h(D),L(1,χ),ULI for K=Q(sqrt(D)) for all D=L or -N in lists.
- Tables 4.7,4.8 give record L(1,χ) values, i.e. larger than for all previous L or N. No apparent RH violation despite attempting to maximize ULI.
- [omitted: numerical entries of Tables 4.3–4.8, pp. 7–8 refer to separate supplement to the journal issue, not included in the supplied 12-page PDF.] No algorithm or runtime for these class-number/L-value computations reported.

[p. 9–10] Figure 4.9: log(L_p/log n) vs n (p=p_n); least-squares fitted line y=.67987n+4.4835. Paper states L_p data given in Table 4.1. [note: plotted points include n below the index of p=83, first row of Table 4.1; earlier values not tabulated in supplied PDF.] Supports exponential growth in n.
[p. 10–11] Figure 4.10: log L_p vs p, with comparison plots p log 2/log p and sqrt(p/2) (legend on p. 11). Observed log L_p rises much faster than sqrt(p/2) and above p log 2/log p over the displayed range through p=271; supports (2.3) and heuristic growth law. [omitted: graphical rendering of Figures 4.9,4.10, pp. 10–11; axes, compared functions, fitted line and interpretation retained.]

## Remarks

[p. 1–2] At publication, deterministic primality test of [1] has time complexity O((log N)^(c logloglog N)); probabilistic polynomial-time test [2]. The conditional tests here are simpler to implement. Perfect power recognition for primality testing/factoring discussed in [5]. [10] proved L_p unbounded; Kraitchik [11] tabulated to L_47, [22] to L_223. [4] uses pseudosquares to support conjectural bound for G(n) described above.

[p. 5] [9] extended negative pseudosquare table of [22] from N_211 to N_227 before the present work. Unconditional (2.3), or similar fast L_p growth sufficient for polynomial-time deterministic primality testing, is an open goal of the authors. MSSU makes larger tables feasible but rapid growth itself limits numerical investigation.

[p. 7–11] No evidence of RH violation from the class-number/L-function experiments; numerical support for faster L_p growth remains heuristic. All such statements describe the paper's results, not current records.

## Cites

[p. 12] References used above:
- [1] Adleman, Pomerance & Rumely 1983: deterministic primality testing complexity.
- [2] Adleman & Huang 1992: probabilistic polynomial-time primality testing.
- [3] Bach 1990: ERH bound on small integers in a subgroup, Theorem 2.3.
- [4] Bach & Huelsbergen 1993: heuristic bound for G(n) and extreme values.
- [5] Bach & Sorenson 1993: perfect power testing.
- [7] Beeger 1946: use of Hall test on 13-digit factor of 12^45+1.
- [8] Cobham 1966: nonsquare detection by a small prime under ERH.
- [9] Bronson & Buell 1994: negative pseudosquares through N_227.
- [10] Hall 1933: unbounded L_p, apparent residues and Theorem 2.1.
- [11] Kraitchik 1924: early table through L_47.
- [14] Lehmann 1982: randomized S-W variant.
- [18] Lehmer, Lehmer & Shanks 1970: negative pseudosquares and Tables I,II extended here.
- [19] Patterson 1991; [20] Patterson 1991: VLSI sieve design.
- [21] Shanks 1973: Upper Littlewood Index.
- [22] Stephens & Williams 1990: previous pseudosquare tables, OASiS.
- [23] Williams 1978: S-W test and proof referred to in Section 2.
