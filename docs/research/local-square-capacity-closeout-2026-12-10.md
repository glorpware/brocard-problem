# Local-square and exponent-capacity research: closeout (2026-12-10)

Branch: research/local-square-capacity. Pull request: #1. The preceding
integration is commit 490c4b92c9de39157f600f1062fa47203e4d7818; the
exponent-layer continuation is 870b21c426b55ef8789faf07c92a9c71d63705c5.
This closeout records the additional audit, reproduction and handoff.
It is not a classification of unrestricted Brocard indices.

## Results and dependencies

The original integration is recorded in
[B3-R4-H5-integration-2026-12-10.md](B3-R4-H5-integration-2026-12-10.md).
It contains eleven registered claims, an explicit refutation of a
universal first-interval witness target, complete local prime-power
tests, and necessary support and exponent bounds. Preserve all those
claim IDs and evidence statuses.

The [exponent-layer continuation](H-exponent-capacity-extension.md)
contains four candidate groups, ELC1–ELC4:

- ELC1: exact low-depth block capacity. When n >= (k+1)^2, the
  odd primes with 1 <= v_p(n!) <= k are exactly n/(k+1) < p <= n.
  Counting each prime for every j <= floor(n/p) gives the stated
  Chebyshev-sum identity. The strict lower endpoint handles prime
  and perfect-square cutoff boundaries.
- ELC2: every hypothetical solution above the published 10^9 cutoff
  requires at least one odd prime with exponent >=28901 in its odd
  normalized factor, and a distinct odd prime with exponent >=14451
  in its even normalized factor. The latter also has a 2-block of
  exponent at least floor(n/2)-2. Thus the restriction that either
  unnormalized neighbor is 28901-free excludes all further
  solutions, using P2.1 to cover the finite complement. The same
  statement applies to normalized neighbors. Requiring either
  neighbor's odd part to be 14451-free also suffices.
- ELC3: the maximum odd-prime exponents are strictly greater than
  .91 sqrt(n) and .455 sqrt(n) on the odd and even normalized
  sides respectively, for n >= 10^9.
- ELC4: the fixed-rank exponent order statistics and growing-rank
  bounds follow from the weighted prime sum and Legendre's formula.
  The floor error is O(pi(y) log n)=o(n) both at y=C sqrt(n) and
  y=n/ceil(n^beta) for fixed 0<beta<1/2. For fixed excluded prime
  sets the error is uniform over their finitely many subsets. A
  moving set of at most r-1 primes is bounded by the first r-1 odd
  prime weights, rather than by a fixed-set asymptotic. The
  growing-rank lower coefficient has the factor sqrt(e)*2^(1-delta)
  divided by 1/2-beta, where delta indicates the even side.

The written inequalities were rechecked within this final session.
No error invalidating the four groups was identified. This is a
same-agent audit, not a separate hostile referee or Lean verification.

