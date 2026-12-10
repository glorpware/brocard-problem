# R3 binary interval certificates — final research handoff

This handoff records the research branch at its published tip. The [evening integration review](evening-integration-2026-12-10.md) gives the subsequent proof reviews, build results and corrections.

Date: 2026-12-10. Branch: research/r3-binary-interval-certificates.
Base: fbbc55d9492c906d889f8704c818c675826cd9e4.
Last exploration commit audited: 1bdcdc03bbb7a36d6e305c23a5d24ee63198aad6.
This closeout records verification, a bounded diagnostic on the remaining
contraction stalls, and the final frontier. It is not a proof of the
Brocard–Ramanujan conjecture. The branch is intentionally not merged into main.

## Principal results and evidence

- R3.40–43: exact binary dual-support criterion, strict separation from
  all-short-vector tests at M(50,17), exact endpoint 66, and 12 recurring
  finite certificates covering 50–167. R3.40 retains its earlier derived
  status; R3.41 is computed.
- R3.44–50: scalar CRT multipliers, scale-free signed forms, rank-deficient
  certificates, mass-weighted geometry, and a conditional uniform
  shortest-vector separation under ordinary abc. R3.45 extends the internal
  large interval to 110064; R3.47 and R3.49 are finite exact separations.
- R3.51–58: anchor-independent balanced rounding and monotone contraction
  from exchange equalities, exact scale transport and dual nearest-plane
  discovery, a generic fixed-delta LLL gap obstruction, and a direct
  ordinary-abc centered-distance gap. R3.53's 401-prefix census has 390
  complete contractions and 11 initial stalls. R3.55 certifies 100001–110142
  with one 1287-bit multiplier, contracting all 109 blocks. All three
  exact methods reject 110143 for that multiplier. The fixed-prefix least
  root at this large modulus has not been determined.
- R3.59: closeout diagnostic on all 11 stalls. Complete signed forms plus
  binary kernel reconstruction leave no nonzero binary point at
  M(45,29), endpoint 66. In the other ten cases, all remaining binary
  points have reconstructed height outside the allowed interval. Two
  exact methods agree. This computation is deliberately bounded and
  exponential in its free bits; it is not a uniform discovery result.

This specific R3 multiplier certifies 100001–110142, extending R3.23 by 142 indices. P4 covers the preceding indices in Lean. An independent project computation, U3.9, already certifies every index from 4 through 1000000 using prime witnesses. The published search through
10^9 is larger; no extension of that published search is claimed.
E1.43 remains a separate announced and unproved project hypothesis.
The new asymptotic geometric statements require only ordinary abc.

Main research notes:
[initial binary interval certificates](../../branches/R-binary-interval-certificates.md),
[scale-free/weighted extension](../../branches/R-binary-interval-depth.md),
[balanced contraction and closeout diagnostic](../../branches/R-binary-contraction.md).

## Closeout replay and metadata audit

A fresh execution environment had Python 3.13.5 and Node.js 22.16.0.
Native Git could not resolve github.com; authenticated access was through
the GitHub connector. The full repository was not reconstructed. The
committed contraction verifier and large/deep certificate JSONs were
reconstructed byte for byte from the connector and checked with git
hash-object before replaying or checking them:

- prefix_contraction.py: 81399551810442444c97213363b3dbfbf6b61031.
  Its full --scan command passed in 4.8504 s, agreeing with the committed
  results on every displayed exact field, all 401 cases, both examples,
  the eleven stalls, and known-solution and corruption controls.
- r3-contraction-large.json: 10f37f7801754d026c2b4dba99b9ba055c56ac9d.
  The committed contraction verifier accepted the 109→1 proof and
  rejected the successor. Separate integer-residue and normalized
  rational-residue calculations reproduced the same exact height bound
  (842945 bits) and strict endpoint comparison.
- r3-deep-certificates.json: 0fa657012305b4c331ff8bb5ce50cda4c1b61cca.
  Fresh independent calculations reproduced both earlier multiplier
  endpoint comparisons (50–65 and 100001–110064), and the weighted
  Gram–Schmidt lower bound 17396544/4667 > 3424 with covolume and
  membership checks and actual old nonbinary norm 22.
