# J8 research closeout — 2026-12-10

Branch: research/abc-radical-gap-profile. This concludes the requested
exploration of the gcd-sensitive factorial gap and radical problem.
The audit covers the remote research history through
d2020e4c85791339c1fba977168dcb0270e7bf45, tree
8350f4839be054621fcfe1525fa8b4bd3dc376bc. The original base was
0beec2ff74de5e0f64bf13c4c7ae82ad1dd7e87d. Five research commits and
44 changed files relative to that original base were present before
this documentation closeout. The concurrent counting continuation
(dd6c6b2) is retained. Main was 560e24a4f789da5a76ce2b73696b039e8d1effcf
at closeout audit; no merge, pull request, forced update, or write to
main is part of this task.

## Results and evidentiary boundaries

The research contains 26 child claims under J8 (the J8 organizational
parent is excluded from this count). Two are formalized with the
earlier pinned build and axiom audit, four are independently AI-reviewed
written derivations, four are exact finite computations, and sixteen
are provisional written results recorded as heuristic pending independent
review. No status is promoted in this closeout.

| Claims | Subject | Status and hypotheses |
| --- | --- | --- |
| J8.1–2 | Finite gcd-sensitive bound; uniform eventual gap bound for all k>=2 | Formalized; ordinary abc as explicit argument |
| J8.3–6 | Uniform rounded boundary, complete gcd-gap region, radical losses, exact radical-budget minima | Derived; lower bounds and rigidity use ordinary abc; matching constructions/upper bounds are unconditional as specified |
| J8.7 | Rounded constructions | Computed |
| J8.8–13 | Interval counts, capped-geometric law, rare tails, moments, Dickman limit, radical-budget counts | Heuristic; unconditional and ordinary-abc conclusions separated in the note |
| J8.14 | Interval counts | Computed |
| J8.15–17 | Local kth-power index density, smooth-mass polytope, sharp radical projections and minimal-sum face | Heuristic; local density and constructions unconditional, spectrum exclusion and radical saturation use ordinary abc |
| J8.18 | Local states and exact smooth-mass construction | Computed |
| J8.19 | Density-one extension | Heuristic; explicitly conditional on an unrefereed external joint-distribution theorem |
| J8.20–21 | Rough-squarefree bases; isolated critical prime-square dichotomy | Heuristic; ordinary abc |
| J8.22–24 | Quadratic norm bound, unconditional interior region and all-index squarefree count | Heuristic; unconditional except the stated minimum-gap lower bound under ordinary abc |
| J8.25 | Full simultaneous radical region and constrained squarefree minima | Heuristic; ordinary abc PLUS bounded-degree Vojta counting, not ordinary abc alone |
| J8.26 | Norm-count and progression-sieve comparisons | Computed |

Read the four branch notes in this order:
[frontier](../../branches/J-gcd-gap-frontier.md),
[counting](../../branches/J-gcd-gap-counting.md),
[smooth mass](../../branches/J-gcd-gap-smooth-mass.md),
[rough squarefreeness](../../branches/J-gcd-gap-rough-squarefree.md).
The [initial verification report](gcd-gap-verification.md) retains the
independent AI reviews, Lean proofs, cache provenance and audit scope.

For fixed k>=2, F=n!, g=gcd(F,m^k), D=|m^k-F|, and m^k/F->1,
let gamma and delta be the normalized logarithmic exponents of g and D,
and c=(1-gamma)/k. Under ordinary abc the limiting gcd-gap region is
0<=gamma<=1, 1-c<=delta<=1. In that region all limiting radical
pairs (r_m,r_D) obey
0<=r_m<=c, 0<=r_D<=delta-gamma, r_m+r_D>=1-gamma.
The exact separate radical projections and minimal-sum face are
constructed under ordinary abc; not every joint interior point is
established with that hypothesis. For k=2, the sufficient strict
region 3r_m+2r_D>3(1-gamma), within the admissible region, is attained
unconditionally on the fixed local good-index sets. The stronger
bounded-degree hypothesis in J8.25 suffices for the whole joint region.
These written extensions remain provisional.

