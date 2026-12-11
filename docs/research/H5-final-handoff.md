# H5 final research handoff — exponent capacity, exact gaps, and packing

Date: 2026-12-11. Dedicated branch research/side-exponent-capacity-sharpness.
Original main base 1b9187c444631a7887f18b80a284ffe490832830.
Final continuation parent e38100f72a20f336b561b87b6127c6e54a06dfd8.
The branch is finalized as a research deliverable, not merged and not a
proof of the full Brocard–Ramanujan conjecture.

## Results and review status

1. **Previously registered, independently AI-reviewed H5.8–13**:
   [original proof](H5-sharp-capacity-proof.md),
   [original detailed handoff](H5-sharp-capacity-handoff.md).
   For n>=10^9, any Brown solution's odd normalized neighbor has
   K_odd>.924 sqrt(n), even normalized neighbor K_odd>.462 sqrt(n).
   With the published finite search input P2.1, the 29220-free neighbor
   and 14610-free odd-part restrictions classify the known pairs.
   The optimal leading capacity constants are
   exp(1/2-gamma) and half of it. Explicit nonconsecutive coprime
   splits attain them and relative balance tends to one. This
   establishes a limit of capacity/relative-balance arguments.
   H5.8,10,11,12 are derived; H5.9,13 computed. Prior reviews and
   certificate files are preserved. No human or Lean review is implied.

2. **Unregistered candidate UGC1–5**, committed at e38100f:
   [signed-gap continuation](H5-unit-gap-continuation.md).
   For eligible-block product E, complement A, omitted cofactor z,
   exact signed gap g satisfies E=A z^2+gz. Adequate forced moduli
   recover gz, and gcd with N recovers z. For caps 1.2 sqrt(n)
   on the odd or .6 sqrt(n) on the even factor, n>=2*10^9, both
   full 3- and 5-blocks dominate the budget H=2^floor(n/5).
   Unequal signed remainders exclude every such capped split
   with gap <=H. Exact finite two-method evidence through 5000
   excludes all those capped splits for 8..5000. The earlier
   candidate proof also gives O(log X) counts for fixed sublinear
   power caps at unit gap and a limiting ratio 2 at square-root
   scale (explicit ratio >1.7 for the stated caps and onset).

3. **Unregistered candidate GP1–6, final continuation**:
   [full final proof, exact scope and audit](H5-gap-packing-final.md).
   Count individual unordered coprime splits N_n=u*v, not just
   indices, with v>u and v-u<=H(n). All such splits, without
   exponent caps, have cumulative count O_lambda(log^3 X) for
   H(n)=exp(lambda n), lambda fixed. An explicit wide-gap window
   bound holds for 2^floor(n/5). At
   H(n)=exp(n/2*(log log n+nu log log log n)), fixed nu<1,
   the count is exp(O_nu(log X/(log log X)^(1-nu)))=X^{o(1)}.
   At nu=1 with the additional constant 2c inside the parentheses,
   the upper counting exponent is (log 2) exp(gamma+2c).
   These are density-one lower gap conclusions, not eventual
   exclusion. The primitive projective determinant extends the
   UGC3 separation to variable gaps bounded by
   exp(alpha*n*log n+O(n)), alpha<1/2: for fixed exponent cap
   C n^eta, eta>=1/2, limiting lower ratio is
   (1.5-eta-alpha)/eta. At square-root scale it is 2-2alpha.
   The capped family has O(log X) count whenever this ratio is
   >1 or 2alpha<1-eta. At eta<1/2 it is eventually empty.
   Finally, an arbitrary-depth nonfactorial family passes all
   adequate forced signed-modulus checks yet fails the final
   exact identity, even with relative balance tending to one.
   It does not refute a factorial-specific residue theorem.

The final projective work overlaps the parallel r2 general binary-form
candidate; its note and the other C6 refinements were inspected and
credited in the final proof. The primitive individual-split count,
critical moving-prefix endpoint and extension of the H5 cap geometry
are the focus here. No claim of publication priority or improved
unrestricted unit-gap counting order is made.

All three phases are unconditional. New candidate proofs are
author-audited only, not registered derived/formalized claims.
Independent reviewer tooling was unavailable in the two continuation
sessions; the initial H5.8–13 review evidence remains intact. No
promotion by association with the earlier review. The claims database
and generated index are preserved. Use a fresh active-ID check and
the project tooling after obtaining independent review.

## Evidence and reproduction

Initial certificate commands and provenance remain in the original
handoff. The UGC report and producer are
docs/data/sharp-exponent-capacity/unit-gap-5000.json and
scripts/arithmetic/sharp_capacity_unit_gap.py. Their earlier reported
execution was not rerun as part of this final phase.

New GP exact computations ran twice with byte-identical output:

    python3 scripts/arithmetic/sharp_capacity_gap_packing.py > /tmp/gap-packing.json
    cmp /tmp/gap-packing.json docs/data/sharp-exponent-capacity/gap-packing.json

The wide scan enumerates 877898 unordered splits at 4..63 and is
cross-checked by an odd-factor meet-in-the-middle exact bracket.
Only three unit-gap hits survive the wide budget. The determinant
audit has 1416244 oriented comparisons (155572 at the same index);
the packing audit has 206 windows, 462 pair checks and 247 synthetic
sign systems. Twenty-five arbitrary-depth nonfactorial false survivors
are checked. Exact source/report hashes are in the final proof.
Finite evidence supports only its stated cases, not an extrapolation.

Source for GP4/5: Axler, Integers 24 (2024), A34, pp.3,5, rendered
primary pages inspected. Prior H5 source audits remain in place.
No new finite Brocard search frontier or original-paper priority is
claimed.

Three standalone Lean drafts remain unbuilt:
lean/SharpExponentCapacityDraft.lean,
lean/SharpCapacityUnitGapDraft.lean,
lean/SharpCapacityGapPackingDraft.lean.
No Lean/Lake or pinned Mathlib cache was available in the final
environment, and the external workspace instructions were absent.
No full build, full historical suite or axiom audit was performed.
The final note contains the new algebraic proof attempt, not an
analytic formalization.

## Integration and remaining open problem

The final research tree is published only on this branch, using the
authenticated Git data API and a non-forced expected-head update.
Main and all other branches are preserved; the exact final commit
and readback are reported in the conversation. The final commit
cannot truthfully contain its own hash or a preemptive verification
receipt.

The central open problem is unchanged: establish an obstruction at
an **isolated** large factorial index. In the capped family the
concrete target is the actual eligible product E modulo the full
forced 3- and 5-powers (or other suitable forced primes). Signed
agreement and cofactor recovery alone are insufficient in abstract
block data; the last identity is essential. No unconditional
pointwise residue-distribution law or proof of eventual rejection
has been found. Counting bounds, including the new density-one
large-gap bound, allow an infinite sufficiently sparse exceptional
set. Even eliminating the square-root-capped family would leave
solutions with small odd primes on both normalized sides and
therefore linear-order exponents on both.

Recommended integration action: separately hostile-review GP1–6
and UGC1–5 (particularly the endpoint quantifiers and explicit
uniform inequalities), run the pinned Lean and full checker in the
complete workspace, register only claims passing the appropriate
evidence gates, and reconcile shared C6 results with the parallel
branches. This research session ends here; it does not promise a
future proof or further unattended work.
