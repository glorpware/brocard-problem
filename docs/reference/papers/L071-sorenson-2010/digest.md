L071 | pp 1-9 of 9 | done

# Sieving for pseudosquares and pseudocubes in parallel using doubly-focused enumeration and wheel datastructures

## Results
[p. 1] The pseudosquare prime test [6] and pseudocube prime test [4] are conjectured to be the fastest deterministic primality tests, running in roughly cubic time if a sufficiently large pseudosquare or pseudocube is available. Sieving can replace trial division in the pseudosquare prime sieve [9].

[p. 2] New pseudosquares (p, L_(p,2)):

| p | L_(p,2) |
|---:|---:|
| 367 | 3655334429477057460046489 |
| 373 | 4235025223080597503519329 |
| 379 | > 10^25 |

New pseudocubes (listed only for p ≡ 1 (mod 3)):

| p | L_(p,3) |
|---:|---:|
| 499 | 60125695216741655189317 |
| 523,541 | 116614853914870278915947 |
| 547 | 4139150561509947885227899 |
| 571,577 | 16248573199879956914339717 |
| 601,607 | 24191374719361484275890677 |
| 613 | 674441580981249129037406633 |
| 619 | > 10^27 |

[p. 3] Earlier conjectures ([6], [4], respectively), for constants c_2 > 0 and c_3 > 0:

(1) L_(p_n,2) ≈ c_2 * 2^n * log p_n.

(2) L_(q_n,3) ≈ c_3 * 3^n * (log q_n)^2.

**Conjecture.** For pseudosquares:

(5) liminf_(n->inf) L_(p_n,2)/(2^n log p_n) > 0.

(6) limsup_(n->inf) L_(p_n,2)/(2^n log p_n) < inf.

For pseudocubes:

(7) liminf_(n->inf) L_(q_n,3)/(3^n (log q_n)^2) > 0.

(8) limsup_(n->inf) L_(q_n,3)/(3^n (log q_n)^2) < inf.

[p. 6] Conditional on (1),(2), or on (5)-(8), for sufficiently large n,

(9) L_(q_n,3)^(2/3)/L_(p_n,2) >> (3^(2/3)/2)^n > 1.

## Notation
[p. 2] (x|y): Legendre symbol [5].

For an odd prime p, L_(p,2), the pseudosquare for p, is the smallest positive integer satisfying all:
- L_(p,2) ≡ 1 (mod 8);
- (L_(p,2)|q) = 1 for every odd prime q <= p;
- L_(p,2) is not a perfect square.

For an odd prime p, L_(p,3), the pseudocube for p, is the smallest positive integer satisfying all:
- L_(p,3) ≡ ±1 (mod 9);
- L_(p,3)^((q-1)/3) ≡ 1 (mod q) for every prime q <= p with q ≡ 1 (mod 3);
- gcd(L_(p,3),q) = 1 for every prime q <= p;
- L_(p,3) is not a perfect cube.

[p. 3] p_i: i-th prime; q_i: i-th prime ≡ 1 (mod 3). For integers n > 0:

(3) c_2(n) := L_(p_n,2)/(2^n log p_n).

(4) c_3(n) := L_(q_n,3)/(3^n (log q_n)^2).

[note: the pseudosquare definition requires an odd prime, whereas (3) is introduced for n > 0, including p_1 = 2.]

[p. 6] H: upper bound on integer x; M_p,M_n: coprime wheel moduli; t_p,t_n: integer enumeration variables in (10),(11).

[p. 7] H^-,H^+: bounds specifying a core's interval of t_p values; A[]: array of enumerated t_p values.

