L042 | pp 1-17 of 17 | done

# A search for Wieferich and Wilson primes

## Results
[p. 1] Exhaustive computational bounds (as of the paper):
- Odd Wieferich primes p < 4*10^12: exactly 1093, 3511.
- Odd Wilson primes p < 5*10^8: exactly 5, 13, 563 (p. 2).
- Theorem 1 (p. 3). Let 0 <= x < N^2 and r = floor(2^s/N), where 2^s > N^2. Then floor(x/N) is either (rx) >> s or ((rx) >> s)+1.
- Theorem 2 (p. 12). Let p be an odd prime with primitive root g. Then w_p ≡ sum_(k=1..p-1) floor(g^k/p)*g^(p-1-k) (mod p).
- Theorem 3 (p. 13). For an odd prime p and any integer q with 1 < q < p, let (1/p)_q be the unique inverse of p (mod q) in [1,q-1]. Then p is a Wilson prime iff sum_(q=2..p-1) (1/p)_q ≡ -1 (mod p).
- Factorial computation: O(N/loglog N) multiplications via (2.12); arithmetic-progression product of n terms via differences in O(n^(φ+ε)) multiplications and n+O(n^(3-sqrt(5)+ε)) additions (pp. 8-9). Polynomial remaindering computes the Wilson quotient in O(p^(1/2)*(log p)^2) arithmetic operations (p. 10).

## Notation
[p. 1]
- p odd prime; q_p(g) = (g^(p-1)-1)/p for p not dividing g; Wieferich means q_p(2) ≡ 0 (mod p), i.e. 2^(p-1) ≡ 1 (mod p^2).
- w_p = ((p-1)!+1)/p (p. 2); Wilson means w_p ≡ 0 (mod p), i.e. (p-1)! ≡ -1 (mod p^2). Fermat's and Wilson's theorems give the respective congruences mod p; Lagrange's converse characterizes primes by Wilson's congruence mod p.
- {a,b} represents x = a+bp (mod p^2), 0 <= a,b < p; x%p is the least nonnegative residue; >> s is right binary shift by s bits; [x] = floor(x) (pp. 2-3).
- A = A(p) in (-p/2,p/2): 2^((p-1)/2) ≡ ±1+Ap (mod p^2); B = B(p): (p-1)! ≡ -1-Bp (mod p^2), 0 <= B < p. Thus q_p(2) ≡ ±2A and w_p ≡ -B (mod p) (pp. 4-5,10).
- L: search limit; B also denotes sieve block length (distinct from the quotient parameter).
- P(q,m): coprime-factor product (2.9); p^e_p || N! means exact prime-power divisor; π = prod_(p<=R) p, over primes; R-smooth means no prime divisor > R.
- φ = (sqrt(5)-1)/2 (p. 8); ϕ(N) Euler's totient (p. 15). B_n Bernoulli number (p. 13); F_n Fibonacci number (p. 15).

## Proofs
[p. 1] §0. Introduction.
- FLT(I): for odd prime p not dividing xyz, x^p+y^p+z^p=0 implies 2^(p-1) ≡ 1 (mod p^2) <= Wieferich [26]. E. Lehmer [17] relates FLT(I) to binomial coefficients and w_p.
- If arbitrary M! (mod N) were easy to evaluate, gcd(M!,N) could routinely produce factors of N; factorial computation is thus expected to be difficult.

### §1. Wieferich primes
[p. 2] Binary special forms and powering.
- If all 1-bit positions of p form an arithmetic progression, p = 1+2^k+...+2^((t-1)k) = (2^(kt)-1)/(2^k-1).
- ord_p(2) = kt, hence kt | p-1.
- 2^(kt) = 1+p(2^k-1) => 2^(p-1) ≡ 1+p(2^k-1)*(p-1)/(kt) != 1 (mod p^2) <= binomial expansion.
- Thus Fermat primes, Mersenne primes and primes such as p=1000000100000010000001000000100000010000001 (binary) are not Wieferich; these forms are too rare to affect an exhaustive search [21, p. 154].
- No general method known to the authors other than explicit powering. Standard binary ladder mod p^2 needs intermediate products nearly p^4, with long division. Split residues into base-p digits [16,19].

