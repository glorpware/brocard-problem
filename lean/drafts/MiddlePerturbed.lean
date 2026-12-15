import drafts.MiddleForward
import drafts.MiddleFraction
import drafts.MiddleRadius

/-!
Claim B8.109. For any split n! = 4UV with positive U and V > 1,
even a perturbed positive input to the continued fraction gives the
same square decision, provided the error is strictly below (√2−1)/V.

Uncompiled draft. The theorem uses the actual Mathlib stream. Either
ordering of the factors and a terminating continued fraction are allowed.
It uses both coordinates of the retained column.
-/

set_option autoImplicit false

namespace Brocard.Draft.Middle

open GenContFract Real

private theorem retained_test {n U V : ℕ} (hn : 4 ≤ n) (hu : 0 < U)
    (hv : 1 < V) (hsplit : n.factorial = 4 * (U * V)) {R : ℝ}
    (hrad : |R - √((U : ℝ) * V) / V| < (√2 - 1) / V)
    {i : ℕ} {f : IntFractPair ℝ} (C : Columns R i)
    (hs : IntFractPair.stream R i = some f) (hlt : C.z ^ 2 < (V : ℤ))
    (hnext : f.fr = 0 ∨ (V : ℤ) ≤ (⌊f.fr⁻¹⌋ * C.z + C.d) ^ 2) :
    (∃ m : ℕ, Brocard.IsSolution n m) ↔
      0 < C.a ∧ |(V : ℤ) * C.a ^ 2 - U * C.z ^ 2| = C.a * C.z := by
  have hc : IsCoprime C.a C.z := by
    let s := C.a * C.d - C.b * C.z
    refine ⟨s * C.d, -(s * C.b), ?_⟩
    unfold s
    linarith only [C.det]
  constructor
  · rintro ⟨m, hm⟩
    obtain ⟨h, he, _⟩ := (Brocard.solution_iff_consecutive (by omega : 2 ≤ n)).mp hm
    have hN : U * V = h * (h + 1) := by omega
    have hh : 0 < h := by
      have hp := Nat.mul_pos hu (show 0 < V by omega)
      rw [hN] at hp
      exact Nat.pos_of_mul_pos_right hp
    obtain ⟨a, z, r, q, ha, hz, hr, hzq, hu', hv', hg⟩ :=
      split_neighbor_factors hv hh hN
    have hp : (U : ℝ) * V = (h : ℝ) * (h + 1) := by exact_mod_cast hN
    have hu₁ : (U : ℝ) = a * (r : ℝ) := by exact_mod_cast hu'
    have hv₁ : (V : ℝ) = z * (q : ℝ) := by exact_mod_cast hv'
    rw [hp] at hrad
    have hb := inside_radius (by exact_mod_cast (show 1 ≤ h by omega))
      (by exact_mod_cast (show 0 < V by omega)) hrad
    rw [hv₁] at hb
    rw [hu₁, hv₁] at hp
    have hq := hz.trans hzq
    have ho := errors_opposite (by exact_mod_cast ha) (by exact_mod_cast hz)
      (by exact_mod_cast hr) (by exact_mod_cast hq) (by exact_mod_cast hh)
      hp (by exact_mod_cast hg) hb.1 hb.2
    obtain ⟨hca, hcz⟩ := located hz hzq hv' hg ho C hs hlt hnext
    subst a
    subst z
    refine ⟨ha, (fraction_test ha hz hc).mpr ⟨r, q, hu', hv', ?_⟩⟩
    rcases sq_eq_one_iff.mp hg with h₁ | h₁ <;> rw [h₁] <;> norm_num
  · rintro ⟨ha, ht⟩
    exact solution_of_fraction (by exact_mod_cast hsplit) ha C.pos hc ht

/-- Search only the live column whose denominator is below the cutoff
and whose successor, if present, reaches or exceeds it. -/
theorem solution_iff_perturbed {n U V : ℕ} (hn : 4 ≤ n) (hu : 0 < U)
    (hv : 1 < V) (hsplit : n.factorial = 4 * (U * V)) {R : ℝ} (hr : 0 < R)
    (hrad : |R - √((U : ℝ) * V) / V| < (√2 - 1) / V) :
    (∃ m : ℕ, Brocard.IsSolution n m) ↔
      ∃ (i : ℕ) (f : IntFractPair ℝ) (C : Columns R i),
        IntFractPair.stream R i = some f ∧ C.z ^ 2 < (V : ℤ) ∧
        (f.fr = 0 ∨ (V : ℤ) ≤ (⌊f.fr⁻¹⌋ * C.z + C.d) ^ 2) ∧
        0 < C.a ∧ |(V : ℤ) * C.a ^ 2 - U * C.z ^ 2| = C.a * C.z := by
  constructor
  · intro h
    obtain ⟨i, f, C, hs, hlt, hnext⟩ := last_or_final hv hr
    exact ⟨i, f, C, hs, hlt, hnext,
      (retained_test hn hu hv hsplit hrad C hs hlt hnext).mp h⟩
  · rintro ⟨i, f, C, hs, hlt, hnext, h⟩
    exact (retained_test hn hu hv hsplit hrad C hs hlt hnext).mpr h

end Brocard.Draft.Middle
