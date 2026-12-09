import Lean

/-! Auxiliary implications for claims E1.29 and E1.41.

Plain statements: below the elementary height floor the trivial estimate F ≤ n^n
cannot contradict the radical-free square bound (`radical_free_height_floor`, E1.29);
a constant that already exceeds the whole slope-two right side makes every later
slope weaker (`large_constant_dormant`, E1.29); the product bound transfers from
radical R to radical tR (`transfer_adjacent_product`, E1.41). The analytic primorial
and Stirling bounds are separate written steps.

This file is a standalone check of auxiliary implications. It is not imported by
`Brocard.lean`, so it is outside `lake build`, `Audit.lean`, `AuditAll.lean` and the
project check, and no claim's `formalized` status rests on it. To compile it by
hand, run `lake env lean HeightCutoffBoundary.lean` in the `lean` folder. The theorems are
elementary steps; the claims named above have written proofs that use them. -/

namespace Brocard.CutoffBoundary

/-- At or below the elementary height floor, even the radical-free square
upper bound cannot be contradicted by the trivial estimate F ≤ n^n. -/
theorem radical_free_height_floor {F n T M : Nat}
    (hF : F ≤ n ^ n) (hn : n ≤ 2 ^ T) (hsize : T * n ≤ 2 * M) :
    F ≤ (2 ^ M) ^ 2 := by
  calc
    F ≤ n ^ n := hF
    _ ≤ (2 ^ T) ^ n := Nat.pow_le_pow_left hn _
    _ = 2 ^ (T * n) := (Nat.pow_mul _ _ _).symm
    _ ≤ 2 ^ (2 * M) := Nat.pow_le_pow_right (by decide) hsize
    _ = (2 ^ M) ^ 2 := by rw [Nat.mul_comm, Nat.pow_mul]

/-- If the entire initial slope-two right side fits below the next constant,
every later slope with a nontrivial radical factor is weaker there. -/
theorem large_constant_dormant {B K P C Q : Nat}
    (hB : B ≤ K * P ^ 2) (hC : K * P ^ 2 ≤ C) (hQ : 1 ≤ Q) :
    B ≤ C * Q := by
  calc
    B ≤ K * P ^ 2 := hB
    _ ≤ C := hC
    _ = C * 1 := (Nat.mul_one C).symm
    _ ≤ C * Q := Nat.mul_le_mul_left C hQ


/-- If the radical grows from R to tR, the excess inequality transfers
the exact factorial product bound to the larger height. The analytic input
is packaged as t(a+1) ≤ U, valid for b ≤ C R^s and s ≥ 1. -/
theorem transfer_adjacent_product {F a t U : Nat} (ht : 1 ≤ t)
    (hexcess : F ≤ 4 * t * a * (a + 1)) (hheight : t * (a + 1) ≤ U) :
    F ≤ 4 * (U - 1) * U := by
  have ha : a + 1 ≤ U := calc
    a + 1 = 1 * (a + 1) := (Nat.one_mul _).symm
    _ ≤ t * (a + 1) := Nat.mul_le_mul_right _ ht
    _ ≤ U := hheight
  have hleft : a ≤ U - 1 := by omega
  calc
    F ≤ 4 * t * a * (a + 1) := hexcess
    _ = (4 * a) * (t * (a + 1)) := by ac_rfl
    _ ≤ (4 * (U - 1)) * U := Nat.mul_le_mul (Nat.mul_le_mul_left 4 hleft) hheight

end Brocard.CutoffBoundary

#print axioms Brocard.CutoffBoundary.radical_free_height_floor
#print axioms Brocard.CutoffBoundary.large_constant_dormant

#print axioms Brocard.CutoffBoundary.transfer_adjacent_product
