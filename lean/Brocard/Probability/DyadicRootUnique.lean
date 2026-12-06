import Mathlib
import Brocard.Probability.RootIndexTransport

/-!
Claim I1.2: two successful roots differ by at least a factor 2, so [Y, 2Y) holds at most one.
-/

namespace Brocard.Sampling

/-- Two distinct successful indices have roots separated by a factor of two. -/
theorem root_doubling {n k m u : ℕ} (hn : IsSolution n m) (hk : IsSolution k u)
    (hlt : n < k) : 2*m ≤ u := by
  have hn4 := four_le_of_hit hn
  have hF := Nat.factorial_le (show n+1 ≤ k by omega)
  rw [Nat.factorial_succ] at hF
  have hF4 := Nat.factorial_le hn4
  have hbase : 3 ≤ (4:ℕ).factorial := by decide
  have hmul := Nat.mul_le_mul_right n.factorial (show 5 ≤ n+1 by omega)
  change n.factorial+1=m^2 at hn
  change k.factorial+1=u^2 at hk
  by_contra! ht
  have hsq := Nat.pow_le_pow_left (show u+1 ≤ 2*m by omega) 2
  nlinarith

/-- A dyadic root bin contains at most one successful root. -/
theorem dyadic_root_unique {Y n k m u : ℕ} (hn : IsSolution n m) (hk : IsSolution k u)
    (hm : Y ≤ m ∧ m < 2*Y) (hu : Y ≤ u ∧ u < 2*Y) : m = u := by
  rcases lt_trichotomy n k with h | h | h
  · have := root_doubling hn hk h
    omega
  · subst k
    exact (candidate_of_hit hn).symm.trans (candidate_of_hit hk)
  · have := root_doubling hk hn h
    omega

end Brocard.Sampling
