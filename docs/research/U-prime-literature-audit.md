# External-prime valuation framework: scope and source audit

Research date: 2026-12-10. Base: `560e24a4f789da5a76ce2b73696b039e8d1effcf`.
Research branch: `research/prime-support-frameworks-2026-12-10`.

This note records the branch-overlap audit and the literature inspected
for the external-prime reflection framework. Its novelty statement is restricted
to the repository material inspected. It is not a priority claim in the
mathematical literature. The elementary deductions in this note use neither
ordinary abc nor the project's announced hypotheses. A separate asymptotic in
the theory note explicitly assumes scarcity of Wilson primes.

## 1. What was inspected

The audit read `AGENTS.md`, `ai/DIGEST.md`, relevant claim digests, the arithmetic,
modular, generalized-shift, Wilson-block, quadratic-probe, factorial-order and
cross-field branch notes, the conditional synthesis and the proof tree. It also
searched every pre-existing remote branch head for Wilson quotient, Wilson
prime, and singular-Wilson terminology in `branches/`, `scripts/`, `lean/` and
`ai/`.

The GitHub branch listing obtained at the beginning of the session agreed with
the corresponding heads in the pre-existing local clone used as the object
source. The new isolated clone was based on the verified `main` commit; the
research branch was published at that commit before research edits. The
following is the pre-existing branch snapshot, with abbreviated commit hashes:

| Branch | Head |
|---|---|
| `main` | `560e24a4f789` |
| `paper-digests` | `ec78b7bd0382` |
| `research/A6-pell-index-restriction` | `6096bee1ba33` |
| `research/A8-cubic-factor-capacity` | `a69d115c15b7` |
| `research/A9-square-cofactor-packing` | `9d85f27ad83d` |
| `research/B8-weighted-kernel-support` | `25026c71c70c` |
| `research/C5-short-interval-counts` | `1a332cdfe342` |
| `research/D3-pade-local-nonvanishing` | `560e24a4f789` |
| `research/E1-explicit-abc-classification` | `073d6d49c3f5` |
| `research/E6-factorial-elliptic-denominators` | `c290297912ff` |
| `research/H3-multistep-even-products` | `560e24a4f789` |
| `research/I3-correlated-wilson-windows` | `0beec2ff74de` |
| `research/I4-random-coprime-split-law` | `9237eeea64f8` |
| `research/J7-generalized-integer-shifts` | `23209bf646c2` |
| `research/N4-factorial-gcd-spectrum` | `e82a1579582a` |
| `research/P4-certified-factorial-sieve` | `cbd5af9c272d` |
| `research/R1-polynomial-local-blindness` | `b44393982528` |
| `research/R3-factorial-root-transport` | `f51d3748afbb` |
| `research/T-cross-field-connections` | `7161d82f81a2` |
| `research/abc-radical-gap-profile` | `ce338050d1cd` |
| `research/branch-review-2026-12-10` | `560e24a4f789` |
| `research/smooth-neighbour-height-bound` | `560e24a4f789` |
| `research/structural-obstruction-2026-12-10` | `560e24a4f789` |
| `research/unclaimed-direction-2026-12-10` | `560e24a4f789` |

Several reserved branches had no committed changes from `main` at that point.
Their future work could not be inferred from their names. A later GitHub
refresh during the session found the following changes relevant to scope:

