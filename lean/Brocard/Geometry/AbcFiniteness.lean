import Mathlib.RingTheory.Radical.NatInt
import Mathlib.NumberTheory.Primorial
import Mathlib.Data.Nat.Prime.Factorial
import Mathlib.Order.Filter.AtTopBot.Finite
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Tactic

/-!
Claim E1.1. Assuming the abc conjecture, only finitely many natural numbers
n have the property that n!+1 is a square.
-/

namespace Brocard

open UniqueFactorizationMonoid

/-- The radical of a factorial is the product of all primes up to its index. -/
theorem radical_factorial_eq_primorial (n : ℕ) :
    radical n.factorial = primorial n := by
  unfold radical primorial
  rw [primeFactors_eq_natPrimeFactors]
  apply Finset.prod_congr _ (fun _ _ ↦ rfl)
  ext p
  simp only [Nat.mem_primeFactors_of_ne_zero (Nat.factorial_ne_zero n), Finset.mem_filter,
    Finset.mem_range, Nat.lt_succ_iff]
  exact ⟨fun ⟨hp, hd⟩ ↦ ⟨hp.dvd_factorial.mp hd, hp⟩,
    fun ⟨hle, hp⟩ ↦ ⟨hp, hp.dvd_factorial.mpr hle⟩⟩

/-- The constant-bound formulation of abc on positive, pairwise coprime triples.
This is the type of `ABC.abc.variants.lt_constant_mul` in Formal Conjectures,
using Mathlib's radical on the natural numbers. -/
def AbcBound : Prop :=
  ∀ ε : ℝ, 0 < ε → ∃ K : ℝ, ∀ a b c : ℕ, 0 < a → 0 < b → 0 < c →
    ({a, b, c} : Set ℕ).Pairwise Nat.Coprime → a + b = c →
    (c : ℝ) < K * ((radical (a * b * c) : ℕ) : ℝ) ^ (1 + ε)

/-- Assuming the abc conjecture, only finitely many natural numbers
n have the property that n!+1 is a square. -/
theorem finite_factorial_add_one_square_of_abc (habc : AbcBound) :
    {n : ℕ | ∃ m : ℕ, n.factorial + 1 = m ^ 2}.Finite := by
  obtain ⟨K, hK⟩ := habc (1 / 2) (by norm_num)
  obtain ⟨B, hB⟩ := exists_nat_ge K
  obtain ⟨N, hN⟩ := Filter.eventually_atTop.mp
    (Nat.eventually_mul_pow_lt_factorial_sub (B ^ 4) (4 ^ 6) 0)
  refine (Set.finite_lt_nat N).subset ?_
  rintro n ⟨m, hsol⟩
  change n < N
  by_contra! hn
  have hm : 0 < m := by
    by_contra! hz
    simp [show m = 0 by omega] at hsol
  have hcon : n.factorial.Coprime (m ^ 2) := by rw [← hsol]; simp
  have hpair : ({n.factorial, 1, m ^ 2} : Set ℕ).Pairwise Nat.Coprime := by
    intro x hx y hy hxy
    simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at hx hy
    rcases hx with rfl | rfl | rfl <;> rcases hy with rfl | rfl | rfl <;>
      first | exact (hxy rfl).elim | exact hcon | exact hcon.symm | simp
  let r := radical (n.factorial * m ^ 2)
  have hraw := hK n.factorial 1 (m ^ 2) (Nat.factorial_pos _) (by decide)
    (by positivity) hpair hsol
  have hreal : (m : ℝ) ^ 2 ≤ (B : ℝ) * (r : ℝ) ^ (1 + 1 / 2 : ℝ) := by
    simp only [mul_one, Nat.cast_pow] at hraw
    exact hraw.le.trans (mul_le_mul_of_nonneg_right hB
      (Real.rpow_nonneg (Nat.cast_nonneg r) _))
  have hrpow : ((r : ℝ) ^ (1 + 1 / 2 : ℝ)) ^ (2 : ℕ) = (r : ℝ) ^ (3 : ℕ) := by
    rw [← Real.rpow_natCast _ 2, ← Real.rpow_mul (by positivity)]
    norm_num
  have hsq := pow_le_pow_left₀ (by positivity : 0 ≤ (m : ℝ) ^ 2) hreal 2
  rw [mul_pow, hrpow] at hsq
  have hnat : (m ^ 2) ^ 2 ≤ B ^ 2 * r ^ 3 := by exact_mod_cast hsq
  have hr : r ≤ primorial n * m := by
    calc
      r ≤ radical n.factorial * radical (m ^ 2) :=
        Nat.le_of_dvd (Nat.mul_pos (Nat.radical_pos _) (Nat.radical_pos _)) radical_mul_dvd
      _ ≤ primorial n * m := by
        rw [radical_factorial_eq_primorial, radical_pow _ (by decide)]
        exact Nat.mul_le_mul_left _ (Nat.radical_le_self_iff.mpr hm.ne')
  have hm_bound : m ≤ B ^ 2 * (4 ^ n) ^ 3 := by
    apply Nat.le_of_mul_le_mul_right (c := m ^ 3) _ (pow_pos hm 3)
    calc
      m * m ^ 3 = (m ^ 2) ^ 2 := by ring
      _ ≤ B ^ 2 * r ^ 3 := hnat
      _ ≤ B ^ 2 * (4 ^ n * m) ^ 3 := by
        gcongr
        exact hr.trans (Nat.mul_le_mul_right _ (primorial_le_four_pow n))
      _ = (B ^ 2 * (4 ^ n) ^ 3) * m ^ 3 := by ring
  have hfac : n.factorial < m ^ 2 := by omega
  have hupper : n.factorial < B ^ 4 * (4 ^ 6) ^ n := by
    calc
      n.factorial < m ^ 2 := hfac
      _ ≤ (B ^ 2 * (4 ^ n) ^ 3) ^ 2 := Nat.pow_le_pow_left hm_bound 2
      _ = B ^ 4 * (4 ^ 6) ^ n := by rw [mul_pow]; simp only [← pow_mul]; ring_nf
  have hlarge := hN n hn
  simp only [Nat.sub_zero] at hlarge
  omega

end Brocard
