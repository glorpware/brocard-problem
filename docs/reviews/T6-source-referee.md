# Independent hostile source and asymptotic review: T5.1-T5.3

Date: 2026-12-10.

Reviewer: independent GPT-6 Astra Pro AI subagent `/root/source_referee`.
This is an AI mathematical review, not human peer review or a formal verification.
No Lean build, kernel check, or axiom audit was run or is asserted.

## Verdict

| Claim | Result | Scope of the result |
| --- | --- | --- |
| T5.1 | **PASS** | The corrected constant `C_k = 2^(10k+18)(k+1)^5` follows from the inspected original statement of Yu (2013), including `p=2`, `k=1`, the ideal-valuation normalization, the exact height product, and every maximum in the cited formula. |
| T5.2 | **PASS** | The height elimination, both strict bounds in (2), the uniform factorial-depth lower bound, and obstruction (3) hold as stated. The rank-zero exception is handled correctly. |
| T5.3 | **PASS** | Inequality (7), its uniform consequence for `p <= A n^alpha`, the fixed-rank exclusion (9), and the liminf constant in (10) follow with the stated quantifiers. |

No mathematical repair is required in the reviewed versions. These verdicts concern
written deductions from Yu's published theorem. They do not independently verify
Yu's long proof, and do not promote any claim to Lean-verified status.

The previously withdrawn reading of `(a^(2) e p^kappa)^k` was incorrect: its `e`
is Euler's number. The current derivation retains that factor and has enough
explicit margin for the larger constant. I found no further missing factor.

## 1. Exact material inspected

### Original mathematical source

