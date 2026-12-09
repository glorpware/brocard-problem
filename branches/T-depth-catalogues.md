# The joint 2-adic and 3-adic depth of consecutive smooth numbers

For $n\ge9$ put $A=v_2(n!/4)$, $B=v_3(n!)$. A positive lower member $a$ reaches the fractions $(r,s)\in[0,1]^2$ if $v_2(a(a+1))\ge rA$ and $v_3(a(a+1))\ge sB$. A pair is $n$-smooth if both members have all prime factors at most $n$. Every pair reaching a point also reaches its entire lower rectangle. Its maximal achievable points therefore describe every combination of depth requirements.

### T1.3 Exact depth tradeoffs in the complete catalogue

**Plain statement:** Over $9\le n\le100$, the feasible region for $n$-smooth neighbours is exactly the union of the rectangles with upper corners $(1,1/2)$ and $(4/5,1)$. Thus imposing both $r>4/5$ and $s>1/2$ excludes every pair in the interval. Relaxing either strict inequality to equality admits examples even with the other valuation at full factorial depth. The best common retained fraction is exactly $4/5$.

| Allocation of 2 and 3 | Maximal corners | Witnesses $(n,a)$ in the same order |
|---|---|---|
| Opposite members | $(1,1/2),(4/5,1)$ | $(9,63),(9,80)$ |
| Same member | $(1,1/4),(2/3,3/4),(2/7,1)$ | $(9,2400),(11,3024),(19,104975)$ |

At $n=9$ the required depths are $(5,4)$. The products $63\cdot64$ and $80\cdot81$ reach $(6,2)$ and $(4,4)$ respectively. The same-member class needs its own region: for example $(11,3024)$ has depths $(4,3)$, while $(19,104975)$ has depths $(4,8)$ against requirements $(14,8)$. Inputs without a factor 3 are included in the union for all pairs. They can only contribute points on the horizontal axis.

**Proof idea:** Within the finite catalogue, let $p=P^+(a(a+1))$. Over any suffix $N\le n\le100$, it suffices to inspect each pair at $n=\max(N,p)$: eligibility is then permanent while both required depths are nondecreasing. Compute the clipped rational depth vectors at these earliest indices and remove dominated vectors. A second implementation scans every integer index. It recognizes smoothness by division into a product of prime powers and checks both inclusion in the reported rectangles and an attaining example at each corner. The underlying 13,374 distinct lower neighbours are the corrected Luca–Najman catalogue. Its 869-entry 41-smooth subset agrees exactly with separate enumeration under Lehmer's published maximum. [Luca–Najman](https://doi.org/10.1090/S0025-5718-2010-02381-6) · [Erratum](https://doi.org/10.1090/S0025-5718-2013-02696-8) · [Author's odd table](https://web.math.pmf.unizg.hr/~fnajman/oddsort.txt) · [Earlier completeness checks](T-smooth-profiles.md)

The sharp common depth over successively shorter suffixes is as follows. Changing the smoothness limit can admit new pairs, so these values cannot be extrapolated to all $n$.

| Suffix begins at $N$ | 9 | 10 | 16 | 25 | 32 | 42 | 64 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Maximum common fraction on $[N,100]$ | $4/5$ | $3/4$ | $4/7$ | $6/13$ | $11/29$ | $13/37$ | $7/31$ |

### T1.4 Depths in a larger published sample

**Plain statement:** In the 348,865 listed 200-smooth pairs of Mulder, Sterner and van Woerden, the maximum common fraction in $101\le n\le200$, requiring $n$-smoothness at each $n$, is $17/96$. At the earliest eligible index the unique lower member attaining it is $a=5{,}218{,}275{,}295{,}232$ at $n=103$. Its depths are $(17,9)$ against $(96,49)$. The authors describe completeness of the 200-smooth file as conjectural. This value is an exact maximum for the file and a lower bound for the unrestricted maximum. [Dataset, version 1](https://doi.org/10.5281/zenodo.18234089) · [Paper](https://arxiv.org/abs/2509.17699)

**Proof idea:** Verify the data hash, uniqueness, all prime factorizations and equality of its 100-smooth subset with the corrected smaller catalogue. Compute the finite rectangular union as above; it has seven maximal corners. Independently determine the first eligible $n$ by the residues $a\equiv0,-1\pmod p$. Directly test the two integer divisibility conditions for strict improvement over the reported fraction, and test the weak conditions for its witnesses. The 200-smooth file's SHA-256 is `fbc0a9ce238fa417834f6c7cae104864271a534e0928f49ad821799986f1808f`. [Joint-depth verifier](../scripts/arithmetic/smooth_depth_frontiers.py)

### T1.5 A bounded-height smoothness test beyond the complete catalogue

**Plain statement:** For every $101\le n\le1000$ put $Q_n=2^{v_2(n!/4)}3^{v_3(n!)}$. Every positive $a<128Q_n$ with $Q_n\mid a(a+1)$ has a prime factor exceeding **$10n$** in $a(a+1)$. For every $110001\le n\le120000$, the common height box $a<8Q_{110001}$ forces a prime exceeding **1,200,000** under the same depth conditions at $n$. The height at its base uses $Q_{110001}=2^{109989}3^{54995}$, a 197,155-bit integer. These are unconditional exclusions throughout the stated boxes; a smooth pair of larger height would evade the computation.

**Proof idea:** Write $U=2^A,V=3^B$ and $Q=UV$. Each of $U,V$ divides exactly one of $a,a+1$. If $r=U(-U^{-1}\bmod V)$ with least nonnegative residue inside the parentheses, the four classes for $a\pmod Q$ are $0,Q-1,r,Q-1-r$. Thus below $KQ$ they give exactly $4K-1$ positive candidates. Reversing the CRT factors and inspecting each residue modulo $U,V$ checks completeness. Remove the assigned powers on each side and test the remaining cofactors against $P_y=\prod_{p\le y}p$. The first test repeatedly removes gcds, squaring their prime support to handle large multiplicities. Independently $t>1$ is $y$-smooth precisely when $\gcd(t,P_y)^{\operatorname{bitlength}(t)}\equiv0\pmod t$. Both tests exclude all 459,900 candidates across the 900 individual boxes. In the large box the depths at $110001$ divide those at every later index. Testing the 31 candidates at that one base with $y=1200000$ therefore covers the entire 10,000-index interval. [CRT and smoothness verifier](../scripts/arithmetic/smooth_depth_crt.py)

To reproduce the joint region, run `python3 scripts/arithmetic/smooth_depth_frontiers.py --odd-table --twins200`. The two tables `oddsort.txt` and `all200twins.txt` (retrieved 2026-12-09) are data kept outside the repository: the script reads them from `../data/smooth-pair-tables` beside the checkout, or from the folder named by the environment variable `BROCARD_SMOOTH_PAIR_TABLES`, and refuses a file whose SHA-256 differs from the recorded one. Without options the script checks the complete Lehmer range through 42. The CRT result needs no data files. Run `python3 scripts/arithmetic/smooth_depth_crt.py --large` for both height ranges. [Odd table](https://web.math.pmf.unizg.hr/~fnajman/oddsort.txt) · [200-smooth file](https://zenodo.org/records/18234089/files/all200twins.txt?download=1)
