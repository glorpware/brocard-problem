-- --- Imports --- --

import drafts.ConditionalHeight.TraceCriterion

/-!
Claim E8.22. If N ≥ 2^68 and m² = 4N + 1, the product
inequality at 2m forces N below 2^b times the seventh power of its radical
and the fourth power of its simple part. The exponent b is 85 when the
exponent of two in N is even and 92 otherwise.

Only the inequality at this trace is needed. See docs/research/trace-classification.md.
-/

set_option autoImplicit false

noncomputable section
namespace Brocard.Draft.TraceClassification

open Brocard.Draft.ConditionalHeight
open Brocard.Draft.ConditionalHeight.Traces
open Real UniqueFactorizationMonoid

-- --- The integer on the two sides of the comparison --- --

----------------------------------------------------------------
/-- Retaining two extra copies of two in A saves seven powers of two in the bound. -/
def allowance (N : ℕ) : ℕ := if 2 ∣ N.factorization 2 then 85 else 92

----------------------------------------------------------------
/-- The radical is taken in the natural numbers, before any coercion to the reals. -/
def threshold (N : ℕ) : ℕ := 2 ^ allowance N * (radical N : ℕ) ^ 7 * simplePart N ^ 4

----------------------------------------------------------------
/-- Even an empty product of primes is positive. -/
private theorem simple_pos (N : ℕ) : 0 < simplePart N :=
  Finset.prod_pos fun _ hp => (Nat.prime_of_mem_primeFactors (Finset.mem_filter.mp hp).1).pos

----------------------------------------------------------------
/-- The integer comparison can be tested by taking logarithms. -/
theorem threshold_pos (N : ℕ) : 0 < threshold N := by
  have hr := Nat.radical_pos N
  have hs := simple_pos N
  unfold threshold
  positivity

----------------------------------------------------------------
/-- The two prime products contribute exactly the weight from E8.15. -/
theorem log_threshold (N : ℕ) :
    log (threshold N) = cost N + (allowance N : ℝ) * log 2 := by
  have hr := Nat.radical_pos N
  have hs := simple_pos N
  simp only [threshold, Nat.cast_mul, Nat.cast_pow, Nat.cast_ofNat]
  rw [log_mul (by positivity) (by positivity), log_mul (by positivity) (by positivity),
    log_pow, log_pow, log_pow, cost_products]
  simp only [Nat.cast_ofNat]
  ring

-- --- The trace of a candidate square --- --

variable {m N k : ℕ}

----------------------------------------------------------------
/-- Doubling the root turns the equation into a discriminant identity. -/
private theorem trace_square (hm : m ^ 2 = 4 * N + 1) :
    (2 * m) ^ 2 = 16 * N + 4 := by
  rw [mul_pow, hm]
  ring

----------------------------------------------------------------
/-- A large candidate reaches the trace cutoff and cannot give a multiple of four. -/
theorem trace_data (hN : 2 ^ 68 ≤ N) (hm : m ^ 2 = 4 * N + 1) :
    2 ^ 36 ≤ 2 * m ∧ ¬4 ∣ 2 * m ∧ disc (2 * m) = 16 * N := by
  have hs := trace_square hm
  have hk : 2 ^ 36 ≤ 2 * m := by
    by_contra! h
    have hu := Nat.pow_le_pow_left h.le 2
    norm_num at hu hN
    omega
  have hd : ¬4 ∣ 2 * m := by
    rintro ⟨j, hj⟩
    rw [show m = 2 * j by omega, mul_pow] at hm
    omega
  have he : disc (2 * m) + 4 = (2 * m) ^ 2 := by
    obtain ⟨j, hj⟩ := Nat.exists_eq_add_of_le (show 2 ≤ 2 * m by omega)
    rw [hj, disc, Nat.add_sub_cancel_left]
    ring
  exact ⟨hk, hd, by omega⟩

-- --- What the canonical assignment retains at two --- --

