# Finite checks of the Brown packing lemmas

The finite calculations here are regression evidence for the separate
all-range proofs. They do not prove an asymptotic count or enlarge a Brown
search interval.

### C5.47 Independent exact synthetic packing replay

Plain statement: Two separately written implementations agree on 2,634
admissible weighted sign families and 5,268 error choices obtained from all
subsets of all sign rows with zero through three residual coordinates and
each positive coordinate weight in $\lbrace1,2,3\rbrace$. They also agree on the
nine balanced parity equality constructions for $K=2,\ldots,10$, and on
171 rational sharp-cap parameter choices, including zero residual or aligned
weight. All claimed inequalities in this finite scope hold.

Proof idea: `scripts/analytic/check_sign_packing.py` computes weighted inner
products, coordinate-sum norms and parity bounds using exact rational
arithmetic. Independently, `scripts/analytic/verify_brown_packing.py` computes
disagreement counts and the same identities using a separately written
checker. Its broader independent enumeration was completed before the first
source was read. Only afterward was a comparison adapter added for the shared
scope reported above. The adapter is explicitly identified in the JSON record.

The independent program additionally checks 96,525 sign families, 8,472 signed
quadratic pairs in the stated finite box, 76 degenerate cases, all orientations
of the known Brown indices 4,5,7, and local polynomial/Vandermonde examples.
Those are supplementary one-program diagnostics, not part of this two-program
computed claim. The first program's Decimal block diagnostics are likewise
separate from its exact rational packing checks. Neither program is a large
Brown search.

Reproduce from the repository root:

```sh
python3 scripts/analytic/check_sign_packing.py
python3 scripts/analytic/verify_brown_packing.py --compare scripts/analytic/check_sign_packing.py
```

The retained outputs are
`docs/research/brown-packing-2026-12-10/packing-check-results.json` and
`docs/research/brown-packing-2026-12-10/independent-replay.json`.
The verification note gives exact output hashes and the commands used for
their replay. No inference to untested inputs is made from these files.
