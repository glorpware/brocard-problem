import drafts.MiddleLocation

/-!
Claim B8.111. At the retained column the next digit is twice an
integer m and the two neighboring sums recover twice both factors.

Uncompiled draft. Start with the two unit determinants, the complete
quotient identity after clearing denominators, and the orientations of
the initial and repeated denominator. The two determinants need not
be assumed to have the same sign.
-/

set_option autoImplicit false

namespace Brocard.Draft.Middle

private theorem compare_errors {E D S X σ : ℝ} (hE : 0 < E)
    (hS : 0 < S) (hX : 0 < X) (hsq : S ^ 2 = E * D)
    (hg : (E - D) ^ 2 = 1) (hd : σ ^ 2 = 1) (ht : (E - S) * X = σ * E) :
    E - D = σ ∧ X = E + S ∧ -1 < S - E ∧ S - E < 1 ∧
    (σ = -1 → E < S) ∧ (σ = 1 → S < E) := by
  have h₁ : (E - D) * X = σ * (E + S) := by
    apply mul_left_cancel₀ hE.ne'
    calc
      E * ((E - D) * X) = (E ^ 2 - E * D) * X := by ring
      _ = (E - S) * X * (E + S) := by rw [← hsq]; ring
      _ = _ := by rw [ht]; ring
  have h₂ : E - D = σ ∧ X = E + S := by
    rcases sq_eq_one_iff.mp hg with g | g <;> rcases sq_eq_one_iff.mp hd with d | d <;>
      rw [g, d] at h₁ <;> constructor <;> linarith only [h₁, g, d, hE, hS, hX]
  have h₃ : |E - S| < 1 := by
    apply lt_of_mul_lt_mul_right _ hX.le
    have hs : |σ| = 1 := by
      rcases sq_eq_one_iff.mp hd with d | d <;> rw [d] <;> norm_num
    calc
      |E - S| * X = |(E - S) * X| := by rw [abs_mul, abs_of_pos hX]
      _ = E := by rw [ht, abs_mul, hs, abs_of_pos hE, one_mul]
      _ < 1 * X := by linarith only [hS, h₂.2]
  rw [abs_lt] at h₃
  refine ⟨h₂.1, h₂.2, by linarith only [h₃.2], by linarith only [h₃.1], ?_, ?_⟩
  · intro h
    rw [h, neg_one_mul] at ht
    by_contra! h'
    linarith only [mul_nonneg (sub_nonneg.mpr h') hX.le, ht, hE]
  · intro h
    rw [h, one_mul] at ht
    by_contra! h'
    linarith only [mul_nonpos_of_nonpos_of_nonneg (sub_nonpos.mpr h') hX.le, ht, hE]

private theorem get_multiple {a b z d r q : ℤ} (hz : 0 < z) (hd : d ≤ z)
    (hq : z < q) (hdet : (a * d - b * z) ^ 2 = 1)
    (hgap : a * q - r * z = a * d - b * z) :
    ∃ m : ℤ, 1 ≤ m ∧ q = m * z + d ∧ r = m * a + b := by
  obtain ⟨m, y, hr, ht, _⟩ := column_coordinates hdet r q 0
  have hs : a * d - b * z ≠ 0 := by
    rcases sq_eq_one_iff.mp hdet with h | h <;> omega
  have hy : y = 1 := by
    apply mul_left_cancel₀ hs
    calc
      (a * d - b * z) * y = a * q - r * z := by rw [hr, ht]; ring
      _ = _ := by rw [hgap, mul_one]
  rw [hy, one_mul] at hr ht
  refine ⟨m, ?_, ht, hr⟩
  by_contra! hm
  have hm' := mul_nonpos_of_nonpos_of_nonneg (show m ≤ 0 by omega) hz.le
  linarith only [hd, hq, ht, hm']

/-- S stands for the positive square root of (a q)(r z). The relation
with θ is the determinant error formula for the retained column. -/
theorem next_digit {a b z d r q : ℤ} {θ S : ℝ}
    (ha : 0 < a) (hz : 0 < z) (hd : 0 ≤ d) (hdz : d ≤ z) (hq : z < q)
    (hθ : 0 < θ) (hS : 0 < S) (hdet : (a * d - b * z) ^ 2 = 1)
    (hgap : (a * q - r * z) ^ 2 = 1)
    (hzero : d = 0 → a * d - b * z = -1) (heq : d = z → a * d - b * z = 1)
    (hsq : S ^ 2 = ((a : ℝ) * q) * ((r : ℝ) * z))
    (ht : (a * (q : ℝ) - S) * (z * θ + d) = ((a : ℝ) * d - (b : ℝ) * z) * q) :
    ∃ m : ℤ, 1 ≤ m ∧ q = m * z + d ∧ r = m * a + b ∧ ⌊θ⌋ = 2 * m ∧
      z * ((⌊θ⌋ * z + d) + d) = 2 * (z * q) ∧
      a * ((⌊θ⌋ * a + b) + b) = 2 * (a * r) := by
  have hq₀ := hz.trans hq
  have hX : 0 < (a : ℝ) * (z * θ + d) := by positivity
  have ht' : ((a : ℝ) * q - S) * (a * (z * θ + d)) =
      ((a : ℝ) * d - (b : ℝ) * z) * (a * (q : ℝ)) := by
    calc
      _ = a * ((a * (q : ℝ) - S) * (z * θ + d)) := by ring
      _ = _ := by rw [ht]; ring
  obtain ⟨hσ, hsum, hlo, hhi, h₀, h₁⟩ :=
    compare_errors (by positivity : 0 < (a : ℝ) * q) hS hX hsq
      (by exact_mod_cast hgap) (by exact_mod_cast hdet) ht'
  have hs : a * q - r * z = a * d - b * z := by exact_mod_cast hσ
  obtain ⟨m, hm, hqm, hrm⟩ := get_multiple hz hdz hq hdet hs
  have hm' : (q : ℝ) = m * (z : ℝ) + d := by exact_mod_cast hqm
  have hbalance : (a : ℝ) * z * (θ - 2 * m) = a * (d : ℝ) + (S - a * (q : ℝ)) := by
    rw [hm'] at hsum ⊢
    linarith only [hsum]
  have hleft : 0 < a * (d : ℝ) + (S - a * (q : ℝ)) := by
    by_cases h : d = 0
    · have he := h₀ (by exact_mod_cast hzero h)
      rw [h, Int.cast_zero, mul_zero, zero_add]
      exact sub_pos.mpr he
    have hc : (1 : ℝ) ≤ a * (d : ℝ) := by
      exact_mod_cast (show 1 ≤ a * d by
        have := mul_pos ha (show 0 < d by omega)
        omega)
    linarith only [hc, hlo]
  have hright : a * (d : ℝ) + (S - a * (q : ℝ)) < (a : ℝ) * z := by
    by_cases h : d = z
    · have he := h₁ (by exact_mod_cast heq h)
      rw [h]
      linarith only [he]
    have hc : (1 : ℝ) ≤ a * ((z : ℝ) - d) := by
      exact_mod_cast (show 1 ≤ a * (z - d) by
        have := mul_pos ha (show 0 < z - d by omega)
        omega)
    linarith only [hc, hhi]
  have haz : 0 < (a : ℝ) * z := by positivity
  have hfloor : ⌊θ⌋ = 2 * m := by
    rw [Int.floor_eq_iff]
    push_cast
    constructor
    · apply le_of_mul_le_mul_left _ haz
      linarith only [hleft, hbalance]
    · apply lt_of_mul_lt_mul_left _ haz.le
      linarith only [hright, hbalance]
  exact ⟨m, hm, hqm, hrm, hfloor, by rw [hfloor, hqm]; ring,
    by rw [hfloor, hrm]; ring⟩

end Brocard.Draft.Middle
