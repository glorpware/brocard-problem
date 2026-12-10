import Mathlib

/-!
Standalone proof draft for R3.33 and R3.34. UNBUILT: this session did not
have Lean 4.24.0 or the pinned Mathlib checkout. Not imported by Brocard.lean.
No claim is promoted to formalized on the strength of this file.
-/

namespace Brocard.RootTransport

/-- With a supplied least positive root, strict survival is equivalent to a
single comparison. Positivity and global minimality are explicit hypotheses. -/
theorem strict_survivor_iff_draft {M T r : ℕ}
    (hr : 0 < r) (hd : M ∣ r * (r + 1))
    (hmin : ∀ x : ℕ, 0 < x → M ∣ x * (x + 1) → r ≤ x) :
    (∃ x : ℕ, 0 < x ∧ M ∣ x * (x + 1) ∧ x * (x + 1) < T) ↔
      r * (r + 1) < T := by
  constructor
  · rintro ⟨x, hx, hxd, hxt⟩
    have hle := hmin x hx hxd
    exact lt_of_le_of_lt (Nat.mul_le_mul hle (Nat.add_le_add_right hle 1)) hxt
  · intro h
    exact ⟨r, hr, hd, h⟩

set_option maxRecDepth 10000 in
set_option maxHeartbeats 2000000 in
/-- Unbuilt exact witness draft: six transitions are required at target 213.
This does not certify minimality of the target over the preceding range. -/
theorem six_step_counterexample_at_213_draft :
    let x : ℕ :=
      14989957963551678566095981439148240042647485365238071029629928798097982723741298953136180291136101492191859649216589790456274076875465165345474705214025344699516666064013875893380022607743740081787109375
    ((121 : ℕ).factorial / 4) ^ 2 < (213 : ℕ).factorial / 4 ∧
    (213 : ℕ).factorial / 4 ≤ ((122 : ℕ).factorial / 4) ^ 2 ∧
    0 < x ∧ x < (122 : ℕ).factorial / 4 ∧
    (212 : ℕ).factorial / 4 < x * (x + 1) ∧
    x * (x + 1) < (213 : ℕ).factorial / 4 ∧
    (127 : ℕ).factorial / 4 ∣ x * (x + 1) ∧
    ¬(128 : ℕ).factorial / 4 ∣ x * (x + 1) := by
  decide

end Brocard.RootTransport
