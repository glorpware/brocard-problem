import Mathlib

/-!
Claim A3.1: if a and b are coprime and a prime power divides a·b, then it divides a or
it divides b: each prime-power block goes wholly to one side.
-/

namespace Brocard

theorem prime_power_partition {p e a b : ℕ} (pp : p.Prime) (hab : a.Coprime b)
    (h : p ^ e ∣ a * b) : p ^ e ∣ a ∨ p ^ e ∣ b := by
  by_cases hp : p ∣ a
  · have hnot : ¬p ∣ b := fun hpb =>
      (Nat.Prime.not_coprime_iff_dvd.mpr ⟨p, pp, hp, hpb⟩) hab
    have hc : (p ^ e).Coprime b := (pp.coprime_pow_of_not_dvd (m := e) hnot).symm
    exact Or.inl (hc.dvd_mul_right.mp h)
  · have hc : (p ^ e).Coprime a := (pp.coprime_pow_of_not_dvd (m := e) hp).symm
    exact Or.inr (hc.dvd_mul_left.mp h)

end Brocard
