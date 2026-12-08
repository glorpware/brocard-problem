import Brocard.Geometry.ExplicitAbcBound
import Mathlib.Analysis.Complex.ExponentialBounds

/-! Claim E1.22.
Conditional dyadic cutoff for Brocard indices at the slope-two rational abc
constant. Only the restriction to positive consecutive triples is needed.
-/
namespace Brocard

open UniqueFactorizationMonoid

/-- The natural-number slope-two inequality on (a, 1, a+1). -/
def UnitAbcAtTwo (K : ℕ) : Prop :=
  ∀ a : ℕ, 0 < a → a + 1 ≤ K * radical (a * (a + 1)) ^ 2

/-- The archive's rational real-height inequality at j = 0. -/
def RationalSlopeTwo (K : ℕ) : Prop :=
  ∀ a b c : ℕ, 0 < a → 0 < b → a.Coprime b → a + b = c →
    (c : ℝ) ≤ (K : ℝ) *
      ((∏ p ∈ (a * b * c).primeFactors, p : ℕ) : ℝ) ^ (1 + (1 : ℝ))

theorem unitAbcAtTwo_of_rationalSlopeTwo {K : ℕ}
    (h : RationalSlopeTwo K) : UnitAbcAtTwo K := by
  intro a ha
  have hraw := h a 1 (a + 1) ha (by decide) (Nat.coprime_one_right a) rfl
  simp only [mul_one] at hraw
  have hr : radical (a * (a + 1)) = ∏ p ∈ (a * (a + 1)).primeFactors, p := by
    unfold radical
    rw [primeFactors_eq_natPrimeFactors]
    rfl
  rw [← hr] at hraw
  norm_num at hraw
  exact_mod_cast hraw

