import Mathlib
import Brocard.Arithmetic.BlockCapacity
import Brocard.Arithmetic.CyclotomicCapacity
import Brocard.Arithmetic.ExactValuationInterval
import Brocard.Arithmetic.NormalizedFactorialLog
import Brocard.Arithmetic.ExplicitExponentMargin

/-!
Claim A8.44: if n≥10^6, n!=4N, N=u^q v, u≥2, v>0 consecutive to u^q, q an odd prime, and the
two mass upper bounds of A8.43 hold for M=log B_q(n)/n in their respective ranges, then q=3.

The upper bounds are hypotheses: their assembly from published prime estimates is a written
argument in A8.45, not yet linked into Lean.
-/

namespace Brocard.OddCapacity

theorem explicit_odd_prime_bound {n N u v q : ℕ}
    (hn : 1000000 ≤ n) (hq : q.Prime) (ho : Odd q)
    (hu : 2 ≤ u) (hv : 0 < v) (hN : N = u ^ q * v)
    (hF : n.factorial = 4 * N)
    (hadj : v = u ^ q + 1 ∨ v + 1 = u ^ q)
    (hsmall : 5 ≤ q → q ≤ 13 →
      Real.log (blockCapacity N (fun p => p = q ∨ q ∣ p - 1) : ℝ) / (n : ℝ) ≤
        (13 / 50) * Real.log (n : ℝ) + 16 / 25)
    (hlarge : 17 ≤ q →
      ((q : ℝ) - 1) *
        (Real.log (blockCapacity N (fun p => p = q ∨ q ∣ p - 1) : ℝ) / (n : ℝ)) ≤
        2 * (q : ℝ) + (41 / 10) * (Real.log (n : ℝ) - 3)) :
    q = 3 := by
  by_contra hneq
  have hq5 : 5 ≤ q := by
    have h := hq.two_le
    obtain ⟨a, ha⟩ := ho
    omega
  have hcases : q ≤ 13 ∨ 17 ≤ q := by
    by_contra! h
    obtain ⟨h1, h2⟩ := h
    interval_cases q <;> norm_num at hq
  have hn0 : 0 < (n : ℝ) := by exact_mod_cast (show 0 < n by omega)
  have hqn : q ≤ n := by
    obtain ⟨p, hp, hd⟩ := Nat.ne_one_iff_exists_prime_dvd.mp (by omega : u ≠ 1)
    have hdq : p ^ q ∣ u ^ q := pow_dvd_pow_of_dvd hd _
    have hdF : p ^ q ∣ n.factorial := by
      rw [hF, hN]
      exact dvd_mul_of_dvd_right (dvd_mul_of_dvd_left hdq _) _
    have he := (hp.pow_dvd_iff_le_factorization (Nat.factorial_ne_zero _)).mp hdF
    have hval := (Brocard.Distribution.exact_valuation_interval (n := n) hp rfl).2
    calc
      q ≤ n.factorial.factorization p := he
      _ ≤ (p - 1) * n.factorial.factorization p := by
        have hh := hp.two_le
        simpa using Nat.mul_le_mul_right (n.factorial.factorization p)
          (show 1 ≤ p - 1 by omega)
      _ ≤ n := hval
  have hlogn : 13 ≤ Real.log (n : ℝ) := by
    have hh : (2 ^ 19 : ℕ) ≤ n := by norm_num; omega
    have hhR : (2 : ℝ) ^ 19 ≤ (n : ℝ) := by exact_mod_cast hh
    have hl := Real.log_le_log (by positivity : 0 < (2 : ℝ) ^ 19) hhR
    rw [Real.log_pow] at hl
    norm_num at hl
    linarith [Real.log_two_gt_d9]
  let B := blockCapacity N (fun p => p = q ∨ q ∣ p - 1)
  have hB := (block_capacity_factorization N (fun p => p = q ∨ q ∣ p - 1)).1
  have hB0 : 0 < (B : ℝ) := by
    exact_mod_cast Nat.pos_of_ne_zero hB
  have hN0 : 0 < (N : ℝ) := by
    have hh : 0 < N := by rw [hN]; positivity
    exact_mod_cast hh
  have hcyc := cyclotomic_capacity hq ho hu hv hN hadj
  have hcycR : (N : ℝ) ^ (q - 1) ≤ (2 : ℝ) ^ (3 * q - 1) * (B : ℝ) ^ (2 * q) := by
    exact_mod_cast hcyc
  have hlog := Real.log_le_log (pow_pos hN0 _) hcycR
  rw [Real.log_mul (pow_ne_zero _ (by norm_num)) (pow_ne_zero _ hB0.ne'),
    Real.log_pow, Real.log_pow, Real.log_pow] at hlog
  rw [Nat.cast_sub (show 1 ≤ q by omega),
    Nat.cast_sub (show 1 ≤ 3 * q by omega)] at hlog
  push_cast at hlog
  have hqR : (5 : ℝ) ≤ q := by exact_mod_cast hq5
  have hFlog := normalized_factorial_log_lower (by omega : 2 ≤ n) hF
  have hl := mul_le_mul_of_nonneg_left hFlog (show 0 ≤ (q : ℝ) - 1 by linarith)
  have he := mul_le_mul_of_nonneg_left (show Real.log (2 : ℝ) ≤ 1 by
      linarith [Real.log_two_lt_d9]) (show 0 ≤ 3 * (q : ℝ) - 1 by linarith)
  have hraw : ((q : ℝ) - 1) * ((n : ℝ) * (Real.log (n : ℝ) - 2)) ≤
      (3 * (q : ℝ) - 1) + 2 * (q : ℝ) * Real.log (B : ℝ) := by
    linarith only [hlog, hl, he]
  have hcap : ((q : ℝ) - 1) * (Real.log (n : ℝ) - 2) ≤
      (3 * (q : ℝ) - 1) / (n : ℝ) +
        2 * (q : ℝ) * (Real.log (B : ℝ) / (n : ℝ)) := by
    apply (mul_le_mul_iff_of_pos_right hn0).mp
    have hleft : ((q : ℝ) - 1) * (Real.log (n : ℝ) - 2) * (n : ℝ) =
        ((q : ℝ) - 1) * ((n : ℝ) * (Real.log (n : ℝ) - 2)) := by ring
    have hright : ((3 * (q : ℝ) - 1) / (n : ℝ) +
        2 * (q : ℝ) * (Real.log (B : ℝ) / (n : ℝ))) * (n : ℝ) =
        (3 * (q : ℝ) - 1) + 2 * (q : ℝ) * Real.log (B : ℝ) := by
      field_simp [hn0.ne']
    rw [hleft, hright]
    exact hraw
  exact explicit_exponent_margin hqR
    (by exact_mod_cast (show 200 ≤ n by omega))
    (by exact_mod_cast hqn) hlogn hcap
    (by rcases hcases with h | h
        · exact Or.inl (by exact_mod_cast h)
        · exact Or.inr (by exact_mod_cast h))
    (fun h => hsmall hq5 (by exact_mod_cast h))
    (fun h => hlarge (by exact_mod_cast h))

end Brocard.OddCapacity
