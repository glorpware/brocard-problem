import Mathlib.Data.Nat.Factorial.Basic
import Mathlib.Data.Nat.GCD.Basic
import Mathlib.Tactic

/-!
Claim W1.1 — Common divisors of factorial successors

For positive indices i < j, the gcd of i! + 1 and j! + 1 is the gcd of
i! + 1 and j!/i! − 1. Its square is at most j! + 1. Adjacent terms are coprime.
-/

namespace Brocard.FactorialSuccessor

/-- Subtracting the larger successor from a multiple of the smaller one
replaces it by the factorial ratio minus one in the gcd. -/
theorem gcd_eq_tail {i j : ℕ} (hij : i ≤ j) :
    (i.factorial + 1).gcd (j.factorial + 1) =
      (i.factorial + 1).gcd (j.factorial / i.factorial - 1) := by
  let r := j.factorial / i.factorial
  have hprod : i.factorial * r = j.factorial :=
    Nat.mul_div_cancel' (Nat.factorial_dvd_factorial hij)
  have hr : 0 < r := Nat.div_pos (Nat.factorial_le hij) (Nat.factorial_pos i)
  have hsum : (i.factorial + 1) * r = j.factorial + r := by
    rw [add_mul, one_mul, hprod]
  have hle : j.factorial + 1 ≤ (i.factorial + 1) * r := by omega
  have hdiff : (i.factorial + 1) * r - (j.factorial + 1) = r - 1 := by omega
  change _ = (i.factorial + 1).gcd (r - 1)
  rw [← hdiff, Nat.gcd_sub_left_right_of_dvd _ hle (dvd_mul_right _ _)]

/-- A divisor of the first successor occurs again exactly when it divides
the product of the intervening factors minus one. -/
theorem dvd_iff_dvd_tail {d i j : ℕ} (hij : i ≤ j) (hi : d ∣ i.factorial + 1) :
    d ∣ j.factorial + 1 ↔ d ∣ j.factorial / i.factorial - 1 := by
  simpa [Nat.dvd_gcd_iff, hi] using
    (congrArg (d ∣ ·) (gcd_eq_tail hij)).to_iff

/-- A nontrivial divisor of a factorial successor exceeds its index. -/
theorem index_lt_divisor {d j : ℕ} (hd : 1 < d) (hj : d ∣ j.factorial + 1) : j < d := by
  by_contra! hle
  have hfac := Nat.dvd_factorial (by omega : 0 < d) hle
  have hone : d ∣ 1 := (Nat.dvd_add_iff_right hfac).mpr hj
  exact (Nat.le_of_dvd (by decide : 0 < 1) hone).not_gt hd

/-- Between distinct positive indices, every common divisor is smaller
than the factorial ratio, and its square is at most the larger successor. -/
theorem common_divisor_bounds {d i j : ℕ} (hi : 0 < i) (hij : i < j)
    (hdi : d ∣ i.factorial + 1) (hdj : d ∣ j.factorial + 1) :
    d < j.factorial / i.factorial ∧ d ^ 2 ≤ j.factorial + 1 := by
  let r := j.factorial / i.factorial
  have hprod : i.factorial * r = j.factorial :=
    Nat.mul_div_cancel' (Nat.factorial_dvd_factorial hij.le)
  have hlt : i.factorial < j.factorial := (Nat.factorial_lt hi).mpr hij
  have hr : 1 < r := by
    by_contra! h
    have := Nat.mul_le_mul_left i.factorial h
    omega
  have htail : d ∣ r - 1 := (dvd_iff_dvd_tail hij.le hdi).mp hdj
  have hdr := Nat.le_of_dvd (show 0 < r - 1 by omega) htail
  have hda := Nat.le_of_dvd (Nat.succ_pos _) hdi
  refine ⟨by omega, ?_⟩
  cases d with
  | zero => simp
  | succ k =>
    have h := Nat.mul_le_mul (show k ≤ i.factorial by omega) (show k + 2 ≤ r by omega)
    nlinarith only [h, hprod]

/-- Every common divisor is strictly below j to the power j − i. -/
theorem common_divisor_lt_gap_power {d i j : ℕ} (hi : 0 < i) (hij : i < j)
    (hdi : d ∣ i.factorial + 1) (hdj : d ∣ j.factorial + 1) :
    d < j ^ (j - i) := by
  have htail := Nat.descFactorial_eq_div (Nat.sub_le j i)
  rw [show j - (j - i) = i by omega] at htail
  exact ((common_divisor_bounds hi hij hdi hdj).1).trans_le
    (htail ▸ Nat.descFactorial_le_pow j (j - i))

/-- Consecutive positive indices have coprime factorial successors. -/
theorem adjacent_coprime {i : ℕ} (hi : 0 < i) :
    (i.factorial + 1).Coprime ((i + 1).factorial + 1) := by
  let g := (i.factorial + 1).gcd ((i + 1).factorial + 1)
  change g = 1
  have hpos : 0 < g := Nat.gcd_pos_of_pos_left _ (Nat.succ_pos _)
  have hdi : g ∣ i.factorial + 1 := Nat.gcd_dvd_left ..
  have hdj : g ∣ (i + 1).factorial + 1 := Nat.gcd_dvd_right ..
  have hupper := common_divisor_lt_gap_power hi (Nat.lt_succ_self i) hdi hdj
  simp at hupper
  by_contra h
  have hlower := index_lt_divisor (show 1 < g by omega) hdj
  omega

/-- W1.1. The gcd equals the tail gcd, its square is bounded by the larger
factorial successor, and adjacent positive indices have coprime successors. -/
theorem gcd_overlap {i j : ℕ} (hi : 0 < i) (hij : i < j) :
    (i.factorial + 1).gcd (j.factorial + 1) =
      (i.factorial + 1).gcd (j.factorial / i.factorial - 1) ∧
    ((i.factorial + 1).gcd (j.factorial + 1)) ^ 2 ≤ j.factorial + 1 ∧
    (i.factorial + 1).Coprime ((i + 1).factorial + 1) :=
  ⟨gcd_eq_tail hij.le,
    (common_divisor_bounds hi hij (Nat.gcd_dvd_left ..) (Nat.gcd_dvd_right ..)).2,
    adjacent_coprime hi⟩

end Brocard.FactorialSuccessor
