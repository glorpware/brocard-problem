import Mathlib

/-!
Claim A7.1: Legendre's formula with an error of at most J base-p digits: if n < p^J then
(p − 1)·v_p(n!) ≤ n ≤ (p − 1)·(v_p(n!) + J).
-/

namespace Brocard.Distribution

/-- Legendre's formula with an explicit error of at most J base-p digits.
Dividing by (p-1)*h gives the O(J/h) error in the drifting-modulus proof. -/
theorem factorial_digit_bracket {p n J : ℕ} (hp : p.Prime) (hJ : n < p^J) :
    (p-1)*n.factorial.factorization p ≤ n ∧
      n ≤ (p-1)*(n.factorial.factorization p + J) := by
  have hd := Nat.digit_sum_le p n
  have hleg := Nat.sub_one_mul_factorization_factorial (n := n) hp
  have hlen := (Nat.digits_length_le_iff hp.one_lt n).mpr hJ
  have hsum := List.sum_le_card_nsmul (p.digits n) (p-1) (fun d hd => by
    have := Nat.digits_lt_base hp.one_lt hd
    omega)
  have hsum' : (p.digits n).sum ≤ (p-1)*J := by
    simpa only [nsmul_eq_mul, Nat.mul_comm] using hsum.trans (Nat.mul_le_mul_right (p-1) hlen)
  rw [Nat.mul_add]
  omega

end Brocard.Distribution
