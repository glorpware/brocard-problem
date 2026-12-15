import drafts.MiddleLocation

/-!
Claim B8.109, selection. The last eligible continued fraction column
is the short column between the two neighbor fractions.

Uncompiled draft. The input gives the column determinant, the cutoff
and either termination or the relation with the next complete quotient.
The standard continued fraction recurrence supplies those inputs.
No uniqueness convention for equal denominators is used in the proof.
-/

set_option autoImplicit false

namespace Brocard.Draft.Middle

private theorem coefficient_bound {x y T F A z : ℤ} {θ : ℝ}
    (hT : 0 < T) (hF : 0 ≤ F) (hA : 1 ≤ A) (hθ : (A : ℝ) ≤ θ)
    (hz : 0 < z) (hw : z < A * T + F) (he : z = x * T + y * F) :
    1 ≤ |(x : ℝ) - y * θ| := by
  have hθ' : 0 ≤ θ := le_trans (by exact_mod_cast (show 0 ≤ A by omega)) hθ
  by_cases hy : 0 < y
  · have hx : x < A := by
      by_contra! hx
      have h₁ := mul_le_mul_of_nonneg_right hx hT.le
      have h₂ := mul_le_mul_of_nonneg_right (show 1 ≤ y by omega) hF
      linarith only [h₁, h₂, hw, he]
    have h₁ : (x : ℝ) + 1 ≤ A := by exact_mod_cast (show x + 1 ≤ A by omega)
    have h₂ := mul_le_mul_of_nonneg_right
      (show (1 : ℝ) ≤ y by exact_mod_cast (show 1 ≤ y by omega)) hθ'
    apply le_trans _ (neg_le_abs _)
    linarith only [h₁, h₂, hθ]
  · have hx : 0 < x := by
      by_contra! hx
      have h₁ := mul_nonpos_of_nonpos_of_nonneg hx hT.le
      have h₂ := mul_nonpos_of_nonpos_of_nonneg (not_lt.mp hy) hF
      linarith only [h₁, h₂, he, hz]
    have h₁ : (1 : ℝ) ≤ x := by exact_mod_cast (show 1 ≤ x by omega)
    have h₂ := mul_nonpos_of_nonpos_of_nonneg
      (show (y : ℝ) ≤ 0 by exact_mod_cast (not_lt.mp hy)) hθ'
    apply le_trans _ (le_abs_self _)
    linarith only [h₁, h₂]

/-- Reduce the last eligible column to the prescribed short column
using the two adjacent determinants. The cutoff is V = z q. -/
theorem last_eligible {a z r q P T B F : ℤ} {R : ℝ}
    (hz : 0 < z) (hzq : z < q)
    (hdet : (a * q - r * z) ^ 2 = 1)
    (hneg : ((a : ℝ) - R * z) * (r - R * q) < 0)
    (hT : 0 < T) (hF : 0 ≤ F) (hcut : T ^ 2 < z * q)
    (hcols : (P * F - B * T) ^ 2 = 1)
    (hnext : (P : ℝ) = R * T ∨
      ∃ (A : ℤ) (θ : ℝ), 1 ≤ A ∧ (A : ℝ) ≤ θ ∧ z * q ≤ (A * T + F) ^ 2 ∧
        (B : ℝ) - R * F = -θ * (P - R * T)) :
    P = a ∧ T = z := by
  have hq := hz.trans hzq
  have htq : T < q := by
    by_contra! ht
    have h₁ := pow_le_pow_left₀ hq.le ht 2
    linarith only [h₁, hcut, mul_lt_mul_of_pos_right hzq hq]
  apply unique_short_column hz hT htq hdet hneg
  rcases hnext with h | ⟨A, θ, hA, hθ, hw, herr⟩
  · rw [h, sub_self, abs_zero]
    exact abs_nonneg _
  have hw' : z < A * T + F := by
    by_contra! hw'
    have hn := add_nonneg (mul_nonneg (show 0 ≤ A by omega) hT.le) hF
    have h₁ := pow_le_pow_left₀ hn hw' 2
    linarith only [h₁, hw, mul_lt_mul_of_pos_left hzq hz]
  obtain ⟨x, y, _, ht, he⟩ := column_coordinates hcols a z R
  have hb := coefficient_bound hT hF hA hθ hz hw' ht
  have he' : (a : ℝ) - R * z = (x - (y : ℝ) * θ) * (P - R * T) := by
    rw [he, herr]
    ring
  rw [he', abs_mul]
  exact le_mul_of_one_le_left (abs_nonneg _) hb

end Brocard.Draft.Middle
