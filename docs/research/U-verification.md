# U1 verification record — 10 December 2026

Base: `560e24a4f789da5a76ce2b73696b039e8d1effcf`. See the
[branch note](../../branches/U-external-prime-depth.md) for exact claims.
This is an AI-generated record. No human review is asserted.

## Proof and computation evidence

- Two agents separately reviewed the other authors' arguments:
  [Wilson transport and midpoint](U-prime-referee.md) and
  [spacing and the central product](U-spacing-referee.md).
  A pass applies to the stated proof scope only.
- [The computational record](U-prime-power-jets.md) gives the three
  different ranges, algorithms and replay commands. The two methods
  within each comparison share a runtime and reporting code.
- [Radius certificate](../data/u-reflected-radius.json): verify with
  `python scripts/modular/reflected_radius.py --gnu`. Without the flag,
  the standalone verifier needs only Python's standard library. Neither
  mode assumes a maximum prime. See U1.17 for the exact meaning of this
  bounded computation.

## Pinned Lean check

Lean 4.24.0 (commit `797c613eb9b6d4ec95db23e3e00af9ac6657f24b`),
Mathlib `f897ebcf72cd16f89ab4577d0c826cd14afaafc7`, as pinned. The five
new modules compiled as Lake targets. The individual checks below passed.
Run from `lean/` with the pinned dependencies available:

```sh
lake build Brocard.Modular.ComplementaryFactorialDefect \
  Brocard.Modular.UnitSquareTransport \
  Brocard.Modular.PrimeSquareSingularObstruction \
  Brocard.Modular.ReflectedFactorialProduct \
  Brocard.Modular.ReflectedDoubleLift
lake env lean --stdin <<'LEAN'
import Brocard.Modular.ComplementaryFactorialDefect
import Brocard.Modular.UnitSquareTransport
import Brocard.Modular.PrimeSquareSingularObstruction
import Brocard.Modular.ReflectedFactorialProduct
import Brocard.Modular.ReflectedDoubleLift
#print axioms Brocard.PrimeJets.complementary_factorial_defect
#print axioms Brocard.PrimeJets.unit_square_transport
#print axioms Brocard.PrimeJets.prime_square_singular_obstruction
#print axioms Brocard.PrimeJets.reflected_factorial_product
#print axioms Brocard.PrimeJets.reflected_double_lift
LEAN
```

The unit transport used only `propext`. The other four declarations
reported `propext`, `Classical.choice` and `Quot.sound`. These checks do
not cover U1.11 in full, the resultant argument, or the scans.

**Repository-wide gate incomplete.** The first full build reported exit
137 in the existing `Brocard.Geometry.SharpPrimorialWindow` module and
was stopped. A single-thread retry with the final import tree built that
module but reached the 180-second command timeout before project completion.
Thus the full audit could not be run. The five attached claims stay
`heuristic` with Lean state `draft`. No pre-existing status was changed.
To promote them later, run the full `claims lean-verify` and
`lake env lean AuditAll.lean` in a provisioned checkout before changing
any status. This record does not supersede the base revision's audit.
