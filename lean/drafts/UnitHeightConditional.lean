import drafts.UnitHeightAbcGap

/-!
Claim A4.79. Under ordinary integer abc, two distinct accepted
assignments at height H ≥ 2 force N ≪ H^(839/197+ε) for each ε > 0.

Uncompiled draft of the obstruction on subsequential logarithmic
exponents. Extracting the data from a sequence of assignments and
bounding the two actual relative differences remain written arguments.
The abc cost, possible zero quotients and final exponent comparison
are treated here.
-/

set_option autoImplicit false

namespace Brocard.Draft.UnitHeight.Exchange

/-- The limits are taken to base X, with r for R and t for T.
The two input exponents have maximum a and minimum b.
Once t < 1 + a, neither fourth-power quotient can be negative.
The two cases are a zero quotient and two positive quotients. -/
structure HeightLimits where
  r : ℝ
  t : ℝ
  a : ℝ
  b : ℝ
  b_nonneg : 0 ≤ b
  large : a ≤ t
  product : 2 + 3 * t + a + b ≤ r
  first : GapExponent (a - 1)
  alternatives : t < 1 + a →
    (GapExponent (b - 1) ∧ 5 * b ≤ 3 * (t - b)) ∨
    (1 + 2 * t ≤ a + 3 * b ∧ GapExponent (t + 2 * a - 2 * b - 2))

theorem HeightLimits.bound (w : HeightLimits) (habc : Brocard.AbcBound) :
    51 / 7 ≤ w.r := by
  by_contra! hr
  have h₁ := w.first.nonneg habc
  have ht : w.t < 10 / 7 := by linarith only [w.b_nonneg, w.product, hr, h₁]
  rcases w.alternatives (by linarith) with ⟨hz, hz'⟩ | ⟨hp, hp'⟩
  · linarith only [hz.nonneg habc, hz', ht]
  · have h₂ := hp'.nonneg habc
    have ha : 8 + w.t ≤ 8 * w.a := by linarith only [h₂, hp]
    have hl : 8 / 7 ≤ w.t := by linarith only [ha, w.large]
    linarith only [hp, ha, hl, w.product, hr]

/-- If R ≥ H^(51/197+ε), then the limiting r satisfies
(4(51/197+ε)−1)r ≤ 51/197+ε. This contradicts the abc bound. -/
theorem conditional_exponent (w : HeightLimits) (habc : Brocard.AbcBound)
    {ε : ℝ} (he : 0 < ε) :
    (839 / 197 + ε - 4) < (4 * (839 / 197 + ε - 4) - 1) * w.r := by
  have h := mul_le_mul_of_nonneg_left (w.bound habc)
    (show 0 ≤ 4 * (839 / 197 + ε - 4) - 1 by linarith)
  linarith only [h, he]

end Brocard.Draft.UnitHeight.Exchange
