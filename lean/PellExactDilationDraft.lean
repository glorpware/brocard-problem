import Mathlib.NumberTheory.Pell

/-!
# Divisibility by the fundamental Pell coefficient

Auxiliary draft for A6.66; the full claim also needs the rank and terminal-prime arguments.

UNBUILT DRAFT. The pinned Lean 4.24.0 toolchain is unavailable in this
research environment. The declarations used below were checked against
Mathlib commit f897ebcf72cd16f89ab4577d0c826cd14afaafc7, but this file has
not been compiled or axiom-audited. It must not support `formalized` status.

This proves the actual coefficient-divisibility implication needed for the
zero-depth obstruction; it does not formalize ranks, valuation lifting,
class numbers, or the complete factorial spectrum theorem.
-/

namespace Brocard.PellExactDilation

/-- Every nonnegative Pell coefficient is a multiple of the fundamental
coefficient. Thus a prime already dividing the latter can never have target
depth zero at a positive solution. -/
theorem fundamentalCoefficientDivides {d : ℤ}
    {epsilon unit : Pell.Solution₁ d}
    (hfund : Pell.IsFundamental epsilon)
    (hx : 0 < unit.x) (hy : 0 ≤ unit.y) :
    epsilon.y ∣ unit.y := by
  obtain ⟨k, rfl⟩ := hfund.eq_pow_of_nonneg hx hy
  induction k with
  | zero => simp
  | succ k ih =>
      rw [pow_succ, Pell.Solution₁.y_mul]
      rcases ih with ⟨c, hc⟩
      refine ⟨(epsilon ^ k).x + c * epsilon.x, ?_⟩
      rw [hc]
      ring

end Brocard.PellExactDilation
