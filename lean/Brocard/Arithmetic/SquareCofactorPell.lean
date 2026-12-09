import Brocard.Arithmetic.CofactorClassification

/-!
Claim A9.13: exact normalization of every positive square-cofactor representation of a factorial.
The squarefree hypothesis forces the cofactor to divide the square part. This theorem
does not assume that the factorial plus one is a square, and does not assume abc.
-/

namespace Brocard.Packing

open Pell

/-- For a squarefree decomposition `n! = D * Y²`, a positive cofactor
representation is equivalent to a positive Pell point whose second coordinate,
multiplied by the cofactor, is exactly `Y`. -/
theorem factorial_cofactor_pell_iff {n D Y s x : ℕ}
    (hs : 0 < s) (hx : 2 ≤ x) (hd : D ≠ 0) (hy : Y ≠ 0)
    (hfree : Squarefree D) (hF : n.factorial = D * Y ^ 2) :
    n.factorial = s ^ 2 * (x ^ 2 - 1) ↔
      ∃ v : Pell.Solution₁ (D : ℤ),
        0 < v.y ∧ v.x = (x : ℤ) ∧ (Y : ℤ) = (s : ℤ) * v.y := by
  constructor
  · intro hshift
    obtain ⟨y, hyfactor⟩ := square_cofactor_divides hd hy hs.ne' hfree
      (show s ^ 2 ∣ D * Y ^ 2 from ⟨x ^ 2 - 1, hF.symm.trans hshift⟩)
    have hypos : 0 < y := by
      by_contra! hz
      have : y = 0 := by omega
      simp [this] at hyfactor
      exact hy hyfactor
    have hprod : s ^ 2 * (D * y ^ 2) = s ^ 2 * (x ^ 2 - 1) := by
      calc
        s ^ 2 * (D * y ^ 2) = D * Y ^ 2 := by rw [hyfactor]; ring
        _ = _ := hF.symm.trans hshift
    have hcancel := Nat.eq_of_mul_eq_mul_left (pow_pos hs 2) hprod
    have hx2 : 1 ≤ x ^ 2 := by nlinarith
    have he : D * y ^ 2 + 1 = x ^ 2 := by omega
    have he' : (D : ℤ) * (y : ℤ) ^ 2 + 1 = (x : ℤ) ^ 2 := by
      exact_mod_cast he
    let v : Pell.Solution₁ (D : ℤ) := Pell.Solution₁.mk x y (by linarith)
    refine ⟨v, ?_, rfl, ?_⟩
    · change (0 : ℤ) < (y : ℤ)
      exact_mod_cast hypos
    · change (Y : ℤ) = (s : ℤ) * (y : ℤ)
      exact_mod_cast hyfactor
  · rintro ⟨v, _, hvx, hY⟩
    have hv := v.prop
    rw [hvx] at hv
    have hF' : (n.factorial : ℤ) = (D : ℤ) * (Y : ℤ) ^ 2 := by
      exact_mod_cast hF
    have he : (n.factorial : ℤ) = (s : ℤ) ^ 2 * ((x : ℤ) ^ 2 - 1) := by
      calc
        (n.factorial : ℤ) = (D : ℤ) * (Y : ℤ) ^ 2 := hF'
        _ = (s : ℤ) ^ 2 * ((D : ℤ) * v.y ^ 2) := by rw [hY]; ring
        _ = (s : ℤ) ^ 2 * ((x : ℤ) ^ 2 - 1) := by congr 1; linarith
    have he' : (n.factorial : ℤ) + (s : ℤ) ^ 2 =
        (s : ℤ) ^ 2 * (x : ℤ) ^ 2 := by nlinarith [he]
    have hnat : n.factorial + s ^ 2 = s ^ 2 * x ^ 2 := by exact_mod_cast he'
    rw [Nat.mul_sub_left_distrib]
    omega

end Brocard.Packing
