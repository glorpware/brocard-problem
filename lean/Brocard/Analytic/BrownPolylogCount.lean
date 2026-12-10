import Brocard.Analytic.BrownWindowData
import Brocard.Analytic.DivisorPacking
import Brocard.Analytic.DyadicPolylogCount

/-! Claim C5.17. A short interval contains at most a logarithmic number
of Brown indices. Dyadic covering gives a cubic logarithmic count through
any prescribed endpoint. -/

namespace Brocard.Analytic

open Finset

/-- Every finite set of Brown indices in this interval has at most eight
times the logarithm of its starting index as its cardinality. -/
theorem brown_window_card (N H : ℕ) (S : Finset ℕ) (hN : 64 ≤ N) (hH : H ≤ N)
    (hwidth : (H : ℝ) * Real.log (2 * (N : ℝ)) ≤ (N : ℝ) / 16)
    (hS : ∀ i ∈ S, N ≤ i ∧ i ≤ N + H ∧ ∃ m, Brocard.IsSolution i m) :
    (S.card : ℝ) ≤ 8 * Real.log N := by
  classical
  let T := N.factorial / 4
  let q (p : ℕ) := p ^ T.factorization p
  let D := (H : ℝ) * Real.log (2 * (N : ℝ))
  let U := 4 * Real.sqrt (T : ℝ) * Real.exp (D / 2)
  have hNr : (64 : ℝ) ≤ N := by exact_mod_cast hN
  have hNpos : (0 : ℝ) < N := by linarith
  have height := Nat.dvd_factorial (by decide : 0 < 8) (show 8 ≤ N by omega)
  obtain ⟨b, hb⟩ := height
  have hTpos : 0 < T := by
    have hf := Nat.factorial_pos N
    dsimp [T]
    omega
  have hTr : (0 : ℝ) < T := by exact_mod_cast hTpos
  have h2 : 2 ∈ T.primeFactors := by
    apply Nat.mem_primeFactors.mpr
    refine ⟨Nat.prime_two, ⟨b, ?_⟩, hTpos.ne'⟩
    dsimp [T]
    omega
  have hq (p : ℕ) (hp : p ∈ T.primeFactors) : 0 < q p :=
    pow_pos (Nat.pos_of_mem_primeFactors hp) _
  have hm : (∑ p ∈ T.primeFactors, Real.log (q p)) = Real.log T := by
    rw [Real.log_nat_eq_sum_factorization T]
    simp only [q, Nat.cast_pow, Real.log_pow]
    rfl
  have hmass : Real.log (T : ℝ) ≤ (N : ℝ) * Real.log N := by
    have hnat := (Nat.div_le_self N.factorial 4).trans (Nat.factorial_le_pow N)
    have hr : (T : ℝ) ≤ (N : ℝ) ^ N := by exact_mod_cast hnat
    simpa only [Real.log_pow] using Real.log_le_log hTr hr
  have hD : 0 ≤ D := mul_nonneg (Nat.cast_nonneg _) (Real.log_nonneg (by linarith))
  have hlog4 : Real.log 4 ≤ 2 := by
    calc
      Real.log 4 = Real.log ((2 : ℝ) ^ 2) := by norm_num
      _ = 2 * Real.log 2 := by rw [Real.log_pow]; norm_num
      _ ≤ 2 := by linarith [Real.log_two_lt_d9]
  have hE : 2 * Real.log U - Real.log T = 2 * Real.log 4 + D := by
    dsimp only [U]
    rw [Real.log_mul (mul_ne_zero (by norm_num) (Real.sqrt_pos.mpr hTr).ne')
        (Real.exp_pos _).ne', Real.log_mul (by norm_num) (Real.sqrt_pos.mpr hTr).ne',
        Real.log_sqrt hTr.le, Real.log_exp]
    ring
  have hEpos : 0 ≤ 2 * Real.log U - Real.log T := by
    rw [hE]
    linarith [Real.log_nonneg (by norm_num : (1 : ℝ) ≤ 4)]
  have hEupper : 2 * Real.log U - Real.log T ≤ (N : ℝ) / 8 := by
    rw [hE]
    change D ≤ (N : ℝ) / 16 at hwidth
    linarith
  have hw : (N : ℝ) / 4 ≤ Real.log (q 2) := by
    simpa [q, T] using brown_window_dyadic_weight hN
  obtain ⟨x, hinj, halign, hres, hdiam⟩ := brown_window_data hN hH S hS
  have hpack := divisor_packing S T.primeFactors x q 2 U h2 hq
    (fun p hp r hr hpr => Nat.coprime_pow_primes _ _
      (Nat.prime_of_mem_primeFactors hp) (Nat.prime_of_mem_primeFactors hr) hpr)
    (fun i hi j hj hne heq => hne (hinj hi hj heq))
    (fun i hi j hj _ => by simpa [Int.cast_natAbs, T, D, U] using hdiam i hi j hj)
    (fun i hi p hp => by simpa [q, T] using hres i hi p (Nat.prime_of_mem_primeFactors hp))
    (fun i hi => by simpa [q, T] using halign i hi)
    (by rw [hm]; linarith)
  dsimp only at hpack
  rw [hm] at hpack
  have hsize : (S.card : ℝ) * ((N : ℝ) / 8) ≤ (N : ℝ) * Real.log N := by
    calc
      _ ≤ (S.card : ℝ) * (Real.log (q 2) - (2 * Real.log U - Real.log T)) :=
        mul_le_mul_of_nonneg_left (by linarith) (Nat.cast_nonneg _)
      _ ≤ _ := hpack.trans (by linarith)
  apply (le_of_mul_le_mul_right ?_ hNpos : (S.card : ℝ) ≤ 8 * Real.log N)
  linarith [show (N : ℝ) * Real.log N = Real.log N * N by ring]

/-- All natural indices through X for which the factorial plus one is a square. -/
noncomputable def brownIndicesThrough (X : ℕ) : Finset ℕ := by
  classical
  exact (range (X + 1)).filter (fun n => ∃ m, Brocard.IsSolution n m)

/-- Every Brown index is included. The bound is cubic in the integer
base-two logarithm of the endpoint and uses no conjectural hypothesis. -/
theorem brown_index_count (X : ℕ) :
    (brownIndicesThrough X).card ≤ 10000 * (X.log2 + 2) ^ 3 := by
  classical
  have hlocal : LocalLogCount (fun n => ∃ m, Brocard.IsSolution n m) := by
    intro N H S hN hH hwidth hS hP
    exact brown_window_card N H S hN hH hwidth fun i hi =>
      ⟨(hS i hi).1, (hS i hi).2, hP i hi⟩
  have hpow : X ≤ 2 ^ (X.log2 + 1) := by
    by_cases hz : X = 0
    · subst X; simp
    · exact ((Nat.log2_lt hz).mp (Nat.lt_succ_self _)).le
  apply dyadic_polylog_count _ hlocal (X.log2 + 1) (brownIndicesThrough X)
  · intro n hn
    exact (Nat.le_of_lt_succ (mem_range.mp (mem_filter.mp hn).1)).trans hpow
  · intro n hn
    exact (mem_filter.mp hn).2

end Brocard.Analytic