private theorem factorial_lt_of_unit_two {n m M : ℕ}
    (hK : UnitAbcAtTwo (2 ^ M)) (hn : 2 ≤ n) (hs : IsSolution n m) :
    n.factorial < 2 ^ (2 * M + 8 * n + 2) := by
  obtain ⟨a, hfac, _⟩ := (solution_iff_consecutive hn).mp hs
  have ha : 0 < a := by
    by_contra! hz
    have hz' : a = 0 := by omega
    simpa [hz'] using (hfac.symm.trans_ne (Nat.factorial_ne_zero n))
  have hdiv : a * (a + 1) ∣ n.factorial := ⟨4, by rw [hfac, mul_comm]⟩
  have hr : radical (a * (a + 1)) ≤ 4 ^ n := by
    calc
      radical (a * (a + 1)) ≤ radical n.factorial :=
        Nat.le_of_dvd (Nat.radical_pos _) (radical_dvd_radical hdiv (Nat.factorial_ne_zero n))
      _ = primorial n := radical_factorial_eq_primorial n
      _ ≤ 4 ^ n := primorial_le_4_pow n
  have hupper : a + 1 ≤ 2 ^ M * (4 ^ n) ^ 2 := by
    exact (hK a ha).trans (Nat.mul_le_mul_left _ (Nat.pow_le_pow_left hr 2))
  calc
    n.factorial = 4 * (a * (a + 1)) := hfac
    _ < 4 * (a + 1) ^ 2 := by nlinarith
    _ ≤ 4 * (2 ^ M * (4 ^ n) ^ 2) ^ 2 :=
      Nat.mul_le_mul_left 4 (Nat.pow_le_pow_left hupper 2)
    _ = 2 ^ (2 * M + 8 * n + 2) := by
      rw [show (4 : ℕ) = 2^2 by decide, mul_pow]
      simp only [← pow_mul, ← pow_add]
      congr 1
      ring

/-- A parameterized cutoff: using the last n−2^L factors suffices. -/
theorem solution_lt_four_dyadic {n m M L : ℕ}
    (hK : UnitAbcAtTwo (2 ^ M)) (hL : 216 ≤ L)
    (hM : M ≤ (L + 90) * 2 ^ L) (hs : IsSolution n m) :
    n < 4 * 2 ^ L := by
  by_contra! hn
  let v : ℕ := 2 ^ L
  have hv : 0 < v := by dsimp [v]; positivity
  change 4 * v ≤ n at hn
  obtain ⟨k, hk⟩ := Nat.exists_eq_add_of_le hn
  have hn2 : 2 ≤ n := by omega
  have hnv : v ≤ n := by omega
  have hdiff : n - v = 3 * v + k := by omega
  have hupper := factorial_lt_of_unit_two hK hn2 hs
  have hlower : 2 ^ (L * (n - v)) ≤ n.factorial := by
    rw [pow_mul]
    exact (Nat.le_mul_of_pos_left _ (Nat.factorial_pos v)).trans
      (Nat.factorial_mul_pow_sub_le_factorial hnv)
  have hmargin : 2 * M + 8 * n + 2 ≤ L * (n - v) := by
    change M ≤ (L + 90) * v at hM
    rw [hdiff, hk]
    have hLv := Nat.mul_le_mul_right v hL
    have hLk := Nat.mul_le_mul_right k hL
    nlinarith
  exact (Nat.not_lt_of_ge (Nat.le_trans (Nat.pow_le_pow_right (by decide) hmargin) hlower)) hupper

/-- At the announced initial error, T is 2^90, M is 2^T, and K is 2^M. -/
theorem solution_lt_announced_dyadic {n m : ℕ}
    (hK : UnitAbcAtTwo (2 ^ (2 ^ (2 ^ 90)))) (hs : IsSolution n m) :
    n < 2 ^ ((2 ^ 90 : ℕ) - 88) := by
  let T : ℕ := 2 ^ 90
  have hT : 306 ≤ T := by decide
  have hsum : T - 90 + 90 = T := by omega
  have hM : 2 ^ T ≤ (T - 90 + 90) * 2 ^ (T - 90) := by
    rw [hsum]
    calc
      2 ^ T = 2 ^ (T - 90 + 90) := congrArg (2 ^ ·) hsum.symm
      _ = 2 ^ (T - 90) * 2 ^ 90 := pow_add _ _ _
      _ = T * 2 ^ (T - 90) := Nat.mul_comm _ _
      _ ≤ _ := Nat.le_refl _
  have hb := solution_lt_four_dyadic (M := 2 ^ T) (L := T - 90) hK (by omega) hM hs
  change n < 2 ^ (T - 88)
  have hh : T - 88 = 2 + (T - 90) := by omega
  rwa [hh, pow_add]

/-- The j=0 rational hypothesis alone gives the announced dyadic cutoff. -/
theorem solution_lt_of_announced_rational_abc {n m : ℕ}
    (h : RationalSlopeTwo (2 ^ (2 ^ (2 ^ 90)))) (hs : IsSolution n m) :
    n < 2 ^ ((2 ^ 90 : ℕ) - 88) :=
  solution_lt_announced_dyadic (unitAbcAtTwo_of_rationalSlopeTwo h) hs

/-- One term of the exponential series lower-bounds the factorial. -/
private theorem pow_self_le_four_pow_mul_factorial (n : ℕ) :
    n ^ n ≤ 4 ^ n * n.factorial := by
  have hexp : Real.exp (n : ℝ) = (Real.exp 1) ^ n := by
    rw [← Real.exp_nat_mul, mul_one]
  have hfour : Real.exp 1 ≤ 4 := le_trans Real.exp_one_lt_d9.le (by norm_num)
  have h := (Real.pow_div_factorial_le_exp (n : ℝ) (Nat.cast_nonneg n) n).trans
    (hexp.le.trans (pow_le_pow_left₀ (Real.exp_pos _).le hfour n))
  have hnat := (div_le_iff₀ (by exact_mod_cast Nat.factorial_pos n)).mp h
  exact_mod_cast hnat

/-- Sharper bound after clearing the positive denominator T−99. -/
theorem solution_mul_lt_of_announced_rational_abc {n m : ℕ}
    (h : RationalSlopeTwo (2 ^ (2 ^ (2 ^ 90)))) (hs : IsSolution n m) :
    let T : ℕ := 2 ^ 90
    (T - 99) * n < 2 * 2 ^ T + 2 := by
  let T : ℕ := 2 ^ 90
  change (T - 99) * n < 2 * 2 ^ T + 2
  have hT : 101 ≤ T := by decide
  by_cases hlarge : 2 ^ (T - 89) ≤ n
  · have hn2 : 2 ≤ n := by
      exact (Nat.le_trans (Nat.pow_le_pow_right (by decide : 0 < (2 : ℕ)) (show 1 ≤ T - 89 by omega)) hlarge)
    have hu := factorial_lt_of_unit_two (M := 2 ^ T) (unitAbcAtTwo_of_rationalSlopeTwo h) hn2 hs
    have hexp : 2 ^ ((T - 89) * n) < 2 ^ (2 * 2 ^ T + 10 * n + 2) := by
      calc
        2 ^ ((T - 89) * n) = (2 ^ (T - 89)) ^ n := pow_mul _ _ _
        _ ≤ n ^ n := Nat.pow_le_pow_left hlarge _
        _ ≤ 4 ^ n * n.factorial := pow_self_le_four_pow_mul_factorial n
        _ < 4 ^ n * 2 ^ (2 * 2 ^ T + 8 * n + 2) := Nat.mul_lt_mul_of_pos_left hu (by positivity)
        _ = 2 ^ (2 * 2 ^ T + 10 * n + 2) := by
          rw [show (4 : ℕ) = 2 ^ 2 by decide, ← pow_mul, ← pow_add]
          exact congrArg (fun t : ℕ => (2 : ℕ) ^ t) (by omega)
    have he : (T - 89) * n < 2 * 2 ^ T + 10 * n + 2 :=
      (pow_lt_pow_iff_right₀ (by decide : 1 < (2 : ℕ))).mp hexp
    rw [show T - 89 = T - 99 + 10 by omega, add_mul] at he
    omega
  · have hsml : T * 2 ^ (T - 89) = 2 * 2 ^ T := by
      change 2 ^ 90 * 2 ^ (T - 89) = 2 * 2 ^ T
      rw [← pow_add, show 90 + (T - 89) = T + 1 by omega, pow_succ, Nat.mul_comm]
    have hnle : n ≤ 2 ^ (T - 89) := (Nat.lt_of_not_ge hlarge).le
    exact (Nat.mul_le_mul (Nat.sub_le _ _) hnle).trans_lt (by omega)

end Brocard
