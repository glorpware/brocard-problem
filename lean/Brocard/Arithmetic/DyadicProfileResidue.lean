import Brocard.Arithmetic.DyadicDigits
import Brocard.Arithmetic.DyadicProfileBits

/-!
Claim A11.7.
The factorial profile is read from the largest index downwards. For the increasing
list `n!, (2*n)!, ..., (2^(s-1)*n)!`, this reverses the order of its entries.
-/

namespace Brocard.Dyadic

/-- Above the square-root boundary, a complete factorial valuation-parity profile
is equivalent to a single residue of the quotient of the largest index. -/
theorem factorial_profile_iff_residue {p T s : ℕ} (hp : p.Prime)
    (hb : T < p ^ 2) (r : Fin (2 ^ s)) :
    (∀ i : Fin s,
      ((T / 2 ^ i.val).factorial.factorization p) % 2 = (r.val / 2 ^ i.val) % 2) ↔
      (T / p) % 2 ^ s = r.val := by
  constructor
  · intro h
    apply (binary_profile_iff_residue (T / p) r.val s r.isLt).mp
    intro i hi
    simpa only [dyadic_digit hp hb] using h ⟨i, hi⟩
  · intro h i
    rw [dyadic_digit hp hb]
    exact (binary_profile_iff_residue (T / p) r.val s r.isLt).mpr h i.val i.isLt

end Brocard.Dyadic
