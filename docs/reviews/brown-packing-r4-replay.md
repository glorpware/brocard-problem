# R4 independent finite replay

**Outcome:** all three replay programs completed successfully. The independent
implementation performed **11,492,328 active exact assertions**. No arithmetic
discrepancy was found in the tested domains. These are finite regression and
stress tests; they do not certify the unbounded arguments, establish novelty,
formalize C9, or extend a Brocard search range.

The checkout baseline was
`1b9187c444631a7887f18b80a284ffe490832830`. The replay used Python 3.12.16
on 2026-12-10, with no third-party dependency. No abc, announcement, GRH,
or prime-distribution assumption enters any check.

## Independence and reproducibility

The verifier
[`brown_packing_independent.py`](../../scripts/analysis/brown_packing_independent.py)
was implemented before either producer replay was read. Its inputs were the
statements in [the Brown manuscript](../../branches/C-brown-index-count-r4.md)
and [the polynomial manuscript](../../branches/C-polynomial-factorial-count-r4.md).
It uses direct integer products, rational numerator/denominator valuations,
and pairwise disagreement counts. In particular, its packing calculation does
not use the squared-norm calculation in the written proof.

After that implementation existed, the two producer programs were inspected
and run with their default arguments. The exact commands were:

```sh
python3 scripts/analysis/brown_packing_independent.py > /tmp/brown_packing_independent.json
python3 scripts/analysis/brown_packing_synthetic_r4.py > /tmp/brown_packing_synthetic.json
python3 scripts/analysis/brown_arithmetic_replay.py > /tmp/brown_arithmetic_replay.json
```

Every command exited with status 0. The independent script uses an explicit
checking function that remains active under `python -O`; the two producer
programs were run normally, without `-O`.

The repository `AGENTS.md` was read. Its referenced
`~/workspace/AGENTS.md` and `~/workspace/rules/mathematics.md` were absent
from this environment. The task's explicit instruction to use no abc
assumption was followed.

## 1. Signed roots and prime-block intersections

Only the supplied Brown examples `(n,m)=(4,5),(5,11),(7,71)` are used.
Their identities `m*m=n!+1` are checked directly. For each example the
anchor ranges through every integer `4 <= N <= n`. The resulting seven
anchor/index contexts give fourteen signed-root contexts. For distinct
known indices `i<j`, every anchor `4<=N<=i` is used: four anchor/pair
contexts and sixteen signed pairs.

The independent synthetic domain is all **14,304** positive pairs

$$
1\le a\le64,\qquad a<b\le256.
$$

Exactly **844** have integral
`R=b(b+1)/(a(a+1))`; each has `R>1`. Every one is tested with all four
choices `u in {a,-a-1}` and `v in {b,-b-1}`. The base is `a(a+1)` for
synthetic pairs and `N!/4` for the supplied Brown pairs.

For each base, trial division constructs exactly one full prime-power
block per prime. The checks establish, within this finite domain:

- each block divides exactly one adjacent factor, and signed conjugation
  complements the assignments;
- the four intersections partition the base into pairwise coprime factors;
- each intersection divides its corresponding gcd and its square divides
  the relevant signed linear expression;
- `Ru-v = v*v-R*u*u` is nonzero for every tested signed pair;
- `gcd(u,v)^2` divides `Ru-v`, with the four absolute values matching
  `F`, `F+R-1`, `J`, and `J+R-1`;
- the agreement-block product divides the nonzero difference `u-v` and
  is at most its absolute value.

| Quantity | Count |
| --- | ---: |
| Synthetic positive candidate pairs | 14,304 |
| Synthetic product equations admitted | 844 |
| Known Brown anchor/pair contexts | 4 |
| Total base/pair contexts | 848 |
| Full prime-power blocks across those contexts | 1,748 |
| Signed pair checks | 3,392 |
| Corresponding intersection-square checks | 3,392 |
| Active arithmetic assertions | 82,475 |

The signed-pair and intersection-square counters refer to the same
3,392 cases; they are not disjoint populations. The accepted ordered
positive triples `(a,b,R)`, encoded as compact JSON by the script, have
SHA-256
`929a5b3429f2201845e7a56a417a8e532ecdb43c93c43bf771852dc9b02e2c4f`.

## 2. Weighted signs by direct collision counting

The independent census enumerates every multiset of `K=0,...,6` rows
in dimensions `d=1,...,4`, with first coordinate fixed to `+1` and
all other coordinates in `{-1,+1}`. Each coordinate weight independently
ranges through `{1,2,5}`. Row permutations are identified, but repeated
rows are retained.

For each weighted multiset, the script directly calculates every weighted
Hamming distance `D_ij`, and independently counts positive and negative
entries in each column. If a column has `a` positive entries, it contributes
`a(K-a)` disagreeing unordered row pairs. It checks

$$
\sum_{i<j}D_{ij}
=\sum_t w_t a_t(K-a_t)
\le\lfloor K^2/4\rfloor(M-w).
$$

