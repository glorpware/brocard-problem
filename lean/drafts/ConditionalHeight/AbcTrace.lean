-- --- Imports --- --

import drafts.ConditionalHeight.Capped
import Brocard.Geometry.AbcFiniteness

/-!
Claim E8.18. Under ordinary integer abc, at most finitely many traces
can violate H, uniformly over every exponent assignment.

The numerical inequality (17) is in terms of an
unspecified witness for abc at exponent 3/2. The cyclic route imports
neither this file nor any abc hypothesis.
-/

set_option autoImplicit false

noncomputable section
namespace Brocard.Draft.ConditionalHeight.Traces

open UniqueFactorizationMonoid Real

variable {k N : ℕ} {K : ℝ}

-- --- The primitive triple --- --

----------------------------------------------------------------
/-- The particular positive witness to ordinary abc needed for a numerical comparison. -/
def HalfBound (K : ℝ) : Prop :=
  0 < K ∧ ∀ a b c : ℕ, 0 < a → 0 < b → 0 < c →
    ({a, b, c} : Set ℕ).Pairwise Nat.Coprime → a + b = c →
    (c : ℝ) < K * ((radical (a * b * c) : ℕ) : ℝ) ^ (1 + 1 / 2 : ℝ)

----------------------------------------------------------------
/-- A positive witness exists under abc. This step places no numerical upper bound on it. -/
theorem half_of_abc (habc : Brocard.AbcBound) : ∃ K : ℝ, HalfBound K := by
  obtain ⟨C, hC⟩ := habc (1 / 2) (by norm_num)
  refine ⟨max 1 C, lt_of_lt_of_le zero_lt_one (le_max_left _ _), ?_⟩
  intro a b c ha hb hc hp hsum
  exact (hC a b c ha hb hc hp hsum).trans_le
    (mul_le_mul_of_nonneg_right (le_max_right _ _) (Real.rpow_nonneg (by positivity) _))

----------------------------------------------------------------
/-- Every prime divisor contributes at least one copy to the capped product. -/
private theorem radical_dvd_capped (n : ℕ) : radical n ∣ capped n := by
  rw [Nat.radical_eq_prod_primeFactors, capped]
  refine Finset.prod_dvd_prod_of_dvd _ _ ?_
  intro p hp
  have hv : n.factorization p ≠ 0 := Finsupp.mem_support_iff.mp hp
  exact dvd_pow_self p (by omega : min 2 (n.factorization p) ≠ 0)

----------------------------------------------------------------
/-- The primitive triple divides four times the discriminant. -/
private theorem radical_triple (hk : 2 < k) {a b c : ℕ} (hd : a * b * c ∣ 4 * disc k) :
    radical (a * b * c) ≤ 2 * charge k := by
  have hd₀ := disc_pos hk
  have hf : radical (4 : ℕ) = 2 := by
    rw [show (4 : ℕ) = 2 ^ 2 by decide, radical_pow _ (by decide),
      radical_of_prime (Nat.prime_iff.mp Nat.prime_two)]
    simp
  have h₁ : radical (disc k) ∣ charge k :=
    radical_mul_dvd.trans (Nat.mul_dvd_mul (radical_dvd_capped _) (radical_dvd_capped _))
  have h₂ := (radical_dvd_radical hd (by positivity)).trans radical_mul_dvd
  rw [hf] at h₂
  exact Nat.le_of_dvd (Nat.mul_pos (by decide) (charge_pos _))
    (h₂.trans (Nat.mul_dvd_mul_left _ h₁))

----------------------------------------------------------------
/-- Divide both terms of (k-2) + 4 by their gcd and keep track of the lost factor. -/
private theorem triple (hk : 2 < k) :
    ∃ a b : ℕ, 0 < a ∧ 0 < b ∧ ({a, b, a + b} : Set ℕ).Pairwise Nat.Coprime ∧
      k < 4 * (a + b) ∧ a * b * (a + b) ∣ 4 * disc k := by
  obtain ⟨a, b, hab, ha, hb⟩ := Nat.exists_coprime (k - 2) 4
  let g := Nat.gcd (k - 2) 4
  have hg : g ≤ 4 := Nat.le_of_dvd (by decide) (Nat.gcd_dvd_right _ _)
  have ha' : 0 < a := by
    by_contra! h
    rw [show a = 0 by omega, zero_mul] at ha
    omega
  have hb' : 0 < b := by
    by_contra! h
    rw [show b = 0 by omega, zero_mul] at hb
    omega
  have hc : k + 2 = (a + b) * g := by
    rw [add_mul, show a * g = k - 2 from ha.symm, show b * g = 4 from hb.symm]
    omega
  have hac := Nat.coprime_self_add_right.mpr hab
  have hbc := Nat.coprime_add_self_right.mpr hab.symm
  refine ⟨a, b, ha', hb', ?_, ?_, ?_⟩
  · intro x hx y hy hxy
    simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at hx hy
    rcases hx with rfl | rfl | rfl <;> rcases hy with rfl | rfl | rfl <;>
      first | exact (hxy rfl).elim | assumption | exact hab.symm | exact hac.symm | exact hbc.symm
  · have h := Nat.mul_le_mul_left (a + b) hg
    rw [← hc, mul_comm (a + b)] at h
    omega
  · refine ⟨g ^ 3, ?_⟩
    rw [disc, hc, ha]
    calc
      4 * (a * g * ((a + b) * g)) = (b * g) * (a * g * ((a + b) * g)) := by
        rw [show b * g = 4 from hb.symm]
      _ = a * b * (a + b) * g ^ 3 := by ring

-- --- The uniform bound --- --

