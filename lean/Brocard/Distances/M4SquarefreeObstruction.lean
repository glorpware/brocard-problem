import Mathlib.Data.Nat.Squarefree
import Brocard.Distances.DifferenceValuation
import Brocard.Distances.M4GapBounds

/-!
Claim M4.19: a squarefree divisor formed from prime valuations of the smaller
number not divisible by the first exponent must fit below `(R - 1)^2`.
The theorem imposes no prime-support bound and uses no abc hypothesis.
-/

namespace Brocard.CommonBase

private theorem squarefree_dvd_of_prime_dvd {B X : ℕ} (hB : Squarefree B)
    (h : ∀ q, q.Prime → q ∣ B → q ∣ X) : B ∣ X := by
  by_cases hX : X = 0
  · simp [hX]
  apply (Nat.factorization_le_iff_dvd hB.ne_zero hX).mp
  intro q
  by_cases hq : q.Prime
  · by_cases hqB : q ∣ B
    · rw [Nat.factorization_eq_one_of_squarefree hB hq hqB]
      exact (hq.dvd_iff_one_le_factorization hX).mp (h q hq hqB)
    · rw [Nat.factorization_eq_zero_of_not_dvd hqB]
      omega
  · rw [Nat.factorization_eq_zero_of_non_prime _ hq]
    omega

/-- A prime whose multiplicity in `F` is incompatible with the first exponent
must divide either the power multiplier minus one or the original multiplier
minus one. It need not divide both, or be absent from the base. -/
theorem valuation_residue_prime_obstruction {q F R p b i d : ℕ}
    (hq : q.Prime) (hqF : q ∣ F) (hF : 0 < F) (hR : 1 < R)
    (hb : 2 ≤ b) (hd : 1 ≤ d) (hres : ¬ i ∣ padicValNat q F)
    (h₁ : F + p = b ^ i) (h₂ : F * R + p = b ^ (i + d)) :
    q ∣ (b ^ d - 1) * (R - 1) := by
  haveI : Fact q.Prime := ⟨hq⟩
  by_cases hqb : q ∣ b
  · have hqR : q ∣ R - 1 := by
      by_contra hqR
      have hval := difference_valuation hq hqb hb hd h₁ h₂
      rw [padicValNat.mul hF.ne' (by omega),
        padicValNat.eq_zero_of_not_dvd hqR, add_zero] at hval
      exact hres ⟨padicValNat q b, hval⟩
    exact hqR.trans (dvd_mul_left _ _)
  · have hqD : q ∣ b ^ i * (b ^ d - 1) :=
      difference_identity h₁ h₂ ▸ (hqF.trans (dvd_mul_right F (R - 1)))
    have hqH : q ∣ b ^ d - 1 :=
      ((hq.coprime_iff_not_dvd.mpr hqb).pow_right i).dvd_of_dvd_mul_left hqD
    exact hqH.trans (dvd_mul_right _ _)

/-- The complete squarefree product of any incompatible prime valuations
divides the product of the two multiplier-minus-one factors. -/
theorem squarefree_valuation_obstruction_dvd {B F R p b i d : ℕ}
    (hB : Squarefree B) (hBF : B ∣ F) (hF : 0 < F) (hR : 1 < R)
    (hb : 2 ≤ b) (hd : 1 ≤ d)
    (hres : ∀ q, q.Prime → q ∣ B → ¬ i ∣ padicValNat q F)
    (h₁ : F + p = b ^ i) (h₂ : F * R + p = b ^ (i + d)) :
    B ∣ (b ^ d - 1) * (R - 1) := by
  apply squarefree_dvd_of_prime_dvd hB
  intro q hq hqB
  exact valuation_residue_prime_obstruction hq (hqB.trans hBF) hF hR hb hd
    (hres q hq hqB) h₁ h₂

/-- A uniform exact obstruction with unrestricted base support: the squarefree
part formed from first-exponent-incompatible valuations is below `(R - 1)^2`.
For `i ≥ 2`, all primes of valuation one are eligible. -/
theorem squarefree_valuation_obstruction {B F R p b i d : ℕ}
    (hB : Squarefree B) (hBF : B ∣ F) (hF : 0 < F) (hp : 0 < p)
    (hb : 2 ≤ b) (hd : 1 ≤ d)
    (hres : ∀ q, q.Prime → q ∣ B → ¬ i ∣ padicValNat q F)
    (h₁ : F + p = b ^ i) (h₂ : F * R + p = b ^ (i + d)) :
    B < (R - 1) ^ 2 := by
  have hpow : 2 ≤ b ^ d := le_trans hb (Nat.le_pow (by omega))
  have hlt := positive_shift_multiplier_power_lt hF hp hb hd h₁ h₂
  have hR : 1 < R := by omega
  have hdiv := squarefree_valuation_obstruction_dvd hB hBF hF hR hb hd hres h₁ h₂
  have hpos : 0 < (b ^ d - 1) * (R - 1) := Nat.mul_pos (by omega) (by omega)
  have hle := Nat.le_of_dvd hpos hdiv
  have hsmall : b ^ d - 1 < R - 1 := by omega
  nlinarith

end Brocard.CommonBase
