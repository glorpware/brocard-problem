import Mathlib
import Brocard.Modular.RootClassRow
import Brocard.Modular.UpperBlockResidue

/-!
Claim B8.3: if a + 1 = t², t = cr², and a prime p ≡ 1 (mod 4) has odd exponent in at², then
c has Legendre symbol 1 at p.
-/

namespace Brocard.Descent

/-- The complete local fourth-power descent row for consecutive normalized
factors, with no coprimality or quadratic-residue hypothesis supplied. -/
theorem consecutive_root_character {a t c r p : ℕ} (ha : a ≠ 0)
    [Fact p.Prime] (hclass : p % 4 = 1) (h : a+1 = t^2)
    (hdecomp : t = c*r^2) (hodd : (a*t^2).factorization p % 2 = 1) :
    legendreSym p (c : ℤ) = 1 := by
  have ht : t ≠ 0 := by intro he; simp [he] at h
  have hcop' : a.Coprime (a+1) := by simp [Nat.coprime_self_add_right]
  rw [h] at hcop'
  have hcop : a.Coprime t := hcop'.of_dvd_right (by exact ⟨t, pow_two t⟩)
  have hmod := odd_row_mod ha ht hcop h hodd
  apply root_class_row hclass (c : ℤ) (r : ℤ) (t : ℤ)
  · exact_mod_cast hdecomp
  · simpa using hmod

end Brocard.Descent
