# Registration audit: H5.8–H5.13

Date: 2026-12-10. Reviewer: OpenAI ChatGPT, independent agent
`/root/independent_certificate`.

## Outcome

The mathematical translations, numerical endpoints, evidence statuses,
dependencies and review scopes pass this audit. **One wording correction is
required before the final registration pass:** the standalone H5.12 database
statement must explicitly say that delta=0 denotes an **odd** selected factor
and delta=1 an **even** selected factor, and that the converse factor has that
same prescribed parity. These flags do not denote the residue of u modulo 2.

The branch note already gives the correct mapping. The parent has agreed to
clarify the database statement and perform the final read-back. This note
does not claim that later wording has already been checked by this reviewer.

## Objects inspected

- Complete `branches/H-sharp-exponent-capacity.md`.
- The H5.8–H5.13 rows in `claims.sqlite3`, including their source,
  dependency, review and computation rows.
- The corresponding finite prime-sum, scalar-margin and balanced-split
  reports, and their code/review locators.
- The canonical proof hash, which remains
  `eed6b5e678d430b53c6778dc0e484bd925d3832441edcd060cee60d353e9b8fd`.

No proof, claim or repository file was modified during this audit. This was
a registration audit, not another execution of the expensive computations.

## Per-claim checks

| Claim | Audit result |
|---|---|
| H5.8 | The strict uniform prime-sum inequality follows from the stronger strict finite certificate and the strict analytic tail. Dependence on H5.9 is recorded; published inputs are identified. `derived` matches the proof review. |
| H5.9 | The 256,726 primes, 253,089 endpoint checks, 19,615 layer profiles, range and out-of-domain example agree with the reports. `computed` correctly distinguishes bounded exact arithmetic from an infinite theorem or new Brocard search. |
| H5.10 | Constants 231/250 and 231/500, strict inequalities, normalization and the full range n>=10^9 match the reviewed proof. Dependency on H5.8 is correct. |
| H5.11 | The integer bounds 29,220 and 14,610 have the correct rounding. The k-free convention uses exponents strictly less than k. The full classification records H5.10, P1 and P2.1, and does not use the reported 10^15 range. |
| H5.12 | With the required explicit parity mapping, the statement matches the proof: separate parity constructions for every sufficiently large n, nonconsecutivity, relative limits, the exact exponent limit, and a fixed-c converse. No numerical onset is implied. Its self-contained asymptotic proof does not require the finite H5.9 certificate as a dependency. |
| H5.13 | The six construction cases, twelve factor pairs, maxima (121,55), (153,74), (320,155), five rejected corruptions and exact-valuation boundary qualification match the recorded replay report. `computed` is appropriate; the finite examples are not offered as proof of the asymptotic theorem. |

## Evidence and scope checks

The primary-source rows do not claim a fresh reading of the full original
Berndt–Galway paper: its new source row has `opened=0` and its role is the
already accepted P2.1 input. The source and review metadata state that the
historical search was not rerun. The second referee's pass is restricted to
Part III and discloses that the referee authored Part I. My complete written
proof pass retains its own stated scope and canonical hash.

None of the six claims is marked `formalized`; their Lean fields are empty.
The branch correctly describes the separate Lean source as an unbuilt draft.
The computation metadata distinguishes producer and independent verifier
methods, and the reports retain their exact finite domains. I found no
claim of a Lean build, axiom audit, broader search, unrestricted Brocard
classification, or simultaneous odd-exponent cap on both sides.

Adding spacing and explicit script-source locators is editorial and does not
change this assessment. The final H5.12 wording correction is the only
outstanding registration condition identified by this audit.

## Root final read-back

The root researcher read the final H5.12 database statement after the edit. It explicitly maps delta=0 to an odd selected factor and delta=1 to an even selected factor, says these are not residues modulo 2, and restricts the converse to a factor of that prescribed parity. The required clarification is present. The canonical proof was not changed. This closes the sole registration condition above.
