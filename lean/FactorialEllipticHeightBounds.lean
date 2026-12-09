import Lean

/-!
Exact auxiliary inequalities for the effective-height refinement of E6.

The first theorem checks the strict one-step growth bound for the unreduced
homogeneous numerator.  The mathematical argument must separately identify it
with the reduced elliptic numerator.  The remaining ordered-ring theorems check
finite recurrence bounds and scalar implications once their hypotheses hold.
They do not formalize logarithms, limits, canonical-height quadraticity, local
denominator valuations, or the numerical onset of the factorial-height bound.
-/

namespace Brocard.FactorialEllipticHeightBounds

/-- The doubling numerator has a height multiplier strictly between one and four. -/
theorem doubling_height_multiplier (a b : Nat) (hb : 0 < b)
    (h : 6 * b ^ 2 < a ^ 2) :
    (a ^ 2) ^ 4 < (a ^ 4 + 36 * b ^ 4) ^ 2 ∧
      (a ^ 4 + 36 * b ^ 4) ^ 2 < 4 * (a ^ 2) ^ 4 := by
  have hsmall := Nat.pow_lt_pow_left h (by decide : 2 ≠ 0)
  rw [Nat.mul_pow, ← Nat.pow_mul, ← Nat.pow_mul] at hsmall
  change 36 * b ^ 4 < a ^ 4 at hsmall
  have hb4 : 0 < b ^ 4 := Nat.pow_pos hb
  have hbaseLower : a ^ 4 < a ^ 4 + 36 * b ^ 4 := by omega
  have hbaseUpper : a ^ 4 + 36 * b ^ 4 < 2 * a ^ 4 := by omega
  have hlower := Nat.pow_lt_pow_left hbaseLower (by decide : 2 ≠ 0)
  have hupper := Nat.pow_lt_pow_left hbaseUpper (by decide : 2 ≠ 0)
  constructor
  · simpa only [← Nat.pow_mul] using hlower
  · simpa only [Nat.mul_pow, ← Nat.pow_mul] using hupper

/-- Distinct positive integer indices have squared indices separated by at least three. -/
theorem positive_index_square_gap (r s : Nat) (hr : 1 ≤ r) (hrs : r < s) :
    r ^ 2 + 3 ≤ s ^ 2 := by
  have hs : r + 1 ≤ s := by omega
  have hp := Nat.pow_le_pow_left hs 2
  have hexpand : (r + 1) ^ 2 = r ^ 2 + 2 * r + 1 := by
    clear hr hrs hs hp
    grind
  rw [hexpand] at hp
  omega

/-- The polynomial cost of all integers up to m is at most five sixteenths of m cubed. -/
theorem square_sum_cost_bound (m : Nat) (hm : 2 ≤ m) :
    4 * m * (m + 1) * (2 * m + 1) ≤ 15 * m ^ 3 := by
  have hnonneg : 0 ≤ (m : Int) - 2 := by omega
  have hprod : 0 ≤ ((m : Int) - 2) * (7 * (m : Int) + 2) :=
    Int.mul_nonneg hnonneg (by omega)
  have hscaled := Int.mul_nonneg hprod (by omega : 0 ≤ (m : Int))
  grind

section OrderedRing

universe u
variable {R : Type u} [Lean.Grind.CommRing R]
variable [LE R] [LT R] [Std.IsLinearOrder R] [Std.LawfulOrderLT R]
variable [Lean.Grind.OrderedRing R]

/-- A fourfold recurrence with error at most 3D has an explicit finite upper bound. -/
theorem iterated_height_upper (h : Nat → R) (D : R)
    (hstep : ∀ j, h (j + 1) ≤ 4 * h j + 3 * D) (j : Nat) :
    h j + D ≤ 4 ^ j * (h 0 + D) := by
  induction j with
  | zero =>
    simp only [Lean.Grind.Semiring.pow_zero, Lean.Grind.Semiring.one_mul]
    exact Std.le_refl _
  | succ j ih =>
    have hm := Lean.Grind.OrderedRing.mul_le_mul_of_nonneg_left ih
      (by grind : (0 : R) ≤ 4)
    have hs := hstep j
    rw [Lean.Grind.Semiring.pow_succ]
    grind

/-- A fourfold recurrence with nonnegative error has the matching finite lower bound. -/
theorem iterated_height_lower (h : Nat → R)
    (hstep : ∀ j, 4 * h j ≤ h (j + 1)) (j : Nat) :
    4 ^ j * h 0 ≤ h j := by
  induction j with
  | zero =>
    simp only [Lean.Grind.Semiring.pow_zero, Lean.Grind.Semiring.one_mul]
    exact Std.le_refl _
  | succ j ih =>
    have hm := Lean.Grind.OrderedRing.mul_le_mul_of_nonneg_left ih
      (by grind : (0 : R) ≤ 4)
    have hs := hstep j
    rw [Lean.Grind.Semiring.pow_succ]
    grind

/-- The one-sided error less than one half forces strict separation whenever the
squared indices differ by at least three.  Fractions are cleared throughout.
-/
theorem one_sided_height_separation (x y k hLower hUpper : R)
    (hgap : x + 3 ≤ y) (hk : 3 < k)
    (hsmall : hLower ≤ k * x) (hlarge : 2 * k * y - 1 < 2 * hUpper) :
    17 < 2 * (hUpper - hLower) := by
  have hm := Lean.Grind.OrderedRing.mul_le_mul_of_nonneg_left hgap
    (by grind : 0 ≤ k)
  grind

/-- Coefficient between three and four and the one-sided error give the useful
uniform estimates `(5/2)x < h < 4x` for every x at least one.
-/
theorem uniform_quadratic_height_bounds (x k h : R) (hx : 1 ≤ x)
    (hkLower : 3 < k) (hkUpper : k < 4)
    (hLower : 2 * k * x - 1 < 2 * h) (hUpper : h < k * x) :
    5 * x < 2 * h ∧ h < 4 * x := by
  have hpos : 0 < x := by grind
  have hlow := Lean.Grind.OrderedRing.mul_lt_mul_of_pos_right hkLower hpos
  have hupp := Lean.Grind.OrderedRing.mul_lt_mul_of_pos_right hkUpper hpos
  grind

end OrderedRing

end Brocard.FactorialEllipticHeightBounds

#print axioms Brocard.FactorialEllipticHeightBounds.doubling_height_multiplier
#print axioms Brocard.FactorialEllipticHeightBounds.positive_index_square_gap
#print axioms Brocard.FactorialEllipticHeightBounds.square_sum_cost_bound
#print axioms Brocard.FactorialEllipticHeightBounds.iterated_height_upper
#print axioms Brocard.FactorialEllipticHeightBounds.iterated_height_lower
#print axioms Brocard.FactorialEllipticHeightBounds.one_sided_height_separation
#print axioms Brocard.FactorialEllipticHeightBounds.uniform_quadratic_height_bounds
