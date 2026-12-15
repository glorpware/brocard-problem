# Independent hostile mathematical review: T5.1–T5.8

Date: 2026-12-10.

Reviewer: **independent GPT-6 Astra Pro subagent `hostile_review`**.
This is an AI referee-style review of repository evidence, not a human referee
report and not a machine-checked formal proof.

Checkout: `/workspace/scratch/ec00d901d7a5/brocard-side`.
Branch: `research/side-moving-prime-smooth-support`.
HEAD observed during review: `76d4280586a68d0fa9f7f6db9ba477dda162791e`.
The reviewed T5 files were present as working-tree additions. The hashes below,
rather than that HEAD alone, identify the reviewed material.

## 1. Verdict and exact scope

**PASS for the current written mathematical deductions T5.1–T5.8, accepting
Yu's published Theorem 2 as an external theorem, and PASS for reproduction of
the stated exact finite computations. No first invalid inference was found in
the repaired version.**

The repair of the missing Euler factor is necessary: source equation (1.10)
contains `(a^(2) e p^kappa)^k`, with Euler's number `e`. I independently checked
the corrected coefficient chain against the original source and found that
the replacement

$$
C_k=2^{10k+18}(k+1)^5
$$

is sufficient. I do not endorse the withdrawn derivation of the smaller
constant. Failure of that earlier derivation does not, by itself, prove that
the earlier numerical inequality was false; the corrected derivation is what
has passed this review.

The review includes:

- Every mathematical assertion and proof step in T5.1–T5.8.
- The entire source specialization in `docs/research/T5-yu-source-audit.md`.
- Original Yu source text for printed pages 318–324, and visual inspection of
  printed pages 320, 323 and 324.
- Source inspection and execution of all three named Python programs.
- Comparison of fresh program output with the three stored JSON reports.
- Additional exact boundary checks, detailed below.
- Source inspection of the auxiliary Lean lemma, with **no build or axiom
  audit**.

The review does not include a reconstruction of Yu's long proof, verification
of unrelated earlier research claims, a proof of Brocard–Ramanujan, a new
Brocard exclusion interval, or a proof of sharpness of the moving-prime
transition. It introduces no new research theorem and makes no remote change.

Repository `AGENTS.md` was read. It refers to `~/workspace/AGENTS.md` and
`~/workspace/rules/mathematics.md`; both were checked at the actual home
directory `/home/agent` and were absent. The requested
`docs/guides/research-prompts.md` was also absent. Their contents were not
invented or presumed. The available repository instruction to distinguish
written proofs from built Lean results has been followed.

### Claim-by-claim disposition

| Claim | Result | Scope of the result |
| --- | --- | --- |
| T5.1 | PASS | Uniform local bound from Yu (2013), with both source maxima, the Euler factor, full rank, `p=2`, and `k=1` checked. |
| T5.2 | PASS | Height elimination without a bound on the support of `X`; explicit strict obstruction for `n>=8`; rank-zero exceptions checked. |
| T5.3 | PASS | Variable-rank support inequality and effective eventual growth; fixed-rank threshold and liminf constant checked with their stated quantifiers. |
| T5.4 | PASS | Elementary exponent cap, necessary integer inequalities, and rank-one liminf bound, including dyadic lifting and `X=1`. |
| T5.5 | PASS | Complete binary rank-one classification, using the finite certificate and the separately checked infinite tail induction. |
| T5.6 | PASS | Exact computations reproduced; the diagnostic height cutoff is kept separate from the complete binary classification. |
| T5.7 | PASS | Infinite unrestricted-prime counterfamily and the interval `[p_j,2p_j-1]`; no Fermat primality assumption. |
| T5.8 | PASS as real algebra; Lean unbuilt | The scalar implication is valid and matches the source statement. Compilation and axiom auditing were not performed. |

## 2. Independent primary-source check of T5.1

