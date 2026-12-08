import Brocard.Arithmetic.ConsecutiveFactors
import Brocard.Geometry.AbcFiniteness

/-!
Claim E1.11. An explicit abc constant on consecutive integers gives a uniform
factorial bound for every Brocard solution of index at least two.
-/

namespace Brocard

open UniqueFactorizationMonoid

/-- The ordinary integer abc inequality at ε = 1/2, with the constant supplied. -/
def AbcHalfBound (C : ℝ) : Prop :=
  ∀ a b c : ℕ, 0 < a → 0 < b → 0 < c →
    ({a, b, c} : Set ℕ).Pairwise Nat.Coprime → a + b = c →
    (c : ℝ) < C * ((radical (a * b * c) : ℕ) : ℝ) ^ (1 + 1 / 2 : ℝ)

/-- An integer, squared bound on the triples (a,1,a+1) alone. -/
def AbcUnitBound (K : ℕ) : Prop :=
  ∀ a : ℕ, 0 < a → (a + 1) ^ 2 ≤ K ^ 2 * radical (a * (a + 1)) ^ 3

theorem abcUnitBound_of_abcHalfBound {C : ℝ} {K : ℕ}
    (hC : AbcHalfBound C) (hCK : C ≤ (K : ℝ)) : AbcUnitBound K := by
  intro a ha
  have hcop := consecutive_coprime a
  have hpair : ({a, 1, a + 1} : Set ℕ).Pairwise Nat.Coprime := by
    intro x hx y hy hxy
    simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at hx hy
    rcases hx with rfl | rfl | rfl <;> rcases hy with rfl | rfl | rfl <;>
      first | exact (hxy rfl).elim | exact hcop | exact hcop.symm | simp
  let r := radical (a * (a + 1))
  have hraw := hC a 1 (a + 1) ha (by decide) (by omega) hpair rfl
  have hreal : ((a + 1 : ℕ) : ℝ) ≤ (K : ℝ) * (r : ℝ) ^ (1 + 1 / 2 : ℝ) := by
    simp only [mul_one] at hraw
    exact hraw.le.trans (mul_le_mul_of_nonneg_right hCK
      (Real.rpow_nonneg (Nat.cast_nonneg r) _))
  have hpow : ((r : ℝ) ^ (1 + 1 / 2 : ℝ)) ^ (2 : ℕ) = (r : ℝ) ^ (3 : ℕ) := by
    rw [← Real.rpow_natCast _ 2, ← Real.rpow_mul (by positivity)]
    norm_num
  have hsq := pow_le_pow_left₀ (Nat.cast_nonneg (α := ℝ) (a + 1)) hreal 2
  rw [mul_pow, hpow] at hsq
  exact_mod_cast hsq

theorem exists_abcUnitBound_of_abcBound (habc : AbcBound) : ∃ K : ℕ, AbcUnitBound K := by
  obtain ⟨C, hC⟩ := habc (1 / 2) (by norm_num)
  obtain ⟨K, hK⟩ := exists_nat_ge C
  exact ⟨K, abcUnitBound_of_abcHalfBound hC hK⟩

theorem factorial_lt_of_abc_unit_primorial {n m K : ℕ}
    (hK : AbcUnitBound K) (hn : 2 ≤ n) (hs : IsSolution n m) :
    n.factorial < 4 * K ^ 2 * (primorial n) ^ 3 := by
  obtain ⟨a, hfac, _⟩ := (solution_iff_consecutive hn).mp hs
  have ha : 0 < a := by
    by_contra! hz
    have hz' : a = 0 := by omega
    simpa [hz'] using (hfac.symm.trans_ne (Nat.factorial_ne_zero n))
  have hdiv : a * (a + 1) ∣ n.factorial := ⟨4, by rw [hfac, mul_comm]⟩
  have hrad : radical (a * (a + 1)) ≤ primorial n := by
    calc
      radical (a * (a + 1)) ≤ radical n.factorial :=
        Nat.le_of_dvd (Nat.radical_pos _) (radical_dvd_radical hdiv (Nat.factorial_ne_zero n))
      _ = primorial n := radical_factorial_eq_primorial n
  calc
    n.factorial = 4 * (a * (a + 1)) := hfac
    _ < 4 * (a + 1) ^ 2 := by nlinarith
    _ ≤ 4 * (K ^ 2 * radical (a * (a + 1)) ^ 3) := Nat.mul_le_mul_left 4 (hK a ha)
    _ ≤ 4 * (K ^ 2 * (primorial n) ^ 3) := by gcongr
    _ = 4 * K ^ 2 * (primorial n) ^ 3 := by rw [mul_assoc]

theorem factorial_lt_of_abc_unit_bound {n m K : ℕ}
    (hK : AbcUnitBound K) (hn : 2 ≤ n) (hs : IsSolution n m) :
    n.factorial < 4 * K ^ 2 * 64 ^ n := by
  calc
    n.factorial < 4 * K ^ 2 * (primorial n) ^ 3 :=
      factorial_lt_of_abc_unit_primorial hK hn hs
    _ ≤ 4 * K ^ 2 * (4 ^ n) ^ 3 := by gcongr; exact primorial_le_4_pow n
    _ = 4 * K ^ 2 * 64 ^ n := by
      rw [← pow_mul, Nat.mul_comm n 3, pow_mul]
      ring

end Brocard