[p. 3] Base-p doubling and squaring.
(1.1) 2x = {(2a)%p,(2b+floor(2a/p))%p}; x^2 = {(a^2)%p,(2ab+floor(a^2/p))%p}.
- Expand 2(a+bp) and (a+bp)^2 mod p^2; carry from the low digit to the high digit.

Theorem 1 (steady-state division).
- Fix N and s with 2^s > N^2, r = floor(2^s/N) = 2^s/N-θ, 0 <= θ < 1.
- (rx)>>s = floor(floor(2^s/N)*x/2^s) = floor(x/N-xθ/2^s) <= substitution.
- 0 <= x < N^2 implies 0 <= xθ/2^s < 1.
- Hence (rx)>>s is floor(x/N) or floor(x/N)-1. Store r once; subsequent quotient estimates use multiply and shift, with one correction if needed [8,19].

(1.2) In-place square pseudocode (r = floor(2^s/p), 2^s > p^2):
    b := b*a
    c := (b*r)>>s
    b := b-p*c
    if b>=p: b := b-p
    a := a*a
    d := (a*r)>>s
    a := a-p*d
    if a>=p:
        a := a-p
        d := d+1
    b := c+c+d
    while b>=p: b := b-p

[note: p. 3 prints b := c+c+d, but c is the quotient estimate, whereas (1.1) requires the reduced product ab in this step. Preserved as printed.]
- Authors claim reduced base-p square after (1.2), no division, six multiplications, two with operands of sizes p and p^2 (p. 4).
- Compute only needed high bits of rx by modifying long multiplication: after shift by s, many low entries are discarded. The paper reports (rx)>>s at about half a size-N multiply, and a base-p square-and-mod at about five size-p multiplies. [note: no detailed truncated multiplication loop is given, p. 4.]

[p. 4] Prime isolation and Wieferich algorithm.
- A separate Fermat test is wasteful; mod p^2 powering contains it, but composites should be excluded first. Segmented Eratosthenes: prestore primes < sqrt(L), sieve successive blocks of length B (e.g. 10^6), compute offsets for each block; only one block of working sieve memory.
- For each remaining prime p choose s > 2 log_2 p and r = floor(2^s/p).
- Binary powering from {2,0}, using (1.1),(1.2),Theorem 1, gives 2^((p-1)/2) (mod p^2) = {C,D}.
- If C != 1 and C != p-1, exit with fatal error. Otherwise record D as desired.
- Wieferich iff {C,D} is {1,0} or {p-1,p-1} (squaring the half power gives 1 mod p^2).
- (1.a) 2^((p-1)/2) ≡ ±1+Ap (mod p^2).
- q_p(2) ≡ ±2A (mod p) <= square (1.a) (p. 5).

### §2. Wilson primes
[p. 6] Factorial reduction identities (all congruences mod p^2).
Base-p arithmetic applies here too; in the p ≈ 10^8 range native mod p or double-length arithmetic can make Theorem 1 unnecessary.
(2.1) For integer m with 1 < m < p: prod_(j=1..m-1) binom(p-1,floor(jp/m)) ≡ (-1)^((p-1)(m-1)/2)*(m^p-m+1). [14]; m=2 classical; m=3,4,6 follow from (50),(51),(52) of [17].
(2.2) For prime p > 3: binom(p-1,floor(p/3)) ≡ (-1)^floor(p/3)*(3^p-1)/2 ([17], (50)); its square yields (2.1) for m=3.
(2.3) Quadratic representations:
- p ≡ 1 (mod 4): p=a^2+b^2, a ≡ 1 (mod 4).
- p ≡ 1 (mod 3): 4p=c^2+27d^2, c ≡ 1 (mod 3).
- p ≡ 1 (mod 3): 4p=u^2+3v^2, u ≡ (-1)^((p-1)/6) (mod 3), v ≡ 0 (mod 6) if possible, otherwise v ≡ ±1 (mod 6).
(2.4) For p ≡ 1 (mod 4): binom((p-1)/2,(p-1)/4) ≡ (2^(p-1)+1)*(a-p/(4a)).
(2.5) For p ≡ 1 (mod 3): binom((2p-2)/3,(p-1)/3) ≡ -c+p/c; binom((p-1)/3,(p-1)/6) ≡ (-u/3)*(2^p+1)+p/u.
- (2.4),(2.5) from [3,5,11]; see also [7,28].
- (2.1) with m=2 reduces (p-1)! to a half factorial.