## Closeout computation replay

In a fresh execution container, retrieved the committed script contents
through the authenticated GitHub connection. Checked local Git blob
hashes against the remote tree before accepting the replay. The reference
script for J8.7 was verified using the base64 representation to avoid
transcription differences in a commutative addition. All five executable
source files matched the committed hashes. Executed the four complete
finite suites with Python 3.13.5, without disabling assertions.
Regenerated the original J8.7 CSV as well as all four JSON summaries
in temporary output directories. Each of the five regenerated outputs
has exactly the Git blob hash of its previously committed counterpart.
No datasets or source programs needed to be replaced.

| Claim | Replay result |
| --- | --- |
| J8.7 | 7,550 constructions, 15,100 signed gaps, 45,056 root cases; summary and CSV identical |
| J8.14 | 659,624 stratum-interval comparisons, 623 intervals, 135,815 bases, 48 full periods, 230 moments; summary identical |
| J8.18 | 140,007 local states, 1,792 suffix completions, 6,384 parameter cases, 392 eligible constructions and 784 signed gaps; summary identical |
| J8.26 | 192,000 norm cells, 17,217 solutions, 607 intervals, 14,229 positions and 135 large-prime hits; summary identical |

The [machine-readable closeout audit](gcd-gap-final-audit.json) records
all script/output Git blob hashes, exact-stream SHA-256 digests, ranges
and structural check results. The checks certify finite arithmetic
comparisons, not any conjecture or limit theorem.

To reproduce the finite results from a fresh checkout with Python
3.12 or later (use the pinned Python 3.14 environment for project
tooling), write to temporary directories rather than overwriting the
committed evidence:

~~~sh
work=$(mktemp -d)
python3 scripts/generalized/gcd_gap_frontier.py --limit 300 \
  --extra 500 1000 2000 --output "$work/frontier"
python3 scripts/generalized/gcd_interval_counts.py > "$work/counts.json"
python3 scripts/generalized/gcd_gap_smooth.py > "$work/smooth.json"
python3 scripts/generalized/gcd_gap_rough.py > "$work/rough.json"
cmp "$work/frontier/summary.json" docs/computations/gcd-gap-frontier/summary.json
echo "6dd6bd64a9716249dded369b268d54ad2c3bd373b6d51b26b9f62b0cd699c8d3  $work/frontier/profiles.csv" | sha256sum -c -
cmp "$work/counts.json" docs/computations/gcd-interval-counts/summary.json
cmp "$work/smooth.json" docs/computations/gcd-gap-smooth/summary.json
cmp "$work/rough.json" docs/computations/gcd-gap-rough/summary.json
~~~

The CSV floating-point columns are descriptive and may differ with
another Python/math-library environment. The canonical exact-stream
SHA-256 and the integer certificates are the substantive replay tests.
In the closeout environment even the CSV bytes matched.

## Registry and verification integrity

A remote static audit used the complete untruncated Git tree (624
entries) and parsed claim/evidence rows. The project had 696 claims,
including 257 formalized, 6 published, 33 derived, 28 computed,
343 heuristic, 7 conjecture, 1 refuted and 21 blocked. Regeneration
of INDEX.md and the generated Lean import and axiom-audit files matched
the committed versions. The status-specific evidence checks, claim
parents, dependency references, branch and Lean path existence, and
one-claim ownership of the Lean library passed. All digest file sizes
fit the project limits, the global digest has the required node/status
lines, and the J and J8 digest headers match the registry. All 26
J8 claim sections are present. The two formalized J8 source files and
three standalone scalar drafts contain no sorry or axiom tokens
outside comments. This lexical check is not a transitive axiom audit.

