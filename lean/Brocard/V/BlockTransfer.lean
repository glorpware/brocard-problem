import Mathlib

/-!
Claim V1.2. A prime dividing the base of a square-times-base
factorization, but not the index, transfers its full prime power
to the base if every common divisor divides the index.
-/

namespace Brocard.Carries

theorem block_transfer {A U k p e : ℕ} (hp : p.Prime) (ha : p ∣ A)
    (hk : ¬ p ∣ k) (hcommon : ∀ d : ℕ, d ∣ A → d ∣ U → d ∣ k)
    (he : p ^ e ∣ A * U ^ 2) : p ^ e ∣ A := by
  have hcop : p.Coprime U := hp.coprime_iff_not_dvd.mpr fun hu => hk (hcommon p ha hu)
  exact ((hcop.pow_left e).pow_right 2).dvd_of_dvd_mul_right he

end Brocard.Carries
