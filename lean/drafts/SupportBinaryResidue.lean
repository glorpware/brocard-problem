import drafts.SupportBinary
import drafts.SupportGapLift

/-!
Claim B8.126. The binary product and the original iteration give
the same residue at every depth.

Uncompiled draft. The statement clears the denominator, which is
invertible modulo V^k by liftPair_unit. No positive signs are needed.
-/

set_option autoImplicit false

namespace Brocard.Draft.Support

private theorem residue_step (U V : ℤ) (k : ℕ) :
    V ^ k ∣ residue U V (k + 1) - residue U V k := by
  induction k with
  | zero => rw [pow_zero]; exact one_dvd _
  | succ k ih =>
    obtain ⟨t, ht⟩ := ih
    have he : ∀ n, residue U V (n + 1) = V * residue U V n ^ 2 - U := fun _ => rfl
    refine ⟨t * (residue U V (k + 1) + residue U V k), ?_⟩
    calc
      _ = V * (residue U V (k + 1) - residue U V k) *
          (residue U V (k + 1) + residue U V k) := by
        rw [he (k + 1), he k]
        ring
      _ = _ := by rw [ht, pow_succ V k]; ring

private theorem same_root {U V x y r : ℤ} {k : ℕ}
    (hu : IsCoprime V y) (hx : V ^ k ∣ form U V (x, y))
    (hr : V ^ k ∣ V * r ^ 2 - U - r) : V ^ k ∣ x - r * y := by
  have hc : IsCoprime V (V * (x + r * y) - y) := by
    obtain ⟨a, b, h⟩ := hu
    exact ⟨a + b * (x + r * y), -b, by linarith only [h]⟩
  have hc' : IsCoprime (V ^ k) (V * (x + r * y) - y) := hc.pow_left
  apply hc'.dvd_of_dvd_mul_right
  rw [show (x - r * y) * (V * (x + r * y) - y) =
      form U V (x, y) - y ^ 2 * (V * r ^ 2 - U - r) by simp only [form]; ring]
  exact dvd_sub hx (dvd_mul_of_dvd_right hr _)

theorem liftPair_residue (U V : ℤ) (k : ℕ) :
    V ^ k ∣ (liftPair U V k).1 - residue U V k * (liftPair U V k).2 := by
  apply same_root (U := U) (liftPair_unit U V k)
  · change V ^ k ∣ form U V (liftPair U V k)
    rw [liftPair_form]
    exact dvd_mul_right _ _
  · exact residue_step U V k

end Brocard.Draft.Support