The published inputs for ELC2–ELC3 were checked again against the
arXiv v2 text of Broadbent, Kadiri, Lumley, Ng and Wilk
(https://arxiv.org/pdf/2002.11068v2; DOI 10.1090/MCOM/3643):
Corollary 2.1's uniform upper bound, Corollary 11.1 equation (3.38)
for x>1, and Corollary 11.2 with k=3, M=10, X0=32321. In
particular x>=32768 implies log(x)>10 and the latter yields
theta(x)>.99x. PDF screenshots were attempted but unavailable in
this final session; the parsed source text supplied the statements.
For ELC4 the classical weighted prime sum already sourced in R4.7
is an input, not a new independent proof of that asymptotic.
Berndt–Galway's published computation (DOI
10.1023/A:1009873805276) and Naciri's 2025 Theorem 1
(https://math.colgate.edu/~integers/z71/z71.pdf) supply the historical
cutoff and prior 7-free comparison. The historical computation was
not rerun. None of ELC1–ELC4 uses abc, RH or the announcement
hypotheses; no claim of mathematical priority is made.

## Additional reproducibility evidence

Two arithmetic methods now establish all 18 odd/even minimum counts
and each of the 16 positive margins at the nine specified exponent
thresholds. Method A is the original Fraction-based certificate
with atanh logarithm series and a sieve. Method B uses trial division,
a different logarithm expansion, and directed integer intervals
on a 10^18 grid; it does not import method A.

For Method B, log(a/b) with 1<=a/b<=2 is the positive series
sum(t^j/j), t=(a-b)/a<=1/2. After 80 terms, the tail is bounded
by 2*t^81/81. Directed integer rounding encloses the partial sum
and tail. Binary range reduction covers each required integer
logarithm. Separate upper and lower bounds on the harmonic sums,
Chebyshev capacity expression, height expression and weighted
prime sums give two-sided bounds on the first crossing of the
capacity threshold. Both crossing indices agree with the original
minimum in every row. Each new positive lower margin is at least
the corresponding originally recorded conservative margin.

The independent code also checks the ELC3 constants, including
the logarithm and cutoff domains. It compares exact low-depth
exponent profiles from Legendre valuations and sums of prime
interval indicators at all 19,615 admissible pairs
4<=n<=1000, 1<=k<isqrt(n). This extends the original 3,032
toy pairs; it does not extend the repository's certified Brocard
search range.

Artifacts (Git blob hashes of the locally tested bytes):
- scripts/arithmetic/exponent_capacity.py:
  528a8cf34e5265b49f7e10452e1ed3c0bafe7a57
- docs/data/h-exponent-capacity.json:
  1e1ce56da0fa331d72eb46ad74c93a0713edb82c
- scripts/arithmetic/exponent_capacity_crosscheck.py:
  2bfb105b2e6a49e33e071f5838ba9be9b2117677
- docs/data/h-exponent-capacity-crosscheck.json:
  a6250cc98288df60fd92c9e94d53ede1dd0f49d7
- tests/test_exponent_capacity.py:
  8e6a08adf0ddca9253d288455e6348cdfc00e69a

Reproduction from the repository root:

    python scripts/arithmetic/exponent_capacity.py > /tmp/primary.json
    diff -u docs/data/h-exponent-capacity.json /tmp/primary.json
    python scripts/arithmetic/exponent_capacity_crosscheck.py \
        docs/data/h-exponent-capacity.json > /tmp/second.json
    diff -u docs/data/h-exponent-capacity-crosscheck.json /tmp/second.json
    python -m pytest -q tests/test_exponent_capacity.py

The primary and secondary computations both passed in Python 3.13.5
in normal and optimized mode, reproducing their committed JSON bytes.
The four targeted regression tests passed in a minimal local directory
with the repository-relative paths; these include rejection of a
tampered count under -O and checking that production verification does
not rely on assert. No full checkout or pinned Python 3.14 environment,
Ruff/mypy, or Lean/Lake executable was available in this container.
Direct git network access failed DNS resolution; the GitHub connector
was used for the atomic commit and remote ref update. The workspace-level
instructions referenced by AGENTS.md were also unavailable.

## Closeout decision and remaining gates

All research artifacts of this session are in the branch. Keep PR #1
draft and preserve main. The earlier full-project 300-test/checker
results apply only to the initial integration; do not describe them
as checks of the exponent-layer continuation or of this closeout.
The earlier Lean build stalled and B3.20 remains heuristic/draft.
ExponentCapacityDraft.lean is a standalone, uncompiled auxiliary
proof draft, not formalization of the analytic claims.

ELC1–ELC4 remain candidate labels in the research note, outside the
official claims database. Separate AI hostile review and safe
registry/index regeneration with repository tooling remain required.
The arithmetic evidence is now independently reproduced by two
methods, but this does not establish a separate mathematical referee
pass. No claim promotions or generated-file changes were made in
this closeout. Run the pinned project-wide pytest, Ruff, mypy and
repository checker on a full checkout; review the original extension
script against the style rules. Complete the Lean build and audits
before promoting any formal claim.

The important unsolved step is still global adjacency: the lower
counts required by the exponent hierarchy fit inside the available
factorial prime population. Neither the local obstruction mechanism
nor the capacity bounds exclude every possible high-depth assignment.
Do not infer a new global search bound, a complete proof, or a numerical
abc constant from these results. Future work should test whether
capacity bounds combined with representative-height and allocation
certificates measurably prune the existing exact searches, with
separate verification of any performance or exclusion claim.
