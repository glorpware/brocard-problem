-- --- Imports --- --

import Brocard.Arithmetic.ConsecutiveFactors

/-!
Claim V5.7. For n ≥ 396 and n! + 1 = m², some prime 5 ≤ p ≤ 4⌊√n⌋ divides
the one of m − 1 and m + 1 that is not divisible by 3. More generally, for
positive integers b and k with 11b² ≤ n ≤ bk, each of (m − 1)/2 and (m + 1)/2
has an odd prime divisor at most k.
-/

namespace Brocard.Alternating

-- --- A bound for the part of a factorial avoiding small primes --- --

----------------------------------------------------------------
/-- One term counts assignments with exactly t letters in the first block. -/
private theorem choose_mul_pow_le {n t : ℕ} (ht : t ≤ n) (b : ℕ) :
    n.choose t * b ^ (n - t) ≤ (b + 1) ^ n := by
  rw [add_comm b 1, add_pow]
  have h := Finset.single_le_sum
    (f := fun i : ℕ => 1 ^ i * b ^ (n - i) * n.choose i)
    (fun _ _ => Nat.zero_le _) (Finset.mem_range.mpr (Nat.lt_succ_of_le ht))
  simpa only [one_pow, one_mul, Nat.cast_id, mul_comm (n.choose t)] using h

----------------------------------------------------------------
/-- Split n letters into b blocks of size at most k. The product D of the
block factorials is coprime to u. The multinomial coefficient C counts a
subset of all assignments of the letters to the blocks. -/
private theorem factorial_blocks {n b k u : ℕ} (hbk : n ≤ b * k)
    (hc : u.Coprime k.factorial) :
    ∃ C D : ℕ, n.factorial = C * D ∧ C ≤ b ^ n ∧ u.Coprime D := by
  induction b generalizing n with
  | zero =>
    have hn : n = 0 := by simpa using hbk
    exact ⟨1, 1, by simp [hn], by simp [hn], by simp⟩
  | succ b ih =>
    let t := min n k
    have ht : t ≤ n := min_le_left _ _
    have htk : t ≤ k := min_le_right _ _
    have hrest : n - t ≤ b * k := by
      rw [Nat.succ_mul] at hbk
      dsimp [t]
      omega
    obtain ⟨C, D, hf, hC, hD⟩ := ih hrest
    refine ⟨n.choose t * C, t.factorial * D, ?_, ?_, ?_⟩
    · rw [← Nat.choose_mul_factorial_mul_factorial ht, hf]
      ring
    · exact (Nat.mul_le_mul_left _ hC).trans (choose_mul_pow_le ht b)
    · exact (Nat.Coprime.coprime_dvd_right (Nat.factorial_dvd_factorial htk) hc).mul_right hD

----------------------------------------------------------------
/-- Every divisor avoiding the block factorials divides the multinomial coefficient. -/
private theorem rough_divisor_le {n b k u : ℕ} (hbk : n ≤ b * k)
    (hu : u ∣ n.factorial) (hc : u.Coprime k.factorial) : u ≤ b ^ n := by
  obtain ⟨C, D, hf, hC, hD⟩ := factorial_blocks hbk hc
  have hpos : 0 < C := by
    have h := Nat.factorial_pos n
    rw [hf] at h
    exact Nat.pos_of_mul_pos_right h
  rw [hf] at hu
  exact (Nat.le_of_dvd hpos (hD.dvd_of_dvd_mul_right hu)).trans hC

-- --- Comparison with the size of one side --- --

----------------------------------------------------------------
/-- A single exponential-series term gives nⁿ/n! ≤ exp(n) ≤ (11/4)ⁿ. -/
private theorem factorial_lower {n b : ℕ} (hb : 11 * b ^ 2 ≤ n) :
    (4 * b ^ 2) ^ n ≤ n.factorial := by
  have he : Real.exp 1 ≤ 11 / 4 := Real.exp_one_lt_d9.le.trans (by norm_num)
  have hexp : Real.exp (n : ℝ) = Real.exp 1 ^ n := by
    rw [← Real.exp_nat_mul, mul_one]
  have h := (Real.pow_div_factorial_le_exp (n : ℝ) (Nat.cast_nonneg n) n).trans
    (hexp.le.trans (pow_le_pow_left₀ (Real.exp_pos _).le he n))
  have hfac := (div_le_iff₀ (by exact_mod_cast Nat.factorial_pos n)).mp h
  have hreal : ((4 : ℝ) * (b : ℝ) ^ 2) ^ n ≤ n.factorial := by
    apply (mul_le_mul_iff_right₀ (by positivity : 0 < (11 / 4 : ℝ) ^ n)).mp
    rw [← mul_pow]
    refine le_trans ?_ hfac
    apply pow_le_pow_left₀ (by positivity)
    have hb' : (11 : ℝ) * (b : ℝ) ^ 2 ≤ n := by exact_mod_cast hb
    linarith
  exact_mod_cast hreal

