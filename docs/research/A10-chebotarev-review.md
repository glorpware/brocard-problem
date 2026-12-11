# A10.40–A10.49: evidence and hostile review, 2026-12-10

The research branch `research/structural-obstruction-2026-12-10` started at
`560e24a4f789da5a76ce2b73696b039e8d1effcf` on `main`. It pursues the K76
lead, using K77 as finite evidence. The remote branch list was checked before
selection and again after the investigation: no named A10 investigation was
reserved. In particular, the smooth-neighbour height and multistep even-product
reservations were treated as occupied. The route does not use abc or any new
claim from the December announcement.

## Scope and dependencies

| Claim | Input | Result and evidence |
| --- | --- | --- |
| A10.40 | Grenié–Molteni, Theorem 1.1 (1.5) | Published conditional unramified prime-power estimate; primary statement read |
| A10.41 | A10.40, B3.15 | Odd-prime witness below p for every odd prime p >= 65536; reviewed written deduction |
| A10.42 | Two independent enumerations | Complete 3,292-row finite prime table below 65536; computed |
| A10.43 | A10.1, A10.15, A10.41, A10.42, B3.15 | Full-index lower-square gap for n >= 32; reviewed conditional deduction |
| A10.44 | Polynomial identities and inequalities | Lean source for exact scalar margins; status in the claims registry |
| A10.45 | A10.1, A10.15 and explicit witness argument | Lean source for the algebraic implication; status in the claims registry |
| A10.46 | A10.49, A10.1, B3.15 | Explicit bound n < (64 log s + 93)² for s >= 2; reviewed conditional deduction |
| A10.47 | A10.49, A10.1, B3.15 | Separate close-window tail from 100000; reviewed conditional deduction |
| A10.48 | A10.47, P4, B3.15 | Exact close-window tuple (5,11,3,2); reviewed conditional deduction |
| A10.49 | Bach–Sorenson, Theorem 5.1 | Published conditional least-prime bound; primary statement read |

The [prime-witness proof](../../branches/A-chebotarev-window.md) and the
[all-offset proof](A10-grh-offset-bound.md) give the full arguments. The second
proof of the close-window result uses the existing P4 classification instead of
the new prime table. This matters for the evidence boundary: no inference from
a numerical sample to an infinite range is needed. The unrestricted Brocard
classification remains open.

## Independent review

OpenAI ChatGPT agents wrote the mathematics, documentation and code; no human
review is claimed. One agent independently checked the local obstruction and
implemented the trial-division verifier, then reviewed the written proofs. A
second referee was started in a fresh context with no development role. It
received the proof files, the initial commit, and an instruction to seek the
first invalid inference. It read the original theorem pages independently and
replayed the finite checks. Both passes accepted A10.41, A10.43, A10.46,
A10.47 and A10.48 as written deductions conditional on B3.15. The fresh
referee also passed A10.42 after comparing the full rows and report. The
claims database records the passes separately.

The main hostile checks were:

1. **Two different prime-power functions.** The proof uses the unramified
   function in Grenié–Molteni (1.5). A prime power in the selected nonidentity
   class in a group of exponent two has odd exponent, and its base prime has
   that same Frobenius. There is no unaccounted higher-prime-power term.
2. **Unramified divisors of the original radicands.** At s=8 the degree-four
   field is Q(sqrt(-7),i). The prime 3 is unramified there, with both reduced
   characters negative, but the raw second radicand is -9 and its symbol is
   zero. This refutes a shortcut from Frobenius directly to the two raw signs.
   A10.41 subtracts all such prime bases and their powers. A10.46 makes the
   divisors ramify by adjoining sqrt(21) in this example. A10.47 uses the
   even valuation r=2 and the nonsquare leading unit: for n >= 9, v3(n!) >= 4,
   and the proposed square would have residue 18 modulo 27, impossible.
3. **Dependent square roots.** The eight-element trace basis in A10.46 is
   used only in degree eight. In degree four the original order bound applies.
   The lifted automorphism requires no independently prescribed third sign.
4. **Exact endpoints and quantifiers.** The referee checked Q(56/5)=46337/200,
   the positive derivative margin, the junction at 65536, and the separate
   junction at 100000 with P4. The classification uses natural w; allowing
   negative w would add the same representation with w=-3.

The fresh referee detected a stale source checksum after a line-wrap change
to Method A. Regenerating the JSON corrected it; both scripts, every CSV row,
the histogram, all scalar fields and the final JSON then agreed. The CSV did
not change. Its SHA-256 is
`32ce898b7713a073574a221728c9d70e798e57e54a07d8908a7843ac1d520098`.

## Reproduction and verification boundary