The comparison against the earlier verified commit 30e4c70 shows
that the pinned library source, generated Lean files and verifier
code have not been changed by subsequent continuations. The earlier
build/axiom report (259 registered declarations, 1,561 total
theorem-or-axiom declarations; standard axioms only) and 77-test
Python run remain historical evidence from that commit. They were
not rerun in this closeout. No independent referee review is claimed
for the later proofs. The standalone GcdIntervalDraft.lean,
SmoothMassDraft.lean and RoughGapDraft.lean remain uncompiled and
outside the generated import tree.

The closeout does not claim execution of the repository's full
checker, new pinned Lean build, full test suite, Ruff or Mypy.
The remote static audit checked the stated subset of the checker
requirements; it is not a substitute for the full command in a
complete checkout. No push workflow run was returned for the
audited head.

## Literature and mathematical self-audit

Rechecked the relevant source statements, including page images:
- Granville, ABC Allows Us to Count Squarefrees, IMRN 1998,
  Theorem 5, p. 994 (https://dms.umontreal.ca/~andrew/PDF/polysq3.pdf):
  the bound is for a fixed homogeneous form with distinct factors;
  the form in J8.20 is fixed for each block length.
- Entin, Appendix A to Carmon, arXiv:1605.07765, Prop. A.4,
  manuscript p. 18 (https://arxiv.org/pdf/1605.07765):
  related short-interval block argument. It does not by itself
  handle a varying factorial-coefficient polynomial.
- Bhattacharjee–Molchanov, arXiv:1911.06229v3, Thm. 3.6, p. 10
  (https://arxiv.org/pdf/1911.06229): the geometric-prime law has the
  convention used in J8.12, with mass at zero 1-1/p.
- Friedlander–Iwaniec, Proc. Edinburgh Math. Soc. 53 (2010),
  385–392, section 2, p. 386 (DOI 10.1017/S0013091508000989):
  the large-square norm method underlying the J8.22–23 adaptation.
- Vojta, A More General ABC Conjecture, manuscript dated 2 December
  1998, Conj. 2.3, equation (2.3.1), p. 6
  (https://swc-math.github.io/aws/1998/98Vojta.pdf): additional
  bounded-degree counting hypothesis, not a theorem following from
  ordinary integer abc established here.
- Howe–Huffman–Kohlmeyer–Kruer, hexagon:2611.00310v1, Thm. 1.1,
  p. 1 (https://hexagonmath.org/pdf/2611.00310v1): the statement
  supports the conditional implication in J8.19. The
  [preprint record](https://hexagonmath.org/2611.00310v1) expressly
  identifies primarily AI-generated exposition and incomplete
  formal verification; no independent referee acceptance is claimed.
  Its proof has not been audited here. J8.15–17 are independent of it.

Rechecked the critical quantifiers in the continuations: fixed block
size precedes the index limit; the remaining square-tail dichotomy
is a density statement in the chosen progression and not universal;
the quadratic norm estimate counts ideals rather than assuming
unique factorization of elements; the degree and discriminant in
J8.25 use the kth-power-free field generator; the height estimate
uses reciprocal height and the truncated counting hypothesis must
be uniform over the changing fields. This is a same-researcher
self-audit, not the independent review required for status promotion.

## Outstanding research and limitations

The ordinary-abc obstruction is now the density of the single
repeated large prime in the gap at the critical scale W=F^(s+o(1)).
For squares the unconditional near-root sieve works for v<3s; its
improvement by a uniform short-interval square/determinant sieve is
a precise future question. Also open are sharp radical-budget counts
away from the minimum frontier, independent review of J8.8–13,
J8.15–17 and J8.19–25, and their complete Lean formalization.
These are handoff items, not scheduled or ongoing work.

No mathematical-priority claim, effective ordinary-abc numerical
cutoff, new Brown pair, or proof of the original Brocard–Ramanujan
classification is asserted.

Direct Git DNS access failed in the closeout container, and the
former local checkout and the workspace parent rules were not
accessible. The authorized GitHub connector supplies the remote
tree and branch references. Publication of this report uses a
non-forced update with an expected-head check. The remote branch
is the authoritative published work; this audit cannot attest to
unseen uncommitted changes in another workspace. No new build,
independent subagent review, or status promotion is claimed.
