# Final handoff — E7 factorial Frey curves and cubic/quartic fields

Date: 2026-12-11. Existing branch research/side-frey-two-isogeny-envelope.
This is the final research continuation requested by the owner. The
branch is left for review and integration, not merged into main.

## What this branch establishes

- E7.1–E7.3 (previously hostile-referee-reviewed, derived): the
  integral consecutive-root Frey curve has no odd-prime cyclic
  isogeny, and the whole rational isogeny class is its degree-two
  component. The earlier, independently reserved
  research/side-frey-two-isogeny-optimality supplies the exact
  component maximum (E3.20–E3.24). Its latest inspected head was
  5217f3b8e43cb1eb2a25d3ed95280c0777bb46db. Combining the reviewed
  statements makes the structural exponents 5/2, 11/4, 23/8
  full-class exponents on the respective larger-family strata,
  not just lower bounds from a selected chain. No additional
  Szpiro constant follows; do not import E3's numerical claims
  as unconditional. No duplication of its registry.
- E7.4 (computed): exact dual arithmetic checks of 511 parameters.
- E7.5–E7.8 (written, heuristic): universal sextic irreducibility,
  exact relative discriminant, S-class parity, full mod-3 image
  at Brown indices, and one-sided finite relation certificates.
- E7.9 (computed) and E7.10 (written, heuristic): exact parity
  certificate ranks at 8..12 and the explicit n=9 false positive.
- E7.11–E7.13 (written, heuristic): explicit S4 quartic at all
  n>=8 with field discriminant d^2*D(K), local decomposition,
  exact order index, full GL2(F3) on the entire prescribed-j
  fibre, and exact count 2^r_S-1 of admissible same-discriminant
  quartic fields. The n=9 counterexample persists for the count.
  E7.14 is the bounded dual polynomial computation; its
  supplemental maximal-order examples are one implementation only.

The final proof is in branches/E7-quartic-resolvent.md. The classical
quartic correspondence is from Cohen–Thorne (2015), Theorem 2.2
and Proposition 2.3, both read in the primary publisher's HTML.
The local sign-vector argument is supplied explicitly. The exact
distinguished field can be specified by a polynomial involving
only F=n! and F+1, with no factorization in its defining equation.

## Reproduction and verification

In this final session a third arithmetic implementation in the
connector's JavaScript execution environment replayed the 1,460
submitted earlier class-group relations from E7-cubic-sclass.json.
It independently rebuilt trial primes, factorial cube-free parts,
root labels, smooth norms, prime memberships and low-pivot binary
elimination; the counts/ranks agreed (82,82), (88,87), (70,70),
(624,624), (597,597), and the n=9 witness norm identity held.
This is a replay, not an independent search or a proof referee.

Final arithmetic run with Python and SymPy 1.14.0:

    python3 scripts/geometry/cubic_quartic_finalize.py > /tmp/E7-quartic-final-controls.json
    cmp /tmp/E7-quartic-final-controls.json docs/data/E7-quartic-final-controls.json

Symbolic polynomial checks and integer Bareiss resultant checks
passed for all 29 indices 4..32. The round_two maximal-order
routine passed the stated controls at 4,5,7,8,9 and the n=9
other quartic. It was not run to completion at n=10 (bounded
command timed out). No second maximal-order package was used.

SHA-256 of exact executed files:
- script: 9f0831d5fe84ec8290fcba628f7b17730231dbeb8f22b10d5adba1f8e75b5a58
- output: 5ac6c4c0ae632cc68cb1e5c7cb3f2d9b78b453f8dc5daaf911bf46fb0d16aa2c

No independent hostile referee or subagent tool is accessible in
this session. The new deductions were self-audited for norm sign,
nontrivial Kummer class, all small primes including 2 and 3,
quartic transitivity, local algebra in both directions, and
field-versus-polynomial discriminant. The independent referee
status of the earlier E7.1–E7.3 is preserved, not inherited by
the new claims. Lean, Lake, Sage and PARI/GP were absent in the
current container; the external workspace AGENTS.md and math
rules were also absent. FreyQuarticResolvent.lean is a standalone
unbuilt auxiliary algebra draft. No full repository build,
SQLite verification in a checkout, Lean build or axiom audit
is claimed for this final continuation. Claim registration is
via the authenticated GitHub connector, preserving existing
rows, checking the rendered index and reading back the files.

## Remaining obstruction and explicit stopping condition

This branch is complete as a side investigation. No proof of the
original conjecture or extension of its certified index frontier
has been obtained. The class-group quotient need not vanish:
n=9 is a genuine false positive. Specifying H_n without factoring
F+1 is not equivalent to computing its maximal order efficiently.
The equality D(H_n)=D(K_n) is an exact equivalence but is not a
uniform exclusion argument.

An effective next problem for a separate researcher is to
force a nontrivial relative discriminant for the distinguished
norm-square Kummer extension at every n>=8, using a theorem
on this special pure cubic family or explicit controlled
small-prime class characters. Proving r_S=0 on an unbounded
subfamily would exclude those indices, but cannot be asserted
for all n. Standard class-field correspondences and a finite
relation certificate do not give a new uniform estimate. The
alternative full isogeny-class discriminant maximum still
requires a justified numerical inequality. Do not equate any
ordinary or announced abc hypothesis with an unprovided small
Szpiro constant. No further work is scheduled.

## Registry and digest checks

The final registry adds four claims (E7.11–14), eight dependencies,
one computation record and seven source records. All inherited rows
remain identical under exact parsing; the previous index was reproduced
exactly from those rows before rendering the new one. The prior E7
continuation left the top and E-node digests oversized (4120 and 3202
UTF-8 bytes). This final registration compresses their E7 entries while
preserving the substantive detail in ai/E7.md. Final sizes: 4090 bytes
(top), 3032 (E), 2937 (E7), within the repository limits.
These are scoped registry and digest checks, not a full checkout audit.
