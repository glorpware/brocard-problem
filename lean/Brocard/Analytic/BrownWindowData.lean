import Brocard.Arithmetic.ConsecutiveFactors
import Mathlib.Analysis.Complex.ExponentialBounds

/-! Claim C5.16. For Brown indices in a short interval, one can choose distinct
signed neighboring factors so that every dyadic block divides the chosen factor.
Every other prime-power block divides either that factor or its successor. -/

namespace Brocard.Analytic

private theorem base_product {N : ℕ} (hN : 4 ≤ N) :
    4 * (N.factorial / 4) = N.factorial :=
  Nat.mul_div_cancel' (Nat.dvd_factorial (by decide) hN)

private theorem block_sides {N i a p : ℕ} (hN : 4 ≤ N) (hi : N ≤ i)
    (ha : i.factorial = 4 * (a * (a + 1))) (hp : p.Prime) :
    p ^ (N.factorial / 4).factorization p ∣ a ∨
      p ^ (N.factorial / 4).factorization p ∣ a + 1 := by
  have hdiv : 4 * (N.factorial / 4) ∣ 4 * (a * (a + 1)) := by
    rw [base_product hN, ← ha]
    exact Nat.factorial_dvd_factorial hi
  have hblock := (Nat.ordProj_dvd (N.factorial / 4) p).trans
    (Nat.dvd_of_mul_dvd_mul_left (by decide : 0 < 4) hdiv)
  by_cases hpa : p ∣ a
  · exact Or.inl (((Nat.Coprime.of_dvd_left hpa (Brocard.consecutive_coprime a)).pow_left
      _).dvd_of_dvd_mul_right hblock)
  · exact Or.inr (((hp.coprime_iff_not_dvd.mpr hpa).pow_left _).dvd_of_dvd_mul_left hblock)

private theorem side_size {N H i a : ℕ} (hN : 4 ≤ N) (hH : H ≤ N)
    (hi : i ≤ N + H) (ha : i.factorial = 4 * (a * (a + 1))) :
    (a : ℝ) + 1 ≤ 2 * (Real.sqrt (N.factorial / 4 : ℕ) *
      Real.exp ((H : ℝ) * Real.log (2 * (N : ℝ)) / 2)) := by
  have hpos : 0 < a := by
    by_contra! hz
    have h := Nat.factorial_pos i
    simp [show a = 0 by omega] at ha
    omega
  have hfac : i.factorial ≤ N.factorial * (2 * N) ^ H := calc
    _ ≤ (N + H).factorial := Nat.factorial_le hi
    _ = _ := (Nat.factorial_mul_ascFactorial N H).symm
    _ ≤ _ := Nat.mul_le_mul_left _ ((Nat.ascFactorial_le_pow_add N H).trans
      (Nat.pow_le_pow_left (by omega) H))
  rw [ha, ← base_product hN, Nat.mul_assoc] at hfac
  have hprod : a * (a + 1) ≤ (N.factorial / 4) * (2 * N) ^ H := by omega
  let B := Real.sqrt (N.factorial / 4 : ℕ) *
    Real.exp ((H : ℝ) * Real.log (2 * (N : ℝ)) / 2)
  have hexp : Real.exp ((H : ℝ) * Real.log (2 * (N : ℝ)) / 2) ^ 2 =
      (2 * (N : ℝ)) ^ H := by
    rw [sq, ← Real.exp_add, show (H : ℝ) * Real.log (2 * N) / 2 +
      H * Real.log (2 * N) / 2 = H * Real.log (2 * N) by ring,
      Real.exp_nat_mul, Real.exp_log (by positivity)]
  have hB : B ^ 2 = (N.factorial / 4 : ℕ) * (2 * (N : ℝ)) ^ H := by
    dsimp [B]
    rw [mul_pow, Real.sq_sqrt (by positivity), hexp]
  have hap : (a : ℝ) * (a + 1) ≤ (N.factorial / 4 : ℕ) * (2 * (N : ℝ)) ^ H := by
    exact_mod_cast hprod
  have haB : (a : ℝ) ≤ B := (sq_le_sq₀ (by positivity) (by dsimp [B]; positivity)).mp
    (by rw [hB]; nlinarith)
  change (a : ℝ) + 1 ≤ 2 * B
  have haone : (1 : ℝ) ≤ a := by exact_mod_cast hpos
  linarith

