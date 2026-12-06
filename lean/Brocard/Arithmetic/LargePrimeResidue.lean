import Mathlib

/-!
Claim A7.3: if n < h·(p − 1) and the exponent of p in n! leaves remainder r on division by
h, then it is exactly r.
-/

namespace Brocard.Distribution

/-- Above n/h+1, residue r is either absent or the exact valuation r. -/
theorem large_prime_residue {p n h r : ℕ} (hp : p.Prime)
    (hlarge : n < h*(p-1)) (hr : n.factorial.factorization p % h = r) :
    n.factorial.factorization p = r := by
  have hlow := Nat.factorization_factorial_le_div_pred hp n
  have hlt := (Nat.div_lt_iff_lt_mul (by have := hp.two_le; omega : 0 < p-1)).2 hlarge
  rwa [Nat.mod_eq_of_lt (lt_of_le_of_lt hlow hlt)] at hr

end Brocard.Distribution
