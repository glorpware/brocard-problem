import Mathlib

/-!
Claim A8.1: a prime above 2 divides at most one of r, r + 1, r + 2, and for r > 0 the
exponent of a prime in r(r + 1)²(r + 2) is the sum of the three contributions.
-/

namespace Brocard.QuarticDepth

/-- Three successive integers allocate each prime above two to at most one factor. -/
theorem at_most_one {r p : ℕ} (h : 2 < p) :
    (p ∣ r → ¬p ∣ r+1) ∧ (p ∣ r → ¬p ∣ r+2) ∧ (p ∣ r+1 → ¬p ∣ r+2) := by
  constructor
  · intro h₁ h₂
    have hd : p ∣ 1 := by simpa using Nat.dvd_sub h₂ h₁
    have := Nat.le_of_dvd (by decide : 0 < 1) hd
    omega
  constructor
  · intro h₁ h₂
    have hd : p ∣ 2 := by simpa using Nat.dvd_sub h₂ h₁
    have := Nat.le_of_dvd (by decide : 0 < 2) hd
    omega
  · intro h₁ h₂
    have hd : p ∣ 1 := by
      have := Nat.dvd_sub h₂ h₁
      rwa [show r+2-(r+1)=1 by omega] at this
    have := Nat.le_of_dvd (by decide : 0 < 1) hd
    omega

/-- The factorization identity uses r=t−1 and N=n!/4, so no truncation occurs. -/
theorem three_valuations {N r p : ℕ} (hr : 0 < r)
    (hN : N = r * (r+1)^2 * (r+2)) :
    N.factorization p =
      r.factorization p + 2 * (r+1).factorization p + (r+2).factorization p := by
  rw [hN, Nat.factorization_mul (by positivity) (by omega),
    Nat.factorization_mul (by omega) (by positivity), Nat.factorization_pow]
  simp [two_mul]

end Brocard.QuarticDepth
