# Research reservation: an explicit Padé obstruction to factorial triples

Date: 2026-12-10. Base: main `1b9187c444631a7887f18b80a284ffe490832830`.
Branch: `research/side-pade-triple-cutoff`.

## Exact question and mathematical payoff

For distinct positive even gaps `beta1 < beta2`, put `B = beta2 - 1`.
Can the weighted Padé construction rigorously exclude simultaneous Brocard
solutions at `n`, `n-beta1`, and `n-beta2` whenever
`n >= (16 B)^(64 B)`? The exponent 64 is a research target, not a claim.
At minimum, settle the currently unreviewed cutoff `(16 B)^(96 B)` in
D3.20, identifying any failed inference and its exact scope.

A proof eliminates every sufficiently late fixed even-gap triple, with
an explicit endpoint depending only on the largest gap. It does not
exclude an isolated further solution, classify pairs, or prove finiteness.
The key obstruction to settle is the finite nonzero-integer inequality
in D3.17, including its Hasse denominators and rank cost. The deliverable
will be a self-contained reviewed proof or an exact counterexample, with
independent reproducible arithmetic supporting the genuinely uncertain
algebraic steps and all explicit endpoint budgets.

## Closest claims and scope

- D3.11: weighted integer-box construction (heuristic, unreviewed).
- D3.17: finite Padé evaluation inequality and a broader asymptotic
  approximation theorem (heuristic); only the finite implication is
  required here, not the whole asymptotic statement.
- D3.20: `(16 B)^(96 B)` cutoff for fixed even-gap triples (heuristic).
- D3.7–D3.10: established Wronskian/rank results, but no usable general
  maximal-order height bound.
- D3.12–D3.13: candidate interval-counting improvements; these remain
  outside the initial reservation and will not be promoted incidentally.
- C5.6: the existing special gap-two/four pair result must be compared
  before describing the payoff for small gaps.

The primary literature comparison is Bui–Pratt–Zaharescu,
*Power savings for counting solutions to polynomial-factorial equations*,
Advances in Mathematics 422 (2023), 109021, arXiv:2204.08423.
The current source and theorem numbers will be inspected directly.
No conjectural hypotheses are intended and no priority claim is made.

## First decisive tests and research sequence

1. Independently compute the normalized Hasse derivatives in two ways:
   differential recurrence and shifted-binomial coefficient extraction.
   Test integer coefficients after multiplication by `r^(2k) Q_B^k`
   and the exact degree `d+k(B-1)`, including inactive columns, `J=0`,
   `k>d`, and composite `r`.
2. Audit the nonzero Wronskian, origin multiplicity, remaining zero
   budget, rank restoration, and every direction of the factorial
   approximation reduction.
3. Optimize explicit degree/deficit choices. Start by testing
   `d=floor(17n/50)` and `delta=ceil(d/(5B))` at the proposed exponent
   64; retain an exact failure if those margins are insufficient.
4. Obtain an independent hostile review of the analytic proof and a
   separate review of the explicit scalar endpoint. Record precisely
   which finite and general statements each review covers.
5. Refresh live branch heads before claim registration, supply elementary
   Lean source where useful, and verify every reported build and push.

## Coordination and environment

Read AGENTS.md, README.md, ai/DIGEST.md and the relevant claim records.
The external `~/workspace/AGENTS.md` and `~/workspace/rules/mathematics.md`
are absent; the repository's claim and review rules remain applicable.
The isolated checkout uses exact objects from the current main tree,
verified by Git object hashes. It is sparse because direct Git transport
has no credentials; authorized GitHub connector reads and writes are
available. Publication will use that connector with read-back checks.

The live branches and their published plans were inspected:
`side-moving-prime-smooth-support` concerns moving prescribed primes;
`side-uniform-sparse-support` now concerns support/size tradeoffs for
`n!+1`; `side-pell-exact-dilation-spectrum` concerns all-prime exact
Pell dilation compatibility. Their mathematical deliverables are distinct
from this Padé pattern obstruction. No open PRs or issues were returned.
Refresh these heads and inspect new reservations after publishing this
plan and before substantial research. Main will remain unchanged.

This owner-requested first commit is a reservation, not an evidence claim.
