import Mathlib

/-!
Claim B3.20. A nonsquare unit after removing a prime square obstructs a
square root modulo the prime cube. The general implication is accompanied by
the factorial certificates at (n,p)=(23,47) and (562,563).

Proof source for Lean 4.24.0 / Mathlib v4.24.0. Build and axiom-audit state
is recorded in the claim registry. This file covers only the cubic core of the
higher-power analysis, not the full p-adic criterion.
-/

namespace Brocard.LocalSquares

/-- A square congruent to `p^2 * u` modulo `p^3` makes `u` a square modulo `p`.
No assertion that `u` is a unit is needed for this implication. -/
theorem unit_square_of_square_mod_prime_cube {p u m : ℕ} (hp : p.Prime)
    (h : m ^ 2 ≡ p ^ 2 * u [MOD p ^ 3]) : IsSquare (u : ZMod p) := by
  have hmod : p ∣ p ^ 3 := ⟨p ^ 2, by ring⟩
  have hrhs : p ∣ p ^ 2 * u := ⟨p * u, by ring⟩
  have hm : p ∣ m := hp.dvd_of_dvd_pow ((h.dvd_iff hmod).mpr hrhs)
  rcases hm with ⟨w, rfl⟩
  rw [mul_pow, show p ^ 3 = p ^ 2 * p by ring] at h
  have hunit : w ^ 2 ≡ u [MOD p] :=
    Nat.ModEq.mul_left_cancel' (pow_ne_zero 2 hp.ne_zero) h
  have hz : (w : ZMod p) ^ 2 = (u : ZMod p) := by
    simpa only [Nat.cast_pow] using
      (ZMod.natCast_eq_natCast_iff' (w ^ 2) u p).2 hunit
  exact (isSquare_iff_exists_sq _).2 ⟨(w : ZMod p), hz.symm⟩

/-- The cubic unit obstruction excludes every natural square root modulo `p^3`.
It is stronger than merely proving that the particular integer is not square. -/
theorem nonsquare_mod_prime_cube_of_nonsquare_unit {p u A : ℕ}
    (hp : p.Prime) (hu : ¬ IsSquare (u : ZMod p))
    (hA : A ≡ p ^ 2 * u [MOD p ^ 3]) :
    ∀ m : ℕ, ¬ m ^ 2 ≡ A [MOD p ^ 3] := by
  intro m hm
  exact hu (unit_square_of_square_mod_prime_cube hp (hm.trans hA))

/-- An ordinary integer square would also give a square at every modulus. -/
theorem nonsquare_of_prime_cubic_unit {p u A : ℕ}
    (hp : p.Prime) (hu : ¬ IsSquare (u : ZMod p))
    (hA : A ≡ p ^ 2 * u [MOD p ^ 3]) : ¬ IsSquare A := by
  rintro ⟨m, hm⟩
  apply nonsquare_mod_prime_cube_of_nonsquare_unit hp hu hA m
  simpa only [hm, pow_two] using (Nat.ModEq.refl (m * m) :
    m * m ≡ m * m [MOD p ^ 3])

private instance prime47 : Fact (Nat.Prime 47) := ⟨by norm_num⟩
private instance prime563 : Fact (Nat.Prime 563) := ⟨by norm_num⟩

private theorem nineteen_nonsquare_mod47 : ¬ IsSquare (19 : ZMod 47) := by
  rw [ZMod.euler_criterion _ (by decide : (19 : ZMod 47) ≠ 0)]
  decide +kernel

private theorem two_ninety_nonsquare_mod563 : ¬ IsSquare (290 : ZMod 563) := by
  rw [ZMod.euler_criterion _ (by decide : (290 : ZMod 563) ≠ 0)]
  decide +kernel

set_option maxRecDepth 5000 in
set_option maxHeartbeats 0 in
private theorem factorial23_prime_cube_residue :
    (23 : ℕ).factorial + 1 ≡ 47 ^ 2 * 19 [MOD 47 ^ 3] := by
  decide +kernel

set_option maxRecDepth 5000 in
set_option maxHeartbeats 0 in
private theorem factorial562_prime_cube_residue :
    (562 : ℕ).factorial + 1 ≡ 563 ^ 2 * 290 [MOD 563 ^ 3] := by
  decide +kernel

/-- At 23 the modulus 47 squared accepts zero, but 47 cubed rejects every root. -/
theorem factorial23_passes_square_fails_cube :
    ((23 : ℕ).factorial + 1) % (47 ^ 2) = 0 ∧
      ∀ m : ℕ, ¬ m ^ 2 ≡ (23 : ℕ).factorial + 1 [MOD 47 ^ 3] := by
  constructor
  · decide +kernel
  · exact nonsquare_mod_prime_cube_of_nonsquare_unit
      (Fact.out : Nat.Prime 47) nineteen_nonsquare_mod47 factorial23_prime_cube_residue

set_option maxRecDepth 5000 in
set_option maxHeartbeats 0 in
/-- The Wilson-prime zero at 563 also fails at the cube, despite passing the square. -/
theorem factorial562_passes_square_fails_cube :
    ((562 : ℕ).factorial + 1) % (563 ^ 2) = 0 ∧
      ∀ m : ℕ, ¬ m ^ 2 ≡ (562 : ℕ).factorial + 1 [MOD 563 ^ 3] := by
  constructor
  · decide +kernel
  · exact nonsquare_mod_prime_cube_of_nonsquare_unit
      (Fact.out : Nat.Prime 563) two_ninety_nonsquare_mod563 factorial562_prime_cube_residue

/-- Check the general implication and both factorial instances together. -/
theorem cubic_obstruction_and_controls :
    (∀ p u A : ℕ, p.Prime → ¬ IsSquare (u : ZMod p) →
      A ≡ p ^ 2 * u [MOD p ^ 3] → ∀ m : ℕ, ¬ m ^ 2 ≡ A [MOD p ^ 3]) ∧
    (((23 : ℕ).factorial + 1) % (47 ^ 2) = 0 ∧
      ∀ m : ℕ, ¬ m ^ 2 ≡ (23 : ℕ).factorial + 1 [MOD 47 ^ 3]) ∧
    (((562 : ℕ).factorial + 1) % (563 ^ 2) = 0 ∧
      ∀ m : ℕ, ¬ m ^ 2 ≡ (562 : ℕ).factorial + 1 [MOD 563 ^ 3]) :=
  ⟨fun _ _ _ => nonsquare_mod_prime_cube_of_nonsquare_unit,
    factorial23_passes_square_fails_cube, factorial562_passes_square_fails_cube⟩

end Brocard.LocalSquares
