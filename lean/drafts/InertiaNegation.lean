import Mathlib

/-!
Claim E7.57, linear algebra. At a prime congruent to three modulo four,
an operator squaring to negation cannot preserve a line.

Uncompiled draft. The local reduction argument producing this operator
when the factorial successor is nonsquare is external to this file.
-/

set_option autoImplicit false

namespace Brocard.Draft.OddImage

/-- No invariant line, stated using a generator and membership in its span. -/
theorem no_stable_line {p : ℕ} [Fact p.Prime] (hp : p % 4 = 3)
    {V : Type*} [AddCommGroup V] [Module (ZMod p) V] (T : V →ₗ[ZMod p] V)
    (hT : ∀ x, T (T x) = -x) {v : V} (hv : v ≠ 0) :
    T v ∉ Submodule.span (ZMod p) ({v} : Set V) := by
  intro h
  obtain ⟨c, hc⟩ := Submodule.mem_span_singleton.mp h
  have he : c ^ 2 = -1 := by
    apply smul_left_injective (ZMod p) hv
    calc
      c ^ 2 • v = c • (c • v) := by rw [pow_two, mul_smul]
      _ = T (T v) := by rw [← hc, map_smul, hc]
      _ = (-1 : ZMod p) • v := by rw [hT, neg_one_smul]
  exact ZMod.mod_four_ne_three_of_sq_eq_neg_one he hp

end Brocard.Draft.OddImage