Kunrui Yu, *p-adic logarithmic forms and a problem of Erdos*, Acta Mathematica
**211** (2013), 315-382, DOI
[10.1007/s11511-013-0106-x](https://doi.org/10.1007/s11511-013-0106-x).

The supplied journal PDF was inspected directly. Its first page identifies the
author, journal, year, page range, and DOI. The source audit records its download
location as
<https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/6782-11511_2013_Article_106.pdf>.
I did not redownload the file or independently audit that download transaction.

- PDF: `/workspace/scratch/ec00d901d7a5/yu2013.pdf`, 1,085,080 bytes, 68 pages.
- Extracted text inspected: printed pp. 318-324, covering the valuation convention,
  (1.1)-(1.2), field condition (1.5), index (1.6), constants (1.10), local-unit
  condition (1.16), full Theorem 2, and (1.29)-(1.30).
- Visual inspection: printed p. 320 (PDF page 6), p. 323 (PDF page 9), and p. 324
  (PDF page 10), through the supplied rendered images. This resolves the Euler
  factor, denominator powers, factorial, coefficient tuple ordering, and the
  rank-one clause independently of text-extraction layout.

| File | SHA-256 |
| --- | --- |
| `yu2013.pdf` | `b61c0c55abe88b0717f7dccd2ff791f68480aa85e73fa856718c16e68b9ec2df` |
| `yu2013.txt` | `2f3f5c3f9177ad9840027481f68c1d521c6b654ffc9a9e606d129d985e3fc008` |
| `yu2013-p6.png` | `d3ec301ec0aeb9e1913eb79510eb21a73b45ed0577a4a2caa076066e220ebbeb` |
| `yu2013-p9.png` | `4c2440932b87cd4101c52bf3571b49f93b3b9b3b815fd827f58914843e601472` |
| `yu2013-p10.png` | `15c01c911f82159503ea9a50541e27b0016ea170ce7fd8a963038b1c0f442f9d` |

### Reviewed local arguments

Repository: `/workspace/scratch/ec00d901d7a5/brocard-side`.
Observed HEAD: `76d4280586a68d0fa9f7f6db9ba477dda162791e`.
The reviewed files were working-tree additions at inspection, so their content
hashes, rather than HEAD alone, identify the review target.

| File | SHA-256 at review |
| --- | --- |
| `docs/research/T5-yu-source-audit.md` | `1520ffc68b53625fc27caa2eb974850d89ed59950d0c55a2079f961d4556f818` |
| `branches/T-moving-prime-smooth-support.md` | `6793c9fc97f7e13b74da9eb4ff60433b1f863dea50a9dc8b7d2e1a7aea1acd5f` |

I read repository `AGENTS.md`. Its references to `~/workspace/AGENTS.md` and
`~/workspace/rules/mathematics.md` are unavailable in this environment; root
confirmed that no copies were located. This did not obstruct this read-only
review. No branch file, claims database, or remote repository was modified by
this reviewer.

## 2. T5.1: theorem hypotheses and normalization

Write

$$
Y=\prod_{j=1}^k q_j^{r_j}>1,\qquad h=\log Y,
\qquad p\nmid Y.
$$

Yu's number of bases, denoted `n` in the source, is **`k` here**. It is not the
smoothness bound `n` used in T5.2-T5.3. Take
`alpha_j=q_j`, `b_j=2r_j`, and `Xi=Y^2`.

1. **Rank and nonvanishing.** Distinct rational primes are multiplicatively
   independent: an equality `prod(q_j^z_j)=1` with integer exponents is a rational
   equality, and unique factorization forces every `z_j=0`. Passing to an
   extension field does not introduce a new such equality. Thus the rank is `k`.
   Also `Xi != 1` because `Y>1`.
2. **Local units.** Every `q_j` is a unit at the selected place over `p`, since
   `p` divides none of the bases. This is precisely source (1.16), printed p. 321.
3. **Field condition.** For odd `p`, `K=Q` satisfies (1.5). For `p=2`, the source
   requires `zeta_3` in `K`; `K=Q(zeta_3)` supplies it. The minimal polynomial
   `x^2+x+1` is irreducible modulo 2 and its discriminant is `-3`, so 2 is
   unramified and inert: `d=2`, `e_p=1`, `f_p=2`.
4. **Valuation convention.** On printed p. 318 Yu defines `ord_mathfrak_p` as
   the exponent of the prime ideal in a principal fractional ideal and states
   `ord_mathfrak_p = e_mathfrak_p ord_p`. All selected places have ramification
   index 1, hence the bound applies directly to the ordinary integer valuation
   `v_p(Y^2-1)`. There is no residual factor of 2 in the dyadic valuation.
5. **Heights.** In source (1.21), the independent subset of cardinality `k` is
   the entire set of bases. The complementary product is empty. Therefore
   `Omega = prod h_0(q_j) = prod log(q_j)`, exactly. No factor from the height
   cutoff in (1.25) survives. In particular, `log 2` need not be increased to 1.
6. **Coefficient bound.** `B=8h` is permissible in (1.23): `h>=log 2>2/3`,
   so `B>3`, and `2r_j <= 2h/log 2 < 3h < 8h`.
7. **Rank one.** Theorem 2 expressly assumes `r>=1`; it does not inherit the
   main theorem's `n>=2` restriction. Its rank-one improvement by `1/4000` can
   be discarded. Formula (1.10) is finite at `k=1`, with `0!=1`. The special
   rank-one definition of `delta` in (1.6) also remains a subgroup index and is
   at least 1.
8. **No extra Kummer or exponent-ordering condition.** Theorem 2 invokes (1.5)
   and (1.16), not the optional Kummer condition (1.7) or the main theorem's
   ordering condition (1.17). Their omission from the application is correct.

The source's auxiliary prime `q` and its root-of-unity order `q^u` should not be
confused with a base `q_j`. The complete specialization is:

| Rational prime | Field | `d` | `e_p` | `f_p` | `q^u` | `p^kappa` | `a^(2)` | `c^(2)` |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `2` | `Q(zeta_3)` | 2 | 1 | 2 | 3 | 4 | 13 | 406 |
| `3` | `Q` | 1 | 1 | 1 | 2 | 3 | 7 | 648 |
| `p>=5` | `Q` | 1 | 1 | 1 | 2 | 1 | 7 | `557(p-1)/(p-2)` |

Here `kappa` comes from (1.2), not from a choice made for the proof:
`p^(kappa-1)(p-1) <= 2e_p < p^kappa(p-1)`.
It is respectively 2, 1, and 0. The source's cases in (1.30) are (V), (I.2),
and (III.2), respectively. Both `d=1` and `d=2` give `log* d=1`.

## 3. T5.1: reconstruction of every coefficient

Let

$$
t=f_{\mathfrak p}\log p,\qquad
F_k=\frac{(k+1)^{k+1}}{(k-1)!},\qquad
D_k=1+\frac{4+\log(2(k+1))}{\log2}.
$$

Combining source (1.10), printed p. 320, with (1.26)-(1.27), printed p. 323,
gives exactly the following unshortened upper bound:

$$
\begin{aligned}
v_p(Y^2-1)<{}&(k+1)\frac{c^{(2)}}{p^\kappa}
(a^{(2)}e p^\kappa)^k F_k
\frac{d^{k+2}\log^\ast d}{q^u t^3}\thinspace\Omega\\
&\quad\times\max\left\lbrace\frac{p^{f_{\mathfrak p}}}{\delta},
\frac{e^k}{k^k}t^{k+1}\right\rbrace
\max\lbrace4+\log((k+1)d),e_{\mathfrak p},t\rbrace
\max\lbrace\log B,t\rbrace.
\end{aligned}
$$

The initial `(k+1)` is from (1.26). The factorial is `(k-1)!`, the field power
is `d^(k+2)`, the local logarithm initially has power 3 in the denominator,
and the first maximum has `t^(k+1)`. The second maximum contains `4+log((k+1)d)`.
The final maximum is `max(log B,t)`. These factors all agree with the rendered
original. The Euler factors in the main power and inside the first maximum
are separate and both have been retained.

### First maximum

The function `t^(k+1)e^(-t)` is maximized at `t=k+1`. Thus

$$
\frac{e^k}{k^k}t^{k+1}e^{-t}
\le\frac{k+1}{e}\left(1+\frac1k\right)^k
\le k+1.
$$

Since `delta>=1` and `e^t=p^f`, the maximum is at most `(k+1)p^f` for every
`k>=1` and every selected prime. This estimate does not assume `p` is fixed.

### Constants, field, and remaining maxima

The parameter table gives

$$
\frac{c^{(2)}}{p^\kappa}\le743,\qquad
a^{(2)}e p^\kappa\le52e,\qquad
\frac{d^{k+2}}{q^u}\le2^{k+1}.
$$

For the first inequality the largest relevant value is at `p=5`:
`557*4/3 = 742+2/3 < 743`. At `p=2,3`, the values are `406/4` and `648/3`.
The field quotient at `p=2` is `2^(k+2)/3 <= 2^(k+1)`; for odd primes it is
`1/2`. These substitutions are valid upper bounds even though their individual
maxima occur at different primes.

Put `M=max(log(8h),log p)`. Because `d<=2`, `e_p=1`, and `t>=log2`,

$$
\max\lbrace4+\log((k+1)d),1,t\rbrace\le tD_k.
$$

Also `p^f<=2p`, `max(log B,t)<=2M`, and `t>=log p`. The fact `p^f<=2p`
depends on using `f=2` only at `p=2`; it would be false for general inert
primes in a fixed quadratic field. The proof's field choice is therefore
material, and it is correct.

The product of the resulting numerical factors is

$$
743\cdot2\cdot2\cdot2\thinspace(104e)^k
=5944(104e)^k,
$$

where one factor 2 is the `2^(k+1)` contribution after extracting `2^k`, one
comes from `p^f<=2p`, and one from the final maximum. Hence

$$
v_p(Y^2-1)
<5944(104e)^k(k+1)^2F_kD_k\thinspace
\frac p{(\log p)^2}\Omega M.
$$

### Exponential dependence on rank

For `k>=2`, the elementary factorial bound and `(1+2/(k-1))^(k-1)<=e^2`
give

$$
F_k\le e^{k+1}(k+1)^2.
$$

At `k=1`, `F_1=4`, so the same estimate holds. If
`z=log(2(k+1))`, then `z>=log4>4/3` and `log2>2/3` imply

$$
D_k<7+\frac32z\le7z\le7(k+1).
$$

The last inequality follows from `log(2x)<=x` for `x>=2`. Therefore the
coefficient is bounded by

$$
41608e(104e^2)^k(k+1)^5
<124824\thinspace936^k(k+1)^5
<2^{10k+18}(k+1)^5.
$$

The final comparison uses `e<3`, `124824<2^18`, and `936<2^10`. It is strict
for every integer `k>=1`. This establishes T5.1 for `Y^2-1`; the two individual
signs follow from `v_p(Y-1),v_p(Y+1)<=v_p(Y^2-1)`.

## 4. T5.2: height elimination and small cases

Assume `n>=4`, `Y>1`, and both members are positive `n`-smooth integers with
`|X-Y|=1`. Put `L=log n`, `h=log Y`, and `k=omega(Y)>=1`.
Since `gcd(X,Y)=1`, every prime of `X` is eligible for T5.1. Summing its
valuation inequality with weight `log ell`, using `prod log q_j<=L^k`, gives

$$
h-1<2C_kn^2L^k\max\lbrace\log(8h),L\rbrace.
$$

The details that could have failed are all valid:

- `X>=Y/2>Y/e` gives `log X>h-1`.
- Every prime of `X` is at most `n`, and `ell/log ell<2n`; there are at most
  `n` such primes, so the prime sum is bounded by `2n^2` without a prime-number
  theorem or a bound on `omega(X)`.
- When `X=1`, necessarily `Y=2` and `h-1<0`, so the displayed inequality
  still holds. One need not incorrectly claim that a strict sum inequality
  holds for an empty prime support.

Set `U=4C_kn^2L^k` and `H=2U log(8U)`. Since `L>1` and `C_k>1`, we have
`U>=1` and `H>n`.

If `h<n`, the height assertion follows directly. If `h>=n`, then `h>=4`,
`max(log(8h),L)=log(8h)`, and `h<2(h-1)`, whence
`h<U log(8h)`. The function `t/log(8t)` is strictly increasing for `t>=4`.
Moreover,

$$
\log(8H)=\log(16U\log(8U))<2\log(8U),
$$

because `log(8U)<4U` for `U>=1`. It follows that `H/log(8H)>U`, excluding
`h>=H`. Thus `h<H` in both cases. Finally,
`log(8h)<log(8H)<2log(8U)` and `L<log(8U)`, proving both strict assertions
in (2), including the small-height range.

For the prescribed prime, `p<=n` follows from `p|X` and smoothness. Therefore

$$
v_p(X)<2C_k\frac p{(\log p)^2}L^k
\log(32C_kn^2L^k).
$$

The lower depth estimate is uniform in that entire prime range:

$$
E_n(p)\ge\frac n{2p}\qquad(n\ge8).
$$

For odd `p`, `floor(n/p)>=n/(2p)` because `n/p>=1`. For `p=2`,
`floor(n/2)+floor(n/4)-2 >=3n/4-4 >=n/4`. Combining these two estimates
gives precisely

$$
n<4C_k\left(\frac p{\log p}\right)^2L^k
\log(32C_kn^2L^k).
$$

For `k=0`, positivity and consecutiveness force `Y=1`, `X=2`, and `p=2`.
The inequality `v_2(X)>=E_n(2)` holds for `n>=4` only at `n=4,5`. These
exceptions do not enter the `n>=8` obstruction and are correctly retained.

## 5. T5.3: explicit support inequality

For every `k>=1`,

$$
\log C_k\le(15k+18)\log2\le33k\log2<23k.
$$

Here `k+1<=2^k`, and the cited elementary bound `log2<25/36` gives
`33log2<825/36<23`.

If `L<e`, the right side of (7) is negative: `L<3`, `log L>0`, and
`p>=2`. Hence (7) holds even for the two rank-zero exceptions. If `L>=e`
and `k>L/log L`, its left side exceeds `L`, which also proves (7).

In the remaining case `L>=e` and `1<=k<=L/log L`, the hypotheses of (3)
hold because `n>=e^e>8`. We have `k<=L`, `k log L<=L`, and
`log32<2L`; consequently

$$
\log(32C_kn^2L^k)<\log32+26L<28L.
$$

Taking logarithms of (3) therefore yields

$$
L<k(\log L+23)+2\log p+\log L+\log112-2\log\log p.
$$

The last two terms after `log L` are less than 6: `log p>=log2>2/3`, so
`112/(log p)^2<252<e^6`. Rearrangement gives (7) exactly. All uses of (3)
occur inside its valid range, and the smaller `n` cases are covered separately.

### Uniform consequence for a moving prime

Let `c=1-2alpha>0` and `D=2log A+6`. Substituting `p<=A n^alpha` in (7)
gives

$$
k>\frac{cL-\log L-D}{\log L+23}.
$$

No quantities depending on either support or on an exponent appear on the
right. This proves the claimed uniformity.

For completeness, one possible explicit, deliberately large effective onset
can be given. If `eta>=c`, the requested lower bound is nonpositive and the
conclusion is immediate. If `0<eta<c`, take

$$
L_0=\max\left\lbrace e,\exp(46c/\eta),\frac{16}{\eta^2},
\frac{4D}{\eta}\right\rbrace,\qquad
N=\left\lceil\exp(L_0)\right\rceil.
$$

For `L>=L_0`, `23(c-eta)/log L<=eta/2`. Also `log L<=sqrt L` for `L>=1`
implies `(log L+D)/L<=eta/2`. It follows that

$$
\frac{cL-\log L-D}{\log L+23}
\ge(c-\eta)\frac L{\log L}.
$$

This supplies an entirely explicit interpretation of the effectiveness claim
in T5.3. The enormous size of this onset is a quantitative limitation, not a
failure of the uniform asymptotic statement.

### Fixed-rank transition

For fixed `K>=1`, all factors on the right of (3) increase with `k` for
`n>=4`, so replacing `k` by `K` is valid. Set
`beta=(K-1)/2+epsilon` and `P=sqrt(n)/L^beta`.

Eventually `P>=4`. Although `t/log t` is not increasing throughout `[2,4]`,
the argument handles that boundary correctly: it decreases on `[2,e]`,
increases on `[e,infinity)`, and has equal values at 2 and 4. Hence
`p/log p<=P/log P` for every prime `2<=p<=P`. Equation (3) would imply

$$
1<4C_K L^{K-2\beta}
\frac{2L+K\log L+\log(32C_K)}{(L/2-\beta\log L)^2}
=(32C_K+o(1))L^{-2\varepsilon},
$$

which is impossible for large `n`. This proves (9). Keeping the denominator
`(log p)^2` is necessary for this particular logarithmic exponent.

### Liminf constant

Let `R=p L^((K-1)/2)/sqrt(n)` along an unbounded eligible sequence with
`k<=K`. It suffices to consider a subsequence on which `R` is bounded;
otherwise the asserted liminf lower bound is automatic.

Boundedness gives `p=O(sqrt(n))` and `log p<=L/2+O(log L)`. Conversely,
(7) gives

$$
2\log p>L-(K+1)\log L-23K-6.
$$

Thus `log p~L/2`, `p` tends to infinity, and `n/p` tends to infinity.
Legendre's digit formula and the elementary bound on the number of base-`p`
digits give

$$
E_n(p)\ge\frac n{p-1}-\frac L{\log p}-1-2\mathbf1_{p=2}
\ge(1-o(1))\frac np.
$$

The subtracted error is `O(1)` on this subsequence, while `n/p` diverges.
Using (5) with `K` and
`log(32C_K n^2L^K)~2L` now gives

$$
(1-o(1))\frac np
<(16C_K+o(1))pL^{K-1}.
$$

Therefore `liminf R^2>=1/(16C_K)`, or

$$
\liminf\frac{p(\log n)^{(K-1)/2}}{\sqrt n}
\ge\frac1{4\sqrt{C_K}},
$$

as claimed. The improvement from the rough depth `n/(2p)` to the asymptotic
depth `n/p` is justified on the bounded-ratio subsequence; it was not assumed
uniformly for all moving primes.

## 6. Attempted failure modes and boundaries

The following potential failure points were checked rather than assumed away:

| Potential problem | Finding |
| --- | --- |
| Missing Euler `e^k` in (1.10) | Present in the corrected derivation; both Euler contributions survive through the coefficient bound. |
| Wrong ideal versus rational valuation at `p=2` | No discrepancy: the selected dyadic extension is unramified, so `e_p=1`. |
| Illicit use of `K=Q` at `p=2` | The required extension `Q(zeta_3)` is explicitly used. |
| A height floor surviving when a base is 2 | The complement in (1.21) is empty; no floor survives. |
| Rank-one formula outside theorem scope | Theorem 2 explicitly covers rank one and permits the stronger `1/4000` bound; dropping that factor is safe. |
| Hidden Kummer assumption | Not required by Theorem 2; `delta>=1` follows from its subgroup definition. |
| Dropping the `f_p log p` maximum | It is retained and bounded by `2max(log(8h),log p)`. |
| Replacing `p^f` by a linear factor for arbitrary quadratic fields | Only the dyadic place has `f=2`, where `p^f=2p`; odd primes use `Q`. |
| Height sum silently bounding the support of `X` | It sums over the full support and only uses primes `<=n`. |
| Empty support when `X=1` | Treated through `h-1<0`; no false strict empty-sum claim is needed. |
| Rank zero and `log(log Y)` | T5.1-T5.2 use `Y>1`; the only eligible rank-zero cases are handled separately. |
| Applying the depth estimate below `n=8` | The global inequality (7) covers the small range without using (3). |
| Treating `p/log p` as increasing from 2 | The equal endpoint values at 2 and 4 supply the required global upper bound. |
| Claiming `E_n(p)~n/p` for every moving prime | The refinement is used only after a bounded ratio and (7) force `p~n^(1/2+o(1))` and `n/p` to diverge. |
| Uniformity in `A`, `alpha`, and `eta` | The theorem fixes these three parameters before the onset; an explicit onset depending only on them is available above. |

The proof does not imply that the constants are sharp, that the fixed-rank
liminf is attained, or that all moving primes are obstructed. Its support-growth
coefficient is positive only for `alpha<1/2` (and informative `eta<1-2alpha`).
It does not establish existence whenever a necessary inequality is satisfied.

T5.4 and subsequent claims, numerical census completeness, novelty claims, claim
database consistency, and all Lean files are outside this review's verdicts.
No abc, GRH, effective abc constant, or 2026 announcement is used in the
reviewed T5.1-T5.3 deductions.
