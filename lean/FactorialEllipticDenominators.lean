import Lean

/-!
Auxiliary algebra and finite-period assembly for the constructive E1.21 follow-up.

These theorems do not formalize the elliptic-curve group law, local reduction,
formal-group valuation lifting, or a height estimate.  In particular, the local
period equivalences in `denominator_period_from_local_periods` are hypotheses.
The polynomial formulas are the homogeneous coordinates obtained by doubling on
`y² = x³ - 36x` after writing `x = a²/b²` and `y = acd/b³`, and an explicit
halving of a point whose three root differences are squares.
-/

namespace Brocard.FactorialEllipticDenominators

universe u

/-- The first square equation survives the homogeneous doubling formulas. -/
theorem doubling_minus_square {R : Type u} [Lean.Grind.CommRing R]
    (a b c d : R) (hc : c ^ 2 = a ^ 2 - 6 * b ^ 2)
    (hd : d ^ 2 = a ^ 2 + 6 * b ^ 2) :
    (a ^ 4 + 36 * b ^ 4) ^ 2 - 6 * (2 * a * b * c * d) ^ 2 =
      (a ^ 4 - 12 * a ^ 2 * b ^ 2 - 36 * b ^ 4) ^ 2 := by
  have hprod : (2 * a * b * c * d) ^ 2 =
      4 * a ^ 2 * b ^ 2 * c ^ 2 * d ^ 2 := by
    clear hc hd
    grind
  rw [hprod, hc, hd]
  clear hc hd hprod
  grind

/-- The second square equation survives the same homogeneous doubling formulas. -/
theorem doubling_plus_square {R : Type u} [Lean.Grind.CommRing R]
    (a b c d : R) (hc : c ^ 2 = a ^ 2 - 6 * b ^ 2)
    (hd : d ^ 2 = a ^ 2 + 6 * b ^ 2) :
    (a ^ 4 + 36 * b ^ 4) ^ 2 + 6 * (2 * a * b * c * d) ^ 2 =
      (a ^ 4 + 12 * a ^ 2 * b ^ 2 - 36 * b ^ 4) ^ 2 := by
  have hprod : (2 * a * b * c * d) ^ 2 =
      4 * a ^ 2 * b ^ 2 * c ^ 2 * d ^ 2 := by
    clear hc hd
    grind
  rw [hprod, hc, hd]
  clear hc hd hprod
  grind

/-- A prescribed denominator divisor is retained before any fraction reduction. -/
theorem doubling_retains_denominator_divisor (M a b c d : Int)
    (hM : M ∣ b) : M ∣ 2 * a * b * c * d := by
  obtain ⟨k, hk⟩ := hM
  refine ⟨2 * a * k * c * d, ?_⟩
  rw [hk]
  grind

/-- A denominator written as a power of two times an odd integer gains one
factor of two under doubling, provided the other three coordinates are odd.
This statement concerns the displayed homogeneous coordinates before reduction.
-/
theorem doubling_adds_one_dyadic_factor (a b c d k : Int) (e : Nat)
    (ha : a % 2 = 1) (hc : c % 2 = 1) (hd : d % 2 = 1)
    (hk : k % 2 = 1) (hb : b = 2 ^ e * k) :
    2 * a * b * c * d = 2 ^ (e + 1) * (a * k * c * d) ∧
      (a * k * c * d) % 2 = 1 := by
  constructor
  · rw [hb, Int.pow_succ]
    grind
  · simp [Int.mul_emod, ha, hc, hd, hk]

/-- The three linear factors of the explicit halving coordinate have a common
factorization.  This is the denominator-free inverse of the doubling map.
-/
theorem halving_factors {R : Type u} [Lean.Grind.CommRing R]
    (a b c d : R) (hc : c ^ 2 = a ^ 2 - 6 * b ^ 2)
    (hd : d ^ 2 = a ^ 2 + 6 * b ^ 2) :
    a ^ 2 + a * c + a * d + c * d = (a + c) * (a + d) ∧
    a ^ 2 + a * c + a * d + c * d - 6 * b ^ 2 = (a + c) * (c + d) ∧
    a ^ 2 + a * c + a * d + c * d + 6 * b ^ 2 = (a + d) * (c + d) := by
  grind

/-- The explicit half of a coupled-square point lies on the scaled cubic. -/
theorem halving_curve_identity {R : Type u} [Lean.Grind.CommRing R]
    (a b c d : R) (hc : c ^ 2 = a ^ 2 - 6 * b ^ 2)
    (hd : d ^ 2 = a ^ 2 + 6 * b ^ 2) :
    ((a + c) * (a + d) * (c + d)) ^ 2 =
      (a ^ 2 + a * c + a * d + c * d) ^ 3 -
        36 * (a ^ 2 + a * c + a * d + c * d) * b ^ 4 := by
  obtain ⟨hzero, hminus, hplus⟩ := halving_factors a b c d hc hd
  clear hc hd
  calc
    ((a + c) * (a + d) * (c + d)) ^ 2 =
        (a ^ 2 + a * c + a * d + c * d) *
        (a ^ 2 + a * c + a * d + c * d - 6 * b ^ 2) *
        (a ^ 2 + a * c + a * d + c * d + 6 * b ^ 2) := by
      rw [hminus, hplus, hzero]
      clear hminus hplus hzero
      grind
    _ = _ := by
      clear hminus hplus hzero
      grind

