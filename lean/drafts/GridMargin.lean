import drafts.TranslatedRows

/-!
Claim C10.57. The finite row and residual tests at scale 10²⁰
make the matrix of normalized lags positive definite.

Uncompiled draft. Uses tests 2 and 3 as explicit inequalities after embedding
in the reals. Includes the numerical strict margin and all translations.
-/

set_option autoImplicit false

namespace Brocard.Draft.Kernel

open Finset Matrix

/-- In this statement W stores P on the diagonal and −f at positive lags.
Writing all inequalities over the reals admits integer data by inclusion. -/
theorem grid_margin (n : ℕ) (hn : n = 13284) (P : ℝ) (hP : P = 10 ^ 20)
    (W : ℕ → ℕ → ℝ) (z : ℕ → ℝ)
    (hw : ∀ l ≤ 528, W l 0 = P)
    (hout : ∀ l ≤ 528, ∀ j > l, W l j = 0)
    (hrow : ∀ l ≤ 528, ∑ j ∈ range (l + 1), |W l j| ≤ 3000 * P)
    (hp : ∀ l ≤ 528, 75 * P ^ 2 ≤ ∑ j ∈ range (l + 1), W l j * z j)
    (hlo : ∀ l ≤ 528, ∀ t : ℕ, 0 < t → t ≤ l →
      |∑ j ∈ range (l + 1), W l j * z (Nat.dist t j)| ≤ 10 ^ 28)
    (ht : ∀ t : ℕ, 528 < t → t < n →
      |∑ j ∈ range (528 + 1), W 528 j * z (Nat.dist t j)| ≤ 10 ^ 28) :
    (Matrix.of fun i j : Fin n => z (Nat.dist i.val j.val) / P).PosDef := by
  have hpos : 0 < P := by
    rw [hP]
    norm_num
  let d := fun j => z j / P
  let w := fun l j => W l j / P
  have scaled (l : ℕ) (p : ℕ → ℕ) :
      (∑ j ∈ range (l + 1), w l j * d (p j)) =
      (∑ j ∈ range (l + 1), W l j * z (p j)) / P ^ 2 := by
    rw [Finset.sum_div]
    refine sum_congr rfl fun j _ => ?_
    dsimp only [w, d]
    rw [div_mul_div_comm, sq]
  have err (l t : ℕ)
      (h : |∑ j ∈ range (l + 1), W l j * z (Nat.dist t j)| ≤ 10 ^ 28) :
      |∑ j ∈ range (l + 1), w l j * d (Nat.dist t j)| ≤ 1 / 10 ^ 12 := by
    rw [scaled l (Nat.dist t), abs_div, abs_of_pos (sq_pos_of_pos hpos),
      div_le_iff₀ (sq_pos_of_pos hpos)]
    refine h.trans ?_
    rw [hP]
    norm_num
  refine translated_rows d w 528 (a := 75) (B := 3000) (e := 1 / 10 ^ 12)
    (fun _ _ => rfl) ?_ ?_ (by norm_num) (by norm_num) ?_ ?_ ?_ ?_ ?_
  · intro l hl
    exact (congrArg (fun y => y / P) (hw l hl)).trans (div_self hpos.ne')
  · intro l hl j hj
    simp [w, hout _ hl _ hj]
  · intro l hl
    simp only [w, abs_div, abs_of_pos hpos, ← Finset.sum_div]
    exact (div_le_iff₀ hpos).mpr (hrow l hl)
  · intro l hl
    rw [scaled l (fun j => j), le_div_iff₀ (sq_pos_of_pos hpos)]
    exact hp l hl
  · exact fun l hl t ht₁ ht₂ => err l t (hlo l hl t ht₁ ht₂)
  · exact fun t ht₁ ht₂ => err 528 t (ht t ht₁ ht₂)
  · rw [hn]
    norm_num

end Brocard.Draft.Kernel
