import Mathlib

/-!
Claim N2.8: no two integer cubes differ by 8! − 7!.
-/

namespace Brocard.RatioGap

/-- There are no two integer cubes at difference 8!−7!, without any
    restriction on either their signs or their sizes. -/
theorem no_seventh_cube_difference (x y : ℤ) : y^3-x^3 ≠ 35280 := by
  intro h
  let u := y-x
  let v := y+x
  have ho : Odd (3:ℕ) := ⟨1,rfl⟩
  have huv : 1 ≤ u := by
    have hxy := ho.pow_lt_pow.mp (show x^3 < y^3 by omega)
    dsimp [u]; omega
  have he : u*(3*v^2+u^2)=141120 := by
    dsimp [u,v]
    nlinarith [h]
  have hub : u ≤ 52 := by
    have hx3 : u^3 ≤ 141120 := by nlinarith [mul_nonneg (show 0 ≤ u by omega) (sq_nonneg v)]
    by_contra! hu
    have hc := ho.pow_le_pow.mpr (show 53 ≤ u by omega)
    norm_num at hc; omega
  have hvb : |v| ≤ 216 := by
    have hv := mul_le_mul_of_nonneg_right huv (sq_nonneg v)
    have hp : 0 ≤ u^3 := pow_nonneg (by omega) 3
    by_contra! hlarge
    have hc := pow_le_pow_left₀ (by norm_num : (0:ℤ) ≤ 217) (show 217 ≤ |v| by omega) 2
    rw [sq_abs] at hc
    norm_num at hc; nlinarith
  let i : Fin 53 := ⟨u.toNat, by omega⟩
  let j : Fin 217 := ⟨|v|.toNat, by omega⟩
  have hu' : (i.val:ℤ)=u := by dsimp [i]; omega
  have hv' : (j.val:ℤ)=|v| := by dsimp [j]; have := abs_nonneg v; omega
  have table : ∀ (i : Fin 53) (j : Fin 217),
      (i.val:ℤ)*(3*(j.val:ℤ)^2+(i.val:ℤ)^2) ≠ 141120 := by decide +kernel
  apply table i j
  rw [hu',hv',sq_abs]; exact he

end Brocard.RatioGap