/-- The tangent slope at the explicit half is `a+c+d`, after multiplying by
the common denominator.  The identity makes no nonzero-denominator assertion.
-/
theorem halving_tangent_identity {R : Type u} [Lean.Grind.CommRing R]
    (a b c d : R) (hc : c ^ 2 = a ^ 2 - 6 * b ^ 2)
    (hd : d ^ 2 = a ^ 2 + 6 * b ^ 2) :
    3 * (a ^ 2 + a * c + a * d + c * d) ^ 2 - 36 * b ^ 4 =
      2 * ((a + c) * (a + d) * (c + d)) * (a + c + d) := by
  grind

/-- Doubling the explicit half returns the original square coordinate. -/
theorem halving_returns_square {R : Type u} [Lean.Grind.CommRing R]
    (a b c d : R) (hc : c ^ 2 = a ^ 2 - 6 * b ^ 2)
    (hd : d ^ 2 = a ^ 2 + 6 * b ^ 2) :
    (a + c + d) ^ 2 - 2 * (a ^ 2 + a * c + a * d + c * d) = a ^ 2 := by
  grind

/-- Clearing the usual doubling denominator at the explicit half gives the
original square coordinate.  Interpreting it as a rational coordinate requires
`(a+c)(a+d)(c+d) ≠ 0`; that condition is deliberately not suppressed here.
-/
theorem halving_cleared_duplication {R : Type u} [Lean.Grind.CommRing R]
    (a b c d : R) (hc : c ^ 2 = a ^ 2 - 6 * b ^ 2)
    (hd : d ^ 2 = a ^ 2 + 6 * b ^ 2) :
    (3 * (a ^ 2 + a * c + a * d + c * d) ^ 2 - 36 * b ^ 4) ^ 2 =
      4 * ((a + c) * (a + d) * (c + d)) ^ 2 *
        (2 * (a ^ 2 + a * c + a * d + c * d) + a ^ 2) := by
  have htan := halving_tangent_identity a b c d hc hd
  have hret := halving_returns_square a b c d hc hd
  clear hc hd
  rw [htan]
  clear htan
  grind

/-- Concrete primitive square tuples at the first, second and third multiples
of Q.  The assertion verifies their equations and gcd, not their group indices.
-/
theorem initial_primitive_square_tuples :
    (5 : Int) ^ 2 - 6 * 2 ^ 2 = 1 ^ 2 ∧
    (5 : Int) ^ 2 + 6 * 2 ^ 2 = 7 ^ 2 ∧ Nat.gcd 5 2 = 1 ∧
    (1201 : Int) ^ 2 - 6 * 140 ^ 2 = 1151 ^ 2 ∧
    (1201 : Int) ^ 2 + 6 * 140 ^ 2 = 1249 ^ 2 ∧ Nat.gcd 1201 140 = 1 ∧
    (7776485 : Int) ^ 2 - 6 * 2639802 ^ 2 = 4319999 ^ 2 ∧
    (7776485 : Int) ^ 2 + 6 * 2639802 ^ 2 = 10113607 ^ 2 ∧
    Nat.gcd 7776485 2639802 = 1 := by
  decide

/-- Least common multiple of a finite list, with the empty constraint equal to one. -/
def periodLcm : List Nat → Nat
  | [] => 1
  | r :: rs => Nat.lcm r (periodLcm rs)

/-- Finite local divisibility constraints combine exactly through an lcm. -/
theorem periodLcm_dvd_iff (rs : List Nat) (index : Nat) :
    periodLcm rs ∣ index ↔ ∀ r ∈ rs, r ∣ index := by
  induction rs with
  | nil => simp [periodLcm]
  | cons r rs ih => simp [periodLcm, Nat.lcm_dvd_iff, ih]

/-- A denominator condition has this exact period once all local periods are supplied.

The elliptic-curve argument must prove `hlocal` and the decomposition `hglobal`;
this theorem verifies only the final passage from those facts to one period.
-/
theorem denominator_period_from_local_periods
    (constraints : List Nat) (localPeriod : Nat → Nat)
    (localCondition : Nat → Nat → Prop) (denominatorCondition : Nat → Prop)
    (hlocal : ∀ c ∈ constraints, ∀ index,
      localCondition c index ↔ localPeriod c ∣ index)
    (hglobal : ∀ index,
      denominatorCondition index ↔ ∀ c ∈ constraints, localCondition c index)
    (index : Nat) :
    denominatorCondition index ↔ periodLcm (constraints.map localPeriod) ∣ index := by
  rw [hglobal, periodLcm_dvd_iff]
  constructor
  · intro h r hr
    obtain ⟨c, hc, rfl⟩ := List.mem_map.mp hr
    exact (hlocal c hc index).mp (h c hc)
  · intro h c hc
    apply (hlocal c hc index).mpr
    exact h (localPeriod c) (List.mem_map.mpr ⟨c, hc, rfl⟩)

end Brocard.FactorialEllipticDenominators

#print axioms Brocard.FactorialEllipticDenominators.doubling_minus_square
#print axioms Brocard.FactorialEllipticDenominators.doubling_plus_square
#print axioms Brocard.FactorialEllipticDenominators.doubling_retains_denominator_divisor
#print axioms Brocard.FactorialEllipticDenominators.doubling_adds_one_dyadic_factor
#print axioms Brocard.FactorialEllipticDenominators.halving_factors
#print axioms Brocard.FactorialEllipticDenominators.halving_curve_identity
#print axioms Brocard.FactorialEllipticDenominators.halving_tangent_identity
#print axioms Brocard.FactorialEllipticDenominators.halving_returns_square
#print axioms Brocard.FactorialEllipticDenominators.halving_cleared_duplication
#print axioms Brocard.FactorialEllipticDenominators.initial_primitive_square_tuples
#print axioms Brocard.FactorialEllipticDenominators.periodLcm_dvd_iff
#print axioms Brocard.FactorialEllipticDenominators.denominator_period_from_local_periods
