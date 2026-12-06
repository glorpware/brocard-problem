import Mathlib

/-!
Claim A9.3: if F = A(su)² and the exponent of p in u equals that in k, then the whole power
of p in F divides A(sk)². The equality for u is assumed.
-/

namespace Brocard.Stability

/-- For a square-normalized Pell point, the exponent of each prime splits additively. -/
theorem valuation_split {F A s u : ℕ} (hA : A ≠ 0) (hs : s ≠ 0) (hu : u ≠ 0)
    (hF : F = A*(s*u)^2) (p : ℕ) :
    F.factorization p = A.factorization p + 2*(s.factorization p + u.factorization p) := by
  simp [hF, Nat.factorization_mul hA (pow_ne_zero _ (mul_ne_zero hs hu)),
    Nat.factorization_pow, Nat.factorization_mul hs hu, two_mul]
  omega

/-- Each odd block with the local Lucas valuation supplied divides A*(s*k)^2.
The local valuation equality is assumed; for p>=5 dividing A it is expected
from Sanna's Corollary 1.7, which has not been read here. -/
theorem block_dvd {F A s u k p : ℕ} (hA : A ≠ 0) (hs : s ≠ 0)
    (hu : u ≠ 0) (hk : k ≠ 0) (hp : p.Prime) (hF : F = A*(s*u)^2)
    (hlocal : u.factorization p = k.factorization p) :
    p^(F.factorization p) ∣ A*(s*k)^2 := by
  apply (hp.pow_dvd_iff_le_factorization (mul_ne_zero hA (pow_ne_zero _ (mul_ne_zero hs hk)))).2
  rw [valuation_split hA hs hu hF p, valuation_split hA hs hk rfl p, hlocal]

end Brocard.Stability
