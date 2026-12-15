import Mathlib

/-!
Claim A4.86. The targets with V = k, U = k + 1, B = UV + 1,
G = B² U V + 1 and k ≢ 2 modulo 5 attain the bound of A4.85.
The modulus grows as the five-halves power of the minimum height.

Uncompiled draft. The explicit Bézout certificate, height and all
four congruences are proved here. The asymptotic limit, the absence
of a third assignment and the minimum-height comparison are separate.
-/

set_option autoImplicit false

namespace Brocard.Draft.UnitHeight.Pair

private theorem mod_five (k : ℤ) (h : k % 5 ≠ 2) :
    IsCoprime 5 (((k + 1) * k + 1) * (k + 1) ^ 2 + k) := by
  generalize hu : ((k + 1) * k + 1) * (k + 1) ^ 2 + k = u
  have hm : u % 5 = 1 ∨ u % 5 = 3 ∨ u % 5 = 4 := by
    let q := k / 5
    have he : k = 5 * q ∨ k = 5 * q + 1 ∨ k = 5 * q + 3 ∨ k = 5 * q + 4 := by
      unfold q
      omega
    rcases he with he | he | he | he <;> rw [he] at hu <;> ring_nf at hu <;> omega
  rcases hm with hm | hm | hm
  · exact ⟨-(u / 5), 1, by omega⟩
  · exact ⟨-(2 * (u / 5) + 1), 2, by omega⟩
  · exact ⟨u / 5 + 1, -1, by omega⟩

theorem two_assignment_example (k : ℤ) (hk : 1 ≤ k) (h : k % 5 ≠ 2) :
    let U := k + 1
    let V := k
    let C := U * V
    let B := C + 1
    let G := B ^ 2 * C + 1
    let u := B * U ^ 2 + V
    let v := U - B * V ^ 2
    IsCoprime u v ∧ max |u| |v| = B * C + B * U + V ∧
      G * V ∣ v * (B * U) - u ∧ B * U ∣ u * (G * V) + v ∧
      B * V ∣ v * (G * U) - u ∧ G * U ∣ u * (B * V) + v := by
  intro U V C B G u v
  have hV : 0 < V := by unfold V; omega
  have hU : 0 < U := by unfold U; omega
  have hC : 0 < C := mul_pos hU hV
  have hB : 0 < B := by unfold B; omega
  have hd : u - v = C * (2 * B + 1) := by unfold u v B C U V; ring
  have hs : u + v = (2 * k + 1) * (B + 1) := by unfold u v B C U V; ring
  have h₁ : 0 < u - v := by rw [hd]; positivity
  have h₂ : 0 < u + v := by rw [hs]; positivity
  refine ⟨?_, ?_, ⟨-1, ?_⟩, ⟨u * V ^ 2 * B + B * C + 1 - V - C ^ 2, ?_⟩,
    ⟨v * U ^ 2 * B - B * C - V - 2 + C ^ 2, ?_⟩, ⟨1, ?_⟩⟩
  · let a := -7 + 2 * k + 3 * k ^ 2 + 6 * k ^ 3
    let b := 12 + 14 * k + 15 * k ^ 2 + 6 * k ^ 3
    have ht : a * u + b * v = 5 := by unfold a b u v B C U V; ring
    have hm : IsCoprime 5 u := mod_five k h
    obtain ⟨p, q, hp⟩ := hm
    refine ⟨p * a + q, p * b, ?_⟩
    calc
      _ = p * (a * u + b * v) + q * u := by ring
      _ = 1 := by rw [ht]; exact hp
  · have hv : |v| ≤ u := abs_le.mpr ⟨by omega, by omega⟩
    rw [abs_of_pos (by omega : 0 < u), max_eq_left hv]
    unfold u B C U V
    ring
  · unfold u v G C; ring
  · unfold u v G B C U V; ring
  · unfold u v G B C U V; ring
  · unfold u v G C; ring

end Brocard.Draft.UnitHeight.Pair
