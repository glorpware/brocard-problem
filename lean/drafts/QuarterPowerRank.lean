import drafts.AmplifiedRank

/-!
Claim E3.78, quarter-power exponent. A dense prime rectangle with one
logarithmic endpoint near log n and the other above roughly log n / 3
forces binary rank at least n^(1/4 − ε) for the ambient prime matrix.

Uncompiled draft. Interval extraction, the two lower bounds for the
prime counts and the quadratic sieve estimate remain explicit inputs.
The larger endpoint may be on either side.
-/

set_option autoImplicit false

namespace Brocard.Draft.CrossResidue

open Real

/-- Deleting rows and then restricting the column coordinates cannot raise rank. -/
theorem rank_mono {P Q U V : Finset ℕ} (hP : P ⊆ U) (hQ : Q ⊆ V) :
    Module.finrank (ZMod 2) (rowSpace P Q) ≤ Module.finrank (ZMod 2) (rowSpace U V) := by
  let f : (V → ZMod 2) →ₗ[ZMod 2] (Q → ZMod 2) :=
    { toFun := fun b q => b ⟨q.val, hQ q.property⟩
      map_add' := by intros; rfl
      map_smul' := by intros; rfl }
  have hs : rowSpace P Q ≤ (rowSpace U V).map f := by
    apply Submodule.span_le.mpr
    rintro _ ⟨p, hp, rfl⟩
    exact ⟨code V p, Submodule.subset_span ⟨p, hP hp, rfl⟩, rfl⟩
  exact (Submodule.finrank_mono hs).trans (Submodule.finrank_map_le f _)

private theorem loss_budget {X Y L ε : ℝ} (hx : 0 < X) (hy : 0 < Y) (hl : 0 < L)
    (hu : ε < 1 / 4) (hx' : (1 - ε) * L ≤ 3 * X) (hy' : (1 - ε) * L ≤ Y) :
    (1 / 4 - ε / 2) * L / X + (1 / 4 - ε / 2) * L / Y ≤ 1 - ε := by
  have he : 0 ≤ 1 - ε := by linarith
  have hs := mul_nonneg (sq_nonneg ε) hl.le
  have h₁ : (1 / 4 - ε / 2) * L / X ≤ 3 * (1 - ε) / 4 := by
    apply (div_le_iff₀ hx).mpr
    linarith only [hs, mul_le_mul_of_nonneg_left hx' he]
  have h₂ : (1 / 4 - ε / 2) * L / Y ≤ (1 - ε) / 4 := by
    apply (div_le_iff₀ hy).mpr
    linarith only [hs, mul_le_mul_of_nonneg_left hy' he]
  linarith

/-- A finite form of the amplification step. Take X and Y to be the logarithms
of the upper endpoints of the two extracted intervals. -/
theorem quarter_power {P Q U V : Finset ℕ} (hP : P ⊆ U) (hQ : Q ⊆ V)
    (hp : ∀ p ∈ P, p.Prime) (hq : ∀ q ∈ Q, q.Prime) (hd : Disjoint P Q)
    {n ε X Y : ℝ} (hn : 1 < n) (he : 0 < ε) (hu : ε < 1 / 4)
    (hx : 0 < X) (hy : 0 < Y)
    (hend : ((1 - ε) * log n ≤ 3 * X ∧ (1 - ε) * log n ≤ Y) ∨
      ((1 - ε) * log n ≤ 3 * Y ∧ (1 - ε) * log n ≤ X))
    (hcost : X + Y ≤ n ^ (1 / 4 - ε)) (hlog : 1 + log 2 ≤ ε * log n / 2)
    (hm : (⌊n ^ (1 / 4 - ε) * log n / X⌋₊ : ℝ) *
      exp (X - (1 / 4 - ε / 2) * log n) ≤ P.card)
    (ht : (⌊n ^ (1 / 4 - ε) * log n / Y⌋₊ : ℝ) *
      exp (Y - (1 / 4 - ε / 2) * log n) ≤ Q.card)
    (hs : SieveAt P Q ⌊n ^ (1 / 4 - ε) * log n / X⌋₊ ⌊n ^ (1 / 4 - ε) * log n / Y⌋₊
      (exp (n ^ (1 / 4 - ε) * log n + n ^ (1 / 4 - ε) * (ε * log n / 2)))) :
    n ^ (1 / 4 - ε) ≤ (Module.finrank (ZMod 2) (rowSpace U V) : ℝ) := by
  let A := (1 / 4 - ε / 2) * log n
  have hl := log_pos hn
  have ha : 0 ≤ A := mul_nonneg (by linarith) hl.le
  have hsum : A / X + A / Y ≤ 1 - ε := by
    rcases hend with h | h
    · exact loss_budget hx hy hl hu h.1 h.2
    · rw [add_comm]
      exact loss_budget hy hx hl hu h.1 h.2
  have hax : A ≤ X := by
    have h : A / X ≤ 1 := by linarith only [hsum, he, div_nonneg ha hy.le]
    exact (div_le_one hx).mp h
  have hay : A ≤ Y := by
    have h : A / Y ≤ 1 := by linarith only [hsum, he, div_nonneg ha hx.le]
    exact (div_le_one hy).mp h
  apply le_trans _ (show (Module.finrank (ZMod 2) (rowSpace P Q) : ℝ) ≤
      Module.finrank (ZMod 2) (rowSpace U V) by exact_mod_cast rank_mono hP hQ)
  apply dyadic_rank hp hq hd hn hx hy ha hax hay hm ht hs hcost
  apply mul_le_mul_of_nonneg_left _ (rpow_nonneg (by linarith : 0 ≤ n) _)
  linarith only [hlog, mul_le_mul_of_nonneg_right hsum hl.le]

end Brocard.Draft.CrossResidue
