# T1 — Testing partial factorial information on all smooth neighbours

### T1.2 Valuation filters through smoothness bound 100

Every solution with $n\ge4$ supplies consecutive positive integers $a,a+1$ with $a(a+1)=n!/4$. We deliberately remove the product equality and count *every* consecutive pair in the available complete smooth-neighbour tables. This measures which omitted conditions matter. Write $B=a(a+1)$ and require all its prime divisors to be at most $n$ throughout.

| Conditions on the pair | Indices admitting at least one pair, $4\le n\le100$ |
|---|---|
| $v_2(B)\ge v_2(n!/4)$ alone | $4$ – $11$, $13$, $14$, $15$ |
| Same condition plus $v_7(B)\ge v_7(n!)$ | $4$ – $11$, $13$ |
| Same 2-adic condition plus $v_5(B)\ge v_5(n!)$ | $4$ – $9$ |
| Same 2-adic condition plus $v_3(B)\ge v_3(n!)$ | $4$ – $8$ |
| Full prime support, upper prime band, height lower bound | $4$, $5$, $6$, $7$, $10$ |
| Previous row plus **exact** $v_2(B)=v_2(n!/4)$ | $4$, $5$, $7$ |

The upper band requires $v_p(B)=1$ at primes $n/2<p\le n$; full support requires $\operatorname{rad}(B)=P_n$. The height lower bound is only $B\ge n!/4$. In the final row the surviving lower neighbours are respectively 2, 5 and 35. None of the filters tests equality with the factorial.

The relaxed $\lbrace2,3\rbrace$ test leaves false positives at 6 and 8. At $n=6$ the lower neighbours are 8 and 80. At $n=8$ they are 63 and 224. In particular $224\cdot225=5(8!/4)$: the 2- and 3-adic valuations agree exactly, and a single extra factor of 5 accounts for the discrepancy. In the alternative full-support model, at $n=10$ the unique lower neighbour after the band and height tests is 4374; its product with 4375 has 2-adic valuation one where the factorial needs six. These pairs test different ways of losing information. At a smoothness cap of 23 there are no pairs with radical exactly $P_{23}$, yet 42 pairs in the 100-smooth catalogue contain all primes through 23 when larger factors are allowed.

**Reproduction and completeness.** Lehmer’s Table A gives both the number of positive pairs and the largest lower member for prime bounds up to 41. Independent enumeration through that maximum found all 869 41-smooth pairs, with largest lower member $63{,}927{,}525{,}375$. At bound 100, the corrected Luca–Najman catalogue of odd $x$ satisfying $P^+(x^2-1)<100$ supplies $a=(x-1)/2$. Its 13,374 entries are distinct. The script verifies the published input hash, factors every $a(a+1)$, compares its complete 41-smooth subset with the enumeration, then applies each filter with integer arithmetic. A second implementation uses divisibility by a product of allowed prime powers and independent gcd, height and residue tests. All eleven complete candidate sets agreed at each of the 97 indices (1,297,278 index–pair combinations). Its largest lower member is $9{,}591{,}468{,}737{,}351{,}909{,}375$. Completeness above 41 uses the published computation and its erratum. [Lehmer, Table A](https://doi.org/10.1215/ijm/1256067456) · [Luca–Najman](https://doi.org/10.1090/S0025-5718-2010-02381-6) · [Erratum](https://doi.org/10.1090/S0025-5718-2013-02696-8) · [Author’s odd-solution table](https://web.math.pmf.unizg.hr/~fnajman/oddsort.txt)

Run `python3 scripts/arithmetic/smooth_neighbour_profiles.py` for the self-contained check through 41. The complete second run needs the author's table `oddsort.txt` (115,529 bytes, retrieved 2026-12-09). It is data and is kept outside the repository: in `../data/smooth-pair-tables` beside the checkout, or in the folder named by the environment variable `BROCARD_SMOOTH_PAIR_TABLES`. The script refuses a file whose SHA-256 differs from the recorded one.

```sh
python3 scripts/arithmetic/smooth_neighbour_profiles.py --cross-check --odd-table
```

The SHA-256 of the table is `035f2e7342d11bb86d4b7dacad611e7adb5601f8e5352a1e525e0646ad0f4380`. Outside these ranges the smoothness bound can admit new primes and new pairs. The analytic result E1.25 supplies eventual exclusion for the two-prime test under ordinary abc. Its first effective bound is far above the table. [Enumeration and filters](../scripts/arithmetic/smooth_neighbour_profiles.py) · [Two-prime obstruction](E-two-prime-obstruction.md)
