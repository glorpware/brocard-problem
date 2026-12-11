import Mathlib.GroupTheory.OrderOfElement

/-! Claim R4.26. Under the marked pushforward and doubled pullback
identities the downstairs order divides the upstairs order, which divides
twice the downstairs order. Mathlib uses order zero for infinite order. -/

namespace Brocard.FactorialPell

/-- Under the marked pushforward and doubled pullback identities the
downstairs order divides the upstairs order, which divides twice the
downstairs order. -/
theorem ramified_order_transfer {G H : Type*} [AddCommGroup G] [AddCommGroup H]
    (push : G →+ H) (pull : H →+ G) (d : G) (t : H)
    (hp : push d = t) (hq : pull t = 2 • d) :
    addOrderOf t ∣ addOrderOf d ∧ addOrderOf d ∣ addOrderOf t * 2 := by
  constructor
  · apply addOrderOf_dvd_iff_nsmul_eq_zero.mpr
    rw [← hp, ← map_nsmul, addOrderOf_nsmul_eq_zero, map_zero]
  · apply addOrderOf_dvd_iff_nsmul_eq_zero.mpr
    rw [mul_smul, ← hq, ← map_nsmul, addOrderOf_nsmul_eq_zero, map_zero]

end Brocard.FactorialPell
