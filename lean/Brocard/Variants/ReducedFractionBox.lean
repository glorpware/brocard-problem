import Mathlib

/-!
Claim H1.3: two reduced fractions with entries at most m that agree modulo D > m² are equal.
-/

namespace Brocard.FactorialWindow

/-- Small reduced positive fractions with the same residue have equal entries. -/
theorem reduced_box_injective {D m a b c e : ℕ}
    (size : m^2 < D) (ha : 0<a) (al : a≤ m) (bl : b≤ m) (cl : c≤ m) (el : e≤ m)
    (ab : a.Coprime b) (ce : c.Coprime e) (h : a*e ≡ c*b [MOD D]) :
    a=c ∧ b=e := by
  have lo1 : a*e<D := lt_of_le_of_lt (Nat.mul_le_mul al el) (by simpa [pow_two] using size)
  have lo2 : c*b<D := lt_of_le_of_lt (Nat.mul_le_mul cl bl) (by simpa [pow_two] using size)
  change (a*e)%D = (c*b)%D at h
  rw [Nat.mod_eq_of_lt lo1, Nat.mod_eq_of_lt lo2] at h
  have h1 : a ∣ c := ab.dvd_of_dvd_mul_right (h ▸ dvd_mul_right a e)
  have h2 : c ∣ a := ce.dvd_of_dvd_mul_right (h.symm ▸ dvd_mul_right c b)
  have eq := Nat.dvd_antisymm h1 h2
  subst c
  exact ⟨rfl,(Nat.eq_of_mul_eq_mul_left ha h).symm⟩

end Brocard.FactorialWindow