[p. 7] Three cases for shortened factorials.
(2.6) For p ≡ 1 (mod 3): (p-1)! ≡ (((p-1)/6)!)^6*(-u^3*(2^p-1)+3pu)*(-c+p/c)*(3^p-1)/2 (mod p^2).
- (2.6) <= (2.2),(2.5) and factorial definitions of the binomials.
- Condition on v in (2.3) can be dropped because -u^3*(2^p-1)+3pu is constant mod p^2 for the resulting u.
(2.a) For p ≡ 5 (mod 12): (p-1)! ≡ (((p-1)/4)!)^4*(2^p-1)*(2^(p-1)+1)^2*(a-p/(4a))^2 (mod p^2) <= (2.1) with m=2, (2.4).
(2.7) For p ≡ 5 (mod 12): (p-1)! ≡ (((p-1)/4)!)^4*(3*2^p-4)*(2a^2-p) (mod p^2) <= (2.a).
(2.8) For p ≡ 11 (mod 12): (p-1)! ≡ (((p-1)/2)!)^2*(1-2^p) (mod p^2) <= (2.1) with m=2.
- These cover the stated odd-prime cases. [note: the authors say one always applies to an odd prime, but p=3 is not in the listed cases, p. 6.]
- Brute force over squares a^2,c^2,u^2 suffices to find quadratic elements since the factorial dominates. Ignoring powering, inversion, and quadratic representations, the three cases need about p/6,p/4,p/2 modular multiplications respectively; mean reduction factor 48/13 relative to naive factorial.

Factorial sieving.
(2.9) P(q,m) = prod_(1<=k<=m, gcd(k,q)=1) k = prod_(1<=k<=q-1, gcd(k,q)=1) prod_(1<=j<=m, j≡k (mod q)) j.
- P(1,m)=m!, P(2,m)=m!! for odd m. [note: the second product as printed in (2.9) has no factors for q=1; the first definition still gives m!.]
(2.10) For even N: N! = 2^(N/2)*P(2,N)*(N/2)!.
- Split odd and even factors; combine odd factors <= N/2 once then square, multiply by even factors <= N/2 and odd factors in (N/2,N], accounting for the power of 2. About 3N/4 multiplications.

[p. 8]
(2.11) N! = 2^e_2 * prod_(j>=0) P(2,floor(N/2^j)), where 2^e_2 || N!.
- Iterate (2.10) by splitting off powers of 2. Terms are 1 as soon as 2^j > N/3. Reuse cumulative odd products, giving (1/2+o(1))N multiplications.
(2.12) N! = (prod_(p<=R) p^e_p)*(prod_(q<=N, q R-smooth) P(π,floor(N/q))), where p^e_p || N!, π=prod_(p<=R) p (prime products).
- Separate the factors of every integer <= N supported on primes <= R from the remaining coprime part.
- Enumeration of R-smooth q complicates practical implementation. R=N^(1/loglog N) gives O(N/loglog N) multiplications (bound stated; [note: detailed operation-count derivation not supplied, p. 8]).
(2.13) For N ≡ 0 (mod 6912):
N! = 2^(255N/256)*3^(185N/432)*(N/256)! * prod_w P(2,N/w) * prod_v P(6,N/v),
where w in {16,18,24,27,32,36,64,128}, v in {1,2,3,4,6,8,9,12}.
- Partial recursion with R=3 rather than all 3-smooth q in (2.12); asymptotic count (283/768)N multiplications (stated; [note: detailed operation-count derivation not supplied, p. 8]).

[p. 9] Product of terms in arithmetic progression (difference tableau; [15, p. 469]).
- P products are products over disjoint arithmetic progressions by (2.9).
- Target f(x) = prod_(i=0..n-1) (x+id). Choose G<n, K=floor(n/G)-1.
- For j=0..G, set a_j = prod_(q=0..G-1) (x+(q+Gj)d).
- For q=1..G, for j=G down to q: a_j := a_j-a_(j-1).
- f := a_0; for j=1..K:
    - a_0 := a_0+a_1; f := f*a_0.
    - For q=1..G-1 in ascending order: a_q := a_q+a_(q+1).
