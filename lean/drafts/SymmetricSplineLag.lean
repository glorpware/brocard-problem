import drafts.ReflectedLag

/-!
Claim C10.60. For a symmetric height list its centered polynomial
square recovers every nonnegative-lag sum.

Uncompiled draft. Proves the coefficient identity for any reflected
integer polynomial, independently of this choice of heights.
-/

set_option autoImplicit false

namespace Brocard.Draft.Kernel

open Finset Polynomial

/-- The center is included once, and the limiting lag uses just the endpoints. -/
theorem coeff_square_lag (V : ℤ[X]) {m : ℕ} (hs : reflect m V = V)
    {k : ℕ} (hk : k ≤ m) :
    (V ^ 2).coeff (m - k) = ∑ j ∈ range (m - k + 1), V.coeff j * V.coeff (j + k) := by
  have h := coeff_reflected_lag V hk
  rw [hs, ← sq] at h
  exact h

end Brocard.Draft.Kernel
