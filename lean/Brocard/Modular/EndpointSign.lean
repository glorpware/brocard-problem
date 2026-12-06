import Mathlib

/-!
Claim B8.8: at a prime p ≡ 3 (mod 4), if t = c·r² and t² ≡ 1 then t ≡ (c/p) (mod p).
-/

namespace Brocard.PrimeMatrix

/-- At a prime 3 modulo 4, the square class of t determines which
of t-1 and t+1 is divisible by the prime. -/
theorem endpoint_sign {p : ℕ} [Fact p.Prime] (hp : p % 4 = 3)
    (c r t : ℤ) (hcr : t = c*r^2) (ht : (t : ZMod p)^2 = 1) :
    (t : ZMod p) = (legendreSym p c : ZMod p) := by
  have hnonzero : (t : ZMod p) ≠ 0 := by
    intro h
    simp [h] at ht
  have hr : (r : ZMod p) ≠ 0 := by
    intro h
    apply hnonzero
    rw [hcr]
    push_cast
    simp [h]
  have hchar : legendreSym p t = legendreSym p c := by
    rw [hcr, legendreSym.mul, legendreSym.sq_one' p hr, mul_one]
  have hf : ((t : ZMod p)-1)*((t : ZMod p)+1)=0 := by linear_combination ht
  rcases mul_eq_zero.mp hf with h | h
  · have hv := sub_eq_zero.mp h
    have ht1 : legendreSym p t = 1 := by simp [legendreSym, hv]
    rw [← hchar, ht1, hv, Int.cast_one]
  · have hv := eq_neg_of_add_eq_zero_left h
    have htm : legendreSym p t = -1 := by
      apply (legendreSym.eq_neg_one_iff p).2
      rw [hv]
      intro hs
      have := ZMod.exists_sq_eq_neg_one_iff.mp hs
      omega
    rw [← hchar, htm, hv]
    norm_num

end Brocard.PrimeMatrix
