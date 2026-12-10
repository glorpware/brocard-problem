import Brocard.Analytic.WeightedSignPacking
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.RingTheory.Coprime.Lemmas

/-! Claim C5.15. Suppose distinct integers occupy the residues zero and minus
one at each of several pairwise coprime moduli. If every integer is zero at
one modulus, its logarithm and the diameter give a bound for the count. -/

namespace Brocard.Analytic

open Finset

/-- The log weights of coprime divisors of a nonzero integer sum to at most
the logarithm of any upper bound for its absolute value. -/
private theorem divisor_log_mass {π : Type*} (s : Finset π) (q : π → ℕ)
    (z : ℤ) (U : ℝ) (hz : z ≠ 0) (hU : (z.natAbs : ℝ) ≤ U)
    (hq : ∀ p ∈ s, 0 < q p)
    (hc : ∀ p ∈ s, ∀ r ∈ s, p ≠ r → (q p).Coprime (q r))
    (hd : ∀ p ∈ s, (q p : ℤ) ∣ z) :
    ∑ p ∈ s, Real.log (q p) ≤ Real.log U := by
  have hdprod : (∏ p ∈ s, (q p : ℤ)) ∣ z :=
    prod_dvd_of_coprime (fun p hp r hr hpr => (hc p hp r hr hpr).isCoprime) hd
  have hnat : (∏ p ∈ s, q p) ∣ z.natAbs := by
    apply Int.natCast_dvd.mp
    simpa only [Nat.cast_prod] using hdprod
  have hle := Nat.le_of_dvd (Int.natAbs_pos.mpr hz) hnat
  have hreal : (∏ p ∈ s, (q p : ℝ)) ≤ z.natAbs := by exact_mod_cast hle
  have hpos (p) (hp : p ∈ s) : (0 : ℝ) < q p := by exact_mod_cast hq p hp
  rw [← Real.log_prod s (fun p => (q p : ℝ)) (fun p hp => (hpos p hp).ne')]
  exact Real.log_le_log (prod_pos hpos) (hreal.trans hU)

/-- For total modulus log weight `M` and diameter `U`, the off-diagonal
correlations are at most `E = 2 log U - M`. An aligned modulus heavier than
`E` bounds the number of rows. -/
theorem divisor_packing {ι π : Type*} (rows : Finset ι) (coords : Finset π)
    (x : ι → ℤ) (q : π → ℕ) (p₀ : π) (U : ℝ)
    (hp₀ : p₀ ∈ coords) (hq : ∀ p ∈ coords, 0 < q p)
    (hc : ∀ p ∈ coords, ∀ r ∈ coords, p ≠ r → (q p).Coprime (q r))
    (hdist : ∀ i ∈ rows, ∀ j ∈ rows, i ≠ j → x i ≠ x j)
    (hdiam : ∀ i ∈ rows, ∀ j ∈ rows, i ≠ j → ((x i - x j).natAbs : ℝ) ≤ U)
    (hres : ∀ i ∈ rows, ∀ p ∈ coords, (q p : ℤ) ∣ x i ∨ (q p : ℤ) ∣ x i + 1)
    (halign : ∀ i ∈ rows, (q p₀ : ℤ) ∣ x i)
    (hheavy : 2 * Real.log U - (∑ p ∈ coords, Real.log (q p)) < Real.log (q p₀)) :
    let M := ∑ p ∈ coords, Real.log (q p)
    let E := 2 * Real.log U - M
    (rows.card : ℝ) * (Real.log (q p₀) - E) ≤ M - E := by
  classical
  let sign (i : ι) (p : π) : ℝ := if (q p : ℤ) ∣ x i then 1 else -1
  apply weighted_sign_packing rows coords sign (fun p => Real.log (q p)) p₀ _ hp₀
    (fun p _ => Real.log_natCast_nonneg _) (fun i _ p _ => by simp [sign])
    (fun i hi => by simp [sign, halign i hi]) _ hheavy
  intro i hi j hj hij
  let same (p : π) := (q p : ℤ) ∣ x i ↔ (q p : ℤ) ∣ x j
  have hmass : ∑ p ∈ coords.filter same, Real.log (q p) ≤ Real.log U := by
    apply divisor_log_mass _ q (x i - x j) U (sub_ne_zero.mpr (hdist i hi j hj hij))
      (hdiam i hi j hj hij)
    · exact fun p hp => hq p (mem_filter.mp hp).1
    · exact fun p hp r hr hpr => hc p (mem_filter.mp hp).1 r (mem_filter.mp hr).1 hpr
    · intro p hp
      obtain ⟨hp', heq⟩ := mem_filter.mp hp
      by_cases hpi : (q p : ℤ) ∣ x i
      · exact dvd_sub hpi (heq.mp hpi)
      · have hpj := (hres j hj p hp').resolve_left (fun h => hpi (heq.mpr h))
        simpa only [add_sub_add_right_eq_sub] using
          dvd_sub ((hres i hi p hp').resolve_left hpi) hpj
  calc
    _ = ∑ p ∈ coords, (2 * (if same p then Real.log (q p) else 0) - Real.log (q p)) := by
      apply sum_congr rfl
      intro p _
      by_cases hpi : (q p : ℤ) ∣ x i <;> by_cases hpj : (q p : ℤ) ∣ x j <;>
        simp [sign, same, hpi, hpj] <;> ring
    _ = 2 * (∑ p ∈ coords.filter same, Real.log (q p)) - ∑ p ∈ coords, Real.log (q p) := by
      rw [sum_sub_distrib, ← mul_sum, sum_filter]
    _ ≤ _ := by linarith

end Brocard.Analytic
