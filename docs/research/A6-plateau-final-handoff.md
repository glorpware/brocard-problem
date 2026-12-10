# A6 Pell class-number plateaus — final research handoff

This handoff records the research branch at its published tip. The [evening integration review](evening-integration-2026-12-10.md) gives the subsequent proof reviews, build results and corrections.

Date: 2026-12-10. This closes the requested exploration on
[research/a6-pell-class-number-plateaus](https://github.com/glorpware/brocard-problem/tree/5a04bd0953db4832d3f5925cd8134afc569e1008).
It is a handoff for integration or later research, not a proof of the
Brocard–Ramanujan conjecture. No merge into main was requested or performed.

## Ancestry and scope

Original main base:
[fbbc55d9492c906d889f8704c818c675826cd9e4](https://github.com/glorpware/brocard-problem/commit/fbbc55d9492c906d889f8704c818c675826cd9e4).
The three substantive research commits, in order, are:

| Commit | Claims | Deliverable |
| --- | --- | --- |
| [8aad62000781e96b00bcda2db56108b18659f599](https://github.com/glorpware/brocard-problem/commit/8aad62000781e96b00bcda2db56108b18659f599) | A6.40–44 | Initial narrow class-number sufficient families, independent enumeration, ramified counterexample |
| [28fba1fcf3b4c1f52604a40dde41644f0eef2dfd](https://github.com/glorpware/brocard-problem/commit/28fba1fcf3b4c1f52604a40dde41644f0eef2dfd) | A6.45–56 | Mirror field, exact valuations, general odd ramification, independent expanded census |
| [4610f222fb92a94a883ac380b7ca349601fe1cb4](https://github.com/glorpware/brocard-problem/commit/4610f222fb92a94a883ac380b7ca349601fe1cb4) | A6.57–63 | p-adic L-values and CRT arithmetic; finite census through 55 |

The closeout follows the last of these commits. At the closeout's preflight,
the branch was exactly three commits ahead of the recorded main base,
zero behind; the original main ref still pointed to that base. No source
commit was removed or rewritten. This finalization adds documentation and
the two complete replay outputs, and does not change the mathematical
claim registry or any claim status.

## Results and evidence levels

Throughout, write n!=D s^2 with D squarefree, and use the exact finite
Chebyshev cap K of A6.37. The base integer order is Z[sqrt(D)],
of discriminant 4D; the tower at p has discriminants 4D p^(2j), absolute
conductors f0 p^j where f0=2 for D=1 mod 4 and f0=1 otherwise.
Positive-level plateaus determine the seed depth; initial equality only
determines the first scalar rank unless additional local information is known.

* A6.40–42 (derived): K<n and explicit sufficient conditions.
  For n>=12, D=3 mod 8 and h+(16D)=h+(4D) force r2=2, b2=2,
  hence the required order exceeds K. For n>=15, D=3 mod 9 and
  h+(36D)=h+(4D) force r3=3, b3=1 and likewise exclude the index.
  Both reach Pell index one. A6.43 (computed) covers 85 orders,
  30,864 reduced-form states and 15 selected factorial indices.
  A6.44 refutes the unqualified initial ramified equality shortcut:
  n=12, D=231, 3-tower 8,8,24,24.
* A6.45 (published), A6.46–47 (derived): Gras's mirror criterion,
  including the conductor-two correction. D!=6 mod 9 and
  3 not dividing h(Q(sqrt(-3D))) suffice for exclusion of n>=24,
  with stronger residue-dependent thresholds 15 and 18.
  This certificate counts an imaginary maximal-order class number,
  not the real regulator.
* A6.48–51 (derived): exact valuation compatibility, late growth
  at the target conductor, and ramified towers at every prime p>=5.
  If p divides D and h+(4Dp^2)=h+(4D), the forced order at the
  factorial target is p^vp(s), exceeding K for n>=4p.
  Independent genus/class bounds supply one-order tests.
  A6.52–53 (computed) cover 44 imaginary fields (2,514,254 forms),
  42 real orders (1,960,861 states), all n=4..50, selected
  ramified comparisons and 7,776 synthetic exact-valuation profiles.
  The original divisibility-only survivors 11 and 15 are excluded by
  exact valuations. A6.54–56 are refuted shortcuts concerning conductor
  two, ramification at three and base genus minimality.
* A6.57–58 (published): classical p-adic class number formula,
  Kubota–Leopoldt interpolation and regularized measure. A6.59–61,
  A6.63 (heuristic, written proofs awaiting independent hostile review)
  use these inputs to derive exact prime-adic Pell exponent equations,
  independent higher-precision character-sum tests including D=6 mod 9,
  genus-strengthened dyadic tests, joint/negative valuation tests, and
  a CRT compressed summation method. A6.62 (computed) records the
  arithmetic comparisons and finite census 4..55: 92 triadic residues,
  14 dyadic comparisons, two quintic comparisons and four independently
  counted small real orders. The triadic arithmetic test flags 40
  indices (9,13,18..55); the combined arithmetic flags 49 of 52,
  with only 4,5,7 unflagged. Interpreting these flags as new exclusions
  by this method depends on the still-unreviewed written bridge.
  The finite range was already excluded by other project methods.

Total added claim records A6.40–63: 24 (9 derived, 4 computed,
3 published, 4 refuted, 4 heuristic). No new formalized claim.
The reviewed deductions use no abc, GRH or announced hypotheses; the
latest written proofs likewise do not invoke those hypotheses. No human
review is claimed. In particular, "computed" records arithmetic agreement,
not proof of the analytic bridge or the general conjecture.

## Artifact and evidence index

The earlier two handoffs contain exact source citations, full proof
scope and their original reproduction and review records:

- [Initial proofs](../../branches/A-pell-class-number-plateaus.md)
  and [initial handoff](A6-plateau-handoff.md),
  [initial hostile review](A6-plateau-referee.md).
- [Mirror and conductor proofs](../../branches/A-pell-structural-plateaus.md),
  [exact valuation and multiprime proofs](../../branches/A-pell-multiprime-plateaus.md),
  [expanded handoff](A6-plateau-expansion-handoff.md),
  [computation note](A6-plateau-expansion-computation.md),
  [expanded hostile review](A6-plateau-expansion-referee.md).
- [Latest p-adic research](../../branches/A-pell-padic-plateaus.md).
  The full latest producer output and combined verifier output are
  now tracked as [scan55](../data/A6-padic-scan55.json) and
  [final55](../data/A6-padic-final55.json), alongside the
  [compact census](../data/A6-padic-census.csv). Both full outputs are
  byte-identical to the locally retained and freshly replayed results.

Tracked evidence and executable sources checked for presence at the
pre-closeout head, with old evidence left unchanged:

| Data | Reproduction source |
| --- | --- |
| [A6-plateau-certificates.json](../data/A6-plateau-certificates.json), [verification](../data/A6-plateau-verification.json) | [producer](../../scripts/arithmetic/pell_plateau_certificate.py), [verifier](../../scripts/arithmetic/verify_pell_plateau_certificate.py) |
| [A6-plateau-expansion.json](../data/A6-plateau-expansion.json), [verification](../data/A6-plateau-expansion-verification.json) | [producer](../../scripts/arithmetic/pell_plateau_expansion.py), [verifier](../../scripts/arithmetic/verify_pell_plateau_expansion.py) |
| [A6-exact-valuation-signatures.json](../data/A6-exact-valuation-signatures.json) | [signature check](../../scripts/arithmetic/pell_exact_valuation_signature.py) |
| A6-padic-census.csv, A6-padic-scan55.json, A6-padic-final55.json | [C++ moments](../../scripts/arithmetic/pell_padic/padic_moments.cpp), [C++ measure](../../scripts/arithmetic/pell_padic/padic_measure.cpp), [producer](../../scripts/arithmetic/pell_padic/padic_scan.py), [measure driver](../../scripts/arithmetic/pell_padic/measure_scan.py), [combined verifier](../../scripts/arithmetic/pell_padic/final_scan.py) |

Standalone Lean drafts: [PellPlateauRamified.lean](../../lean/PellPlateauRamified.lean),
[PellPlateauExpansion.lean](../../lean/PellPlateauExpansion.lean),
[PellPadicPlateau.lean](../../lean/PellPadicPlateau.lean).
They are unbuilt auxiliary proofs, not formalizations of the class-number
or p-adic L-function theorems.

## Closeout audit

The last-round C++ files were freshly built with g++ 14.2.0
(C++17, -O3), and the three Python files were byte-compiled and executed
with Python 3.13.5. Their five source Git blob hashes match the existing
remote tree exactly. Both the producer and combined verifier completed
with exit status zero; fresh outputs compared byte-for-byte against
the retained outputs. The verifier ran with -O. A separate local
standard-library consistency check checked the complete ordered range
4..55, all height brackets, factorial squarefree decompositions, final
nonzero residue valuations, 92 residue count and combined flags. The
CSV-derived JSON reconstruction also produced the exact same Git blob
hashes as the replayed files. The full reports are small (16,795 and
8,990 bytes), so both are retained instead of requiring a replay to
recover their content. Build binaries, bytecode, redundant scratch files
and temporary logs are not tracked.

A read-only registry audit of the remote pre-closeout SQL dump parsed
all 4,430 INSERT rows: 1,221 claims, 173 computations, 1,385 dependencies,
one metadata row, 401 reviews, 1,249 sources. Status counts were 298
formalized, 14 published, 229 derived, 131 computed, 510 heuristic,
12 conjecture, 6 refuted and 21 blocked. Every evidence/dependency
reference resolved; the available status gates passed (built declarations,
opened paper locators, passed independent-review records, two-method
computations and reasons). An independent reconstruction of the entire
generated INDEX.md matched the remote file exactly. The A6 digest
was 2,949 UTF-8 bytes before the final link update; the main digest
was 4,093 bytes and remains unchanged. This was a targeted audit,
not a new full-project SQLite restore, lint, test or Lean gate.

The first two rounds' full arithmetic replays and independent AI
reviews are preserved in their respective handoffs. Their original
evidence and sources were checked for presence in the remote tree;
their larger computations were not freshly replayed in this closeout.
No new independent mathematical referee was available for A6.59–61
or A6.63. The pinned project Python 3.14 environment, full authenticated
command-line checkout, ancestor workspace rules, and Lean/Lake
4.24.0 were unavailable. Do not promote the latest heuristic proofs or
the draft Lean files on the strength of the closeout audit. The
fixed-width C++ implementations are tested only over their stated
ranges; a larger computation needs explicit overflow bounds or
multiprecision. Publication uses the authenticated GitHub connector
with a non-forced update conditioned on the prior branch head.

## Reproduction

In an authenticated local checkout:

    git fetch origin main research/a6-pell-class-number-plateaus
    git switch --detach 5a04bd0953db4832d3f5925cd8134afc569e1008
    git rev-parse HEAD
    git merge-base HEAD origin/main

Run the latest census from the repository root:

    P=scripts/arithmetic/pell_padic
    g++ -O3 -std=c++17 "$P/padic_moments.cpp" -o /tmp/padic_moments
    g++ -O3 -std=c++17 "$P/padic_measure.cpp" -o /tmp/padic_measure
    python3 -B "$P/padic_scan.py" /tmp/padic_moments 55 > /tmp/scan55.json
    cmp docs/data/A6-padic-scan55.json /tmp/scan55.json
    python3 -B -O "$P/final_scan.py" /tmp/padic_moments /tmp/padic_measure /tmp/scan55.json > /tmp/final55.json
    cmp docs/data/A6-padic-final55.json /tmp/final55.json
    sha256sum /tmp/scan55.json /tmp/final55.json

Expected SHA-256 (both verified again in closeout):

    283fbec907e82eef4a97bfd654a33530c0f04692087072e9d32da5e7d454bb9c  scan55.json
    bc782e81b586c4bc41d83a0d31d81ff8b3c359b4637659789d4c4991849ec171  final55.json

For the initial and expanded class-number certificates, use the
[initial reproduction](A6-plateau-handoff.md) and
[expanded reproduction](A6-plateau-expansion-handoff.md).
For a full repository gate in the owner's pinned environment, follow
README.md: restore the working database in a fresh checkout, use
the claims tooling, run scripts/check.py, lint and tests, and separately
build/audit any relevant Lean proof. The project-wide check was not
executed here.

## Remaining research target and disposition

The strongest reviewed results give unconditional sufficient families
recognized by independently evaluated class numbers, with exact finite
height inequalities. They exclude Pell index one, but do not prove
that any family contains infinitely many factorial indices.

The latest unreviewed route gives a sharper proposed target. Let
Delta be the fundamental discriminant, chi its quadratic character,
H=h+(Delta), e the conductor-two positive-unit index and
ell_p=v_p(L_p(1,chi)). For a Brown unit with p|s it derives

    v_p(k) = v_p(s)+v_p(H)-v_p(e)-[p does not divide D]-ell_p   (odd p)
    v_2(k) = v_2(s)+v_2(H)-1-ell_2.

A hypothetical unbounded Brown sequence would require normalized
ell_3-v_3(H) >= n/4-O(log n) and ell_2-v_2(H) >= n/2-O(log n).
An independently proved sublinear upper bound at either prime would
suffice for finiteness; even a quantified bound on an explicitly
described infinite subsequence could give a substantial family.
No such bound, distribution law, or unrestricted coverage was proved.
The finite CRT character sums do not by themselves yield a
uniform valuation bound. A useful next task is to have an independent
referee check the exact normalizations and logarithm identities in
A6.59–60, then seek independent lower bounds on odd-primary class
number valuations or upper bounds on normalized L-value valuations
specific to the factorial discriminants. Do not assume generic
quadratic-field distribution results apply to the factorial sequence.

Exploration closed with reproducible sufficient conditions, finite
evidence, counterexamples and clearly separated proof statuses. The
Brocard conjecture, unconditional finiteness, and an independently
described infinite plateau family remain open.
