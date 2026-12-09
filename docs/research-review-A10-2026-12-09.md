# A10 exceptional-prime research review — 2026-12-09

**Final-round update:** this report preserves the first round's mathematical
and computational record. The later integrated build and both axiom audits
passed, so A10.23–A10.25 and A10.31 are now `formalized`. The earlier
environment blocker and original `derived`/`draft` states below are
historical. See the [final-round report](research-review-A10-final-round-2026-12-09.md)
for the resolved verification gate, the five exact formal statements,
and the additional A10.32–A10.38 results.

## Scope and result

This research run develops the empty branch
`research/A10-exceptional-prime-lifting`, created from main at
`0beec2ff74de5e0f64bf13c4c7ae82ad1dd7e87d`. The owner requested the full
research and the use of subagents. The branch does not modify main.

The outcome is a complete local classification of the exceptional-prime
quartic arising when a square lies close below a hypothetical Brocard root.
It includes singular candidates, the exact first failing prime-power modulus,
equal finite images and fiber cardinalities with a quadratic equation, and
exact counts of admissible coefficient residues. These results are
unconditional. Ordinary abc remains the repository's standing hypothesis,
but no new result in this branch uses it.

The finite experiment reproduces the older A10.21 counts and extends the
comparison through 100000. It also checks the full existing A10.1 prime
obstruction. All candidates already have such an obstruction, so the
experiment yields no improved finite exclusion range. The local theorem
explains why further nonsingular lifting at the same prime cannot help.

The complete arguments and individual claim statements are in
[A-exceptional-prime-lifting.md](../branches/A-exceptional-prime-lifting.md).
No novelty or priority claim is made; the local reduction is an elementary
specialization of Hensel lifting and the established quadratic local normal
form discussed in the cited literature.

## Mathematical results and independent review

Three separate research subagents initially handled theoretical extensions,
exact computation, and Lean formalization. A fourth, fresh-context hostile
referee reviewed the written proofs and the scopes of the Lean statements.
The theory author then independently audited the computation implementation.

The fresh referee passed A10.26–A10.28, including:

- Necessity and sufficiency of the valuation and leading-unit criterion.
- The zero boundary and exactly two nonzero local roots when the criterion
  passes.
- The first failure at `p^(v_p(A)+3)` in the original equation, and the
  earlier failure at `p^2` when the Wilson condition fails.
- The absence of an omitted sign branch for `p ≡ 5,7 (mod 8)` and the
  alternative unit branch in the other odd-prime residue classes.
- Equality of every finite target fiber, the general polynomial perturbation
  argument, and the extra factor `p` when counting roots in the original
  variable.
- The finite counts and Haar measure, with no inference about the frequency
  of actual factorial coefficients.

A supplemental hostile review also passed the written proofs of A10.23,
A10.24, A10.25 and A10.31, including exact cancellation, use of A10.15,
the valuation-zero convention, and the finite Taylor-lifting induction.
These four claims therefore qualified for `derived` status independently
of Lean verification in the first round; the final round subsequently
completed their formal-verification gate.

One scope clarification was requested and applied: A10.26 explicitly allows
`V ∈ Z_p`, including integer values, so A10.28's Haar-measure calculation
uses the theorem at its stated coefficient domain. The proof was already
valid over that domain. No mathematical counterexample or other invalid
inference was identified.

Independent finite sanity checks by the referee covered 603263 target
residues, 756 general polynomial-perturbation cases, 3718 original-variable
targets and 36 first-failure cases. These checks supplement the written
proofs; they are not the justification for the unrestricted claims.

The primary sources were read in their authors' PDFs: Conrad's *Hensel's
lemma*, Theorem 2.1 and Examples 2.8–2.9; Sutherland's MIT Lecture 8,
Theorems 8.4 and 8.8; and Cluckers–Herremans, Lemma 3.3, as context for the
quadratic normal form. The last source is not an additional hypothesis of
the direct finite-ring proof.

## Exact computation and its limits

All counts below concern pairs `(n,p)` satisfying the explicitly stated
Wilson conditions. They do not count solutions of the original Brocard
equation.

| Inclusive range | Wilson pairs | Companion norm | Third digit | Full local criterion |
| --- | ---: | ---: | ---: | ---: |
| 1001–20000 | 981 | 357 | 188 | 188 |
| 20001–100000 | 3278 | 1127 | 591 | 591 |
| 32–100000 | 4326 | 1517 | 797 | 797 |

Method A uses forward Wilson tails, ordinary modular factorial products,
trial factorization, and Euler's criterion. Method B uses reflected tails,
a paired Wilson block and polynomial coefficients, an exact-valuation
sieve, and Jacobi reciprocity. They also generate primes independently.
Singular candidates are treated by adaptive precision in A and exact
factorial integers in B. Both methods agree on every field of every row,
including the least existing shift witness.

The only singular Wilson candidate in the full range is
`(n,p) = (42565,31357)`. Its normalized displacement has valuation one and
unit divided by two equal to 21896 modulo `p`. It passes the third digit
but first fails at `p^4`. It already fails the companion norm condition and
has a shift witness at 19.

Every one of the 4326 Wilson candidates has an A10.1 witness at most 107.
The additional 720 rejections after the norm condition therefore contribute
zero exclusions beyond those existing shift tests. This distinction is
recorded in both the branch note and the report. The finite counts in
A10.21 are reproduced, but its additional density-zero assertion remains
heuristic and was not promoted.

