import Mathlib

/-! Elementary auxiliary implications for A6.59 and A6.63.
Draft only: no Lean build or axiom audit was performed.
The analytic/class-number inputs are NOT formalized here. -/

namespace Brocard.PellPadicPlateau

theorem divisor_cap (k K B : ℕ) (hk : 0 < k) (hcap : k ≤ K)
    (hd : B ∣ k) (hbig : K < B) : False := by
  have h := Nat.le_of_dvd hk hd
  omega

theorem negative_lock (v : ℕ) (z : ℤ)
    (heq : (v : ℤ) = z) (hneg : z < 0) : False := by
  omega

end Brocard.PellPadicPlateau
