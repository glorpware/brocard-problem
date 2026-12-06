import Mathlib

/-!
Claim R3.1: M = x(x+1) is solvable exactly when the least root has quotient 1.
-/

namespace Brocard.RootTransport

/-- The first positive natural number solving the consecutive-product congruence. -/
noncomputable def firstRoot (M : ℕ) (hM : 0 < M) : ℕ :=
  Nat.find (p := fun x => 0 < x ∧ M ∣ x*(x+1))
    (show ∃ x, 0 < x ∧ M ∣ x*(x+1) from ⟨M, hM, dvd_mul_right _ _⟩)

theorem first_spec {M : ℕ} (hM : 0 < M) :
    0 < firstRoot M hM ∧ M ∣ firstRoot M hM * (firstRoot M hM + 1) :=
  by
    unfold firstRoot
    exact Nat.find_spec (p := fun x => 0 < x ∧ M ∣ x*(x+1)) _

theorem first_le {M x : ℕ} (hM : 0 < M) (hx : 0 < x) (hr : M ∣ x*(x+1)) :
    firstRoot M hM ≤ x :=
  Nat.find_min' _ ⟨hx,hr⟩

/-- Quotient for the first positive root. -/
noncomputable def height (M : ℕ) (hM : 0 < M) : ℕ :=
  (firstRoot M hM * (firstRoot M hM + 1)) / M

theorem height_eq {M : ℕ} (hM : 0 < M) :
    M * height M hM = firstRoot M hM * (firstRoot M hM + 1) := by
  exact Nat.mul_div_cancel' (first_spec hM).2

theorem height_pos {M : ℕ} (hM : 0 < M) : 0 < height M hM := by
  have h := height_eq hM
  have hp := (first_spec hM).1
  by_contra! hz
  rw [show height M hM = 0 by omega, mul_zero] at h
  exact (Nat.ne_of_gt (Nat.mul_pos hp (Nat.succ_pos _))) h.symm

/-- The first root gives an exact detector for the value one. -/
theorem hit_iff_height_one {M : ℕ} (hM : 0 < M) :
    (∃ x : ℕ, x*(x+1) = M) ↔ height M hM = 1 := by
  have he := height_eq hM
  constructor
  · rintro ⟨x,hx⟩
    have hxpos : 0 < x := by
      by_contra! h
      obtain rfl : x=0 := by omega
      simp at hx
      omega
    have hle := first_le hM hxpos (hx ▸ dvd_refl M)
    have hh : M * height M hM ≤ M := by
      exact he.le.trans ((Nat.mul_le_mul hle (Nat.succ_le_succ hle)).trans hx.le)
    have := Nat.le_of_mul_le_mul_left (show M * height M hM ≤ M * 1 by simpa using hh) hM
    have := height_pos hM
    omega
  · intro h
    exact ⟨_,by simpa [h] using he.symm⟩

end Brocard.RootTransport