- f := f*prod_(j=G(K+1)..n-1) (x+jd).
- Each G-factor block is a degree-G polynomial in its block index j; the Gth finite difference is constant, so the tableau generates consecutive block values by additions. Multiply those values, then the remaining tail.
- Mod p^2 reduce every sum, difference and product; if base-p is used, each a_j is a pair. Most reductions become comparisons and subtractions (p. 8).
- O(G^2+n/G) multiplications and n+O(G^2) adds; G near n^(1/3) gives O(n^(2/3)) multiplications and n+O(n^(2/3)) adds.
- Recurse on initial a_j products to get O(n^(φ+ε)) multiplications and n+O(n^(3-sqrt(5)+ε)) adds, φ=(sqrt(5)-1)/2 (pp. 8-9). [note: recursive asymptotic derivation not supplied, p. 9.]
- For p≈10^8 even the unrecursed multiply count is over two orders below the add count (pp. 9-10).

[p. 10] Wilson search algorithm.
- Store primes < sqrt(L); segment blocks of length B and sieve composites as in §1.
- For each remaining p use (2.6), (2.7), (2.8) for p ≡ 1 (mod 3),5 (mod 12),11 (mod 12), respectively; obtain quadratic elements unless p ≡ 11 (mod 12).
- Use factorial sieve such as (2.13) and progression-product algorithm for each P term; compute (p-1)! mod p^2 = {C,D}.
- If C != p-1, fatal error. Otherwise report desired D. Wilson iff {C,D}={p-1,p-1}.
(2.b) (p-1)! ≡ (p-1)+p(p-1-B) (mod p^2), so w_p ≡ -B (mod p).

Alternative factorial algorithm: recursive polynomial remaindering [4,20,23].
- f(x)=(x+1)(x+2)...(x+m). Multiply f(0),f(m),...,f((m-1)m) to obtain (m^2)!.
- Multipoint evaluation takes O(m*(log m)^2) arithmetic operations; choose m of order sqrt(p) (or reduced factorial length).
- For m a power of 2, split points between g_0(x)=prod_(j=0..m/2-1)(x-jm) and g_1(x)=prod_(j=m/2..m-1)(x-jm), each degree m/2.
- Evaluate f mod g_0 at zeros of g_0, and f mod g_1 at zeros of g_1; these evaluations equal those of f. Multiply all values.
- Recurse on each remainder using the corresponding two degree-m/4 subpolynomials, etc.; finish at a chosen degree by direct evaluation (e.g. Horner).
- Wilson quotient in O(p^(1/2)*(log p)^2) arithmetic operations.
- Implementation (p. 11): degree about sqrt(p/k) with k from (2.6)-(2.8); base-p coefficients; Newton polynomial inversion, Nussbaumer convolution on base-p signal entries for large polynomial products. Slower than differences over search range, faster near p≈10^11 and above.

