import Mathlib

/-!
# Claim C9.6 — square divisibility for a common factor

Status: unverified draft. This source was written without access to the pinned
Lean/Lake toolchain and has not been compiled. It must not be described as a
formalized result until a successful pinned-toolchain build and audit.

The mathematical statement is an integer polynomial identity; it assumes no
abc, announcement hypothesis, or factorial-specific input.
-/

namespace Brocard.Analytic

/-- A common factor of two roots divides their scaled difference twice. -/
theorem common_factor_sq_dvd_scaled_difference
    {g u v R : ℤ}
    (hu : g ∣ u) (hv : g ∣ v)
    (h : v * (v + 1) = R * (u * (u + 1))) :
    g ^ 2 ∣ R * u - v := by
  rcases hu with ⟨a, rfl⟩
  rcases hv with ⟨b, rfl⟩
  refine ⟨b ^ 2 - R * a ^ 2, ?_⟩
  calc
    R * (g * a) - g * b =
        (g * b) * (g * b + 1) - R * (g * a) ^ 2 - g * b := by
      rw [h]
      ring
    _ = g ^ 2 * (b ^ 2 - R * a ^ 2) := by ring

end Brocard.Analytic
