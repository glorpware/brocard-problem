# R1 continuation research record — 2026-12-09

Parent: 55e49e8347db143f51551d74547a7d47cdb34fc2, branch
research/R1-polynomial-local-blindness. This is a continuation of the
reserved branch, not a new branch. The inspected remote head was unchanged.
Other remote branch names were inspected; A9 square-cofactor packing,
E6 elliptic denominators, R3 root transport, abc-radical-gap, and other
named branches are distinct from the selected R1 continuation. No claim
about unpublished work is made.

Read the existing R1 proof, claims registry, evidence record, and the
rendering/checker code through the authorized connector. The previous local
checkout is not mounted in this execution environment; the referenced
workspace instructions and pinned Lean/Mathlib are unavailable. There is
no subagent facility in this run. Thus the full project checks and
independent hostile-referee review were not repeated; no such result is
claimed. Main is not modified. The new written proofs stay heuristic,
the finite two-method scan is computed, and the auxiliary Lean source
is draft. All results are unconditional.

Results R1.18–R1.22 are recorded in branches/R-index-dependent-probes.md.
The scan was actually executed twice in the JavaScript execution
environment (the second run is the committed implementation).
It compares exact valuation criteria with direct square and root residue
enumeration. All 20,618 prime-level comparisons agree. For n=12..24
the least failing scanned endpoint root is q_n. The JSON output is
recorded without extrapolating the finite domain. No new Python tests
or Lean build are claimed.

The claims SQL additions preserve table groups and primary-key order.
The index is generated from the updated SQL claim rows using the
existing render.py formatting/tree traversal port, first checking that
the generated baseline matches INDEX.md byte for byte. This is a
targeted consistency check, not a full invocation of scripts/check.py.
The aggregate Lean imports and audits are unchanged.

Reproduce: node scripts/unit_shift/affine_general_scan.mjs
Compare against docs/certificates/r1-affine-general.json.
For the next independent reviewer: check the dyadic induction and
exception (3,2), the high-valuation perturbation and square-free
reduction, and preservation of the Jacobian determinant valuation
during Newton iteration. Run the pinned project build and audit
before any promotion to formalized. No stronger abc assumption is used.
