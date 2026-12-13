# Distance-three Brown pairs and a cubic collision of diagonal factors

**AI mathematical work pending review.** Author/model: gpt-6-pro-web.
Date: 13 December 2026. This is a reservation and research manuscript.
The Brocard–Ramanujan conjecture remains open.

## Reservation, question, method and scope

- New-direction key: **gap-three-cubic-collision**.
- Branch: research/web-gap-three-cubic-collision.
- Sole edited manuscript: docs/research/web-gap-three-cubic-collision.md.
- Base: live main at 5cd33a380926705e083a3addbebe7515b05ac389.
- Question: for hypothetical Brown indices n and n+3, what exactly obstructs
  coprimality of the four-cell diagonal factors in C5.52, and can the
  obstruction be confined by the cubic t^3-t-1 of discriminant -23?
- Method: prove exact gcd and valuation identities first; retain the full
  factorial divisibility; interpret any surviving common divisor by a
  cubic norm and, if useful, an elliptic twist. Separate identities,
  exclusion criteria and unproved uniform claims.
- Scope: pure written mathematics. No Lean, research code, experiments,
  numerical enumeration or counterexample searches. No edits to shared
  indexes, claims, instructions or other manuscripts.
- Existing inputs to inspect and reprove as needed: C5.52 (four cells),
  C5.78 (coprimality in the smaller multiplier range), C5.50–55
  (gap-three restrictions). This manuscript does not claim those inputs
  as new, and does not extend their hypotheses silently.
- Ordinary abc and the project's announced standing hypotheses will be
  named explicitly if used; no use is currently planned.

## Coordination at reservation

Read AGENTS.md, README.md, ai/DIGEST.md and ai/P.md on live main.
The referenced local ~/workspace/AGENTS.md and
~/workspace/rules/mathematics.md were unavailable at the inspected local
paths; their contents were not inferred. The user's pure-mathematics
and single-manuscript instructions govern this work.

Inspected all live research branch scopes and the open PR/issue lists.
The eight research/pro-* branches are already ancestors of main.
The divergent scopes are continued-fraction returns (web-A6.109),
odd power-free heights and Shabat constructions (web-E2.12),
prime residue-class templates (web-character-template-distance),
quadratic-order exponents (web-factorial-order-exponent),
factorial-polynomial Kummer relations (web-odd-kummer-rigidity),
and Wilson squareclass/smooth-gap/power-rank questions
(wilson-smooth-density-2026-12-13). The present distance-three
diagonal-collision question is distinct from these scopes.

Immediately before creation, main still had the stated tip, the proposed
branch and manuscript were absent, and there were no open PRs or issues.
Reservations will be rechecked after this commit and before handoff.

## Initial mathematical target — not yet a proved result

Suppose x^2=n!+1 and y^2=R n!+1, where
R=(n+1)(n+2)(n+3). Put t=n+2, so R-1=t^3-t-1.
C5.52 supplies positive diagonal factors k,l with kl=R-1.
The first target is the exact identity

gcd(k,l)=gcd(x,y).

If it holds, every prime in this gcd exceeds n, while its square divides
t^3-t-1. The cubic size should confine the collision to at most one large
prime. All boundary cases, valuations and exceptions remain to be proved.

## First gap and next lemma

The first gap is an exact prime-by-prime proof of the displayed gcd
identity; common prime support is insufficient. The next lemma should
classify its possible size at distance three and give a reversible
arithmetic description of the surviving case.

Even a complete classification of this obstruction would constrain
pairs only. It would leave an isolated fourth Brown index possible.
No conjecture classification, new excluded index, computational
verification or human review is claimed.
