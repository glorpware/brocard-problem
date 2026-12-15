# H3 — Multistep certificates for even consecutive products

**Continuation:** [H3 centered-gap extension](H-centered-gap-extension.md) supersedes the frontier below, with six additional exclusions and new structural proofs. This page records the earlier session.

This research follows parking-lot leads K82 and K85 on branch
`research/H3-multistep-even-products`, based on commit
`560e24a4f789da5a76ce2b73696b039e8d1effcf`. It studies

$$
F_k(a)=a(a+1)\cdots(a+k-1)+1=y^2,
\qquad a\in\mathbb Z_{>0},\quad y\in\mathbb Z,
$$

for a fixed even length. Every argument on this page is unconditional. No
abc hypothesis, announced theorem, prime-distribution estimate, or probabilistic
independence assumption is used.

**For lengths 22, 26, 30, 36, 40, 44 and 48 there is no positive start.**
The proof reduces the infinite set of starts to two finite intervals.
Two independent implementations exclude every position in each interval.
Together with the [earlier H3 results](H-even-products.md), this covers
all even lengths through 32 and every multiple of four through 48. Length
four gives a square for every start and length six gives one at start two.
Lengths 34, 38, 42 and 46 remain outside this classification.

## Scope, prior work, and evidence

The [branch audit](../docs/research/H3-branch-audit.json) inspected all 20
initial remote branches and the unique changes of every diverged head. It
found no concurrent H3 extension in those changes. A second comparison
across 26 heads before publication found no conflicting H3 topic. The
branch was published at the unchanged base commit before research edits. Empty reservations and unpushed work cannot
reveal their future scope.