The root independently reconstructed the full factorial successively from
1 through 100000 and rechecked all 4326 recorded rows: normalized units,
exact valuations, complete local decisions, and least witnesses. This check
used explicit square-residue sets for the witness primes and agreed on
every row. The separate code reviewer also performed an index-first exact
enumeration through 800, checked all companion inputs through 1002, and
audited coverage of both inclusive endpoints.

The compact report is
[a10-exceptional-prime-lifting.json](data/a10-exceptional-prime-lifting.json).
Its source SHA-256 is
`3b50e7f39ad0bf80815cd25fa364f0b88e1866fa861fc36d4504f6a6005ec62e`.
The canonical complete-row SHA-256 is
`72a4394941aaeb47bf0831edd2b0f0ae1b3bb8287ae9f761f47f781fed8b0913`.
That hash uses the script's `table_bytes` serialization: no header, booleans
as 0/1, empty fields for nulls, and LF newlines. It is not the raw hash of
the optional CSV, which has a header and `True`/`False` fields.

## Formal statements and verification boundary

| Claim | Lean declaration | Exact scope |
| --- | --- | --- |
| A10.23 | `Brocard.ExceptionalPrime.exceptional_factorial_expansion` | Exact integer expansion and legitimate quotient under the Brown and divisibility hypotheses. |
| A10.24 | `Brocard.ExceptionalPrime.lower_square_third_digit` | Actual A10.15 integration, including the prime hypotheses and the necessary square residue, allowing zero. |
| A10.25 | `Brocard.ExceptionalPrime.exceptional_displacement_valuation` | Exact valuation identity; the zero case uses Mathlib's totalized valuation convention. |
| A10.31 | `Brocard.ExceptionalPrime.exceptional_nonsingular_lifts` | A prescribed nonzero initial root lifts at every finite precision. |

These declarations do not formalize all of A10.26–A10.28. In particular,
the full singular sufficiency, coherent local roots and uniqueness, exact
fiber counts, and Haar measure retain their separately reviewed written
proof status. The finite numerical experiment has `computed` status and
is not a Lean certificate for its entire range.

### Build and test record

The complete Python suite passed: **78 tests**. Ruff and Mypy passed for
both new Python files. The repository consistency checker reported
**0 errors and 0 warnings**. The committed computation script and report
still match their recorded SHA-256 digests.

All four new Lean source files compiled individually with the pinned
toolchain. The final A10.31 compilation exited successfully without
warnings or errors. The pre-change project also completed a full Lake
build (7609 jobs).

**Historical integrated verification blocker:** the post-change Lake build did not
complete in the first round. Repeated attempts stalled during broad Mathlib
imports; a separate 60-second direct-compilation diagnostic observed the
compiler worker in `folio_wait_bit_common`, a filesystem page wait.
Removing the temporary thread-count override did not resolve the delay;
that attempt was stopped after more than seven minutes. The exact
resource cause was not established. These observations are not a Lean
proof error, but they also do not establish a successful integrated build.
The full claim audit and `AuditAll.lean` audit consequently remained
unverified at that publication. No cache traces were manufactured, and no
claim was promoted to `formalized` then. A10.23–A10.25 and A10.31 were
published as Lean `draft` with mathematically reviewed `derived` status.

The final round completed the full build, generated claim audit and
`AuditAll.lean` using the pinned toolchain and reviewed paging advice.
The sequence below remains the standard reproduction procedure. See the
[later evidence](research-review-A10-final-round-2026-12-09.md#formal-verification)
for command exits, complete audit counts and current claim states.

The toolchain is Lean 4.24.0, with Mathlib pinned to
`f897ebcf72cd16f89ab4577d0c826cd14afaafc7`. The cached dependency commit
hashes were checked against `lean/lake-manifest.json`; all pre-existing
project proof sources matched the baseline build sources byte-for-byte.
Build outputs for this branch are isolated from the other research checkout.
Python tooling uses the unchanged lockfile and CPython 3.14.6.

The repository's `AGENTS.md` was read. Its referenced external
`~/workspace/AGENTS.md` and `~/workspace/rules/mathematics.md` were absent in
this execution environment. The repository's explicit guidance, claim
status checks, and existing research workflow were followed.

## Reproduction

After installing the pinned toolchain and dependencies using the repository
setup instructions:

```sh
python3 scripts/restore_db.py
uv sync --frozen
uv run python scripts/arithmetic/exceptional_prime_lifting.py \
  --start 32 --through 100000 \
  --output docs/data/a10-exceptional-prime-lifting.json
uv run pytest
uv run ruff check scripts/arithmetic/exceptional_prime_lifting.py \
  tests/test_exceptional_prime_lifting.py
uv run mypy scripts/arithmetic/exceptional_prime_lifting.py \
  tests/test_exceptional_prime_lifting.py
python3 -I scripts/check.py
uv run claims lean-verify
cd lean
lake env lean AuditAll.lean
```

`restore_db.py` is needed only in a fresh checkout without a working database.
The computation rejects any disagreement between the independent tables.
The seven arithmetic tests compare different mathematical formulations,
including direct finite-ring images, exact factorial digits and the singular
factorial example; they are not merely copies of implementation steps.

## Stopping decision

This run closes the selected local classification problem. It does not
justify repeated scans at deeper powers for nonsingular survivors: A10.31
and the reviewed local theorem explain why those tests must continue to
pass. The only possible deeper failures occur in the singular residue
class, and their depth is now characterized exactly. A further research
direction would need demonstrable information from independent constraints
or a global argument. The present evidence supplies no additional Brocard
solution, no global exclusion theorem, and no numerical abc assumption.
