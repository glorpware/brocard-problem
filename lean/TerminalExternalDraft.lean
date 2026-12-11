import Mathlib

/-!
Unbuilt auxiliary draft, 2026-12-11. This file is not imported in
Brocard.lean and has not passed the project's build or axiom audit.
It does not formalize the terminal rank, CRT or Chebotarev theorems.
-/

namespace Brocard.TerminalExternal

theorem reflected_neighbor_product (m : ℤ) :
    (1 + m) * (1 - m) = 1 - m ^ 2 := by
  ring

theorem smaller_cofactor {A B u v : ℤ}
    (hA : 0 < A) (hB : 0 < B) (hu : 0 < u) (hv : 0 < v)
    (hgap : B * v = A * u + 1) :
    (B ≤ A → u ≤ v) ∧ (A < B → v ≤ u) := by
  constructor
  · intro hAB
    by_contra h
    have h1 : 0 ≤ (A - B) * v :=
      mul_nonneg (sub_nonneg.mpr hAB) hv.le
    have h2 : 0 ≤ A * (u - v - 1) :=
      mul_nonneg hA.le (by omega)
    nlinarith only [h1, h2, hgap, hA]
  · intro hAB
    by_contra h
    have h1 : 0 ≤ (B - A - 1) * u :=
      mul_nonneg (by omega) hu.le
    have h2 : 0 ≤ B * (v - u - 1) :=
      mul_nonneg hB.le (by omega)
    nlinarith only [h1, h2, hgap, hu, hB, hAB]

end Brocard.TerminalExternal
