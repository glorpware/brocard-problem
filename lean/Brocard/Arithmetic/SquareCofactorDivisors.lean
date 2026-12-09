import Brocard.Arithmetic.SquareCofactorPell

/-!
Claim A9.14: the unrestricted divisor classification at a Brown point. The original
`factorial_cofactor_classification` treats Pell indices one and two. Here every
positive index is allowed, and the admissible indices are exactly its divisors.
-/

namespace Brocard.Packing

open Pell

/-- Positive Pell points whose second coordinate divides the coordinate of `u^k`
are exactly the positive powers indexed by divisors of `k`. -/
theorem pell_cofactor_divisor_iff {D : ℤ} (u v : Pell.Solution₁ D)
    (hu : Pell.IsFundamental u) (hx : 0 < v.x) (hy : 0 < v.y) (k : ℕ) :
    v.y ∣ (u ^ k).y ↔ ∃ j : ℕ, 0 < j ∧ j ∣ k ∧ v = u ^ j := by
  constructor
  · intro hdiv
    obtain ⟨j, rfl⟩ := hu.eq_pow_of_nonneg hx hy.le
    have hj : 0 < j := by
      by_contra! h
      have hj0 : j = 0 := by omega
      simp [hj0] at hy
    exact ⟨j, hj, (coordinate_dvd_iff u hu hj).mp hdiv, rfl⟩
  · rintro ⟨j, _, hdiv, rfl⟩
    exact divides_at_multiple u hdiv

/-- Every square-cofactor representation at a Brown point is uniquely indexed
by a positive divisor of its Pell index. The cofactor is determined by the exact
equation `Y = s * (u^j).y`; no approximation or division convention is used. -/
theorem factorial_cofactor_divisor_iff {n D Y s x k : ℕ}
    (hs : 0 < s) (hx : 2 ≤ x) (hd : D ≠ 0) (hy : Y ≠ 0)
    (hfree : Squarefree D) (hF : n.factorial = D * Y ^ 2)
    (u : Pell.Solution₁ (D : ℤ)) (hu : Pell.IsFundamental u)
    (hY : (u ^ k).y = (Y : ℤ)) :
    n.factorial = s ^ 2 * (x ^ 2 - 1) ↔
      ∃! j : ℕ, 0 < j ∧ j ∣ k ∧ (u ^ j).x = (x : ℤ) ∧
        (Y : ℤ) = (s : ℤ) * (u ^ j).y := by
  constructor
  · intro hshift
    obtain ⟨v, hvy, hvx, hfactor⟩ :=
      (factorial_cofactor_pell_iff hs hx hd hy hfree hF).mp hshift
    have hvxpos : 0 < v.x := by rw [hvx]; positivity
    have hdiv : v.y ∣ (u ^ k).y :=
      ⟨(s : ℤ), by rw [hY, hfactor, mul_comm]⟩
    obtain ⟨j, hj, hjk, rfl⟩ :=
      (pell_cofactor_divisor_iff u v hu hvxpos hvy k).mp hdiv
    refine ⟨j, ⟨hj, hjk, hvx, hfactor⟩, ?_⟩
    intro i hi
    have heq : (u ^ i).y = (u ^ j).y := by
      apply mul_left_cancel₀ (show (s : ℤ) ≠ 0 by exact_mod_cast hs.ne')
      exact hi.2.2.2.symm.trans hfactor
    have heq' : (i : ℤ) = (j : ℤ) := hu.y_strictMono.injective (by simpa using heq)
    exact_mod_cast heq'
  · rintro ⟨j, ⟨hj, _, hxj, hfactor⟩, _⟩
    apply (factorial_cofactor_pell_iff hs hx hd hy hfree hF).mpr
    refine ⟨u ^ j, ?_, hxj, hfactor⟩
    simpa using Pell.Solution₁.y_zpow_pos hu.x_pos hu.2.1
      (show (0 : ℤ) < (j : ℤ) by exact_mod_cast hj)

end Brocard.Packing
