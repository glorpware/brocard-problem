import Mathlib

/-!
Claim A4.81. Consecutive common products k+1 and k attain the nested
height bound for k ≥ 2.

Uncompiled draft. We check primitivity, all four congruences, the
height and separation from the two height-one classes. Isolation is
the earlier nested-pair result.
-/

set_option autoImplicit false

namespace Brocard.Draft.UnitHeight.Pair

theorem nested_example (k : ℤ) (hk : 2 ≤ k) :
    let U := k + 1
    let V := k
    let C := U * V
    let G := C + 1
    let u := U ^ 2 + V
    let v := U - V ^ 2
    IsCoprime u v ∧ G * V ∣ v * U - u ∧ U ∣ u * (G * V) + v ∧
      V ∣ v * (G * U) - u ∧ G * U ∣ u * V + v ∧
      max |u| |v| = C + U + V ∧ ¬ C * G ∣ u + v ∧ ¬ C * G ∣ u - v := by
  intro U V C G u v
  have huv : u + v = 2 * (2 * k + 1) := by unfold u v U V; ring
  have hd : u - v = 2 * C := by unfold u v C U V; ring
  have hc : 2 * k + 1 < C := by
    unfold C U V
    nlinarith only [hk, mul_nonneg (show 0 ≤ k - 2 by omega) (show 0 ≤ k by omega)]
  have hN : 2 * C < C * G := by unfold G; nlinarith
  have hu : 0 < u := by omega
  have hv : v < 0 := by omega
  refine ⟨?_, ⟨-1, ?_⟩, ⟨u * V ^ 2 + G, ?_⟩, ⟨v * U ^ 2 - G, ?_⟩,
    ⟨1, ?_⟩, ?_, ?_, ?_⟩
  · obtain ⟨r, hr⟩ := Int.two_dvd_mul_add_one k
    let d := r + k
    have hodd : u = 2 * d + 1 := by unfold u U V d; nlinarith only [hr]
    have htwo : (2 * k - 3) * u + (2 * k + 5) * v = 2 := by unfold u v U V; ring
    refine ⟨1 - d * (2 * k - 3), -(d * (2 * k + 5)), ?_⟩
    calc
      _ = u - d * ((2 * k - 3) * u + (2 * k + 5) * v) := by ring
      _ = 1 := by rw [htwo, hodd]; ring
  · unfold u v G C; ring
  · unfold u v G C; ring
  · unfold u v G C; ring
  · unfold u v G C; ring
  · rw [abs_of_pos hu, abs_of_neg hv, max_eq_left (by omega : -v ≤ u)]
    unfold u C U V
    ring
  · intro h
    have := Int.le_of_dvd (by omega) h
    omega
  · intro h
    have := Int.le_of_dvd (by omega) h
    omega

end Brocard.Draft.UnitHeight.Pair
