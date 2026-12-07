import Mathlib
import Brocard.Arithmetic.ForcedLinearBlock

/-!
Claim A8.24: in the normalized setting, for primes p<q, nonnegative integers b,L with 2^b≤p
and n≤2^L, either q divides e_p or

    2q b e_p ≤ n L + 2q.
-/

namespace Brocard.LargeExponent

theorem large_exponent_budget {n N u v q p b L : ℕ}
    (hp : p.Prime) (hq : q.Prime) (ho : Odd q) (hpq : p < q)
    (hu : 2 ≤ u) (hv : 0 < v) (hN : N = u ^ q * v)
    (hF : n.factorial = 4 * N)
    (hadj : v = u ^ q + 1 ∨ v + 1 = u ^ q)
    (hnL : n ≤ 2 ^ L) (hb : 2 ^ b ≤ p) :
    q ∣ N.factorization p ∨ b * N.factorization p * (2 * q) ≤ n * L + 2 * q := by
  by_cases hd : q ∣ N.factorization p
  · exact Or.inl hd
  right
  have hqp : ¬ q ∣ p := fun h => (not_le_of_gt hpq) (Nat.le_of_dvd hp.pos h)
  have hqm : ¬ q ∣ p - 1 := by
    intro h
    have hh := Nat.le_of_dvd (by have := hp.two_le; omega : 0 < p - 1) h
    omega
  have hblock : p ^ N.factorization p ≤ u + 1 := by
    rcases forced_linear_block hp hq ho hqp hqm hu hv hN hadj hd with h | h
    · exact Nat.le_of_dvd (by omega) h.2
    · exact (Nat.le_of_dvd (by omega : 0 < u - 1) h.2).trans (by omega)
  have hbase : 2 ^ (b * N.factorization p) ≤ 2 * u := calc
    _ = (2 ^ b) ^ N.factorization p := by rw [pow_mul]
    _ ≤ p ^ N.factorization p := Nat.pow_le_pow_left hb _
    _ ≤ u + 1 := hblock
    _ ≤ 2 * u := by omega
  have hneighbor : u ^ q ≤ 2 * v := by
    rcases hadj with h | h <;> omega
  have hpow : u ^ (2 * q) ≤ 2 * N := calc
    _ = u ^ q * u ^ q := by rw [show 2 * q = q + q by omega, pow_add]
    _ ≤ u ^ q * (2 * v) := Nat.mul_le_mul_left _ hneighbor
    _ = 2 * N := by rw [hN]; ring
  have hNbound : 2 * N ≤ 2 ^ (n * L) := calc
    _ ≤ n.factorial := by omega
    _ ≤ n ^ n := Nat.factorial_le_pow n
    _ ≤ (2 ^ L) ^ n := Nat.pow_le_pow_left hnL _
    _ = 2 ^ (n * L) := by rw [← pow_mul, Nat.mul_comm L n]
  have hs : 2 ^ (b * N.factorization p * (2 * q)) ≤ 2 ^ (n * L + 2 * q) := calc
    _ = (2 ^ (b * N.factorization p)) ^ (2 * q) := by rw [pow_mul]
    _ ≤ (2 * u) ^ (2 * q) := Nat.pow_le_pow_left hbase _
    _ = 2 ^ (2 * q) * u ^ (2 * q) := by rw [mul_pow]
    _ ≤ 2 ^ (2 * q) * 2 ^ (n * L) := Nat.mul_le_mul_left _ (hpow.trans hNbound)
    _ = 2 ^ (n * L + 2 * q) := by rw [← pow_add, Nat.add_comm (2 * q) (n * L)]
  exact (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mp hs

end Brocard.LargeExponent
