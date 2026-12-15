import drafts.FactorialGapRoots
import drafts.GapTranslateCount
import drafts.SuccessorLcm

/-!
Claim W1.14. For positive m the product of (i!)^m + 1 over consecutive
indices divides an explicit power of their least common multiple.
The exponent can be evaluated at any translation parameter D.

Uncompiled draft. This statement includes m = 1. The alternative bound
using blocks of nine in that case is in SuccessorNineBlocks.
-/

set_option autoImplicit false

namespace Brocard.Draft.FactorialGaps

open Finset

def powerSuccessor (m i : ℕ) := i.factorial ^ m + 1

theorem powered_count (n H D : ℕ) {m p : ℕ} (hm : 0 < m) (hp : p.Prime) :
    ((Icc n (n + H)).filter fun i => p ∣ powerSuccessor m i).card ≤
      (H + D + 1 + m * (D + 2).choose 3) / (D + 1) := by
  letI : Fact p.Prime := ⟨hp⟩
  let T := (Icc n (n + H)).filter fun i => p ∣ powerSuccessor m i
  have ht : T ⊆ Icc n (n + H) := filter_subset _ _
  have hh (i : ℕ) (hi : i ∈ T) : (i.factorial : ZMod p) ^ m = -1 := by
    have h := (ZMod.natCast_eq_zero_iff (powerSuccessor m i) p).mpr (mem_filter.mp hi).2
    rw [powerSuccessor, Nat.cast_add, Nat.cast_pow, Nat.cast_one] at h
    exact eq_neg_of_add_eq_zero_left h
  rw [Nat.le_div_iff_mul_le (by omega), mul_comm _ (D + 1)]
  exact translate_count ht
    (fun _ hd => powered_gap hp T hm hd (neg_ne_zero.mpr one_ne_zero) hh) D

theorem power_product (n H D : ℕ) {m : ℕ} (hm : 0 < m) :
    (Icc n (n + H)).prod (powerSuccessor m) ∣
      (Icc n (n + H)).lcm (powerSuccessor m) ^
        ((H + D + 1 + m * (D + 2).choose 3) / (D + 1)) := by
  apply ShortBlocks.prod_dvd_lcm_pow
  · exact fun _ _ => Nat.succ_ne_zero _
  · exact fun _ hp => powered_count n H D hm hp

end Brocard.Draft.FactorialGaps
