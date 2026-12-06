import Mathlib

/-!
Claim B5.6: for any character into an abelian group, the two local conditions on a split
of the blocks combine into one linear equation in the choice made at the local block.
-/

namespace Brocard.Characters

open scoped BigOperators

variable {ι G A : Type*} [CommMonoid G] [AddCommGroup A]

/-- The character of a product of prime-power blocks is an additive weighted sum. -/
theorem weighted_product (χ : G →* Multiplicative A) (s : Finset ι)
    (base : ι → G) (exponent : ι → ℕ) :
    (χ (∏ j ∈ s, base j ^ exponent j)).toAdd =
      ∑ j ∈ s, exponent j • (χ (base j)).toAdd := by
  simp [map_prod, toAdd_pow]

/-- Derive the signed linear row from the two local product identities of an
oriented factor partition. The selected local block is tracked by the Boolean
`inUpper`; all other blocks assigned to the upper factor form `upper`. -/
theorem assignment_row [DecidableEq ι]
    (χ : G →* Multiplicative A) (support upper : Finset ι) (hsub : upper ⊆ support)
    (base : ι → G) (exponent : ι → ℕ) (minusOne : G) (inUpper : Bool)
    (lowerCase : inUpper = false → (∏ j ∈ upper, base j ^ exponent j) = 1)
    (upperCase : inUpper = true → (∏ j ∈ support \ upper, base j ^ exponent j) = minusOne) :
    (∑ j ∈ upper, exponent j • (χ (base j)).toAdd) =
      (if inUpper then 1 else 0 : ℕ) •
        ((∑ j ∈ support, exponent j • (χ (base j)).toAdd) - (χ minusOne).toAdd) := by
  cases inUpper with
  | false =>
    simp only [Bool.false_eq_true, ↓reduceIte, zero_nsmul]
    rw [← weighted_product χ upper base exponent, lowerCase rfl, map_one]
    rfl
  | true =>
    simp only [↓reduceIte, one_nsmul]
    have hc := weighted_product χ (support \ upper) base exponent
    rw [upperCase rfl] at hc
    apply eq_sub_iff_add_eq.mpr
    rw [hc, add_comm]
    exact Finset.sum_sdiff hsub

end Brocard.Characters
