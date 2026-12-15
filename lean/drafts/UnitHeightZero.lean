import Mathlib

/-!
Claim A4.57, integer step. In the zero case, two congruences and
v w = r³ + g³ force w³ ≡ g⁵ modulo r. If both powers are smaller
than r they agree.

Uncompiled draft. The square decomposition, the two size bounds and
the final progression argument are separate parts of the written proof.
-/

set_option autoImplicit false

namespace Brocard.Draft.UnitHeight

variable {u v r g w : ℤ}

theorem cube_congruence (hc : IsCoprime r g)
    (huv : r ^ 2 ∣ u * v + g ^ 2) (hu : r ∣ u ^ 2 - v)
    (hw : v * w = r ^ 3 + g ^ 3) : r ∣ w ^ 3 - g ^ 5 := by
  obtain ⟨m, hm⟩ := huv
  obtain ⟨b, hb⟩ := hu
  have h : r ∣ g * u + w := by
    apply (hc.pow_right (n := 2)).dvd_of_dvd_mul_left
    exact ⟨r * (m * w - u * r), by linear_combination w * hm - u * hw⟩
  obtain ⟨a, ha⟩ := h
  refine ⟨(w - g * u) * w * a + g ^ 2 * (b * w + r ^ 2), ?_⟩
  linear_combination (w - g * u) * w * ha + g ^ 2 * w * hb + g ^ 2 * hw

theorem cube_eq_fifth (hc : IsCoprime r g)
    (huv : r ^ 2 ∣ u * v + g ^ 2) (hu : r ∣ u ^ 2 - v)
    (hw : v * w = r ^ 3 + g ^ 3)
    (hw₀ : 0 < w) (hg₀ : 0 < g) (hw₁ : w ^ 3 < r) (hg₁ : g ^ 5 < r) :
    w ^ 3 = g ^ 5 := by
  apply sub_eq_zero.mp
  apply Int.eq_zero_of_abs_lt_dvd (cube_congruence hc huv hu hw)
  have hw₂ : 0 < w ^ 3 := by positivity
  have hg₂ : 0 < g ^ 5 := by positivity
  exact abs_lt.mpr ⟨by linarith, by linarith⟩

end Brocard.Draft.UnitHeight
