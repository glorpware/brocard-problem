import drafts.TriangularMargin

/-!
Claim C10.57. Testing through order r and then all remaining lags
of row r certifies the full matrix of distances.

Uncompiled draft. Proves the full positive definiteness implication for
normalized lags and rows, including translation and zero padding.
-/

set_option autoImplicit false

namespace Brocard.Draft.Kernel

open Finset Matrix

variable {n : ℕ}

/-- Reverse the nonzero prefix of one row and discard the zero padding. -/
private theorem lag_sum (i : Fin n) (l : ℕ) (hl : l ≤ i.val)
    (g : Fin n → ℝ) (f : ℕ → ℝ)
    (hs : ∀ k : Fin n, k.val ≤ i.val → g k = f (i.val - k.val))
    (hz : ∀ k : Fin n, i.val < k.val → g k = 0) (hf : ∀ j > l, f j = 0) :
    ∑ k, g k = ∑ j ∈ range (l + 1), f j := by
  trans ∑ k ∈ univ.filter (fun k : Fin n => k.val ≤ i.val), g k
  · symm
    refine sum_subset (filter_subset _ _) ?_
    intro k hk hk'
    exact hz k (lt_of_not_ge fun h => hk' (mem_filter.mpr ⟨hk, h⟩))
  trans ∑ j ∈ range (i.val + 1), f j
  · refine sum_bij (fun k _ => i.val - k.val) ?_ ?_ ?_ ?_
    · intro k _
      exact mem_range.mpr (by omega)
    · intro k hk k' hk' h
      have he := (mem_filter.mp hk).2
      have he' := (mem_filter.mp hk').2
      exact Fin.ext (by omega)
    · intro j hj
      have hj' := mem_range.mp hj
      let k : Fin n := ⟨i.val - j, by omega⟩
      refine ⟨k, mem_filter.mpr ⟨mem_univ _, Nat.sub_le _ _⟩, ?_⟩
      change i.val - (i.val - j) = j
      omega
    · exact fun k hk => hs k (mem_filter.mp hk).2
  · symm
    refine sum_subset (range_mono (by omega)) ?_
    intro j _ hj
    rw [mem_range] at hj
    exact hf _ (by omega)

/-- The last tested row suffices for all greater orders when its extra lags pass. -/
theorem translated_rows (d : ℕ → ℝ) (w : ℕ → ℕ → ℝ) (r : ℕ)
    {D : Matrix (Fin n) (Fin n) ℝ}
    (hd : ∀ i j, D i j = d (Nat.dist i.val j.val))
    (hw : ∀ l ≤ r, w l 0 = 1) (hout : ∀ l ≤ r, ∀ j > l, w l j = 0)
    {a B e : ℝ} (hB : 0 ≤ B) (he : 0 ≤ e)
    (hrow : ∀ l ≤ r, ∑ j ∈ range (l + 1), |w l j| ≤ B)
    (hp : ∀ l ≤ r, a ≤ ∑ j ∈ range (l + 1), w l j * d j)
    (hlow : ∀ l ≤ r, ∀ t : ℕ, 0 < t → t ≤ l →
      |∑ j ∈ range (l + 1), w l j * d (Nat.dist t j)| ≤ e)
    (htail : ∀ t : ℕ, r < t → t < n →
      |∑ j ∈ range (r + 1), w r j * d (Nat.dist t j)| ≤ e)
    (hmargin : n * B * e < a) : D.PosDef := by
  let L := fun i : Fin n => min i.val r
  let A : Matrix (Fin n) (Fin n) ℝ := Matrix.of fun i k =>
    if k.val ≤ i.val then w (L i) (i.val - k.val) else 0
  have hL (i) : L i ≤ i.val := min_le_left _ _
  have hR (i) : L i ≤ r := min_le_right _ _
  have hformula (i k : Fin n) (hki : k.val ≤ i.val) :
      (A * D) i k =
        ∑ j ∈ range (L i + 1), w (L i) j * d (Nat.dist (i.val - k.val) j) := by
    rw [Matrix.mul_apply]
    refine lag_sum i _ (hL i) _ _ ?_ ?_ ?_
    · intro t ht
      have hdist : Nat.dist t.val k.val = Nat.dist (i.val - k.val) (i.val - t.val) := by
        unfold Nat.dist
        omega
      simp only [A, of_apply, if_pos ht, hd, hdist]
    · intro t ht
      simp [A, not_le.mpr ht]
    · intro j hj
      rw [hout _ (hR i) _ hj, zero_mul]
  have hsym : D.IsHermitian := by
    apply Matrix.IsHermitian.ext
    intro i j
    simp only [star_trivial, hd, Nat.dist_comm j.val i.val]
  refine triangular_margin (A := A) hsym ?_ ?_ ?_ hB he ?_ ?_ hmargin
  · intro i j hij
    have hn : ¬ j.val ≤ i.val := not_le.mpr hij
    simp [A, hn]
  · intro i
    simp [A, hw _ (hR i)]
  · intro i
    refine le_trans ?_ (hrow _ (hR i))
    apply le_of_eq
    refine lag_sum i _ (hL i) _ _ ?_ ?_ ?_
    · intro k hk
      simp [A, hk]
    · intro k hk
      simp [A, not_le.mpr hk]
    · intro j hj
      simp [hout _ (hR i) j hj]
  · intro i
    rw [hformula i i le_rfl]
    simpa only [Nat.sub_self, Nat.dist_zero_left] using hp _ (hR i)
  · intro i k hki
    have hk : k.val < i.val := hki
    rw [hformula i k hk.le]
    by_cases ht : i.val - k.val ≤ L i
    · exact hlow _ (hR i) _ (by omega) ht
    · have hr : r < i.val - k.val := by
        dsimp only [L] at ht
        omega
      have hi : r ≤ i.val := by omega
      rw [show L i = r from min_eq_right hi]
      exact htail _ hr (by omega)

end Brocard.Draft.Kernel