[p. 12] Theorem 2 (Buhler's mod-p test).
- Let g be a primitive root of the odd prime p; {a_k,b_k} represents g^k mod p^2.
- (p-1)! = prod_(k=1..p-1) a_k ≡ prod_(k=1..p-1)(g^k-pb_k) (mod p^2) <= the a_k permute 1..p-1.
- ≡ g^(p(p-1)/2)*(1-p*sum_(k=1..p-1) b_k*a_(p-1-k)) (mod p^2) <= expand to first order, with a_(p-1-k) ≡ g^(-k) (mod p).
- ≡ -1+p*sum_(k=1..p-1) b_k*a_(p-1-k) (mod p^2) <= primitive root and pth power of g^((p-1)/2) ≡ -1 (mod p).
- Divide after adding 1: w_p ≡ sum_(k=1..p-1) floor(g^k/p)*g^(p-1-k) (mod p), since b_k ≡ floor(g^k/p) (mod p).
- Final summand is q_p(g) (mod p). Horner evaluation and base-p digit updates avoid multiplication; O(p log g) adds.
- If g=2 is primitive root, initialize a=1,b=s=0; repeat:
    - a := a+a; b := b+b
    - if a>=p: a := a-p; b := b+1
    - if b>=p: b := b-p
    - s := s+s+b
    - while s>=p: s := s-p
    - if a==1: break
- p Wilson iff s=0. Negligible memory. For g>2 use binary addition ladders instead of doubling (p. 13); no reduction in number of summands known, so not competitive with factorial reduction.

[p. 13] Theorem 3 (inverse-sum test mod p).
- For 1<q<p, let (1/p)_q be the inverse of p (mod q) in [1,q-1].
- (2.c) prod_(q=2..p-1) ((p*(1/p)_q-1)/q) = (p-2)! (author's observation).
- Multiply (2.c) by (p-1)!: prod_(q=2..p-1)(p*(1/p)_q-1) = (p-2)!*(p-1)!.
- Mod p^2 the left side is -1+p*sum_(q=2..p-1)(1/p)_q; the right side is ((-1+pw_p)^2)/(p-1) ≡ -1+p*(2w_p-1).
- Therefore w_p ≡ 0 (mod p) iff sum_(q=2..p-1)(1/p)_q ≡ -1 (mod p).
- Difficult to implement efficiently.

Beeger congruence and Bernoulli computation.
(2.d) pB_(p-1) ≡ p-1+pw_p (mod p^2) [2].
- f(x)=(2x*sinh x-x^2)/(2*(cosh x-1)); its formal even-power expansion has coefficient of x^n equal to (n+1)*B_n/n!.
- Define T_(p-1) by
(2.e) (1+sum_(k=1..(p-3)/2) 2*x^(2k)/(2k+1)!)/(1+sum_(k=1..(p-3)/2) 2*x^(2k)/(2k+2)!) = 1+...+T_(p-1)*x^(p-1)+O(x^(p+1)).
- All k-dependent factorials in (2.e) are invertible mod p^2; compute T_(p-1) by polynomial division there.
- Correct the truncated coefficient pB_(p-1)/(p-1)! for the missing k=(p-1)/2 terms:
(2.f) pB_(p-1) ≡ T_(p-1)*(p-1)!+2-2p (mod p^2).
- (2.d),(2.f) give the Wilson quotient via power series, though factorials still enter (p. 14).
- Conversely (2.d) and Theorem 2 evaluate pB_(p-1) mod p^2 without multiplication in O(p log g) additions; g=2 particularly efficient.

### §3. Statistical considerations
[p. 14]
- Heuristic only: A(p) takes each integer in (-p/2,p/2) with probability 1/p, independently over primes; analogously for Wilson quotients.
- (3.a) Expected number of Wieferich (or Wilson) primes in [x,y] ≈ sum_(x<=p<=y) 1/p ≈ log(log y/log x).
- From 6*10^9, expected one Wieferich by 3.8*10^26; from 1.88*10^7, expected one Wilson by 5.9*10^19.
- Expected counts in the searches about 0.25 and 0.18 respectively. No new primes is unsurprising.
- For 0<=|A|<=100 on [10^9,4*10^12], expected 201*log(log(4*10^12)/log(10^9))≈67.7; observed 68.
- For 0<=B<=100 on [10^7,5*10^8], expected 101*log(log(5*10^8)/log(10^7))≈21.9; observed 27.
- The authors compare these counts with the heuristic model.

### §4. Machine considerations
[p. 14] See Computations for speeds and independent checks.

### §5. Related searches
[p. 15] Other mod-p^2 properties for which the authors contemplate the 1/p heuristic.
(4.1) Wall-Sun-Sun primes p>5 satisfy F_(p-(p|5)) ≡ 0 (mod p^2) [25,24].
- Congruence always holds mod p. Failing exponent p in FLT(I) satisfies (4.1) [24].
- Wieferich composites: composite N with 2^ϕ(N) ≡ 1 (mod N^2); for odd N this holds mod N by Euler. Example N=3279=3*1093 (p. 16) [1].
- Weaker generalization: gcd(N,(2^l-1)/N)>1, where l is the least positive integer with N | 2^l-1. Under this definition asymptotically all odd N are Wieferich [12] (p. 16).
- Wilson composites: composite N with P(N,N)=prod_(1<=j<=N,gcd(j,N)=1) j ≡ ±1 (mod N^2) [1] (p. 16).

## Computations
[p. 1] Wieferich search.
- Earlier limits: Lehmer 6*10^9 [16], Clark 6.1*10^10 [6]. Authors tested to 2*10^12; Bailey checked this and extended to 4*10^12; McIntosh independently checked several long intervals. No new instances.
- Base-p ladder, reciprocal division and high-part multiplication (pp. 2-4): base-p method alone about twice as fast as straightforward scheme on some machines, cumulative improvement typically ~10x.
- Table 1 (p. 5): all 68 pairs with 10^9<p<4*10^12, |A|<=100. Entries (p, sign of constant, signed A) for (1.a):
    1222336487,+,60; 1259662487,+,-71; 1274153897,+,-86; 1494408397,-,52;
    1584392531,-,-24; 1586651309,-,-24; 1662410923,-,-70; 1817972423,+,-56;
    1890830857,+,69; 2062661389,-,55; 2244893621,-,47; 2332252547,-,-33;
    2416644757,-,67; 2461090421,-,47; 2566816313,+,52; 2570948153,+,-41;
    2589186937,+,-85; 2709711233,+,50; 2760945133,-,-77; 2954547209,+,32;
    3027263587,-,-95; 3133652447,+,87; 3303616961,+,-20; 3520624567,+,-6;
    3606693551,+,21; 4449676157,-,-15; 5045920247,+,76; 5409537149,-,66;
    8843450093,-,-20; 10048450537,+,82; 10329891503,+,79; 11214704947,-,56;
    20051397221,-,-46; 20366156849,+,-95; 36673326289,+,-45; 46262476201,+,5;
    47004625957,-,1; 49819566449,+,27; 53359191887,+,50; 58481216789,-,5;
    76843523891,-,1; 82834772291,-,82; 108058158839,+,58; 130861186019,-,-97;
    138528575509,-,-23; 239398882511,+,-72; 252074060191,+,61; 252137567497,+,-31;
    299948374351,+,-19; 405897532891,-,61; 443168739911,+,64; 504568016327,+,55;
    703781283787,-,-49; 955840782881,+,-84; 980377925057,+,-90; 981086885117,-,85;
    1095406033573,-,42; 1104406423781,-,54; 1180032105761,+,-6; 1722721869859,-,-31;
    1730418792409,+,-46; 1780536689159,+,84; 2207775149407,+,-99; 2424653846701,-,-51;
    2610372685663,+,-28; 3667691800441,+,27; 3713054321579,-,-51; 3729819224423,+,77.
- [note: Table 1 prints -1-51p for p=3713054321579; direct modular powering gives -1-54p (mod p^2). The printed value is retained, p. 5.]
- Arithmetic implementations in [9,10], code giants.[ch] in [9] supplement and at the paper's stated ftp://ftp.telospub.com/pub/ScientificComputing/TopicsAdvSciComp/AppendixCode (pp. 5-6; historical location).

[p. 2] Wilson search.
- Earlier bounds Keller 3*10^6 [22], Gonter/Kundert 1.88*10^7 [13]. Naive algorithm s=1, for n=2..p-1 set s:=s*n mod p^2. Improved algorithm §2; no new Wilson prime below 5*10^8, McIntosh verified disjoint regions.
- Table 2 (p. 11): all 27 pairs (p,B) with 10^7<p<5*10^8, 0<=B<=100 for (2.b):
    10746881,7; 11465149,62; 11512541,26; 11892977,7; 12632117,27; 12893203,53;
    19344553,93; 21561013,90; 27783521,51; 39198017,7; 45920923,63; 53188379,54;
    56151923,1; 57526411,66; 72818227,27; 87467099,2; 91926437,32; 93445061,30;
    93559087,3; 94510219,69; 101710369,70; 117385529,43; 212911781,92; 216331463,36;
    327357841,62; 411237857,84; 479163953,50.
- Polynomial remaindering for p=1099511628401=2^40+5^4 gave (p-1)! ≡ -1-533091778023p (mod p^2) (p. 11). Claimed largest known p with computed Wilson quotient mod p and largest prime established via Lagrange's converse at the time (p. 12).
- Beeger [2] used (2.d) and Bernoulli tables to establish only 5 and 13 as Wilson primes up to 113 (p. 13).

[p. 14] Machine results.
- 32-bit 68040, 486/586, HP7000, SPARC, i860; each assigned prime interval with its own incremental sieve. Inspected Pentium fdiv; one occurrence, all affected primes rechecked.
- Wieferich at p≈10^12: 100-1000 primes/s per 32-bit processor; naive ~10x slower. 64-bit DEC with native divide/mod nearly 10,000 primes/s. Bailey's IBM SP-2 at NASA Ames: 100 processors, double-precision base-p arithmetic and fused multiply-add with internal 106-bit accuracy on IBM RS6000/590; aggregate sustained >10^6 primes/s (p. 15).
- Wilson at p≈10^8: 1/20 to 1/2 prime/s per processor. Naive multiprecision method ~10^9 size-p multiplications per prime and ~100x slower. Remaindering dominates p>10^11, about 10x faster near 10^12; a SPARC took ~1 day for p=1099511628401 (p. 15).

[p. 15] Related searches.
- No Wall-Sun-Sun primes below 10^9 [27], then below 2^32 [19], then below 2*10^12 [18].
- New Wilson composites found via §2 algorithms: N=558771,1964215,8121909,12326713; in particular P(12326713,12326713) ≡ 1 (mod 12326713^2) (p. 16).

## Remarks
[p. 8] General factorial sieve (2.12) may aid theoretical complexity despite smooth-number enumeration cost.
- Polynomial remaindering could make isolated Wilson quotient computations for p as high as 10^20 feasible (p. 12, conjectured practicality, not a result).
- Theorem 2: find a reduction in summand count comparable to shortened factorials; Theorem 3: pretabulate inverses mod many small primes q, reconstruct needed terms and parallelize across p (p. 13).
- Seek Bernoulli polynomial algorithms without recourse to factorials, possibly using nonhyperbolic expansions [10]; could accelerate Wilson quotients (p. 14).
- Are there infinitely many Wieferich primes, or any larger than 3511? Is 563 the last Wilson prime? (p. 14.) 
- Analysis/search for Wilson composites underway [1] (p. 16).

## Cites
[p. 16] References used above (numbering as in paper; remaining entries on p. 17):
- [1] Agoh, Dilcher, Skula 1995: composite Fermat/Wilson quotients and searches.
- [2] Beeger 1913-1914: Bernoulli-Wilson congruence.
- [3] Berndt, Evans, Williams (forthcoming): binomial congruences/Gauss and Jacobi sums.
- [4] Borwein, Borwein 1987: polynomial evaluation complexity.
- [5] Chowla, Dwork, Evans 1986: binom((p-1)/2,(p-1)/4) mod p^2.
- [6] Clark (private communication): previous Wieferich bound.
- [7] Coster 1988: generalization of Gauss congruence.
- [8] Crandall, Fagin 1994: large-integer arithmetic, steady-state division.
- [9] Crandall 1994: arithmetic implementation and code.
- [10] Crandall 1995: computational methods and Bernoulli expansions.
- [11] Evans 1985: binomial congruences.
- [12] Franco, Pomerance 1995: asymptotic prevalence of weaker Wieferich condition.
- [13] Gonter, Kundert 1994: Wilson search to 18,876,041.
- [14] Granville (preprint): (2.1).
- [15] Knuth 1973: finite-difference polynomial evaluation, p. 469.
- [16] D. H. Lehmer 1981: base-2 Fermat quotient search and base-p arithmetic.
- [17] E. Lehmer 1938: Fermat/Wilson quotients and binomial congruences (50)-(52).
- [18] McIntosh (private communication): Wall-Sun-Sun search.
- [19] Montgomery 1991: Wieferich/Wall-Sun-Sun search, base-p and reciprocal arithmetic.
- [20] Pollard 1974: polynomial evaluation complexity.
- [21] Ribenboim 1979: special binary prime forms, p. 154.
- [22] Ribenboim 1988: Keller's Wilson search limit.
- [23] Strassen 1976/77: polynomial evaluation complexity.
- [24] Zhi-Hong Sun, Zhi-Wei Sun 1992: Fibonacci congruence for FLT(I).
- [25] Wall 1960: Fibonacci periods mod m.
- [26] Wieferich 1909: FLT(I) condition.
- [27] Williams 1982: prior Wall-Sun-Sun search.
- [28] Yeung 1989: binomial congruences.
