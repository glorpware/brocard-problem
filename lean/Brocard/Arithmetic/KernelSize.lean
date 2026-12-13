import Brocard.Arithmetic.FactorialKernel

/-!
Claim A5.1. The logarithm of the squarefree part of n! differs
from n log 2 by at most 16 (log 2) √n. This proof uses the middle
binomial coefficient, elementary valuations and the primorial bound.
-/

namespace Brocard.Kernel

open Finset Filter Asymptotics

variable {n k p d s : ℕ}

theorem sqrt_power (n : ℕ) : n + 1 ≤ 2 ^ (2 * n.sqrt) := by
  have hh : n < (n.sqrt+1)^2 := Nat.sqrt_lt'.mp (Nat.lt_succ_self _)
  have he : n.sqrt + 1 ≤ 2 ^ n.sqrt := Nat.lt_two_pow_self
  apply Nat.succ_le_of_lt
  apply hh.trans_le
  rw [mul_comm, pow_mul]
  exact Nat.pow_le_pow_left he _

theorem fourth_root_power (n : ℕ) : n ^ n.sqrt.sqrt ≤ 2 ^ (4 * n.sqrt) := by
  have hh : n < (n.sqrt+1)^2 := Nat.sqrt_lt'.mp (Nat.lt_succ_self _)
  calc
    _ ≤ ((2 ^ (2 * n.sqrt.sqrt))^2)^n.sqrt.sqrt :=
      Nat.pow_le_pow_left (hh.le.trans (Nat.pow_le_pow_left (sqrt_power _) _)) _
    _ = 2 ^ (4 * n.sqrt.sqrt ^ 2) := by rw [← pow_mul,← pow_mul]; congr 1; ring
    _ ≤ _ := Nat.pow_le_pow_right (by decide) (Nat.mul_le_mul_left _ (Nat.sqrt_le' _))

/-- Prime powers in the middle range are bounded by fourth powers
of their bases. Small primes are counted with the full binomial
valuation, even if the exponent is even. -/
theorem small_prime_bound (hn : 0 < n) (k : ℕ) (S : Finset ℕ)
    (hs : ∀ p ∈ S, p.Prime ∧ p ≤ n.sqrt) :
    ∏ p ∈ S, p ^ (n.choose k).factorization p ≤ 2 ^ (12 * n.sqrt) := by
  let A := S.filter fun p => p ≤ n.sqrt.sqrt
  let B := S.filter fun p => ¬p ≤ n.sqrt.sqrt
  have hA : A ⊆ Icc 1 n.sqrt.sqrt := by
    intro p hp
    obtain ⟨hm,hle⟩ := mem_filter.mp hp
    exact mem_Icc.mpr ⟨(hs p hm).1.one_le,hle⟩
  have hB : B ⊆ (range (n.sqrt+1)).filter Nat.Prime := by
    intro p hp
    obtain ⟨hpr,hle⟩ := hs p (mem_filter.mp hp).1
    exact mem_filter.mpr ⟨mem_range.mpr (by omega),hpr⟩
  have h₁ : ∏ p ∈ A, p ^ (n.choose k).factorization p ≤ 2 ^ (4 * n.sqrt) := by
    have hc := card_le_card hA
    rw [Nat.card_Icc] at hc
    calc
      _ ≤ ∏ _p ∈ A, n := prod_le_prod' (fun _ _ => Nat.pow_factorization_choose_le hn)
      _ = n ^ A.card := prod_const _
      _ ≤ n ^ n.sqrt.sqrt := Nat.pow_le_pow_right hn (by omega)
      _ ≤ _ := fourth_root_power n
  have h₂ : ∏ p ∈ B, p ^ (n.choose k).factorization p ≤ 2 ^ (8 * n.sqrt) := by
    have hp : ∏ p ∈ B, p ≤ primorial n.sqrt := by
      exact Nat.le_of_dvd (primorial_pos _) (prod_dvd_prod_of_subset _ _ (fun p => p) hB)
    calc
      _ ≤ ∏ p ∈ B, p ^ 4 := by
        apply prod_le_prod'
        intro p h
        obtain ⟨hm,hgt⟩ := mem_filter.mp h
        have hlt : n < p^4 := by
          have h₃ := Nat.sqrt_lt'.mp (show n.sqrt.sqrt < p by omega)
          rw [show p^4 = (p^2)^2 by ring]
          exact Nat.sqrt_lt'.mp h₃
        have hl := Nat.log_lt_of_lt_pow hn.ne' hlt
        exact Nat.pow_le_pow_right (hs p hm).1.pos (Nat.factorization_choose_le_log.trans hl.le)
      _ = (∏ p ∈ B, p)^4 := prod_pow _ _ _
      _ ≤ (4 ^ n.sqrt)^4 := Nat.pow_le_pow_left (hp.trans (primorial_le_4_pow _)) _
      _ = _ := by
        rw [show (4 : ℕ) ^ n.sqrt = 2^(2*n.sqrt) by rw [pow_mul]; rfl, ← pow_mul]
        congr 1
        ring
  rw [← prod_filter_mul_prod_filter_not S (fun p => p ≤ n.sqrt.sqrt)]
  apply (Nat.mul_le_mul h₁ h₂).trans
  rw [← pow_add, show 4*n.sqrt + 8*n.sqrt = 12*n.sqrt by ring]

/-- Removing the small prime powers from a binomial coefficient leaves
a squarefree factor. Multiplying by r can cancel only primes dividing r. -/
theorem binomial_lower (hn : 0 < n) (hk : k ≤ n) {r : ℕ} (hr : r ≠ 0) :
    n.choose k ≤ 2 ^ (12 * n.sqrt) * (r * sf (n.choose k * r)) := by
  let m := n.choose k
  let A := m.primeFactors.filter fun p => p ≤ n.sqrt
  let B := m.primeFactors.filter fun p => ¬ p ≤ n.sqrt
  have hm : m ≠ 0 := (Nat.choose_pos hk).ne'
  have hm' := mul_ne_zero hm hr
  have hp (p : ℕ) (h : p ∈ B) : p.Prime ∧ m.factorization p = 1 := by
    obtain ⟨hm,hgt⟩ := mem_filter.mp h
    obtain ⟨hpr,hd,h0⟩ := Nat.mem_primeFactors.mp hm
    have hl := hpr.factorization_pos_of_dvd h0 hd
    have hu : m.factorization p ≤ 1 :=
      Nat.factorization_choose_le_one (Nat.sqrt_lt'.mp (by omega))
    exact ⟨hpr,by omega⟩
  have hv : ∏ p ∈ B, p ∣ r * sf (m*r) := by
    apply prod_primes_dvd _ (fun p h => Nat.prime_iff.mp (hp p h).1)
    intro p h
    by_cases hpr : p ∣ r
    · exact dvd_mul_of_dvd_left hpr _
    apply dvd_mul_of_dvd_right
    apply Nat.dvd_of_factorization_pos
    rw [sf_val hm',Nat.factorization_mul hm hr,Finsupp.add_apply,(hp p h).2,
      Nat.factorization_eq_zero_of_not_dvd hpr]
    decide
  have he : (∏ p ∈ B, p ^ m.factorization p) = ∏ p ∈ B, p := by
    apply prod_congr rfl
    intro p h
    rw [(hp p h).2,pow_one]
  have hsmall := small_prime_bound hn k A (fun p h =>
    ⟨(Nat.mem_primeFactors.mp (mem_filter.mp h).1).1,(mem_filter.mp h).2⟩)
  calc
    _ = ∏ p ∈ m.primeFactors, p ^ m.factorization p := (Nat.factorization_prod_pow_eq_self hm).symm
    _ = (∏ p ∈ A, p ^ m.factorization p) * (∏ p ∈ B, p ^ m.factorization p) :=
      (prod_filter_mul_prod_filter_not _ (fun p => p ≤ n.sqrt) _).symm
    _ ≤ _ := Nat.mul_le_mul hsmall (he.le.trans
      (Nat.le_of_dvd (Nat.pos_of_ne_zero (mul_ne_zero hr (decomposition hm').1.ne_zero)) hv))

/-- Use the middle binomial coefficient for both parities. The
uncancelled multiplier for n odd is (n+1)/2. -/
theorem middle_factor (hn : 0 < n) :
    ∃ r : ℕ, r ≠ 0 ∧ r ≤ n ∧ sf n.factorial = sf (n.choose (n/2)*r) := by
  let k := n / 2
  have hk : k ≤ n := Nat.div_le_self _ _
  obtain ⟨r,hr,hg,he⟩ : ∃ r : ℕ, r ≠ 0 ∧ r ≤ n ∧ (n-k).factorial = r*k.factorial := by
    by_cases h : n-k=k
    · exact ⟨1,by decide,hn,by rw [h,one_mul]⟩
    have h' : n-k=k+1 := by unfold k at *; omega
    exact ⟨k+1,by omega,by omega,by rw [h',Nat.factorial_succ]⟩
  refine ⟨r,hr,hg,?_⟩
  have hm : n.factorial = n.choose k*r*k.factorial^2 := by
    rw [← Nat.choose_mul_factorial_mul_factorial hk,he]
    ring
  rw [hm,sf_square_mul (mul_ne_zero (Nat.choose_pos hk).ne' hr) (Nat.factorial_ne_zero _)]

/-- Elementary exponential bounds with no onset or hidden constants. -/
theorem kernel_sandwich (n : ℕ) :
    2 ^ n ≤ 2 ^ (16 * n.sqrt) * sf n.factorial ∧
    sf n.factorial ≤ 2 ^ (2 * n.sqrt) * 2 ^ n := by
  rcases eq_or_ne n 0 with rfl|hn
  · have he : sf 1 = 1 := by simpa using sf_eq (d := 1) squarefree_one (u := 1) one_ne_zero
    simp [he]
  have hn' := Nat.pos_of_ne_zero hn
  obtain ⟨r,hr,hrn,he⟩ := middle_factor hn'
  let k := n / 2
  have hk : k ≤ n := Nat.div_le_self _ _
  have hb : 2 ^ n ≤ (n+1) * n.choose k := by
    rw [← Nat.sum_range_choose]
    calc
      _ ≤ ∑ _i ∈ range (n+1), n.choose k := sum_le_sum (fun i _ => Nat.choose_le_middle i n)
      _ = _ := by simp
  have hu : r ≤ 2 ^ (2*n.sqrt) := hrn.trans ((Nat.le_succ n).trans (sqrt_power n))
  rw [he]
  constructor
  · calc
      _ ≤ 2 ^ (2*n.sqrt) * (2 ^ (12*n.sqrt) * (2 ^ (2*n.sqrt) * sf (n.choose k*r))) :=
        hb.trans (Nat.mul_le_mul (sqrt_power n) ((binomial_lower hn' hk hr).trans
          (Nat.mul_le_mul_left _ (Nat.mul_le_mul_right _ hu))))
      _ = _ := by
        rw [← mul_assoc,← mul_assoc,← pow_add,← pow_add]
        rw [show 2*n.sqrt+12*n.sqrt+2*n.sqrt=16*n.sqrt by ring]
  exact (Nat.le_of_dvd (Nat.pos_of_ne_zero (mul_ne_zero (Nat.choose_pos hk).ne' hr))
    (sf_dvd (mul_ne_zero (Nat.choose_pos hk).ne' hr))).trans
      ((Nat.mul_le_mul (Nat.choose_le_two_pow n k) hu).trans (mul_comm _ _).le)

theorem kernel_log_error (n : ℕ) :
    |Real.log (sf n.factorial) - n * Real.log 2| ≤
      16 * Real.log 2 * Real.sqrt n := by
  have hd := Nat.pos_of_ne_zero (decomposition (Nat.factorial_ne_zero n)).1.ne_zero
  obtain ⟨hl,hu⟩ := kernel_sandwich n
  have hl' := Real.log_le_log (by positivity : (0 : ℝ) < 2^n)
    (show (2 : ℝ)^n ≤ 2^(16*n.sqrt) * (sf n.factorial : ℝ) by exact_mod_cast hl)
  have hu' := Real.log_le_log (by positivity : (0 : ℝ) < sf n.factorial)
    (show (sf n.factorial : ℝ) ≤ 2^(2*n.sqrt) * (2 : ℝ)^n by exact_mod_cast hu)
  rw [Real.log_mul (by positivity) (by positivity),Real.log_pow,Real.log_pow] at hl' hu'
  push_cast at hl' hu'
  have hs : (n.sqrt : ℝ) ≤ Real.sqrt n :=
    (Real.le_sqrt (by positivity) (by positivity)).mpr (by exact_mod_cast Nat.sqrt_le' n)
  have hlog : 0 < Real.log 2 := by positivity
  apply abs_le.mpr
  constructor <;> linarith only [hl',hu',mul_le_mul_of_nonneg_left hs hlog.le,
    mul_nonneg hlog.le (Nat.cast_nonneg n.sqrt)]

theorem factorial_kernel_asymptotic :
    (fun n : ℕ => Real.log (sf n.factorial) - n * Real.log 2) =O[atTop]
      (fun n : ℕ => Real.sqrt n) := by
  apply IsBigO.of_bound (16 * Real.log 2)
  filter_upwards with n
  rw [Real.norm_eq_abs, Real.norm_of_nonneg (Real.sqrt_nonneg _)]
  exact kernel_log_error n

/-- A square with zero constant term forces an exponential multiplier. -/
theorem large_multiplier (hn : 1024 ≤ n) (hs : s ≠ 0) (hx : IsSquare (s * n.factorial)) :
    (n : ℝ) / 4 ≤ Real.log s := by
  have h₁ := sf_dvd_of_square (Nat.factorial_ne_zero _) hs hx
  have hd := Nat.pos_of_ne_zero (decomposition (Nat.factorial_ne_zero n)).1.ne_zero
  have hu := Real.log_le_log (by positivity : (0 : ℝ) < sf n.factorial)
    (show (sf n.factorial : ℝ) ≤ s by exact_mod_cast Nat.le_of_dvd (Nat.pos_of_ne_zero hs) h₁)
  have hl : (32 : ℝ) ≤ Real.sqrt n :=
    (Real.le_sqrt (by norm_num) (by positivity)).mpr (by norm_num; exact_mod_cast hn)
  have ht : 16 * Real.sqrt n ≤ (n : ℝ) / 2 := by
    nlinarith [Real.sq_sqrt (show 0 ≤ (n : ℝ) by positivity), Real.sqrt_nonneg (n : ℝ)]
  have hm := (abs_le.mp (kernel_log_error n)).1
  linarith only [hm,hu,mul_le_mul_of_nonneg_left ht (by positivity : 0 ≤ Real.log 2),
    mul_le_mul_of_nonneg_left (show (1 : ℝ)/2 ≤ Real.log 2 by linarith [Real.log_two_gt_d9])
      (Nat.cast_nonneg n)]

end Brocard.Kernel