- The 15 small matrix files were fetched directly from the audited Git
  tree, and independently checked in exact BigInt arithmetic (membership,
  Gram determinants, covolume, scaled inverse and strict support).
  The 50–64 coarse box and 50–66 signed test passed; 50–67 was
  inconclusive, as expected. All 12 recurring-family matrices passed.
  The original 109-dimensional R3.23 basis passed the independently
  recomputed Gram bound 945511366 > 3133.
- R3.59 was executed in Python from the byte-verified contraction verifier
  and the replayed stall list. Its source and result blobs are
  df5bd0b80a61bc7f819b38bf6e32815fd6e2f0d0 and
  8139f686ffbd7fb1f816c9702731ddcd8a88db99. Reproduction from the
  archived census is equivalent; timings are not evidence.

At the audited parent, a connector-based metadata reconstruction parsed
all 1216 claims, 175 computations, 1363 dependencies, 1236 sources and
397 reviews; checked references, evidence required by status, branch and
Lean file presence/ownership, digest constraints, and regenerated the
entire INDEX.md and Lean import/audit lists with exact matches. All
1197 original claim rows, 169 computation rows, 1330 dependency rows,
1196 source rows and 392 review rows from the base were preserved.
No discrepancies were found. R3.59 is an additive computed entry, with
two methods and explicitly stated finite scope. All three earlier Lean
drafts remain drafts. No separate hostile-referee pass was available in
the latest continuations: written proofs remain heuristic where required.

The closeout reread Granville, *ABC Allows Us to Count Squarefrees*,
IMRN 1998(19), pp. 994–995, Theorem 5 and Corollary 1, using the author
PDF https://dms.umontreal.ca/~andrew/PDF/polysq3.pdf. The polynomial
radical bound invoked in R3.48 has exactly the required fixed-polynomial,
fixed-epsilon scope. This is a source/argument check, not an independent
formal proof audit. R3.57 avoids this polynomial input by using ordinary
adjacent-integer abc directly.

## Reproduction from a complete checkout

Standard-library Python:

~~~sh
python3 -I scripts/arithmetic/check_binary_prefix_controls.py --regenerate --baseline
python3 -I scripts/arithmetic/prefix_deep_certificates.py
python3 -I scripts/arithmetic/prefix_contraction.py --scan
python3 -I scripts/arithmetic/check_contraction_large.py
python3 -I scripts/arithmetic/check_contraction_stalls.py
python3 -I scripts/check.py
~~~

The first two full Python suites and the full repository checker were not
rerun in this closeout; the fresh scoped checks are described above. The
discovery CLI can optionally be replayed with Node.js >=20:
node scripts/arithmetic/discover_contraction_multiplier.mjs
docs/data/r3-prefix-basis-100001-110000.json (one command). Its floating-point
reduction is discovery only. No final CLI replay is claimed.
The pinned Lean/Lake/Mathlib toolchain and the shared ~/workspace rules
are absent here. Consequently no new Lean build, axiom audit, or pinned
lint/type-check execution is asserted. The checked-in evidence/registry
rules and available project instructions were followed.

## What should and should not be pursued next

The certificate methods and finite examples are in a reproducible state.
There is no uniform effective endpoint or guarantee of short multiplier
discovery, no unconditional finiteness proof, and no new formalized claim.
Do not attempt to overcome the generic fixed-delta LLL bound by making
the existing weighted shortest-vector gap exponential in dimension:
explicit prime-block period vectors obstruct that route (R3.56).
Contraction is not complete (R3.53), and the complete linear-form
system can have many binary survivors (R3.59). Useful follow-up targets
are integer consequences across different multipliers, effective
coefficient-sensitive certificates, and an actual uniform structural
existence result. Finite enumeration and the ordinary-abc conditional
gaps must not be conflated with those targets.

The branch is ready for owner review and selective integration. Leave
main untouched and retain the complete evidence history.
