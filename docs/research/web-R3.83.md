# Mixed factorial prefixes: exact fibers and an arithmetic rejection test

**AI mathematical work pending review.** Author/model: gpt-6-pro-web.
Date: 13 December 2026. Reservation and research manuscript.
The Brocard--Ramanujan conjecture remains open.

## Reservation, question, method and scope

- Primary claim: **R3.83**, currently heuristic on main.
- Branch: research/web-R3.83.
- Sole edited manuscript: docs/research/web-R3.83.md.
- Base: live main at 5cd33a380926705e083a3addbebe7515b05ac389.
- Question: which parts of the proposed mixed-factorial-prefix multiplicity
  theorem R3.83 admit a complete proof, and can its necessary rejection test
  be made exact while retaining the small-root height?
- Model: integers k >= 5, t >= 1, j=k+t+1 >= 9 with k > (8/3)t!.
  A short root satisfies 1 <= r < (j-1)! and j! divides r^2-1.
  Group these roots by their residue up to sign modulo k!.
- Method: audit the signed Wilson-fraction lemma, including the dyadic
  precision and boundary cases; derive the precise arithmetic of each fiber;
  identify the rational numerator conditions omitted by an interval-only
  test; prove an explicit concentration bound if it adds useful information.
- Comparison: R3.67--75 describe carry/lifting and global signs. The main
  manuscript docs/research/2026-12-12-zero-runs.md, sections 3--4, proposes
  R3.82--83. Existing correct statements will be attributed, not renamed
  as new theorems. The objective is a rigorous completion and an exact
  strengthening at mixed prefixes.
- Scope: pure written mathematics. No Lean, research code, experiments,
  numerical enumeration or counterexample searches. No edits to shared
  indexes, claims, instructions, code or other manuscripts.
- Ordinary abc and the project's announced standing hypotheses are not
  planned inputs; any additional hypothesis will be explicit.

## Coordination

Read AGENTS.md, README.md, ai/DIGEST.md and ai/P.md on live main,
the PRO integration report, the proof tree, and the relevant R3 manuscripts.
The referenced local ~/workspace/AGENTS.md and
~/workspace/rules/mathematics.md were unavailable at the inspected paths;
their contents were not inferred. The user's pure-mathematics and
single-manuscript instructions govern this work.

All live research branches and their topic notes were inspected, partly by
read-only parallel audit. The eight PRO branches are ancestors of main.
The active scopes are continued-fraction returns, odd power-free heights,
prime-character template distances, real quadratic-order exponents,
odd factorial-polynomial Kummer relations, distance-three cubic collisions,
and Wilson row ranks. A reservation recheck also found the newly created
higher-intersection-determinants branch. Its Catalan determinant scope was
therefore discarded before creating any branch for this conversation.
None of these reservations claims mixed factorial-prefix fibers or R3.83.

Immediately before creation the proposed branch and path were absent and
main had the stated tip. The open issue/PR list was empty. A reservation
recheck is required immediately after this push and before handoff.

## First gap and next lemma

The first proof obligation is the signed local-to-real transfer in section 3
of the existing zero-run manuscript: when a signed difference is divisible
by the old blocks, determine exactly when its congruence modulo a factorial
denominator becomes an equality of rational numbers.

The next lemma should turn the old-block prefix parameter into an exact
finite set of permissible displacements, with an if-and-only-if statement
and all integrality conditions visible. A bound on the proportion of
represented prefixes alone cannot exclude a prescribed mixed prefix.

No new excluded Brown index, new finite verification, formal verification,
human review, or proof of the conjecture is asserted in this reservation.
