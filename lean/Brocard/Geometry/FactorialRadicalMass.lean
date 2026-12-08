import Brocard.Geometry.AbcFiniteness
import Mathlib.Order.Filter.AtTopBot.Floor
import Mathlib.Analysis.SpecificLimits.Basic

/-! Claim E1.24. Under ordinary integer abc, the prime factors of multiplicity one
carry asymptotically all the logarithmic size of a factorial plus one. -/

namespace Brocard
open Filter UniqueFactorizationMonoid
open scoped Topology

private theorem log_factorial_add_one_pos (n : ℕ) : 0 < Real.log ((n.factorial+1 : ℕ) : ℝ) := by
  apply Real.log_pos
  exact_mod_cast (show 1 < n.factorial + 1 by have := Nat.factorial_pos n; omega)

private theorem affine_le_log_factorial_succ (A B : ℝ) {δ : ℝ} (hδ : 0 < δ) :
    ∀ᶠ n : ℕ in atTop, A + B * n ≤ δ * Real.log ((n.factorial+1 : ℕ) : ℝ) := by
  filter_upwards [FloorSemiring.eventually_mul_pow_lt_factorial_sub
    (Real.exp (A / δ)) (Real.exp (B / δ)) 0] with n hn
  simp only [Nat.sub_zero] at hn
  have hL : (0:ℝ) < (n.factorial+1 : ℕ) := by positivity
  have hx : (A + B * n) / δ ≤ Real.log ((n.factorial+1 : ℕ) : ℝ) := by
    apply (Real.le_log_iff_exp_le hL).mpr
    rw [show (A+B*n)/δ = A/δ + (n:ℝ)*(B/δ) by ring, Real.exp_add, Real.exp_nat_mul]
    push_cast
    linarith
  linarith [(div_le_iff₀ hδ).mp hx]

