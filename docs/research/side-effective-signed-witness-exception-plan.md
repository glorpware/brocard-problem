# Side research reservation: effective signed witnesses and one exception

Date: 2026-12-10. Base: main at 1b9187c444631a7887f18b80a284ffe490832830.
Branch: research/side-effective-signed-witness-exception.

## Exact question and payoff

Audit and, if valid, prove the proposed A10.92 implication: for fixed positive epsilon,
can Pollack's length-four detector for the simultaneous signs of c-1 and c+1 be made
effective outside at most one positive fundamental discriminant, by replacing only
the lower bound for L(1, chi_(c^2-1)) with Tatuzawa's bound? For c=-p-1 with p odd prime,
does this leave at most one exceptional prime parameter beyond an effective threshold?

The payoff is to turn the existing ineffective signed-window tail into an effective
reduction with an explicitly described exceptional Pell family; it would settle an
existing obstruction rather than assert the exact Brocard classification.

Closest claims: A10.87 (Pollack), A10.88-90 (signed witnesses and windows),
A10.91 (Tatuzawa), A10.92 (unreviewed effectivity proposal), A10.95
(nonsquarefree companion exclusion), B3.15 (GRH, not intended as an input).
The first test is a line-by-line audit of Pollack Proposition 3.3, Lemma 3.4 and
Section 4, checking every ineffective dependency and every exponent in A10.92.
Independently test the prime-to-discriminant injectivity and exceptional Pell
count by exact integer arithmetic, including small and nonsquarefree companions.

## Coordination and deliverables

The six pre-existing plans and the newly appeared exponent-capacity-sharpness plan
were inspected via independent read-only scouting. Their scopes concern rational
isogenies, smooth or rough support, Pell dilation, Pade triples and exponent capacity.
None reserves this character-bound effectivity problem. No claim IDs are registered
yet; recheck all active branches immediately before selecting IDs.

Deliver a proof or precise failure note, primary-source audit, reproducible exact
checks, an independent hostile review, claim/digest updates and Lean source for an
appropriate elementary bridge if useful. Preserve counterexamples and failed steps.
A numerical tail is a separate deliverable: do not label a computable but unevaluated
constant as an explicit numerical cutoff.

## Environment and scope

The referenced external ~/workspace/AGENTS.md and ~/workspace/rules/mathematics.md
are absent in this environment. Follow the available project rules and source-of-truth
database conventions. Authenticated GitHub reads and writes are available; command-line
Git has no credentials, so use the GitHub interface to publish and verify remote heads,
with an isolated local working copy from the stated base. The pinned Lean 4.24.0
toolchain is not installed; do not claim a build or formalized status without one.
No paid services or costly computations. Keep main unchanged.