----------------------------------------------------------------
/-- Taking the odd part permits either side to contain the entire power of two. -/
theorem side_has_odd_prime {n b k x y : ℕ} (hb : 11 * b ^ 2 ≤ n)
    (hbk : n ≤ b * k) (hf : n.factorial = 4 * (x * y)) (hy : y ≤ x + 1) :
    ∃ p : ℕ, p.Prime ∧ p ≠ 2 ∧ p ≤ k ∧ p ∣ x := by
  have h4x : 4 * x ∣ n.factorial := ⟨y, by rw [hf, mul_assoc]⟩
  have hx : 4 * x ≠ 0 := ne_zero_of_dvd_ne_zero (Nat.factorial_ne_zero _) h4x
  have hv : (4 * x).factorization 2 ≤ n := by
    have hv₁ := (Nat.factorization_le_iff_dvd hx (Nat.factorial_ne_zero n)).mpr h4x 2
    exact hv₁.trans (by simpa using Nat.factorization_factorial_le_div_pred Nat.prime_two n)
  let u := ordCompl[2] (4 * x)
  have hu : u ∣ n.factorial := (Nat.ordCompl_dvd _ _).trans h4x
  have hcommon : ¬ u.Coprime k.factorial := by
    intro hc
    have hsize : 4 * x ≤ (2 * b) ^ n := calc
      4 * x = 2 ^ (4 * x).factorization 2 * u :=
        (Nat.ordProj_mul_ordCompl_eq_self _ _).symm
      _ ≤ 2 ^ n * b ^ n :=
        Nat.mul_le_mul (Nat.pow_le_pow_right (by decide) hv) (rough_divisor_le hbk hu hc)
      _ = (2 * b) ^ n := (mul_pow _ _ _).symm
    apply (factorial_lower hb).not_gt
    calc
      n.factorial = 4 * (x * y) := hf
      _ ≤ 4 * (x * (2 * x)) := by gcongr; omega
      _ < (4 * x) ^ 2 := by nlinarith [Nat.mul_pos (by omega : 0 < x) (by omega : 0 < x)]
      _ ≤ ((2 * b) ^ n) ^ 2 := Nat.pow_le_pow_left hsize _
      _ = (4 * b ^ 2) ^ n := by rw [← pow_mul, mul_comm n 2, pow_mul, mul_pow]; norm_num
  obtain ⟨p, hp, hpu, hpk⟩ := Nat.Prime.not_coprime_iff_dvd.mp hcommon
  have hp2 : p ≠ 2 := by
    rintro rfl
    exact Nat.not_dvd_ordCompl Nat.prime_two hx hpu
  have hp4 : ¬ p ∣ 4 := by
    intro h
    have hd := hp.dvd_of_dvd_pow (show p ∣ 2 ^ 2 from h)
    exact hp2 ((Nat.le_of_dvd (by decide) hd).antisymm hp.two_le)
  exact ⟨p, hp, hp2, hp.dvd_factorial.mp hpk,
    (hp.dvd_mul.mp (hpu.trans (Nat.ordCompl_dvd (4 * x) 2))).resolve_left hp4⟩

-- --- The first odd prime opposite 3 --- --

