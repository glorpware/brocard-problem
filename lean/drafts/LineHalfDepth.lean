import Mathlib

/-!
Claim E7.50 (ODF24). At level p^k a primitive quotient of an upper
triangular matrix with diagonal χ,1 and χ² = 1 at half depth has
quotient scalar μ with μ² = 1 at the same depth. A transvection
shows that one more digit need not hold at odd primes.

Uncompiled draft. Integer lifts of the primitive quotient covector
(a,b) satisfy the two displayed congruences. No splitting of the
triangular matrix over a nonfield is required.
-/

set_option autoImplicit false

namespace Brocard.Draft.OddImage

private theorem half_product {p x y : ℤ} (hp : Prime p) (r : ℕ)
    (hd : p ^ (2 * r + 1) ∣ x * y) : p ^ (r + 1) ∣ x ∨ p ^ (r + 1) ∣ y := by
  induction r generalizing x y with
  | zero =>
    simp only [Nat.mul_zero, Nat.zero_add, pow_one] at hd ⊢
    exact hp.dvd_or_dvd hd
  | succ r ih =>
    have hle : r + 1 + 1 ≤ 2 * (r + 1) + 1 := by omega
    by_cases hx : p ∣ x
    · by_cases hy : p ∣ y
      · obtain ⟨a, rfl⟩ := hx
        obtain ⟨b, rfl⟩ := hy
        rw [show 2 * (r + 1) + 1 = 2 + (2 * r + 1) by omega, pow_add,
          show p * a * (p * b) = p ^ 2 * (a * b) by ring] at hd
        have h := ih ((mul_dvd_mul_iff_left (pow_ne_zero 2 hp.ne_zero)).mp hd)
        rw [pow_succ' p (r + 1)]
        exact h.imp (mul_dvd_mul_left p) (mul_dvd_mul_left p)
      · exact Or.inl (hp.pow_dvd_of_dvd_mul_right _ hy ((pow_dvd_pow p hle).trans hd))
    · exact Or.inr (hp.pow_dvd_of_dvd_mul_left _ hx ((pow_dvd_pow p hle).trans hd))

/-- The characteristic polynomial annihilates the scalar on a primitive quotient. -/
theorem quotient_root {p χ t μ a b : ℤ} {k : ℕ} (hp : Prime p)
    (hprim : ¬p ∣ a ∨ ¬p ∣ b) (ha : p ^ k ∣ a * (μ - χ))
    (hb : p ^ k ∣ b * (μ - 1) - a * t) : p ^ k ∣ (μ - 1) * (μ - χ) := by
  rcases hprim with h | h
  · exact dvd_mul_of_dvd_right (hp.pow_dvd_of_dvd_mul_left k h ha) _
  · apply hp.pow_dvd_of_dvd_mul_left k h
    rw [show b * ((μ - 1) * (μ - χ)) =
      (b * (μ - 1) - a * t) * (μ - χ) + (a * (μ - χ)) * t by ring]
    exact dvd_add (dvd_mul_of_dvd_left hb _) (dvd_mul_of_dvd_left ha _)

/-- Squaring also removes any scalar sign in the chosen triangular presentation. -/
theorem quotient_half_depth {p χ t μ a b : ℤ} {k : ℕ} (hp : Prime p) (hk : 0 < k)
    (hprim : ¬p ∣ a ∨ ¬p ∣ b) (ha : p ^ k ∣ a * (μ - χ))
    (hb : p ^ k ∣ b * (μ - 1) - a * t) (hχ : p ^ ((k + 1) / 2) ∣ χ ^ 2 - 1) :
    p ^ ((k + 1) / 2) ∣ μ ^ 2 - 1 := by
  let r := (k - 1) / 2
  have hd := quotient_root hp hprim ha hb
  have he : (k + 1) / 2 = r + 1 := by dsimp [r]; omega
  rw [he] at hχ ⊢
  rcases half_product hp r ((pow_dvd_pow p (show 2 * r + 1 ≤ k by
      dsimp [r]; omega)).trans hd) with h | h
  · rw [show μ ^ 2 - 1 = (μ - 1) * (μ + 1) by ring]
    exact dvd_mul_of_dvd_left h _
  · rw [show μ ^ 2 - 1 = (μ - χ) * (μ + χ) + (χ ^ 2 - 1) by ring]
    exact dvd_add (dvd_mul_of_dvd_left h _) hχ

/-- For U(1) use the covector (−p^s,1) and the eigenvalue μ = 1−p^s.
This witnesses sharpness inside the level-k ring when s < k. -/
theorem transvection_sharp {p : ℤ} {s k : ℕ} (hp : Prime p) (hodd : ¬p ∣ 2)
    (hs : 0 < s) (hk : k ≤ 2 * s) :
    let μ := 1 - p ^ s
    p ^ k ∣ (-p ^ s) * (μ - 1) ∧ p ^ k ∣ 1 * (μ - 1) - (-p ^ s) * 1 ∧
      ¬p ^ (s + 1) ∣ μ ^ 2 - 1 := by
  dsimp only
  refine ⟨?_, ?_, ?_⟩
  · rw [show (-p ^ s) * (1 - p ^ s - 1) = p ^ (2 * s) by
      rw [mul_comm 2 s, pow_mul]; ring]
    exact pow_dvd_pow p hk
  · rw [show 1 * (1 - p ^ s - 1) - (-p ^ s) * 1 = 0 by ring]
    exact dvd_zero _
  · rw [pow_succ, show (1 - p ^ s) ^ 2 - 1 = p ^ s * (p ^ s - 2) by ring,
      mul_dvd_mul_iff_left (pow_ne_zero _ hp.ne_zero),
      dvd_sub_right (dvd_pow_self p hs.ne')]
    exact hodd

end Brocard.Draft.OddImage