## Proofs
[p. 3] §3. Distribution of pseudosquares and pseudocubes. Evidence for the Conjecture, not a proof:
- c_2(n) apparently bounded between roughly 5 and 162; mean near 45; no clear trend to 0 or inf <= (3), Table 1 (p. 4).
- c_2(n) does not have a limit (author's inference) <= frequent L_(p_n,2) = L_(p_(n+1),2), e.g. n = 56.
- 0.05 < c_3(n) < 6.5 for 10 <= n <= 53; mean roughly 1.22; no clear trend to 0 or inf, nor a limit according to author <= (4), Table 2 (p. 5).
- Refined conjecture (5)-(8) <= these observations.

[note: finite data and repeated values observed at finite indices alone do not establish nonconvergence or the conjectured asymptotic bounds. The converted Markdown refers to Table 3; PDF p. 3 identifies Tables 1 and 2.]

[p. 6] (9) and comparison of tests:
- L_(q_n,3)^(2/3)/L_(p_n,2) >> (3^(2/3)/2)^n > 1 for sufficiently large n <= (1),(2) (also (5)-(8) by author's assertion), [12, §9.1].
- Pseudocube prime test should eventually outperform pseudosquare prime test <= respective running times depend on L_(q_n,3)^(2/3) and L_(p_n,2).
- First specific n supporting (9): n = 48, L_(q_n,3)^(2/3) ≈ 2.214 * L_(p_n,2) <= data.
- Expect (9) largely true only for n greater than about 75 <= mean c_2(n) about 45 and mean c_3(n) just over 1.2, assuming these means persist.

§4.1. Doubly-focused enumeration [2], [12, Lemma 1]:
- Every integer x with 0 <= x <= H has representation (10) subject to (11) <= explicit Chinese remainder theorem.

(10) x = t_p M_n - t_n M_p.

(11) gcd(M_p,M_n) = 1, 0 <= t_p <= (H + M_n M_p)/M_n, 0 <= t_n < M_n.

- For pseudosquares take products of small odd primes and 8 as M_p,M_n; choose t_p square mod M_p and -t_n square mod M_n (as stated; see note in Computations).
- For pseudocubes the same idea applies; t_n is cube mod M_n iff -t_n is cube mod M_n.

## Computations
[p. 2] §2. Computational results (new values in Results):
- Previous bounds [12]: L_(367,2) > 120120 * 2^64 ≈ 2.216 * 10^24; L_(499,3) > 1.45152 * 10^22.
- Two new pseudosquares: search up to 5 * 10^24, roughly 3 months wall time in 2008.
- Bound L_(379,2) > 10^25: final computation about 6 months, two 3-month pieces; second finished January 1, 2010.
- New pseudocubes: about 6 months total wall time in 2009.

[p. 4] Table 1. Values of c_2(n) based on known pseudosquares, using (3). Columns n, p_n, L_(p_n,2), c_2(n):

```text
2 3 73 16.61
3 5 241 18.72
4 7 1009 32.41
5 11 2641 34.42
6 13 8089 49.28
7 17 18001 49.64
8 19 53881 71.48
9 23 87481 54.49
10 29 117049 33.95
11 31 515761 73.34
12 37 1083289 73.24
13 41 3206641 105.41
14 43 3818929 61.97
15 47 9257329 73.38
16 53 22000801 84.55
17 59 48473881 90.70
18 61 48473881 44.98
19 67 175244281 79.49
20 71 427733329 95.70
21 73 427733329 47.54
22 79 898716289 49.04
23 83 2805544681 75.69
24 89 2805544681 37.25
25 97 2805544681 18.28
26 101 10310263441 33.29
27 103 23616331489 37.96
28 107 85157610409 67.89
29 109 85157610409 33.81
30 113 196265095009 38.67
31 127 196265095009 18.87
32 131 2871842842801 137.15
33 137 2871842842801 67.95
34 139 2871842842801 33.88
35 149 26250887023729 152.68
36 151 26250887023729 76.14
37 157 112434732901969 161.79
38 163 112434732901969 80.30
39 167 112434732901969 39.96
40 173 178936222537081 31.58
41 179 178936222537081 15.69
42 181 696161110209049 30.45
43 191 696161110209049 15.07
44 193 2854909648103881 30.84
45 197 6450045516630769 34.70
46 199 6450045516630769 17.32
47 211 11641399247947921 15.46
48 223 11641399247947921 7.65
49 227 190621428905186449 62.42
50 229 196640148121928601 32.14
51 233 712624335095093521 58.06
52 239 1773855791877850321 71.92
53 241 2327687064124474441 47.12
54 251 6384991873059836689 64.15
55 257 8019204661305419761 40.11
56 263 10198100582046287689 25.40
57 269 10198100582046287689 12.65
58 271 10198100582046287689 6.32
59 277 69848288320900186969 21.54
60 281 208936365799044975961 32.14
61 283 533552663339828203681 40.99
62 293 936664079266714697089 35.76
63 307 936664079266714697089 17.73
64 311 2142202860370269916129 20.23
65 313 2142202860370269916129 10.10
66 317 2142202860370269916129 5.04
67 331 13649154491558298803281 15.94
68 337 34594858801670127778801 20.14
69 347 99492945930479213334049 28.81
70 349 99492945930479213334049 14.39
71 353 295363187400900310880401 21.32
72 359 295363187400900310880401 10.63
73 367 3655334429477057460046489 65.54
74 373 4235025223080597503519329 37.86
```

[p. 5] Table 2. Values of c_3(n) based on known pseudocubes, using (4). Columns n, q_n, L_(q_n,3), c_3(n):

```text
10 79 7235857 6.42
11 97 8721539 2.35
12 103 8721539 0.764
13 109 91246121 2.6
14 127 91246121 0.813
15 139 98018803 0.281
16 151 1612383137 1.49
17 157 1612383137 0.488
18 163 7991083927 0.795
19 181 7991083927 0.254
20 193 7991083927 0.0827
21 199 20365764119 0.0695
22 211 2515598768717 2.8
23 223 6440555721601 2.34
24 229 29135874901141 3.49
25 241 29135874901141 1.14
26 271 29135874901141 0.365
27 277 406540676672677 1.69
28 283 406540676672677 0.558
29 307 406540676672677 0.181
30 313 406540676672677 0.0598
31 331 75017625272879381 3.61
32 337 75017625272879381 1.2
33 349 75017625272879381 0.394
34 367 996438651365898469 1.71
35 373 2152984914389968651 1.23
36 379 12403284862819956587 2.34
37 397 37605274105479228611 2.33
38 409 37605274105479228611 0.77
39 421 37605274105479228611 0.254
40 433 205830039006337114403 0.459
41 439 1845193818928603436441 1.37
42 457 7854338425385225902393 1.91
43 463 12904554928068268848739 1.04
44 487 13384809548521227517303 0.355
45 499 60125695216741655189317 0.527
46 523 116614853914870278915947 0.336
47 541 116614853914870278915947 0.111
48 547 4139150561509947885227899 1.31
49 571 16248573199879956914339717 1.69
50 577 16248573199879956914339717 0.56
51 601 24191374719361484275890677 0.274
52 607 24191374719361484275890677 0.0912
53 613 674441580981249129037406633 0.845
```

[p. 6] §4.1. Wheel parameters for pseudosquares:

(4.1.a) M_p = 7*11*13*17*19*23*29*31*37*41*43*53*89 = 2057046173382917717.

(4.1.b) M_n = 8*3*5*47*59*61*67*71*73*79*83*97 = 4483259527721526840.

Both M_p,M_n < 2^64, permitting 64-bit arithmetic.

[p. 7] For pseudocubes use only 2, 9 and primes ≡ 1 (mod 3) for better filter rates:

(4.1.c) M_p = 2*7*13*31*43*73*79*127*139*157*181 = 701856356111039402.

(4.1.d) M_n = 9*19*37*61*67*97*103*109*151*163 = 693110504329192503.

[note: §4.1 states that t_p and -t_n themselves are locally square (cube), but (10) gives x ≡ t_p M_n (mod M_p) and x ≡ -t_n M_p (mod M_n). With the given moduli, e.g. M_n ≡ 2 (mod 11) for squares, M_n ≡ 21 (mod 31) for cubes, those multipliers are not respective power residues; the literal conditions do not ensure the required residues of x. The paper does not spell out any compensating residue adjustment.]

§4.2. Parallelism: each core gets H^-,H^+ determining a t_p interval; H^+ - H^- ≈ M_n * 4.76 * 10^11 (squares), or M_n * 4.99 * 10^12 (cubes). Cores work independently; after all finish their intervals, checkpoint to disk for restart and assign new intervals.

Main loop per core (steps as in source):

1. Wheel-enumerate locally square/cube t_p with H^- <= t_p M_n <= H^+; store in A[].
2. Quicksort A[] in RAM since wheel order is unsorted. Intervals chosen for <= 40 million integers and <= 320 MB RAM per core.
3. Derive valid t_n range from first and last A[] entries. Wheel-enumerate t_n with -t_n square mod M_n (squares) or t_n cube mod M_n (cubes). Outer loop over wheel t_n, inner loop over consecutive t_p from A[].
4. For each t_n normalize sieve tables for next 4 primes: 101,103,107,109 (squares), 193,199,211,223 (cubes). Constant-time lookup indexed by t_p tests whether x is square/cube mod these primes. Number of tables depends on t_p count per t_n; several hundred on average here; at say 50, normalization costs more than lookup saves.
5. For each t_n binary-search A[] for all matching t_p such that (10) lies in the global search range. [p. 8] Example: 7.5 * 10^24 to 10^25 in last pseudosquare run. Do not yet compute x.
6. Reject t_p failing any of the 4 normalized tests. Approximate pass probabilities (1/2)^4 = 1/16 (squares), (1/3)^4 = 1/81 (cubes). This is the running-time bottleneck.
7. For next primes q use precomputed unnormalized sieve tables and precomputed M_p,M_n mod q; compute x mod q without exceeding 64-bit arithmetic. Continue only on passing all these tests. Expected number of primes q tested here is constant.
8. Compute x in 128-bit hardware arithmetic; test whether x is a perfect square/cube; if it passes the test, append x to the core's output file. [note: “passes this test” is ambiguous; definitions require exclusion of perfect powers.]

Two space-saving wheel data structures, one per modulus; their details are referred to [9]; author leaves modification for cubes to reader. [note: no explicit wheel construction, normalized-table formula, or full coprimality-filter implementation is given here.]

§4.3. Implementation: BigDawg, 24 nodes, four AMD Opteron 8354 quad-core CPUs per node, 2.2 GHz, 512 KB cache, 384 cores total. Shared machine; used 10-24 nodes (160-384 cores). Parallelizing by t_p intervals permits variable core count, unlike fixed residue-class count in [12] (180). Linux head and compute nodes; C++, GNU compiler 4.1.2, MPI; 10GB Ethernet and InfiniBand; communication not a bottleneck. Validation: reproduced known pseudosquares (except highest few) and known pseudocubes.

## Remarks
[p. 6] Test the distribution and expected n > about 75 crossover in (9) by finding more pseudosquares, especially pseudocubes.

[p. 8] §5. Future work: port to 8 new NVidia GPUs, roughly 2-3 times raw computing power; requires major restructuring and removal of recursion from the wheel data structure.

## Cites
[p. 9]
- [2] Bernstein 2004: doubly-focused enumeration, (10),(11).
- [4] Berrizbeitia, Müller, Williams 2004: pseudocube prime test, earlier conjecture (2), known pseudocubes.
- [5] Hardy, Wright 1979: Legendre symbol.
- [6] Lukes, Patterson, Williams 1996: pseudosquare prime test, earlier conjecture (1).
- [9] Sorenson 2006: pseudosquare prime sieve and space-saving wheel data structure (§4.1 of that work).
- [12] Wooding, Williams 2006: previous bounds, doubly-focused enumeration (Lemma 1), comparison (9) (§9.1), residue-class parallelization.
