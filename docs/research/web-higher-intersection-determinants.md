# Higher intersections of factorial prime-power assignments

**AI mathematical work pending review.** Author/model: gpt-6-pro-web.
Date: 13 December 2026. Reservation and research manuscript.
The Brocard--Ramanujan conjecture remains open.

## Reservation, question, method and scope

- New-direction key: **higher-intersection-determinants**.
- Branch: research/web-higher-intersection-determinants.
- Sole edited file: docs/research/web-higher-intersection-determinants.md.
- Base: live main at 5cd33a380926705e083a3addbebe7515b05ac389.
- Question: can higher-order determinants bound the product of complete
  prime-power blocks assigned to specified sides at several hypothetical
  Brown indices, and sharpen necessary restrictions on very short clusters?
- Model: Brown indices n_1<...<n_k, F=n_1!/4, R_i=n_i!/n_1!, and independently
  signed integers x_i with x_i(x_i+1)=F R_i. A cell consists of the primes
  whose full blocks in F divide all the chosen x_i.
- Method: integral Catalan expansion of the local root of X(X+1)=Z;
  determinant divisibility; nonvanishing from the large successive ratios
  R_(i+1)/R_i; archimedean determinant bounds. Retain the actual gaps.
- Scope: pure written mathematics. No Lean, research code, experiments,
  numerical enumeration or counterexample searches. No edits to shared
  indexes, claim database, instructions or other manuscripts.
- Existing comparison: C5.40/C8.1 bound two-row intersections; C5.41
  proves sharp scalar packing with freely variable weights. The present
  target is k-fold intersection arithmetic, not another optimization of
  that scalar bound. D3.27 concerns fixed even-gap Padé triples; its
  hypotheses and conclusion will not be imported silently.
- Ordinary abc and the project's announced standing hypotheses are not
  planned inputs. Every additional assumption will be explicit.

## Coordination

Read AGENTS.md, README.md, ai/DIGEST.md and ai/P.md on live main.
The referenced local ~/workspace/AGENTS.md and
~/workspace/rules/mathematics.md were unavailable at the inspected paths;
their contents were not inferred. The user's pure-mathematics and
single-manuscript instructions govern this work.

Inspected the scopes and topic notes on all live research branches.
The eight research/pro-* heads are already ancestors of main.
The divergent scopes are Pell continued-fraction returns (web-A6.109),
odd power-free heights and polynomial models (web-E2.12),
prime residue-class templates (web-character-template-distance),
quadratic-order exponents (web-factorial-order-exponent),
factorial-polynomial Kummer relations (web-odd-kummer-rigidity),
distance-three diagonal collisions (web-gap-three-cubic-collision),
and Wilson squareclass/smooth-gap/power rank
(wilson-smooth-density-2026-12-13).
None reserves higher intersections of several factorial prime assignments.

Immediately before creation main remained at the stated base, this branch
and path were absent, and the open pull-request and issue lists were empty.
A post-push reservation recheck is required before mathematical development.

## First target and first gap

For a cell product Q dividing F, consider the k by k integer determinant
with row i equal to

(R_i, R_i^2, ..., R_i^(k-1), x_i).

The first proposed lemma is Q^k divisibility, obtained by eliminating the
first k-1 terms of the local Catalan expansion. This alone proves nothing
if the determinant vanishes. The next lemma must prove nonvanishing for
all independent real sign choices, uniformly in k, using the factorial
separation of the positive R_i. Neither lemma is asserted as established
in this reservation.

Even a successful result would constrain clusters only. An isolated
additional Brown index would remain possible. No classification or
new excluded individual index is claimed.
