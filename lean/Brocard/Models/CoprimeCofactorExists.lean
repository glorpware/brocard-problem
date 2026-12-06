import Mathlib
import Brocard.Problem.Statement
import Brocard.Arithmetic.ConsecutiveFactors

/-!
Claim R2.4: for every n ≥ 4 some square is n!·Q + 1 with Q > 1 coprime to n!.
-/

namespace Brocard.ExactMultiplier

/-- Every multiple of eight admits an explicit positive nonunit multiplier coprime
    to the modulus. Thus exact internal exponents do not suffice for Brown. -/
theorem universal_impostor (t : ℕ) (ht : 0 < t) :
    (4*t+1)^2 = (8*t)*(2*t+1)+1 ∧ (2*t+1).Coprime (8*t) ∧ 1 < 2*t+1 := by
  have h2 : (2*t+1).Coprime 2 := Nat.coprime_two_right.mpr ⟨t,rfl⟩
  have h0 : (2*t+1).Coprime (2*t) := (Brocard.consecutive_coprime (2*t)).symm
  constructor
  · ring
  · constructor
    · rw [show 8*t=2*(2*(2*t)) by ring]
      exact h2.mul_right (h2.mul_right h0)
    · omega

/-- For each factorial n! at n≥4 the construction has an integral parameter. -/
theorem factorial_impostor {n : ℕ} (hn : 4 ≤ n) :
    ∃ m Q : ℕ, 2 ≤ m ∧ 1 < Q ∧ Q.Coprime n.factorial ∧ m^2=n.factorial*Q+1 := by
  obtain ⟨t,ht⟩ := dvd_trans (by decide : 8 ∣ (4 : ℕ).factorial)
    (Nat.factorial_dvd_factorial hn)
  have hpos := Nat.factorial_pos n
  have hp : 0 < t := by omega
  obtain ⟨he,hc,hq⟩ := universal_impostor t hp
  exact ⟨4*t+1,2*t+1,by omega,hq,ht ▸ hc,ht ▸ he⟩

end Brocard.ExactMultiplier
