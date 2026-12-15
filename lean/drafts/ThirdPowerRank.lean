import drafts.QuarterPowerRank

/-!
Claim E3.95. The larger rank of the two orientations grows at
least as n^τ log n for any fixed τ strictly between zero and one third.

Uncompiled draft. A finite version in the chosen direction. The prime
supplies, the endpoint bounds and the quadratic sieve are hypotheses.
X and Y are logarithms of the row and column endpoints. Set τ = 1/3 - ε.
-/

set_option autoImplicit false

namespace Brocard.Draft.CrossResidue

open Real

private theorem third_budget {X Y L ε : ℝ} (hx : 0 < X) (hy : 0 < Y) (hl : 0 < L)
    (hu : ε < 1 / 3) (hx' : (1 - ε / 2) * L ≤ 2 * X) (hy' : (1 - ε / 2) * L ≤ Y) :
    (1 / 3 - ε / 2) * L / X + (1 / 3 - ε / 2) * L / Y ≤ 1 - ε := by
  have he : 0 ≤ 1 - ε := by linarith
  have hs := mul_nonneg (sq_nonneg ε) hl.le
  have h₁ : (1 / 3 - ε / 2) * L / X ≤ 2 * (1 - ε) / 3 := by
    apply (div_le_iff₀ hx).mpr
    linarith only [hs, mul_le_mul_of_nonneg_left hx' he]
  have h₂ : (1 / 3 - ε / 2) * L / Y ≤ (1 - ε) / 3 := by
    apply (div_le_iff₀ hy).mpr
    linarith only [hs, mul_le_mul_of_nonneg_left hy' he]
  linarith

/-- The lower bound includes the log n factor, with both endpoint costs
and an explicit allowance for the sieve constant. -/
theorem third_power {P Q U V : Finset ℕ} (hP : P ⊆ U) (hQ : Q ⊆ V)
    (hp : ∀ p ∈ P, p.Prime) (hq : ∀ q ∈ Q, q.Prime) (hd : Disjoint P Q)
    {n ε X Y H : ℝ} (hn : 1 < n) (he : 0 < ε) (hu : ε < 1 / 3)
    (hx : 0 < X) (hy : 0 < Y) (hX : (1 - ε / 2) * log n ≤ 2 * X)
    (hY : (1 - ε / 2) * log n ≤ Y) (hH : H = n ^ (1 / 3 - ε) * log n)
    (hcost : X + Y ≤ ε * H / 4)
    (hm : (⌊H / X⌋₊ : ℝ) * exp (X - (1 / 3 - ε / 2) * log n) ≤ P.card)
    (ht : (⌊H / Y⌋₊ : ℝ) * exp (Y - (1 / 3 - ε / 2) * log n) ≤ Q.card)
    (hs : SieveAt P Q ⌊H / X⌋₊ ⌊H / Y⌋₊ (exp (H + ε * H / 4))) :
    ε * (n ^ (1 / 3 - ε) * log n) / 2 ≤
      (Module.finrank (ZMod 2) (rowSpace U V) : ℝ) * log 2 := by
  let A := (1 / 3 - ε / 2) * log n
  have hl := log_pos hn
  have ha : 0 ≤ A := mul_nonneg (by linarith) hl.le
  have hh : 0 ≤ H := by
    rw [hH]
    exact mul_nonneg (rpow_nonneg (by linarith) _) hl.le
  have hsum : A / X + A / Y ≤ 1 - ε := third_budget hx hy hl hu hX hY
  have hax : A ≤ X := by
    have h : A / X ≤ 1 := by linarith only [hsum, he, div_nonneg ha hy.le]
    exact (div_le_one hx).mp h
  have hay : A ≤ Y := by
    have h : A / Y ≤ 1 := by linarith only [hsum, he, div_nonneg ha hx.le]
    exact (div_le_one hy).mp h
  have hsmall : ε ≤ 1 - A / X - A / Y := by linarith only [hsum]
  have hmono : (Module.finrank (ZMod 2) (rowSpace P Q) : ℝ) ≤
      Module.finrank (ZMod 2) (rowSpace U V) := by exact_mod_cast rank_mono hP hQ
  rw [← hH]
  apply le_trans _ (mul_le_mul_of_nonneg_right hmono (log_pos (by norm_num : (1 : ℝ) < 2)).le)
  apply le_trans _ (logarithmic_rank hp hq hd hx hy ha hh hax hay hm ht hs)
  linarith only [hcost, mul_le_mul_of_nonneg_right hsmall hh]

end Brocard.Draft.CrossResidue
