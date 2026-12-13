import Brocard.Arithmetic.FactorialDigitBracket

/-!
Claim C5.25. Discarding the prime 2 and grouping at 3 in the
quadratic model X(X-2) gives a strictly negative leading contribution.
For the repeated factor X^r, compute the exact guaranteed depth.
-/

namespace Brocard.PolynomialCount

open Polynomial Filter
open scoped Topology

variable {n p r E : ℕ}

/-- Retain the entire mass of a fixed prime with a logarithmic error. -/
theorem prime_mass (hp : p.Prime) (hn : 0 < n) :
    let M := (n.factorial.factorization p : ℝ) * Real.log p
    let L := n * (Real.log p / (p - 1 : ℝ))
    M ≤ L ∧ L ≤ M + Real.log n + Real.log p := by
  have hp' : (1 : ℝ) < p := by exact_mod_cast hp.one_lt
  have hl := Real.log_pos hp'
  have hd : (0 : ℝ) < p - 1 := by linarith
  obtain ⟨hu,hb⟩ := Brocard.Distribution.factorial_digit_bracket hp
    (Nat.lt_pow_succ_log_self hp.one_lt n)
  have hu' : (p - 1 : ℝ) * n.factorial.factorization p ≤ n := by
    have ht : ((p - 1 : ℕ) : ℝ) * n.factorial.factorization p ≤ n := by exact_mod_cast hu
    rwa [Nat.cast_sub hp.one_le, Nat.cast_one] at ht
  have hb' : (n : ℝ) ≤ (p - 1 : ℝ) * (n.factorial.factorization p + (Nat.log p n : ℝ) + 1) := by
    rw [add_assoc]
    have ht : (n : ℝ) ≤ ((p - 1 : ℕ) : ℝ) *
        (n.factorial.factorization p + ((Nat.log p n : ℝ)+1)) := by exact_mod_cast hb
    rwa [Nat.cast_sub hp.one_le, Nat.cast_one] at ht
  have hn' : (p : ℝ) ^ (Nat.log p n) ≤ n := by exact_mod_cast Nat.pow_log_le_self p hn.ne'
  have hlog := Real.log_le_log (by positivity) hn'
  rw [Real.log_pow] at hlog
  dsimp only
  rw [← mul_div_assoc]
  constructor
  · apply (le_div_iff₀ hd).mpr
    linarith only [mul_le_mul_of_nonneg_right hu' hl.le]
  · apply (div_le_iff₀ hd).mpr
    linarith only [mul_le_mul_of_nonneg_right hb' hl.le, mul_le_mul_of_nonneg_left hlog hd.le]

noncomputable def normalizedMass (p n : ℕ) :=
  (n.factorial.factorization p : ℝ) * Real.log p / n

theorem prime_mass_limit (hp : p.Prime) :
    Tendsto (normalizedMass p) atTop (𝓝 (Real.log p / (p - 1 : ℝ))) := by
  have h₁ : Tendsto (fun n : ℕ => Real.log n / n) atTop (𝓝 0) :=
    Real.isLittleO_log_id_atTop.tendsto_div_nhds_zero.comp tendsto_natCast_atTop_atTop
  have h₂ : Tendsto (fun n : ℕ => Real.log p / n) atTop (𝓝 0) :=
    tendsto_const_nhds.div_atTop tendsto_natCast_atTop_atTop
  let L := Real.log p / (p-1 : ℝ)
  have h₃ : Tendsto (fun n : ℕ => L - (Real.log n / n + Real.log p / n)) atTop (𝓝 L) := by
    simpa using (tendsto_const_nhds (x := L)).sub (h₁.add h₂)
  apply tendsto_of_tendsto_of_tendsto_of_le_of_le' h₃ (tendsto_const_nhds (x := L))
  · filter_upwards [eventually_gt_atTop (0 : ℕ)] with n hn
    have hn' : (0 : ℝ) < n := by positivity
    unfold L normalizedMass
    rw [← add_div, sub_le_iff_le_add, ← add_div, le_div_iff₀ hn']
    linarith only [(prime_mass hp hn).2]
  · filter_upwards [eventually_gt_atTop (0 : ℕ)] with n hn
    apply (div_le_iff₀ (by positivity : (0 : ℝ) < n)).mpr
    unfold L
    linarith only [(prime_mass hp hn).1]

/-- Sharp loss at a repeated linear factor, including zero. -/
theorem repeated_depth (hp : p.Prime) (hr : 0 < r) (x : ℤ) :
    (p : ℤ)^E ∣ x^r ↔ (p : ℤ)^(E ⌈/⌉ r) ∣ x := by
  by_cases hx : x = 0
  · simp [hx,zero_pow hr.ne']
  have hxn := (Int.natAbs_pos.mpr hx).ne'
  rw [← Int.natAbs_dvd_natAbs, ← Int.natAbs_dvd_natAbs (a := (p : ℤ)^(E ⌈/⌉ r)),
    Int.natAbs_pow, Int.natAbs_pow, Int.natAbs_pow, Int.natAbs_natCast,
    hp.pow_dvd_iff_le_factorization (pow_ne_zero _ hxn),
    hp.pow_dvd_iff_le_factorization hxn, Nat.factorization_pow, Finsupp.smul_apply,
    smul_eq_mul, ceilDiv_le_iff_le_mul hr]

/-- At 3 the two factors are distinct. Every congruence already
belongs to a full-depth class. -/
theorem full_depth_three {x : ℤ} (h : (3 : ℤ)^E ∣ x*(x-2)) :
    (3 : ℤ)^E ∣ x ∨ (3 : ℤ)^E ∣ x-2 := by
  have hp : Prime (3 : ℤ) := by exact_mod_cast Nat.prime_iff_prime_int.mp Nat.prime_three
  by_cases hx : (3 : ℤ) ∣ x
  · left
    apply hp.pow_dvd_of_dvd_mul_left E (show ¬(3 : ℤ) ∣ x-2 by omega)
    rwa [mul_comm]
  exact Or.inr (hp.pow_dvd_of_dvd_mul_left E hx h)

/-- For degree two the baseline share is one half. Grouping at a
simple root gains the other half, and deleting a prime loses its
baseline half. This version divides the difference by n. -/
noncomputable def groupingBalance (n : ℕ) :=
  (normalizedMass 3 n - normalizedMass 2 n) / 2

theorem grouping_loss :
    (∀ (x : ℤ) (E : ℕ), (3 : ℤ)^E ∣ x*(x-2) → (3 : ℤ)^E ∣ x ∨ (3 : ℤ)^E ∣ x-2) ∧
    ((2 : ℤ) ∣ 2 ∧ ¬ (3 : ℤ) ∣ 2) ∧
    (∀ (p E r : ℕ) (x : ℤ), p.Prime → 0 < r →
      ((p : ℤ)^E ∣ x^r ↔ (p : ℤ)^(E ⌈/⌉ r) ∣ x)) ∧
    Tendsto groupingBalance atTop (𝓝 (Real.log 3 / 4 - Real.log 2 / 2)) ∧
    Real.log 3 / 4 - Real.log 2 / 2 < 0 ∧
    (∀ᶠ n in atTop, groupingBalance n < 0) := by
  have ht : Tendsto groupingBalance atTop (𝓝 (Real.log 3 / 4 - Real.log 2 / 2)) := by
    have h := ((prime_mass_limit Nat.prime_three).sub (prime_mass_limit Nat.prime_two)).div_const 2
    convert h using 2
    push_cast
    ring
  have hl : Real.log 3 / 4 - Real.log 2 / 2 < 0 := by
    have he := Real.log_lt_log (by norm_num : (0 : ℝ) < 3)
      (by norm_num : (3 : ℝ) < 2 ^ 2)
    rw [Real.log_pow] at he
    norm_num at he
    linarith
  exact ⟨fun _ _ => full_depth_three,by decide,fun _ _ _ x hp hr => repeated_depth hp hr x,
    ht,hl,ht.eventually (gt_mem_nhds hl)⟩

end Brocard.PolynomialCount
