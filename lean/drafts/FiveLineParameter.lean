import Mathlib

/-!
Claim E7.56, arithmetic step. For a positive integer N the rational
parameter equation forced by a stable subgroup of order five has no solution.

Uncompiled draft. This file uses the integral root theorem, with no
assumption about the existence of rational generators of the subgroup.
-/

set_option autoImplicit false

namespace Brocard.Draft.FiveLine

open Polynomial

private theorem no_integer_root {N h : ℤ} (hN : 0 < N)
    (he : h ^ 5 * (h - 4) = 256 * N * (h + 1)) : False := by
  have hh : 5 ≤ h := by
    by_contra hsmall
    rcases lt_or_ge h 0 with hn | hp
    · have hneg : h ^ 5 < 0 := (show Odd 5 from ⟨2, rfl⟩).pow_neg hn
      have hl := mul_pos_of_neg_of_neg hneg (show h - 4 < 0 by omega)
      have hr := mul_nonpos_of_nonneg_of_nonpos (show 0 ≤ 256 * N by omega)
        (show h + 1 ≤ 0 by omega)
      exact (not_lt_of_ge hr) (he ▸ hl)
    · have hl := mul_nonpos_of_nonneg_of_nonpos (pow_nonneg hp 5)
        (show h - 4 ≤ 0 by omega)
      have hr : 0 < 256 * N * (h + 1) := by positivity
      exact (not_lt_of_ge hl) (he.symm ▸ hr)
  have hd : h + 1 ∣ 5 := by
    refine ⟨256 * N - (h ^ 5 - 5 * h ^ 4 + 5 * h ^ 3 - 5 * h ^ 2 + 5 * h - 5), ?_⟩
    linear_combination he
  have := Int.le_of_dvd (by decide : (0 : ℤ) < 5) hd
  omega

/-- The monic equation in h has no rational root when N is a positive integer. -/
theorem no_rational_root {N : ℤ} (hN : 0 < N) {h : ℚ}
    (he : h ^ 5 * (h - 4) = 256 * (N : ℚ) * (h + 1)) : False := by
  let f : ℤ[X] := X ^ 5 * (X - C 4) - C (256 * N) * (X + 1)
  have hm : f.Monic := by
    unfold f
    monicity!
  have hf : aeval h f = 0 := by
    simp only [f, map_sub, map_pow, map_mul, map_add, aeval_X, aeval_C, map_one]
    norm_num [map_mul] <;> linear_combination he
  obtain ⟨m, hm', _⟩ := exists_integer_of_is_root_of_monic hm hf
  have hm'' : h = (m : ℚ) := by simpa using hm'
  rw [hm''] at he
  apply no_integer_root (h := m) hN
  exact_mod_cast he

/-- The original z equation is impossible, including at z = 1. -/
theorem no_parameter {N : ℤ} (hN : 0 < N) {z : ℚ}
    (he : (N : ℚ) * (z - 1) ^ 5 * (z - 5) = 16 * z) : False := by
  have hd : 1 - z ≠ 0 := by
    intro h
    have hz : z = 1 := by linarith
    norm_num [hz] at he
  apply no_rational_root (h := 4 / (1 - z)) hN
  apply mul_left_cancel₀ (pow_ne_zero 6 hd)
  calc
    (1 - z) ^ 6 * ((4 / (1 - z)) ^ 5 * (4 / (1 - z) - 4)) =
        4096 * z := by field_simp [hd] <;> ring
    _ = 256 * ((N : ℚ) * (z - 1) ^ 5 * (z - 5)) := by rw [he]; ring
    _ = (1 - z) ^ 6 * (256 * (N : ℚ) * (4 / (1 - z) + 1)) := by
      field_simp [hd] <;> ring

end Brocard.Draft.FiveLine
