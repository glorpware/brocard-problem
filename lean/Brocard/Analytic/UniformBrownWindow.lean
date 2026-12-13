import Brocard.Analytic.SignedWindow
import Brocard.Analytic.SharpPacking

/-!
Claim C5.42. For integer N ≥ 64 a closed window of width at most
N / (10 log(2N)) contains at most 4 log N − 1 Brown indices. We prove
the stronger 2 log N bound as well. The parameterized bound uses the
exact dyadic weight (N − s₂(N) − 2) log 2, with no division at zero gap.
-/

namespace Brocard.Analytic

open Finset

variable {N H : ℕ}

theorem dyadic_quarter_exponent (hN : 4 ≤ N) :
    N.factorial.factorization 2 = 2 + (N.factorial / 4).factorization 2 := by
  have he := Nat.factorization_mul (by decide : (4 : ℕ) ≠ 0) (quarter_factorial_pos hN).ne'
  rw [four_mul_quarter_factorial hN] at he
  rw [he, Finsupp.add_apply]
  have h4 : (4 : ℕ).factorization 2 = 2 := by
    rw [show (4 : ℕ) = 2 ^ 2 by decide, Nat.factorization_pow]
    simp [Nat.prime_two.factorization_self]
  rw [h4]

/-- The subtractions are in ℕ. Both removed twos are present for N ≥ 4. -/
theorem dyadic_weight_exact (hN : 4 ≤ N) :
    blockWeight (N.factorial / 4) 2 =
      ((N - (Nat.digits 2 N).sum - 2 : ℕ) : ℝ) * Real.log 2 := by
  have hs := Nat.sub_one_mul_factorization_factorial (n := N) Nat.prime_two
  rw [dyadic_quarter_exponent hN] at hs
  have h : (N.factorial / 4).factorization 2 = N - (Nat.digits 2 N).sum - 2 := by omega
  simp [blockWeight, fullBlock, h, Real.log_pow]

private theorem half_step (n : ℕ) :
    (n / 2).factorial.factorization 2 + n / 2 ≤ n.factorial.factorization 2 := by
  rw [← Nat.factorization_factorial_mul Nat.prime_two]
  exact ((Nat.factorization_le_iff_dvd (Nat.factorial_ne_zero _)
    (Nat.factorial_ne_zero n)).mpr (Nat.factorial_dvd_factorial (by omega))) 2

/-- Keeping five terms of Legendre's sum gives enough margin for the
improved count without estimates on real-valued digit lengths. -/
theorem dyadic_weight_large (hN : 256 ≤ N) :
    (621 : ℝ) / 1000 * N ≤ blockWeight (N.factorial / 4) 2 := by
  have he := dyadic_quarter_exponent (show 4 ≤ N by omega)
  have h₁ := half_step N
  have h₂ := half_step (N / 2)
  have h₃ := half_step (N / 2 / 2)
  have h₄ := half_step (N / 2 / 2 / 2)
  have h₅ := half_step (N / 2 / 2 / 2 / 2)
  have h : 9 * N ≤ 10 * (N.factorial / 4).factorization 2 := by omega
  have h' : (9 : ℝ) * N ≤ 10 * ((N.factorial / 4).factorization 2 : ℝ) := by exact_mod_cast h
  have hlog : (69 : ℝ) / 100 ≤ Real.log 2 := by linarith [Real.log_two_gt_d9]
  unfold blockWeight fullBlock
  rw [Nat.cast_pow, Nat.cast_ofNat, Real.log_pow]
  linarith only [h', mul_le_mul_of_nonneg_left hlog
    (Nat.cast_nonneg ((N.factorial / 4).factorization 2) : (0 : ℝ) ≤ _)]

theorem quarter_log_mass (hN : 4 ≤ N) :
    Real.log (N.factorial / 4 : ℕ) ≤ (N : ℝ) * Real.log N := by
  have hm := (Nat.div_le_self N.factorial 4).trans (Nat.factorial_le_pow N)
  have h : ((N.factorial / 4 : ℕ) : ℝ) ≤ (N : ℝ) ^ N := by exact_mod_cast hm
  simpa only [Real.log_pow] using Real.log_le_log
    (show (0 : ℝ) < (N.factorial / 4 : ℕ) by exact_mod_cast quarter_factorial_pos hN) h

/-- Keep the strict inequality E < W explicit in the general result. -/
theorem brown_packing_parameter (hN : 4 ≤ N) (hH : H ≤ N) (S : Finset ℕ)
    (hS : ∀ i ∈ S, N ≤ i ∧ i ≤ N + H ∧ ∃ m, IsSolution i m) :
    let T := N.factorial / 4
    let W := blockWeight T 2
    let E := (H : ℝ) * Real.log (2 * N) + 4 * Real.log 2
    E < W → (S.card : ℝ) ≤ (Real.log T - E) / (W - E) ∧
      S.card ≤ packingCap (Real.log T) W E := by
  intro T W E hg
  obtain ⟨_, _, _, _, hp, _⟩ := signed_window hN hH S hS
  have hbound := hp.sharp_bound (by simpa only [sum_singleton] using hg)
  simp only [sum_singleton, block_mass] at hbound
  exact hbound.2

