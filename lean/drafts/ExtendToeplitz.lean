import drafts.MatchingGram

/-!
Claim C10.52. A positive semidefinite matrix constant on diagonals
extends to arbitrary nonnegative positions, keeping the same upper
bound on the absolute values of all entries.

Uncompiled draft. Factors through a Gram matrix and powers of a linear isometry.
Any finite list of integer positions can first be translated.
-/

set_option autoImplicit false

namespace Brocard.Draft.Kernel

open Matrix
open scoped MatrixOrder

/-- Every finite submatrix from arbitrary nonnegative positions stays positive semidefinite. -/
theorem extend_toeplitz {m : ℕ} (d : ℕ → ℝ)
    {D : Matrix (Fin (m + 1)) (Fin (m + 1)) ℝ}
    (hd : ∀ i j, D i j = d (Nat.dist i.val j.val)) (hp : D.PosSemidef) :
    ∃ r : ℕ → ℝ, (∀ k ≤ m, r k = d k) ∧ (∀ k, |r k| ≤ d 0) ∧
      ∀ n (p : Fin n → ℕ),
        (Matrix.of fun i j => r (Nat.dist (p i) (p j))).PosSemidef := by
  obtain ⟨B, hB⟩ := CStarAlgebra.nonneg_iff_eq_star_mul_self.mp hp.nonneg
  let v : Fin (m + 1) → EuclideanSpace ℝ (Fin (m + 1)) :=
    fun i => WithLp.toLp 2 (Bᵀ i)
  have hv (i j : Fin (m + 1)) : inner ℝ (v i) (v j) = d (Nat.dist i.val j.val) := by
    change inner ℝ (WithLp.toLp 2 (Bᵀ i)) (WithLp.toLp 2 (Bᵀ j)) = _
    rw [inner_matrix_col_col, ← hd]
    rw [show D = Bᴴ * B from hB]
  have heq : Matrix.gram ℝ (fun i : Fin m => v i.castSucc) =
      Matrix.gram ℝ (fun i : Fin m => v i.succ) := by
    ext i j
    simp only [gram_apply, hv, Fin.coe_castSucc, Fin.val_succ,
      Nat.succ_eq_add_one, Nat.dist_add_add_right]
  obtain ⟨T, hT⟩ := exists_isometry_of_matching_gram _ _ heq
  let w := fun k : ℕ => (T ^ k) (v 0)
  have hw (k : ℕ) (hk : k ≤ m) : w k = v ⟨k, by omega⟩ := by
    induction k with
    | zero => simp [w]
    | succ k ih =>
      have hstep : w (k + 1) = T (w k) := by
        dsimp only [w]
        rw [pow_succ'] <;> rfl
      rw [hstep, ih (by omega)]
      exact hT ⟨k, hk⟩
  let r := fun k : ℕ => inner ℝ (v 0) (w k)
  have hr (i j : ℕ) (hij : i ≤ j) : inner ℝ (w i) (w j) = r (j - i) := by
    have ha : w j = (T ^ i) (w (j - i)) := by
      change (T ^ j) (v 0) = (T ^ i * T ^ (j - i)) (v 0)
      rw [← pow_add, Nat.add_sub_of_le hij]
    rw [ha]
    exact (T ^ i).inner_map_map (v 0) (w (j - i))
  refine ⟨r, ?_, ?_, ?_⟩
  · intro k hk
    change inner ℝ (v 0) (w k) = d k
    rw [hw k hk, hv]
    exact congrArg d (Nat.dist_zero_left k)
  · intro k
    have h := abs_real_inner_le_norm (v 0) (w k)
    have hn : ‖w k‖ = ‖v 0‖ := (T ^ k).norm_map _
    rw [hn, ← real_inner_self_eq_norm_mul_norm, hv, Nat.dist_self] at h
    exact h
  · intro n p
    have hg : (Matrix.of fun i j => r (Nat.dist (p i) (p j))) =
        Matrix.gram ℝ (fun i => w (p i)) := by
      ext i j
      simp only [of_apply, gram_apply]
      rcases le_total (p i) (p j) with hij | hji
      · rw [Nat.dist_eq_sub_of_le hij, hr _ _ hij]
      · rw [Nat.dist_eq_sub_of_le_right hji, real_inner_comm, hr _ _ hji]
    rw [hg]
    exact Matrix.posSemidef_gram ℝ _

end Brocard.Draft.Kernel
