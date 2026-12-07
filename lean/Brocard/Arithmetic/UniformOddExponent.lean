import Mathlib
import Brocard.Arithmetic.CyclotomicCapacity
import Brocard.Arithmetic.ProgressionCapacityUpper
import Brocard.Arithmetic.FactorialDyadicLower
import Brocard.Arithmetic.ExactValuationInterval

/-!
Claim A8.35: let n!=4N=u^q*v*4, u≥2, v>0 consecutive to u^q, q an odd prime, L≥4 and
2^(L−1)≤n≤2^L. Then

    (q−1)(L−3) ≤ L(L+1)+2,
    and if L≥8 then q≤2L.

Dividing by L−3 gives q ≤ L+5+14/(L−3); the Lean theorem states only the two displayed
conclusions.
-/

namespace Brocard.OddCapacity

theorem uniform_odd_exponent {N n q u v L : ℕ}
    (hF : n.factorial = 4 * N) (hq : q.Prime) (ho : Odd q)
    (hu : 2 ≤ u) (hv : 0 < v) (hN : N = u ^ q * v)
    (hadj : v = u ^ q + 1 ∨ v + 1 = u ^ q)
    (hL : 4 ≤ L) (hnlo : 2 ^ (L - 1) ≤ n) (hnhi : n ≤ 2 ^ L) :
    (q - 1) * (L - 3) ≤ L * (L + 1) + 2 ∧
      (8 ≤ L → q ≤ 2 * L) := by
  have hn : 0 < n := (pow_pos (by decide) _).trans_le hnlo
  obtain ⟨p, hp, hd⟩ := Nat.ne_one_iff_exists_prime_dvd.mp (by omega : u ≠ 1)
  have hpq : p ^ q ∣ u ^ q := pow_dvd_pow_of_dvd hd _
  have hpF : p ^ q ∣ n.factorial := by
    rw [hF, hN]
    exact dvd_mul_of_dvd_right (dvd_mul_of_dvd_left hpq _) _
  have he := (hp.pow_dvd_iff_le_factorization (Nat.factorial_ne_zero _)).mp hpF
  have hval := (Brocard.Distribution.exact_valuation_interval (n := n) hp rfl).2
  have hqn : q ≤ n := calc
    q ≤ n.factorial.factorization p := he
    _ ≤ (p - 1) * n.factorial.factorization p := by
      have h := hp.two_le
      simpa using Nat.mul_le_mul_right (n.factorial.factorization p) (show 1 ≤ p - 1 by omega)
    _ ≤ n := hval
  have hlow := factorial_dyadic_lower (L - 4) n (by
    rw [show L - 4 + 3 = L - 1 by omega]; exact hnlo)
  rw [show L - 4 + 1 = L - 3 by omega, hF] at hlow
  have hNlow : 2 ^ (n * (L - 3) + 1) ≤ N := by
    have hpow : (2 : ℕ) ^ (n * (L - 3) + 3) =
        4 * 2 ^ (n * (L - 3) + 1) := by
      rw [show n * (L - 3) + 3 = 2 + (n * (L - 3) + 1) by omega, pow_add]
      norm_num
    rw [hpow] at hlow
    omega
  have hcyc := cyclotomic_capacity hq ho hu hv hN hadj
  have hup := progression_capacity_upper hF hq ho hqn hL hnhi
  have hpow : (2 : ℕ) ^ ((n * (L - 3) + 1) * (q - 1)) ≤
      2 ^ (3 * q - 1 + n * L * (L + 1)) := calc
    _ = (2 ^ (n * (L - 3) + 1)) ^ (q - 1) := by rw [pow_mul]
    _ ≤ N ^ (q - 1) := Nat.pow_le_pow_left hNlow _
    _ ≤ _ := hcyc.trans (by
      rw [pow_add]
      exact Nat.mul_le_mul_left _ hup)
  have hexp := (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mp hpow
  have hq1 : 1 ≤ q := hq.pos
  have hmul : n * ((q - 1) * (L - 3)) ≤ n * (L * (L + 1) + 2) := by
    obtain ⟨a, rfl⟩ : ∃ a, q = a + 1 := ⟨q - 1, by omega⟩
    obtain ⟨b, rfl⟩ : ∃ b, L = b + 3 := ⟨L - 3, by omega⟩
    rw [show 3 * (a + 1) - 1 = 3 * a + 2 by omega] at hexp
    simp only [Nat.add_sub_cancel] at hexp ⊢
    nlinarith
  have hfinal := Nat.le_of_mul_le_mul_left hmul hn
  refine ⟨hfinal, ?_⟩
  intro h8
  by_contra! hbad
  have h1 : 2 * L ≤ q - 1 := by omega
  have h2 := Nat.mul_le_mul_right (L - 3) h1
  have h3 : 0 ≤ (L - 8) * (L - 1) := Nat.zero_le _
  have h4 : L - 3 + 3 = L := by omega
  nlinarith

end Brocard.OddCapacity