----------------------------------------------------------------
/-- Apply abc once to the reduced triple and take logarithms. -/
private theorem trace_log (hK : HalfBound K) (hk : 2 < k) :
    2 * log k < 7 * log 2 + 2 * log K + 3 * log (charge k) := by
  obtain ⟨a, b, ha, hb, hp, hlt, hd⟩ := triple hk
  have hk₀ : 0 < k := by omega
  have hK₀ := hK.1
  have hf := charge_pos k
  have hu := hK.2 a b (a + b) ha hb (by omega) hp rfl
  have hrad : ((radical (a * b * (a + b)) : ℕ) : ℝ) ≤ 2 * (charge k : ℝ) :=
    by exact_mod_cast radical_triple hk hd
  have hbound : (k : ℝ) < 4 * (K * (2 * (charge k : ℝ)) ^ (1 + 1 / 2 : ℝ)) := by
    have hlt' : (k : ℝ) < 4 * ((a + b : ℕ) : ℝ) := by exact_mod_cast hlt
    refine hlt'.trans_le (mul_le_mul_of_nonneg_left (hu.le.trans ?_) (by norm_num))
    exact mul_le_mul_of_nonneg_left (rpow_le_rpow (by positivity) hrad (by norm_num)) hK₀.le
  have hl := log_lt_log (by positivity) hbound
  rw [log_mul (by norm_num) (by positivity), log_mul hK₀.ne' (by positivity),
    log_rpow (by positivity), log_mul (by norm_num) (by positivity),
    show (4 : ℝ) = 2 ^ 2 by norm_num, log_pow, Nat.cast_ofNat] at hl
  linarith

-- --- Combining the two large-power bounds --- --

-- Fix: elaborating the casts and comparisons of 2^129 and 2^338 exceeds the default depth.
set_option maxRecDepth 4096

----------------------------------------------------------------
/-- Any failing trace satisfies (17), quantified over the supplied abc constant K. -/
theorem abc_failure (hK : HalfBound K) (hk : 2 < k) (hn : 0 < N)
    (h₃ : 5 ≤ N.factorization 3) (ht : Tests k N) (hf : ¬Bound k N) :
    (2 : ℝ) ^ 338 * 3 ^ 63 * (k : ℝ) ^ 2 < K ^ 14 := by
  have hk₀ : 0 < k := by omega
  have hK₀ := hK.1
  have hc := charge_pos k
  have he : (2 : ℝ) ^ 129 * 3 ^ 21 * (charge k : ℝ) ^ 7 < (k : ℝ) ^ 4 :=
    by exact_mod_cast failure_charge hk hn h₃ ht hf
  have hl := log_lt_log (by positivity) he
  apply (log_lt_log_iff (by positivity) (by positivity)).mp
  rw [log_mul (by positivity) (by positivity), log_mul (by positivity) (by positivity),
    log_pow, log_pow, log_pow, log_pow] at hl ⊢
  push_cast at hl ⊢
  linarith only [hl, trace_log hK hk]

----------------------------------------------------------------
/-- A trace can fail if at least one assignment fulfilling the local tests violates H. -/
def Fails (k : ℕ) : Prop :=
  2 ^ 36 ≤ k ∧ ∃ N : ℕ, 0 < N ∧ 5 ≤ N.factorization 3 ∧ Tests k N ∧ ¬Bound k N

----------------------------------------------------------------
/-- A single constant in ordinary abc suffices for all but finitely many traces. -/
theorem finite_failing_traces (habc : Brocard.AbcBound) : {k : ℕ | Fails k}.Finite := by
  obtain ⟨K, hK⟩ := half_of_abc habc
  obtain ⟨B, hB⟩ := exists_nat_ge (K ^ 14)
  refine (Set.finite_lt_nat B).subset ?_
  rintro k ⟨hk, N, hn, h₃, ht, hf⟩
  have h := abc_failure hK (by omega : 2 < k) hn h₃ ht hf
  have hk₁ : (1 : ℝ) ≤ k := by exact_mod_cast (by omega : 1 ≤ k)
  have hk₂ : (k : ℝ) ≤ (k : ℝ) ^ 2 := by nlinarith
  have hc : (1 : ℝ) ≤ 2 ^ 338 * 3 ^ 63 :=
    one_le_mul_of_one_le_of_one_le (one_le_pow₀ (by norm_num)) (one_le_pow₀ (by norm_num))
  have hl := hk₂.trans (le_mul_of_one_le_left (sq_nonneg _) hc)
  have : (k : ℝ) < B := (hl.trans_lt h).trans_le hB
  exact_mod_cast this

----------------------------------------------------------------
/-- A small explicit constant would suffice using the analytic range alone. -/
theorem height_of_small_constant (hK : HalfBound K) (hu : K ≤ 2 ^ 38) : Height := by
  intro k N hk hn h₃ ht
  by_cases hl : k ≤ 2 ^ 53
  · exact height_through_53 hk hl hn h₃ ht
  change Bound k N
  by_contra hf
  have h := abc_failure hK (by omega : 2 < k) hn h₃ ht hf
  have hk' : (2 : ℝ) ^ 53 ≤ k := by exact_mod_cast (by omega : 2 ^ 53 ≤ k)
  have hu' := pow_le_pow_left₀ hK.1.le hu 14
  have hl' := mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (by norm_num) hk' 2)
    (by positivity : (0 : ℝ) ≤ 2 ^ 338 * 3 ^ 63)
  have := (hl'.trans_lt h).trans_le hu'
  -- Fix: norm_num leaves 2^338 unevaluated. Each half fits its exponent limit.
  rw [show (338 : ℕ) = 169 + 169 by decide, pow_add] at this
  norm_num at this

end Brocard.Draft.ConditionalHeight.Traces
