import Lean

/-! Claim E3.3.
Polynomial identities for the factorial Frey curve and its 2-isogenous quotient.
They use the integral parameter `A = 32 * u` to avoid division. The statements
concern Weierstrass invariants. The reduction argument in the accompanying note
establishes local minimality and computes the conductor.
-/
namespace Brocard.FactorialFrey

universe u

variable {R : Type u} [Lean.Grind.CommRing R]

/-- Invariants (c₄, c₆, Δ) for y² + xy = x³ + a₂x² + a₄x + a₆. -/
def invariants (a₂ a₄ a₆ : R) : R × R × R :=
  let b₂ := 1 + 4 * a₂
  let b₄ := 2 * a₄
  let b₆ := 4 * a₆
  let b₈ := a₆ + 4 * a₂ * a₆ - a₄ ^ 2
  (b₂ ^ 2 - 24 * b₄,
   -b₂ ^ 3 + 36 * b₂ * b₄ - 216 * b₆,
   -b₂ ^ 2 * b₈ - 8 * b₄ ^ 3 - 27 * b₆ ^ 2 + 9 * b₂ * b₄ * b₆)

/-- Invariants after the integral change of variables on the original Frey curve. -/
theorem original_invariants (u : R) :
    let A := 32 * u
    invariants (-8 * u) (-2 * u) 0 =
      (A * (A + 1) + 1,
       (A - 1) * (16 * u + 1) * (2 * A + 1),
       (2 * u * (A + 1)) ^ 2) := by
  dsimp [invariants]
  simp only [Prod.mk.injEq]
  refine ⟨?_, ?_, ?_⟩ <;> grind

/-- Invariants after normalizing the quotient by the rational point (0,0). -/
theorem quotient_invariants (u : R) :
    let A := 32 * u
    invariants (16 * u) (2 * u * (A + 6)) (2 * u * (8 * u + 1)) =
      (A ^ 2 - 14 * A + 1,
       (A - 1) * (A ^ 2 + 34 * A + 1),
       -2 * u * (A + 1) ^ 4) := by
  dsimp [invariants]
  simp only [Prod.mk.injEq]
  refine ⟨?_, ?_, ?_⟩ <;> grind

/-- Clearing x⁴ from the 2-isogeny equation avoids division at its kernel. -/
theorem quotient_map_identity (x y b c : R)
    (hy : y ^ 2 = x ^ 3 + b * x ^ 2 + c * x) :
    let f := x ^ 2 + b * x + c
    y ^ 2 * (x ^ 2 - c) ^ 2 =
      x * (f ^ 3 - 2 * b * x * f ^ 2 + (b ^ 2 - 4 * c) * x ^ 2 * f) := by
  rw [hy]
  grind

/-- Clearing the denominators in c₆² = c₄³ − 1728Δ exposes the square 4N+1. -/
theorem factorial_invariant_obstruction (N : R) :
    4 * (N + 1) ^ 3 - 27 * N ^ 2 = (N - 2) ^ 2 * (4 * N + 1) := by
  grind

/-- The normalized invariants of the twist attached to 4N+1 = d r². -/
theorem squarefree_twist_invariants (a₂ a₄ d N r : R)
    (hd : d * r ^ 2 = 4 * N + 1)
    (h₂ : 1 + 4 * a₂ = d * r) (h₄ : 16 * a₄ = N * d) :
    (invariants a₂ a₄ 0).1 = d * (N + 1) ∧
      256 * (invariants a₂ a₄ 0).2.2 = N ^ 2 * d ^ 3 := by
  have hs : (1 + 4 * a₂) ^ 2 = d * (4 * N + 1) := by
    rw [h₂, ← hd]
    grind
  have hdiff : (1 + 4 * a₂) ^ 2 - 64 * a₄ = d := by
    grind
  constructor
  · dsimp [invariants]
    grind
  · calc
      256 * (invariants a₂ a₄ 0).2.2 =
          (16 * a₄) ^ 2 * ((1 + 4 * a₂) ^ 2 - 64 * a₄) := by
            dsimp [invariants]
            grind
      _ = N ^ 2 * d ^ 3 := by rw [hdiff, h₄]; grind

end Brocard.FactorialFrey
