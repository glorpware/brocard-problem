import Mathlib

/-!
Claim A9.31. Finite integer certificate for the seven binary squareclass
Fourier recurrences. The coefficient table is the one in A9.25.
This source is a draft; it has not been built in the pinned project.
-/

namespace Brocard.Packing

private abbrev Vec := ℤ × ℤ × ℤ × ℤ

private def step (i : Fin 7) (v : Vec) : Vec :=
  let (a, b, c, d) := v
  match i.val with
  | 0 => (a+b, c-d, -a+b, c+d)
  | 1 => (a+b, c-d, -a-b, -c+d)
  | 2 => (a+b, c+d, a-b, -c+d)
  | 3 => (a+b, -c-d, a+b, -c-d)
  | 4 => (a+b, -c+d, -a+b, -c-d)
  | 5 => (a+b, -c+d, -a-b, c-d)
  | _ => (a+b, -c-d, a-b, c-d)

private def vec (i : Fin 7) : ℕ → Vec
  | 0 => (1, 1, 1, 1)
  | t+1 => step i (vec i t)

private def scale (a : ℤ) (v : Vec) : Vec :=
  (a*v.1, a*v.2.1, a*v.2.2.1, a*v.2.2.2)

private abbrev sqBound (v : Vec) (b : ℤ) : Prop :=
  v.1^2 ≤ b ∧ v.2.1^2 ≤ b ∧ v.2.2.1^2 ≤ b ∧ v.2.2.2^2 ≤ b

/-- The nontrivial Fourier recurrence has a 24-step scaling period
after four steps, the finite square bounds, and a sharpness witness. -/
set_option maxRecDepth 10000 in
set_option maxHeartbeats 0 in
theorem binary_fourier_certificate :
    (∀ i : Fin 7, vec i 28 = scale 4096 (vec i 4)) ∧
    (∀ i : Fin 7, ∀ t : Fin 28,
      sqBound (vec i t.val) (4 * (2 : ℤ)^t.val)) ∧
    (-(vec 0 7).1 + (vec 1 7).1 - (vec 2 7).1 + (vec 3 7).1 -
      (vec 4 7).1 + (vec 5 7).1 - (vec 6 7).1 = 32) := by
  decide +kernel

end Brocard.Packing