For `K>=2`, the tight inner-product ceiling is computed from the minimum
pair distance as `E_max=M-2 min(D_ij)`. If `E_max<w`, the bound is checked
at both `E=E_max` and `E=(E_max+w)/2`. Empty and singleton systems use
the two admissible ceilings `E=-M-1` and `E=w-1/2`.

The usual bound, its direct pair-distance form, and the sharper bound
for odd `K>1` are checked with exact rational comparisons.

| Quantity | Count |
| --- | ---: |
| Weighted multisets in dimension 1 | 21 |
| Weighted multisets in dimension 2 | 252 |
| Weighted multisets in dimension 3 | 5,670 |
| Weighted multisets in dimension 4 | 243,243 |
| Total weighted multisets | 249,186 |
| Multisets containing repeated rows | 228,705 |
| Multisets admitting `E<w` | 2,616 |
| Included empty / singleton multisets | 120 / 777 |
| Admissible ceiling evaluations, two per admitted multiset | 5,232 |
| Ceiling evaluations with `E<0` | 2,308 |
| Odd-size sharper-bound evaluations | 576 |
| Nontrivial equality evaluations | 405 |
| Active packing assertions | 1,016,454 |

All 249,186 multisets undergo the collision identity and balanced-capacity
checks. The 246,570 that fail the strict ceiling hypothesis do not undergo
the theorem's division by `w-E`. The negative-ceiling, odd-size, and equality
counters overlap; they cannot be added to obtain a population size.

## 3. Closest-root valuation stress tests

For every listed polynomial, the coefficients used by Horner evaluation
are supplied independently of its rational roots and multiplicities.
Those two representations are checked against one another at every integer
`x` in the symmetric interval **[-64,64]**. Points with `P(x)=0` are
excluded from finite valuation calculations.

The remaining parameters are

$$
p\in\lbrace2,3,5,7\rbrace,\quad
s\in\lbrace-12,-1,1,2,6,30\rbrace,\quad 1\le N\le24.
$$

The local premise tested is

$$
v_p(P(x))\ge v_p(s)+v_p(N!),\qquad P(x)\ne0.
$$

It includes every exact equation `P(x)=s*n!` with `n>=N` in these
integer domains, but does not require such an equation. Thus the test
exercises the local lemma without relying on the scarcity of actual
factorial solutions. `v_p(N!)` is evaluated by trial division of the
integer factorial, and `v_p(x-alpha)` by direct numerator/denominator
division in `Fraction`. There is no floating-point valuation arithmetic.

The six multi-root cases, followed by three separately marked singleton
boundary cases, are:

| Polynomial | `C_p` for `s=1`, ordered `p=2,3,5,7` | Same-color pair-bound evaluations |
| --- | --- | ---: |
| `x(x+1)` | `(0,0,0,0)` | 914,732 |
| `x^2(x+1)` | `(0,0,0,0)` | 1,014,228 |
| `x(x-2)` | `(2,0,0,0)` | 891,164 |
| `(2x-1)^2(3x+1)` | `(2,1,3,0)` | 1,064,525 |
| `x(x-6)` | `(2,2,0,0)` | 888,668 |
| `(x-1)^2(x+4)^3` | `(0,0,5,0)` | 1,230,054 |
| `x^2` — singleton boundary | `(0,0,0,0)` | 1,235,666 |
| `(x-2)^3` — singleton boundary | `(0,0,0,0)` | 1,308,260 |
| `3(2x-1)^4` — singleton boundary | `(4,1,0,0)` | 1,522,528 |

The rational nonmonic example has roots `1/2,-1/3`: it exercises
denominator valuations at 2 and 3 and a root collision at 5. The
integer-root examples also exercise collisions at 2, 3, and 5.
For each maximizing root, the script checks the other-root separation
inequality and the polynomial valuation bound. Assignments then use both
the original fixed root ordering and its reversal, so both tie resolutions
are tested for the two-root examples.

Every actual difference valuation is computed directly from the nonzero
integer `x-y`. For every eligible same-color pair the exact comparison is

$$
m_\alpha v_p(x-y)\ge v_p(N!)-C_p.
$$

This form retains negative right-hand sides without rounding, truncation,
or a sign-dependent change of inequality.

| Quantity | Count |
| --- | ---: |
| Polynomial evaluation/factorization comparisons | 1,161 |
| Integer root points excluded, before looping over primes | 12 |
| Direct polynomial valuation identities | 4,596 |
| Direct integer-difference valuations | 291,092 |
| Parameter contexts `(P,p,s,N)` | 5,184 |
| Eligible integer/parameter contexts, before the two tie orderings | 152,872 |
| Single-integer lower-bound evaluations across both orderings | 305,744 |
| Pair-bound evaluations for the six multi-root cases | 6,003,371 |
| Pair-bound evaluations for the three singleton boundary cases | 4,066,454 |
| Total same-color pair-bound evaluations | 10,069,825 |
| Tied closest-root points `(P,p,x)` | 1,499 |
| Pair-bound evaluations involving at least one tied point | 4,225,071 |
| Parameter contexts with negative threshold | 300 |
| Pair-bound evaluations with negative threshold | 1,125,529 |
| Pair-bound equalities | 5,975,716 |
| Active polynomial assertions | 10,393,399 |