| Branch | Refreshed head | Material inspected |
|---|---|---|
| `research/local-square-capacity` | [490c4b92c9de](https://github.com/glorpware/brocard-problem/blob/490c4b92c9de39157f600f1062fa47203e4d7818/branches/B-local-power-audit.md) | The full local-power note, especially B1.2 and B3.16–B3.20; genuine overlap, detailed below |
| `research/smooth-neighbour-height-bound` | [4baa5e082812](https://github.com/glorpware/brocard-problem/commit/4baa5e082812ea8d2f026edf05085d35b6910b19) | Commit summary and file list: T4, simultaneous depth bounds for five-prime smooth neighbours |
| `research/structural-obstruction-2026-12-10` | [ee5f41b5b856](https://github.com/glorpware/brocard-problem/commit/ee5f41b5b85694b08dd5e80a36ed4b1b1713ff9c) | Commit summary and file list: A10.40–A10.49, a lower-square window under Dirichlet GRH |

This audit does not cover uncommitted work or changes published after the
refresh.

The workspace files referenced by `AGENTS.md`,
`~/workspace/AGENTS.md` and `~/workspace/rules/mathematics.md`, were absent in
this environment. The repository instructions, claim-status rules and the
existing research conventions were inspected and used.

## 2. Existing ideas that must not be presented as new

| Existing material | Existing mathematical content | Distinction from this session |
|---|---|---|
| A1–A4, especially A4.2 | Coprime consecutive factors, complete prime-power assignments, and an exact mixed-modulus system using discrete logarithms and Boolean variables | Recasting prime allocation as a linear congruence system would duplicate an existing framework. It was considered and rejected as the main novelty claim. |
| B5–B6 and G6 | Quadratic-character matrices, a proposed Rédei connection, higher-order characters and false survivors for bounded character order | The new calculations concern valuations of `n!+1` at primes greater than `n`, rather than the allocation of primes dividing `n!`. |
| B3 and B3.4 | Wilson complementary-tail reduction modulo a prime; the observation that `n=p-1` requires a Wilson prime | The predecessor observation is prior work. The additional content is an all-precision tail identity, the complete local-square criterion, and a quantified description of when extra precision can matter. |
| B7.3 | A particular nonzero square root modulo a prime lifts to every prime power | The general nonsingular-versus-singular distinction is standard Hensel theory. This session applies it systematically to all Wilson offsets. |
| Refreshed B1.2, B3.17 and B3.20 | Local blindness for every modulus supported at primes at most the index, the complete first-rejecting-depth criterion, and the exact cubic examples at 47 and 563 | These are shared background and arithmetic controls. Neither these statements nor the two cubic certificates are counted as distinct contributions here. |
| Refreshed B3.16, B3.18 and B3.19 | The universal first-interval claim fails at 12, 15 and 23; a complete profile for the interval $(n,2n]$ through 1000; the distinction between smallest rejecting prime base and smallest numerical modulus | The fixed-offset window and first-prime-base profile here are a different finite experiment with partial overlap. The distinction between the two orderings is already explicit in the other branch. |
| I3, `research/I3-correlated-wilson-windows` | Rational squareclasses of complementary factorial constants, prime densities of joint Legendre-symbol patterns, and finite rank certificates | Those objects retain the first residue digit. The selected framework retains the valuation and the first nonzero unit digit, including the zero-symbol cases omitted by a nonresidue-only test. |
| A10.6 and the exceptional-prime lifting notes | Wilson reductions and singular local lifts for primes `p <= n` attached to squares close to the hypothetical root | Here the probe primes satisfy `p > n` and can divide `n!+1` itself. The relevant polynomial and divisibility mechanism differ. |
| J4.8 and `scripts/generalized/wilson_residues.py` | An accumulating-remainder-tree scan of Wilson quotients with residues zero or one through `10^6` | Wilson quotient computation and remainder trees are existing tools. A scan that merely regenerates these residues would not be a new framework. |
| R3 and the factorial-order notes | CRT root transport, prime-prefix lattices, Pell-unit and quadratic-order interpretations | These retain divisibility at primes of `n!` together with a height or unit condition. The selected framework instead resolves the local squareclass at external primes. |
| E1.24 | Under abc, primes occurring exactly once in `n!+1` carry almost all logarithmic mass | The valuation framework gives exact finite certificates and unconditional local identities. It does not prove that a suitable external prime exists at every sufficiently large index. |

The research focus after this comparison is **relations between indices at
the same prime**. Specifically, the inspected material did not develop the
signed central product transfer, the resultant obstruction for simultaneous
factorial and harmonic collisions, or the midpoint quotient calculation as a
Brocard sign filter. The fixed-offset and growing-window bounds on the value
of added precision complement these arguments. That is a narrower distinction
than treating the local-square criterion itself as new. No guarantee of
priority outside the inspected material is implied.

## 3. Sources inspected

The following sources were opened during this audit. Repository digests were
used to locate statements, then the relevant primary source was inspected where
the statement is used here.

### Wilson quotients and computation

1. Richard Crandall, Karl Dilcher and Carl Pomerance, *A search for Wieferich and
   Wilson primes*, Mathematics of Computation **66** (1997), 433–449.
   [Author-hosted paper](https://math.dartmouth.edu/~carlp/PDF/paper111.pdf).
   The introduction defines the Wilson quotient. Section 2 treats factorial
   evaluation modulo prime squares and reduced-factorial identities. This is
   repository source L042. It supplies historical and computational context,
   not a new exclusion theorem for Brocard indices.

2. Edgar Costa, Robert Gerbicz and David Harvey, *A search for Wilson primes*,
   Mathematics of Computation **83** (2014), 3071–3091; arXiv:1209.3436v3.
   [Primary preprint](https://arxiv.org/pdf/1209.3436).
   Pages 1–2 state their exhaustive search below `2*10^13`, with Wilson primes
   5, 13 and 563, and Theorem 1 gives the average-polynomial-time computation.
   Section 3 describes the connection with the p-adic gamma function, Gauss
   sums and the Gross–Koblitz formula. This is repository source L087. The
   large published search was not rerun in this session.

### Harmonic expansions of the complementary tail

3. John Blythe Dobson, *A characterization of Wilson–Lerch primes*, Integers
   **16** (2016), A51.
   [Journal paper](https://math.colgate.edu/~integers/q51/q51.pdf).
   Equation (16), page 5, records the congruence

   $$
   \binom{p-1}{k}\equiv(-1)^k
   \left(1-pH_k+\frac{p^2}{2}(H_k^2-H_{k,2})\right)\pmod{p^3},
   $$

   for `k < p`, with `H_k=sum(1/j)` and `H_{k,2}=sum(1/j^2)`.
   Equation (18) gives its reduction modulo `p^2`. The paper credits Lehmer
   and traces the expansion's antecedents to Glaisher. The denominators are
   invertible modulo `p`. Since
   `prod_{j=1}^k(p-j)=k! binom(p-1,k)`, these are precisely the usual first
   complementary-tail terms. The higher-digit formula in this session must
   not be described as a new harmonic-congruence discovery.

### Lifting and squareclasses

4. Keith Conrad, *Hensel's lemma*.
   [Author's notes](https://kconrad.math.uconn.edu/blurbs/gradnumthy/hensel.pdf).
   Theorem 2.1 gives simple-root lifting; Example 2.9 proves that for odd `p`
   a `p`-adic unit is a square exactly when its residue is a square modulo `p`.
   Combining this with parity of the valuation gives the full nonzero local
   square criterion. This is repository source L135. In particular, once a
   nonzero square residue occurs modulo an odd prime, no power of that same
   prime can reject it. Higher precision can add information only when the
   initial residue is zero.

### Sparsity of singular factorial residues

5. Moubariz Z. Garaev, Florian Luca and Igor E. Shparlinski, *Character sums and
   congruences with n!*, Transactions of the American Mathematical Society
   **356** (2004), 5089–5102; arXiv:math/0403422.
   [Primary preprint](https://arxiv.org/pdf/math/0403422).
   Theorem 12 and its proof, preprint page 16, bound the number of occurrences
   of any specified nonzero factorial residue in an interval of length `L`
   below `p` by `O(L^(2/3))`. The proof uses short gaps and the degree bound
   for polynomial roots. This is repository source L112. The specialization
   to `n! = -1 mod p` bounds the rows where prime-power refinement can help.

### Half factorials and the combined Wilson–Fermat quotient

6. Christian Aebi and Grant Cairns, *Morley's Other Miracle*,
   [arXiv:1302.3678](https://arxiv.org/pdf/1302.3678#page=1), p. 1,
   state Morley's classical congruence for $p>3$, $h=(p-1)/2$:

   $$
   (-1)^h\binom{p-1}{h}\equiv 4^{p-1}\pmod{p^3}.
   $$

   The midpoint note proves the required congruence directly. The
   extra digit of this identity permits a leading-unit test when the
   half factorial is congruent to $-1$ modulo $p^2$.

7. John Blythe Dobson, [answer to René Gy, *Find the next “Wilson-like”
   prime*](https://math.stackexchange.com/questions/1949691/find-the-next-wilson-like-prime/2359369#2359369),
   July 15, 2017, first three displayed congruences. This public mathematical
   answer explicitly records the equivalence

   $$
   (h!)^2+(-1)^h\equiv0\pmod{p^2}
   \quad\Longleftrightarrow\quad
   W_p+2q_p(2)\equiv0\pmod p,
   \qquad q_p(2)=\frac{2^{p-1}-1}{p}.
   $$

   See also [OEIS A277167](https://oeis.org/A277167). The original question
   already lists $3,11,31,47,53$. Neither the combined congruence nor those
   five examples are new findings. For $p\equiv3\pmod4$, the left side
   only determines that $h!$ is **one of** the two signs modulo $p^2$.
   The Brocard application must account for both signs: at $p\equiv3\pmod8$
   the positive sign makes $h!+1$ a nonsquare unit, while the negative
   sign calls for a valuation and leading-unit test. Dobson's observation
   is cited for provenance; the proof here is independent and uses no
   distribution heuristic.

8. Bernd C. Kellner, *Wilson's theorem modulo higher prime powers II:
   Bernoulli numbers and polynomials*, [arXiv:2509.05402v2](https://arxiv.org/abs/2509.05402v2),
   abstract. The paper treats higher precision for the Wilson quotient
   itself through power sums and Bernoulli numbers, including precision
   modulo $p^4$. Computing Wilson digits is an established research topic.
   No statement of this preprint is needed for the arguments here.

These readings do not establish that the exact combined formulation has no
earlier appearance elsewhere. The search was targeted, not exhaustive.

## 4. An explicit short-gap bound, with its provenance

This section spells out an optional finite version of the method of
Garaev–Luca–Shparlinski. It is not an improvement to their exponent.

Let `p` be prime, let `I` be an interval of `L >= 1` integer indices contained
in `[1,p-1]`, and let `a` be nonzero modulo `p`. Write

$$
Z=\{n\in I:n!\equiv a\pmod p\},\qquad t=|Z|.
$$

For every integer `1 <= D < p`,

$$
t\le 1+\left\lfloor\frac{L-1}{D+1}\right\rfloor
        +\frac{D(D+1)}2. \tag{1}
$$

**Proof.** If `t <= 1` this is immediate. Otherwise list the indices of `Z`
in increasing order. Their `t-1` consecutive gaps sum to at most `L-1`.
There are at most `floor((L-1)/(D+1))` gaps exceeding `D`. A gap of size
`d <= D` begins at a residue `x` satisfying

$$
\prod_{j=1}^{d}(x+j)-1\equiv0\pmod p.
$$

This is a nonzero monic polynomial of degree `d`, so it has at most `d`
roots in the field. Distinct beginnings in `[1,p-1]` give distinct residues.
Thus at most `sum_{d=1}^D d` consecutive gaps are small. Summing the two
counts and adding one proves (1).

Taking `D` of order `L^(1/3)` gives the known `O(L^(2/3))` scale. With
`a=-1`, the same bound applies to the number of singular rows
`p | n!+1`. It is only an upper bound on possible additional local
certificates. It supplies no prime at a specified index and no lower bound
on how often the first nonzero valuation digit rejects a square.

## 5. Consequences and limitations worth retaining

For `k=p-1-n`, Wilson's theorem gives

$$
p\mid n!+1\quad\Longleftrightarrow\quad
p\mid((-1)^k k!-1).
$$

For every fixed `k >= 1` the integer on the right is nonzero. Its prime
divisors therefore form a finite, explicit list. Once `p > H!+1`, every
offset `1 <= k <= H` is nonsingular. Thus an arbitrary number of further
`p`-adic digits adds nothing on those rows: a nonsquare is already rejected
modulo `p`, and a nonzero square lifts forever. The exceptional axis `k=0`
is different because `0!-1=0`; it contains the Wilson-prime problem.

The same statement holds with a growing `H` whenever `H!+1 < p`. In
particular, windows of order `o(log p/log log p)` cannot acquire new
off-axis exclusions through higher powers. This observation is a limitation
of the method, not evidence that the underlying indices are squares.

For a singular row, an even valuation is necessary but not sufficient for a
local square. The unit after removing the full prime power must also be a
quadratic residue. Direct integer checks in this audit give:

| `p` | `n=p-1` | `v_p(n!+1)` | Unit modulo `p` | Local result |
|---:|---:|---:|---:|---|
| 5 | 4 | 2 | 1 | Square in `Z_5` |
| 13 | 12 | 2 | 4 | Square in `Z_13`; this prime never excludes `n=12` |
| 563 | 562 | 2 | 290 | `290^281 = -1 mod 563`; modulo `563^3` excludes |

These controls illustrate why
the framework must retain both valuation parity and the first nonzero unit
digit. They also show that a Wilson prime is only a necessary condition on
the predecessor axis.

The main unresolved question remains existence and location of an external
prime giving a rejecting local squareclass for each index. Computing a
complete factorization of `n!+1` would decide that question for one index,
but it would not be an independent uniform solution. A Wilson quotient
must be computed to the required precision; the short tail alone does not
remove that cost. Finally, no independence assumption about Wilson digits,
no probability model for rare lifts, and no asymptotic prime-density claim
is justified by these elementary identities.