/-- Distinct Brown indices give distinct signed edges in the two congruence
classes modulo each full prime block, with a common dyadic class and diameter. -/
theorem brown_window_data {N H : ℕ} (hN : 64 ≤ N) (hH : H ≤ N) (S : Finset ℕ)
    (hS : ∀ i ∈ S, N ≤ i ∧ i ≤ N + H ∧ ∃ m, Brocard.IsSolution i m) :
    ∃ x : ℕ → ℤ, Set.InjOn x (↑S : Set ℕ) ∧
      (∀ i ∈ S, (2 : ℤ) ^ (N.factorial / 4).factorization 2 ∣ x i) ∧
      (∀ i ∈ S, ∀ p : ℕ, p.Prime →
        (p : ℤ) ^ (N.factorial / 4).factorization p ∣ x i ∨
        (p : ℤ) ^ (N.factorial / 4).factorization p ∣ x i + 1) ∧
      (∀ i ∈ S, ∀ j ∈ S, |((x i - x j : ℤ) : ℝ)| ≤
        4 * Real.sqrt (N.factorial / 4 : ℕ) * Real.exp ((H : ℝ) * Real.log (2 * N) / 2)) := by
  classical
  let q (p : ℕ) : ℤ := (p : ℤ) ^ (N.factorial / 4).factorization p
  let B := Real.sqrt (N.factorial / 4 : ℕ) * Real.exp ((H : ℝ) * Real.log (2 * N) / 2)
  have hrow (i : ℕ) : ∃ z : ℤ, i ∈ S → (i.factorial : ℤ) = 4 * (z * (z + 1)) ∧
      q 2 ∣ z ∧ (∀ p : ℕ, p.Prime → q p ∣ z ∨ q p ∣ z + 1) ∧ |(z : ℝ)| ≤ 2 * B := by
    by_cases hi : i ∈ S
    · obtain ⟨hlo, hhi, m, hm⟩ := hS i hi
      obtain ⟨a, ha, _⟩ := (Brocard.solution_iff_consecutive (by omega)).mp hm
      have heq : (i.factorial : ℤ) = 4 * ((a : ℤ) * (a + 1)) := by exact_mod_cast ha
      have hs := side_size (by omega : 4 ≤ N) hH hhi ha
      have hp (p : ℕ) (hpp : p.Prime) : q p ∣ (a : ℤ) ∨ q p ∣ (a : ℤ) + 1 := by
        dsimp [q]
        exact_mod_cast block_sides (by omega : 4 ≤ N) hlo ha hpp
      by_cases h2 : q 2 ∣ (a : ℤ)
      · refine ⟨a, fun _ => ⟨heq, h2, hp, ?_⟩⟩
        change |(a : ℝ)| ≤ 2 * B
        rw [abs_of_nonneg (by positivity)]
        change (a : ℝ) + 1 ≤ 2 * B at hs
        linarith
      · refine ⟨-((a : ℤ) + 1), fun _ => ⟨?_, (dvd_neg.mpr ((hp 2 Nat.prime_two).resolve_left h2)),
          ?_, ?_⟩⟩
        · rw [heq]; ring
        · intro p hpp
          rcases hp p hpp with h | h
          · right
            simpa using (dvd_neg.mpr h)
          · exact Or.inl (dvd_neg.mpr h)
        · push_cast
          rw [abs_neg, abs_of_nonneg (by positivity)]
          exact hs
    · exact ⟨0, fun h => (hi h).elim⟩
  choose x hx using hrow
  refine ⟨x, ?_, fun i hi => (hx i hi).2.1, fun i hi => (hx i hi).2.2.1, ?_⟩
  · intro i hi j hj heq
    have hfac : i.factorial = j.factorial := by
      exact_mod_cast ((hx i hi).1.trans (heq ▸ (hx j hj).1.symm) :
        (i.factorial : ℤ) = (j.factorial : ℤ))
    have hiN := (hS i hi).1
    have hjN := (hS j hj).1
    rcases lt_trichotomy i j with h | h | h
    · exact ((Nat.factorial_lt (by omega)).mpr h).ne hfac |>.elim
    · exact h
    · exact ((Nat.factorial_lt (by omega)).mpr h).ne hfac.symm |>.elim
  · intro i hi j hj
    rw [Int.cast_sub]
    have hb := (abs_sub (x i : ℝ) (x j : ℝ)).trans
      (add_le_add (hx i hi).2.2.2 (hx j hj).2.2.2)
    dsimp [B] at hb
    linarith

/-- The dyadic block in the base factorial divided by four has logarithm
at least a quarter of the base index. -/
theorem brown_window_dyadic_weight {N : ℕ} (hN : 64 ≤ N) :
    (N : ℝ) / 4 ≤ Real.log ((2 : ℝ) ^ (N.factorial / 4).factorization 2) := by
  let T := N.factorial / 4
  have hbase : 4 * T = N.factorial := base_product (by omega)
  have hT : T ≠ 0 := by
    intro hzero
    rw [hzero, mul_zero] at hbase
    exact Nat.factorial_ne_zero _ hbase.symm
  have heq : N.factorial.factorization 2 = 2 + T.factorization 2 := by
    rw [← hbase, Nat.factorization_mul (by decide) hT, Finsupp.add_apply]
    have h4 : (4 : ℕ).factorization 2 = 2 := by
      rw [show (4 : ℕ) = 2 ^ 2 by decide, Nat.factorization_pow]
      simp [Nat.Prime.factorization_self Nat.prime_two]
    rw [h4]
  have hmono := (Nat.factorization_le_iff_dvd (Nat.factorial_ne_zero _)
    (Nat.factorial_ne_zero N)).mpr (Nat.factorial_dvd_factorial (show 2 * (N / 2) ≤ N by omega))
  have hh := hmono 2
  rw [Nat.factorization_factorial_mul Nat.prime_two, heq] at hh
  have hval : N ≤ 2 * T.factorization 2 + 5 := by omega
  have hvalR : (N : ℝ) ≤ 2 * (T.factorization 2 : ℝ) + 5 := by exact_mod_cast hval
  have hNR : (64 : ℝ) ≤ N := by exact_mod_cast hN
  rw [Real.log_pow]
  change (N : ℝ) / 4 ≤ (T.factorization 2 : ℝ) * Real.log 2
  nlinarith [mul_nonneg (show (0 : ℝ) ≤ T.factorization 2 by positivity)
    (show (0 : ℝ) ≤ Real.log 2 - 0.69 by linarith [Real.log_two_gt_d9])]

end Brocard.Analytic
