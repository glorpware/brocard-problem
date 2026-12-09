import Mathlib.Data.Nat.Factorization.Basic
import Brocard.Distances.DifferenceValuation
import Brocard.Distances.M4GapBounds

/-!
Claim M4.20: amplified prime-power valuation obstructions with unrestricted
base support. Divisors satisfying the valuation budgets obey both an exact
divisibility statement and a strict size bound. No abc hypothesis is used.
-/

namespace Brocard.CommonBase

/-- A prime-power block may be used with an arbitrary positive amplification.
The selected block is absorbed by the original multiplier or by a power of the
power multiplier. -/
theorem prime_power_valuation_obstruction {q k a F R p b i d : ℕ}
    (hq : q.Prime) (hF : 0 < F) (hR : 1 < R) (hb : 2 ≤ b) (hd : 1 ≤ d)
    (hk : k ≤ padicValNat q F) (hbudget : padicValNat q F + a * k ≤ i)
    (h₁ : F + p = b ^ i) (h₂ : F * R + p = b ^ (i + d)) :
    q ^ (a * k) ∣ (R - 1) * (b ^ d - 1) ^ a := by
  haveI : Fact q.Prime := ⟨hq⟩
  have hqF : q ^ k ∣ F := (padicValNat_dvd_iff_le hF.ne').mpr hk
  by_cases hqb : q ∣ b
  · have hval := difference_valuation hq hqb hb hd h₁ h₂
    rw [padicValNat.mul hF.ne' (by omega)] at hval
    have hbase : 1 ≤ padicValNat q b := one_le_padicValNat_of_dvd (by omega) hqb
    have hlo : i ≤ i * padicValNat q b := by
      simpa using Nat.mul_le_mul_left i hbase
    have hqR : q ^ (a * k) ∣ R - 1 :=
      (padicValNat_dvd_iff_le (by omega)).mpr (by omega)
    exact hqR.trans (dvd_mul_right _ _)
  · have hqD : q ^ k ∣ b ^ i * (b ^ d - 1) :=
      difference_identity h₁ h₂ ▸ (hqF.trans (dvd_mul_right F (R - 1)))
    have hco : (q ^ k).Coprime (b ^ i) :=
      ((hq.coprime_iff_not_dvd.mpr hqb).pow_left k).pow_right i
    have hqH : q ^ k ∣ b ^ d - 1 := hco.dvd_of_dvd_mul_left hqD
    have hpow : q ^ (a * k) ∣ (b ^ d - 1) ^ a := by
      simpa [pow_mul, Nat.mul_comm] using pow_dvd_pow_of_dvd hqH a
    exact hpow.trans (dvd_mul_left _ _)

/-- Weighted valuation blocks divide an amplified obstruction product. This
retains all selected prime multiplicities and permits arbitrary amplification. -/
theorem weighted_valuation_obstruction_dvd {B a F R p b i d : ℕ}
    (hBF : B ∣ F) (hF : 0 < F) (hR : 1 < R) (hb : 2 ≤ b) (hd : 1 ≤ d)
    (hbudget : ∀ q, q.Prime → q ∣ B → padicValNat q F + a * padicValNat q B ≤ i)
    (h₁ : F + p = b ^ i) (h₂ : F * R + p = b ^ (i + d)) :
    B ^ a ∣ (R - 1) * (b ^ d - 1) ^ a := by
  have hB : B ≠ 0 := by
    intro hzero
    rw [hzero, zero_dvd_iff] at hBF
    omega
  apply (Nat.dvd_iff_prime_pow_dvd_dvd _ _).mpr
  intro q k hq hqkB
  haveI : Fact q.Prime := ⟨hq⟩
  by_cases hkzero : k = 0
  · simp [hkzero]
  have hqBa : q ∣ B ^ a := (dvd_pow_self q hkzero).trans hqkB
  have hqB : q ∣ B := hq.dvd_of_dvd_pow hqBa
  have hkB : k ≤ a * padicValNat q B := by
    have h := (padicValNat_dvd_iff_le (pow_ne_zero a hB)).mp hqkB
    simpa [padicValNat.pow a hB] using h
  have hBFval : padicValNat q B ≤ padicValNat q F :=
    (padicValNat_dvd_iff_le hF.ne').mp ((pow_padicValNat_dvd (p := q)).trans hBF)
  have hlarge := prime_power_valuation_obstruction hq hF hR hb hd hBFval
    (hbudget q hq hqB) h₁ h₂
  exact (pow_dvd_pow q hkB).trans hlarge

/-- Exact weighted obstruction for unrestricted base support. For every
positive amplification `a`, a divisor satisfying the prime valuation budgets
has `B^a < (R - 1)^(a + 1)`. -/
theorem weighted_valuation_obstruction {B a F R p b i d : ℕ}
    (ha : 1 ≤ a) (hBF : B ∣ F) (hF : 0 < F) (hp : 0 < p) (hb : 2 ≤ b) (hd : 1 ≤ d)
    (hbudget : ∀ q, q.Prime → q ∣ B → padicValNat q F + a * padicValNat q B ≤ i)
    (h₁ : F + p = b ^ i) (h₂ : F * R + p = b ^ (i + d)) :
    B ^ a < (R - 1) ^ (a + 1) := by
  have hpow : 2 ≤ b ^ d := le_trans hb (Nat.le_pow (by omega))
  have hlt := positive_shift_multiplier_power_lt hF hp hb hd h₁ h₂
  have hR : 1 < R := by omega
  have hdiv := weighted_valuation_obstruction_dvd hBF hF hR hb hd hbudget h₁ h₂
  have hpos : 0 < (R - 1) * (b ^ d - 1) ^ a :=
    Nat.mul_pos (by omega) (Nat.pow_pos (by omega))
  have hle := Nat.le_of_dvd hpos hdiv
  have hsmall : b ^ d - 1 < R - 1 := by omega
  have hpowlt : (b ^ d - 1) ^ a < (R - 1) ^ a :=
    Nat.pow_lt_pow_left hsmall (by omega)
  calc
    B ^ a ≤ (R - 1) * (b ^ d - 1) ^ a := hle
    _ < (R - 1) * (R - 1) ^ a := Nat.mul_lt_mul_of_pos_left hpowlt (by omega)
    _ = (R - 1) ^ (a + 1) := by rw [pow_succ, Nat.mul_comm]

end Brocard.CommonBase
