import Mathlib
import Brocard.Distances.SmoothBaseCutoff
import Mathlib.NumberTheory.Bertrand

/-!
Claim M4.7: if all primes of b are at most P, a repeated pair has first index n < 8·P².
-/

namespace Brocard.CommonBase

/-- Bertrand turns the auxiliary-prime bound into a uniform polynomial ceiling. -/
theorem smooth_base_pair_square_cutoff {b i d n t p P : ℕ} (hP : 2≤P)
    (hs : ∀ r, r.Prime → r ∣ b → r≤P) (ht : 0<t) (hn : 0<n)
    (hp : 0<p) (h₁ : n.factorial+p=b^i) (h₂ : (n+t).factorial+p=b^(i+d)) :
    n<8*P^2 := by
  obtain ⟨q,hq,hPq,hqP⟩ := Nat.exists_prime_lt_and_le_two_mul P (by omega)
  have hsmall := smooth_base_pair_cutoff hP hq hPq hs ht hn hp h₁ h₂
  have hi := Nat.mul_le_mul_left P hqP
  nlinarith

end Brocard.CommonBase
