import Mathlib

/-!
Claim E3.112. The smaller prefactor is bounded by the larger
one, and each of the three terms of the shorter bound saves β
in the exponent while paying for the two divisor weights.

Uncompiled draft. Use x,m,k,d,b,g for the natural logarithms of
X, M, L, Δ, c, log X respectively. The output a is log(A/M).
The proof allows negative k, as needed for the first interval.
-/

set_option autoImplicit false

namespace Brocard.Draft.QuadraticSieve

theorem scale_margin {x m k d b g θ ρ : ℝ}
    (hx : 0 ≤ x) (hg : 0 ≤ g) (hd : 0 ≤ d) (hdx : d ≤ x) (hb : 0 ≤ b)
    (ht : 0 < θ) (ht' : θ ≤ 1 / 8) (hr : θ / 2 ≤ ρ) (hr' : ρ < θ)
    (hm : (1 + θ) * x ≤ m) (hk : k ≤ 2 * x + 2 * g - m) (hk' : k ≤ x) :
    let y := x - d
    let z := y - b
    let w := y - (m + k) / 2
    let a := min (-y + ρ * w) (-y + (1 - ρ) * w)
    let β := 2 * θ * (θ - ρ)
    let r := (θ - β) * x + 2 * g - ρ * (d + b)
    ρ * (m - k) / 2 - m ≤ a ∧
      a + z + θ * k ≤ r ∧
      a + k + θ * z ≤ r ∧
      a + (1 + 2 * θ) * min k z ≤ r := by
  let y := x - d
  let z := y - b
  let w := y - (m + k) / 2
  let a := min (-y + ρ * w) (-y + (1 - ρ) * w)
  have h₁ : a ≤ -y + ρ * w := min_le_left _ _
  have h₂ : a ≤ -y + (1 - ρ) * w := min_le_right _ _
  have hρ : 0 ≤ ρ := by linarith
  have hmx : x ≤ m := by linarith only [hm, mul_nonneg ht.le hx]
  have hmy : y ≤ m := (sub_le_self _ hd).trans hmx
  have hu : a ≤ ρ * (d + g) - (m + k) / 2 := by
    dsimp only [w, y] at h₂
    linarith only [h₂, mul_le_mul_of_nonneg_left hk hρ]
  have hm' : (k - m) / 2 ≤ -θ * x + g := by linarith only [hk, hm]
  have hk₂ : k ≤ (1 - θ) * x + 2 * g := by linarith only [hk, hm]
  have hg₁ : (2 * θ - ρ) * g ≤ 2 * g :=
    mul_le_mul_of_nonneg_right (by linarith) hg
  have hg₂ : (1 + ρ) * g ≤ 2 * g :=
    mul_le_mul_of_nonneg_right (by linarith) hg
  have hg₃ : (1 + ρ + 4 * (θ - ρ)) * g ≤ 2 * g :=
    mul_le_mul_of_nonneg_right (by linarith) hg
  let r := (θ - 2 * θ * (θ - ρ)) * x + 2 * g - ρ * (d + b)
  change ρ * (m - k) / 2 - m ≤ a ∧ a + z + θ * k ≤ r ∧
    a + k + θ * z ≤ r ∧ a + (1 + 2 * θ) * min k z ≤ r
  refine ⟨?_, ?_, ?_, ?_⟩
  · unfold a w
    apply le_min
    · linarith only [mul_le_mul_of_nonneg_left hmy (by linarith : 0 ≤ 1 - ρ)]
    · linarith only [mul_le_mul_of_nonneg_left hmy hρ,
        mul_le_mul_of_nonneg_left (hk'.trans hmx) (by linarith : 0 ≤ 1 / 2 - ρ)]
  · dsimp only [w, z, y, r] at h₁ ⊢
    have hβ := mul_nonneg (mul_nonneg ht.le hx) (by linarith : 0 ≤ 2 * ρ - θ)
    linarith only [h₁, hβ, hg₁, mul_nonneg (by linarith : 0 ≤ 1 - ρ) hb,
      mul_le_mul_of_nonneg_left hk (by linarith : 0 ≤ θ - ρ / 2),
      mul_le_mul_of_nonneg_left hm ht.le]
  · dsimp only [z, y, r]
    have hβ := mul_nonneg (mul_nonneg (sub_nonneg.mpr hr'.le) hx) (by linarith : 0 ≤ 1 - θ)
    linarith only [hu, hm', hg₂, hβ, mul_le_mul_of_nonneg_right hr'.le hb,
      mul_le_mul_of_nonneg_left hdx (by linarith : 0 ≤ 2 * ρ - θ)]
  · have hw : (1 + 2 * θ) * min k z ≤ (1 + 2 * (θ - ρ)) * k + 2 * ρ * z := by
      linarith only [
        mul_le_mul_of_nonneg_left (min_le_left k z) (by linarith : 0 ≤ 1 + 2 * (θ - ρ)),
        mul_le_mul_of_nonneg_left (min_le_right k z) (by linarith : 0 ≤ 2 * ρ)]
    dsimp only [z, y, r] at hw ⊢
    linarith only [hw, hu, hm', hg₃, mul_nonneg hρ hb,
      mul_le_mul_of_nonneg_left hk₂ (sub_nonneg.mpr hr'.le)]

end Brocard.Draft.QuadraticSieve
