import drafts.FiveLineParameter

/-!
Claim E7.56, duplication step. The two distinct nonzero coordinates
of a putative stable five-line cannot be exchanged by doubling and
have rational product.

Uncompiled draft. The Galois action on the pair and the geometric
interpretation of the tangent are supplied by the informal argument.
-/

set_option autoImplicit false

namespace Brocard.Draft.FiveLine

variable {F : Type*} [Field F]

/-- Clearing the tangent formula gives the duplication equation. -/
theorem tangent_identity (x A B : F) :
    (3 * x ^ 2 + 2 * A * x + B) ^ 2 -
      4 * (x ^ 3 + A * x ^ 2 + B * x) * (A + 2 * x) = (x ^ 2 - B) ^ 2 := by
  ring

private theorem paired_equations {r s z A : F} (hrs : r ≠ s) (hu : r * s ≠ 0)
    (hr : (r ^ 2 - r * s * z) ^ 2 = 4 * (r * s) * (r ^ 2 + A * r + r * s * z))
    (hs : (s ^ 2 - r * s * z) ^ 2 = 4 * (r * s) * (s ^ 2 + A * s + r * s * z)) :
    (r + s) ^ 2 = r * s * (z ^ 2 - 2 * z + 5) ∧
    (r + s) * (z ^ 2 - 4 * z - 1) = 4 * A := by
  have hc := mul_ne_zero (sub_ne_zero.mpr hrs) hu
  have ht : (r + s) ^ 2 = r * s * (z ^ 2 - 2 * z + 5) := by
    apply mul_left_cancel₀ hc
    linear_combination s * hr - r * hs
  refine ⟨ht, ?_⟩
  apply mul_left_cancel₀ hc
  linear_combination hr - hs - (r - s) * (r + s) * ht

private theorem parameter {r s z N : F} (hrs : r ≠ s) (hu : r * s ≠ 0)
    (hz : r * s * z = (4 * N + 1) * N)
    (hr : (r ^ 2 - (4 * N + 1) * N) ^ 2 =
      4 * (r * s) * (r ^ 2 + (4 * N + 1) * r + (4 * N + 1) * N))
    (hs : (s ^ 2 - (4 * N + 1) * N) ^ 2 =
      4 * (r * s) * (s ^ 2 + (4 * N + 1) * s + (4 * N + 1) * N)) :
    N * (z - 1) ^ 5 * (z - 5) = 16 * z := by
  rw [← hz] at hr hs
  obtain ⟨ht, ha⟩ := paired_equations hrs hu hr hs
  apply mul_left_cancel₀ hu
  linear_combination
    N * ((r + s) * (z ^ 2 - 4 * z - 1) + 4 * (4 * N + 1)) * ha -
    N * (z ^ 2 - 4 * z - 1) ^ 2 * ht - 16 * (4 * N + 1) * hz

/-- Only the product of the two coordinates is required to be rational. -/
theorem no_swapped_pair [CharZero F] {N : ℤ} (hN : 0 < N) {r s : F} {u : ℚ}
    (hrs : r ≠ s) (hu : r * s ≠ 0) (hprod : r * s = (u : F))
    (hr : (r ^ 2 - (4 * (N : F) + 1) * N) ^ 2 =
      4 * (r * s) * (r ^ 2 + (4 * (N : F) + 1) * r + (4 * (N : F) + 1) * N))
    (hs : (s ^ 2 - (4 * (N : F) + 1) * N) ^ 2 =
      4 * (r * s) * (s ^ 2 + (4 * (N : F) + 1) * s + (4 * (N : F) + 1) * N)) :
    False := by
  apply no_parameter (z := (4 * (N : ℚ) + 1) * N / u) hN
  apply Rat.cast_injective (α := F)
  push_cast
  refine parameter hrs hu ?_ hr hs
  rw [← hprod, ← mul_div_assoc, mul_div_cancel_left₀ _ hu]

end Brocard.Draft.FiveLine
