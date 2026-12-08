import Mathlib.Data.Int.ModEq
import Mathlib.RingTheory.Coprime.Lemmas
import Mathlib.Tactic.Ring

/-! Claim A8.58. The linear term of `t ^ 6 - t ^ 3` at `t = 1` and its quotient after cancellation. -/

namespace Brocard.OddCapacity

theorem cubic_linear_lift_remainder (d h : ℤ) :
    d ^ 2 ∣ (1 + d * h) ^ 6 - (1 + d * h) ^ 3 - 3 * d * h := by
  refine ⟨h ^ 2 * (12 + 19 * (d * h) + 15 * (d * h) ^ 2 +
    6 * (d * h) ^ 3 + (d * h) ^ 4), ?_⟩
  ring

theorem cubic_linear_lift_quotient {d h q t : ℤ} (hd : d ≠ 0)
    (ht : t = 1 + d * h) (hq : d * q = t ^ 6 - t ^ 3) :
    d ∣ q - 3 * h := by
  subst t
  obtain ⟨k, hk⟩ := cubic_linear_lift_remainder d h
  refine ⟨k, mul_left_cancel₀ hd ?_⟩
  calc
    d * (q - 3 * h) = d * q - 3 * d * h := by ring
    _ = d ^ 2 * k := by rw [hq, hk]
    _ = d * (d * k) := by ring

theorem cubic_neighbor_discriminant (t : ℤ) :
    (2 * t ^ 3 - 1) ^ 2 = 4 * (t ^ 6 - t ^ 3) + 1 := by ring

/-- The next term in the inverse expansion. This divisibility uses no condition at 3. -/
theorem cubic_quadratic_lift {t N d h : ℤ} (ht : t = 1 + d * h)
    (hN : N = t ^ 6 - t ^ 3) :
    d ^ 3 ∣ 9 * (t - 1) - 3 * N + 4 * N ^ 2 := by
  let r := 19 + 15 * (d * h) + 6 * (d * h) ^ 2 + (d * h) ^ 3
  let p := 12 + d * h * r
  have he : N = 3 * (d * h) + (d * h) ^ 2 * p := by
    rw [hN, ht]
    dsimp [p, r]
    ring
  refine ⟨h ^ 3 * (4 * p * (6 + d * h * p) - 3 * r), ?_⟩
  rw [ht, he]
  dsimp [p]
  ring

/-- On the residue class of 1, equality of the images is equivalent to equality
of the arguments at every power of a modulus coprime to 3. -/
theorem cubic_lift_unique {d x y : ℤ} (k : ℕ) (hd : IsCoprime d 3)
    (hx : x ≡ 1 [ZMOD d]) (hy : y ≡ 1 [ZMOD d]) :
    (x ^ 6 - x ^ 3 ≡ y ^ 6 - y ^ 3 [ZMOD d ^ k]) ↔ (x ≡ y [ZMOD d ^ k]) := by
  let c := (x ^ 2 + x * y + y ^ 2) * (x ^ 3 + y ^ 3 - 1)
  have hcmod : (3 : ℤ) ≡ c [ZMOD d] := by
    have hA := ((hx.symm.pow 2).add (hx.symm.mul hy.symm)).add (hy.symm.pow 2)
    have hB := ((hx.symm.pow 3).add (hy.symm.pow 3)).sub_right 1
    exact hA.mul hB
  obtain ⟨r, hr⟩ := Int.modEq_iff_add_fac.mp hcmod
  have hc : IsCoprime d c := hr ▸ hd.add_mul_left_right r
  have hfac : (y ^ 6 - y ^ 3) - (x ^ 6 - x ^ 3) = (y - x) * c := by
    dsimp [c]
    ring
  rw [Int.modEq_iff_dvd, Int.modEq_iff_dvd, hfac]
  exact ⟨hc.pow_left.dvd_of_dvd_mul_right, fun h => dvd_mul_of_dvd_left h c⟩

end Brocard.OddCapacity
