import Mathlib.Data.Nat.Factorial.Basic
import Mathlib.Data.Nat.Choose.Basic
import Brocard.Distances.PrimeInMultiplier

/-!
Claim M4.4: if p > 0 and n! + p = b^i, (n+t)! + p = b^(i+d), then some prime of b exceeds
t.
-/

namespace Brocard.CommonBase

private theorem not_dvd_pred {q A : ℕ} (hq : q.Prime) (hA : 1 ≤ A)
    (h : q ∣ A) : ¬ q ∣ A-1 := by
  intro h'
  have hD := Nat.dvd_sub h h'
  have hOne : A-(A-1)=1 := by omega
  exact hq.not_dvd_one (hOne ▸ hD)

/-- Translating two distinct factorials up to powers of one base forces a base
prime larger than the distance of the factorial indices. -/
theorem factorial_pair_span {b i d n t p : ℕ} (hp : 0 < p)
    (h₁ : n.factorial+p=b^i) (h₂ : (n+t).factorial+p=b^(i+d)) :
    ∃ q, q.Prime ∧ q ∣ b ∧ t < q := by
  let R := (n+1).ascFactorial t
  have hR : 1 ≤ R := Nat.ascFactorial_pos n t
  have hF := Nat.factorial_pos n
  rw [← Nat.factorial_mul_ascFactorial] at h₂
  obtain ⟨q,hq,hqb,hpred⟩ := prime_in_multiplier hF hp h₁ h₂
  refine ⟨q,hq,hqb,?_⟩
  by_contra! ht
  have hdiv : q ∣ R := (Nat.dvd_factorial hq.pos ht).trans (Nat.factorial_dvd_ascFactorial _ _)
  exact not_dvd_pred hq hR hdiv hpred

end Brocard.CommonBase
