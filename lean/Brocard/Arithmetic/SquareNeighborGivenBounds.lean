import Mathlib
import Brocard.Arithmetic.SquareNeighborGivenPrimes

/-!
Claim A8.8: assuming two explicit bounds of Ramaré and Rumely for primes ≡ 5 (mod 8), a
solution has a square among m − 1, m + 1 exactly when (n, m) = (4, 5).
-/

namespace Brocard.ThetaDepth

def primesFive (n : ℕ) : Finset ℕ :=
  (Finset.range (n+1)).filter (fun p => p.Prime ∧ p % 8 = 5)

noncomputable def theta (n : ℕ) : ℝ :=
  ∑ p ∈ primesFive n, Real.log p

def SmallPrefix : Prop := ∀ x y : ℕ, 1 ≤ y → y ≤ x → x ≤ 10^10 →
  |theta y - (y : ℝ)/4| ≤ (2072/1000 : ℝ) * Real.sqrt x

def LargePrefix : Prop := ∀ x y : ℕ, 10^10 ≤ x → 1 ≤ y → y ≤ x →
  |theta y - (y : ℝ)/4| ≤ (4560/1000000 : ℝ) * (x : ℝ)/4

/-- A strict increase of the finite logarithmic sum supplies a prime
in the required residue class and the upper half of [0,n]. -/
theorem exists_prime_of_theta_jump {n : ℕ} (hjump : theta (n/2) < theta n) :
    ∃ p : ℕ, p.Prime ∧ p % 8 = 5 ∧ p ≤ n ∧ n < 2*p := by
  classical
  by_contra hnone
  have hs : primesFive n = primesFive (n/2) := by
    ext p
    simp only [primesFive, Finset.mem_filter, Finset.mem_range, Nat.lt_succ_iff]
    constructor
    · rintro ⟨hle, hp, hr⟩
      refine ⟨?_, hp, hr⟩
      by_contra h
      exact hnone ⟨p,hp,hr,hle,by omega⟩
    · rintro ⟨hle,hp,hr⟩
      exact ⟨by omega,hp,hr⟩
  unfold theta at hjump
  rw [hs] at hjump
  exact (lt_irrefl _ hjump)

/-- Both prefix errors can be evaluated with x=n, including when
the lower endpoint is outside the large-x range of Theorem 1. -/
theorem positive_jump (hsmall : SmallPrefix) (hlarge : LargePrefix)
    {n : ℕ} (hn : 1200 < n) : theta (n/2) < theta n := by
  have hlo : 1 ≤ n/2 := by omega
  have hle : n/2 ≤ n := by omega
  have hhalf : (↑(n/2) : ℝ) * 2 ≤ n := by
    exact_mod_cast (show n/2 * 2 ≤ n by omega)
  have hnr : (1200 : ℝ) < n := by exact_mod_cast hn
  by_cases hcut : n ≤ 10^10
  · have hu := (abs_le.mp (hsmall n (n/2) hlo hle hcut)).2
    have hl := (abs_le.mp (hsmall n n (by omega) le_rfl hcut)).1
    have hn0 : 0 ≤ (n : ℝ) := by positivity
    have hs0 := Real.sqrt_nonneg (n : ℝ)
    have hsq := Real.sq_sqrt hn0
    have h34 : 34 < Real.sqrt (n : ℝ) := by
      by_contra! h
      have hh := mul_nonneg (sub_nonneg.mpr h) (add_nonneg (by norm_num : (0:ℝ) ≤ 34) hs0)
      nlinarith
    nlinarith [mul_pos (sub_pos.mpr h34) (by positivity : 0 < Real.sqrt (n : ℝ))]
  · have hl := (abs_le.mp (hlarge n n (by omega) (by omega) le_rfl)).1
    have hu := (abs_le.mp (hlarge n (n/2) (by omega) hlo hle)).2
    linarith

set_option maxRecDepth 8192 in
/-- The single prime 613 bridges the short initial range. -/
theorem interval_prime (hsmall : SmallPrefix) (hlarge : LargePrefix)
    (n : ℕ) (hn : 1000 < n) :
    ∃ p : ℕ, p.Prime ∧ p % 8 = 5 ∧ p ≤ n ∧ n < 2*p := by
  by_cases h : 1200 < n
  · exact exists_prime_of_theta_jump (positive_jump hsmall hlarge h)
  · exact ⟨613, by decide, by decide, by omega, by omega⟩

theorem brown_square_neighbor_of_theta (hsmall : SmallPrefix) (hlarge : LargePrefix)
    (n m : ℕ) :
    Brocard.IsSolution n m ∧ (IsSquare (m-1) ∨ IsSquare (m+1)) ↔ n=4 ∧ m=5 :=
  Brocard.QuarticDepth.brown_square_neighbor_iff (interval_prime hsmall hlarge) n m

end Brocard.ThetaDepth
