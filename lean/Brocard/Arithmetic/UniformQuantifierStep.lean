import Mathlib

/-!
Claim A7.4: a statement that holds eventually for each fixed modulus, and eventually for
all moduli above some H, holds eventually for all moduli at once. The two analytic
hypotheses are assumed.
-/

namespace Brocard.Distribution

open Filter

/-- Abstract quantifier step for the absolute-error law. The two hypotheses
are the fixed-modulus estimate and the uniform large-modulus error bound. -/
theorem uniform_from_fixed_and_tail {good : ℕ → ℕ → ℕ → Prop}
    (hfixed : ∀ h r, r < h → ∀ᶠ n in atTop, good n h r)
    (htail : ∃ H, ∀ᶠ n in atTop, ∀ h, H ≤ h → ∀ r, r < h → good n h r) :
    ∀ᶠ n in atTop, ∀ h r, r < h → good n h r := by
  obtain ⟨H, ht⟩ := htail
  have hsmall : ∀ᶠ n in atTop, ∀ h : Fin H, ∀ r : Fin h.val, good n h.val r.val :=
    eventually_all.2 (fun h => eventually_all.2 (fun r => hfixed h.val r.val r.isLt))
  filter_upwards [ht, hsmall] with n ht hs
  intro h r hr
  by_cases hH : h < H
  · exact hs ⟨h,hH⟩ ⟨r,hr⟩
  · exact ht h (by omega) r hr

end Brocard.Distribution
