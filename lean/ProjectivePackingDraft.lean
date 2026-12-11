import Mathlib

/-!
Projective packing integer kernel — unbuilt draft, not a formalization of
the analytic count. Not imported by Brocard.lean. Lake and the pinned
toolchain are unavailable in this session.
-/
namespace Brocard.Analytic

theorem projective_det_linear_left (A B x t y u : ℤ) :
    A * (x * u - y * t) = (A * x + B * t) * u - (A * y + B * u) * t := by
  ring

theorem projective_det_linear_right (A B x t y u : ℤ) :
    B * (x * u - y * t) = x * (A * y + B * u) - y * (A * x + B * t) := by
  ring

theorem projective_det_dvd_of_bezout {A B x t y u q a b : ℤ}
    (h : a * A + b * B = 1)
    (hx : q ∣ A * x + B * t) (hy : q ∣ A * y + B * u) :
    q ∣ x * u - y * t := by
  obtain ⟨k, hk⟩ := hx
  obtain ⟨l, hl⟩ := hy
  refine ⟨a * (k * u - l * t) + b * (x * l - y * k), ?_⟩
  calc
    x * u - y * t = (a * A + b * B) * (x * u - y * t) := by rw [h, one_mul]
    _ = a * ((A * x + B * t) * u - (A * y + B * u) * t)
        + b * (x * (A * y + B * u) - y * (A * x + B * t)) := by ring
    _ = q * (a * (k * u - l * t) + b * (x * l - y * k)) := by
      rw [hk, hl]
      ring

theorem square_shift_det_product (m t r u : ℤ) :
    (m * u - r * t) * (m * u + r * t) =
      (m ^ 2 - t ^ 2) * u ^ 2 - (r ^ 2 - u ^ 2) * t ^ 2 := by
  ring

end Brocard.Analytic
