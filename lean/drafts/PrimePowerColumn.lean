import Mathlib

/-!
Claim E3.135. For p = 8u + 1 prime and m = u t with t odd,
3^(4m) modulo p equals the Legendre symbol of three at p.
The congruence m = 3 modulo four forces 81^m = 49 modulo 64.

Uncompiled draft. These are the residue conditions placing the
row and column primes and the auxiliary factor at two. The
number of primes, reciprocity, rank estimate and asymptotic
count of exponents remain in the written proof.
-/

set_option autoImplicit false

namespace Brocard.Draft.Frey

theorem odd_multiple_column {p u t : ℕ} [Fact (Nat.Prime p)]
    (hp : p = 8*u + 1) (ho : Odd t) :
    (3 : ZMod p) ^ (4*(u*t)) = (legendreSym p 3 : ZMod p) := by
  have he : (3 : ZMod p)^(4*u) = (legendreSym p 3 : ZMod p) := by
    rw [legendreSym.eq_pow, show p / 2 = 4*u by omega]
    norm_num
  have hn : ((3 : ℤ) : ZMod p) ≠ 0 := by
    have hl := (Fact.out : Nat.Prime p).two_le
    have hlt : 3 < p := by omega
    have hnd : ¬p ∣ (3 : ℕ) := Nat.not_dvd_of_pos_of_lt (by decide) hlt
    have h := mt (ZMod.natCast_eq_zero_iff 3 p).mp hnd
    norm_num at h ⊢
    exact h
  rw [← mul_assoc, pow_mul, he]
  rcases legendreSym.eq_one_or_neg_one p hn with h | h
  · rw [h, Int.cast_one, one_pow]
  · rw [h, Int.cast_neg, Int.cast_one, ho.neg_one_pow]

theorem power_three_dyadic (i : ℕ) : (81 : ZMod 64)^(4*i+3) = 49 := by
  rw [pow_add, pow_mul, show (81 : ZMod 64)^4 = 1 by decide, one_pow, one_mul]
  decide

end Brocard.Draft.Frey
