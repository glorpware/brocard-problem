import Mathlib

/-!
Claim R3.10: for a ≤ M a hit at M·a is a root below M with quotient a.
-/

namespace Brocard.RootTransport

/-- At any anchor M with future multiplier a ≤ M, a hit is already a canonical root
    below M at the anchor and has the uniquely prescribed quotient a. -/
theorem anchor_iff {M a : ℕ} (hM : 0 < M) (ha : 0 < a) (hscale : a ≤ M) :
    (∃ x : ℕ, x*(x+1) = M*a) ↔
      ∃ x : ℕ, 0 < x ∧ x < M ∧ M ∣ x*(x+1) ∧ x*(x+1)/M = a := by
  constructor
  · rintro ⟨x,hx⟩
    have hp : 0 < x := by
      by_contra! h
      obtain rfl : x=0 := by omega
      simpa using (Nat.mul_ne_zero hM.ne' ha.ne' hx.symm)
    have hl : x < M := by
      by_contra! hh
      have h1 : M*a ≤ x*x :=
        (Nat.mul_le_mul_left _ hscale).trans (Nat.mul_le_mul hh hh)
      rw [←hx] at h1
      nlinarith
    exact ⟨x,hp,hl,hx ▸ dvd_mul_right _ _, by rw [hx,Nat.mul_div_cancel_left _ hM]⟩
  · rintro ⟨x,-,-,hd,hj⟩
    exact ⟨x,by rw [←hj,Nat.mul_div_cancel' hd]⟩

end Brocard.RootTransport