```sh
python3 scripts/restore_db.py
uv sync
work=$(mktemp -d)
uv run python scripts/arithmetic/chebotarev_window.py --compare-independent \
  --rows "$work/witnesses.csv" \
  --output "$work/report.json"
cmp docs/data/a10-chebotarev-witnesses.csv "$work/witnesses.csv"
cmp docs/data/a10-chebotarev-window.json "$work/report.json"
uv run pytest
uv run ruff check
uv run mypy
python3 -I scripts/check.py
```

The pinned Python 3.14.6 environment ran 282 tests successfully; Ruff and
mypy passed. The repository checker reported zero errors and zero warnings.
The [source index](../reference/literature.md) records the inspected primary
theorems. Neither review re-proved the papers' complete analytic arguments.
The specified hypothesis B3.15 is Dirichlet GRH, not an assertion that GRH
has a published proof. The Lean statements address the finite-dimensional
arithmetic and witness implication only. They do not imply GRH or Chebotarev.

The pinned Lean 4.24.0 binary and Mathlib revision
`f897ebcf72cd16f89ab4577d0c826cd14afaafc7` were obtained in this environment.
The initial parallel target build stalled while loading Mathlib under the available
resources. The serial check below succeeded; the full project build and
repository-wide audit were not completed in this run. The source targets remain drafts until a successful full build and
axiom audit are recorded. A scoped Lean check is documented below. Reproduce the project gate with `uv run claims
lean-verify`, and from `lean/` run `lake env lean AuditAll.lean` for all
declarations, including private helpers. The parent workspace files named in
`AGENTS.md` were absent from this checkout environment; the repository's own
instructions and checks were applied.

## Scoped Lean check and corrections

The initial compile caught two source issues. The real-valued polynomial
requires a `noncomputable def`; the proof of the modular cast of `s=p+1`
uses `rw [hsp, Nat.cast_add, Nat.cast_one]`. Both have been corrected.
After the fixes, a single Lean elaboration of the two targets and the 12
project dependencies, with one shared Mathlib import, passed. The four
explicit `#print axioms` queries reported only `propext`, `Classical.choice`
and `Quot.sound`:

- `Brocard.ChebotarevWindow.cutoff_polynomial_certificate`
- `Brocard.LowerGap.lower_offset_excluded_of_prime`
- `Brocard.LowerGap.no_close_lower_square_of_witnesses`
- `Brocard.LowerGap.lower_square_full_index_of_witnesses`

A second check then compiled **all 14 separate modules successfully**, using
their original imports, a fresh temporary output directory, the pinned
Mathlib cache, and Lean 4.24.0 with `-j1 -DautoImplicit=false -o`. The order
is the one in the reproduction commands below. In a separate Lean process
importing the two resulting target modules, all four axiom queries again
reported exactly `[propext, Classical.choice, Quot.sound]`. Neither target
needed a `sorry` or a new project axiom. The source files were checked at
commit `0db04385a9b987826fb8b66e0fca26804d349274` (the final documentation
update changes no Lean source).

This scoped check does not establish that the full repository builds.
The A10.45 argument assumes a simultaneous-prime witness property: it does
not introduce an axiom supplying that property and does not formalize either
published analytic theorem. The A10.44 argument checks polynomial arithmetic,
not the complete comparison involving logarithms and exponentials.

To reproduce just the module-level check, first set up the pinned Mathlib
cache as in the root README. Then run the following commands from `lean/`.
Each `lake build` invocation targets a single module so multiple simultaneous
Mathlib imports are unnecessary. An ordinary full build also supplies these
artifacts. The audit below is scoped to the four new theorems.

```sh
for module in \
  Arithmetic.ChebotarevCutoff Problem.Statement Arithmetic.MinusTwoWitness \
  Arithmetic.RamifiedBudget Arithmetic.UpperPrimeFromOddPart \
  Arithmetic.ConsecutiveFactors Arithmetic.LowerOddPart Arithmetic.WilsonDigits \
  Arithmetic.WilsonEdges Arithmetic.SpareTwoPower Arithmetic.InertCompanion \
  Arithmetic.LowerSquareWindow Arithmetic.ShiftPrimeTest \
  Arithmetic.LowerSquareChebotarev
do
  LEAN_NUM_THREADS=1 lake build "Brocard.$module" || exit 1
done
lake env lean --stdin <<'LEAN'
import Brocard.Arithmetic.ChebotarevCutoff
import Brocard.Arithmetic.LowerSquareChebotarev
#print axioms Brocard.ChebotarevWindow.cutoff_polynomial_certificate
#print axioms Brocard.LowerGap.lower_offset_excluded_of_prime
#print axioms Brocard.LowerGap.no_close_lower_square_of_witnesses
#print axioms Brocard.LowerGap.lower_square_full_index_of_witnesses
LEAN
```