----------------------------------------------------------------
/-- An already repeated prime stays repeated when multiplied in twice more. -/
private theorem cost_four (hN : 0 < N) (he : 2 ≤ N.factorization 2) :
    cost (4 * N) = cost N := by
  have hd : 4 ∣ N := (Nat.prime_two.pow_dvd_iff_le_factorization (k := 2) hN.ne').mpr he
  have hs : (4 * N).primeFactors = N.primeFactors := by
    rw [Nat.primeFactors_mul (by decide) hN.ne']
    exact Finset.union_eq_right.mpr (Nat.primeFactors_mono hd hN.ne')
  unfold cost
  rw [hs]
  apply Finset.sum_congr rfl
  intro p _
  rw [Nat.factorization_mul (by decide) hN.ne', Finsupp.add_apply]
  by_cases hp : p = 2
  · subst p
    have ha : (4 : ℕ).factorization 2 + N.factorization 2 ≠ 1 := by omega
    have hb : N.factorization 2 ≠ 1 := by omega
    simp only [weight, ite_eq_right ha, ite_eq_right hb]
  · rw [show (4 : ℕ) = 2 ^ 2 by decide, Nat.prime_two.factorization_pow,
      Finsupp.single_eq_of_ne hp, zero_add]

----------------------------------------------------------------
/-- The larger neighbor exponent is v₂(N) + 2. Even parity forces v₂(N) ≥ 2. -/
theorem canonical_cases (hk : 2 < k) (he : 2 ∣ k) (hd : ¬4 ∣ k)
    (hN : 0 < N) (hΔ : disc k = 16 * N) :
    (2 ∣ N.factorization 2 ∧ 2 ≤ N.factorization 2 ∧ A k = 4 * N) ∨
      (¬2 ∣ N.factorization 2 ∧ A k = N) := by
  obtain ⟨hh, hv⟩ := even_high hk he hd
  rw [hΔ, show (16 : ℕ) = 2 ^ 4 by decide,
    Nat.factorization_mul (by decide) hN.ne', Finsupp.add_apply,
    Nat.factorization_pow_self Nat.prime_two] at hv
  have ha := disc_eq hk hd
  rw [hΔ, Traces.discard, ite_eq_left he] at ha
  by_cases hp : 2 ∣ N.factorization 2
  · rw [ite_eq_left (show 2 ∣ high k 2 by omega)] at ha
    exact Or.inl ⟨hp, by omega, by omega⟩
  · rw [ite_eq_right (show ¬2 ∣ high k 2 by omega)] at ha
    exact Or.inr ⟨hp, by omega⟩

----------------------------------------------------------------
/-- Both cases have the same cost. Charge the difference in log A to the allowance. -/
private theorem canonical_logs (hk : 2 < k) (he : 2 ∣ k) (hd : ¬4 ∣ k)
    (hN : 0 < N) (hΔ : disc k = 16 * N) :
    cost (A k) = cost N ∧
      7 * log (A k) + 2 * ((allowance N : ℝ) * log 2) = 7 * log N + 184 * log 2 := by
  rcases canonical_cases hk he hd hN hΔ with ⟨hp, hv, ha⟩ | ⟨hp, ha⟩
  · rw [ha, allowance, ite_eq_left hp]
    refine ⟨cost_four hN hv, ?_⟩
    rw [Nat.cast_mul, Nat.cast_ofNat, log_mul (by norm_num) (by positivity),
      show (4 : ℝ) = 2 ^ 2 by norm_num, log_pow]
    simp only [Nat.cast_ofNat]
    ring
  · rw [ha, allowance, ite_eq_right hp]
    refine ⟨rfl, ?_⟩
    simp only [Nat.cast_ofNat]
    ring

-- --- The strict upper bound --- --

----------------------------------------------------------------
/-- The four added to the square costs at most 1/100 in its logarithm. -/
private theorem trace_log (hk : 0 < k) (hN : 25 ≤ N) (hs : k ^ 2 = 16 * N + 4) :
    2 * log k ≤ log N + 4 * log 2 + 1 / 100 := by
  have hn : (25 : ℝ) ≤ N := by exact_mod_cast hN
  have hn₀ : 0 < N := by omega
  have hs' : (k : ℝ) ^ 2 = 16 * (N : ℝ) + 4 := by exact_mod_cast hs
  have hu : (k : ℝ) ^ 2 ≤ (101 / 100 * 2 ^ 4) * (N : ℝ) := by
    linarith only [hs', hn]
  have hl := log_le_log (by positivity) hu
  rw [log_mul (by norm_num) (by positivity), log_mul (by norm_num) (by norm_num),
    log_pow, log_pow] at hl
  simp only [Nat.cast_ofNat] at hl
  linarith only [hl, log_le_sub_one_of_pos (by norm_num : (0 : ℝ) < 101 / 100)]

----------------------------------------------------------------
/-- The logarithmic comparison has a strict rational margin in both parity cases. -/
theorem log_margin (hN : 2 ^ 68 ≤ N) (hm : m ^ 2 = 4 * N + 1)
    (hb : ProductBound (2 * m)) :
    log N + 1 / 200 < log (threshold N) := by
  obtain ⟨hk, hd, hΔ⟩ := trace_data hN hm
  have hk' : 2 < 2 * m := by omega
  obtain ⟨hc, ha⟩ := canonical_logs hk' (dvd_mul_right 2 m) hd (by omega : 0 < N) hΔ
  have hu := (product_iff_log hk' hd).mp hb
  rw [hc] at hu
  have hl := trace_log (by omega : 0 < 2 * m) (by omega : 25 ≤ N) (trace_square hm)
  rw [log_threshold]
  linarith only [hu, ha, hl, log_two_bounds.1, log_three_bounds.2]

----------------------------------------------------------------
/-- E8.22. A single trace inequality bounds the quarter factorial candidate. -/
theorem quarter_lt_threshold (hN : 2 ^ 68 ≤ N) (hm : m ^ 2 = 4 * N + 1)
    (hb : ProductBound (2 * m)) : N < threshold N := by
  have hn : 0 < N := by omega
  have ht := threshold_pos N
  have h : (N : ℝ) < (threshold N : ℝ) := by
    apply (log_lt_log_iff (by positivity) (by positivity)).mp
    linarith only [log_margin hN hm hb]
  exact_mod_cast h

end Brocard.Draft.TraceClassification
