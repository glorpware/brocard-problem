import Brocard.Variants.EvenProductCertificate

/-!
Claim H3.12.

Length sixteen: the product of sixteen consecutive positive integers, plus
one, is never square.  The integer polynomial approximation excludes all
starts at least 1015; exact kernel-checked certificates cover starts 1..1014.
-/

namespace Brocard.Windows

/-- One below the polynomial part of the square-root expansion. -/
def sixteenApprox (a : ℕ) :=
  a^8 + 60*a^7 + 1490*a^6 + 19800*a^5 + 151761*a^4 +
  671580*a^3 + 1609180*a^2 + 1741200*a + 430015

/-- The shift by 1015 makes every lower-gap coefficient positive. -/
theorem sixteen_bracket (a : ℕ) (ha : 1015 ≤ a) :
    (sixteenApprox a)^2 < a.ascFactorial 16+1 ∧
    a.ascFactorial 16+1 < (sixteenApprox a+1)^2 := by
  obtain ⟨b,rfl⟩ := Nat.exists_eq_add_of_le ha
  simp [sixteenApprox, Nat.ascFactorial]
  constructor <;> ring_nf <;> omega

private def sixteenSmallRoots : List (List ℕ) :=
  even_product_root_batches% 16 1 1014 100

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
private theorem sixteen_small_check : checkProductRootBatches 16 sixteenSmallRoots 1 = true := by
  iterate 11
    refine checkProductRootBatches_cons (by decide +kernel) ?_
  rfl

set_option maxRecDepth 100000 in
private theorem sixteen_small_count : (sixteenSmallRoots.map List.length).sum = 1014 := by
  decide +kernel

/-- The complete classification at length sixteen: no positive start. -/
theorem sixteen_no_solution (a y : ℕ) (ha : 0 < a) :
    a.ascFactorial 16 + 1 ≠ y^2 := by
  by_cases hbig : 1015 ≤ a
  · intro h
    obtain ⟨hl,hu⟩ := sixteen_bracket a hbig
    exact no_square_between (h ▸ hl) (h ▸ hu)
  · apply checkProductRootBatches_sound 16 sixteenSmallRoots 1 a y
      sixteen_small_check (by omega)
    rw [sixteen_small_count]
    omega

end Brocard.Windows