The classifications at lengths 22 and 26 are already in H. Wada (2003),
*On the Diophantine equation x(x+1)...(x+n)+1=y² (17≤n=odd≤27)*,
[doi:10.3792/pjaa.79.99](https://doi.org/10.3792/pjaa.79.99), pp. 99–100.
His parameter is `n=k-1`. Wada treats every even length from 18 through 28,
and explicitly records that the computation for `n=29`, hence length 30,
was not completed. He already uses several square-root steps. The present
work provides exact, reproducible modular certificates and does not claim
priority for the method or the classifications. A statement that one paper
stopped at a case is not a literature-wide novelty claim.

Tengely–Ulas, [arXiv:1809.04304](https://arxiv.org/abs/1809.04304), §4,
printed pp. 6–7, gives a related multistep Runge reduction for different
polynomial equations. Its classifications do not imply ours. The proofs
below are self-contained. See the
[primary-source audit](../docs/research/H3-prior-classifications.md) and
[method note](../docs/research/H3-multistep-literature.md).

| Claim | Evidence level | Scope |
| --- | --- | --- |
| H3.22 | derived after independent hostile AI review | Reduction of every positive start to two finite domains |
| H3.23 | derived after independent hostile AI review | Soundness of the modular projection on the square-root gap |
| H3.24 | computed | Complete exclusions for lengths 22, 26, 30 |
| H3.25 | computed | Exact finite interval coverage, polynomial identities, and control results |
| H3.26 | derived after independent hostile AI review | Quadratic cutoff from a two-degree drop in the residual |
| H3.27 | computed | Complete exclusions for lengths 36, 40, 44, 48 |

The [review](../docs/research/H3-multistep-review.md) is by a separate AI
agent that did not write either computation or the main theory note. A
[second review](../docs/research/H3-quadratic-review.md) covers the quadratic
cutoff and compiled traversal. There has been no human review. The standalone
Lean source is an unbuilt draft. No result from this run is formalized.

## The reduction and its applications

### H3.22 A finite reduction with several square-root gaps

Plain statement: let `D` be a positive integer and `F,Z,B` integer
polynomials satisfying

$$
D^2F=Z^2-B,\qquad
Z(X)=\sum_{i=0}^{m}z_iX^i,\qquad
B(X)=\sum_{i=0}^{m-1}b_iX^i,
$$

where `m≥1`, every `z_i>0`, every `b_i≥0`, and `B` is not zero. Put

$$
C=\max_{0\le i<m}\left\lceil\frac{b_i}{2z_{i+1}}\right\rceil.
$$

For any integer `1≤J<2z_0`, let `A=ceil(C/J)`. Every solution
`F(a)=y²`, with `a≥1`, either has `1≤a<A`, or has an integer

$$
1\le j<J,\qquad
j=Z(a)-D|y|,\qquad
j\equiv Z(a)\pmod D,\qquad
2jZ(a)-j^2-B(a)=0.
$$

Proof idea: `B(a)>0` gives `0≤D|y|<Z(a)`. For `a≥A`, coefficient
pairing gives the strict inequality

$$
\begin{aligned}
2JZ(a)-J^2-B(a)
 &=J(2z_0-J)
   +\sum_{i=0}^{m-1}a^i(2Ja z_{i+1}-b_i)>0.
\end{aligned}
$$

The constant term is strictly positive, including when `aJ=C`. If
`Z(a)<J`, the gap bound is immediate. Otherwise both `Z(a)-J` and
`D|y|` are nonnegative, and comparison of their squares gives
`D|y|>Z(a)-J`. Thus the gap is strictly below `J`. The prefix ends before `A` and the tail begins at `A`.
The gap interval ends before `J`.

The code chooses `J=min(isqrt(C)+1,2z_0-1)`. When the second bound does
not bind, both finite domains have size about `sqrt(C)`. This is a cost
balance for exhaustive computation, not a probability estimate.

Lean: [MultistepEvenProducts.lean](../lean/MultistepEvenProducts.lean)
contains draft source for the scalar gap implication. It has not been built
or audited with the pinned Lean 4.24.0/Mathlib. It does not encode the
polynomial coefficient argument or the complete finite computations.

### H3.23 Modular projection on the gap

Plain statement: for any modulus `p≥2`, define

$$
S_p=\lbrace Z(u)-Dv\bmod p:0\le u,v<p,\ v^2\equiv F(u)\pmod p\rbrace.
$$

Every solution gap in H3.22 satisfies `j mod p ∈ S_p`. Consequently,
if a finite collection of such modular tests excludes every integer
`1≤j<J`, then no solution has `a≥A`.

Proof idea: reduce the actual pair `(a,|y|)` modulo `p`. It is one of
the pairs used to define `S_p`, and its projected value is the actual gap.
It is safe to let different moduli admit incompatible pairs: this can
retain false candidates but cannot remove a genuine solution. Both signs
of a modular square root must be included. No division by `D` is used;
moduli dividing the denominator are allowed.

Our computations use primes for efficient and independently checkable
quadratic-root construction. Mathematical soundness of the projection does
not require primality. The programs refuse to declare a completed
classification if any gap survives. They do not assume that enough primes
must always eliminate every gap.

Lean: no built formalization of this modular projection is claimed.

### H3.24 Complete fixed-length exclusions

Plain statement: for `k∈{22,26,30}`, every positive integer `a` and integer
`y` satisfy `F_k(a)≠y²`.

Proof idea: construct `Z` by clearing the denominator of the polynomial
part of the square root, verify the complete coefficient identity, apply
H3.22 and H3.23, and exhaust both finite domains. For the completed target
lengths both programs leave empty prefix and gap survivor lists. The
algebraic reduction covers every start beyond the finite prefix.

| Length | Denominator `D` | Coefficient bound `C` | Prefix stop `A` | Gap stop `J` |
| ---: | ---: | ---: | ---: | ---: |
| 22 | 524,288 | 452,420,485,347,132 | 21,270,178 | 21,270,179 |
| 26 | 8,388,608 | 3,897,700,942,901,197,332 | 1,974,259,594 | 1,974,259,594 |
| 30 | 67,108,864 | 23,060,745,354,661,304,625,879 | 151,857,648,325 | 151,857,648,325 |

Each interval is half-open: starts are `1≤a<A`, gaps are `1≤j<J`.
For length 22, these are 21,270,177 starts and 21,270,178 gaps. The earlier
residue refinement left 12,460,754,188 candidate starts.
For length 26, each interval contains 1,974,259,593 integers. The
length-30 domains each contain 151,857,648,324 integers.

The two finite checks and the tail implication give a complete
computer-assisted exclusion. The evidence level is `computed`.

### H3.25 Exact finite checks and independent reproduction

Plain statement: the committed certificate and verification files record
the complete domains, all polynomial coefficients, sieve primes, survivors,
and solutions. Both independent programs agree on every completed row.
The control lengths recover exactly `(a,|y|)=(2,71)` at length six and no
positive starts at lengths eight and ten.

Proof idea: a square must survive every modular test. Every position of
each specified interval is represented in an exact packed mask; it is
removed only by a modular obstruction. Any prefix survivor receives an
exact integer square-root test. The gap list must be empty before the
program certifies the infinite tail.

| Component | Primary program | Independent verifier |
| --- | --- | --- |
| Product polynomial | Existing sequential square-root certificate generator | Balanced polynomial multiplication, full identity checked coefficient by coefficient |
| Modular value of `F` | Direct consecutive product | Horner evaluation of independently reconstructed polynomial |
| Modular roots | Complete table of squared residues | Euler criterion and Tonelli–Shanks, with root verification |
| Periodic masks | Repeated packed byte strings, byte-phase shifts | Geometric-series integer masks, bit-phase shifts |
| Traversal | Increasing primes, aligned at zero with zero excluded. C++ blocks of 32,768 bits for H3.25 and Python blocks of 1,048,576 bits for H3.27 | Decreasing primes, blocks of 1,048,573 bits beginning at one |
| Exact prefix square test | `math.isqrt` of a fresh product | Binary integer square root of a balanced product |

The implementations import no code from one another. They share the
mathematical reduction, JSON input, Python integer operations, and the same
specified prime lists. This is independent implementation, not independent
hardware or a proof-assistant kernel. The verifier checks the polynomial
identity, positivity, degree, coefficient bound, strict gap bound, both
interval endpoints, primality, and recomputed survivor and solution lists.
It never trusts an asserted empty list.

The tests include the infinite length-four square family, the length-six
positive solution on both sides of a changed split, exhaustive small modular
projections, direct pointwise mask comparisons, non-power-of-two block sizes,
and deliberately corrupted coefficients, bounds, prime lists, endpoints,
and solution lists. A weak sieve that leaves a gap is rejected explicitly.

### H3.26 A quadratic cutoff for an even centered polynomial

Plain statement: under H3.22's sign conditions, suppose additionally
$m\ge2$ and $\deg B\le m-2$. Define

$$
C_2=\max_{0\le i\le m-2}\left\lceil\frac{b_i}{2z_{i+2}}\right\rceil,
\qquad
A=\left\lfloor\sqrt{\left\lfloor(C_2-1)/J\right\rfloor}\right\rfloor+1.
$$

For $1\le J<2z_0$, every square at $a\ge A$ has $1\le j<J$.
The least cutoff satisfying the coefficient criterion obeys $J(A-1)^2<C_2\le JA^2$.

Proof idea: the missing degree allows each coefficient of $B$ to be paired
with a term of $Z$ two degrees higher. For $a\ge A$,

$$
2JZ(a)-J^2-B(a)=J(2z_0-J)+2Jz_1a+
\sum_{i=0}^{m-2}a^i(2Ja^2z_{i+2}-b_i)>0.
$$

The sum is nonnegative and the constant is positive. The square comparison
in H3.22 and projection in H3.23 now apply without changing either endpoint.
When the cap $2z_0-1$ permits, taking $J=\lfloor\sqrt[3]{C_2}\rfloor+1$
makes both finite lengths of order $C_2^{1/3}$. All roots and ceilings
are computed with integers.

**Why the degree drops.** Put $k=2m$ and translate to $t=a+(k-1)/2$.
Pairing the outside factors gives

$$
F_k=\prod_{i=1}^{m}\big(t^2-(i-1/2)^2\big)+1.
$$

The monic degree $m$ rational polynomial $Q$ with $\deg(F_k-Q^2)<m$
exists by matching leading coefficients successively, dividing by two
at each step. It is unique since the difference of two candidate squares
factors as the difference times their sum, whose degree is $m$. A nonzero
difference would give degree at least $m$. For $4\mid k$, $m$ is even,
so $Q(-t)$ is another monic candidate and equals $Q(t)$. The residual
is even in $t$, hence has degree at most $m-2$. Translation back to $a$
and clearing denominators preserve that bound. This argument guarantees
the degree drop alone. The required coefficient signs in $a$ are checked
for each length separately.

Lean: this step has a written proof and independent AI review. The scalar
draft covers the subsequent square comparison only.

### H3.27 Four further exclusions

Plain statement: for $k\in\lbrace36,40,44,48\rbrace$ and every positive integer
$a$, $F_k(a)$ is never an integer square.

Proof idea: H3.26 supplies the following exact stops. Both programs check
the identity and signs and obtain empty lists for every start and gap
interval. As in H3.24, excluding all the gaps covers the infinite tail.

| Length | $D$ | $C_2$ | Start stop $A$ | Gap stop $J$ |
| ---: | ---: | ---: | ---: | ---: |
| 36 | 128 | 25163208409105605111872 | 29,303,669 | 29,303,670 |
| 40 | 1 | 303271298937467120000000 | 67,185,740 | 67,185,740 |
| 44 | 256 | 145321956529175197797497227831 | 5,257,473,336 | 5,257,473,336 |
| 48 | 1 | 1267560889627804724508009431040 | 10,822,384,101 | 10,822,384,101 |

The four rows account for 32,352,693,685 positions across the two domains.
Together with the three target rows of H3.24 there are 340,059,049,874
positions per implementation, excluding controls. A gap may represent
many potential starts. This total counts sieve positions, not factorials.

## Reproduction

The [first certificates](../docs/data/h3-multistep-certificates.json)
and [verification](../docs/data/h3-multistep-verification.json) contain
the controls and H3.24. The [quadratic certificates](../docs/data/h3-multistep-quadratic-certificates.json)
and [verification](../docs/data/h3-multistep-quadratic-verification.json)
cover H3.27. Each report hashes its complete input and the independent
residue tables. Both domains use 2 and the first 96 primes above $2k$.

The first Python-only length-30 traversal was interrupted. The final primary
run repeated both full intervals with the C++17 byte-mask evaluator.
The independent Python verifier uses absolute offsets. The large linear
domains were split into eight adjacent intervals at block boundaries for
parallel checking. The [parallel invocation](../docs/research/H3-multistep-replay.md) records the split.
The sequential command below checks the same intervals and uses the same report format.

From the repository root, with Python 3.14.6 and the pinned development tools:

```sh
uv sync --frozen
g++ -O3 -std=c++17 scripts/variants/multistep_masks.cpp -o /tmp/h3-masks
uv run python scripts/variants/multistep_even_products.py \
  --accelerator /tmp/h3-masks --lengths 6 8 10 22 26 30 \
  --output /tmp/h3-multistep-certificates.json
uv run python scripts/variants/verify_multistep_even_products.py \
  /tmp/h3-multistep-certificates.json --block-size 1048573 \
  --output /tmp/h3-multistep-verification.json
cmp /tmp/h3-multistep-certificates.json docs/data/h3-multistep-certificates.json
cmp /tmp/h3-multistep-verification.json docs/data/h3-multistep-verification.json
uv run python scripts/variants/multistep_even_products.py \
  --degree-gap 2 --lengths 36 40 44 48 \
  --output /tmp/h3-multistep-quadratic-certificates.json
uv run python scripts/variants/verify_multistep_even_products.py \
  /tmp/h3-multistep-quadratic-certificates.json --block-size 1048573 \
  --output /tmp/h3-multistep-quadratic-verification.json
cmp /tmp/h3-multistep-quadratic-certificates.json docs/data/h3-multistep-quadratic-certificates.json
cmp /tmp/h3-multistep-quadratic-verification.json docs/data/h3-multistep-quadratic-verification.json
uv run pytest -q
uv run pytest -q -m integration tests/test_multistep_even_products.py
uv run ruff check
uv run mypy
python3 -I scripts/check.py
```

Use fresh output paths for both scripts. The length-30
run is substantial; verification covers every integer in both domains,
and its runtime depends on the machine. No downloaded tables, third-party
mathematical package, floating-point arithmetic, or network access is
required for these computations.

## Limitations and next research questions

Fixed-length classifications do not resolve Brocard's problem: its factorial
case has `a=1` and an unbounded length `k=n`. They also do not prove a
uniform exclusion for all even lengths. Signs of the certificate coefficients
are checked separately at each length; no universal sign or denominator
formula is assumed.

The [theory note](../docs/research/H3-multistep-theory.md) also gives exact
criteria for a unique real root of a surviving gap polynomial, a half-unit
bracket containing at most one integer start, and an inverse congruence
table for suitable powers-of-two denominators. These are possible ways to
handle larger lengths if their gap sieve is not empty. They are not used
to infer the target classifications from unexamined ranges. The numerical
design table in that note is separate from the complete-domain certificate.

A useful next formalization target is the coefficient domination argument
followed by a kernel-checked coverage certificate. The draft Lean source
only begins the algebraic part; compiling it alone would not formalize the
full classifications.
