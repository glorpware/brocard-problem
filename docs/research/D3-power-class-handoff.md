# Handoff: simultaneous power-class obstruction

Date: 2026-12-11. Existing research branch: research/side-pade-triple-cutoff.
Parent of continuation: fc56701abc695a8014424282b025f48a627b82dd.
Reservation: 56469c269ec29c3b0564c36b2e711a4e3afa8876.
Proof and code: fccb41c15d33561febc47e50a89782b5af135434.

D3.29–D3.32 are unconditional written proofs, kept heuristic pending independent review. D3.33 is computed. No review tool or pinned Lean toolchain is available; no review record or formalization is fabricated. The standalone PairedSquareProductDraft.lean only states the elementary product identity. The full repository gate and index generator were not run in this environment. The index entries and count were updated from the exact added claim rows; scoped consistency checks are recorded, not a claim of a full database/Lean gate.

Reproduce the finite checks from the repository root:

```sh
python scripts/analysis/verify_power_classes.py > /tmp/power-classes.json
cmp /tmp/power-classes.json docs/data/D3-power-class-checks.json
````

Executed under Python 3.13.5. Script SHA256: 214cb8252b6e34a6b86cff6d1eba67a12ff5f01a086bbd03c92dfd02102a3f3e. Output SHA256: d39f68c23ef65237ace0781ed4eafb5d5a62b313771c963e97640039235df4f6. Read-back Git blob IDs matched the locally computed Git blob IDs for both files (8b3229187a9093352abca4a2b3056c3b949aa396 and e44142e31e0098573cf37ac23f4bbd7d2220bc2a respectively).

Immediately before registration we fetched all other live branch claims.sql files (including main), checked the exact D3.29–D3.33 claim IDs, and found no collisions. Parallel C6/C7 counting branches were inspected; their much stronger cubic-log counting bounds are distinct from this rank obstruction. Do not duplicate their registration. Main is not changed. The previous branch's reviewed D3.26–D3.28 records are preserved.

Most important open question: can joint power-class independence be used to force nontrivial rank specifically on a hypothetical isolated Brown index, rather than only on a collection of indices? The current bound is compatible with a single square and a sparse infinite solution set. The earlier uniform short-module height conjecture D3.25 is not resolved by this different route.
