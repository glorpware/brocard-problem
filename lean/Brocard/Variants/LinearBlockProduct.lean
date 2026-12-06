import Mathlib

/-!
Claim H4.5: pairwise coprime blocks with fixed signs make their product divide a signed
combination.
-/

namespace Brocard.Windows

/-- A linear combination carrying several sign patterns can be
certified using pairwise coprime prime-power blocks. -/
theorem linear_block_product {ι : Type*} (S : Finset ι) (q : ι → ℤ)
    (c x y z t : ℤ) (sx sy sz : ι → ℤ)
    (pair : ∀ i∈S, ∀ j∈S, i≠j → IsCoprime (q i) (q j))
    (hx : ∀ i∈S, q i ∣ x - sx i) (hy : ∀ i∈S, q i ∣ y - sy i)
    (hz : ∀ i∈S, q i ∣ z - sz i)
    (hs : ∀ i∈S, c * sx i + sy i + sz i = t) :
    (∏ i ∈ S, q i) ∣ c*x+y+z-t := by
  apply Finset.prod_dvd_of_coprime pair
  intro i hi
  rw [←hs i hi, show c*x+y+z-(c*sx i+sy i+sz i)=
    c*(x-sx i)+(y-sy i)+(z-sz i) by ring]
  exact dvd_add (dvd_add (dvd_mul_of_dvd_right (hx i hi) _) (hy i hi)) (hz i hi)

end Brocard.Windows
