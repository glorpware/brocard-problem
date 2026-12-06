import Mathlib
import Brocard.Models.FourConsecutive

/-!
Claim R1.2: m ≥ 2 is such a root exactly when 4m + 5 is a square.
-/

namespace Brocard.Quartet

/-- For nondegenerate roots, membership in the family costs exactly one more square test. -/
theorem root_iff_square {m : ℕ} (hm : 2 ≤ m) :
    (∃ t : ℕ, 0 < t ∧ m = root t) ↔ (∃ u : ℕ, u^2 = 4*m+5) := by
  constructor
  · rintro ⟨t, _, rfl⟩
    exact ⟨2*t+3, by unfold root; ring⟩
  · rintro ⟨u, hu⟩
    obtain ⟨k, hk | hk⟩ := Nat.even_or_odd' u
    · subst u
      ring_nf at hu
      omega
    · subst u
      have hmk : m+1 = k*k+k := by nlinarith
      have htwo : 2 ≤ k := by
        by_contra! h
        interval_cases k <;> simp_all
      obtain ⟨t, ht⟩ : ∃ t : ℕ, k = t+1 := ⟨k-1, by omega⟩
      subst k
      exact ⟨t, by omega, by unfold root; nlinarith⟩

end Brocard.Quartet
