import Mathlib

/-!
Claim A4.67. Two consecutive exchanges can be combined without
division by the middle entry. At a prime where its valuation is
large, this gives the lower bound in the induction, even at a
shared prime of the original coefficients.

Uncompiled draft of the identity (4) and its valuation estimate.
Mathlib assigns valuation zero to zero. The predicate AtLeast
treats zero as satisfying every lower bound instead.
-/

set_option autoImplicit false

namespace Brocard.Draft.UnitHeight.Exchange

/-- The quotient of the difference of fourth powers by z, in factored form. -/
def correction (z w D : ℚ) : ℚ :=
  w * z ^ 3 * ((w * z ^ 4 - D) - D) * ((w * z ^ 4 - D) ^ 2 + D ^ 2)

/-- Clear the two earlier equations and cancel z exactly once. -/
theorem combined {r u v z w a b g C₀ C D C₁ : ℚ} (hz : z ≠ 0)
    (hu : u * v ^ 4 = r * z + C₀) (ha : u * a = z * w ^ 4 - C)
    (hb : v * b = w * z ^ 4 - D) (hg : z * g = a * b ^ 4 - C₁)
    (hc : C₁ * C₀ = -(C * D ^ 4)) :
    u * v ^ 4 * g =
      w ^ 4 * (w * z ^ 4 - D) ^ 4 - C * correction z w D - C₁ * r := by
  apply mul_left_cancel₀ hz
  calc
    z * (u * v ^ 4 * g) = u * v ^ 4 * (z * g) := by ring
    _ = (u * a) * (v * b) ^ 4 - C₁ * (u * v ^ 4) := by rw [hg]; ring
    _ = (z * w ^ 4 - C) * (w * z ^ 4 - D) ^ 4 - (C₁ * (r * z) - C * D ^ 4) := by
      rw [ha, hb, hu, mul_add C₁, hc, sub_eq_add_neg (C₁ * (r * z))]
    _ = _ := by unfold correction; ring

variable {ℓ : ℕ} {t s : ℤ} {x y : ℚ}

/-- A prime-adic lower bound also allowing vanishing arguments. -/
def AtLeast (ℓ : ℕ) (t : ℤ) (x : ℚ) : Prop := x ≠ 0 → t ≤ padicValRat ℓ x

theorem self_bound (ℓ : ℕ) (x : ℚ) : AtLeast ℓ (padicValRat ℓ x) x :=
  fun _ => le_rfl

theorem AtLeast.weaken (h : AtLeast ℓ t x) (h' : s ≤ t) : AtLeast ℓ s x :=
  fun hx => h'.trans (h hx)

theorem AtLeast.neg (h : AtLeast ℓ t x) : AtLeast ℓ t (-x) := by
  intro hx
  rw [padicValRat.neg]
  exact h (neg_ne_zero.mp hx)

variable [Fact ℓ.Prime]

theorem AtLeast.add (hx : AtLeast ℓ t x) (hy : AtLeast ℓ t y) : AtLeast ℓ t (x + y) := by
  by_cases h : x = 0
  · simpa only [h, zero_add] using hy
  by_cases h' : y = 0
  · simpa only [h', add_zero] using hx
  intro hn
  exact le_trans (le_min (hx h) (hy h')) (padicValRat.min_le_padicValRat_add hn)

theorem AtLeast.sub (hx : AtLeast ℓ t x) (hy : AtLeast ℓ t y) : AtLeast ℓ t (x - y) := by
  rw [sub_eq_add_neg]
  exact hx.add hy.neg

theorem AtLeast.mul (hx : AtLeast ℓ t x) (hy : AtLeast ℓ s y) : AtLeast ℓ (t + s) (x * y) := by
  intro hn
  have hx' := left_ne_zero_of_mul hn
  have hy' := right_ne_zero_of_mul hn
  rw [padicValRat.mul hx' hy']
  exact add_le_add (hx hx') (hy hy')

theorem AtLeast.pow (hx : AtLeast ℓ t x) (k : ℕ) :
    AtLeast ℓ ((k : ℤ) * t) (x ^ k) := by
  by_cases h : x = 0
  · cases k with
    | zero => simp [AtLeast]
    | succ k => simp [AtLeast, h]
  intro _
  rw [padicValRat.pow h]
  exact mul_le_mul_of_nonneg_left (hx h) (Int.natCast_nonneg _)

/-- Lower bound from (4), allowing the denominator in the first use of r. -/
theorem combined_bound {r u v z w a b g C₀ C D C₁ : ℚ} (hz : z ≠ 0)
    (hu : u * v ^ 4 = r * z + C₀) (ha : u * a = z * w ^ 4 - C)
    (hb : v * b = w * z ^ 4 - D) (hg : z * g = a * b ^ 4 - C₁)
    (hc : C₁ * C₀ = -(C * D ^ 4))
    (hw : 0 ≤ padicValRat ℓ w)
    (hx : padicValRat ℓ D ≤ 4 * padicValRat ℓ z)
    (hy : padicValRat ℓ D ≤ padicValRat ℓ C + 3 * padicValRat ℓ z)
    (hr : AtLeast ℓ t r)
    (hl : s ≤ 4 * padicValRat ℓ D) (hl' : s ≤ padicValRat ℓ C₁ + t) :
    AtLeast ℓ s (u * v ^ 4 * g) := by
  let d := padicValRat ℓ D
  have hd := self_bound ℓ D
  have h₁ : AtLeast ℓ d (w * z ^ 4 - D) := by
    refine AtLeast.sub (AtLeast.weaken ((self_bound ℓ w).mul ((self_bound ℓ z).pow 4)) ?_) hd
    norm_num [d] <;> omega
  have h₂ : AtLeast ℓ (2 * d) ((w * z ^ 4 - D) ^ 2 + D ^ 2) := by
    have h := (h₁.pow 2).add (hd.pow 2)
    simpa only [Nat.cast_ofNat, d] using h
  have hleft : AtLeast ℓ s (w ^ 4 * (w * z ^ 4 - D) ^ 4) := by
    refine (((self_bound ℓ w).pow 4).mul (h₁.pow 4)).weaken ?_
    norm_num [d] <;> omega
  have hmid : AtLeast ℓ s (C * correction z w D) := by
    have hbase := (self_bound ℓ w).mul ((self_bound ℓ z).pow 3)
    refine ((self_bound ℓ C).mul ((hbase.mul (h₁.sub hd)).mul h₂)).weaken ?_
    norm_num [d] <;> omega
  rw [combined hz hu ha hb hg hc]
  exact (hleft.sub hmid).sub (((self_bound ℓ C₁).mul hr).weaken hl')

end Brocard.Draft.UnitHeight.Exchange
