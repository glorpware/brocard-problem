import Mathlib
import Brocard.Arithmetic.BlockCapacity
import Brocard.Arithmetic.ExactValuationInterval

/-!
Claim A8.40: if n>0 and n!=4N, then log B_q(n)/n ≤ sum_{p≤n, p=q or p≡1 mod q} log p/(p−1),
where the sum is over primes only.
-/

namespace Brocard.OddCapacity

theorem cyclotomic_log_mass {n N q : ℕ} (hn : 0 < n)
    (hF : n.factorial = 4 * N) :
    Real.log (blockCapacity N (fun p => p = q ∨ q ∣ p - 1) : ℝ) / (n : ℝ) ≤
      ∑ p ∈ (Finset.range (n + 1)).filter
        (fun p => p.Prime ∧ (p = q ∨ q ∣ p - 1)),
        Real.log (p : ℝ) / ((p : ℝ) - 1) := by
  let P : ℕ → Prop := fun p => p = q ∨ q ∣ p - 1
  let B := blockCapacity N P
  let S := (N.factorization.support).filter P
  let T := (Finset.range (n + 1)).filter (fun p => p.Prime ∧ P p)
  have hB := block_capacity_factorization N P
  have hN0 : N ≠ 0 := by
    intro h
    rw [h, mul_zero] at hF
    exact Nat.factorial_ne_zero _ hF
  have hdiv : N ∣ n.factorial := ⟨4, by rw [hF]; ring⟩
  have hsup (p : ℕ) (hp : p ∈ S) : p.Prime ∧ p ≤ n ∧ P p := by
    have hm := Finset.mem_filter.mp hp
    have hne := Finsupp.mem_support_iff.mp hm.1
    have hprime : p.Prime := by
      by_contra h
      exact hne (Nat.factorization_eq_zero_of_non_prime N h)
    exact ⟨hprime,
      hprime.dvd_factorial.mp (dvd_trans (Nat.dvd_of_factorization_pos hne) hdiv), hm.2⟩
  have hsub : S ⊆ T := by
    intro p hp
    obtain ⟨hp', hpn, hP⟩ := hsup p hp
    exact Finset.mem_filter.mpr ⟨Finset.mem_range.mpr (by omega), hp', hP⟩
  have hlog : Real.log (B : ℝ) =
      ∑ p ∈ S, (N.factorization p : ℝ) * Real.log (p : ℝ) := by
    rw [Real.log_nat_eq_sum_factorization, hB.2]
    simp only [Finsupp.sum, Finsupp.support_filter]
    apply Finset.sum_congr rfl
    intro p hp
    rw [Finsupp.filter_apply_pos _ _ (Finset.mem_filter.mp hp).2]
  have hnr : 0 < (n : ℝ) := by exact_mod_cast hn
  have hmass : Real.log (B : ℝ) ≤
      (n : ℝ) * ∑ p ∈ S, Real.log (p : ℝ) / ((p : ℝ) - 1) := by
    rw [hlog, Finset.mul_sum]
    apply Finset.sum_le_sum
    intro p hp
    have hprime := (hsup p hp).1
    have hp2 := hprime.two_le
    have hpR : 0 < (p : ℝ) - 1 := by
      have hh : (2 : ℝ) ≤ p := by exact_mod_cast hp2
      linarith
    have hval := (Nat.mul_le_mul_left (p - 1)
      (((Nat.factorization_le_iff_dvd hN0 (Nat.factorial_ne_zero _)).mpr hdiv) p)).trans
        (Brocard.Distribution.exact_valuation_interval (n := n) hprime rfl).2
    have hvalR : ((p : ℝ) - 1) * (N.factorization p : ℝ) ≤ (n : ℝ) := by
      have h := (Nat.cast_le (α := ℝ)).mpr hval
      rwa [Nat.cast_mul, Nat.cast_sub (by omega : 1 ≤ p), Nat.cast_one] at h
    have he : (N.factorization p : ℝ) ≤ (n : ℝ) / ((p : ℝ) - 1) :=
      (le_div_iff₀ hpR).mpr (by rw [mul_comm]; exact hvalR)
    calc
      _ ≤ ((n : ℝ) / ((p : ℝ) - 1)) * Real.log (p : ℝ) :=
        mul_le_mul_of_nonneg_right he (Real.log_natCast_nonneg p)
      _ = _ := by ring
  calc
    Real.log (B : ℝ) / (n : ℝ) ≤
        ∑ p ∈ S, Real.log (p : ℝ) / ((p : ℝ) - 1) :=
      (div_le_iff₀ hnr).mpr (by simpa [mul_comm] using hmass)
    _ ≤ ∑ p ∈ T, Real.log (p : ℝ) / ((p : ℝ) - 1) := by
      apply Finset.sum_le_sum_of_subset_of_nonneg hsub
      intro p hp _
      have hprime : p.Prime := (Finset.mem_filter.mp hp).2.1
      have hp2 : (2 : ℝ) ≤ p := by exact_mod_cast hprime.two_le
      exact div_nonneg (Real.log_natCast_nonneg p) (by linarith)

end Brocard.OddCapacity