----------------------------------------------------------------
/-- On the side opposite 3, an odd prime must be at least 5. -/
private theorem opposite_prime {k x y : ℕ} (hc : x.Coprime y) (hy : 3 ∣ y)
    (hx : ∃ p : ℕ, p.Prime ∧ p ≠ 2 ∧ p ≤ k ∧ p ∣ x) :
    ∃ p : ℕ, p.Prime ∧ 5 ≤ p ∧ p ≤ k ∧ p ∣ 2 * x := by
  obtain ⟨p, hp, hp2, hpk, hpx⟩ := hx
  have hp3 : p ≠ 3 := by
    rintro rfl
    exact Nat.Prime.not_coprime_iff_dvd.mpr ⟨3, hp, hpx, hy⟩ hc
  have hodd := hp.eq_two_or_odd.resolve_left hp2
  have htwo := hp.two_le
  exact ⟨p, hp, by omega, hpk, dvd_mul_of_dvd_right hpx _⟩

----------------------------------------------------------------
/-- Any admissible number of blocks gives a cutoff on the prime opposite 3. -/
theorem exists_opposite_prime_of_blocks {n m b k : ℕ} (hpos : 0 < b)
    (hb : 11 * b ^ 2 ≤ n) (hbk : n ≤ b * k) (hs : IsSolution n m) :
    ∃ p : ℕ, p.Prime ∧ 5 ≤ p ∧ p ≤ k ∧
      ((3 ∣ m - 1 ∧ p ∣ m + 1) ∨ (3 ∣ m + 1 ∧ p ∣ m - 1)) := by
  have hn : 3 ≤ n := by nlinarith
  obtain ⟨a, hf, hm⟩ := (solution_iff_consecutive (by omega)).mp hs
  have h3 : 3 ∣ n.factorial := Nat.dvd_factorial (by decide) hn
  rw [hf] at h3
  have hsplit : 3 ∣ a ∨ 3 ∣ a + 1 :=
    (by decide : Nat.Prime 3).dvd_mul.mp (by omega)
  rw [show m - 1 = 2 * a by omega, show m + 1 = 2 * (a + 1) by omega]
  rcases hsplit with ha | ha
  · have hx := side_has_odd_prime (x := a + 1) (y := a) hb hbk
      (by rw [hf, mul_comm a]) (by omega)
    obtain ⟨p, hp, hp5, hpk, hd⟩ := opposite_prime (consecutive_coprime a).symm ha hx
    exact ⟨p, hp, hp5, hpk, Or.inl ⟨dvd_mul_of_dvd_right ha _, hd⟩⟩
  · have hx := side_has_odd_prime hb hbk hf le_rfl
    obtain ⟨p, hp, hp5, hpk, hd⟩ := opposite_prime (consecutive_coprime a) ha hx
    exact ⟨p, hp, hp5, hpk, Or.inr ⟨dvd_mul_of_dvd_right ha _, hd⟩⟩

----------------------------------------------------------------
/-- With b = ⌊√(n/11)⌋ blocks, size 4⌊√n⌋ suffices despite rounding. -/
theorem exists_small_opposite_prime {n m : ℕ} (hn : 396 ≤ n) (hs : IsSolution n m) :
    ∃ p : ℕ, p.Prime ∧ 5 ≤ p ∧ p ≤ 4 * n.sqrt ∧
      ((3 ∣ m - 1 ∧ p ∣ m + 1) ∨ (3 ∣ m + 1 ∧ p ∣ m - 1)) := by
  let b := (n / 11).sqrt
  have hb6 : 6 ≤ b := Nat.le_sqrt'.mpr (by omega)
  have hb : 11 * b ^ 2 ≤ n := by
    have h : b ^ 2 ≤ n / 11 := Nat.sqrt_le' _
    omega
  have hbk : n ≤ b * (4 * n.sqrt) := by
    have hu : n < 11 * (b + 1) ^ 2 := by
      have h : n / 11 < (b + 1) ^ 2 := Nat.lt_succ_sqrt' _
      omega
    by_cases h : 4 * b ≤ n.sqrt + 1
    · have hpol : 11 * (b + 1) ^ 2 + 4 * b ≤ 4 * b * (4 * b) := by
        nlinarith [Nat.mul_le_mul_left b hb6]
      nlinarith only [hu, hpol, Nat.mul_le_mul_left b h]
    · have hlo : n.sqrt + 2 ≤ 4 * b := by omega
      nlinarith only [Nat.sqrt_le_add n, Nat.mul_le_mul_right n.sqrt hlo]
  exact exists_opposite_prime_of_blocks (by omega) hb hbk hs

end Brocard.Alternating
