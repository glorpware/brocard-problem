import Mathlib
import Brocard.Arithmetic.BlockCapacity
import Brocard.Arithmetic.DyadicSumBound
import Brocard.Arithmetic.ExactValuationInterval

/-!
Claim A8.34: elementary upper bound on the cyclotomic capacity for q <= n,
using spacing 2q, Legendre valuations and dyadic sums.
-/

namespace Brocard.OddCapacity

theorem progression_capacity_upper {N n q L : ℕ} (hF : n.factorial = 4 * N)
    (hq : q.Prime) (ho : Odd q) (hqn : q ≤ n)
    (hL : 4 ≤ L) (hnL : n ≤ 2 ^ L) :
    (blockCapacity N (fun p => p = q ∨ q ∣ p - 1)) ^ (2 * q) ≤
      2 ^ (n * L * (L + 1)) := by
  let B := blockCapacity N (fun p => p = q ∨ q ∣ p - 1)
  let M := (n - 1) / (2 * q)
  let p (i : ℕ) := 2 * q * (i + 1) + 1
  let f (i : ℕ) := 2 * q * N.factorization (p i)
  let T := q ^ N.factorization q *
    ∏ i ∈ Finset.range M, (p i) ^ N.factorization (p i)
  have hb := block_capacity_factorization N (fun p => p = q ∨ q ∣ p - 1)
  have hN0 : N ≠ 0 := by
    intro h; rw [h, mul_zero] at hF; exact Nat.factorial_ne_zero _ hF
  have hdivN : N ∣ n.factorial := ⟨4, by rw [hF]; ring⟩
  have hval (r : ℕ) (hr : r.Prime) : (r - 1) * N.factorization r ≤ n :=
    (Nat.mul_le_mul_left _ (((Nat.factorization_le_iff_dvd
      hN0 (Nat.factorial_ne_zero _)).mpr hdivN) r)).trans
      (Brocard.Distribution.exact_valuation_interval (n := n) hr rfl).2
  have hq3 : 3 ≤ q := by
    obtain ⟨k, hk⟩ := ho
    have := hq.two_le
    omega
  have hT0 : T ≠ 0 := by
    apply mul_ne_zero (pow_ne_zero _ hq.ne_zero)
    apply Finset.prod_ne_zero_iff.mpr
    intro i hi
    exact pow_ne_zero _ (by dsimp [p]; omega)
  have hcover (r : ℕ) (hr : r.Prime) (hrn : r ≤ n)
      (hrq : q ∣ r - 1) : ∃ i ∈ Finset.range M, p i = r := by
    obtain ⟨k, hk⟩ := hrq
    have hr2 : r ≠ 2 := by
      intro h; subst r
      have hh := Nat.le_of_dvd (by decide : 0 < 2 - 1) ⟨k, hk⟩
      omega
    obtain ⟨a, ha⟩ := hr.odd_of_ne_two hr2
    obtain ⟨b, hb'⟩ := ho
    have hmod : (r - 1) % 2 = 0 := by omega
    have hqmod : q % 2 = 1 := by omega
    rw [hk, Nat.mul_mod, hqmod, one_mul, Nat.mod_mod] at hmod
    have hk2 : k = 2 * (k / 2) := by omega
    have hkpos : 0 < k := by
      by_contra! h
      have : k = 0 := by omega
      rw [this, mul_zero] at hk
      have := hr.two_le
      omega
    have hj : 0 < k / 2 := by omega
    have hrepr : r = 2 * q * (k / 2) + 1 := by
      have hh : r - 1 = 2 * q * (k / 2) := by rw [hk, mul_comm 2 q, mul_assoc, ← hk2]
      have := hr.two_le
      omega
    have hjM : k / 2 ≤ M := by
      apply (Nat.le_div_iff_mul_le (by omega : 0 < 2 * q)).mpr
      rw [hrepr] at hrn
      calc
        k / 2 * (2 * q) = 2 * q * (k / 2) := by ring
        _ ≤ n - 1 := by omega
    refine ⟨k / 2 - 1, Finset.mem_range.mpr (by omega), ?_⟩
    dsimp [p]
    rw [show k / 2 - 1 + 1 = k / 2 by omega, ← hrepr]
  have hBT : B ∣ T := by
    apply (Nat.factorization_prime_le_iff_dvd hb.1 hT0).mp
    intro r hr
    by_cases hP : r = q ∨ q ∣ r - 1
    · rw [hb.2, Finsupp.filter_apply, if_pos hP]
      by_cases he : N.factorization r = 0
      · simp [he]
      have hrn := hr.dvd_factorial.mp (dvd_trans (Nat.dvd_of_factorization_pos he) hdivN)
      apply (hr.pow_dvd_iff_le_factorization hT0).mp
      rcases hP with h | h
      · subst r; exact dvd_mul_right _ _
      · obtain ⟨i, hi, hpi⟩ := hcover r hr hrn h
        have hd : (p i) ^ N.factorization (p i) ∣
            ∏ j ∈ Finset.range M, (p j) ^ N.factorization (p j) :=
          Finset.dvd_prod_of_mem _ hi
        rw [hpi] at hd
        exact dvd_mul_of_dvd_right hd _
    · rw [hb.2, Finsupp.filter_apply, if_neg hP]
      exact Nat.zero_le _
  have hf (i : ℕ) : (i + 1) * f i ≤ n := by
    by_cases hp : (p i).Prime
    · have hh := hval (p i) hp
      dsimp [p, f] at hh ⊢
      calc _ = 2 * q * (i + 1) * N.factorization (2 * q * (i + 1) + 1) := by ring
           _ ≤ n := hh
    · simp [f, Nat.factorization_eq_zero_of_non_prime _ hp]
  have hM : M < 2 ^ (L - 2) := by
    have hpow : (2 : ℕ) ^ L = 4 * 2 ^ (L - 2) := by
      rw [show L = 2 + (L - 2) by omega, pow_add]
      norm_num
    apply (Nat.div_lt_iff_lt_mul (by omega : 0 < 2 * q)).mpr
    rw [hpow] at hnL
    have hp : 0 < (2 : ℕ) ^ (L - 2) := pow_pos (by decide) _
    have h6 : 4 * 2 ^ (L - 2) < 2 ^ (L - 2) * (2 * q) := by nlinarith
    omega
  have hsum := dyadic_sum_bound f n (L - 2) M hf hM
  have hqmass : 2 * q * N.factorization q ≤ 3 * n := by
    have hh := hval q hq
    have h := Nat.mul_le_mul_right (N.factorization q)
      (show 2 * q ≤ 3 * (q - 1) by omega)
    exact h.trans (by simpa [mul_assoc] using Nat.mul_le_mul_left 3 hh)
  have hpi (i : ℕ) (hi : i ∈ Finset.range M) : p i ≤ n := by
    have hi' : i + 1 ≤ M := by have := Finset.mem_range.mp hi; omega
    have hmul := (Nat.le_div_iff_mul_le (by omega : 0 < 2 * q)).mp hi'
    dsimp [p]
    have hcomm : (i + 1) * (2 * q) = 2 * q * (i + 1) := by ring
    rw [hcomm] at hmul
    omega
  have hqbound : (q ^ N.factorization q) ^ (2 * q) ≤ 2 ^ (L * (3 * n)) := calc
    _ = q ^ (2 * q * N.factorization q) := by rw [← pow_mul, Nat.mul_comm (N.factorization q)]
    _ ≤ (2 ^ L) ^ (2 * q * N.factorization q) := Nat.pow_le_pow_left (hqn.trans hnL) _
    _ ≤ (2 ^ L) ^ (3 * n) := Nat.pow_le_pow_right (by positivity) hqmass
    _ = _ := by rw [← pow_mul]
  have hterm (i : ℕ) (hi : i ∈ Finset.range M) :
      ((p i) ^ N.factorization (p i)) ^ (2 * q) ≤ 2 ^ (L * f i) := calc
    _ = (p i) ^ f i := by dsimp [f]; rw [← pow_mul, Nat.mul_comm (N.factorization (p i))]
    _ ≤ (2 ^ L) ^ f i := Nat.pow_le_pow_left ((hpi i hi).trans hnL) _
    _ = _ := by rw [← pow_mul]
  have hprod :
      (∏ i ∈ Finset.range M, (p i) ^ N.factorization (p i)) ^ (2 * q) ≤
        2 ^ (L * (n * (L - 2))) := calc
    _ = ∏ i ∈ Finset.range M, ((p i) ^ N.factorization (p i)) ^ (2 * q) := by
      rw [Finset.prod_pow]
    _ ≤ ∏ i ∈ Finset.range M, (2 : ℕ) ^ (L * f i) :=
      Finset.prod_le_prod (fun _ _ => Nat.zero_le _) hterm
    _ = 2 ^ (L * ∑ i ∈ Finset.range M, f i) := by
      rw [Finset.prod_pow_eq_pow_sum, ← Finset.mul_sum]
    _ ≤ _ := Nat.pow_le_pow_right (by decide) (Nat.mul_le_mul_left L hsum)
  calc
    B ^ (2 * q) ≤ T ^ (2 * q) := Nat.pow_le_pow_left (Nat.le_of_dvd (Nat.pos_of_ne_zero hT0) hBT) _
    _ ≤ 2 ^ (L * (3 * n)) * 2 ^ (L * (n * (L - 2))) := by
      dsimp [T]; rw [mul_pow]; exact Nat.mul_le_mul hqbound hprod
    _ = 2 ^ (n * L * (L + 1)) := by
      rw [← pow_add]
      congr 1
      have h : L - 2 + 2 = L := by omega
      nlinarith [congrArg (fun z : ℕ => L * n * z) h]

end Brocard.OddCapacity
