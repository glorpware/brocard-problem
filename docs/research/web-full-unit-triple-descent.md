# Cubic descent for triples in a full unit-residue fiber

## Reservation, scope, and evidence

- Date: 14 December 2026.
- Author/model attribution: gpt-6-pro-web (AI).
- Branch: research/web-full-unit-triple-descent.
- Sole edited file: docs/research/web-full-unit-triple-descent.md.
- Base: live main at [b8e880e8832e69f9c555d469284b6b92043a58f6](https://github.com/glorpware/brocard-problem/commit/b8e880e8832e69f9c555d469284b6b92043a58f6).
- Primary question: new structural direction **full-unit-triple-descent**, addressing open question K125 and the fixed-constant-product extension K128.
- Background, not new claims: A4.18 and A4.24--A4.36.
- Status: **AI mathematical work pending independent review**. This initial commit reserves a question and proves no new claim.

### Precise question

Let pairwise coprime integer blocks F_i>1 have product N. A binary assignment y gives
b=product F_i^{y_i}, a=N/b, and, at each block, the unit residue
Phi_i(y)=b mod F_i if y_i=0, and Phi_i(y)=-a^{-1} mod F_i if y_i=1.
Can three distinct assignments have the same full tuple Phi(y)?
If this cannot yet be excluded, what additional algebraic restriction does the
existence of the actual middle assignment impose on the exceptional cubic
descent of A4.31--A4.35?

### Method

Study the exact cyclic sums, rational quadratic for the middle ratios,
discriminant-square condition, and cubic quotient descent. Seek a
self-contained necessity theorem or exclusion of a precisely specified
subfamily, with hypotheses and the first remaining gap stated explicitly.
Investigate whether these data admit a useful interpretation through
integral points or birational mutations. Any external theorem actually used
will be checked against its primary source.

### Link and limits for Brocard

A Brown solution n!+1=m^2 yields the coprime consecutive factors
a=(m-1)/2 and b=(m+1)/2 of n!/4. Complete prime-power blocks lie on
one side. Full unit targets therefore retain their complete valuations.
The special all-one target relevant to Brocard already has at most two
assignments, one empty. Improving the general three-assignment bound would
be a structural result and would **not by itself exclude another Brown
index**. The manuscript will not present it as a classification proof.

### Boundaries and hypotheses

No Lean, research code, experiments, numerical enumeration, or
counterexample searches. No changes to the claims registry, shared indexes,
or other manuscripts. No merge, rebase, deletion, or force push.
The existing broader scopes in Pell orders, Wilson ranks, residual Frey
conductors, Selmer groups, division fields, modular degree, joint support,
factoradic digits, and distinct-index intersection determinants remain
with their current reservations.

No ordinary abc or announced hypothesis is needed for the initial algebraic
question. If a conditional result is used later, its precise assumption
and dependencies will be explicit. The accessible AGENTS.md was read;
the referenced parent files ~/workspace/AGENTS.md and
~/workspace/rules/mathematics.md (also checked at /workspace) were absent.
Their contents were not inferred. The user's pure-mathematics and
sole-manuscript instructions govern this work.

### Coordination before creation

Read AGENTS.md, README.md, ai/DIGEST.md, ai/P.md, the December 14 integration,
the proof tree, the A4 assignment note and its triple/descent proofs.
Inspected the live list of 22 research branches; parallel read-only audits
examined all eight PRO manuscripts, the Wilson handoff and nine earlier
web manuscripts. The four newer Frey/joint-support manuscripts were also
inspected. No competing reservation for arbitrary full-unit-fiber cubic
descent was found. GitHub returned no open PRs. The branch name was absent
immediately before creation. Reservations will be rechecked after this
commit and before the final push.

## Work in progress

The first obligation is to derive the exact algebraic reduction without
discarding the middle word's integrality or its block assignments.
No conclusion about existence or impossibility of triples is asserted
in this reservation.
