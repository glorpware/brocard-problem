import Lean

/-!
Valuation inequalities for the abc argument on the shift m^k − n!.
A band's weight is multiplied by ten, corresponding to weights 7/10 and 3/10
on the two reduced endpoints. The finite sums concern coefficients in the
prime number theorem, independent of any factorial index or solution.
-/

namespace Brocard.ShiftValuationBands

/-- Ten times the least local cost for a factorial valuation with residue r. -/
def weight (k r : Nat) : Nat :=
  min (7 * r) (3 * (k - r))

/-- Removing the common divisor leaves exactly one of the two truncated differences. -/
theorem residue_weight_le_cost (k j e : Nat) :
    weight k (j % k) ≤ 7 * (j - k * e) + 3 * (k * e - j) := by
  have hdecomp := Nat.mod_add_div j k
  by_cases h : e ≤ j / k
  · have hle := Nat.mul_le_mul_left k h
    have hr : j % k ≤ j - k * e := by omega
    exact Nat.le_trans (Nat.min_le_left _ _) (by omega)
  · have hle := Nat.mul_le_mul_left k (show j / k + 1 ≤ e by omega)
    rw [Nat.mul_succ] at hle
    have hr : k - j % k ≤ k * e - j := by omega
    exact Nat.le_trans (Nat.min_le_right _ _) (by omega)

/-- One lower weight works across all exponents at least eleven on the first ten bands. -/
theorem eleven_weight_le_cost (k j e : Nat) (hk : 11 ≤ k) (hj : j ≤ 10) :
    weight 11 j ≤ 7 * (j - k * e) + 3 * (k * e - j) := by
  have h := residue_weight_le_cost k j e
  rw [Nat.mod_eq_of_lt (show j < k by omega)] at h
  unfold weight at *
  omega

/-- Partial sum of weights divided by ten and by j(j+1), for 1 ≤ j ≤ bands. -/
def bandSum (k : Nat) : Nat → Rat
  | 0 => 0
  | j + 1 => bandSum k j +
      (weight k ((j + 1) % k) : Rat) / (10 * (j + 1) * (j + 2) : Nat)

/-- Both exact lower sums and their margins after fixing the abc exponent. -/
theorem band_margins :
    bandSum 10 17 = 40948337 / 40840800 ∧
    bandSum 11 10 = 30873 / 30800 ∧
    (1001 / 1000 : Rat) < (999 / 1000 : Rat) * bandSum 10 17 ∧
    (1001 / 1000 : Rat) < (999 / 1000 : Rat) * bandSum 11 10 := by
  decide +kernel

end Brocard.ShiftValuationBands
#print axioms Brocard.ShiftValuationBands.residue_weight_le_cost
#print axioms Brocard.ShiftValuationBands.eleven_weight_le_cost
#print axioms Brocard.ShiftValuationBands.band_margins
