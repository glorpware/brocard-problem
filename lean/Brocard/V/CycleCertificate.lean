-- --- Imports --- --

import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Algebra.BigOperators.Group.List.Basic

/-!
Claim V5.32. The 43 weighted cycle types on 24 letters are even, use only powers
of two as cycle lengths and have total identity coefficient one. Every
binomial moment of weighted degree below ten vanishes, and the moment counting pairs
of a two-cycle and an eight-cycle is 65536.
-/

namespace Brocard.Alternating

-- --- The signed test --- --

----------------------------------------------------------------
/-- Fixed letters fill the unused space. The last field is the signed weight. -/
structure CycleRow where
  twos : ℕ
  fours : ℕ
  eights : ℕ
  sixteens : ℕ
  coeff : ℤ

----------------------------------------------------------------
/-- Number of moved letters. -/
def CycleRow.moved (r : CycleRow) : ℕ :=
  2 * r.twos + 4 * r.fours + 8 * r.eights + 16 * r.sixteens

----------------------------------------------------------------
/-- The nonzero terms of the test on 24 letters, including the identity. -/
def cycleTest : List CycleRow :=
  [⟨0, 2, 2, 0, -3072⟩,
   ⟨0, 6, 0, 0, 4800⟩,
   ⟨2, 1, 0, 1, 16384⟩,
   ⟨2, 3, 1, 0, -22016⟩,
   ⟨4, 0, 2, 0, 768⟩,
   ⟨4, 4, 0, 0, 7216⟩,
   ⟨6, 1, 1, 0, -5760⟩,
   ⟨8, 2, 0, 0, 1780⟩,
   ⟨12, 0, 0, 0, -75⟩,
   ⟨1, 5, 0, 0, -6912⟩,
   ⟨3, 0, 0, 1, -24576⟩,
   ⟨3, 2, 1, 0, 39936⟩,
   ⟨5, 3, 0, 0, -14208⟩,
   ⟨7, 0, 1, 0, 6912⟩,
   ⟨9, 1, 0, 0, -1392⟩,
   ⟨0, 3, 1, 0, 4608⟩,
   ⟨2, 0, 2, 0, 4608⟩,
   ⟨2, 4, 0, 0, -3168⟩,
   ⟨4, 1, 1, 0, -8064⟩,
   ⟨6, 2, 0, 0, 3312⟩,
   ⟨10, 0, 0, 0, -270⟩,
   ⟨1, 0, 0, 1, 8192⟩,
   ⟨1, 2, 1, 0, -22528⟩,
   ⟨3, 3, 0, 0, 12800⟩,
   ⟨5, 0, 1, 0, -1536⟩,
   ⟨7, 1, 0, 0, 512⟩,
   ⟨0, 0, 2, 0, -2304⟩,
   ⟨0, 4, 0, 0, 5616⟩,
   ⟨2, 1, 1, 0, 10368⟩,
   ⟨4, 2, 0, 0, -9576⟩,
   ⟨8, 0, 0, 0, -9⟩,
   ⟨1, 3, 0, 0, -5760⟩,
   ⟨3, 0, 1, 0, -2304⟩,
   ⟨5, 1, 0, 0, 3744⟩,
   ⟨0, 1, 1, 0, 384⟩,
   ⟨2, 2, 0, 0, 3120⟩,
   ⟨6, 0, 0, 0, -564⟩,
   ⟨3, 1, 0, 0, -1152⟩,
   ⟨0, 2, 0, 0, -108⟩,
   ⟨4, 0, 0, 0, 243⟩,
   ⟨1, 1, 0, 0, 80⟩,
   ⟨2, 0, 0, 0, -30⟩,
   ⟨0, 0, 0, 0, 1⟩]

----------------------------------------------------------------
/-- Weighted count of choices of a specified number of cycles of each size
below ten. The binomial function is a parameter for efficient evaluation. -/
def cycleMoment (binom : ℕ → ℕ → ℕ) (a b c d : ℕ) : ℤ :=
  (cycleTest.map fun r =>
    r.coeff * (binom (24 - r.moved) a : ℤ) * binom r.twos b *
      binom r.fours c * binom r.eights d).sum

-- --- Exact verification --- --

set_option maxHeartbeats 0 in
set_option maxRecDepth 8192 in
----------------------------------------------------------------
/-- The test is supported on even types. It detects the identity and
kills every binomial moment of weight less than ten. -/
theorem cycle_test_certificate :
    cycleTest.length = 43 ∧
    (∀ r ∈ cycleTest, r.moved ≤ 24 ∧
      (r.twos + r.fours + r.eights + r.sixteens) % 2 = 0) ∧
    (cycleTest.map (fun r => if r.moved = 0 then r.coeff else 0)).sum = 1 ∧
    (∀ a b c d : ℕ, a + 2 * b + 4 * c + 8 * d < 10 →
      cycleMoment Nat.choose a b c d = 0) ∧
    cycleMoment Nat.choose 0 1 0 1 = 65536 := by
  rw [Nat.choose_eq_fast_choose]
  refine ⟨by decide +kernel, ?_, by decide +kernel, ?_, by decide +kernel⟩
  · have hs : cycleTest.all (fun r => decide (r.moved ≤ 24 ∧
        (r.twos + r.fours + r.eights + r.sixteens) % 2 = 0)) = true := by decide +kernel
    simpa only [List.all_eq_true, decide_eq_true_eq] using hs
  · have hm : ∀ a : Fin 10, ∀ b : Fin 5, ∀ c : Fin 3, ∀ d : Fin 2,
        a.val + 2 * b.val + 4 * c.val + 8 * d.val < 10 →
          cycleMoment Nat.fast_choose a.val b.val c.val d.val = 0 := by decide +kernel
    intro a b c d h
    exact hm ⟨a, by omega⟩ ⟨b, by omega⟩ ⟨c, by omega⟩ ⟨d, by omega⟩ h

end Brocard.Alternating