private theorem log_abc_factorial_succ (habc : AbcBound) {ε : ℝ} (hε : 0 < ε) :
    ∃ A : ℝ, ∀ n : ℕ, Real.log ((n.factorial+1 : ℕ) : ℝ) ≤
      A + (1+ε)*((n:ℝ)*Real.log 4 + Real.log ((radical (n.factorial+1) : ℕ) : ℝ)) := by
  obtain ⟨K, hK⟩ := habc ε hε
  let C := max 1 K
  have hC : 0 < C := lt_of_lt_of_le zero_lt_one (le_max_left _ _)
  refine ⟨Real.log C, fun n => ?_⟩
  let F := n.factorial
  let L := F+1
  have hL : (0 : ℝ) < L := by exact_mod_cast (show 0<L by dsimp [L]; omega)
  have hR : (0 : ℝ) < (radical L : ℕ) := by exact_mod_cast Nat.radical_pos L
  have hn : F.Coprime L := by simp [L]
  have hp : ({F, 1, L} : Set ℕ).Pairwise Nat.Coprime := by
    intro x hx y hy hxy
    simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at hx hy
    rcases hx with rfl | rfl | rfl <;> rcases hy with rfl | rfl | rfl <;>
      first | exact (hxy rfl).elim | exact hn | exact hn.symm | simp
  have raw := (hK F 1 L (Nat.factorial_pos n) (by decide) (by dsimp [L]; omega) hp rfl).le
  rw [Nat.mul_one] at raw
  have hr : radical (F*L) ≤ 4^n * radical L := by
    calc
      _ ≤ radical F * radical L := Nat.le_of_dvd (Nat.mul_pos (Nat.radical_pos _) (Nat.radical_pos _)) radical_mul_dvd
      _ ≤ _ := by dsimp [F]; rw [radical_factorial_eq_primorial]; gcongr; exact primorial_le_4_pow n
  have hr' : ((radical (F*L) : ℕ) : ℝ) ≤ (4:ℝ)^n * (radical L : ℕ) := by exact_mod_cast hr
  have hu : (L : ℝ) ≤ C * ((4:ℝ)^n * (radical L : ℕ))^(1+ε) := by
    calc
      _ ≤ K * _ := raw
      _ ≤ C * (((radical (F*L) : ℕ) : ℝ) ^ (1+ε)) :=
        mul_le_mul_of_nonneg_right (le_max_right _ _) (by positivity)
      _ ≤ _ := mul_le_mul_of_nonneg_left (Real.rpow_le_rpow (by positivity) hr' (by linarith)) hC.le
  have hlog := Real.log_le_log hL hu
  rw [Real.log_mul hC.ne' (Real.rpow_pos_of_pos (by positivity) _).ne',
    Real.log_rpow (by positivity), Real.log_mul (by positivity) hR.ne', Real.log_pow] at hlog
  exact hlog

/-- The radical occupies asymptotically the full logarithmic height. -/
theorem tendsto_log_radical_factorial_add_one_of_abc (habc : AbcBound) :
    Tendsto (fun n : ℕ => Real.log ((radical (n.factorial+1) : ℕ) : ℝ) /
      Real.log ((n.factorial+1 : ℕ) : ℝ)) atTop (𝓝 1) := by
  apply tendsto_order.mpr
  constructor
  · intro b hb
    let ε := (1-b)/4
    have he : 0<ε := by dsimp [ε]; linarith
    obtain ⟨A, hA⟩ := log_abc_factorial_succ habc he
    filter_upwards [affine_le_log_factorial_succ A ((1+ε)*Real.log 4) he] with n hn
    let H := Real.log ((n.factorial+1 : ℕ) : ℝ)
    let R := Real.log ((radical (n.factorial+1) : ℕ) : ℝ)
    have hpos : 0<H := log_factorial_add_one_pos n
    change b < R/H
    apply (lt_div_iff₀ hpos).mpr
    have hmain : H ≤ ε*H + (1+ε)*R := by
      dsimp [H,R] at *
      nlinarith [hA n]
    have hcoeff : ε+(1+ε)*b<1 := by dsimp [ε]; nlinarith [sq_nonneg (1-b)]
    by_contra! h
    have hbad := mul_le_mul_of_nonneg_left h (by linarith : 0≤1+ε)
    nlinarith [mul_lt_mul_of_pos_right hcoeff hpos]
  · intro b hb
    filter_upwards with n
    apply lt_of_le_of_lt _ hb
    apply (div_le_one (log_factorial_add_one_pos n)).mpr
    apply Real.log_le_log (by exact_mod_cast Nat.radical_pos _)
    exact_mod_cast (Nat.radical_le_self_iff.mpr (Nat.succ_ne_zero _))

/-- The product of the primes occurring to multiplicity exactly one. -/
def simplePrimeProduct (L : ℕ) : ℕ :=
  ∏ p ∈ L.primeFactors, if L.factorization p = 1 then p else 1

private theorem simplePrimeProduct_pos (L : ℕ) : 0 < simplePrimeProduct L := by
  unfold simplePrimeProduct
  apply Finset.prod_pos
  intro p hp
  split_ifs
  · exact (Nat.prime_of_mem_primeFactors hp).pos
  · decide

private theorem simplePrimeProduct_le_radical (L : ℕ) :
    simplePrimeProduct L ≤ radical L := by
  unfold simplePrimeProduct radical
  rw [primeFactors_eq_natPrimeFactors]
  apply Finset.prod_le_prod'
  intro p hp
  split_ifs
  · exact le_rfl
  · exact (Nat.prime_of_mem_primeFactors hp).one_le

/-- Prime by prime, the inequality is an equality at valuations one and two. -/
theorem radical_sq_le_mul_simplePrimeProduct (L : ℕ) (hL : L ≠ 0) :
    (radical L)^2 ≤ L * simplePrimeProduct L := by
  have hprod : ∏ p ∈ L.primeFactors, p ^ L.factorization p = L :=
    Nat.factorization_prod_pow_eq_self hL
  unfold simplePrimeProduct radical
  rw [primeFactors_eq_natPrimeFactors, ← Finset.prod_pow]
  conv_rhs => lhs; rw [← hprod]
  rw [← Finset.prod_mul_distrib]
  apply Finset.prod_le_prod'
  intro p hp
  have hprime := Nat.prime_of_mem_primeFactors hp
  have hval := hprime.factorization_pos_of_dvd hL (Nat.dvd_of_mem_primeFactors hp)
  change p^2 ≤ _
  split_ifs with he
  · simp [he, pow_two]
  · rw [mul_one]
    exact Nat.pow_le_pow_right hprime.pos (by omega)

/-- Primes with multiplicity exactly one carry asymptotically all the log height. -/
theorem tendsto_log_simplePrimeProduct_factorial_add_one_of_abc (habc : AbcBound) :
    Tendsto (fun n : ℕ => Real.log ((simplePrimeProduct (n.factorial+1) : ℕ) : ℝ) /
      Real.log ((n.factorial+1 : ℕ) : ℝ)) atTop (𝓝 1) := by
  have hlim := tendsto_log_radical_factorial_add_one_of_abc habc
  apply tendsto_order.mpr
  constructor
  · intro b hb
    filter_upwards [(tendsto_order.mp hlim).1 ((b+1)/2) (by linarith)] with n hn
    let L := n.factorial+1
    have hL : 0 < (L:ℝ) := by dsimp [L]; positivity
    have hR : 0 < ((radical L : ℕ) : ℝ) := by exact_mod_cast Nat.radical_pos L
    have hS : 0 < (simplePrimeProduct L : ℝ) := by exact_mod_cast simplePrimeProduct_pos L
    have hsq : (((radical L : ℕ) : ℝ))^2 ≤ (L:ℝ) * (simplePrimeProduct L:ℝ) := by
      exact_mod_cast radical_sq_le_mul_simplePrimeProduct L (by dsimp [L]; omega)
    have hl := Real.log_le_log (by positivity) hsq
    rw [Real.log_pow, Real.log_mul hL.ne' hS.ne'] at hl
    change (b+1)/2 < Real.log ((radical L : ℕ) : ℝ) / Real.log (L:ℝ) at hn
    apply (lt_div_iff₀ (log_factorial_add_one_pos n)).mpr
    change b * Real.log (L:ℝ) < Real.log (simplePrimeProduct L : ℝ)
    have hh := (lt_div_iff₀ (log_factorial_add_one_pos n)).mp hn
    change (b+1)/2 * Real.log (L:ℝ) < _ at hh
    norm_num at hl
    nlinarith only [hh, hl]
  · intro b hb
    filter_upwards with n
    apply lt_of_le_of_lt _ hb
    apply (div_le_one (log_factorial_add_one_pos n)).mpr
    apply Real.log_le_log (by exact_mod_cast simplePrimeProduct_pos _)
    exact_mod_cast (simplePrimeProduct_le_radical _).trans
      (Nat.radical_le_self_iff.mpr (Nat.succ_ne_zero _))

theorem simplePrimeProduct_dvd (L : ℕ) : simplePrimeProduct L ∣ L := by
  apply dvd_trans (b := radical L) _ radical_dvd_self
  unfold simplePrimeProduct radical
  rw [primeFactors_eq_natPrimeFactors]
  apply Finset.prod_dvd_prod_of_dvd
  intro p hp
  split_ifs <;> simp

/-- The complementary factor comprises the full powers of the repeated primes. -/
theorem tendsto_log_repeatedPrimePart_factorial_add_one_of_abc (habc : AbcBound) :
    Tendsto (fun n : ℕ => Real.log (((n.factorial+1)/simplePrimeProduct (n.factorial+1) : ℕ) : ℝ) /
      Real.log ((n.factorial+1 : ℕ) : ℝ)) atTop (𝓝 0) := by
  have hlim := tendsto_log_simplePrimeProduct_factorial_add_one_of_abc habc
  have hcomp := (tendsto_const_nhds (x:= (1:ℝ)) (f:=atTop)).sub hlim
  rw [sub_self] at hcomp
  apply hcomp.congr
  intro n
  let L := n.factorial+1
  have hL : 1 < (L:ℝ) := by
    exact_mod_cast (show 1 < L by dsimp [L]; have := Nat.factorial_pos n; omega)
  have hH := Real.log_pos hL
  have hS : 0 < (simplePrimeProduct L : ℝ) := by exact_mod_cast simplePrimeProduct_pos L
  change 1 - Real.log (simplePrimeProduct L : ℝ) / Real.log (L:ℝ) =
    Real.log (((L / simplePrimeProduct L : ℕ) : ℝ)) / Real.log (L:ℝ)
  rw [Nat.cast_div (simplePrimeProduct_dvd L) hS.ne', Real.log_div (by linarith) hS.ne']
  field_simp


/-- A prime occurring only once cannot be contributed by the square factor. -/
theorem simplePrimeProduct_dvd_square_cofactor {L d r : ℕ}
    (hL : L ≠ 0) (h : L = d * r^2) : simplePrimeProduct L ∣ d := by
  have hd : d ≠ 0 := by rintro rfl; simp_all
  have hr : r ≠ 0 := by rintro rfl; simp_all
  unfold simplePrimeProduct
  apply Finset.prod_dvd_of_isRelPrime
  · intro p hp q hq hne
    dsimp only [Function.onFun]
    split_ifs
    · apply Nat.coprime_iff_isRelPrime.mp
      exact (Nat.coprime_primes (Nat.prime_of_mem_primeFactors hp)
        (Nat.prime_of_mem_primeFactors hq)).mpr hne
    all_goals exact Nat.coprime_iff_isRelPrime.mp (by simp)
  · intro p hp
    split_ifs with he
    · apply Nat.dvd_of_factorization_pos
      rw [h, Nat.factorization_mul hd (pow_ne_zero _ hr), Nat.factorization_pow] at he
      simp only [Finsupp.add_apply, Finsupp.smul_apply, smul_eq_mul] at he
      omega
    · exact one_dvd _

/-- This includes the canonical squarefree part, and allows any square cofactor. -/
theorem tendsto_log_square_cofactor_factorial_add_one_of_abc (habc : AbcBound)
    (d r : ℕ → ℕ) (h : ∀ n, n.factorial+1 = d n * (r n)^2) :
    Tendsto (fun n : ℕ => Real.log (d n : ℝ) / Real.log ((n.factorial+1 : ℕ) : ℝ))
      atTop (𝓝 1) := by
  have hlim := tendsto_log_simplePrimeProduct_factorial_add_one_of_abc habc
  have hd (n : ℕ) : 0 < d n := by
    by_contra! hz
    have hn := h n
    rw [show d n = 0 by omega, zero_mul] at hn
    omega
  apply tendsto_order.mpr
  constructor
  · intro b hb
    filter_upwards [(tendsto_order.mp hlim).1 b hb] with n hn
    apply hn.trans_le
    apply div_le_div_of_nonneg_right _ (log_factorial_add_one_pos n).le
    apply Real.log_le_log (by exact_mod_cast simplePrimeProduct_pos _)
    exact_mod_cast Nat.le_of_dvd (hd n) (simplePrimeProduct_dvd_square_cofactor
      (Nat.succ_ne_zero _) (h n))
  · intro b hb
    filter_upwards with n
    apply lt_of_le_of_lt _ hb
    apply (div_le_one (log_factorial_add_one_pos n)).mpr
    apply Real.log_le_log (by exact_mod_cast hd n)
    have hdiv : d n ∣ n.factorial+1 := ⟨(r n)^2,h n⟩
    exact_mod_cast Nat.le_of_dvd (Nat.succ_pos _) hdiv

end Brocard
