import Mathlib
import Brocard.Arithmetic.BlockCapacity
import Brocard.Arithmetic.ForcedLinearBlock

/-!
Claim A8.30: the full product of forced linear blocks divides the linear
factor, giving the generalized capacity inequality. Draft, not built.
-/

namespace Brocard.OddCapacity

theorem odd_linear_capacity {N u v q : ℕ} (hq : q.Prime) (ho : Odd q)
    (hu : 2 ≤ u) (hv : 0 < v) (hN : N = u ^ q * v)
    (hadj : v = u ^ q + 1 ∨ v + 1 = u ^ q) :
    (blockCapacity N (fun p => ¬q ∣ p ∧ ¬q ∣ p - 1 ∧ ¬q ∣ N.factorization p)) ^
      (2 * q) ≤ 2 ^ (2 * q + 1) * N := by
  let P : ℕ → Prop := fun p => ¬q ∣ p ∧ ¬q ∣ p - 1 ∧ ¬q ∣ N.factorization p
  let D := blockCapacity N P
  have hd := block_capacity_factorization N P
  have hproduct (a : ℕ) (ha : a ≠ 0)
      (hblocks : ∀ p : ℕ, p.Prime → P p → p ^ N.factorization p ∣ a) :
      D ∣ a := by
    apply (Nat.factorization_prime_le_iff_dvd hd.1 ha).mpr
    intro p hp
    by_cases hP : P p
    · rw [hd.2, Finsupp.filter_apply_pos _ _ hP]
      exact (hp.pow_dvd_iff_le_factorization ha).mp (hblocks p hp hP)
    · rw [hd.2, Finsupp.filter_apply_neg _ _ hP]
      exact Nat.zero_le _
  have hDle : D ≤ 2 * u := by
    rcases hadj with hplus | hminus
    · have hdiv : D ∣ u + 1 := hproduct _ (by omega) (by
        intro p hp hP
        rcases Brocard.LargeExponent.forced_linear_block hp hq ho
          hP.1 hP.2.1 hu hv hN (Or.inl hplus) hP.2.2 with h | h
        · exact h.2
        · omega)
      exact (Nat.le_of_dvd (by omega) hdiv).trans (by omega)
    · have hdiv : D ∣ u - 1 := hproduct _ (by omega) (by
        intro p hp hP
        rcases Brocard.LargeExponent.forced_linear_block hp hq ho
          hP.1 hP.2.1 hu hv hN (Or.inr hminus) hP.2.2 with h | h
        · omega
        · exact h.2)
      exact (Nat.le_of_dvd (by omega : 0 < u - 1) hdiv).trans (by omega)
  have hx : u ^ q ≤ 2 * v := by rcases hadj with h | h <;> omega
  have hpow : u ^ (2 * q) ≤ 2 * N := calc
    _ = u ^ q * u ^ q := by rw [show 2 * q = q + q by omega, pow_add]
    _ ≤ u ^ q * (2 * v) := Nat.mul_le_mul_left _ hx
    _ = 2 * N := by rw [hN]; ring
  calc
    D ^ (2 * q) ≤ (2 * u) ^ (2 * q) := Nat.pow_le_pow_left hDle _
    _ = 2 ^ (2 * q) * u ^ (2 * q) := by rw [mul_pow]
    _ ≤ 2 ^ (2 * q) * (2 * N) := Nat.mul_le_mul_left _ hpow
    _ = 2 ^ (2 * q + 1) * N := by rw [pow_succ]; ring

end Brocard.OddCapacity