The external input is Kunrui Yu, *p-adic logarithmic forms and a problem of
Erdős*, Acta Mathematica 211 (2013), 315–382,
[DOI 10.1007/s11511-013-0106-x](https://doi.org/10.1007/s11511-013-0106-x).
The locally inspected original PDF has SHA-256
`b61c0c55abe88b0717f7dccd2ff791f68480aa85e73fa856718c16e68b9ec2df`.

### 2.1 Applicability and all parameter choices

The relevant result is Theorem 2, equation (1.27), printed p.323. It explicitly
permits rank one. It requires (1.5) and (1.16), and the condition `Xi != 1`.
One must not substitute the more restrictive statement of the main theorem
on p.321, which starts at dimension two and also displays condition (1.17).
The variant actually used in T5 has the needed stated scope.

For `Y=product(q_j^r_j)>1`, taking bases `alpha_j=q_j`, exponents `b_j=2r_j`,
and `Xi=Y^2` satisfies every relevant condition:

- Distinct rational primes are multiplicatively independent, including after
  extension of the coefficient field. Any relation would already be an
  equality of rational numbers and would contradict unique factorization.
- Every base is a local unit because `p` does not divide `Y`.
- The rank equals the number `k` of bases. Thus the complement in source
  (1.21) is empty, and `Omega=product(log q_j)`. There is no missing maximum
  of `log q_j` with 1, or with the floor in (1.25).
- `Y>1` ensures `Xi != 1` and ensures positive logarithms where needed.
- `B=8 log Y` is a permitted real parameter in (1.23). Since
  `r_j <= log Y/log 2` and `log 2>2/3`, it exceeds each `2r_j`; since
  `log Y>=log 2`, it also exceeds 3.

The independent field/constant check gives:

| Prime case | Field | `d` | `e_p` | `f_p` | Source `q^u` | `p^kappa` | `a^(2)` | `c^(2)` |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `p=2` | `Q(zeta_3)` | 2 | 1 | 2 | 3 | 4 | 13 | 406 |
| `p=3` | `Q` | 1 | 1 | 1 | 2 | 3 | 7 | 648 |
| `p>=5` | `Q` | 1 | 1 | 1 | 2 | 1 | 7 | `557(p-1)/(p-2)` |

For `p=2`, the root of unity is required by source (1.5). The polynomial
`x^2+x+1` has no root over `F_2` and discriminant `-3`; this gives the
unramified degree-two place. Since `e_p=1` in every selected field, the ideal
valuation of a rational integer equals its ordinary rational `p`-valuation.
The values of `p^kappa` follow directly from source (1.2), including
`kappa=0` for `p>=5`. Also `log* d=1` for `d=1,2`.

Source (1.6) defines `delta` as an index of a subgroup in the residue
multiplicative group, so `delta>=1`. This holds at rank one as well as at
higher rank. No appeal to source Kummer condition (1.7) is needed, because
the specialization uses only that elementary lower bound for the index.

### 2.2 The Euler factor and domination of the complete constant

Visual inspection of original printed p.320 confirms the Euler factor in
source (1.10). Combining (1.10), (1.26), and (1.27), the coefficient before
`Omega` and the last maximum is exactly the one displayed in the repaired
audit, with

$$
t=f_p\log p,\qquad
F_k=\frac{(k+1)^{k+1}}{(k-1)!},\qquad
D_k=1+\frac{4+\log(2(k+1))}{\log2}.
$$

In particular, the first maximum contains both `p^(f_p)/delta` and
`e^k t^(k+1)/k^k`. Neither term has disappeared.

I checked each simplification independently:

1. The maximum of `t^(k+1) exp(-t)` on positive `t` occurs at `t=k+1`.
   Together with `(1+1/k)^k <= e`, this gives
   `e^k t^(k+1)/k^k <= (k+1)e^t`. Hence the first source maximum is at
   most `(k+1)p^(f_p)`, uniformly in `k` and `p`.
2. The source table gives `c^(2)/p^kappa <= 743`,
   `a^(2)e p^kappa <= 52e`, and `d^(k+2)/q^u <= 2^(k+1)`.
   The largest first ratio in the odd-prime cases occurs at `p=5` and is
   `2228/3 < 743`.
3. The second source maximum is at most `t D_k`, since `t>=log 2`,
   `d<=2`, and `e_p=1`.
4. `p^(f_p)<=2p`; in the dyadic case it is exactly 4. Also
   `max(log B,t) <= 2 max(log B,log p)` and `t>=log p`.

The resulting coefficient is

$$
5944(104e)^k(k+1)^2F_kD_k.
$$

For `k>=2`, the factorial estimate and the inequality
`(1+2/(k-1))^(k-1)<=e^2` give
`F_k<=e^(k+1)(k+1)^2`. At `k=1`, `F_1=4` satisfies the same bound.
Writing `z=log(2(k+1))`, the bounds `log 2>2/3`, `z>4/3`, and
`z<=k+1` give `D_k<7(k+1)`. Therefore

$$
\begin{aligned}
5944(104e)^k(k+1)^2F_kD_k
&<41608e(104e^2)^k(k+1)^5\\
&<124824\thinspace936^k(k+1)^5\\
&<2^{10k+18}(k+1)^5.
\end{aligned}
$$

The final domination follows from `124824<2^18` and `936<2^10`; it does
not require a large-rank limit. The factor `1/4000` available at rank one
can safely be discarded because this only enlarges a positive upper bound.

The argument bounds `v_p(Y^2-1)` itself. It therefore proves the stronger
version stated in T5.1, as well as each separate sign bound displayed in the
source audit. The retained maximum
`max(log(8 log Y),log p)` is essential to this derivation. The audit does not
delete or weaken it.

## 3. T5.2: height elimination and the uniform factorial lower depth

The summation argument applies the local bound at every prime dividing `X`.
Consecutiveness gives coprimality, and all those primes are at most `n`.
Replacing the product of opposite-prime logarithms by `(log n)^k` is valid
because every prime dividing `Y` is at most `n`. No support restriction on
`X` has entered.

For `Y>=2`, `X>=Y-1>=Y/2>Y/e`, so `log X>h-1`. The crude prime sum
bound `sum_{ell<=n} ell/log ell <= 2n^2` is valid: there are at most `n`
terms, each at most `2n`, because `log ell>=log2>1/2`. This gives precisely
the stated bound (4). For the possible general smooth pair `X=1,Y=2`,
`h-1<0`, so the asserted inequality remains valid even though the actual
prime support of `X` is empty.

The inversion of `h<U log(8h)` is valid with
`U=4C_k n^2(log n)^k` and `H=2U log(8U)`. In the case `h>=n>=4`,
`h<2(h-1)` and the maximum really equals `log(8h)`. The function
`t/log(8t)` has positive derivative on `t>=n`. The estimate
`log(8H)<2log(8U)` follows from `log(8U)<4U`, valid for `U>=1`.
Consequently `H/log(8H)>U`, which contradicts `h>=H`.

The omitted small-height possibility causes no gap: `h<n<H`, and both
`log(8h)` and `log n` are below `2log(8U)`. The latter also follows
directly from `U>=n^2` in the present range. All logarithms used in these
steps have positive arguments, including the boundary `Y=2`.

For odd `p<=n`, the bound
`E_n(p)>=floor(n/p)>=n/(2p)` uses a finite inequality valid for every
`n/p>=1`, rather than an asymptotic with fixed `p`. For `p=2`,

$$
E_n(2)\ge\lfloor n/2\rfloor+\lfloor n/4\rfloor-2
\ge3n/4-4\ge n/4\quad(n\ge8).
$$

Combining this lower bound with the strict local upper bound gives the
factor 4 in (3) with the displayed powers of `log p` unchanged.

Rank zero is correctly separated. `Y=1` forces `X=2`, the prescribed
prime is 2, and `E_n(2)<=1` occurs exactly at `n=4,5` for `n>=4`.
The depth at `n=6,7` is 2, and at `n=8,9` it is 5. Thus the rank-zero
exception cannot contaminate the obstruction claimed for `n>=8`.

## 4. T5.3: varying rank, effective growth, and fixed-rank limits

The estimate `log C_k<23k` is valid for all `k>=1`, not merely
asymptotically: use `k+1<=2^k`, followed by
`(15k+18)log2<=33k log2<23k`.

The three-way split used to prove (7) is complete:

- If `L<e`, its right-hand side is negative for `n>=4` and `p>=2`.
  The left-hand side is nonnegative, including the rank-zero exceptions.
- If `L>=e` and `k>L/log L`, the claimed inequality is immediate.
- In the remaining case, `k>=1` and `n>8`, so (3) applies. The estimate
  `log(32 C_k n^2 L^k)<28L` follows from `k log L<=L`,
  `23k<=23L`, and `log32<2L`. Taking logarithms gives the constant
  `log112-2log log p`, which is below 6 even at `p=2`.

This proves (7) with constants independent of all bases and exponents. For
fixed `A>=2` and `0<=alpha<1/2`, substitution of
`log p<=log A+alpha L` gives the claimed eventual support coefficient.
The effective onset is justified by this explicit inequality: for fixed
parameters the terms involving `log L` and constants have a computably
vanishing ratio to `L`. When `eta>=1-2alpha`, the lower bound is already
nonpositive, so no exceptional quantifier issue arises. No fixed-rank
assumption has been made in this part.

For the fixed-rank threshold, replacing `k` by `K` increases all relevant
positive factors for `n>=4`. The monotonicity issue at the small prime 2 is
correctly handled: `t/log t` is increasing for `t>e`, and its values at 2
and 4 agree. Thus the comparison with `P=sqrt(n)/L^beta` is valid once
`P>=4`. The resulting power is exactly
`K-2beta-1=-2epsilon`, so the upper expression tends to zero.

For the liminf statement (10), the bounded-subsequence reduction is valid.
On a subsequence with bounded
`p L^((K-1)/2)/sqrt(n)`, inequality (7) yields
`log p/L>=1/2-o(1)` and the bounded ratio yields the opposite upper
estimate. Hence `log p~L/2`, `p` tends to infinity, and `n/p` tends to
infinity. The digit-sum form of Legendre's formula gives

$$
E_n(p)\ge\frac{n}{p-1}-\frac{L}{\log p}-1-2\mathbf1_{p=2}
=(1-o(1))\frac np
$$

as a lower estimate on that subsequence. The discarded terms are of
constant order there and are negligible relative to `n/p`.
The local upper estimate becomes
`(16C_K+o(1))p L^(K-1)`. This gives precisely the stated constant
`1/(4sqrt(C_K))`, after squaring the normalized ratio. A sequence violating
the asserted liminf would have the required bounded subsequence, so no
unbounded-ratio case is missing.

The paper does not claim these constants are optimal; the separate
rank-one argument is stronger.

## 5. T5.4: elementary prime-power argument

For an odd prime `ell` dividing `X=q^r±1`, one has `ell!=q` and
`d=ord_ell(q)` dividing both `ell-1` and `2r`. Since `ell` divides neither
`2` nor `d`, the lifting identity has exactly the claimed additional term
`v_ell(r)`. It yields

$$
\ell^{v_\ell(X)}
\le\ell^{v_\ell(q^{2r}-1)}
<q^{\ell-1}\ell^{v_\ell(r)}.
$$

For `ell=2`, the prime `q` is odd and `q^2` is 1 modulo 8, so the
dyadic lifting identity with `v_2(r)` is valid without an extra exceptional
case. Its bound is `2^(v_2(X))<q^2 2^(v_2(r))`.

Multiplication over all primes of `X` gives `X<q^D r`. This multiplication
needs `X>1`; the note separately treats `X=1`, which forces `q=2,r=1`
and satisfies the exponent conclusion directly. The case `q=2,X>1` also
works: the support of `X` has no dyadic prime, and including the extra 2 in
`D` merely enlarges the bound.

At `n>=4`, `D>=4`. The induction beginning with `2^D>=2D+1` and doubling
at each successive `r` is valid for every integer `r>=2D`. It gives
`q^r-1>q^D r`, contradicting the bound for `X`; hence `r<2D<=2n^2`.
The inequality `D<=sum_{ell<=n, prime} ell<=n(n+1)/2<=n^2` is valid.

The necessary integer bounds follow by
`p^(v_p(r))<=r<2n^2` and `q<=n`. They remain strict and make no assumption
on the support size of `X`.

For the rank-one liminf, the binary inequality excludes `p=2` eventually.
For odd primes, using `floor(n/p)>n/p-1` in (11) gives exactly (13).
On any subsequence with bounded `p/sqrt(n)`, the right-hand side of (13)
is at most `(p^2+3p)L<=2p^2 L`, since `p>=3` and `p<=n`.
It follows that `p^2>n log3/(2L)`. Together with the bounded normalized
ratio this forces `log p/L->1/2`. After division of (13) by `nL`, all
terms except `p^2/n` on the right vanish. Thus
`p^2/n>=1/2-o(1)`. The claimed universal liminf follows by the usual
bounded-subsequence contradiction. No attainment of the constant is proved
or asserted.

## 6. T5.5–T5.6: finite certificate and infinite binary tail

Both standalone programs examine every odd prime base `q<=n`, every integer
`1<=r<2D(n)`, and both signs, for `4<=n<=23`. The exclusion of `q=2` is
correct here: the prescribed binary depth is positive for every `n>=4`, so
`X` must be even and `Y` must be odd.

The producer uses a sieve, floor-sum depth, successive multiplication, and
prime-factor stripping. The verifier uses trial primality, the exact integer
`n!/4`, a modular depth filter, descending exponents, and repeated gcd
saturation. They do not import common helpers. Their coverage still rests
on the separately reviewed exponent lemma; numerical agreement alone would
not establish that lemma.

Fresh executions reproduce:

| Quantity | Verified value |
| --- | ---: |
| Signed cases in producer | 17,558 |
| Signed cases in verifier | 17,558 |
| Binary residue passes in verifier | 234 |
| Qualifying tuples | 27 |
| Counts at `n=4,5,6,7,8,9` | `3, 8, 5, 9, 1, 1` |
| Qualifying tuples at `n=10..23` | 0 |

The tuple digest in both executions is
`ad704dc4e4ce540463224118ef5316ccab0a0bd18b3884adf1fe279ed064deb1`.
The complete listed table in T5.6 agrees with the executable output.

The infinite tail is logically separate. At both `n=24,25`, `E_n(2)=20`.
The exact comparisons are `1048576>663552` and `1048576>781250`.
For every step of length two, one of the two new factorial factors is even,
so the depth increases by at least one. At `n>=24`,
`((n+2)/n)^4<2`, with the exact controlling comparison
`13^4=28561<41472=2*12^4`. Induction on the two parities excludes the entire
tail. Combining the tail with the finite exhaustive computation proves the
cutoff at 10 and the unique pair `(2400,2401)` at each of `n=8,9`.

The separate census was also executed. Its two methods agree on all
consecutive smooth pairs with `4<=n<=40` and `max(X,Y)<=20000`, producing
8,270 oriented eligible-prime records and the digest
`873129290bb5fd6dc62553314c8efaa7126a18555e81d7330a3381974f938603`.

| `omega(Y)` | Record count |
| ---: | ---: |
| 0 | 2 |
| 1 | 431 |
| 2 | 3004 |
| 3 | 3552 |
| 4 | 1259 |
| 5 | 22 |

Its additional complete rank-one routes use 17,558 and 103,902 signed cases
respectively and produce the same 27 tuples. The second route's modular
primorial-power smoothness test is exact: the exponent `x.bit_length()` is
at least every possible prime valuation in `x`; hence divisibility by that
primorial power is equivalent to permitted prime support.

The diagnostic census is correctly described as bounded in height. It is
not used to prove an unbounded-height assertion. Fresh output from each of
the three programs was compared with its stored JSON report and matched as
a complete parsed object.

## 7. T5.7 and T5.8

For the Fermat family, every prime factor of `X=F_j` is at most its largest
prime factor `p_j`, while `Y` is a power of 2. At `n=p_j`, the odd prime
depth is exactly one. For every integer `n` in `[p_j,2p_j-1]`, it remains
one because `p_j^2>2p_j-1`; smoothness is preserved by increasing `n`.

The Fermat product identity makes distinct Fermat numbers coprime.
Therefore their largest prime factors are distinct, so the sequence of
indices is unbounded. This does not require infinitely many Fermat primes,
or factorization of all Fermat numbers. The four explicit factorizations in
the diagnostic program passed exact primality and product checks. This
family refutes unrestricted moving-prime support growth but does not show
that the square-root transition is attained.

The scalar implication in T5.8 is valid for arbitrary real `N,p,d,B` under
its three displayed assumptions; no positivity assumption on `d`, `B`, or
`N` is missing. Multiplication by `2p>0` gives the needed strict upper
inequality. The Lean source states exactly that implication and uses the
corresponding transitivity and positive-multiplication lemmas.

`lean/lean-toolchain` specifies `leanprover/lean4:v4.24.0`. Both
`shutil.which('lean')` and `shutil.which('lake')` returned `None`. I did not
attempt a build, and I make no assertion that the import, tactic elaboration,
kernel checking, or axiom inventory has succeeded. T5.8 must retain its
unbuilt status.

## 8. Commands and checks actually performed

The three requested reproduction commands were executed with the checkout
as working directory, and each returned exit code 0:

```sh
python3 scripts/arithmetic/moving_prime_support.py
python3 scripts/arithmetic/verify_moving_prime_support.py
python3 scripts/arithmetic/moving_prime_support_census.py
```

They were executed a second time as subprocesses by the following exact
audit, which compared stored reports and checked finite boundary cases:

```python
import hashlib, json, math, pathlib, subprocess, sys

root = pathlib.Path(".")
for script, name in [
    ("moving_prime_support.py", "producer.json"),
    ("verify_moving_prime_support.py", "verifier.json"),
    ("moving_prime_support_census.py", "census.json"),
]:
    out = subprocess.check_output(
        [sys.executable, str(root / "scripts/arithmetic" / script)]
    )
    saved = (root / "docs/data/moving-prime-support" / name).read_bytes()
    assert json.loads(out) == json.loads(saved), name
    print(name, "MATCH", "sha256", hashlib.sha256(saved).hexdigest())


def primes_up_to(n):
    return [
        p for p in range(2, n + 1) if all(p % d for d in range(2, math.isqrt(p) + 1))
    ]


def depth(n, p):
    value = -2 if p == 2 else 0
    m = n
    while m:
        m //= p
        value += m
    return value


primes = primes_up_to(2000)
checks = 0
for n in range(8, 2001):
    for p in primes:
        if p > n:
            break
        assert 2 * p * depth(n, p) >= n, (n, p)
        checks += 1
assert [n for n in range(4, 2001) if depth(n, 2) <= 1] == [4, 5]
assert [depth(n, 2) for n in range(4, 10)] == [1, 1, 2, 2, 5, 5]
for n in range(24, 2001):
    assert 2 ** depth(n, 2) > 2 * n**4
for n in range(4, 2001):
    assert depth(n + 2, 2) >= depth(n, 2) + 1
for k in range(1, 129):
    assert 124824 * 936**k < 2 ** (10 * k + 18)
print("Exact E_n(p) >= n/(2p) checks:", checks, "for n=8..2000 and every prime p<=n")
print(
    "Rank-zero exceptions n=4,5; binary depths n=4..9; tail anchors/steps through 2000; coefficient domination k=1..128: PASS"
)
```

This returned exit code 0 and reported 329,238 exact factorial-depth checks.
All computations use Python integers, not floating-point comparisons. These
finite tests supplement the written arguments; they do not replace any
universal or asymptotic proof.

Inspection commands included `pwd`, `rg --files` for the specified targets,
`cat AGENTS.md`, `cat docs/guides/research-prompts.md` (absent), `cat` of both
T5 Markdown files, all three Python files, and the Lean file, and these
original-source reads:

```sh
sed -n '1,760p' /workspace/scratch/ec00d901d7a5/yu2013.txt
sed -n '350,575p' /workspace/scratch/ec00d901d7a5/yu2013.txt
sed -n '288,355p' /workspace/scratch/ec00d901d7a5/yu2013.txt
git status --short
git branch --show-current
git rev-parse HEAD
```

The first long source output was truncated by the tool display, so the
relevant later pages were read again with the narrower commands rather than
treated as seen. The original page images `yu2013-p6.png`, `yu2013-p9.png`,
and `yu2013-p10.png` were inspected with `view_image`. Filesystem checks
confirmed the absence of the referenced external workspace rule files.
Python `pathlib` and `shutil.which` checks confirmed the actual home path,
the pinned toolchain string, and the absence of `lean`/`lake` executables.
`sha256sum` was run on the files in the following manifest, with repeated
hashing of the core T5 inputs confirming no change during their review.

## 9. SHA-256 manifest of the reviewed evidence

Paths without an absolute prefix are relative to the checkout.

| File | SHA-256 |
| --- | --- |
| `AGENTS.md` | `fa9c61d2c8f75b4ab6522113971d45d8f3f659790ab55ee0ce729c504b95566e` |
| `branches/T-moving-prime-smooth-support.md` | `6793c9fc97f7e13b74da9eb4ff60433b1f863dea50a9dc8b7d2e1a7aea1acd5f` |
| `docs/research/T5-yu-source-audit.md` | `1520ffc68b53625fc27caa2eb974850d89ed59950d0c55a2079f961d4556f818` |
| `scripts/arithmetic/moving_prime_support.py` | `5201e8770a8987d96c8b624b0f87f46e90b4ebc834a5084ba04702031aac1f35` |
| `scripts/arithmetic/verify_moving_prime_support.py` | `fae3b2e2b2bb9ae6da12c7d5d1b56bbd311b5e0a9b21ef371fe3386be83a9933` |
| `scripts/arithmetic/moving_prime_support_census.py` | `676e566f9be6a225fed4878d82744fc984222e2975e47734d7b32bc16e693e69` |
| `lean/Brocard/Smooth/MovingPrimeDepthTransfer.lean` | `b2729cda88383826bbf299c695d9f29d59ac46e3d3886413d330563024bfe208` |
| `docs/data/moving-prime-support/producer.json` | `ef44a160b5339ab129868dc80f8bc94b2a950eb4a1b206b1173c050f70a7f500` |
| `docs/data/moving-prime-support/verifier.json` | `43c9372e56b7a295dad26cc1d33425af12646a72824782ee57726f1ccb21d225` |
| `docs/data/moving-prime-support/census.json` | `952be7ad67cafccc7c589de61da1a2512a47c99f3000a485df7add44782e2fc4` |
| `/workspace/scratch/ec00d901d7a5/yu2013.pdf` | `b61c0c55abe88b0717f7dccd2ff791f68480aa85e73fa856718c16e68b9ec2df` |
| `/workspace/scratch/ec00d901d7a5/yu2013.txt` | `2f3f5c3f9177ad9840027481f68c1d521c6b654ffc9a9e606d129d985e3fc008` |
| `/workspace/scratch/ec00d901d7a5/yu2013-p6.png` | `d3ec301ec0aeb9e1913eb79510eb21a73b45ed0577a4a2caa076066e220ebbeb` |
| `/workspace/scratch/ec00d901d7a5/yu2013-p9.png` | `4c2440932b87cd4101c52bf3571b49f93b3b9b3b815fd827f58914843e601472` |
| `/workspace/scratch/ec00d901d7a5/yu2013-p10.png` | `15c01c911f82159503ea9a50541e27b0016ea170ce7fd8a963038b1c0f442f9d` |

## 10. Required corrections and remaining evidence limits

No additional mathematical correction is required for the current hashed
version. The earlier missing-Euler-factor derivation remains withdrawn; the
repair is independently supported above.

The evidence labels must continue to preserve three distinctions:

1. Yu's published theorem is the accepted external mathematical input; this
   report checks its specialization, not its complete proof.
2. The binary classification combines a written exponent bound and tail
   induction with executed exact finite code. The general census has an
   explicit height cutoff and supports no additional unbounded statement.
3. The scalar Lean source is unbuilt. Neither this report nor the executed
   Python programs turn T5.1–T5.7 into Lean formalizations, or T5.8 into a
   successfully compiled and audited result.

The conclusions are unconditional relative to the accepted published theorem:
they use neither abc nor any of the project’s announced standing hypotheses.
They do not resolve the original Brocard–Ramanujan conjecture or demonstrate
optimality of the square-root transition.