Repeated parameter contexts and the two tie orderings can test the same
integer pair more than once. These are counts of evaluations, not counts
of distinct solutions or distinct pairs. The tie, negative-threshold,
and equality counters overlap.

For example, `P=x(x-2), p=2, s=-1, N=1` gives `C_p=2`. The integers
`x=-64,y=-63` can receive root 0 under the forward ordering and have
`v_2(x-y)=0 >= -2`. For a tie with zero threshold, `P=x(x+1), p=3,
s=-1, N=1`, the pair `x=-63,y=-62` receives root 0 under the forward
ordering and has difference valuation 0.

The pure powers are **outside the stated at-least-two-roots hypothesis
of C9.4**. Their local singleton analogue is tested with empty separation
maximum set to 0. The script also checks that `1/m_max-1/d=0` and, at
primes not dividing the scalar in a primitive pure-power representation,
that the polynomial valuation is a multiple of the degree. None of these
checks applies a positive packing surplus to a pure power.

## 4. Producer replay comparison

[`brown_packing_synthetic_r4.py`](../../scripts/analysis/brown_packing_synthetic_r4.py)
reported zero failures. Its default run examined 120 weight profiles
from `{1,2,3}`, 21,090 nonempty row subsets, and 2,514 admitted systems,
including 777 singletons. It also checked eleven equality constructions
for `K=2,...,12` containing 1,910 balanced residual columns; three
empty/singleton controls; three rejected invalid hypotheses; and one
even-parity control. Its integer-cover checks covered dyadic exponents
6 through 60, 440 endpoint cases, and 39,330 blocks, including 110 empty
cases and 116 singleton final blocks. The parameter sweep checked all
999,937 integers from 64 through 1,000,000.

[`brown_arithmetic_replay.py`](../../scripts/analysis/brown_arithmetic_replay.py)
reported all assertions passed. Its root box `-200<=u,v<=200` gave
4,215 product-equation cases; zero products were tested at ratios -3
through 3. It reproduced seven same-index complement cases and sixteen
known Brown signed-pair/anchor cases. It correctly retained four equal
encoded-row cases for indices 5 and 7 at anchors 4 and 5, including both
simultaneously positive and simultaneously negative representatives.
Distinct integer roots therefore do not imply distinct sign rows.

The independent and producer sign counts are expected to differ: the
producer uses subsets with weights `{1,2,3}`, while the independent test
uses multisets through `K=6` with weights `{1,2,5}` and two ceilings per
admitted system. Their arithmetic synthetic domains also differ. No
incompatible conclusion was found. The sixteen known Brown signed-pair
cases and seven complementary anchor/index cases agree in scope.

## 5. Hash manifest

The following hashes identify the exact source bytes and complete JSON
stdout from this replay. JSON output hashes include the final newline.

| File | SHA-256 |
| --- | --- |
| `scripts/analysis/brown_packing_independent.py` | `5408519cc2d7b341e9cbf4cc6a3060815b94c849df45ae1a9deab58988fb2649` |
| `scripts/analysis/brown_packing_synthetic_r4.py` | `2a93f532c723495410eb1914c981f403fc0b3edd55ec2e3f6f372ea02f0d6439` |
| `scripts/analysis/brown_arithmetic_replay.py` | `ee5dfb36420d094c81c6794ad1fc2a1328d4dd5beabe736deebee8f3c8439e81` |
| `branches/C-brown-index-count-r4.md` | `01176923c0e9219ea60b3d1d58bc3beee281e7101f4ef83045c78cdb49e8a83e` |
| `branches/C-polynomial-factorial-count-r4.md` | `17762bf05bf17d3595debb4955a9c35ad6612acf7d2a52713541ca1e0cd5ff87` |
| Independent JSON stdout | `c8e4f9cfd003e6f0321b9d341ebf1a9df9b18474d4f42a1e21b30fc223504793` |
| Producer synthetic JSON stdout | `6f98552be31b4b6fb5483df276e316e65414b71c839a47efc90bdfba6b233537` |
| Producer arithmetic JSON stdout | `c5d6678e0f7f94203fc6a0e7eb7254208ff85c7732aac32946d70e9ea1126164` |

## Remaining verification boundary

The replay detects finite arithmetic inconsistencies in the specified
domains. It cannot replace the proof's universal quantifiers, establish
the closest-root argument for irrational roots in algebraic extensions,
verify finite support of all bad-prime constants, or validate the real
height and asymptotic covering arguments for all inputs. The producer's
integer-cover and parameter tests likewise remain finite checks. No Lean
build, axiom audit, external theorem verification, or new factorial search
is claimed by this report.
