# Expanded Pell class-number plateaus: results, evidence, and handoff

This handoff records the research branch at its published tip. The [evening integration review](evening-integration-2026-12-10.md) gives the subsequent proof reviews, build results and corrections.

## Branch, base, and principal result

This continues the first completed plateau investigation on
[`research/a6-pell-class-number-plateaus`](https://github.com/glorpware/brocard-problem/tree/28fba1fcf3b4c1f52604a40dde41644f0eef2dfd).
The original main base is
[`fbbc55d9492c906d889f8704c818c675826cd9e4`](https://github.com/glorpware/brocard-problem/commit/fbbc55d9492c906d889f8704c818c675826cd9e4).
The expansion starts from the first result,
[`8aad62000781e96b00bcda2db56108b18659f599`](https://github.com/glorpware/brocard-problem/commit/8aad62000781e96b00bcda2db56108b18659f599),
whose tree is `7b9069e06ad8054b18392603ecfa576abcb8abd8`.
It does not update or merge main. The original evidence is retained.

The strongest additional sufficient family is:

$$
\boxed{\quad n\ge24,\quad n!=Ds^2,\quad
D\not\equiv6\pmod9,\quad
3\nmid h\bigl(\mathbb Q(\sqrt{-3D})\bigr)
\quad\Longrightarrow\quad n!+1\text{ is not a square}.\quad}
$$

Here `D>1` is squarefree and the class number is that of the **imaginary
maximal order**. Its membership certificate is independent of computing the
real fundamental Pell unit, its coefficient, or its regulator. Sharper
residue cases have thresholds 15 and 18; individual smaller indices can
still be excluded by their exact finite inequalities.

The other main improvement uses the exact factorial coefficient valuations.
It resolves `n=11,15`, which survived the earlier divisibility-only local
test. Ramified towers at every prime at least five provide an additional
family, together with sufficient tests requiring one order class number.

These are unconditional deductions with independently certified examples.
They prove neither infinitude of the factorial members nor the unrestricted
Brocard–Ramanujan conjecture. The finite examples lie within established
search ranges; this investigation does not enlarge those ranges.

## 1. How the mirror certificate works

The complete proof is in
[A-pell-structural-plateaus.md](../../branches/A-pell-structural-plateaus.md).
The published input is Georges Gras, *On p-rationality of number fields.
Applications – PARI/GP programs*, DOI
[10.5802/pmb.35](https://doi.org/10.5802/pmb.35), Example 1.5 and §5.1.3.
The latter is used as a theorem about local units; its regulator expression
is not evaluated by the computation.

The mirror field is recognized directly from `D`. Its squarefree negative
radicand and fundamental discriminant are

$$
q=\begin{cases}-3D&3\nmid D,\cr-D/3&3\mid D,\end{cases}
\qquad
\Delta^\ast=\begin{cases}q&q\equiv1\pmod4,\cr4q&\text{otherwise}.
\end{cases}
$$

The real order is `O0=Z[sqrt(D)]`, discriminant `4D`. Set `f0=2` when
`D=1 mod 4`, otherwise `f0=1`. Its triadic tower has orders
`Z[3^j sqrt(D)]`, discriminants `4D*3^(2j)`, and absolute conductors
`f0*3^j`. In particular, the tower need not start at the maximal order.

Write `H_j=h+(4D*3^(2j))`. The first equality `H_(j+1)=H_j` with **j>=1**
identifies the depth `b3`. An equality at levels zero and one determines
the scalar rank and can be followed by growth.

Under the mirror hypothesis, the maximal-order positive unit has the
primitive local behavior described by Gras. Passing to the integer order
can cube that generator when `D=5 mod 8`. The proof retains this loss:

| Residue case | Integer-order rank and depth | Divisor of the required triadic order |
| --- | --- | ---: |
| `D=3 mod 9`, `D!=5 mod 8` | `r3=3,b3=1` | `3^v` |
| `D=3 mod 9`, `D=5 mod 8` | `(r3,b3)=(3,1)` or `(1,1)` | `3^max(v-1,0)` |
| `3` does not divide `D`, `D!=5 mod 8` | `r3` is one or two, `b3=1` | `3^max(v-1,0)` |
| `3` does not divide `D`, `D=5 mod 8` | `r3` is one or two, `b3` is one or two | `3^max(v-2,0)` |

Here `v=v3(s)`. Thus the first positive-level plateau occurs by level two.
The proof explicitly checks ramification at three and the possibility that
the full maximal-order fundamental unit has norm minus one.

### The finite meaning of early enough

Put `c=ceil(sqrt(D+1))` and define the integer Chebyshev cap

$$
K=\max\lbrace j:T_j(c)^2\le n!+1\rbrace,\qquad
T_0=1,\quad T_1=c,\quad T_{j+2}=2cT_{j+1}-T_j.
$$

Let `B3` be the divisor in the table. A Brown solution would have a Pell
exponent `1<=k<=K` divisible by `B3`. The actual finite exclusion is
**B3>K**. All retained examples verify the integer bracket
`T_K(c)^2 <= n!+1 < T_(K+1)(c)^2`; none replaces this comparison by an
unevaluated asymptotic estimate.

The uniform thresholds follow from `K<n`, already proved in A6.40, and
the explicit inequalities `3^v>n` for `n>=15`, `3^(v-1)>n` for `n>=18`,
and `3^(v-2)>n` for `n>=24`. The last two use six initial cases and the
fact that advancing six factorial indices increases `v` by at least one.
Every successful test excludes **Pell index one** as well as all higher
indices allowed by the height cap.

### All mirror exclusions in the retained census

The census covers every `4<=n<=50`, including failures. In this table
`lambda` is the exponent loss in `B3=3^max(v-lambda,0)`.

| `n` | Squarefree `D` | Imaginary class number | `v` | `lambda` | `B3` | `K` |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 9 | 70 | 8 | 2 | 1 | 3 | 2 |
| 20 | 46189 | 176 | 4 | 2 | 9 | 3 |
| 21 | 969969 | 64 | 4 | 0 | 81 | 3 |
| 22 | 176358 | 176 | 4 | 0 | 81 | 3 |
| 24 | 676039 | 640 | 5 | 1 | 81 | 3 |
| 25 | 676039 | 640 | 5 | 1 | 81 | 4 |
| 29 | 1292646 | 224 | 6 | 0 | 729 | 4 |
| 30 | 1077205 | 1024 | 7 | 2 | 243 | 4 |
| 31 | 33393355 | 8576 | 7 | 1 | 729 | 4 |
| 32 | 66786710 | 11392 | 7 | 1 | 729 | 4 |
| 38 | 353452638 | 5632 | 8 | 0 | 6561 | 4 |
| 39 | 1531628098 | 45568 | 9 | 1 | 6561 | 4 |
| 41 | 156991880045 | 422912 | 9 | 2 | 2187 | 4 |
| 42 | 134564468610 | 82688 | 9 | 0 | 19683 | 4 |
| 45 | 105204948186 | 80896 | 10 | 0 | 59049 | 4 |
| 50 | 71661341518 | 445952 | 11 | 1 | 59049 | 5 |

The complete discriminants, factorial decompositions, cap endpoints and
class-number fingerprints are in the manifest. For example, `n=50` uses
the imaginary maximal order of discriminant `-859936098216`, independently
counted class number `445952`, and the finite contradiction `59049>5`.

## 2. Exact valuations sharpen the joint depth requirement

The full proof and mixed-conductor interpretation are in
[A-pell-multiprime-plateaus.md](../../branches/A-pell-multiprime-plateaus.md).
For selected primes `S` dividing `s`, write `w_p=vp(s)>0`. The class-number
towers give the fundamental unit's scalar ranks `r_p` and seed depths `b_p`
without constructing its generator. Local lifting gives

$$
v_p(y_k)=b_p+v_p(k/r_p)\quad\text{when }r_p\mid k.
$$

Set

$$
R=\operatorname{lcm} _ {p\in S}r_p,\qquad
e_p=w_p-b_p+v_p(r_p).
$$

The selected exact valuations can occur simultaneously if and only if
`b_p<=w_p` and `vp(R)<=e_p` for every selected prime. When compatible,
all admissible exponents are

$$
k=k_{\min}a,\qquad
k_{\min}=R\prod_{p\in S}p^{e_p-v_p(R)},\qquad
\gcd\left(a,\prod_{p\in S}p\right)=1.
$$

Intersecting this set with `1<=k<=K` gives the complete finite set surviving
those local valuations. This does not claim that surviving exponents have
coefficient `s`; other primes and the coefficient size still matter.

| Index | Already certified data | New contradiction |
| --- | --- | --- |
| `n=11,D=77,s=720` | `r3=2,b3=3`, target `v3(s)=2` | Odd exponents have valuation zero; even exponents have valuation at least three. Neither gives two. |
| `n=15,D=1430,s=30240` | `r2=1,b2=v2(s)=5`, `r3=2` | The dyadic valuation forces an odd exponent, while the triadic rank forces an even exponent. |

At both indices the old divisibility-only order is still `L=2<=K=3`.
These new exclusions are exact valuation contradictions, not claims that
the old strict inequality suddenly holds. All twelve nonsolution indices
in the original fifteen-index packet are now excluded by the exact
signature; the known solutions `4,5,7` remain locally admissible.

This refinement requires the **fundamental** positive-unit group data.
Applying it to an arbitrary power of a global unit could falsely reject a
solution. The note includes an explicit control based on the known `n=7`
solution. The earlier one-sided divisibility witness has a different scope.

### A two-order certificate for excessive growth

Let `H(f)=h+(4Df^2)` and `f=product(p^w_p)`. For any selected `p`,

$$
\frac{H(pf)}{H(f)}=p\frac{t_f}{t_{pf}}\in\lbrace1,p\rbrace.
$$

If the ratio is `p`, every positive unit at the target conductor already
belongs to the next conductor, making its coefficient too divisible.
This excludes a Brown solution. In particular, at `n=11` the two class
numbers `H(9)=12` and `H(27)=36` suffice. Finding the eventual plateau is
unnecessary. If every immediate ratio is one, the exact allowed exponents
are `t_f*a` with `gcd(a,f)=1`.

The large mixed-conductor ratio discussed at `n=15` is a deduction from
separate independently certified towers. It is not presented as an
independent enumeration at the mixed conductor.

## 3. Ramified primes at least five and economical certificates

For any prime `p>=5` dividing `D`, the equality

$$
h^+(4Dp^2)=h^+(4D)
$$

forces `r_p=p,b_p=1`. The subsequent tower stays constant and
`t_(p^w)=p^w`. The first ramified binomial power has a unique term of
valuation one; the possible cancellation at `p=3` is absent.

For factorial indices the exact finite test is `p^vp(s)>K`. A uniform
sufficient family is

$$
p\ge5,\qquad n\ge4p,\qquad v_p(n!)\text{ odd},\qquad
h^+(4Dp^2)=h^+(4D).
$$

Odd factorial valuation recognizes `p|D`; the written proof gives
`p^floor(vp(n!)/2)>n>K` for every member. All these exclusions reach
Pell index one. Below the uniform threshold, the actual finite cap can
still give an exclusion, as the examples show.

| `n` | `p` | `D` | Equal initial narrow class numbers | Order | `K` |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 15 | 5 | 1430 | 8 | 5 | 3 |
| 16 | 5 | 1430 | 8 | 5 | 3 |
| 18 | 5 | 12155 | 16 | 5 | 3 |
| 26 | 7 | 104006 | 96 | 7 | 4 |
| 30 | 5 | 1077205 | 16 | 125 | 4 |
| 34 | 5 | 64822395 | 384 | 125 | 4 |
| 35 | 7 | 90751353 | 64 | 49 | 4 |

The eighteen selected comparisons give sixteen successful pairs over
thirteen distinct indices. The two retained negative controls are
`(n,p)=(34,11)` and `(39,13)`, whose initial class numbers instead grow
by factors eleven and thirteen. Ramification alone does not force the
initial equality. At `n=30`, the absolute conductors are **two and ten**.
At `n=18`, the order is **five**, since `v5(18!)=3` and `v5(s)=1`.

The initial ratio is either one or `p`. Consequently either
`p` not dividing `H(p)`, or `H(p)<pG` for a proved lower bound
`G<=H(1)`, forces equality. The explicit narrow genus divisor is
`G=2^(nu-1)` for `D=1 mod 4` and `G=2^nu` otherwise, where `nu` counts
the odd prime factors of `4D`. These tests can use only the conductor-`p`
class number, independently of the uncomputed base class number.

## 4. Counterexamples delimit the conclusions

| Proposed shortcut | Independently certified counterexample |
| --- | --- |
| A three-free mirror class number always gives integer-order depth one | `D=5`, mirror class number two, triadic tower `1,2,6,6,6`; depth two. This is the factorial kernel at `n=6`. |
| The maximal ramified scalar rank transfers unchanged through conductor two | `D=21`, mirror class number one, tower `2,6,6,6,6`; integer-order rank one instead of three. |
| The exception `D=6 mod 9` can be removed even from a depth-at-most-two claim | `D=42`, mirror class number four, tower `4,4,12,36,36`; depth three. |
| A base class group with one class per genus forces the dyadic initial plateau | At `n=18,D=12155`, the base narrow group is `(C2)^4`, but its class number grows from sixteen to thirty-two. At `n=13,D=3003`, the same genus size instead gives sixteen to sixteen. |

The small explicit fundamental units in the mathematical note are used
only to prove counterexamples. Positive sufficient-family membership is
certified by quadratic-form counts without calculating those units.
The correct theorems retain all the qualifications that these examples
show to be necessary.

## 5. Evidence, statuses, and verification scope

| Claims | Status | Evidence |
| --- | --- | --- |
| A6.45 | `published` | Opened Gras paper, exact example and section locators |
| A6.46–47 | `derived` | Conductor transfer and mirror family; independent hostile review passed |
| A6.48–51 | `derived` | Exact signatures, late growth, odd ramification and one-order bounds; review passed |
| A6.52 | `computed` | Two complete-form algorithms on the fixed expanded census |
| A6.53 | `computed` | Exact signatures versus direct exponents on the old fifteen indices and 7,776 synthetic profiles |
| A6.54–56 | `refuted` | Explicit conductor, residue and genus counterexamples |

All prior claim, source, dependency, review and computation rows are
preserved. New rows were added through `brocard_tools.database`, and the
claim index was regenerated. The affected digests and branch translations
follow the repository's size and format checks. The published input and
new deductions have distinct records.

The [computation note](A6-plateau-expansion-computation.md) explains the
exhaustion proofs and canonical serialization. The producer uses leading
coefficients, Tonelli–Shanks, prime-power lifting and CRT. The independent
verifier uses middle coefficients, a polynomial-value factor sieve and
Cipolla roots. They agree on **2,514,254 imaginary forms** and **1,960,861
real states**. Narrow class counting uses different procedures: ordinary
cycle parity versus direct two-step orbits.

The compact manifest retains complete-set hashes, exact counts and real
cycle covers. Verification regenerates every form; a hash alone is not
treated as a proof of a class number. This differs from the original
85-order certificate, which retains every state explicitly.

The [hostile review](A6-plateau-expansion-referee.md) includes complete
optimized verification, six deliberately corrupted expansion records,
reverification of the old certificate, and a separate elementary count
for seven small mirror discriminants. The exact signature replay checks
7,776 profiles and exponents one through sixty by two arithmetic methods.
The known solutions are preserved. No human review is claimed.

The combined retained methods give certificates at twenty-eight indices
within `4..50`. The ramified-prime comparisons are selected examples, so
the union is not a claim of exhaustive application of every available
prime or criterion. Failure of a row's hypothesis or inequality is an
inconclusive outcome for that test.

### Reproduction

From an authenticated checkout:

```sh
git fetch origin main research/a6-pell-class-number-plateaus
git switch --detach 28fba1fcf3b4c1f52604a40dde41644f0eef2dfd
git rev-parse HEAD
git merge-base HEAD origin/main
```

From the repository root, using only standard-library Python:

```sh
python3 -I scripts/arithmetic/verify_pell_plateau_certificate.py --check-corruptions
python3 -I scripts/arithmetic/pell_plateau_expansion.py --output /tmp/A6-plateau-expansion-replay.json
cmp docs/data/A6-plateau-expansion.json /tmp/A6-plateau-expansion-replay.json
python3 -I -O scripts/arithmetic/verify_pell_plateau_expansion.py --check-corruptions > /tmp/A6-plateau-expansion-verification.json
cmp docs/data/A6-plateau-expansion-verification.json /tmp/A6-plateau-expansion-verification.json
python3 -I -O scripts/arithmetic/pell_exact_valuation_signature.py --check-output docs/data/A6-exact-valuation-signatures.json --output /tmp/A6-exact-valuation-signatures.json
cmp docs/data/A6-exact-valuation-signatures.json /tmp/A6-exact-valuation-signatures.json
python3 -m py_compile scripts/arithmetic/pell_plateau_expansion.py scripts/arithmetic/verify_pell_plateau_expansion.py scripts/arithmetic/pell_exact_valuation_signature.py
sha256sum docs/data/A6-plateau-expansion.json docs/data/A6-exact-valuation-signatures.json
```

Expected data hashes:

```text
27f3430741225039eb92d7ee10b63e49060415f0e76eeff4df4030ba3696aa76  A6-plateau-expansion.json
82deb6c1acb10a330a648adc929c4ac541ec1af6a84d04081345dfcd797dc867  A6-exact-valuation-signatures.json
```

The expanded producer replay was byte-identical. One measured run took
26.843 seconds with peak child resident memory 323,384 KiB under Python
3.12.16; these are environment-specific observations. The project declares
Python 3.14 or later for its full development environment, which was not
installed here. No full-project test-suite result is claimed.

The SQL dump remains the source of truth. In a fresh complete checkout:

```sh
python3 scripts/restore_db.py
uv sync
uv run claims show A6.45
uv run claims show A6.47
uv run claims show A6.48
uv run claims show A6.50
uv run claims show A6.52
uv run claims show A6.53
uv run claims index
```

`restore_db.py` is for a fresh checkout and refuses to overwrite an existing
working database. The source SQL and generated index can also be inspected
without the full environment.

### Lean and project rules

The requested ancestor workspace rules remained unavailable; the repository
instructions, research guidance and evidence gates were followed. All
conclusions here are unconditional and use none of the repository's standing
abc or announced hypotheses.

[PellPlateauExpansion.lean](../../lean/PellPlateauExpansion.lean) records a
standalone draft of auxiliary cubic/quintic algebra, finite valuation
contradictions and a finite comparison. It contains no added axiom or proof
placeholder. It is **unbuilt**, because the pinned Lean/Lake executable is
unavailable. It does not formalize the mirror theorem, unit theory or class
groups, and is outside aggregate imports. The intended command is:

```sh
cd lean
lake env lean PellPlateauExpansion.lean
```

No new claim has status `formalized`. The earlier
`PellPlateauRamified.lean` retains its existing draft scope.

## 6. What remains open

The mirror criterion supplies information from a different field, but still
requires proving that its class number is prime to three. No argument here
proves that this occurs for infinitely many factorial kernels, or with a
specified density. Distribution results for general quadratic fields do not
automatically transfer to this dependent sequence.

For `D=6 mod 9`, the local roots of unity block the stated mirror transfer.
The explicit counterexample shows that simply removing the residue condition
is invalid. The direct real towers and dyadic tests remain available, but a
uniform treatment of this exceptional subsequence has not been obtained.

When three divides the mirror class number, the criterion is inconclusive;
the actual real plateau may still be early. Further information about the
mirror three-class group or an independently certified real-order upper bound
could yield sharper tests. The one-order genus inequalities identify a precise
such target, while the genus counterexample rules out using base genus size
alone to force a dyadic plateau.

The exact valuation theorem gives another target: prove that a prescribed
conductor has excessive late growth, or that its prime-specific ranks conflict.
At `n=11` only two class numbers at the target depth suffice. Whether such
certificates can be forced across an infinite factorial family remains open.

Complete form enumeration is independent evidence, but no claim is made that
it is asymptotically cheaper than calculating a Pell unit for large factorial
kernels. Faster certificates would need their own unconditional completeness
proof. The current result supplies rigorous sufficient families, precise
failure modes, and reproducible finite evidence for those directions.
