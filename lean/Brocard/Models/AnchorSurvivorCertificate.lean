import Mathlib.Tactic

/-!
Claim R3.25. An empty finite list of size-bounded anchor roots surviving an
intermediate divisor is a sound exclusion certificate for the target.

Completeness of the supplied anchor list remains an explicit hypothesis. This
theorem does not certify the Python-generated lists or their reported ranges.
-/

namespace Brocard.RootTransport

/-- Roots retained after the exact target-size bound and a quotient divisibility
test. The same fixed anchor representatives are used at every later stage. -/
def anchorSurvivors (roots : Finset ℕ) (M target divisor : ℕ) : Finset ℕ :=
  roots.filter fun r ↦ 0 < r ∧ r * (r + 1) ≤ target ∧ divisor ∣ r * (r + 1) / M

/-- If a complete list of size-eligible positive canonical anchor roots has no survivors
after any divisor of the final multiplier is imposed, the target cannot be a
consecutive product. The integer target-size comparison is part of the filter. -/
theorem anchor_survivor_certificate {M A D : ℕ} {roots : Finset ℕ}
    (hM : 0 < M) (hA : 0 < A) (hscale : A ≤ M) (hD : D ∣ A)
    (hcomplete : ∀ r : ℕ, 0 < r → r < M → M ∣ r * (r + 1) →
      r * (r + 1) ≤ M * A → r ∈ roots)
    (hempty : anchorSurvivors roots M (M * A) D = ∅) :
    ¬∃ x : ℕ, x * (x + 1) = M * A := by
  intro hsol
  obtain ⟨x, hxeq⟩ := hsol
  have hxpos : 0 < x := by
    by_contra! hz
    have hzero : x = 0 := by omega
    have hpos := Nat.mul_pos hM hA
    simp [hzero] at hxeq
    omega
  have hxlt : x < M := by
    by_contra! hge
    have hsize : M * A ≤ x * x :=
      (Nat.mul_le_mul_left M hscale).trans (Nat.mul_le_mul hge hge)
    nlinarith
  have hxdvd : M ∣ x * (x + 1) := hxeq ▸ dvd_mul_right M A
  have hxquot : x * (x + 1) / M = A := by
    rw [hxeq, Nat.mul_div_cancel_left _ hM]
  have hxmem := hcomplete x hxpos hxlt hxdvd hxeq.le
  have hsurv : x ∈ anchorSurvivors roots M (M * A) D := by
    simp only [anchorSurvivors, Finset.mem_filter]
    exact ⟨hxmem, hxpos, hxeq.le, by rwa [hxquot]⟩
  simp [hempty] at hsurv

end Brocard.RootTransport
