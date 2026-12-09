import Mathlib

/-! UNBUILT continuation draft. Only the finite product step is stated;
no analytic theorem or new axiom is asserted. -/

namespace FineLocalLawDraft

private theorem abs_prod_le_pow (xs : List ℝ) (r : ℝ) (hr : 0 ≤ r)
    (h : ∀ x ∈ xs, |x| ≤ r) :
    |xs.prod| ≤ r ^ xs.length := by
  induction xs with
  | nil => simp
  | cons a xs ih =>
    have ha : |a| ≤ r := h a (by simp)
    have ht : ∀ x ∈ xs, |x| ≤ r := by
      intro x hx
      exact h x (by simp [hx])
    have hp := ih ht
    rw [List.prod_cons, abs_mul, List.length_cons, pow_succ]
    calc
      |a| * |xs.prod| ≤ r * r ^ xs.length :=
        mul_le_mul ha hp (abs_nonneg _) hr
      _ = r ^ xs.length * r := mul_comm _ _

theorem product_transfer (good other : List ℝ) (r : ℝ) (hr : 0 ≤ r)
    (hg : ∀ x ∈ good, |x| ≤ r) (ho : ∀ x ∈ other, |x| ≤ 1) :
    |good.prod * other.prod| ≤ r ^ good.length := by
  have hgood := abs_prod_le_pow good r hr hg
  have hother : |other.prod| ≤ 1 := by
    simpa using abs_prod_le_pow other 1 (by norm_num) ho
  rw [abs_mul]
  calc
    |good.prod| * |other.prod| ≤ r ^ good.length * 1 :=
      mul_le_mul hgood hother (abs_nonneg _) (pow_nonneg hr _)
    _ = r ^ good.length := mul_one _

#print axioms product_transfer
end FineLocalLawDraft