theorem log_four_le_log_index (hN : 64 ≤ N) : (4 : ℝ) ≤ Real.log N := by
  have h : (2 : ℝ) ^ 6 ≤ N := by norm_num; exact_mod_cast hN
  have hh := Real.log_le_log (by positivity) h
  rw [Real.log_pow] at hh
  norm_num at hh
  linarith [Real.log_two_gt_d9]

theorem short_width (hN : 64 ≤ N) (hH : (H : ℝ) ≤ N / (10 * Real.log (2 * N))) :
    H ≤ N ∧ (H : ℝ) * Real.log (2 * N) ≤ N / 10 := by
  have hn : (0 : ℝ) < N := by exact_mod_cast (show 0 < N by omega)
  have hl : (4 : ℝ) ≤ Real.log (2 * N) :=
    (log_four_le_log_index hN).trans (Real.log_le_log hn (by linarith))
  have hh := (le_div_iff₀ (by linarith : 0 < 10 * Real.log (2 * N))).mp hH
  have hsmall : (H : ℝ) ≤ N := by
    linarith [mul_le_mul_of_nonneg_left hl (Nat.cast_nonneg H)]
  exact ⟨by exact_mod_cast hsmall, by linarith only [hh]⟩

/-- The large-index estimate uses the original correlation ceiling.
Below 256 a count of the integers in the window suffices. -/
theorem twice_log_window (hN : 64 ≤ N) (hH : (H : ℝ) ≤ N / (10 * Real.log (2 * N)))
    (S : Finset ℕ) (hS : ∀ i ∈ S, N ≤ i ∧ i ≤ N + H ∧ ∃ m, IsSolution i m) :
    (S.card : ℝ) ≤ 2 * Real.log N := by
  have hn : (0 : ℝ) < N := by exact_mod_cast (show 0 < N by omega)
  have hlog := log_four_le_log_index hN
  obtain ⟨hw, hh⟩ := short_width hN hH
  by_cases hb : 256 ≤ N
  · let E := (H : ℝ) * Real.log (2 * N) + 4 * Real.log 2
    let W := blockWeight (N.factorial / 4) 2
    have hl : 0 ≤ Real.log (2 * N) := Real.log_nonneg (by
      have : (256 : ℝ) ≤ N := by exact_mod_cast hb
      linarith)
    have hpos : 0 ≤ E := add_nonneg (mul_nonneg (Nat.cast_nonneg _) hl)
      (mul_nonneg (by norm_num) (Real.log_nonneg (by norm_num)))
    have hd : (N : ℝ) / 2 ≤ W - E := by
      have hnr : (256 : ℝ) ≤ N := by exact_mod_cast hb
      unfold W E
      linarith only [hnr, hh, dyadic_weight_large hb, Real.log_two_lt_d9]
    have hg : E < W := by linarith
    have hm := quarter_log_mass (show 4 ≤ N by omega)
    have hpack := (brown_packing_parameter (by omega) hw S hS hg).1
    apply hpack.trans
    apply (div_le_iff₀ (sub_pos.mpr hg)).mpr
    change Real.log (N.factorial / 4 : ℕ) - E ≤ 2 * Real.log N * (W - E)
    linarith only [hm, hpos, mul_le_mul_of_nonneg_left hd (by linarith : 0 ≤ Real.log N)]
  · have hsub : S ⊆ Icc N (N + H) :=
      fun i hi => mem_Icc.mpr ⟨(hS i hi).1, (hS i hi).2.1⟩
    have hh' : S.card ≤ H + 1 := by
      have := card_le_card hsub
      rw [Nat.card_Icc] at this
      omega
    have hc : (S.card : ℝ) ≤ H + 1 := by exact_mod_cast hh'
    have hsmall : (N : ℝ) < 256 := by exact_mod_cast lt_of_not_ge hb
    have h2 := hlog.trans (Real.log_le_log hn (by linarith : (N : ℝ) ≤ 2 * N))
    linarith [mul_le_mul_of_nonneg_left h2 (Nat.cast_nonneg H)]

/-- Both the explicitly requested estimate and the parity-sensitive
parameterized theorem, with the binary digit sum written out. -/
theorem uniform_brown_window (hN : 64 ≤ N) (S : Finset ℕ)
    (hS : ∀ i ∈ S, N ≤ i ∧ i ≤ N + H ∧ ∃ m, IsSolution i m) :
    let W := ((N - (Nat.digits 2 N).sum - 2 : ℕ) : ℝ) * Real.log 2
    let E := (H : ℝ) * Real.log (2 * N) + 4 * Real.log 2
    let M := Real.log (N.factorial / 4 : ℕ)
    (H ≤ N → E < W → (S.card : ℝ) ≤ (M - E) / (W - E) ∧ S.card ≤ packingCap M W E) ∧
    ((H : ℝ) ≤ N / (10 * Real.log (2 * N)) →
      (S.card : ℝ) ≤ 2 * Real.log N ∧ (S.card : ℝ) ≤ 4 * Real.log N - 1) := by
  dsimp only
  rw [← dyadic_weight_exact (show 4 ≤ N by omega)]
  refine ⟨fun hw => brown_packing_parameter (by omega) hw S hS, ?_⟩
  intro hh
  have hc := twice_log_window hN hh S hS
  exact ⟨hc, by linarith [log_four_le_log_index hN]⟩

end Brocard.Analytic
