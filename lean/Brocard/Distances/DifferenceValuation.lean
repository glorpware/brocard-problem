import Mathlib.NumberTheory.Padics.PadicVal.Basic
import Mathlib.Tactic.Positivity
import Brocard.Distances.DifferenceIdentity

/-!
Claim M4.2: a prime q of b divides F·(R−1) exactly i·v_q(b) times.
-/

namespace Brocard.CommonBase

private theorem not_dvd_pred {q A : ℕ} (hq : q.Prime) (hA : 1 ≤ A)
    (h : q ∣ A) : ¬ q ∣ A-1 := by
  intro h'
  have hD := Nat.dvd_sub h h'
  have hOne : A-(A-1)=1 := by omega
  exact hq.not_dvd_one (hOne ▸ hD)

/-- At a pair of same-base powers, the first base power uses precisely the full
multiplicities of all base primes in the unshifted difference. -/
theorem difference_valuation {q b i d F R p : ℕ} (hq : q.Prime) (hqb : q ∣ b)
    (hb : 2 ≤ b) (hd : 1 ≤ d)
    (h₁ : F+p=b^i) (h₂ : F*R+p=b^(i+d)) :
    padicValNat q (F*(R-1))=i*padicValNat q b := by
  haveI : Fact q.Prime := ⟨hq⟩
  have hpow : 1 < b^d := Nat.one_lt_pow (by omega) (by omega)
  have hqpow := hqb.trans (dvd_pow_self b (show d≠0 by omega))
  rw [difference_identity h₁ h₂, padicValNat.mul (by positivity) (by omega),
    padicValNat.pow _ (by omega), padicValNat.eq_zero_of_not_dvd (not_dvd_pred hq (by omega) hqpow)]
  omega

end Brocard.CommonBase
