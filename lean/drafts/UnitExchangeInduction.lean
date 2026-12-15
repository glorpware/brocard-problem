import drafts.UnitExchangeValuation

/-!
Claim A4.67. At any fixed prime, the two valuation inequalities
at one step imply the first inequality at the next step. Exchanging
the coordinates gives the other one.

Uncompiled draft of the induction after the initial estimate.
The variables r, (u,v), (z,w), (a,b) are the entries at t−2, t−1,
t and t+1 respectively. The output g is the first entry at t+2.
We need the estimate only for g ≠ 0.
-/

set_option autoImplicit false

namespace Brocard.Draft.UnitHeight.Exchange

private theorem small_step {x y a b c d e g : ℤ}
    (hx : x ≤ min c d) (hn : 0 ≤ x) (hy : 0 ≤ y)
    (ha : min c (x + 4 * y) ≤ 2 * a) (hb : min d (y + 4 * x) ≤ 2 * b)
    (he : 4 * d ≤ e) (hd : 0 ≤ d) (hg : min e (a + 4 * b) ≤ x + g) :
    min e (a + 4 * b) ≤ 2 * g := by
  have h₁ : x ≤ 2 * a := by omega
  have h₂ : x ≤ 2 * b := by omega
  omega

variable {ℓ : ℕ} [Fact ℓ.Prime]

private theorem direct_estimate {z g a b E : ℚ}
    (hz : z ≠ 0) (hg : g ≠ 0) (h : z * g = a * b ^ 4 - E) :
    min (padicValRat ℓ E) (padicValRat ℓ a + 4 * padicValRat ℓ b) ≤
      padicValRat ℓ z + padicValRat ℓ g := by
  have h₁ := (self_bound ℓ a).mul ((self_bound ℓ b).pow 4)
  norm_num only [Nat.cast_ofNat] at h₁
  have h₂ := (h₁.weaken (min_le_right (padicValRat ℓ E) _)).sub
    ((self_bound ℓ E).weaken (min_le_left _ _))
  rw [← h] at h₂
  rw [← padicValRat.mul hz hg]
  exact h₂ (mul_ne_zero hz hg)

/-- The step of (5) using only coefficient valuations and earlier quotients. -/
theorem valuation_step {r u v z w a b g C₀ C D C₁ : ℚ}
    (hr : r ≠ 0) (hu : u ≠ 0) (hv : v ≠ 0) (hz : z ≠ 0) (hg : g ≠ 0)
    (hc₀ : C₀ ≠ 0) (h₀ : u * v ^ 4 = r * z + C₀)
    (h₁ : u * a = z * w ^ 4 - C) (h₂ : v * b = w * z ^ 4 - D)
    (h₃ : z * g = a * b ^ 4 - C₁) (h₄ : C₁ * C₀ = -(C * D ^ 4))
    (hr' : 0 ≤ padicValRat ℓ r) (hz' : 0 ≤ padicValRat ℓ z) (hw : 0 ≤ padicValRat ℓ w)
    (ha : min (padicValRat ℓ C) (padicValRat ℓ z + 4 * padicValRat ℓ w) ≤
      2 * padicValRat ℓ a)
    (hb : min (padicValRat ℓ D) (padicValRat ℓ w + 4 * padicValRat ℓ z) ≤
      2 * padicValRat ℓ b)
    (hcn : 0 ≤ padicValRat ℓ C₀)
    (hc : padicValRat ℓ C₀ ≤ min (padicValRat ℓ C) (padicValRat ℓ D))
    (hcd : padicValRat ℓ C ≤ 2 * padicValRat ℓ D)
    (hdc : padicValRat ℓ D ≤ 2 * padicValRat ℓ C)
    (he : padicValRat ℓ C₁ =
      padicValRat ℓ C + 4 * padicValRat ℓ D - padicValRat ℓ C₀) :
    min (padicValRat ℓ C₁) (padicValRat ℓ a + 4 * padicValRat ℓ b) ≤
      2 * padicValRat ℓ g := by
  have hd : 0 ≤ padicValRat ℓ D := (hcn.trans hc).trans (min_le_right _ _)
  have he' : 4 * padicValRat ℓ D ≤ padicValRat ℓ C₁ := by omega
  by_cases hx : padicValRat ℓ z ≤ min (padicValRat ℓ C) (padicValRat ℓ D)
  · exact small_step hx hz' hw ha hb he' hd (direct_estimate hz hg h₃)
  have hx' : padicValRat ℓ C₀ < padicValRat ℓ (r * z) := by
    rw [padicValRat.mul hr hz]
    omega
  have hne : r * z + C₀ ≠ 0 := by
    rw [← h₀]
    exact mul_ne_zero hu (pow_ne_zero 4 hv)
  have hv₀ : padicValRat ℓ (u * v ^ 4) = padicValRat ℓ C₀ := by
    rw [h₀, padicValRat.add_eq_min hne (mul_ne_zero hr hz) hc₀ hx'.ne',
      min_eq_right hx'.le]
  have hh : AtLeast ℓ (4 * padicValRat ℓ D) (u * v ^ 4 * g) :=
    combined_bound hz h₀ h₁ h₂ h₃ h₄ hw (by omega) (by omega)
      ((self_bound ℓ r).weaken hr') le_rfl (by omega)
  have hl := hh (mul_ne_zero (mul_ne_zero hu (pow_ne_zero 4 hv)) hg)
  rw [padicValRat.mul (mul_ne_zero hu (pow_ne_zero 4 hv)) hg, hv₀] at hl
  omega

end Brocard.Draft.UnitHeight.Exchange
